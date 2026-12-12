"""Run an explicit local evaluator command through an isolated copy of the GLM relay policy."""

import argparse
from pathlib import Path
import subprocess


def adapt_launcher(source: str) -> str:
  # The VPS launcher builds its ADC relay from a source template. Adapt only
  # the two known request-policy locations while keeping its auth and routing.
  effort = '            body["reasoning_effort"] = "max"\n'
  logging = "{body['reasoning_effort']}"
  if source.count(effort) != 1 or source.count(logging) != 1:
    raise ValueError("GLM launcher effort policy changed. Review it before using this adapter.")
  return source.replace(effort, (
      '            thinking = body.get("chat_template_kwargs") or {}\n'
      '            if isinstance(thinking, dict) and thinking.get("enable_thinking") is False:\n'
      '                body.pop("reasoning_effort", None)\n'
      '            else:\n'
      '                body["reasoning_effort"] = "max"\n'
  )).replace(logging, "{body.get('reasoning_effort')}")


def main() -> int:
  parser = argparse.ArgumentParser(description=__doc__)
  parser.add_argument("--launcher", required=True, type=Path, help="Trusted existing VPS GLM max launcher")
  parser.add_argument("--log-dir", required=True, type=Path, help="New directory for the EoCC relay log")
  parser.add_argument("command", nargs=argparse.REMAINDER)
  args = parser.parse_args()
  command = args.command[1:] if args.command[:1] == ["--"] else args.command
  if not command:
    parser.error("Supply an explicit evaluator command after --")
  launcher = args.launcher.resolve()
  namespace = {"__file__": str(launcher), "__name__": "isolated_glm_eocc_relay"}
  # Import the trusted launcher without invoking its main or its original queue.
  exec(compile(adapt_launcher(launcher.read_text(encoding="utf-8")), str(launcher), "exec"), namespace)
  log_dir = args.log_dir.resolve()
  log_dir.mkdir()
  namespace["QUEUE"] = log_dir
  with namespace["glm_relay"](audit_agent_budget=True) as (env_file, base_url):
    return subprocess.run([
        *command, "--env-file", str(env_file), "--model-base-url", base_url,
    ], check=False).returncode


if __name__ == "__main__":
  raise SystemExit(main())
