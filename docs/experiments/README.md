# Path experiment plan

Planning snapshot, 20 November 2026. Record an unchanged Pi + Gemini 3.8 Flash baseline before implementing or evaluating a change. Each experiment has one initial implementation. Add an ablation when a specific question about a component justifies the extra run.

| Experiment | First public diagnostic | What should change |
| --- | --- | --- |
| [EXP 1 — Context engineering](01-context-engineering.md) | Cooling-water flush plan | Fewer omitted requirements and deliverables |
| [EXP 2 — PDF and drawing reading](02-pdf-drawing-reading.md) | Data hall device takeoff and pre-application capacity response | More accurate units, headers, symbols and object associations |
| [EXP 3 — Reasoning and verification](03-reasoning-verification.md) | Medium-voltage conveyance study | Fewer constraint violations or stale exported values |
| [EXP 4 — Cross-file document reasoning](04-cross-file-reasoning.md) | Data hall device takeoff | Correct resolution and application of cross-file evidence |

## Baseline and integration

The four EXP branches start at the official Pi + Opus template. For a Flash comparison, use the same Flash configuration as `baseline/pi-flash` in both arms and record the exact commits. Starter artifacts on those branches came from the organizer's Opus run. The team has yet to measure Path's baseline.

1. Collect the starter output and identify the first material failure. Use synthetic or permitted public examples to test each proposed capability.
2. Implement each experiment on its own branch. Pi's session entry point is `harness.py`. Its task file and shell operations go through `task-tools.ts` and the relay. Choose parser execution location with this boundary in mind. Keep working state local to the task and provide only requested deliverables to the grader.
3. Compare against the same starter with matching model/provider, reasoning settings, judge, dataset revision, evaluator, CPU/RAM and budget. EXP 4 can be tested on its own. For the integration test, compare EXP 1 against EXP 1 + EXP 4 with the same reader. Check transfer on the reserved tasks. Repetitions are optional when a specific result needs confirmation.
4. Use declared task inputs and instructions during solving. Keep diagnostic labels, graders and committed reference artifacts outside the solving agent. Use the [official fair-play rules](https://github.com/google-research/ple/blob/main/docs/rules.md#fair-play).

## Public task selection

Start with one baseline run per selected task. The first wave uses automated graders. The eight development tasks each scored below 50% in the organizer's named [Pi + Claude Opus 5.5 reference run](https://github.com/physical-engineerings-last-exam/submission-template/blob/22c26a93a9e4974b16e4351faab0e860ff9fb24f/artifacts/manifest.json). These percentages describe that reference run. Path's comparison uses its own Flash baseline.

| Wave | Public task | Pi + Opus reference | EXP | Grader |
| --- | --- | ---: | --- | --- |
| 1 | `data-hall-device-takeoff` | 38.26% | 2, 4 | Automated |
| 1 | `cooling-water-flush-plan` | 46.13% | 1, 4 | Automated |
| 1 | `mv-conveyance-study` | 35.34% | 3 | Automated |
| 1 | `roof-deck-design` | 28.57% | 3 | Automated |
| 2 | `pre-application-capacity-response` | 23.08% | 2 | LLM judge |
| 2 | `eor-review-corrections` | 30.20% | 1, 4 | Checks + judge |
| 2 | `foundation-strategy` | 0.00% | 1 | Checks + judge |
| 2 | `data-hall-mep-routing` | 0.00% | 2, 3 | Automated |

Reserve `data-center-site-model`, `solar-witness-test-package`, `fire-test-validation-memo` and `wind-diaphragm-shear` for transfer comparisons after choosing a configuration. This makes 12 public tasks in the initial plan. Use the full dev set for the final per-task coverage check. [Grader types and task IDs](https://github.com/google-research/ple/blob/8320f0402fdca9f42476607f72bcfd5271cd50c9/eval/dev_set.yaml)

## Docker during local evaluation

The evaluator creates a fresh serve container for each task with 2 CPUs, 4 GB of RAM, and a PID limit of 512. Linux counts live processes and threads toward that limit. The root is read-only and `/tmp` and `$HOME` each have a 1 GB writable mount. They last for the task and start fresh in the next container. The separate task container holds the project files. Evaluator output remains in the run directory on the host. [PLE container limits](https://github.com/google-research/ple/blob/8320f0402fdca9f42476607f72bcfd5271cd50c9/kit/README.md#resource-and-protocol-limits) · [Docker PID accounting](https://docs.docker.com/reference/cli/docker/container/stats/#description)

Use `--tasks` to select the desired task IDs and `--trials 1` to run them sequentially. A local full-dev-set slot is sized for the largest selected task and its serve and egress containers, up to 6 CPUs and 16.25 GB of RAM. Record first-build and warm-run measurements separately because Docker's base and task images occupy additional disk space. [PLE evaluator for local runs](https://github.com/google-research/ple/blob/8320f0402fdca9f42476607f72bcfd5271cd50c9/eval/README.md#time-and-cost)

### VPS startup smoke · 22 November 2026

- **Tested revisions.** Path `baseline/pi-flash` at `bea3df919f40073568ba7345e19c26e15427ff00` and PLE kit at `8320f0402fdca9f42476607f72bcfd5271cd50c9`, on the Ubuntu 24.04 team VPS with 4 vCPU and Docker 29.3.1.
- **Build passed.** From the pinned PLE checkout, `uv run python -m kit validate ../path` and `uv run python -m kit build ../path --work ../work` succeeded. The kit produced a 139 MiB compressed bundle.
- **Synthetic task passed.** The built serve image ran as UID 1000 with a read-only root, 2 CPUs, 4 GiB RAM, 512 PIDs and 1 GiB writable mounts for `/tmp` and `$HOME`. With Docker networking disabled, an in-container Gemini API fixture returned one Pi `write` tool call and a final summary. A WebSocket client verified the `write_file` request for `/app/hello.txt`, saved and checked the exact bytes, and received `done`. The final run completed in 3 seconds including container startup.
- **Pending.** Live Gemini access, evaluator egress, full `kit check`, and scored public tasks. The smoke used local fixtures and produced no PLE baseline score.

### NVIDIA API pilot · 23 November 2026

One NVIDIA playground request with reasoning enabled reported 228.88 s to first token and 230.29 s total. This is a single browser observation. At the same latency, 60 sequential requests would take about 3 h 50 min before tool work and retries, within a 6-hour task limit but with less time for producing deliverables. [NVIDIA latency metrics](https://docs.nvidia.com/nim/benchmarking/llm/metrics) · [PLE task limits](https://github.com/google-research/ple/blob/8320f0402fdca9f42476607f72bcfd5271cd50c9/eval/README.md#time-and-cost)

The pilot starts with a streaming API request from the VPS. Verify that a tool call completes and the model can use the resulting tool response to finish. If that passes, run one public task with `--trials 1` and record the exact endpoint, model, reasoning setting, request count, model wait, retries, task runtime, and score. An NVIDIA pilot is a local experiment. Stage 2 uses the sponsored model declared in `submission.yaml`. [PLE model guide](https://ple-bench.com/competition/guide#models)

## Evidence per task and attempt

Record the branch/commit, task, model, judge, dataset and evaluator revisions. Save the delivered output and inspect the public trial's trajectory and verifier feedback where available. From `results.json` capture measured/status, normalized score, raw reward, agent seconds and the reported input/output/cache token counts. Missing usage is unknown. Pi includes cache reads in the total input count. Estimate model cost with a recorded provider tariff and account for judge charges separately.

Keep the diagnostic metric for each experiment alongside score, runtime and cost. Track the team's target (at least 0.50 on **each** of the 29 public tasks) using per-task scores, lowest score and the count meeting the threshold. Record evaluator faults separately from measured agent failures. The [evaluator guide](https://github.com/google-research/ple/blob/8320f0402fdca9f42476607f72bcfd5271cd50c9/eval/README.md#read-the-results) describes the run output.
