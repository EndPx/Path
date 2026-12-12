import { fileURLToPath } from "node:url";
import { Type } from "typebox";
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";
import { runLocalTool } from "./local-tool.ts";

const script = fileURLToPath(new URL("./document_reader.py", import.meta.url));
type RenderedView = {
	image_b64: string;
	mime_type: "image/png" | "image/jpeg";
	[key: string]: unknown;
};

const coordinate = Type.Number({ minimum: 0, maximum: 1 });
const box = Type.Array(coordinate, { minItems: 4, maxItems: 4 });
const region = Type.Object({
	box,
	evidence: Type.String({ minLength: 1, maxLength: 240 }),
});

export function registerDocumentReader(pi: ExtensionAPI, read: (path: string) => Promise<Buffer>) {
	pi.registerTool({
		name: "read_document_view",
		label: "Read document view",
		description: "Read PDF text, a drawing overview, one detail crop, or compare selected crops after searching several candidate regions. Boxes are normalized [left, top, right, bottom].",
		promptSnippet: "Read layout-preserving PDF text or focused drawing regions with their original source locations",
		promptGuidelines: [
			"For digital PDF prose and tables, start with text. Retain the value, row, header, unit, and source page. Use a crop when associations or footnotes are unclear.",
			"For drawings or scans, start with the overview. Use detail crops for small symbols or leader lines. Match objects by their original sheet positions across overlapping crops.",
			"For an unresolved fact, use search_reread with at least two plausible regions and select the best one or two by index. Each candidate records why its region may contain the evidence.",
			"Integrate the selected observations with the overview. Match annotations to the correct object and record its sheet, region, and applicable revision. Keep unreadable or conflicting evidence open.",
		],
		parameters: Type.Object({
			path: Type.String({ description: "Path to a task PDF, PNG, JPEG, or WebP" }),
			mode: Type.Union([Type.Literal("text"), Type.Literal("overview"), Type.Literal("detail"), Type.Literal("search_reread")]),
			page: Type.Optional(Type.Integer({ minimum: 1, description: "One-based PDF page, default 1" })),
			box: Type.Optional(box),
			candidates: Type.Optional(Type.Array(region, { minItems: 2, maxItems: 6 })),
			selected: Type.Optional(Type.Array(Type.Integer({ minimum: 1, maximum: 6 }), { minItems: 1, maxItems: 2 })),
		}),
		executionMode: "sequential",
		async execute(_id, args, signal) {
			const { candidates, selected, ...view } = args;
			if (view.mode === "search_reread") {
				if (view.box || !candidates || !selected ||
					new Set(selected).size !== selected.length ||
					new Set(candidates.map(candidate => JSON.stringify(candidate.box))).size !== candidates.length ||
					selected.some(index => index > candidates.length)) {
					throw new Error("Provide distinct candidate regions and one or two unique, one-based indices");
				}
				const file = (await read(view.path)).toString("base64");
				const content: Array<{ type: "text"; text: string } |
					{ type: "image"; data: string; mimeType: string }> = [];
				for (const index of selected) {
					const candidate = candidates[index - 1];
					const { image_b64, mime_type, ...source } = await runLocalTool<RenderedView>(
						script, { ...view, mode: "detail", box: candidate.box, file }, signal,
					);
					content.push({ type: "text", text: JSON.stringify({ ...source, index, evidence: candidate.evidence }) });
					content.push({ type: "image", data: image_b64, mimeType: mime_type });
				}
				return { content, details: { candidates, selected } };
			}
			if (candidates || selected) throw new Error("Candidate regions belong to search_reread mode");
			const file = (await read(args.path)).toString("base64");
			const { image_b64, mime_type, ...source } = await runLocalTool<Partial<RenderedView>>(script, { ...view, file }, signal);
			const metadata = { type: "text" as const, text: JSON.stringify(source) };
			return {
				content: image_b64 && mime_type ? [metadata, { type: "image" as const, data: image_b64, mimeType: mime_type }] : [metadata],
				details: undefined,
			};
		},
	});
}
