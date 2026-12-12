import assert from "node:assert/strict";
import { mkdtemp, readFile, rm, rmdir, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";
import test from "node:test";

const dir = await mkdtemp(path.join(tmpdir(), "path-intake-test-"));
process.env.PATH_TASK_INSTRUCTION = path.join(dir, "brief.md");
process.env.PATH_INPUT_CATALOG = path.join(dir, "catalog.json");
process.env.PATH_WORK_NOTES = path.join(dir, "work-notes.md");
process.env.PATH_INTAKE_REQUIRED = "1";
await writeFile(process.env.PATH_TASK_INSTRUCTION, "Produce the project schedule.");
await writeFile(process.env.PATH_INPUT_CATALOG, JSON.stringify({
	status: "ok", files: ["/app/schedule.xlsx", "/app/capacity.pdf", "/app/unused.txt"],
}));
await writeFile(process.env.PATH_WORK_NOTES, "Initial working notes.");

const { default: register } = await import("../task-tools.ts");

function extension() {
	const tools = new Map();
	const hooks = new Map();
	register({
		registerTool(tool) { tools.set(tool.name, tool); },
		on(event, handler) { hooks.set(event, handler); },
	});
	return {
		call: (toolName, args, ctx) => tools.get(toolName).execute("fixture", args, undefined, undefined, ctx),
		gate: (toolName, input = {}) => hooks.get("tool_call")?.({ toolName, input }),
		settle: () => hooks.get("agent_before_settle")?.({
			outcome: "completed", context: { canContinue: false },
		}),
	};
}

const requirement = [{ requirement: "Use issued durations", source: "brief" }];
const outputs = [{ target: "output/schedule.csv", expectation: "One row per activity" }];
const data = result => JSON.parse(result.content[0].text);

function investigator(excerpt, reply) {
	const reads = [], requests = [];
	return {
		reads, requests,
		model: { id: "synthetic", api: "openai-completions", input: ["text"] },
		async executeTool(name, args) {
			reads.push({ name, args });
			return { isError: false, result: { content: [{ type: "text", text: excerpt }] } };
		},
		modelRegistry: {
			streamSimple(model, context) {
				requests.push({ model, context });
				return { result: async () => ({
					stopReason: "stop", usage: { input: 190, output: 40, cacheRead: 0, cacheWrite: 0 },
					content: [{ type: "text", text: JSON.stringify(reply) }],
				}) };
			},
		},
	};
}

try {
	await test("startup gates execution until EXP 1 records inputs and EXP 4 classifies them", async () => {
		const agent = extension();
		assert.match(agent.gate("write").reason, /record_intake/);
		assert.match(agent.gate("dependency_map", { action: "finish" }).reason, /record_intake/);
		assert.equal(agent.gate("read"), undefined);
		assert.equal(agent.gate("read_document_view"), undefined);
		assert.equal(agent.gate("solve_schedule", { action: "schema" }), undefined);
		assert.equal(agent.settle()?.continue, true);
		assert.deepEqual(agent.settle(), undefined);

		await assert.rejects(agent.call("path_checkpoint", { action: "record_intake" }), /expected outputs/);
		await agent.call("path_checkpoint", {
			action: "record_intake",
			sources: [{ path: "/app/schedule.xlsx", contents: "Durations and predecessor IDs" },
				{ path: "/app/capacity.pdf", contents: "Limits referred to by the schedule" }],
			requirements: requirement, outputs,
		});
		const notes = await readFile(process.env.PATH_WORK_NOTES, "utf8");
		assert.match(notes, /schedule\.xlsx: Durations/);
		const checklist = data(await agent.call("path_checkpoint", { action: "read", doc: "requirements" }));
		assert.deepEqual(checklist.requirements, [{ ...requirement[0], id: "R1", status: "pending" }]);
		assert.match(notes, /output\/schedule\.csv/);

		assert.match(agent.gate("solve_schedule", { action: "solve" }).reason, /dependency_map/);
		await agent.call("dependency_map", { action: "inspect", includeFiles: true });
		await agent.call("dependency_map", { action: "record", nodes: [{
			id: "schedule", path: "/app/schedule.xlsx", location: "Activities",
			status: "understood", tier: 4, evidence: "Issued durations in Activities",
		}] });
		assert.match(agent.gate("write").reason, /capacity\.pdf/);
		assert.doesNotMatch(agent.gate("write").reason, /unused\.txt/);
		await assert.rejects(agent.call("dependency_map", {
			action: "finish", reason: "sufficient_evidence",
		}), /Classify/);
		await assert.rejects(agent.call("dependency_map", { action: "record", nodes: [{
			id: "limits", path: "/app/capacity.pdf", location: "Appendix A",
			status: "needs_reference", question: "  ",
		}] }), /unresolved question/);
		await agent.call("dependency_map", { action: "record", nodes: [{
			id: "limits", path: "/app/capacity.pdf", location: "Appendix A",
			status: "needs_reference", question: "Which revision sets the limits?",
		}] });
		assert.equal(agent.gate("write"), undefined);
		assert.equal(agent.gate("solve_schedule", { action: "solve" }), undefined);
		assert.equal(agent.gate("verify_table"), undefined);
	});

	await test("a brief-only task still records sources and opens EXP 4", async () => {
		await writeFile(process.env.PATH_INPUT_CATALOG, JSON.stringify({ status: "ok", files: [] }));
		const agent = extension();
		await agent.call("path_checkpoint", {
			action: "record_intake", sources: [], source_note: "All requirements are in the brief.",
			requirements: requirement, outputs,
		});
		assert.match(agent.gate("write").reason, /dependency_map/);
		await agent.call("dependency_map", { action: "inspect" });
		assert.equal(agent.gate("write"), undefined);
		assert.equal(agent.settle(), undefined);
	});

	await test("repair uses the confirmed first-pass notes without a second intake requirement", () => {
		process.env.PATH_INTAKE_REQUIRED = "0";
		const agent = extension();
		assert.equal(agent.gate("write"), undefined);
		assert.equal(agent.settle(), undefined);
	});

	await test("one requirement update preserves the other rows and the intake across registration", async () => {
		process.env.PATH_INTAKE_REQUIRED = "1";
		process.env.PATH_REQUIREMENTS_STATE = path.join(dir, "requirements.json");
		const agent = extension();
		const intake = {
			action: "record_intake",
			sources: [{ path: "/app/schedule.xlsx", contents: "Issued schedule" }],
			requirements: [...requirement, { requirement: "Stay under the crane limit", source: "capacity p. 2" }],
			outputs,
		};
		await agent.call("path_checkpoint", intake);
		const readRows = async agent => data(await agent.call("path_checkpoint", { action: "read", doc: "requirements" })).requirements;
		const original = await readRows(agent);
		assert.deepEqual(original.map(row => row.id), ["R1", "R2"]);
		await assert.rejects(agent.call("path_checkpoint", { action: "update_requirement", requirement_id: "R1", status: "verified" }), /evidence/);
		await assert.rejects(agent.call("path_checkpoint", { action: "update_requirement", requirement_id: "R9", status: "blocked" }), /Unknown requirement/);
		await agent.call("path_checkpoint", {
			action: "update_requirement", requirement_id: "R1", status: "verified",
			deliverable: "output/schedule.csv#A2", evidence: "Reopened the saved row and checked the issued duration",
		});
		await agent.call("path_checkpoint", { action: "write_notes", notes: "Next: check crane allocation." });
		const resumed = extension();
		const rows = await readRows(resumed);
		assert.equal(rows[0].status, "verified");
		assert.deepEqual(rows[1], original[1]);
		assert.match(resumed.gate("write").reason, /dependency_map/);
		assert.doesNotMatch(resumed.gate("write").reason, /record_intake/);
		await assert.rejects(resumed.call("path_checkpoint", intake), /update_requirement/);
		await resumed.call("path_checkpoint", { action: "update_requirement", requirement_id: "R1", source: "issued addendum p. 3" });
		assert.equal((await readRows(resumed))[0].status, "pending");
		assert.equal((await readRows(resumed))[0].evidence, undefined);
		assert.deepEqual((await readRows(resumed))[1], original[1]);
	});

	await test("a fresh extension restores the intake gate, graph revisions, and pending reviews", async () => {
		await rm(process.env.PATH_REQUIREMENTS_STATE, { force: true });
		process.env.PATH_DEPENDENCY_STATE = path.join(dir, "dependency.json");
		await writeFile(process.env.PATH_INPUT_CATALOG, JSON.stringify({
			status: "ok", files: ["/app/schedule.xlsx", "/app/capacity.pdf"],
		}));
		const first = extension();
		await first.call("path_checkpoint", {
			action: "record_intake", requirements: requirement, outputs,
			sources: [{ path: "/app/schedule.xlsx", contents: "Issued activities" },
				{ path: "/app/capacity.pdf", contents: "Capacity limits" }],
		});
		const schedule = {
			id: "schedule", path: "/app/schedule.xlsx", location: "Activities", status: "understood",
			tier: 2, evidence: "Issued Activities table", affectedOutputs: ["output/schedule.csv"],
		};
		await first.call("dependency_map", { action: "record", nodes: [schedule] });
		const second = extension();
		assert.match(second.gate("write").reason, /capacity\.pdf/);
		assert.doesNotMatch(second.gate("write").reason, /schedule\.xlsx/);
		const cap = {
			id: "capacity", path: "/app/capacity.pdf", location: "p. 2", status: "understood",
			tier: 1, evidence: "Capacity table", interpretation: "Two cranes", revision: "A",
		};
		await second.call("dependency_map", { action: "record", nodes: [cap],
			links: [{ prerequisite: "capacity", dependent: "schedule", relation: "requires" }],
		});
		await second.call("dependency_map", { action: "record", reviewedOutputs: [{
			output: "output/schedule.csv", location: "saved file A2", sources: ["schedule", "capacity"],
		}] });
		await second.call("dependency_map", {
			action: "record", nodes: [{ ...cap, interpretation: "One crane", revision: "B" }],
		});
		const inspect = async agent => data(await agent.call("dependency_map", {
			action: "inspect", includeFiles: true, node: "capacity",
		}));
		const third = extension();
		const restored = await inspect(third);
		assert.deepEqual(restored, await inspect(second));
		assert.deepEqual(restored.pending_outputs, ["output/schedule.csv"]);
		assert.deepEqual(restored.reviewed_outputs, []);
		assert.equal(restored.node.revision, "B");
		assert.deepEqual(restored.revisions, [{ node: "capacity", previous: "Two cranes", current: "One crane" }]);
		assert.equal(restored.rounds, 2);
		assert.equal(third.gate("write"), undefined);
		await assert.rejects(third.call("dependency_map", { action: "finish", reason: "sufficient_evidence" }), /pending outputs/);
		await third.call("dependency_map", { action: "finish", reason: "budget" });
		assert.equal((await inspect(extension())).stop, "budget");
	});

	await test("a bounded investigation survives reset, and recording applies its evidence exactly once", async () => {
		await Promise.all([process.env.PATH_REQUIREMENTS_STATE, process.env.PATH_DEPENDENCY_STATE].map(p => rm(p, { force: true })));
		const source = "/app/issued.txt";
		await writeFile(process.env.PATH_INPUT_CATALOG, JSON.stringify({
			status: "ok", files: ["/app/schedule.xlsx", source],
		}));
		const agent = extension();
		await agent.call("path_checkpoint", {
			action: "record_intake", requirements: requirement, outputs,
			sources: [{ path: "/app/schedule.xlsx", contents: "Activities" }],
		});
		const question = { id: "cranes", path: "/app/schedule.xlsx", location: "Activities A2",
			status: "needs_reference", question: "How many cranes are available?", affectedOutputs: ["output/schedule.csv"] };
		await agent.call("dependency_map", { action: "record", nodes: [question] });
		const child = investigator("Scope: east wing. Issued crane limit: one crane. Revision B.", {
			status: "resolved", candidate: 1, location: "Table 3, row East", scope: "east wing",
			revision: "B", evidence: "Issued crane limit: one crane", finding: "Use one crane in the east wing",
		});
		await assert.rejects(agent.call("investigate_reference", {
			node_id: "cranes", candidates: [{ path: "/app/not-in-catalog.txt" }],
		}, child), /inventory/);
		assert.equal(child.reads.length, 0);
		const proposal = data(await agent.call("investigate_reference", {
			node_id: "cranes", candidates: [{ path: source }],
		}, child));
		assert.equal(child.reads.length, 1);
		assert.equal(child.reads[0].name, "read");
		assert.equal(child.requests.length, 1);
		assert.equal(child.requests[0].context.messages.length, 1);
		assert.equal(child.requests[0].context.tools, undefined);
		assert.match(JSON.stringify(child.requests[0].context.messages), /How many cranes/);
		assert.equal(data(await agent.call("dependency_map", { action: "inspect", node: "cranes" })).node.status, "needs_reference");
		const resumed = extension();
		const before = data(await resumed.call("dependency_map", { action: "inspect" }));
		assert.equal(before.pending_investigations[0].id, proposal.id);
		await assert.rejects(resumed.call("dependency_map", {
			action: "finish", reason: "sufficient_evidence",
		}), /pending investigations/);
		await resumed.call("record_findings", { investigation_id: proposal.id, tier: 2 });
		const again = extension();
		const after = data(await again.call("dependency_map", { action: "inspect", node: "cranes" }));
		assert.equal(after.node.status, "understood");
		assert.match(after.node.evidence, /issued\.txt.*one crane/);
		assert.deepEqual(after.pending_outputs, ["output/schedule.csv"]);
		assert.equal(after.pending_investigations.length, 0);
		assert.equal(after.links[0].dependent, "cranes");
		assert.equal(data(await again.call("record_findings", { investigation_id: proposal.id, tier: 2 })).already_recorded, true);
		assert.equal(data(await again.call("dependency_map", { action: "inspect" })).rounds, after.rounds);

		const second = { ...question, id: "other-cranes", question: "What is the backup crane limit?" };
		await again.call("dependency_map", { action: "record", nodes: [second] });
		const unsupported = investigator("Only one crane is issued.", {
			status: "resolved", candidate: 1, location: "Table 3", evidence: "A second crane is issued", finding: "Two cranes",
		});
		await assert.rejects(again.call("investigate_reference", {
			node_id: "other-cranes", candidates: [{ path: source }],
		}, unsupported), /not found/);
		const stale = data(await again.call("investigate_reference", {
			node_id: "other-cranes", candidates: [{ path: source }],
		}, child));
		await again.call("dependency_map", { action: "record", nodes: [{ ...second, question: "Which document supersedes the limit?" }] });
		await assert.rejects(again.call("record_findings", { investigation_id: stale.id, tier: 2 }), /changed/);
	});
} finally {
	await Promise.all(["brief.md", "catalog.json", "work-notes.md", "requirements.json", "dependency.json"]
		.map(name => rm(path.join(dir, name), { force: true })));
	await rmdir(dir);
}
