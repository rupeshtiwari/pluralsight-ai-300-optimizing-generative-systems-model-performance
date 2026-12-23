<!-- nav:start -->
<p align="center">
  <a href="../../README.md"><b>← Course Home</b></a> ·
  <a href="../../app/docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 3 Overview</b></a> ·
  <a href="../../module2/demo4-tune-lora-rank-and-checkpoints/README.md"><b>← Module 2 · Demo 4</b></a> ·
  <a href="../../module3/demo2-deploy-versioned-model/README.md"><b>Module 3 · Demo 2 →</b></a>
</p>
<!-- nav:end -->

# Module 3 · Demo 1, Evaluate fine-tuned candidates in Azure ML

> ⚡ **Run offline walkthrough from anywhere:** `./lab demo m3-demo1` or `./lab run m3-demo1 1` from the repository root, or run `./steps/0N-*.sh` from this directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m3-demo1` (or `--m3d1` / `--clip ai300-m302`).

<div align="center">

<img width="100%" src="../../app/docs/learner-diagrams/nav-module3.svg" alt="Module 3 Demo 1 architecture" />

</div>

## Your scenario

Lower validation loss does not guarantee schema-valid or policy-grounded answers. You run one Azure ML CPU evaluation job comparing the base `Qwen3-0.6B` model and both LoRA adapters (`r=4`, `r=8`) over identical `retrieved_context`, enforce per-query-type floors and `max_regression=0.0` via manual semantic review, and promote only a candidate that clears every gate.

## Your learning goals

- **TO2**: Implement advanced fine-tuning and model customization
- **EO2c**: Monitor and optimize fine-tuned model performance

1. Evaluate base, `r=4`, and `r=8` models over identical SHA-256-locked `retrieved_context` *(TO2, EO2c)*
2. Enforce `schema_validity`, `manual_correctness`, `manual_answer_support`, and zero slice regression *(EO2c)*
3. Record full training/validation SHA-256 lineage for the selected candidate, or retain the baseline when no candidate passes *(TO2, EO2c)*

## Your evidence path

```mermaid
flowchart LR
  S1["app/configs/m3-demo1.json<br/>(gates · minimum_by_query_type)"]
  S2["app/jobs/evaluate.py &amp; app/ai300/gates.py<br/>(identical retrieved_context · quality_checks)"]
  S3["app/ai300/demos.py::model_evaluate<br/>(manual semantic review + gate checks)"]
  S4["retained live report<br/>(PASS/REJECT from reviewed gates)"]
  S1 --> S2 --> S3 --> S4
