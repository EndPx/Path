# Path experiment plan

Planning snapshot, 19 November 2026. Record an unchanged Pi + Gemini 3.8 Flash baseline before implementing or evaluating a change. Each experiment has one initial implementation. Add an ablation when a specific question about a component justifies the extra run.

| Experiment | First public diagnostic | What should change |
| --- | --- | --- |
| [EXP 1 — Context engineering](01-context-engineering.md) | Frame extension method | Fewer omitted requirements and deliverables |
| [EXP 2 — PDF and drawing reading](02-pdf-drawing-reading.md) | Engineer's estimate and data hall device takeoff | More accurate units, headers, symbols and object associations |
| [EXP 3 — Reasoning and verification](03-reasoning-verification.md) | Frame extension method | Fewer constraint violations or stale exported values |
| [EXP 4 — Cross-file document reasoning](04-cross-file-reasoning.md) | Data hall device takeoff | Correct resolution and application of cross-file evidence |

## Baseline and integration

The four EXP branches start at the official Pi + Opus template. For a Flash comparison, use the same Flash configuration as `baseline/pi-flash` in both arms and record the exact commits. Starter artifacts on those branches came from the organizer's Opus run. The team has yet to measure Path's baseline.

1. Collect the starter output and identify the first material failure. Use synthetic or permitted public examples to test each proposed capability.
2. Implement each experiment on its own branch. Pi's session entry point is `harness.py`. Its task file and shell operations go through `task-tools.ts` and the relay. Choose parser execution location with this boundary in mind. Keep working state local to the task and provide only requested deliverables to the grader.
3. Compare against the same starter with matching model/provider, reasoning settings, judge, dataset revision, evaluator, CPU/RAM and budget. EXP 4 can be tested on its own. For the integration test, compare EXP 1 against EXP 1 + EXP 4 with the same reader. Repeat decision-critical comparisons and check transfer to another public task.
4. Use declared task inputs and instructions during solving. Keep diagnostic labels, graders and committed reference artifacts outside the solving agent. Use the [official fair-play rules](https://github.com/google-research/ple/blob/main/docs/rules.md#fair-play).

## Evidence per task and attempt

Record the branch/commit, task, model, judge, dataset and evaluator revisions. Save the delivered output and inspect the public trial's trajectory and verifier feedback where available. From `results.json` capture measured/status, normalized score, raw reward, agent seconds and the reported input/output/cache token counts. Missing usage is unknown. Pi includes cache reads in the total input count. Estimate model cost with a recorded provider tariff and account for judge charges separately.

Keep the diagnostic metric for each experiment alongside score, runtime and cost. Track the team's target (at least 0.50 on **each** of the 29 public tasks) using per-task scores, lowest score and the count meeting the threshold. Record evaluator faults separately from measured agent failures. The [evaluator guide](https://github.com/google-research/ple/blob/8320f0402fdca9f42476607f72bcfd5271cd50c9/eval/README.md#read-the-results) describes the run output.
