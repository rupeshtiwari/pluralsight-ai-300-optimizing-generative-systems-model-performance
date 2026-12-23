<!-- nav:start -->
<p align="center">
  <a href="../../README.md"><b>← Course Home</b></a> ·
  <a href="../../app/docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 3 Overview</b></a> ·
  <a href="../../module3/demo3-optimize-and-test-endpoint/README.md"><b>← Module 3 · Demo 3</b></a>
</p>
<!-- nav:end -->

# Module 3 · Demo 4, Monitor canary traffic and verify rollback in Azure ML

> ⚡ **Run offline walkthrough from anywhere:** `./lab demo m3-demo4` or `./lab run m3-demo4 1` from the repository root, or run `./steps/0N-*.sh` from this directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m3-demo4` (or `--m3d4` / `--clip ai300-m305`).

<div align="center">

<img width="100%" src="../../app/docs/learner-diagrams/nav-module3.svg" alt="Module 3 Demo 4 architecture" />

</div>

## Your scenario

A release is not safe just because a canary answers a few prompts—you must verify live Azure Monitor telemetry and prove rollback works before promotion. You shift traffic to `90/10`, inspect latency P95, CPU/memory, and 2xx/4xx/5xx metrics, then restore `100%` baseline traffic and verify recovery gates pass.

## Your learning goals

- **TO2**: Implement advanced fine-tuning and model customization
- **EO2c**: Monitor and optimize fine-tuned model performance
- **EO2d**: Manage a fine-tuned model from development through production deployment

1. Route bounded `90/10` canary traffic (`requests=60`) with fail-safe baseline restoration on error *(TO2, EO2d)*
2. Verify Azure Monitor telemetry (`RequestLatency_P95`, CPU/memory, 2xx/4xx/5xx) and manual semantic gates *(EO2c)*
3. Rehearse and verify `100%` baseline rollback recovery before approving release *(TO2, EO2d)*

## Your evidence path

```mermaid
flowchart LR
  S1["app/configs/m3-demo4.json<br/>(requests=60 · quality &amp; resource gates)"]
  S2["app/ai300/demos.py::_canary_step<br/>(90/10 split · Azure Monitor telemetry)"]
  S3["app/ai300/demos.py::canary_rollback<br/>(100% baseline restoration &amp; recovery gates)"]
  S4["retained live report<br/>(gate decision and routed recovery evidence)"]
  S1 --> S2 --> S3 --> S4