```

## Optional Offline Preview Walkthrough (Sample Reports — No Azure Needed)

The bundled sample report illustrates the file shape and a possible result. Its rank-8 registration is not a live outcome or a promised decision. Use the actual Azure job, reviewed answer rows, and gate report before proceeding to deployment.

| Preview | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Preview 1 | `./steps/01-inspect-eval-gates-config.sh` | `app/configs/m3-demo1.json` (`gates`, `minimum_by_query_type`, `max_new_tokens`) |
| Preview 2 | `./steps/02-inspect-evaluate-job-and-quality-checks.sh` | `app/jobs/evaluate.py` (`retrieved_context_sha256`), `app/ai300/gates.py` (`quality_checks`), `app/ai300/demos.py` (`model_evaluate`) |
| Preview 3 | `./steps/03-run-offline-preflight-and-candidates.sh` | `preflight_check.sh --offline` & `app/docs/sample-reports/m3-demo1-azure-report.json` (`candidates`) |
| Preview 4 | `./steps/04-verify-registration-decision.sh` | `app/docs/sample-reports/m3-demo1-azure-report.json` (`decision`) |

---

## Live Azure Exercise (`m3-demo1-before` / `m3-demo1-after`)

[Course index](../../README.md) · [Setup](../../setup/README.md) · [Run guide](../../app/docs/run-demos.md)

**Module 3 · Clip 2 · 5 minutes · CPU Azure lab**

## What you will learn

- **TO2** — Implement advanced fine-tuning and model customization
- **EO2c** — Monitor and optimize fine-tuned model performance

You operate the support-assistant project and make a decision from real retained evidence. Source is supplied; offline tests are not successful Azure execution.

## Prerequisites and Starting State

Complete [the shared setup](../../setup/README.md), authenticate your permitted Azure identity, configure existing course-owned resources, and inspect the declared controls in [`app/configs/m3-demo1.json`](../../app/configs/m3-demo1.json). Preserve your own changes before switching branches.

Required retained runs: `m2-demo4`. Enter their actual run folders in `config.local.json` → `runs` before initializing this exercise. Their source/config/artifact hashes must match.

The dedicated baseline endpoint must already exist. If cleanup removed deployments, use `python -m ai300.setup restore-endpoint --from-run YOUR_RETAINED_RUN` with exact saved versions; do not replay a consumed final test.

## Open and Check

From the cloned repository root:

```bash
git switch m3-demo1-before
# Activate .venv (Windows Git Bash: source .venv/Scripts/activate)
source .venv/bin/activate
./module3/demo1-evaluate-fine-tuned-candidates/scripts/preflight_check.sh --offline
```

The offline command needs only Python standard-library source. Live checks use your actual resources; provisioning/inference/jobs can incur charges. `lab-up` prints a unique `evidence/m3-demo1/<UTC-uuid>/` folder. Stay at the repo root.

## Complete the Starter

The before branch intentionally leaves `app/ai300/demos.py:model_evaluate` unfinished. Open that function in VS Code and implement the numbered actions below using the supplied helpers and configuration. Shared infrastructure, earlier demo implementations and cleanup stay available. Live startup/steps stop with `STARTER` until the placeholder is replaced. An offline preflight checks prerequisites and reports the source state; it does not certify an unfinished solution.

Inspect the complete reference without switching or losing edits:

```bash
git fetch origin
git diff HEAD origin/m3-demo1-after -- app/ai300/demos.py
```

To run the supplied complete source instead of authoring the function, restore the reference file into this starter checkout, then run the full source checks:

```bash
git restore --source=origin/m3-demo1-after -- app/ai300/demos.py
python3 app/scripts/check_source.py
```

This restore replaces local edits to that file; commit your work first. [All before/after branches](../../app/docs/exercise-branches.md) explains safe switching and dependency evidence.

## Prepare Dependencies Under the Same Source

The evidence checks hash the complete engine, including `app/ai300/demos.py`. To reuse prior proof, restore the exact after source as shown above; the completed source matches main and every after reference. If you keep your own implementation, finish all source edits first, then rerun these prerequisite exercises in this order under that same unchanged working tree:

1. [m2-demo2](../../module2/demo2-generate-and-version-synthetic-data/README.md): complete its setup and numbered steps, retain its run folder, and set `config.local.json` → `runs.m2-demo2` to that folder.
2. [m2-demo3](../../module2/demo3-train-lora-adapter/README.md): complete its setup and numbered steps, retain its run folder, and set `config.local.json` → `runs.m2-demo3` to that folder.
3. [m2-demo4](../../module2/demo4-tune-lora-rank-and-checkpoints/README.md): complete its setup and numbered steps, retain its run folder, and set `config.local.json` → `runs.m2-demo4` to that folder.

Stay on this source tree while running prerequisite wrappers; do not switch to their starter branches or edit source between runs. After all accepted/completed dependency reports are available, initialize this demo. Configuration must also match each dependency’s consumed settings. A mismatch means rerun the affected proof, never rewrite its manifest. [Dependency evidence rules](../../app/docs/exercise-branches.md#preserve-dependency-evidence).

## Initialize the Live Run

Finish the source and prerequisite runs, then initialize from the repository root:

```bash
./module3/demo1-evaluate-fine-tuned-candidates/scripts/preflight_check.sh --live
./module3/demo1-evaluate-fine-tuned-candidates/scripts/lab-up.sh
```

## Source to Inspect

Open `app/ai300/demos.py:model_evaluate` in VS Code (file and named function). Related source: `app/ai300/demos.py`, `ai300/core.py`, `ai300/azure.py`, `app/configs/m3-demo1.json`, `app/jobs/evaluate.py`, `app/jobs/common.py`.

## Jump to a Step

| Step | Action |
|---|---|
| [Step 1](#step-1) | Submit an Azure ML evaluation job for the base model and both shortlisted adapters using the same domain and general-capability validation questions, retrieved context from the adopted search configuration, and generation settings |
| [Step 2](#step-2) | Inspect the completed job in MLflow, comparing task correctness, answer support, and schema validity by query type and reading concrete failures |
| [Step 3](#step-3) | Select the candidate against the validation gates and record the job, dataset, configuration, and per-example results |

## Step-to-Learning-Objective Mapping

| Step | Live Command | Outline LO & Sub-Element (TO*/EO*) | What This Proves & Engineering Decision |
|---|---|---|---|
| Step 1 | `./module3/demo1-evaluate-fine-tuned-candidates/scripts/lab-step.sh 1` | TO2 · EO2c (multi-candidate Azure ML eval) | Evaluates base and both shortlisted adapters using identical verified adopted_retrieval context. |
| Step 2 | `./module3/demo1-evaluate-fine-tuned-candidates/scripts/lab-step.sh 2` | TO2 · EO2c (per-query-type failure inspection) | Compares general, exact_identifier, and paraphrase results and prepares hash-bound human review. |
| Step 3 | `./module3/demo1-evaluate-fine-tuned-candidates/scripts/lab-step.sh 3` | TO2 · EO2c (validation gate & candidate lock) | Applies floor and max-regression gates across every query type and locks PASS/REJECT decision. |

## Timing & Off-Camera Workload Choreography

- **Clip Budget & Scope:** Preserves all **3 approved live steps**; **Step 1** submits the genuine CPU Azure ML evaluation job (`evaluate`) for `base`, `adapter`, and `adapter2`.
- **Off-Camera Async Job, Clean Cut & Human-Review `HOLD`:** Allow the CPU evaluation job to run **off-camera** until `Completed` before cutting to **Step 2** (matching `run_id` and `job_name` timestamps). Step 2 creates `model-validation-review.jsonl`; complete human review in VS Code before **Step 3**, or resume via `./module3/demo1-evaluate-fine-tuned-candidates/scripts/lab-step.sh 3` / `./run-live-validation --demo m3-demo1 --resume --confirm-live`.

## Approved Live Azure Lab Steps (3 Steps)

<a id="step-1"></a>

### Step 1 — Submit an Azure ML evaluation job for the base model and both shortlisted adapters using the same domain and general-capability validation questions, retrieved context from the adopted search configuration, and generation settings

```bash
./module3/demo1-evaluate-fine-tuned-candidates/scripts/lab-step.sh 1
```

**Result:** the terminal prints the exact retained report path. Open `step-1-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `job_name`, `config`, `inputs`. These are contracts, not promised values.

