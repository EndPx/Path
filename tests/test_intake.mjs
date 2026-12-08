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
		call: (toolName, args) => tools.get(toolName).execute("fixture", args),
		gate: (toolName, input = {}) => hooks.get("tool_call")?.({ toolName, input }),
		settle: () => hooks.get("agent_before_settle")?.({
			outcome: "completed", context: { canContinue: false },
		}),
	};
}

const requirement = [{ requirement: "Use issued durations", source: "brief" }];
const outputs = [{ target: "output/schedule.csv", expectation: "One row per activity" }];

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
		assert.match(notes, /Use issued durations \(source: brief\)/);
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
} finally {
	await Promise.all(["brief.md", "catalog.json", "work-notes.md"]
		.map(name => rm(path.join(dir, name), { force: true })));
	await rmdir(dir);
}
