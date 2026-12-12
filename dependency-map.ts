import { Type, type Static } from "typebox";
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";
import { loadTaskState, saveTaskState } from "./task-state.ts";

const MAX_ROUNDS = 8;
const id = Type.String({ minLength: 1, maxLength: 100 });
const path = Type.String({ minLength: 1, maxLength: 1024 });
const context = Type.String({ minLength: 1, maxLength: 800 });
const status = Type.Union([
	Type.Literal("uninspected"), Type.Literal("relevant"), Type.Literal("needs_reference"),
	Type.Literal("understood"), Type.Literal("conflict"), Type.Literal("out_of_scope"),
	Type.Literal("inaccessible"),
]);
const file = Type.Object({ path, status });
const node = Type.Object({
	id, path, location: context, status,
	tier: Type.Optional(Type.Integer({ minimum: 1, maximum: 4 })),
	question: Type.Optional(context), evidence: Type.Optional(context),
	interpretation: Type.Optional(context), scope: Type.Optional(context),
	revision: Type.Optional(context), affectedOutputs: Type.Optional(Type.Array(context, { maxItems: 12 })),
});
const link = Type.Object({
	prerequisite: id, dependent: id,
	relation: Type.Union([Type.Literal("requires"), Type.Literal("supersedes")]),
});
const outputReview = Type.Object({
	output: context, location: context,
	sources: Type.Array(id, { minItems: 1, maxItems: 8 }),
});
const parameters = Type.Object({
	action: Type.Union([Type.Literal("inspect"), Type.Literal("record"), Type.Literal("finish")]),
	includeFiles: Type.Optional(Type.Boolean()), node: Type.Optional(id),
	files: Type.Optional(Type.Array(file, { maxItems: 100 })),
	nodes: Type.Optional(Type.Array(node, { maxItems: 20 })),
	links: Type.Optional(Type.Array(link, { maxItems: 30 })),
	removeLinks: Type.Optional(Type.Array(link, { maxItems: 30 })),
	reviewedOutputs: Type.Optional(Type.Array(outputReview, { maxItems: 20 })),
	reason: Type.Optional(Type.Union([Type.Literal("sufficient_evidence"), Type.Literal("no_progress"), Type.Literal("budget")])),
});

type Revision = { node: string; previous: string; current: string | undefined };
type Snapshot = {
	files: [string, Static<typeof status>][];
	inventoryUnavailable: boolean;
	nodes: [string, Static<typeof node>][];
	links: [string, Static<typeof link>][];
	pending: string[];
	reviewed: [string, Static<typeof outputReview>][];
	revisions: Revision[];
	rounds: number;
	stop?: Static<typeof parameters>["reason"];
};

