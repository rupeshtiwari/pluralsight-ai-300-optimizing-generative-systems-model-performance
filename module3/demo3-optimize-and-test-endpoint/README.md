<!-- nav:start -->
<p align="center">
  <a href="../../README.md"><b>← Course Home</b></a> ·
  <a href="../../app/docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 3 Overview</b></a> ·
  <a href="../../module3/demo2-deploy-versioned-model/README.md"><b>← Module 3 · Demo 2</b></a> ·
  <a href="../../module3/demo4-monitor-canary-and-verify-rollback/README.md"><b>Module 3 · Demo 4 →</b></a>
</p>
<!-- nav:end -->

# Module 3 · Demo 3, Optimize and test the Azure model endpoint

> ⚡ **Run offline walkthrough from anywhere:** `./lab demo m3-demo3` or `./lab run m3-demo3 1` from the repository root, or run `./steps/0N-*.sh` from this directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m3-demo3` (or `--m3d3` / `--clip ai300-m304`).

<div align="center">

<img width="100%" src="../../app/docs/learner-diagrams/nav-module3.svg" alt="Module 3 Demo 3 architecture" />

</div>

## Your scenario

Capping `max_new_tokens=64` lowers latency but clips multi-step revocation answers (`NS-922`). You benchmark `64` vs `96` output tokens on validation queries against P95 latency (`<=30000` ms), CPU/memory resource gates, and manual semantic review, freeze the winning setting, and record a single-use final-test ledger so the test split is never re-opened for tuning.

## Your learning goals

- **TO2**: Implement advanced fine-tuning and model customization
- **EO2c**: Monitor and optimize fine-tuned model performance
- **EO2d**: Manage a fine-tuned model from development through production deployment

1. Benchmark `max_new_tokens` (`64` vs `96`) on the candidate endpoint at `0%` live traffic *(TO2, EO2c)*
2. Freeze the winning endpoint timeout and token limit only after manual semantic and resource gates pass *(EO2c, EO2d)*
3. Run the single-use held-out final test and record its immutable `.state/consumed-final-tests` ledger *(EO2d)*

## Your evidence path

```mermaid
flowchart LR
  S1["app/configs/m3-demo3.json<br/>(token_limits=[64,96] · resource_gates)"]
  S2["app/ai300/demos.py::endpoint_test<br/>(validation benchmark + frozen release)"]
  S3["app/ai300/gates.py &amp; single-use ledger<br/>(.state/consumed-final-tests)"]
  S4["retained live report<br/>(validated cap and single-use test)"]
  S1 --> S2 --> S3 --> S4
