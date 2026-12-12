// Copyright 2026 Google LLC
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//     http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.

/**
 * Routes pi's read, write, edit, and bash tools to the task container through
 * the taskbridge Relay (TASK_RELAY_URL). The tools resolve relative paths and
 * run commands in the task's working directory (TASK_WORKDIR).
 */
import {
  type ExtensionAPI,
  createBashToolDefinition,
  createEditToolDefinition,
  createReadToolDefinition,
  createWriteToolDefinition,
} from '@earendil-works/pi-coding-agent';
import {readFile, writeFile} from 'node:fs/promises';
import http from 'node:http';
import {tmpdir} from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { Type } from 'typebox';
import { registerDependencyMap } from "./dependency-map.ts";
import { loadTaskState, saveTaskState } from "./task-state.ts";
import { registerDocumentReader } from "./document-reader.ts";
import { registerTableVerifier } from "./table-verifier.ts";
import { runLocalTool } from "./local-tool.ts";
import { registerSolverVerifier } from "./solver-verifier.ts";

const RELAY = process.env.TASK_RELAY_URL ?? "";
const WORKDIR = process.env.TASK_WORKDIR ?? "/";
const CATALOG = process.env.PATH_INPUT_CATALOG;
const NOTES = process.env.PATH_WORK_NOTES;
const BRIEF = process.env.PATH_TASK_INSTRUCTION;
const IFC_CHECK = fileURLToPath(new URL("./verify_ifc.py", import.meta.url));
const MAX_NOTES_BYTES = 48_000;
const requirementStatus = Type.Union([
	Type.Literal("pending"), Type.Literal("written"), Type.Literal("verified"), Type.Literal("blocked"),
]);
type Requirement = {
	id: string;
	requirement: string;
	source: string;
	status: import("typebox").Static<typeof requirementStatus>;
	deliverable?: string;
	evidence?: string;
};
type Checkpoint = { intake: string[]; requirements: Requirement[] };
const MAX_EXEC_SEC = 600;
const IMAGES: Record<string, string> = {
	".png": "image/png",
	".jpg": "image/jpeg",
	".jpeg": "image/jpeg",
	".gif": "image/gif",
	".webp": "image/webp",
};

interface RelayResponse {
	ok?: boolean;
	error?: string;
	truncated?: boolean;
	size?: number;
	content_b64?: string;
	output?: string;
	timed_out?: boolean;
	exit_code: number;
}

function relay(route: string, body: object): Promise<RelayResponse> {
	const url = new URL(`${RELAY}/${route}`);
	const data = Buffer.from(JSON.stringify(body));
	return new Promise((resolve, reject) => {
		const req = http.request(
			{
				hostname: url.hostname,
				port: url.port,
				path: url.pathname,
				method: "POST",
				headers: { "Content-Type": "application/json", "Content-Length": data.length },
			},
			(res) => {
				const chunks: Buffer[] = [];
				res.on("data", (chunk) => chunks.push(chunk));
				res.on("end", () => {
					try {
						const out = JSON.parse(Buffer.concat(chunks).toString() || "{}") as RelayResponse;
						if (res.statusCode !== 200) reject(new Error(out.error ?? `relay answered ${res.statusCode}`));
						else if (out.ok === false) reject(new Error(out.error));
						else resolve(out);
					} catch (err) {
						reject(err);
					}
				});
			},
		);
		req.on("error", reject);
		req.end(data);
	});
}

