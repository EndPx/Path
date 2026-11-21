import { fileURLToPath } from "node:url";
import { Type } from "typebox";
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";
import { runLocalTool } from "./local-tool.ts";

const script = fileURLToPath(new URL("./verify_table.py", import.meta.url));
const name = Type.String({ minLength: 1 });
const table = Type.Object({
	path: name,
	member: Type.Optional(Type.String({ description: "Exact CSV/XLSX member for a ZIP path" })),
	sheet: Type.Optional(Type.String({ description: "Exact Excel sheet name" })),
	headerRow: Type.Optional(Type.Integer({ minimum: 1 })),
});

export function registerTableVerifier(pi: ExtensionAPI, read: (path: string) => Promise<Buffer>) {
	pi.registerTool({
		name: "verify_table",
		label: "Verify engineering table",
		description: "Check a CSV/XLSX table or an exact ZIP member using source-derived finish-to-start dependencies or a numeric total. Checks use source units and one numeric time basis.",
		promptSnippet: "Check calculation and scheduling constraints against the candidate and final exported tables",
		promptGuidelines: [
			"Use bash to execute and record calculations. Establish check inputs independently from the original instruction and project files.",
			"Apply a relevant check to the candidate and reopen the actual final file or ZIP member. Use specific failures to make a focused repair and check again. Report unsupported or unchecked properties separately.",
		],
		parameters: Type.Object({
			candidate: table,
			rule: Type.Union([
				Type.Object({
					kind: Type.Literal("precedence"), dependencies: table,
					id: name, start: name, finish: name, predecessor: name, successor: name,
				}),
				Type.Object({
					kind: Type.Literal("sum"), column: name, expected: name,
					tolerance: Type.Optional(name), sourceLocation: name,
				}),
			]),
		}),
		executionMode: "sequential",
		async execute(_id, args, signal) {
			const candidate_data = (await read(args.candidate.path)).toString("base64");
			const source_data = args.rule.kind === "precedence"
				? (await read(args.rule.dependencies.path)).toString("base64")
				: undefined;
			const result = await runLocalTool(script, { ...args, candidate_data, source_data }, signal);
			return { content: [{ type: "text", text: JSON.stringify(result) }], details: undefined };
		},
	});
}