```

## Optional Offline Preview Walkthrough (Sample Reports — No Azure Needed)

The sample freeze at 96 tokens is illustrative. Choose a cap only from the live validation answers and telemetry. Open the held-out final test once for that frozen configuration; never rerun a consumed test for recording.

| Preview | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Preview 1 | `./steps/01-inspect-endpoint-optimization-config.sh` | `app/configs/m3-demo3.json` (`token_limits`, `latency_budget_ms`, `resource_gates`, `request_timeout_ms`) |
| Preview 2 | `./steps/02-inspect-single-use-test-ledger.sh` | `app/ai300/demos.py` (`endpoint_test`, `consumed-final-tests`, `frozen-release.json`) |
| Preview 3 | `./steps/03-run-offline-preflight-and-benchmark.sh` | `preflight_check.sh --offline` & `app/docs/sample-reports/m3-demo3-azure-report.json` (`benchmark`) |
| Preview 4 | `./steps/04-verify-frozen-token-decision.sh` | `app/docs/sample-reports/m3-demo3-azure-report.json` (`final_test_ledger`, `decision`) |

---

## Live Azure Exercise (`m3-demo3-before` / `m3-demo3-after`)

[Course index](../../README.md) · [Setup](../../setup/README.md) · [Run guide](../../app/docs/run-demos.md)

**Module 3 · Clip 4 · 4 minutes · CPU Azure lab**

## What you will learn

- **TO2** — Implement advanced fine-tuning and model customization
- **EO2c** — Monitor and optimize fine-tuned model performance
- **EO2d** — Manage a fine-tuned model from development through production deployment

You operate the support-assistant project and make a decision from real retained evidence. Source is supplied; offline tests are not successful Azure execution.

## Prerequisites and Starting State

Complete [the shared setup](../../setup/README.md), authenticate your permitted Azure identity, configure existing course-owned resources, and inspect the declared controls in [`app/configs/m3-demo3.json`](../../app/configs/m3-demo3.json). Preserve your own changes before switching branches.

Required retained runs: `m3-demo2`. Enter their actual run folders in `config.local.json` → `runs` before initializing this exercise. Their source/config/artifact hashes must match.

The dedicated baseline endpoint must already exist. If cleanup removed deployments, use `python -m ai300.setup restore-endpoint --from-run YOUR_RETAINED_RUN` with exact saved versions; do not replay a consumed final test.

## Open and Check

From the cloned repository root:

```bash
git switch m3-demo3-before
# Activate .venv (Windows Git Bash: source .venv/Scripts/activate)
source .venv/bin/activate
./module3/demo3-optimize-and-test-endpoint/scripts/preflight_check.sh --offline
```

The offline command needs only Python standard-library source. Live checks use your actual resources; provisioning/inference/jobs can incur charges. `lab-up` prints a unique `evidence/m3-demo3/<UTC-uuid>/` folder. Stay at the repo root.

## Complete the Starter

The before branch intentionally leaves `app/ai300/demos.py:endpoint_test` unfinished. Open that function in VS Code and implement the numbered actions below using the supplied helpers and configuration. Shared infrastructure, earlier demo implementations and cleanup stay available. Live startup/steps stop with `STARTER` until the placeholder is replaced. An offline preflight checks prerequisites and reports the source state; it does not certify an unfinished solution.

Inspect the complete reference without switching or losing edits:

```bash
git fetch origin
git diff HEAD origin/m3-demo3-after -- app/ai300/demos.py
```

To run the supplied complete source instead of authoring the function, restore the reference file into this starter checkout, then run the full source checks:

```bash
git restore --source=origin/m3-demo3-after -- app/ai300/demos.py
python3 app/scripts/check_source.py
```

This restore replaces local edits to that file; commit your work first. [All before/after branches](../../app/docs/exercise-branches.md) explains safe switching and dependency evidence.

## Prepare Dependencies Under the Same Source

The evidence checks hash the complete engine, including `app/ai300/demos.py`. To reuse prior proof, restore the exact after source as shown above; the completed source matches main and every after reference. If you keep your own implementation, finish all source edits first, then rerun these prerequisite exercises in this order under that same unchanged working tree:

1. [m2-demo2](../../module2/demo2-generate-and-version-synthetic-data/README.md): complete its setup and numbered steps, retain its run folder, and set `config.local.json` → `runs.m2-demo2` to that folder.
2. [m2-demo3](../../module2/demo3-train-lora-adapter/README.md): complete its setup and numbered steps, retain its run folder, and set `config.local.json` → `runs.m2-demo3` to that folder.
3. [m2-demo4](../../module2/demo4-tune-lora-rank-and-checkpoints/README.md): complete its setup and numbered steps, retain its run folder, and set `config.local.json` → `runs.m2-demo4` to that folder.
4. [m3-demo1](../../module3/demo1-evaluate-fine-tuned-candidates/README.md): complete its setup and numbered steps, retain its run folder, and set `config.local.json` → `runs.m3-demo1` to that folder.
5. [m3-demo2](../../module3/demo2-deploy-versioned-model/README.md): complete its setup and numbered steps, retain its run folder, and set `config.local.json` → `runs.m3-demo2` to that folder.

Stay on this source tree while running prerequisite wrappers; do not switch to their starter branches or edit source between runs. After all accepted/completed dependency reports are available, initialize this demo. Configuration must also match each dependency’s consumed settings. A mismatch means rerun the affected proof, never rewrite its manifest. [Dependency evidence rules](../../app/docs/exercise-branches.md#preserve-dependency-evidence).

## Initialize the Live Run

Finish the source and prerequisite runs, then initialize from the repository root:

```bash
./module3/demo3-optimize-and-test-endpoint/scripts/preflight_check.sh --live
./module3/demo3-optimize-and-test-endpoint/scripts/lab-up.sh
```

## Source to Inspect

Open `app/ai300/demos.py:endpoint_test` in VS Code (file and named function). Related source: `app/ai300/demos.py`, `ai300/core.py`, `ai300/azure.py`, `app/configs/m3-demo3.json`, `app/serving/score.py`.

## Jump to a Step

| Step | Action |
|---|---|
| [Step 1](#step-1) | Benchmark the candidate deployment directly with a fixed validation workload; compare output-length limits using latency, output tokens, CPU and memory utilization, and answer quality |
| [Step 2](#step-2) | Freeze the selected model, environment, and inference settings (output-length limit and request timeout), then run the untouched domain and general-capability test set against the candidate and baseline deployments |
| [Step 3](#step-3) | Store the final test report and release configuration with the model version in Azure ML |

## Step-to-Learning-Objective Mapping

| Step | Live Command | Outline LO & Sub-Element (TO*/EO*) | What This Proves & Engineering Decision |
|---|---|---|---|
| Step 1 | `./module3/demo3-optimize-and-test-endpoint/scripts/lab-step.sh 1` | TO2 · EO2c (validation max_new_tokens tune) | Benchmarks token limits on validation split with CPU/memory/latency/semantic review and token breakdown. |
| Step 2 | `./module3/demo3-optimize-and-test-endpoint/scripts/lab-step.sh 2` | TO2 · EO2d (single-use final test freeze) | Freezes release settings, locks single-use test ledger, and runs baseline vs candidate on untouched test split. |
| Step 3 | `./module3/demo3-optimize-and-test-endpoint/scripts/lab-step.sh 3` | TO2 · EO2c · EO2d (final release gate) | Applies Azure Monitor CPU/memory/latency and human semantic gates to approve or reject release. |

## Timing & Off-Camera Workload Choreography

- **Approved Clip Budget (`4 minutes`) & Workload Window:** Step 1 (`token_limits=[64, 96]`, `minimum_observation_seconds=120`) and Step 2 (baseline + candidate untouched final test, each `>=120s`) require **`4 × 120s = 8+ minutes`** of genuine live endpoint workload plus human semantic review — exceeding the `4-minute` clip runtime.
- **Off-Camera Execution, Clean Cuts & Authentic Run Evidence:** Both bounded `>=120s` workload runs execute **off-camera** ahead of the walkthrough cut, retaining genuine `validation-benchmarks.json` and `final-test` observations with matching `run_id` and UTC window timestamps (`window_start`..`window_end`, `window_complete: true`). Clean cuts occur at the end of Step 1 workload collection and Step 2 workload collection.
- **Exact Human-Review `HOLD` Checkpoints:**
  1. **Step 1 `HOLD` (`validation-limits-review.jsonl`):** Complete `correct`, `supported`, `reason`, `reviewer` for all benchmark rows, then resume the **same Step 1**: `./module3/demo3-optimize-and-test-endpoint/scripts/lab-step.sh 1` (or `./run-live-validation --demo m3-demo3 --resume --confirm-live`).
  2. **Step 2 → Step 3 `HOLD` (`final-test-review.jsonl`):** Before running Step 3, review both `baseline` and `candidate` rows in `final-test-review.jsonl`, then execute `./module3/demo3-optimize-and-test-endpoint/scripts/lab-step.sh 3`.

## Approved Live Azure Lab Steps (3 Steps)

<a id="step-1"></a>

### Step 1 — Benchmark the candidate deployment directly with a fixed validation workload; compare output-length limits using latency, output tokens, CPU and memory utilization, and answer quality

```bash
./module3/demo3-optimize-and-test-endpoint/scripts/lab-step.sh 1
```

**Result:** the terminal prints the exact retained report path. Open `step-1-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `benchmarks`, `utilization_evidence`, `selected_max_new_tokens`. These are contracts, not promised values.

