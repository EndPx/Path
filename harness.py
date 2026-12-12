# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Pi coding agent harness (`@earendil-works/pi-coding-agent`).

Runs one headless Pi session per task. Pi runs in the serve container while the
task's files live in the task container. `task-tools.ts` replaces Pi's built-in
`read`, `write`, `edit`, and `bash` tools with versions that operate on the task
container through `taskbridge.Relay`, and the task's MCP servers are proxied
through the same relay. Pi's agent loop handles model calls, tool execution,
retries, and conversation compaction, returning its last response as the final
message.

The model is configured from the environment variables set by the evaluator in
`models.json` for each task. Claude and Gemini models use their native APIs
under Pi's built-in provider names (`anthropic` and `google`) so Pi's catalog
supplies their limits, thinking support, and image input capabilities. Any other
model uses the OpenAI-compatible `MODEL_BASE_URL` and `MODEL_API_KEY` under a
custom `model` provider with `UNKNOWN_MODEL` limits.
"""

from __future__ import annotations

import asyncio
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time
from typing import Any

import completion_check
import context_engineering
import output_contract
import script_completion
import taskbridge
import zip_completion

HERE = pathlib.Path(__file__).resolve().parent
# npm ci, from package-lock.json
PI = shutil.which("pi") or str(HERE / "node_modules" / ".bin" / "pi")
# pi's --thinking level: off, minimal, low, medium, high, xhigh or max
THINKING = "max"
# stop pi this long before the deadline (less on short tasks) so its answer
# arrives
STOP_BEFORE_SEC = 90
CATALOG_TIMEOUT_SEC = 30
# Request features the Google Cloud route for Claude refuses. pi leaves them
# out, and the Anthropic API works without them too.
COMPAT = {
    "supportsStrictTools": False,
    "supportsMidConvoEffort": False,
    "supportsMidConvoSystemMessages": False,
    "supportsMidConvoToolChanges": False,
}
# A model pi's catalog does not know gets these limits; tune them for yours.
UNKNOWN_MODEL = {"input": ["text"], "contextWindow": 128000, "maxTokens": 16384}
DEEPSEEK_FLASH_1017 = "deepseek-ai/deepseek-v4.1-flash-1017-maas"
GLM_52 = "zai-org/glm-5.2-maas"
EOCC_PROFILE = {"window": 128_000, "trigger": 96_000, "maxOutput": 64_000}
EOCC_MIN_RESUME_SEC = 120
NOTE = (
    "You are working on an engineering task. Your tools act on the task's Linux"
    " container, whose working directory is {workdir}; it has no internet"
    " access. Read the whole instruction and the files it points to, put every"
    " deliverable exactly where and in the format the instruction asks, and"
    " check what you wrote. When you are done, reply with a short summary of"
    " what you delivered and where.\n\n"
    "If the brief sets an early deliverable checkpoint, write a candidate at the"
    " requested path by that checkpoint using the evidence already verified."
    " Record unresolved views, then refine the saved deliverable in place.\n\n"
    "For tasks that require interpreting engineering drawings or scanned sheets,"
    " use read_document_view with mode=overview on the first visual read of each"
    " relevant sheet. For each unresolved fact, search the overview for multiple"
    " plausible regions and record their locations and why they might contain"
    " the evidence. Use mode=search_reread with those candidate boxes and select"
    " up to two for detailed rereading before relying on the unresolved fact."
    " Integrate the reread observations with the overview. Match the callout"
    " to its object and cite the sheet, region, and applicable revision."
    " If the tool fails or the"
    " detail is still unreadable, use another available method and record which"
    " values you could not verify."
    "\n\n"
    "For schedules with precedence and scarce shared resources, call solve_schedule"
    " after obtaining the permitted modes, durations, and limits from the project."
    " Use its best feasible candidate and check the exported schedule with verify_table.\n\n"
    "When project inputs supply a worked verification example for a solver,"
    " run verify_solver_example with the same solver before the full analysis."
    " Repair and rerun failed example checks before relying on the solver."
    " If unresolved, record the failure and preserve the best early deliverable.\n\n"
    "Write a runnable candidate early. Before reporting completion, reopen the"
    " actual deliverable and check its binding requirements with the available"
    " tools. For IFC, run the required generator and use verify_ifc on the"
    " emitted file. Pass required as a list of class names from the task brief."
    " For each material failure, record the saved candidate, source requirement,"
    " expected result, and observed result. Repair once using those findings and"
    " rerun the same check on the new file. State unresolved or unchecked requirements."
)


def provider() -> tuple[str, dict[str, Any]]:
  """Returns the Pi provider name and its `models.json` entry.

  Returns:
    A tuple of `(provider_name, provider_config)`.
  """
  if os.environ.get("ANTHROPIC_BASE_URL"):
    return "anthropic", {
        "baseUrl": os.environ["ANTHROPIC_BASE_URL"],
        "api": "anthropic-messages",
        "apiKey": "$ANTHROPIC_API_KEY",
        "compat": COMPAT,
    }
  if os.environ.get("GOOGLE_GEMINI_BASE_URL"):
    return "google", {
        "baseUrl": os.environ["GOOGLE_GEMINI_BASE_URL"] + "/v1beta",
        "api": "google-generative-ai",
        "apiKey": "$GEMINI_API_KEY",
    }
  return "model", {
      "baseUrl": os.environ["MODEL_BASE_URL"],
      "api": "openai-completions",
      "apiKey": "$MODEL_API_KEY",
  }


def in_catalog(name: str, model: str, env: dict[str, str]) -> bool:
  """Checks whether Pi's built-in model catalog recognizes `model`.

  If the probe hangs beyond `CATALOG_TIMEOUT_SEC` or fails, returns `False` so
  the model is configured explicitly with `UNKNOWN_MODEL` limits.

  Args:
    name: Provider name (`anthropic`, `google`, or `model`).
    model: Model identifier string.
    env: Subprocess environment variables for the Pi CLI probe.

  Returns:
    `True` if `(name, model)` appears in `pi --list-models`, else `False`.
  """
  try:
    out = subprocess.run(
        [PI, "--offline", "--list-models", model],
        env=env,
        capture_output=True,
        text=True,
        timeout=CATALOG_TIMEOUT_SEC,
        check=False,
    ).stdout
  except (subprocess.TimeoutExpired, OSError):
    return False
  return any(line.split()[:2] == [name, model] for line in out.splitlines())


def configure(
    agent_dir: pathlib.Path,
    relay: taskbridge.Relay,
    session: taskbridge.Session,
    env: dict[str, str],
) -> tuple[str, str]:
  """Writes Pi's model, settings, and MCP configuration files for a task.

  Args:
    agent_dir: Directory where Pi reads its configuration files.
    relay: Local HTTP relay for the task container and its MCP servers.
    session: Active task session.
    env: Environment dictionary passed to Pi subprocesses.

  Returns:
    A tuple of `(provider_name, model_name)`.
  """
  model = os.environ["MODEL_NAME"]
  name, config = provider()
  eocc = "PATH_EOCC_PROFILE" in env
  models = agent_dir / "models.json"
  # `pi --list-models` reads the provider here
  models.write_text(json.dumps({"providers": {name: config}}))
  if eocc:
    if name != "model" or model != GLM_52:
      raise RuntimeError("PATH_EOCC_128K requires GLM 5.2 via the OpenAI-compatible route")
    config["models"] = [{
        "id": model, "name": model, "input": ["text"], "reasoning": True,
        "thinkingLevelMap": {"max": "max"},
        "contextWindow": EOCC_PROFILE["window"], "maxTokens": EOCC_PROFILE["maxOutput"],
        "compat": {"supportsDeveloperRole": False, "supportsReasoningEffort": True, "maxTokensField": "max_tokens"},
    }]
    models.write_text(json.dumps({"providers": {name: config}}))
  elif not in_catalog(name, model, env):
    limits = {**UNKNOWN_MODEL}
    if name == "model" and model == DEEPSEEK_FLASH_1017:
      limits["input"] = ["text", "image"]
    config["models"] = [{"id": model, "name": model, **limits}]
    models.write_text(json.dumps({"providers": {name: config}}))
  settings = {
      "defaultProjectTrust": "never",
      "quietStartup": True,
      "cacheWarming": "off",
      "retry": {"maxRetries": 6, "maxAgentDelayMs": 60000},
  }
  if eocc:
    settings["compaction"] = {"enabled": False}
  (agent_dir / "settings.json").write_text(json.dumps(settings))
  servers = {
      s["name"]: {"url": relay.mcp_url(s["name"]), "timeout": 300}
      for s in session.mcp_servers
  }
  (agent_dir / "mcp.json").write_text(json.dumps({"mcpServers": servers}))
  return name, model


class Run:
  """Tracks JSON stream events from a single Pi subprocess run."""

  def __init__(self, session: taskbridge.Session, model: str,
               zip_check: zip_completion.ZipCheck | None = None, zip_before: dict | None = None):
    self.session, self.model, self.replies = session, model, 0
    self.zip_check, self.zip_before = zip_check, zip_before
    self.turns = 0
    self.last_usage = None
    self.compactions = 0
    self.awaiting_post_compaction = False
    self.eocc_active = False
    self.eocc_boundary: dict[str, Any] | None = None
    self.eocc_request: dict[str, Any] | None = None

  async def log_compaction_usage(self, phase: str, usage: dict | None) -> None:
    if not usage:
      await self.session.log(f"Compaction {self.compactions} {phase}: usage unavailable")
      return
    cached = usage.get("cacheRead", 0)
    total = usage.get("input", 0) + cached + usage.get("cacheWrite", 0)
    if total:
      await self.session.log(
          f"Compaction {self.compactions} {phase}: {cached}/{total} input tokens cached"
      )
    else:
      await self.session.log(f"Compaction {self.compactions} {phase}: usage unavailable")

  async def check_zip_checkpoint(self) -> None:
    """Observe the package before the brief's checkpoint and again at the checkpoint."""
    self.turns += 1
    check = self.zip_check
    if check is None or check.checkpoint is None:
      return
    if self.turns not in {max(1, check.checkpoint // 2), check.checkpoint}:
      return
    stage = f"checkpoint turn {self.turns}/{check.checkpoint}"
    try:
      await asyncio.wait_for(
          zip_completion.review(self.session, check, self.zip_before, stage), 12
      )
    except asyncio.TimeoutError:
      await self.session.log(f"ZIP {stage}: unavailable: check timed out.")

  async def on_event(self, event: dict[str, Any]) -> None:
    """Processes a parsed JSON event from Pi, updating final message and usage.

    Args:
      event: Decoded JSON event dictionary from Pi's stdout stream.
    """
    kind, message = event.get("type"), event.get("message") or {}
    if kind == "exp4_investigation_usage":
      input_tokens, output_tokens, cache = event["input"], event["output"], event["cache"]
      await self.session.usage(self.model, input_tokens=input_tokens, output_tokens=output_tokens, cache_read_tokens=cache)
      await self.session.log(
          f"pi: EXP 4 investigation stop={event['status']} input={input_tokens} output={output_tokens} cached={cache}"
      )
      return
    if kind == "eocc_start":
      self.eocc_active = True
      self.compactions += 1
      await self.session.log(f"pi: EoCC start estimated_input={event['estimated_input']}")
      await self.log_compaction_usage("before", self.last_usage)
      return
    if kind == "eocc_boundary":
      self.eocc_boundary = event
      await self.session.log(
          f"pi: EoCC status={event['status']} provider_stop={event.get('provider_stop', 'none')}"
      )
      return
    if kind == "eocc_request":
      self.eocc_request = event
      return
    if kind == "message_end" and message.get("role") == "assistant":
      u = message.get("usage") or {}
      input_tokens = u.get("input", 0) + u.get("cacheRead", 0) + u.get("cacheWrite", 0)
      await self.session.usage(
          self.model, input_tokens=input_tokens, output_tokens=u.get("output", 0),
          cache_read_tokens=u.get("cacheRead", 0),
      )
      if self.eocc_request:
        await self.session.log(
            f"pi: EoCC request phase={self.eocc_request['phase']} input={input_tokens}"
            f" estimated_input={self.eocc_request['estimated_input']} max_output={self.eocc_request['max_output']}"
            f" output={u.get('output', 0)} cached_input={u.get('cacheRead', 0)}"
        )
        self.eocc_request = None
      if self.eocc_active or self.eocc_boundary:
        await self.log_compaction_usage("summary", u)
        return
      self.replies += 1
      text = "\n".join(
          b.get("text", "")
          for b in message.get("content") or []
          if b.get("type") == "text"
      )
      if text.strip():
        self.session.final_message = text.strip()
      if message.get("stopReason") == "error":
        await self.session.log(
            f"pi: model error: {message.get('errorMessage')}"
        )
      # input_tokens counts cached prompt tokens too
      if any(u.get(key, 0) for key in ("input", "cacheRead", "cacheWrite")):
        self.last_usage = u
        if self.awaiting_post_compaction:
          await self.log_compaction_usage("after", u)
          self.awaiting_post_compaction = False
    elif kind == "turn_end" and self.zip_check is not None and not self.eocc_active:
      await self.check_zip_checkpoint()
    elif kind == "tool_execution_start":
      await self.session.log(
          f"pi: {event.get('toolName')} {json.dumps(event.get('args'))[:300]}"
      )
    elif kind == "compaction_start":
      self.compactions += 1
      self.awaiting_post_compaction = False
      await self.log_compaction_usage("before", self.last_usage)
    elif kind == "compaction_end":
      result = event.get("result")
      if isinstance(result, dict) and not event.get("aborted"):
        await self.log_compaction_usage("summary", result.get("usage"))
        self.awaiting_post_compaction = True
      else:
        await self.session.log(f"Compaction {self.compactions} did not complete")
    elif kind == "auto_retry_start":
      await self.session.log(f"pi: {kind} {json.dumps(event)[:300]}")

  async def on_line(self, line: bytes) -> None:
    """Parses a raw stdout line from Pi as JSON and forwards it to `on_event`.

    Args:
      line: Raw line bytes emitted by Pi.
    """
    try:
      event = json.loads(line)
    except ValueError:
      return
    if isinstance(event, dict):
      await self.on_event(event)


async def solve(session: taskbridge.Session) -> str:
  """Runs Pi on a single task and returns the final response.

  Creates an isolated temporary agent home, configures tools and MCP servers to
  communicate through `taskbridge.Relay`, and feeds the task instruction on
  standard input.

  Args:
    session: Active task session.

  Returns:
    The final message produced by Pi.

  Raises:
    RuntimeError: If Pi exits before the model produces any assistant reply.
  """
  with tempfile.TemporaryDirectory(
      prefix="pi-",
      dir=os.environ.get("HOME") or None,
      ignore_cleanup_errors=True,
  ) as scratch:
    agent_dir, work = (
        pathlib.Path(scratch) / "agent",
        pathlib.Path(scratch) / "work",
    )
    agent_dir.mkdir()
    work.mkdir()
    catalog = work / "input-catalog.json"
    notes = work / "work-notes.md"
    brief = work / "task-instruction.md"
    context_note = await context_engineering.prepare(session, catalog, notes, brief)
    output_path = output_contract.declared_output(session.instruction, session.workdir)
    if output_path:
      context_note += f"\nSave an initial usable deliverable early at {output_path}. Continue refining it in place.\n"
    async with taskbridge.Relay(session) as relay:
      env = relay.env()
      env.update(
          PI_CODING_AGENT_DIR=str(agent_dir),
          PI_OFFLINE="1",
          PI_SKIP_VERSION_CHECK="1",
          PI_TELEMETRY="0",
          NODE_NO_WARNINGS="1",
          TASK_WORKDIR=session.workdir,
          PATH_TOOL_PYTHON=sys.executable,
          PATH_INPUT_CATALOG=str(catalog),
          PATH_WORK_NOTES=str(notes),
          PATH_TASK_INSTRUCTION=str(brief),
          PATH_REQUIREMENTS_STATE=str(work / "requirements.json"),
          PATH_DEPENDENCY_STATE=str(work / "dependency-map.json"),
      )
      eocc = os.environ.get("PATH_EOCC_128K") == "1"
      if eocc:
        env["PATH_EOCC_PROFILE"] = json.dumps(EOCC_PROFILE)
      else:
        env.pop("PATH_EOCC_PROFILE", None)
      name, model = await asyncio.to_thread(
          configure, agent_dir, relay, session, env
      )
      argv = [
          PI,
          "--print",
          "--mode",
          "json",
          "--no-session",
          "-nc",
          "-ns",
          "-np",
          "-na",
          "-e",
          str(HERE / "task-tools.ts"),
          "--provider",
          name,
          "--model",
          model,
          "--thinking",
          THINKING,
          "--append-system-prompt",
          NOTE.format(workdir=session.workdir) + "\n\n" + context_note,
      ]
      if eocc:
        argv.extend(["-e", str(HERE / "eocc.ts")])
      zip_check = zip_completion.for_instruction(session.instruction)
      script_check = None if zip_check else script_completion.for_instruction(session.instruction)
      check = None if zip_check or script_check else completion_check.for_instruction(session.instruction)
      if zip_check:
        before = await zip_completion.snapshot(session, zip_check)
      elif script_check:
        before = await script_completion.snapshot(session, script_check)
      else:
        before = await completion_check.snapshot(session) if check else None
      prompt = session.instruction
      if zip_check:
        prompt += zip_check.instruction()
      elif script_check:
        prompt += script_check.instruction()
      run = Run(session, model, zip_check, before)
      for attempt in range(2):
        run.last_usage = None
        run.awaiting_post_compaction = False
        env["PATH_INTAKE_REQUIRED"] = "1" if attempt == 0 else "0"
        conversation = prompt
        while True:
          run.eocc_active = False
          run.eocc_boundary = None
          run.eocc_request = None
          if eocc:
            remaining = session.time_left()
            env["PATH_EOCC_CUTOFF_MS"] = "" if remaining is None else str(
                int((time.time() + remaining - EOCC_MIN_RESUME_SEC) * 1000)
            )
          done = await taskbridge.run_process(
              argv, session, env=env, cwd=str(work), on_line=run.on_line,
              stdin=conversation.encode(), stop_before_sec=STOP_BEFORE_SEC, log_prefix="pi: ",
          )
          if not run.eocc_active and not run.eocc_boundary:
            break
          boundary = run.eocc_boundary or {"status": "handoff_interrupted"}
          handoff = boundary.get("handoff")
          remaining = session.time_left()
          if done.stopped or not handoff or (remaining is not None and remaining <= EOCC_MIN_RESUME_SEC):
            status = "handoff_timeout" if done.stopped or handoff else boundary["status"]
            await session.log(f"pi: EoCC ended without restart ({status})")
            session.final_message = (
                session.final_message + "\n\nEoCC ended before task completion was confirmed."
            ).strip()
            break
          await session.log("pi: EoCC resuming in a fresh Pi conversation")
          run.awaiting_post_compaction = True
          conversation = (
              prompt + "\n\nReopen the requirement rows and inspect the saved dependency map before working. "
              "Use this handoff as a guide and confirm it against the brief and files.\n"
              + json.dumps(handoff, ensure_ascii=False)
          )
        if not run.replies or not (zip_check or script_check or (check and before is not None) or output_path):
          break
        label = "ZIP" if zip_check else "Python deliverable" if script_check else "IFC" if check and before is not None else "output path"
        remaining = session.time_left()
        budget = STOP_BEFORE_SEC if remaining is None else min(STOP_BEFORE_SEC, remaining - 5)
        if budget <= 0:
          await session.log(f"{label} completion check unavailable: insufficient task time.")
          break
        try:
          async with asyncio.timeout(budget):
            if zip_check:
              run.zip_check = None
              findings = await zip_completion.review(
                  session, zip_check, before, f"final after {run.turns} initial turns"
              )
            elif script_check:
              findings = await script_completion.review(session, script_check, before)
            elif check and before is not None:
              findings = await completion_check.review(session, check, before)
            else:
              findings = await output_contract.check_output(session, output_path)
        except TimeoutError:
          await session.log(f"{label} completion check unavailable: time budget exhausted.")
          break
        if not findings:
          break
        remaining = session.time_left()
        if attempt or done.stopped or (remaining is not None and remaining <= STOP_BEFORE_SEC + 30):
          session.final_message += f"\n\nHarness {label} check remains unresolved:\n" + findings
          break
        await session.log(f"{label} completion check requested one repair pass.")
        prompt = (
            session.instruction
            + "\n\nThe harness checked the current task files after your first pass."
            + "\nCorrect these findings in the existing deliverables. Reopen your"
            + " working notes if available. Reopen the repaired files and run the same check again.\n"
            + findings
        )
  if not run.replies:
    raise RuntimeError(
        f"pi exited with {done.code} before the model answered:"
        f" {done.stderr[-2000:]}"
    )
  return session.final_message or "(pi stopped without a final message)"
