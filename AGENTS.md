# Working on Path

Path is a PLE harness based on the official Pi submission template. The current
phase is repository preparation and baseline research. No Path baseline has
been measured and the starter runtime has not been modified.

## Repository boundaries and scope

- The root is the harness entry. Keep submission.yaml and the existing runtime
  files here so the official kit can build them.
- .local/ple/ is a separate, ignored google-research/ple checkout used only for
  evaluation. Never import it from the submitted harness.
- Preserve the unchanged starter behavior until a baseline is recorded. Discuss
  architecture, skills, and tool changes before implementation when requested.
- Repository setup does not authorize paid evaluations, VPS purchases, or
  publishing a competition submission.

## Credentials and benchmark integrity

- Never commit API keys or Hugging Face tokens, even to a private repository.
  Keep them in an ignored env file outside the harness entry.
- The original starter guide had obsolete instructions about committing .env,
  model eligibility, and submission on the old portal. Use current sources below.
- Inherited artifacts/ is the organizer's Pi + Opus reference run. It is not
  evidence for Path or Flash. Do not edit it by hand; generate replacement
  artifacts with the evaluator when running the baseline is authorized.
- The solving agent must not read graders, reference answers, or committed
  artifacts. Do not hard-code answers or route by recognized task IDs.
- Respect dataset access terms. Do not commit the gated dataset or retain,
  publish, or share hidden-task content.

## Baseline evidence and verification

- Record the harness commit/diff, evaluator and dataset revisions, exact model,
  provider, reasoning settings, judge, resource limits, and run directory.
- Compare one change at a time under matching conditions. Preserve successful
  and failed runs and distinguish infrastructure faults from agent failures.
- kit validate checks configuration only. kit check covers build, model access,
  protocol, and smoke/MCP behavior. eval/run.py produces scored task runs.
- Report checks as passed, failed, or not run. Do not claim submission readiness
  from static validation or inherited artifacts.
- Use a fresh Linux checkout for VPS evaluation; keep LF line endings and the
  pinned dependency files. Do not copy Windows-installed dependencies to Linux.

## Official references

- Rules: https://www.kaggle.com/competitions/physical-engineerings-last-exam/rules
- Kit: https://github.com/google-research/ple/blob/main/kit/README.md
- Models: https://github.com/google-research/ple/blob/main/docs/models.md
- Evaluation: https://github.com/google-research/ple/blob/main/eval/README.md
- Artifacts: https://github.com/google-research/ple/blob/main/docs/artifacts.md

Read the relevant pinned toolkit documentation before integration changes or
runs. Recheck current competition rules and report unresolved differences.