```

## Optional Offline Preview Walkthrough (Sample Reports — No Azure Needed)

The bundled approval and rollback report is an offline example. A live release requires the observed 90/10 identities, scoped Monitor series, reviewed answers, and routed baseline responses after restoration; a requested traffic split alone is insufficient.

| Preview | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Preview 1 | `./steps/01-inspect-canary-and-rollback-config.sh` | `app/configs/m3-demo4.json` (`requests`, `latency_budget_ms`, `quality_gates`, `resource_gates`) |
| Preview 2 | `./steps/02-inspect-canary-safety-restore.sh` | `app/ai300/demos.py` (`_canary_step`, `canary_rollback`), `app/ai300/gates.py` (`sample_counts`) |
| Preview 3 | `./steps/03-run-offline-preflight-and-canary-metrics.sh` | `preflight_check.sh --offline` & `app/docs/sample-reports/m3-demo4-azure-report.json` (`canary_90_10`, `rollback_rehearsal`) |
| Preview 4 | `./steps/04-verify-release-approval.sh` | `app/docs/sample-reports/m3-demo4-azure-report.json` (`decision`) |

---

## Live Azure Exercise (`m3-demo4-before` / `m3-demo4-after`)

[Course index](../../README.md) · [Setup](../../setup/README.md) · [Run guide](../../app/docs/run-demos.md)

**Module 3 · Clip 5 · 5 minutes · CPU Azure lab**

## What you will learn

- **TO2** — Implement advanced fine-tuning and model customization
- **EO2c** — Monitor and optimize fine-tuned model performance
- **EO2d** — Manage a fine-tuned model from development through production deployment

You operate the support-assistant project and make a decision from real retained evidence. Source is supplied; offline tests are not successful Azure execution.

## Prerequisites and Starting State

Complete [the shared setup](../../setup/README.md), authenticate your permitted Azure identity, configure existing course-owned resources, and inspect the declared controls in [`app/configs/m3-demo4.json`](../../app/configs/m3-demo4.json). Preserve your own changes before switching branches.

Required retained runs: `m3-demo3`. Enter their actual run folders in `config.local.json` → `runs` before initializing this exercise. Their source/config/artifact hashes must match.

The dedicated baseline endpoint must already exist. If cleanup removed deployments, use `python -m ai300.setup restore-endpoint --from-run YOUR_RETAINED_RUN` with exact saved versions; do not replay a consumed final test.

## Open and Check

From the cloned repository root:

```bash
git switch m3-demo4-before
# Activate .venv (Windows Git Bash: source .venv/Scripts/activate)
source .venv/bin/activate
./module3/demo4-monitor-canary-and-verify-rollback/scripts/preflight_check.sh --offline
```

The offline command needs only Python standard-library source. Live checks use your actual resources; provisioning/inference/jobs can incur charges. `lab-up` prints a unique `evidence/m3-demo4/<UTC-uuid>/` folder. Stay at the repo root.

Prepare the normal latency alert once after `lab-up`, before numbered steps:

```bash
python -m ai300.cli --demo m3-demo4 prepare-alert
```

This is explicit setup. The numbered metric-inspection step reads the prepared rule; it does not create a forced failure.

## Complete the Starter

The before branch intentionally leaves `app/ai300/demos.py:_canary_step` unfinished. Open that function in VS Code and implement the numbered actions below using the supplied helpers and configuration. Shared infrastructure, earlier demo implementations and cleanup stay available. Live startup/steps stop with `STARTER` until the placeholder is replaced. An offline preflight checks prerequisites and reports the source state; it does not certify an unfinished solution.

Inspect the complete reference without switching or losing edits:

```bash
git fetch origin
git diff HEAD origin/m3-demo4-after -- app/ai300/demos.py
```

To run the supplied complete source instead of authoring the function, restore the reference file into this starter checkout, then run the full source checks:

```bash
git restore --source=origin/m3-demo4-after -- app/ai300/demos.py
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
6. [m3-demo3](../../module3/demo3-optimize-and-test-endpoint/README.md): complete its setup and numbered steps, retain its run folder, and set `config.local.json` → `runs.m3-demo3` to that folder.

