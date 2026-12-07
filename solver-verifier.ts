import { fileURLToPath } from "node:url";
import { posix } from "node:path";
import { Type } from "typebox";
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";
import { runLocalTool } from "./local-tool.ts";

const checker = fileURLToPath(new URL("./verify_solver_example.py", import.meta.url));
const name = Type.String({ minLength: 1, maxLength: 120 });

interface ExampleExecution {
	exit_code: number;
	output?: string;
	timed_out?: boolean;
	truncated?: boolean;
}

type RunExample = (runner: string, cwd: string | undefined, seconds: number) => Promise<ExampleExecution>;

export function registerSolverVerifier(pi: ExtensionAPI, runExample: RunExample) {
	pi.registerTool({
		name: "verify_solver_example",
		label: "Verify solver against a worked example",
		description: "Run a task-local Python example with the candidate solver. Its only output must be a JSON object keyed by metric, with {value, unit} for each metric. Compare the executed results to explicit source values.",
		promptSnippet: "Verify a solver on the project's worked example before running the full analysis",
		promptGuidelines: [
			"When the task inputs supply a verification example, write a small runner that imports the solver used for the main design. Have it report computed values only, with units and the source's load basis.",
			"Supply the expected values and absolute tolerances separately using the task's own example and its source location. Run this check before the full analysis or optimization. If a metric fails, repair the solver and rerun the example before relying on it. Report unresolved checks.",
		],
		parameters: Type.Object({
			runner: Type.String({ minLength: 1, maxLength: 512, description: "Exact path to the example runner .py in the task workspace" }),
			cwd: Type.Optional(Type.String({ minLength: 1, maxLength: 512 })),
			sourceLocation: Type.String({ minLength: 1, maxLength: 512 }),
			metrics: Type.Array(Type.Object({
				key: name,
				unit: name,
				expected: Type.String({ minLength: 1, maxLength: 64 }),
				tolerance: Type.String({ minLength: 1, maxLength: 64, description: "Nonnegative absolute tolerance in the same unit. Use 0 for exact counts." }),
			}), { minItems: 1, maxItems: 12 }),
			timeoutSec: Type.Optional(Type.Integer({ minimum: 1, maximum: 60 })),
		}),
		executionMode: "sequential",
		async execute(_id, args, signal) {
			if (signal?.aborted) throw new Error("aborted");
			if (posix.extname(args.runner) !== ".py" || /[\0\r\n]/.test(args.runner + (args.cwd ?? ""))) {
				throw new Error("Choose a task-local Python runner and working directory");
			}
			const execution = await runExample(args.runner, args.cwd, args.timeoutSec ?? 30);
			const report = await runLocalTool(checker, { ...args, execution }, signal);
			return { content: [{ type: "text", text: JSON.stringify(report) }], details: undefined };
		},
	});
}