**Decision and failure action:** Compare output limits using separate workload time windows and Azure Monitor samples. Before Step 3, complete final-test-review.jsonl for BOTH baseline and candidate. The final test is consumed once; a rejection needs a new untouched test set after tuning. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-2"></a>

### Step 2 — Freeze the selected model, environment, and inference settings (output-length limit and request timeout), then run the untouched domain and general-capability test set against the candidate and baseline deployments

```bash
./module3/demo3-optimize-and-test-endpoint/scripts/lab-step.sh 2
```

**Result:** the terminal prints the exact retained report path. Open `step-2-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `frozen_release`, `frozen_release_sha256`, `final_test`, `manual_review_path`. These are contracts, not promised values.

**Decision and failure action:** Compare output limits using separate workload time windows and Azure Monitor samples. Before Step 3, complete final-test-review.jsonl for BOTH baseline and candidate. The final test is consumed once; a rejection needs a new untouched test set after tuning. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-3"></a>

### Step 3 — Store the final test report and release configuration with the model version in Azure ML

```bash
./module3/demo3-optimize-and-test-endpoint/scripts/lab-step.sh 3
```

**Result:** the terminal prints the exact retained report path. Open `step-3-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `release_decision`, `gate_checks`, `baseline_comparison`, `mlflow_run_id`. These are contracts, not promised values.

**Decision and failure action:** Compare output limits using separate workload time windows and Azure Monitor samples. Before Step 3, complete final-test-review.jsonl for BOTH baseline and candidate. The final test is consumed once; a rejection needs a new untouched test set after tuning. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.

## Interpretation and Next Action

Compare output limits using separate workload time windows and Azure Monitor samples. Before Step 3, complete final-test-review.jsonl for BOTH baseline and candidate. The final test is consumed once; a rejection needs a new untouched test set after tuning.

A source check, completed job, passing validation gate, frozen final test and rollback proof are distinct states. If a gate rejects a candidate, retain the baseline and inspect individual failures.

## Cleanup and Evidence Retention

```bash
./module3/demo3-optimize-and-test-endpoint/scripts/lab-down.sh
```

Cleanup uses the retained resource/config snapshot. It only deletes candidate deployments created by the owning run; it leaves unrelated/name-collision deployments in place. Keep dependency artifacts, manual reviews and consumed-test ledgers. Do not clean up a live prerequisite endpoint until its dependent exercises are complete; retained endpoints/storage can remain billable. See [cleanup options](../../setup/README.md#troubleshooting-and-cleanup).


To clear only transient local `.state` pointers (preserving immutable `app/evidence/` and `.state/consumed-final-tests/`): `./lab reset m3-demo3` or `./setup/reset-lab.sh m3-demo3`.

## What You Achieved

You followed the stated objective actions, retained actual response identities and made an evidence-based decision. Azure runtime is NOT RUN in this source revision; validate it in your own authorized lab.

[Previous exercise](../../module3/demo2-deploy-versioned-model/README.md) · [Next exercise](../../module3/demo4-monitor-canary-and-verify-rollback/README.md)