Stay on this source tree while running prerequisite wrappers; do not switch to their starter branches or edit source between runs. After all accepted/completed dependency reports are available, initialize this demo. Configuration must also match each dependency’s consumed settings. A mismatch means rerun the affected proof, never rewrite its manifest. [Dependency evidence rules](../../app/docs/exercise-branches.md#preserve-dependency-evidence).

## Initialize the Live Run

Finish the source and prerequisite runs, then initialize from the repository root:

```bash
./module3/demo4-monitor-canary-and-verify-rollback/scripts/preflight_check.sh --live
./module3/demo4-monitor-canary-and-verify-rollback/scripts/lab-up.sh
```

## Source to Inspect

Open `app/ai300/demos.py:canary_rollback` in VS Code (file and named function). Related source: `app/ai300/demos.py`, `ai300/core.py`, `ai300/azure.py`, `app/configs/m3-demo4.json`, `app/serving/score.py`.

## Jump to a Step

| Step | Action |
|---|---|
| [Step 1](#step-1) | Allocate 90 percent of managed endpoint traffic to the baseline and 10 percent to the candidate; send enough labeled test traffic to meet each gate’s minimum sample size, and record which deployment served each response |
| [Step 2](#step-2) | Inspect Request Latency P95 split by deployment, Requests Per Minute split by deployment and status-code class, and the prepared Azure Monitor alert rule on Request Latency P95 |
| [Step 3](#step-3) | Check the candidate’s canary responses and serving metrics against the predeclared gates, and stop promotion on any failure |
| [Step 4](#step-4) | Exercise the rollback path by restoring 100 percent traffic to the baseline, then verify the routed model identity and responses before the promotion decision |

## Step-to-Learning-Objective Mapping

| Step | Live Command | Outline LO & Sub-Element (TO*/EO*) | What This Proves & Engineering Decision |
|---|---|---|---|
| Step 1 | `./module3/demo4-monitor-canary-and-verify-rollback/scripts/lab-step.sh 1` | TO2 · EO2d (90/10 bounded canary traffic) | Routes 90/10 traffic with fail-safe baseline restoration on error until per-query-type minimums are met. |
| Step 2 | `./module3/demo4-monitor-canary-and-verify-rollback/scripts/lab-step.sh 2` | TO2 · EO2c (Azure Monitor P95 & RPM check) | Reads RequestLatency_P95, RequestsPerMinute (2xx/4xx/5xx), and prepared alert rule. |
| Step 3 | `./module3/demo4-monitor-canary-and-verify-rollback/scripts/lab-step.sh 3` | TO2 · EO2c · EO2d (canary promotion gate) | Verifies semantic, resource, and latency gates or stops promotion and restores 100% baseline. |
| Step 4 | `./module3/demo4-monitor-canary-and-verify-rollback/scripts/lab-step.sh 4` | TO2 · EO2d (100% rollback verification) | Restores 100% baseline traffic, verifies routed identity and recovery gates, and proves safe rollback. |

## Timing & Off-Camera Workload Choreography

- **Approved Clip Budget (`5 minutes`) & Observation Windows:** Genuine `90/10` canary traffic (`requests=60`, `>=120s`), Azure Monitor `PT1M` bucket ingestion, and `100%` baseline rollback recovery observation (`>=120s`) exceed the `5-minute` clip duration and require human semantic review between steps.
- **Off-Camera Execution, Clean Cuts & Authentic Run Evidence:** Run `prepare-alert`, Step 1 `90/10` canary traffic + Azure Monitor ingestion wait, and Step 4 initial recovery workload **off-camera** where needed, retaining the genuine `run_id` and UTC telemetry windows (`canary_started_at`..`canary_finished_at`, `rollback-recovery-observations.json`). Clean cuts occur after Step 1 traffic capture, Step 2 telemetry readback, and Step 4 recovery capture.
- **Exact Human-Review `HOLD` Checkpoints & Resumption:**
  1. **Before Step 3 (`canary-review.jsonl`):** Complete `correct`, `supported`, `reason`, `reviewer` for every routed canary row in `canary-review.jsonl`, then run `./module3/demo4-monitor-canary-and-verify-rollback/scripts/lab-step.sh 3`.
  2. **During Step 4 (`rollback-recovery-review.jsonl`):** Step 4 restores `100%` baseline traffic and writes `rollback-recovery-observations.json`, then stops at `HOLD` for human review. Fill `rollback-recovery-review.jsonl` in VS Code and resume the **same Step 4** without replaying traffic: `./module3/demo4-monitor-canary-and-verify-rollback/scripts/lab-step.sh 4` (or `./run-live-validation --demo m3-demo4 --resume --confirm-live`).

## Approved Live Azure Lab Steps (4 Steps)

<a id="step-1"></a>

### Step 1 — Allocate 90 percent of managed endpoint traffic to the baseline and 10 percent to the candidate; send enough labeled test traffic to meet each gate’s minimum sample size, and record which deployment served each response

```bash
./module3/demo4-monitor-canary-and-verify-rollback/scripts/lab-step.sh 1
```

**Result:** the terminal prints the exact retained report path. Open `step-1-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `traffic`, `rows`, `sample_counts`, `manual_review_path`. These are contracts, not promised values.

**Decision and failure action:** Step 1 sends bounded 90/10 routed traffic until each deployment/query type meets its declared sample minimum, or restores baseline on failure. Step 2 only reads the prepared alert and actual metric window. Before Step 3, complete canary-review.jsonl. Step 4 always restores 100 percent baseline, even when every gate passes. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-2"></a>

### Step 2 — Inspect Request Latency P95 split by deployment, Requests Per Minute split by deployment and status-code class, and the prepared Azure Monitor alert rule on Request Latency P95

```bash
./module3/demo4-monitor-canary-and-verify-rollback/scripts/lab-step.sh 2
```

**Result:** the terminal prints the exact retained report path. Open `step-2-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `alert_id`, `alert`, `metric_snapshot`, `telemetry_status`. These are contracts, not promised values.

**Decision and failure action:** Step 1 sends bounded 90/10 routed traffic until each deployment/query type meets its declared sample minimum, or restores baseline on failure. Step 2 only reads the prepared alert and actual metric window. Before Step 3, complete canary-review.jsonl. Step 4 always restores 100 percent baseline, even when every gate passes. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-3"></a>

### Step 3 — Check the candidate’s canary responses and serving metrics against the predeclared gates, and stop promotion on any failure

```bash
./module3/demo4-monitor-canary-and-verify-rollback/scripts/lab-step.sh 3
```

**Result:** the terminal prints the exact retained report path. Open `step-3-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `decision`, `failed_gates`, `gate_checks`, `manual_semantic_review`. These are contracts, not promised values.

**Decision and failure action:** Step 1 sends bounded 90/10 routed traffic until each deployment/query type meets its declared sample minimum, or restores baseline on failure. Step 2 only reads the prepared alert and actual metric window. Before Step 3, complete canary-review.jsonl. Step 4 always restores 100 percent baseline, even when every gate passes. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-4"></a>

### Step 4 — Exercise the rollback path by restoring 100 percent traffic to the baseline, then verify the routed model identity and responses before the promotion decision

```bash
./module3/demo4-monitor-canary-and-verify-rollback/scripts/lab-step.sh 4
```

Step 4 restores 100 percent baseline traffic before collecting its recovery workload. Open the retained `rollback-recovery-review.jsonl` in the run root, compare every response with its supplied context/reference, and fill `correct`, `supported`, `reason` and `reviewer`. Rerun the same step 4 command to collect the completed review and telemetry. The runner reuses `rollback-recovery-observations.json` and its original time window; it does not repeat the final test or replace an observed recovery workload.

Rollback is verified only after the baseline passes the unchanged quality, per-query-type sample, schema, latency, successful-request and CPU/memory gates. A missing review, delayed telemetry or failing gate leaves traffic at 100 percent baseline and reports HOLD. Inspect `gate_checks`, `failed_gates`, `manual_semantic_review` and `request_outcome_rates`; restored traffic alone is not verified recovery.

**Result:** the terminal prints the exact retained report path. Open `step-4-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `traffic`, `rollback_verified`, `routed_responses`, `recovery_metrics`. These are contracts, not promised values.

**Decision and failure action:** Step 1 sends bounded 90/10 routed traffic until each deployment/query type meets its declared sample minimum, or restores baseline on failure. Step 2 only reads the prepared alert and actual metric window. Before Step 3, complete canary-review.jsonl. Step 4 always restores 100 percent baseline, even when every gate passes. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.

## Interpretation and Next Action

Step 1 sends bounded 90/10 routed traffic until each deployment/query type meets its declared sample minimum, or restores baseline on failure. Step 2 only reads the prepared alert and actual metric window. Before Step 3, complete canary-review.jsonl. Step 4 always restores 100 percent baseline, even when every gate passes.

A source check, completed job, passing validation gate, frozen final test and rollback proof are distinct states. If a gate rejects a candidate, retain the baseline and inspect individual failures. Canary step3 can stop promotion; still run step4 to exercise baseline restoration.

## Cleanup and Evidence Retention

```bash
./module3/demo4-monitor-canary-and-verify-rollback/scripts/lab-down.sh
```

Cleanup uses the retained resource/config snapshot. It only deletes candidate deployments created by the owning run; it leaves unrelated/name-collision deployments in place. Keep dependency artifacts, manual reviews and consumed-test ledgers. Do not clean up a live prerequisite endpoint until its dependent exercises are complete; retained endpoints/storage can remain billable. See [cleanup options](../../setup/README.md#troubleshooting-and-cleanup).


To clear only transient local `.state` pointers (preserving immutable `app/evidence/` and `.state/consumed-final-tests/`): `./lab reset m3-demo4` or `./setup/reset-lab.sh m3-demo4`.

## What You Achieved

You followed the stated objective actions, retained actual response identities and made an evidence-based decision. Azure runtime is NOT RUN in this source revision; validate it in your own authorized lab.

[Previous exercise](../../module3/demo3-optimize-and-test-endpoint/README.md) · [Next exercise](../../README.md)