export function registerDependencyMap(
	pi: ExtensionAPI, inventory: () => Promise<string[]>, intakeSources: () => string[] | undefined = () => undefined,
	stateFile?: string,
) {
	const saved = loadTaskState<Snapshot>(stateFile);
	let files = saved ? new Map(saved.files) : undefined;
	let inventoryUnavailable = saved?.inventoryUnavailable ?? false;
	let nodes = new Map(saved?.nodes);
	let links = new Map(saved?.links);
	let pending = new Set(saved?.pending);
	let reviewed = new Map(saved?.reviewed);
	let revisions = saved?.revisions ?? [];
	let rounds = saved?.rounds ?? 0;
	let stop = saved?.stop;
	const persist = (changes: Partial<Snapshot>) => saveTaskState<Snapshot>(stateFile, {
		files: [...(files ?? [])], inventoryUnavailable, nodes: [...nodes], links: [...links],
		pending: [...pending], reviewed: [...reviewed], revisions, rounds, stop, ...changes,
	});
	const missingIntake = () => {
		const classified = new Set([...nodes.values()]
			.filter(n => (n.status === "needs_reference" && n.question?.trim()) ||
				(n.tier !== undefined && n.evidence?.trim() && ["understood", "relevant"].includes(n.status)))
			.map(n => n.path));
		return (intakeSources() ?? []).filter(source => !classified.has(source));
	};
	const result = (value: object) => ({content: [{type: "text" as const, text: JSON.stringify(value)}], details: undefined});
	const summary = () => ({
		rounds, remaining_rounds: MAX_ROUNDS - rounds, stop, intake_missing: missingIntake(),
		open: [...nodes.values()].filter(n => ["needs_reference", "conflict", "inaccessible"].includes(n.status))
			.map(n => ({id:n.id, path:n.path, question:n.question, status:n.status})),
		tiers: [...nodes.values()].map(n => ({id:n.id, path:n.path, tier:n.tier, status:n.status})),
		links: [...links.values()],
		pending_outputs: [...pending],
		reviewed_outputs: [...reviewed.values()],
	});

	pi.registerTool({
		name: "dependency_map",
		label: "Cross-file dependency map",
		description: "Inspect, update, or close the task-local tier map. Record a round after reading evidence. Links point from prerequisites to dependent regions and may branch or cycle.",
		promptSnippet: "Keep a provisional tier map and follow source references for unresolved task questions",
		promptGuidelines: [
			"After recording the intake with path_checkpoint, call dependency_map inspect and record. For each recorded source, use a node at its exact path with a provisional tier and evidence, or needs_reference and a concrete unresolved question.",
			"Use Tier 1 for foundational sources and higher tiers, up to Tier 4, for decisions that depend on preceding sources. Tier follows evidence and can differ from file order. Record applicable links as you find them.",
			"For later rounds choose a consequential open question, follow the applicable file reference, check scope and revision, then return to the original region. Record evidence and links. Use removeLinks to retract a relationship that new evidence disproves. Reopen affected outputs after recording a source change. For each reviewedOutputs record, provide the pending output name, its exact location in the saved deliverable, and the IDs of the source regions you used.",
			"Use sufficient_evidence once pending output checks are closed. Record no_progress or budget if unresolved work remains. Keep unresolved conflicts and missing evidence visible. Continue assembling the deliverable using sufficient evidence.",
		],
		parameters,
		executionMode: "sequential",
		async execute(_id, args, signal) {
			if (signal?.aborted) throw new Error("Operation aborted");
			if (!files) {
				let initialFiles: Snapshot["files"] = [];
				let unavailable = false;
				try {
					initialFiles = (await inventory()).map(p => [p, "uninspected"]);
				} catch {
					unavailable = true;
				}
				if (signal?.aborted) throw new Error("Operation aborted");
				await persist({ files: initialFiles, inventoryUnavailable: unavailable });
				files = new Map(initialFiles);
				inventoryUnavailable = unavailable;
			}
			if (signal?.aborted) throw new Error("Operation aborted");
			if (args.action === "inspect") {
				return result({...summary(), inventory_unavailable: inventoryUnavailable,
					files: args.includeFiles ? [...files].map(([path, status]) => ({path,status})) : undefined,
					node: args.node ? nodes.get(args.node) : undefined,
					revisions: args.node ? revisions.filter(r => r.node === args.node) : undefined});
			}
			if (args.action === "finish") {
				if (missingIntake().length) throw new Error("Classify the recorded intake sources before closing the map");
				if (!args.reason) throw new Error("Specify why the investigation is finished");
				if (!stop && args.reason === "sufficient_evidence" && pending.size) {
					throw new Error("Reopen pending outputs and record their evidence before closing with sufficient_evidence");
				}
				if (!stop) {
					await persist({ stop: args.reason });
					stop = args.reason;
				}
				return result(summary());
			}
			if (stop) return result(summary());

			const nextFiles = new Map(files);
			const nextNodes = new Map(nodes);
			const nextLinks = new Map(links);
			const nextPending = new Set(pending);
			const nextReviewed = new Map(reviewed);
			const newRevisions = [];
			const changedRegions = new Set<string>();
			for (const f of args.files ?? []) nextFiles.set(f.path, f.status);
			for (const record of args.nodes ?? []) {
				if ((record.status === "needs_reference" || record.status === "conflict") && !record.question?.trim()) {
					throw new Error("Record the unresolved question on a region needing a reference or conflict resolution");
				}
				if (record.status === "understood" && !record.evidence?.trim()) {
					throw new Error("Record source evidence for an understood region");
				}
				const old = nextNodes.get(record.id);
				if (old?.interpretation && old.interpretation !== record.interpretation) {
					newRevisions.push({node:record.id, previous:old.interpretation, current:record.interpretation});
				}
				if (!old || old.interpretation !== record.interpretation || old.scope !== record.scope ||
						old.revision !== record.revision || old.status !== record.status || old.evidence !== record.evidence ||
						old.path !== record.path || old.location !== record.location ||
						JSON.stringify(old.affectedOutputs ?? []) !== JSON.stringify(record.affectedOutputs ?? [])) {
					changedRegions.add(record.id);
				}
				if (!nextFiles.has(record.path)) nextFiles.set(record.path, "uninspected");
				nextNodes.set(record.id, record);
			}
			for (const edge of args.removeLinks ?? []) {
				if (nextLinks.delete(JSON.stringify([edge.prerequisite, edge.dependent, edge.relation]))) {
					changedRegions.add(edge.dependent);
				}
			}
			for (const edge of args.links ?? []) {
				if (!nextNodes.has(edge.prerequisite) || !nextNodes.has(edge.dependent)) {
					throw new Error("Record both linked regions before connecting them");
				}
				const key = JSON.stringify([edge.prerequisite, edge.dependent, edge.relation]);
				if (!nextLinks.has(key)) changedRegions.add(edge.dependent);
				nextLinks.set(key, edge);
			}
			// Visit each affected region once, including when references form a cycle.
			const changedOutputs = new Set<string>();
			for (const region of changedRegions) {
				for (const out of nodes.get(region)?.affectedOutputs ?? []) changedOutputs.add(out);
				for (const out of nextNodes.get(region)?.affectedOutputs ?? []) changedOutputs.add(out);
				for (const review of reviewed.values()) {
					if (review.sources.includes(region)) changedOutputs.add(review.output);
				}
				for (const edge of nextLinks.values()) {
					if (edge.relation === "requires" && edge.prerequisite === region) changedRegions.add(edge.dependent);
				}
			}
			for (const output of changedOutputs) {
				nextPending.add(output);
				nextReviewed.delete(output);
			}
			for (const review of args.reviewedOutputs ?? []) {
				if (!nextPending.has(review.output) || changedOutputs.has(review.output)) {
					throw new Error("Record source changes first, then reopen a pending output to review it");
				}
				if (!review.location.trim() || !review.sources.length ||
					review.sources.some(source => nextNodes.get(source)?.status !== "understood")) {
					throw new Error("Supply the saved output location and understood source regions");
				}
				if (!review.sources.some(source => nextNodes.get(source)?.affectedOutputs?.includes(review.output))) {
					throw new Error("Link at least one cited source region to the reviewed output");
				}
				nextPending.delete(review.output);
				nextReviewed.set(review.output, review);
			}
			// shortcut: cap a task-local map, split future investigations by decision if this is too small.
			if (nextFiles.size > 600 || nextNodes.size > 100 || nextLinks.size > 200) {
				throw new Error("Map limit reached. Focus on outstanding decisions or finish with the budget reason.");
			}
			const canonical = (value: unknown) => JSON.stringify(value, (_key, item) =>
				item && typeof item === "object" && !Array.isArray(item)
					? Object.fromEntries(Object.entries(item).sort(([a], [b]) => a.localeCompare(b)))
					: item);
			const same = (before: Map<string, unknown>, after: Map<string, unknown>) =>
				before.size === after.size && [...before].every(([key, val]) => canonical(val) === canonical(after.get(key)));
			if (same(files, nextFiles) && same(nodes, nextNodes) && same(links, nextLinks) &&
					pending.size === nextPending.size && [...pending].every(v => nextPending.has(v))) {
				if (!missingIntake().length) {
					await persist({ stop: "no_progress" });
					stop = "no_progress";
				}
				return result(summary());
			}
			const updatingIntake = missingIntake().length > 0;
			const nextRounds = rounds + (updatingIntake ? 0 : 1);
			const nextStop = nextRounds >= MAX_ROUNDS ? "budget" : undefined;
			const nextRevisions = [...revisions, ...newRevisions];
			await persist({
				files: [...nextFiles], nodes: [...nextNodes], links: [...nextLinks], pending: [...nextPending],
				reviewed: [...nextReviewed], revisions: nextRevisions, rounds: nextRounds, stop: nextStop,
			});
			files = nextFiles;
			nodes = nextNodes;
			links = nextLinks;
			pending = nextPending;
			reviewed = nextReviewed;
			revisions = nextRevisions;
			rounds = nextRounds;
			stop = nextStop;
			return result(summary());
		},
	});
	return { started: () => files !== undefined, missingIntake };
}