**Decision and failure action:** Before Step 3, complete model-validation-review.jsonl for base and both adapters. The evaluation uses the adopted retrieval output, including the exact retained tuned checkpoint when selected. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-2"></a>

### Step 2 — Inspect the completed job in MLflow, comparing task correctness, answer support, and schema validity by query type and reading concrete failures

```bash
./module3/demo1-evaluate-fine-tuned-candidates/scripts/lab-step.sh 2
```

**Result:** the terminal prints the exact retained report path. Open `step-2-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `status`, `failure_rows`, `result`, `manual_review_path`. These are contracts, not promised values.

**Decision and failure action:** Before Step 3, complete model-validation-review.jsonl for base and both adapters. The evaluation uses the adopted retrieval output, including the exact retained tuned checkpoint when selected. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-3"></a>

### Step 3 — Select the candidate against the validation gates and record the job, dataset, configuration, and per-example results

```bash
./module3/demo1-evaluate-fine-tuned-candidates/scripts/lab-step.sh 3
```

**Result:** the terminal prints the exact retained report path. Open `step-3-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `decision`, `gate_checks`, `base`, `candidate`, `evaluation_job`, `validation_hash`, `manual_semantic_review`. These are contracts, not promised values.

**Decision and failure action:** Before Step 3, complete model-validation-review.jsonl for base and both adapters. The evaluation uses the adopted retrieval output, including the exact retained tuned checkpoint when selected. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.

## Interpretation and Next Action

Before Step 3, complete model-validation-review.jsonl for base and both adapters. The evaluation uses the adopted retrieval output, including the exact retained tuned checkpoint when selected.

A source check, completed job, passing validation gate, frozen final test and rollback proof are distinct states. If a gate rejects a candidate, retain the baseline and inspect individual failures.

## Cleanup and Evidence Retention

```bash
./module3/demo1-evaluate-fine-tuned-candidates/scripts/lab-down.sh
```

Cleanup uses the retained resource/config snapshot. It only deletes candidate deployments created by the owning run; it leaves unrelated/name-collision deployments in place. Keep dependency artifacts, manual reviews and consumed-test ledgers. Do not clean up a live prerequisite endpoint until its dependent exercises are complete; retained endpoints/storage can remain billable. See [cleanup options](../../setup/README.md#troubleshooting-and-cleanup).


To clear only transient local `.state` pointers (preserving immutable `app/evidence/` and `.state/consumed-final-tests/`): `./lab reset m3-demo1` or `./setup/reset-lab.sh m3-demo1`.

## What You Achieved

You followed the stated objective actions, retained actual response identities and made an evidence-based decision. Azure runtime is NOT RUN in this source revision; validate it in your own authorized lab.

[Previous exercise](../../module2/demo4-tune-lora-rank-and-checkpoints/README.md) · [Next exercise](../../module3/demo2-deploy-versioned-model/README.md)

