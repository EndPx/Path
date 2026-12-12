import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";
import { writeSync } from "node:fs";

type Message = { role: string; content?: unknown };
type Request = { messages: Message[]; tools?: unknown[]; max_tokens?: number };
type Profile = { window: number; trigger: number; maxOutput: number };

const HANDOFF_FIELDS = [
  "requirements", "sources", "deliverables", "checks", "open_issues", "dead_ends", "reopen",
] as const;
const HANDOFF_BYTES = 16_000;
const HANDOFF_OUTPUT = 6_144;
const MIN_HANDOFF_OUTPUT = 1_024;
const CONTEXT_RESERVE = 2_048;
const HANDOFF_PROMPT = [
  "Pause engineering work. Produce ONLY a JSON object for a fresh conversation.",
  "Use these keys, each with an array of short strings: " + HANDOFF_FIELDS.join(", "),
  "Also include nonempty strings next_action and done_when. Keep the entire JSON under 12,000 bytes.",
  "Carry exact paths, document sections, units, applicable limits, and the latest corrections.",
  "Separate observations from assumptions. List actual changes and exact checks run with outcomes.",
  "Name dead ends to avoid, outstanding work, and how to reopen important or truncated evidence.",
  "State the next action and the condition for submitting the requested deliverables.",
  "The original task instruction and workspace will be available to the next conversation.",
].join("\n");
const RETRY_NUDGE = "\nThe previous handoff failed JSON validation. Return one JSON object with the requested fields.";

function bytes(text: string): number {
  return Buffer.byteLength(text, "utf8");
}

function emit(event: object) {
  // Pi redirects extension console output. Write directly to the private JSON pipe.
  writeSync(1, JSON.stringify(event) + "\n");
}

function estimate(request: Request): number {
  const { messages, tools } = request;
  return Math.ceil(bytes(JSON.stringify({ messages, tools })) / 4);
}

function parseHandoff(text: string): Record<string, unknown> | null {
  if (bytes(text) > HANDOFF_BYTES) return null;
  try {
    const value = JSON.parse(text);
    if (!value || typeof value.next_action !== "string" || !value.next_action.trim()
      || typeof value.done_when !== "string" || !value.done_when.trim()) return null;
    const handoff: Record<string, unknown> = { next_action: value.next_action, done_when: value.done_when };
    for (const field of HANDOFF_FIELDS) {
      const items = value[field];
      if (!Array.isArray(items) || !items.every(item => typeof item === "string" && item.trim())) return null;
      handoff[field] = items;
    }
    return handoff;
  } catch {
    return null;
  }
}

function boundedSummary(request: Request, profile: Profile): Request {
  // Preserve the system prompt, initial brief and previous handoff first. If a
  // single result jumps past the reserve, include a bounded tail as evidence.
  const { messages, tools: _tools, ...params } = request;
  const firstUser = messages.findIndex(message => message.role === "user");
  const prefix = firstUser < 0 ? [] : messages.slice(0, firstUser + 1);
  const budget = profile.window - HANDOFF_OUTPUT - CONTEXT_RESERVE - bytes(JSON.stringify(prefix));
  const tail = Buffer.from(JSON.stringify(messages.slice(firstUser + 1)), "utf8");
  const evidence = tail.subarray(Math.max(0, tail.length - Math.max(0, budget))).toString("utf8");
  return {
    ...params,
    messages: [...prefix, {
      role: "user",
      content: "Recent transcript excerpts for evidence only:\n" + evidence,
    }],
  };
}

