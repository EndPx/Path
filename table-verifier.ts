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
		description: "Check a CSV/XLSX table or an exact ZIP member using source-derived precedence, concurrent resource capacity, per-period budgets, totals, one coincident-demand scenario, or a delayed cumulative present value factor.",
		promptSnippet: "Check calculation and scheduling constraints against the candidate and final exported tables",
		promptGuidelines: [
			"Use bash to execute and record calculations. Establish check inputs independently from the original instruction and project files.",
			"For an applicable plant power check, independently derive the inputs for one peak scenario from the project sources, including the effective COP, fan curve fraction, pump pressure drop, and coincident demand limit. Do not infer these inputs from the candidate's power outputs. Supply values in the requested units. Use this check only when its equations match the source basis.",
			"For a delayed present value check, pick the two cumulative factors from the same source series and base date. The reportedCell is the actual factor cell in the final workbook. Give the source table, series and years in sourceLocation.",
			"For an applicable schedule capacity check, use the final interval table and a separate project source table of limits. Group overlapping demands by the resource identity in the brief. Use the same demand units for the candidate and limit columns.",
			"For a daily water or other per-period budget, sum actual quantities from an exported table with explicit period labels and compare to the source limits. Validate any interval split using the project basis.",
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
					kind: Type.Literal("concurrent_capacity"), capacities: table,
					resource: name, start: name, finish: name, demand: name,
					limitResource: name, limit: name, unit: name,
				}),
				Type.Object({
					kind: Type.Literal("period_budget"), capacities: table,
					period: name, quantity: name, limitPeriod: name, limit: name, unit: name,
				}),
				Type.Object({
					kind: Type.Literal("sum"), column: name, expected: name,
					tolerance: Type.Optional(name), sourceLocation: name,
				}),
				Type.Object({
					kind: Type.Literal("peak_power"),
					row: Type.Integer({ minimum: 1, description: "One exact row of the reported off-design scenario" }),
					columns: Type.Object({ chiller: name, fan: name, pump: name, total: name }),
					chiller: Type.Object({ thermalLoadKw: name, effectiveCop: name }),
					fan: Type.Object({
						activeCount: Type.Integer({ minimum: 0 }), shaftKwPerFan: name,
						powerFraction: name, driveEfficiency: name,
					}),
					pump: Type.Object({
						flowM3S: name, pressureDropPa: name, combinedEfficiency: name,
					}),
					limitKw: name, limitSource: name, sourceLocation: name,
					tolerance: Type.Optional(Type.String({ description: "Absolute kW tolerance for reported values only" })),
				}),
				Type.Object({
					kind: Type.Literal("present_value"),
					reportedCell: Type.String({ pattern: "^[A-Za-z]{1,3}[1-9][0-9]{0,4}$" }),
					studyCumulative: name, delayCumulative: name,
					tolerance: Type.Optional(name), sourceLocation: name,
				}),
			]),
		}),
		executionMode: "sequential",
		async execute(_id, args, signal) {
			const candidate_data = (await read(args.candidate.path)).toString("base64");
			const source = args.rule.kind === "precedence" ? args.rule.dependencies
				: (args.rule.kind === "concurrent_capacity" || args.rule.kind === "period_budget") ? args.rule.capacities
				: undefined;
			const source_data = source ? (await read(source.path)).toString("base64") : undefined;
			const result = await runLocalTool(script, { ...args, candidate_data, source_data }, signal);
			return { content: [{ type: "text", text: JSON.stringify(result) }], details: undefined };
		},
	});
}
