import { Type, type Static } from "typebox";
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";
import { randomUUID } from "node:crypto";
import { investigateReference, referenceCandidate, type ReferenceFinding } from "./reference-investigation.ts";
import { loadTaskState, saveTaskState } from "./task-state.ts";

const MAX_ROUNDS = 8;
const MAX_INVESTIGATIONS = 12;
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
type Investigation = {
	id: string;
	node_id: string;
	questionVersion: string;
	finding: ReferenceFinding;
	recorded?: true;
};
type Snapshot = {
	files: [string, Static<typeof status>][];
	inventoryPaths?: string[];
	inventoryUnavailable: boolean;
	nodes: [string, Static<typeof node>][];
	links: [string, Static<typeof link>][];
	pending: string[];
	reviewed: [string, Static<typeof outputReview>][];
	revisions: Revision[];
	investigations?: Investigation[];
	rounds: number;
	stop?: Static<typeof parameters>["reason"];
};

export function registerDependencyMap(
	pi: ExtensionAPI, inventory: () => Promise<string[]>, intakeSources: () => string[] | undefined = () => undefined,
	stateFile?: string,
) {
	const saved = loadTaskState<Snapshot>(stateFile);
	let files = saved ? new Map(saved.files) : undefined;
	let inventoryPaths = saved?.inventoryPaths;
	let inventoryUnavailable = saved?.inventoryUnavailable ?? false;
	let nodes = new Map(saved?.nodes);
	let links = new Map(saved?.links);
	let pending = new Set(saved?.pending);
	let reviewed = new Map(saved?.reviewed);
	let revisions = saved?.revisions ?? [];
	let investigations = saved?.investigations ?? [];
	let rounds = saved?.rounds ?? 0;
	let stop = saved?.stop;
	const persist = (changes: Partial<Snapshot>) => saveTaskState<Snapshot>(stateFile, {
		files: [...(files ?? [])], inventoryPaths, inventoryUnavailable, nodes: [...nodes], links: [...links],
		pending: [...pending], reviewed: [...reviewed], revisions, investigations, rounds, stop, ...changes,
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
		pending_investigations: investigations
			.filter(item => !item.recorded && item.questionVersion === JSON.stringify(nodes.get(item.node_id)))
			.map(({ id, node_id, finding }) => ({ id, node_id, finding })),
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
			"For a focused unresolved question, inspect pending investigations first. Use investigate_reference with its node ID and up to three relevant inventory sources. Review the proposed evidence and use record_findings to apply it.",
			"Use sufficient_evidence once pending output checks are closed. Record no_progress or budget if unresolved work remains. Keep unresolved conflicts and missing evidence visible. Continue assembling the deliverable using sufficient evidence.",
		],
		parameters,
		executionMode: "sequential",
		execute: (_id, args, signal) => executeMap(args, signal),
	});

	pi.registerTool({
		name: "investigate_reference",
		label: "Investigate an open reference",
		description: "Read up to three selected inventory sources for one open dependency question in a separate read-only model context. Saves findings for review, including across EoCC resets.",
		parameters: Type.Object({
			node_id: id,
			candidates: Type.Array(referenceCandidate, { minItems: 1, maxItems: 3 }),
		}),
		executionMode: "sequential",
		async execute(_id, args, signal, _onUpdate, ctx) {
			if (stop) throw new Error("The dependency map is closed");
			const subject = nodes.get(args.node_id);
			if (!subject?.question?.trim() || !["needs_reference", "conflict"].includes(subject.status)) {
				throw new Error("Record an open dependency question before investigating it");
			}
			const questionVersion = JSON.stringify(subject);
			const allowed = new Set(inventoryPaths ?? await inventory());
			if (args.candidates.some(candidate => !allowed.has(candidate.path))) {
				throw new Error("Investigate only exact source paths from the task inventory");
			}
			const existing = investigations.find(item => item.questionVersion === questionVersion && !item.recorded);
			if (existing) return result({ id: existing.id, node_id: existing.node_id, finding: existing.finding });
			if (investigations.length >= MAX_INVESTIGATIONS) throw new Error("Reference investigation budget reached");
			const finding = await investigateReference({
				id: subject.id, path: subject.path, location: subject.location, scope: subject.scope,
				revision: subject.revision, question: subject.question,
			}, args.candidates, ctx, signal);
			signal?.throwIfAborted();
			const proposal: Investigation = { id: `ref-${randomUUID()}`, node_id: subject.id, questionVersion, finding };
			const next = [...investigations, proposal];
			await persist({ investigations: next });
			investigations = next;
			return result({ id: proposal.id, node_id: proposal.node_id, finding });
		},
	});

	pi.registerTool({
		name: "record_findings",
		label: "Record investigation findings",
		description: "Apply a saved investigation to the dependency map after reviewing the evidence. Supply the origin's tier if it is resolved and has no tier. The tool invalidates affected deliverable reviews.",
		parameters: Type.Object({
			investigation_id: id,
			tier: Type.Optional(Type.Integer({ minimum: 1, maximum: 4 })),
		}),
		executionMode: "sequential",
		async execute(_id, args, signal) {
			const saved = investigations.find(item => item.id === args.investigation_id);
			if (!saved) throw new Error("Unknown investigation ID. Inspect dependency_map for pending findings.");
			if (saved.recorded) return result({ already_recorded: true, investigation_id: saved.id });
			if (stop) throw new Error("The dependency map is closed");
			const subject = nodes.get(saved.node_id);
			if (!subject || JSON.stringify(subject) !== saved.questionVersion) {
				throw new Error("The dependency question changed. Investigate the current version.");
			}
			const finding = saved.finding;
			const applied = { ...subject, interpretation: finding.finding };
			const updates: Static<typeof node>[] = [applied];
			const edges: Static<typeof link>[] = [];
			if (finding.source) {
				const tier = args.tier ?? subject.tier;
				if (!tier) throw new Error("Record a tier for the resolved origin based on its prerequisites");
				if (nodes.has(saved.id)) throw new Error("Investigation ID already names another dependency region");
				applied.status = "understood";
				applied.tier = tier;
				applied.evidence = `${finding.source.path}: ${finding.evidence}`.slice(0, 800);
				updates.push({
					id: saved.id, path: finding.source.path, location: finding.location!,
					status: "understood", evidence: finding.evidence, scope: finding.scope, revision: finding.revision,
				});
				edges.push({ prerequisite: saved.id, dependent: subject.id, relation: "requires" });
			} else {
				applied.status = finding.status === "conflict" || subject.status === "conflict" ? "conflict" : "needs_reference";
			}
			return executeMap({ action: "record", nodes: updates, links: edges }, signal, saved.id);
		},
	});

	async function executeMap(args: Static<typeof parameters>, signal?: AbortSignal, investigationId?: string) {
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
				const paths = initialFiles.map(([path]) => path);
				await persist({ files: initialFiles, inventoryPaths: paths, inventoryUnavailable: unavailable });
				files = new Map(initialFiles);
				inventoryPaths = paths;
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
				if (!stop && args.reason === "sufficient_evidence" && summary().pending_investigations.length) {
					throw new Error("Review and record pending investigations before closing with sufficient_evidence");
				}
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
			const nextInvestigations = investigationId
				? investigations.map(item => item.id === investigationId ? { ...item, recorded: true as const } : item)
				: investigations;
			if (same(files, nextFiles) && same(nodes, nextNodes) && same(links, nextLinks) &&
					pending.size === nextPending.size && [...pending].every(v => nextPending.has(v))) {
				if (investigationId) {
					await persist({ investigations: nextInvestigations });
					investigations = nextInvestigations;
					return result(summary());
				}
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
				investigations: nextInvestigations,
			});
			files = nextFiles;
			nodes = nextNodes;
			links = nextLinks;
			pending = nextPending;
			reviewed = nextReviewed;
			revisions = nextRevisions;
			investigations = nextInvestigations;
			rounds = nextRounds;
			stop = nextStop;
			return result(summary());
	}
	return { started: () => files !== undefined, missingIntake };
}