export default function eocc(pi: ExtensionAPI) {
  const profile: Profile = JSON.parse(process.env.PATH_EOCC_PROFILE!);
  const cutoff = Number(process.env.PATH_EOCC_CUTOFF_MS || Infinity);
  let previousEstimate = 0;
  let currentEstimate = 0;
  let previousInput = 0;
  let handoffSource: { request: Request; input: number } | undefined;
  let retrying = false;
  let blocked = false;

  pi.on("before_provider_request", ({ payload }, ctx) => {
    const request = payload as Request;
    if (!Array.isArray(request?.messages)) return;

    currentEstimate = estimate(request);
    const estimatedInput = Math.max(
      currentEstimate, previousInput + Math.max(0, currentEstimate - previousEstimate),
    );
    const starting = !handoffSource && previousEstimate > 0
      && estimatedInput >= profile.trigger && Date.now() < cutoff;
    if (starting) {
      handoffSource = { request, input: estimatedInput };
      pi.events.emit("path:eocc:handoff", {});
    }
    if (handoffSource) {
      const nudge = { role: "user", content: HANDOFF_PROMPT + (retrying ? RETRY_NUDGE : "") };
      const original = handoffSource.request;
      let summary = { ...original, messages: [...original.messages, nudge] };
      let input = handoffSource.input + Math.max(0, estimate(summary) - estimate(original));
      const bounded = profile.window - input - CONTEXT_RESERVE < MIN_HANDOFF_OUTPUT;
      if (bounded) {
        const trimmed = boundedSummary(original, profile);
        summary = { ...trimmed, messages: [...trimmed.messages, nudge] };
        input = estimate(summary);
      }
      if (starting) emit({ type: "eocc_start", estimated_input: estimatedInput, bounded_input: bounded });
      const cap = Math.min(HANDOFF_OUTPUT, profile.window - input - CONTEXT_RESERVE);
      if (cap < MIN_HANDOFF_OUTPUT || Date.now() >= cutoff) {
        blocked = true;
        emit({ type: "eocc_boundary", status: cap < MIN_HANDOFF_OUTPUT ? "handoff_no_context" : "handoff_timeout" });
        ctx.abort();
        return;
      }
      emit({ type: "eocc_request", phase: "handoff", estimated_input: input, max_output: cap });
      const { reasoning_effort: _effort, ...params } = summary as Request & { reasoning_effort?: string };
      return {
        ...params,
        max_tokens: cap,
        chat_template_kwargs: { enable_thinking: false },
        ...(summary.tools?.length ? { tool_choice: "none" } : {}),
      };
    }
    const reserve = Date.now() < cutoff
      ? HANDOFF_OUTPUT + estimate({ messages: [{ role: "user", content: HANDOFF_PROMPT + RETRY_NUDGE }] })
      : 0;
    const cap = Math.min(profile.maxOutput, request.max_tokens ?? profile.maxOutput,
      profile.window - estimatedInput - CONTEXT_RESERVE - reserve);
    if (cap < 1) {
      blocked = true;
      emit({ type: "eocc_boundary", status: "work_no_context" });
      ctx.abort();
      return;
    }
    emit({ type: "eocc_request", phase: "work", estimated_input: estimatedInput, max_output: cap });
    return { ...request, max_tokens: cap };
  });

  pi.on("message_end", ({ message }) => {
    if (message.role !== "assistant") return;
    if (blocked) return;
    if (!handoffSource) {
      if (message.stopReason !== "error" && message.stopReason !== "aborted") {
        previousEstimate = currentEstimate;
        previousInput = message.usage.input + message.usage.cacheRead + message.usage.cacheWrite;
      }
      return;
    }

    const content = message.content.filter(block => block.type === "text").map(block => block.text).join("");
    const handoff = message.stopReason === "stop" ? parseHandoff(content) : null;
    let status = "handoff_invalid_json";
    if (handoff) status = "saved";
    else if (message.stopReason === "error") status = "handoff_provider_error";
    else if (message.stopReason === "length") status = "handoff_truncated";
    else if (message.stopReason === "aborted") status = "handoff_interrupted";
    else if (message.content.some(block => block.type === "toolCall")) status = "handoff_tool_call";
    const retry = status === "handoff_invalid_json" && !retrying && Date.now() < cutoff;
    emit({
      type: "eocc_boundary", status, handoff, retry, provider_stop: message.stopReason,
    });
    if (retry) {
      retrying = true;
      pi.sendMessage({ customType: "eocc_retry", content: RETRY_NUDGE, display: false },
        { triggerTurn: true, deliverAs: "followUp" });
    }
    // Keep the request's real token usage while ending this Pi conversation.
    return { message: { ...message, content: [], stopReason: "stop" } };
  });

  pi.on("tool_call", () => handoffSource
    ? { block: true, reason: "EoCC handoff cannot execute tools", terminate: true }
    : undefined);
}