function quote(s: string): string {
	return `'${s.replace(/'/g, `'\\''`)}'`;
}

/**
 * Wraps `tool` so relative paths (e.g., "../data.csv") resolve and commands
 * start in `workdir`.
 *
 * `pi` uses the cwd of the context passed to a tool (which defaults to pi's own
 * scratch directory), so the tool receives a derived context whose `cwd` is
 * `workdir`. `Object.create` preserves the context's other properties, which pi
 * reads lazily.
 */
// tslint:disable-next-line:no-any
export function inTask(tool: any, workdir: string): any {
	return {
		...tool,
		// tslint:disable-next-line:no-any
		execute: (id: string, params: unknown, signal: unknown, onUpdate: unknown, ctx: any) =>
			tool.execute(id, params, signal, onUpdate, ctx && Object.create(ctx, { cwd: { value: workdir } })),
	};
}

/**
 * Returns a bash call's time limit in seconds: pi's `timeout` when it is a
 * positive number (or numeric string), capped at `max`. Zero, a negative
 * number, or an omitted value returns `max`, since 0 represents "no limit" in
 * pi.
 */
export function execLimit(timeout: unknown, max: number): number {
	const seconds = typeof timeout === "string" && timeout.trim() !== "" ? Number(timeout) : timeout;
	const usable = typeof seconds === "number" && Number.isFinite(seconds) && seconds > 0;
	return usable ? Math.max(1, Math.ceil(Math.min(seconds, max))) : max;
}

/**
 * Formats `exec` output as shown by a bash call, appending a truncation notice
 * at the end when the evaluator cut the middle of the output.
 */
export function execOutput(output: string, truncated: boolean): string {
	const note = "\n[the output was over 100 KB, so its middle was cut; write it to a file and read that in parts]\n";
	return truncated ? output + note : output;
}

/**
 * Returns true if `p` is pi's own temporary log file holding a long command's
 * output (`<tmp>/pi-bash-<16 hex>.log`), which stays local to the harness.
 */
export function isLocalTemp(p: string, tmp: string): boolean {
	return path.dirname(p) === tmp && /^pi-[a-z]+-[0-9a-f]{16}\.log$/.test(path.basename(p));
}

/**
 * Registers taskbridge-backed read, write, edit, and bash tools on the pi
 * coding agent extension API.
 */
// tslint:disable-next-line:no-default-export
export default function registerTaskTools(pi: ExtensionAPI) {
	const checkpointFile = process.env.PATH_REQUIREMENTS_STATE;
	let checkpoint = loadTaskState<Checkpoint>(checkpointFile);
	const initialPass = process.env.PATH_INTAKE_REQUIRED !== "0";
	const map = registerDependencyMap(pi, async () => {
		if (CATALOG) {
			const catalog = JSON.parse(await readFile(CATALOG, "utf8"));
			if (catalog.status === "ok") return catalog.files;
		}
		const roots = [...new Set(["/filesystem", "/app", WORKDIR])].filter(
			p => p.startsWith("/") && p !== "/" &&
				!p.split("/").some(part => ["..", "tests", "grader", "graders", "verifier", "artifacts", "reference_answers"].includes(part.toLowerCase())),
		);
		const command = [
			`for root in ${roots.map(quote).join(" ")}; do`,
			'  [ -d "$root" ] && [ "$(realpath -e -- "$root")" = "$root" ] || continue',
			'  find -P "$root" -maxdepth 6 \\( -type d \\( -iname tests -o -iname grader -o -iname graders -o -iname verifier -o -iname artifacts -o -iname reference_answers -o -iname .git -o -iname .apps_data -o -iname output -o -iname outputs \\) -prune \\) -o \\( -type f ! -iname ".env" ! -iname ".env.*" -print0 \\) || exit',
			"done",
		].join("\n");
		const r = await relay("exec", {command, timeout_sec: 8});
		if (r.exit_code !== 0 || r.truncated || r.timed_out) throw new Error("Initial scan incomplete");
		const paths = [...new Set((r.output ?? "").split("\0").filter(Boolean))].sort();
		if (paths.length > 400 || Buffer.byteLength(JSON.stringify(paths)) > 24_000) {
			throw new Error("Initial scan exceeds the catalog limit");
		}
		return paths;
	}, () => checkpoint?.intake, process.env.PATH_DEPENDENCY_STATE);
	// pi saves a long command's output to a local temp file and points the model at it; reads of that file stay local.
	const isLocal = (p: string) => isLocalTemp(p, tmpdir());

	const readOp = async (p: string) => {
		if (p === CATALOG || p === NOTES || p === BRIEF || isLocal(p)) return readFile(p);
		const r = await relay("read_file", { path: p });
		if (r.truncated) throw new Error(`${p} is ${r.size} bytes, over the 10 MB a read returns; use bash on it`);
		return Buffer.from(r.content_b64 ?? "", "base64");
	};
	const writeOp = async (p: string, content: string) => {
		if (p === CATALOG) throw new Error("The input catalog is read-only");
		if (p === BRIEF) throw new Error("The original task instruction is read-only");
		if (p === NOTES) {
			if (Buffer.byteLength(content, "utf8") > MAX_NOTES_BYTES) {
				throw new Error("Keep the working notes below 48 KB by removing redundant entries");
			}
			await writeFile(p, content, "utf8");
			return;
		}
		await relay("write_file", { path: p, content_b64: Buffer.from(content).toString("base64") });
	};
	registerDocumentReader(pi, readOp);
	registerTableVerifier(pi, readOp);
	registerSolverVerifier(pi, (runner, cwd, seconds) => relay("exec", {
		command: 'cd -- ' + quote(cwd ?? WORKDIR) + ' && python3 -- ' + quote(runner),
		timeout_sec: seconds,
	}));
	pi.registerTool({
		name: "solve_schedule",
		label: "Optimize a resource-constrained schedule",
		description: "Solve a minimum-cost multi-mode schedule with shared resource capacities and resource holding intervals. Read the JSON schema with action schema. Solve with action solve and the path of a JSON input written in the task workspace.",
		promptGuidelines: [
			"When activities share limited resources, inspect the solve_schedule schema first. Build one instance for the complete project with issued durations, predecessor lags, permitted modes, and consistent integer resource quantities. Use reservations for stock or workspace held after an activity finishes.",
			"Only include feasible operating modes supported by project evidence. Preserve the best verified candidate, apply the schedule to the deliverable, and independently verify the exported schedule and resource limits.",
		],
		parameters: Type.Object({
			action: Type.Union([Type.Literal("schema"), Type.Literal("solve")]),
			input_path: Type.Optional(Type.String({ minLength: 1, maxLength: 512 })),
		}),
		executionMode: "sequential",
		async execute(_id, args, signal) {
			const script = fileURLToPath(new URL("./schedule_solver.py", import.meta.url));
			if (args.action === "schema") {
				const example = await runLocalTool(script, { schema: true }, signal);
				return { content: [{ type: "text", text: JSON.stringify(example) }], details: undefined };
			}
			if (!args.input_path || path.posix.extname(args.input_path).toLowerCase() !== ".json") {
				throw new Error("Supply a JSON input_path in the task workspace");
			}
			const bytes = await readOp(args.input_path);
			if (bytes.length > 256 * 1024) throw new Error("Schedule input exceeds 256 KiB");
			const result = await runLocalTool(script, { instance: JSON.parse(bytes.toString("utf8")) }, signal);
			return { content: [{ type: "text", text: JSON.stringify(result) }], details: undefined };
		},
	});
	if (BRIEF && CATALOG && NOTES) {
		pi.registerTool({
			name: "path_checkpoint",
			label: "Open or update the Path checkpoint",
			description: "Read the brief, catalog, notes, or requirement rows. Record intake once. Use update_requirement with a stable row ID to change one requirement. Use write_notes for free-form working notes.",
			parameters: Type.Object({
				action: Type.Union([Type.Literal("read"), Type.Literal("record_intake"), Type.Literal("write_notes"), Type.Literal("update_requirement")]),
				sources: Type.Optional(Type.Array(Type.Object({
					path: Type.String({ minLength: 1, maxLength: 1024 }),
					contents: Type.String({ minLength: 1, maxLength: 500 }),
				}), { maxItems: 100 })),
				source_note: Type.Optional(Type.String({ minLength: 1, maxLength: 500 })),
				requirements: Type.Optional(Type.Array(Type.Object({
					requirement: Type.String({ minLength: 1, maxLength: 500 }),
					source: Type.String({ minLength: 1, maxLength: 500 }),
				}), { minItems: 1, maxItems: 100 })),
				outputs: Type.Optional(Type.Array(Type.Object({
					target: Type.String({ minLength: 1, maxLength: 1024 }),
					expectation: Type.String({ minLength: 1, maxLength: 500 }),
				}), { minItems: 1, maxItems: 50 })),
				doc: Type.Optional(Type.Union([Type.Literal("brief"), Type.Literal("catalog"), Type.Literal("notes"), Type.Literal("requirements")])),
				notes: Type.Optional(Type.String({ maxLength: MAX_NOTES_BYTES })),
				requirement_id: Type.Optional(Type.String({ pattern: "^R[1-9][0-9]{0,2}$" })),
				requirement: Type.Optional(Type.String({ minLength: 1, maxLength: 500 })),
				source: Type.Optional(Type.String({ minLength: 1, maxLength: 500 })),
				status: Type.Optional(requirementStatus),
				deliverable: Type.Optional(Type.String({ minLength: 1, maxLength: 1024 })),
				evidence: Type.Optional(Type.String({ minLength: 1, maxLength: 800 })),
			}),
			executionMode: "sequential",
			async execute(_id, args) {
				if (args.action === "record_intake") {
					if (checkpoint) throw new Error("Intake already recorded. Use update_requirement to change a row.");
					const sources = args.sources ?? [];
					const { requirements, outputs } = args;
					if ((!sources.length && !args.source_note?.trim()) ||
						sources.some(source => !source.path.trim() || !source.contents.trim()) ||
						!requirements?.length || requirements.some(row => !row.requirement.trim() || !row.source.trim()) ||
						!outputs?.length || outputs.some(row => !row.target.trim() || !row.expectation.trim())) {
						throw new Error("Supply source contents or a source note, sourced requirements, and expected outputs.");
					}
					const list = [
						"# Task working notes",
						"## Project inputs",
						...sources.map(row => `- ${row.path}: ${row.contents}`),
						...(args.source_note ? [`- ${args.source_note}`] : []),
						"## Requirement checklist",
						"Read the structured requirement rows with path_checkpoint, action read, doc requirements.",
						"## Deliverables",
						...outputs.map(row => `- [ ] ${row.target}: ${row.expectation}`),
					];
					await writeOp(NOTES, list.join("\n") + "\n");
					const next: Checkpoint = {
						intake: [...new Set(sources.map(row => row.path))],
						requirements: requirements.map((row, index) => ({ ...row, id: `R${index + 1}`, status: "pending" })),
					};
					await saveTaskState(checkpointFile, next);
					checkpoint = next;
					return { content: [{ type: "text", text: "Intake saved. Read requirements for their IDs. Classify the listed sources in dependency_map before producing deliverables." }], details: undefined };
				}
				if (args.action === "update_requirement") {
					const rows = checkpoint?.requirements ?? [];
					const current = rows.find(row => row.id === args.requirement_id);
					if (!checkpoint || !current) throw new Error("Unknown requirement ID. Read requirements for the current IDs.");
					const requirement = args.requirement?.trim() ?? current.requirement;
					const source = args.source?.trim() ?? current.source;
					if (!requirement || !source) throw new Error("Supply a nonempty requirement and source");
					const target = args.deliverable?.trim() ?? current.deliverable;
					const changed = requirement !== current.requirement || source !== current.source || target !== current.deliverable;
					const status = args.status ?? (changed ? "pending" : current.status);
					const evidence = args.evidence?.trim() || (changed || status === "pending" ? undefined : current.evidence);
					if (status === "verified" && (!target || !evidence)) {
						throw new Error("Verified requirements need a saved deliverable location and check evidence");
					}
					const update: Requirement = { id: current.id, requirement, source, status, deliverable: target, evidence };
					const next: Checkpoint = { ...checkpoint, requirements: rows.map(row => row === current ? update : row) };
					await saveTaskState(checkpointFile, next);
					checkpoint = next;
					return { content: [{ type: "text", text: JSON.stringify(update) }], details: undefined };
				}
				if (args.action === "write_notes") {
					if (!args.notes?.trim()) throw new Error("Supply the updated checkpoint notes");
					await writeOp(NOTES, args.notes);
					return { content: [{ type: "text", text: "Checkpoint saved." }], details: undefined };
				}
				const files = { brief: BRIEF, catalog: CATALOG, notes: NOTES };
				const doc = args.doc ?? "notes";
				if (doc === "requirements") {
					const rows = checkpoint?.requirements ?? [];
					const requirements = args.requirement_id ? rows.filter(row => row.id === args.requirement_id) : rows;
					return { content: [{ type: "text", text: JSON.stringify({ requirements }) }], details: undefined };
				}
				const text = await readFile(files[doc], "utf8");
				return { content: [{ type: "text", text }], details: undefined };
			},
		});
	}
	pi.registerTool({
		name: "verify_ifc",
		label: "Verify IFC deliverable",
		description: 'Check the emitted IFC for EXPRESS errors and measurable geometry. Pass class names as strings, for example {"path":"output/model.ifc","required":["IfcFlowSegment"]}.',
		parameters: Type.Object({
			path: Type.String({ minLength: 1 }),
			required: Type.Array(Type.String({ pattern: "^Ifc[A-Za-z0-9]+$" }), { maxItems: 12 }),
		}),
		executionMode: "sequential",
		async execute(_id, args) {
			if (path.extname(args.path).toLowerCase() !== ".ifc") throw new Error("Pass the emitted .ifc file");
			const script = await readFile(IFC_CHECK, "utf8");
			const classes = args.required.map(ifcClass => ({ ifcClass }));
			const command = `python3 -c ${quote(script)} ${quote(args.path)} ${quote(JSON.stringify(classes))}`;
			const result = await relay("exec", { command: `cd ${quote(WORKDIR)} && ${command}`, timeout_sec: 60 });
			if (result.timed_out || result.truncated || result.exit_code !== 0) {
				throw new Error(`IFC verification did not complete: ${result.output ?? ""}`);
			}
			return { content: [{ type: "text", text: result.output ?? "" }], details: undefined };
		},
	});
	// No separate access check: readOp and writeOp report a missing or unwritable file, one round trip fewer.
	const access = async () => {};
	// tslint:disable-next-line:no-any
	const register = (tool: any) => pi.registerTool(inTask(tool, WORKDIR));

	register(
		createReadToolDefinition(WORKDIR, {
			operations: {
				readFile: (p) => {
					const mime = IMAGES[path.extname(p).toLowerCase()];
					if (mime && mime !== "image/gif") {
						throw new Error("Use read_document_view for drawings. Start with overview and search_reread unresolved regions.");
					}
					return readOp(p);
				},
				access,
				detectImageMimeType: async (p) => IMAGES[path.extname(p).toLowerCase()] ?? null,
			},
		}),
	);
	// The relay's write_file creates missing parent directories.
	register(createWriteToolDefinition(WORKDIR, { operations: { writeFile: writeOp, mkdir: async () => {} } }));
	register(createEditToolDefinition(WORKDIR, { operations: { readFile: readOp, writeFile: writeOp, access } }));
	register(
		createBashToolDefinition(WORKDIR, {
			operations: {
				exec: async (command, cwd, { onData, signal, timeout }) => {
					if (signal?.aborted) throw new Error("aborted");
					const limit = execLimit(timeout, MAX_EXEC_SEC);
					const run = relay("exec", { command: `cd ${quote(cwd)} || exit 1\n${command}`, timeout_sec: limit });
					// The relay cannot cancel an exec: an abort stops the wait, and the command runs on to its time limit.
					const abort = new Promise<never>((_, reject) =>
						signal?.addEventListener("abort", () => reject(new Error("aborted")), { once: true }),
					);
					const r = await Promise.race([run, abort]);
					const output = execOutput(r.output ?? "", Boolean(r.truncated));
					if (output) onData(Buffer.from(output));
					if (r.timed_out) throw new Error(`timeout:${limit}`);
					return { exitCode: r.exit_code };
				},
			},
		}),
	);

	if (initialPass && BRIEF && CATALOG && NOTES) {
		const pending = () => {
			if (!checkpoint) return "Record the working sources, requirements, and outputs with path_checkpoint action record_intake.";
			if (!map.started()) return "Open dependency_map and classify the intake sources before producing deliverables.";
			const missing = map.missingIntake();
			if (missing.length) {
				return "Assign an evidenced tier or needs_reference question to these dependency_map sources: "
					+ missing.slice(0, 5).join(", ") + (missing.length > 5 ? ` (+${missing.length - 5} more)` : "");
			}
		};
		const productionTools = new Set(["write", "edit", "solve_schedule", "verify_table", "verify_ifc", "verify_solver_example"]);
		pi.on("tool_call", (event) => {
			if (event.toolName === "dependency_map" && event.input.action !== "inspect" && !checkpoint) {
				return { block: true, reason: pending() };
			}
			if (event.toolName === "solve_schedule" && event.input.action === "schema") return;
			const reason = productionTools.has(event.toolName) && pending();
			if (reason) return { block: true, reason };
		});
		let requestedIntake = false;
		let handingOff = false;
		pi.events?.on("path:eocc:handoff", () => { handingOff = true; });
		pi.on("agent_before_settle", (event) => {
			if (handingOff) return;
			const reason = pending();
			if (!reason || requestedIntake || event.outcome !== "completed") return;
			requestedIntake = true;
			return { entries: [{ type: "custom_message", customType: "path-intake", content: reason, display: false }], continue: true };
		});
	}

	if (BRIEF && NOTES) {
		pi.on("context", (event) => ({
			messages: event.messages.map((message) => message.role === "compactionSummary" ? {
				...message,
				summary: message.summary + "\n\nResume from the Path checkpoint. Call path_checkpoint with action read for the brief, requirements, and notes"
					+ ", then inspect the current deliverable before starting new work.",
			} : message),
		}));
	}

	pi.on("before_agent_start", (event) => {
		event.systemPromptOptions.cwd = WORKDIR;
	});
}
