import { fileURLToPath } from "node:url";
import { Type } from "typebox";
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";
import { runLocalTool } from "./local-tool.ts";

const script = fileURLToPath(new URL("./document_reader.py", import.meta.url));
const coordinate = Type.Number({ minimum: 0, maximum: 1 });

export function registerDocumentReader(pi: ExtensionAPI, read: (path: string) => Promise<Buffer>) {
	pi.registerTool({
		name: "read_document_view",
		label: "Read document view",
		description: "Read PDF layout text or see a drawing overview/crop. Detail boxes are [left, top, right, bottom] normalized to the displayed overview. A text result with needs_visual requires an image view.",
		promptSnippet: "Read layout-preserving PDF text or focused drawing regions with their original source locations",
		promptGuidelines: [
			"For digital PDF prose and tables, start with text. Retain the value, row, header, unit, and source page. Use a crop when associations or footnotes are unclear.",
			"For drawings or scans, start with the overview. Use detail crops for small symbols or leader lines. Match objects by their original sheet positions across overlapping crops.",
		],
		parameters: Type.Object({
			path: Type.String({ description: "Path to a task PDF, PNG, JPEG, or WebP" }),
			mode: Type.Union([Type.Literal("text"), Type.Literal("overview"), Type.Literal("detail")]),
			page: Type.Optional(Type.Integer({ minimum: 1, description: "One-based PDF page, default 1" })),
			box: Type.Optional(Type.Array(coordinate, { minItems: 4, maxItems: 4 })),
		}),
		executionMode: "sequential",
		async execute(_id, args, signal) {
			const file = (await read(args.path)).toString("base64");
			const { png, ...source } = await runLocalTool<{png?: string; [key: string]: unknown}>(script, { ...args, file }, signal);
			const metadata = { type: "text" as const, text: JSON.stringify(source) };
			return {
				content: png ? [metadata, { type: "image" as const, data: png, mimeType: "image/png" }] : [metadata],
				details: undefined,
			};
		},
	});
}
