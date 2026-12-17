<!-- nav:start -->
<p align="center">
  <a href="../../README.md"><b>← Course Home</b></a> ·
  <a href="../../app/docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 2 Overview</b></a> ·
  <a href="../../module2/demo2-generate-and-version-synthetic-data/README.md"><b>← Module 2 · Demo 2</b></a> ·
  <a href="../../module2/demo4-tune-lora-rank-and-checkpoints/README.md"><b>Module 2 · Demo 4 →</b></a>
</p>
<!-- nav:end -->

# Module 2 · Demo 3, Train a LoRA adapter in Azure ML

> ⚡ **Run offline walkthrough from anywhere:** `./lab demo m2-demo3` or `./lab run m2-demo3 1` from the repository root, or run `./steps/0N-*.sh` from this directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m2-demo3` (or `--m2d3` / `--clip ai300-m205`).

<div align="center">

<img width="100%" src="../../app/docs/learner-diagrams/nav-module2.svg" alt="Module 2 Demo 3 architecture" />

</div>

## Your scenario

Full-weight fine-tuning of a base LLM on small support JSONL datasets risks overfitting and exceeds bounded CPU budgets. You train a rank-4 LoRA adapter (`q_proj`, `v_proj`) on `Qwen3-0.6B` in FP32 on Azure ML CPU compute using response-only loss masking (`-100` on prompt tokens, `batch_size=1`, `seed=17`) and log epoch training vs validation loss to MLflow.

## Your learning goals

- **TO2**: Implement advanced fine-tuning and model customization
- **EO2a**: Design and implement advanced fine-tuning methods
- **EO2c**: Monitor and optimize fine-tuned model performance

1. Configure bounded FP32 LoRA training (`r=4`, `q_proj`/`v_proj`, `batch_size=1`) in Azure ML *(TO2, EO2a)*
2. Verify response-only label masking (`-100` on prompt tokens, no silent target truncation) in `app/jobs/common.py` *(EO2a)*
3. Monitor epoch training vs validation loss in MLflow and reload the selected best checkpoint *(EO2c)*

## Your evidence path

```mermaid
flowchart LR
  S1["app/configs/m2-demo3.json<br/>(rank=4 · seed=17 · max_length=512)"]
  S2["app/jobs/common.py::response_features<br/>(prompt mask -100 · no truncation)"]
  S3["app/jobs/train_lora.py &amp; app/ai300/demos.py::lora_train<br/>(CPU FP32 LoRA · MLflow)"]
  S4["m2-demo3-azure-report.json<br/>(epoch_1 vs epoch_2 val_loss)"]
  S1 --> S2 --> S3 --> S4
```

## Optional Offline Preview Walkthrough (Sample Reports — No Azure Needed)

| Preview | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Preview 1 | `./steps/01-inspect-lora-config.sh` | `app/configs/m2-demo3.json` (`rank`, `target_modules`, `max_length`, `batch_size`) |
| Preview 2 | `./steps/02-inspect-response-only-masking-and-lora-job.sh` | `app/jobs/common.py` (`response_features`), `app/jobs/train_lora.py`, `app/ai300/demos.py` (`lora_train`) |
| Preview 3 | `./steps/03-run-offline-preflight-and-mlflow-loss.sh` | `preflight_check.sh --offline` & `app/docs/sample-reports/m2-demo3-azure-report.json` (`lora`, `mlflow`) |
| Preview 4 | `./steps/04-verify-shortlist-decision.sh` | `app/docs/sample-reports/m2-demo3-azure-report.json` (`decision`) |

---

## Live Azure Exercise (`m2-demo3-before` / `m2-demo3-after`)

[Course index](../../README.md) · [Setup](../../setup/README.md) · [Run guide](../../app/docs/run-demos.md)

**Module 2 · Clip 5 · 5 minutes · CPU Azure lab**

## What you will learn

- **TO2** — Implement advanced fine-tuning and model customization
- **EO2a** — Design and implement advanced fine-tuning methods
- **EO2c** — Monitor and optimize fine-tuned model performance

You operate the support-assistant project and make a decision from real retained evidence. Source is supplied; offline tests are not successful Azure execution.

## Prerequisites and Starting State

Complete [the shared setup](../../setup/README.md), authenticate your permitted Azure identity, configure existing course-owned resources, and inspect the declared controls in [`app/configs/m2-demo3.json`](../../app/configs/m2-demo3.json). Preserve your own changes before switching branches.

Required retained runs: `m2-demo2`. Enter their actual run folders in `config.local.json` → `runs` before initializing this exercise. Their source/config/artifact hashes must match.

## Open and Check

From the cloned repository root:

```bash
git switch m2-demo3-before
# Activate .venv (Windows Git Bash: source .venv/Scripts/activate)
source .venv/bin/activate
./module2/demo3-train-lora-adapter/scripts/preflight_check.sh --offline
```

The offline command needs only Python standard-library source. Live checks use your actual resources; provisioning/inference/jobs can incur charges. `lab-up` prints a unique `evidence/m2-demo3/<UTC-uuid>/` folder. Stay at the repo root.

## Complete the Starter

The before branch intentionally leaves `app/ai300/demos.py:lora_train` unfinished. Open that function in VS Code and implement the numbered actions below using the supplied helpers and configuration. Shared infrastructure, earlier demo implementations and cleanup stay available. Live startup/steps stop with `STARTER` until the placeholder is replaced. An offline preflight checks prerequisites and reports the source state; it does not certify an unfinished solution.

Inspect the complete reference without switching or losing edits:

```bash
git fetch origin
git diff HEAD origin/m2-demo3-after -- app/ai300/demos.py
```

To run the supplied complete source instead of authoring the function, restore the reference file into this starter checkout, then run the full source checks:

```bash
git restore --source=origin/m2-demo3-after -- app/ai300/demos.py
python3 app/scripts/check_source.py
```

This restore replaces local edits to that file; commit your work first. [All before/after branches](../../app/docs/exercise-branches.md) explains safe switching and dependency evidence.

## Prepare Dependencies Under the Same Source

The evidence checks hash the complete engine, including `app/ai300/demos.py`. To reuse prior proof, restore the exact after source as shown above; the completed source matches main and every after reference. If you keep your own implementation, finish all source edits first, then rerun these prerequisite exercises in this order under that same unchanged working tree:

1. [m2-demo2](../../module2/demo2-generate-and-version-synthetic-data/README.md): complete its setup and numbered steps, retain its run folder, and set `config.local.json` → `runs.m2-demo2` to that folder.

Stay on this source tree while running prerequisite wrappers; do not switch to their starter branches or edit source between runs. After all accepted/completed dependency reports are available, initialize this demo. Configuration must also match each dependency’s consumed settings. A mismatch means rerun the affected proof, never rewrite its manifest. [Dependency evidence rules](../../app/docs/exercise-branches.md#preserve-dependency-evidence).

## Initialize the Live Run

Finish the source and prerequisite runs, then initialize from the repository root:

```bash
./module2/demo3-train-lora-adapter/scripts/preflight_check.sh --live
./module2/demo3-train-lora-adapter/scripts/lab-up.sh
```

## Source to Inspect

Open `app/ai300/demos.py:lora_train` in VS Code (file and named function). Related source: `app/ai300/demos.py`, `ai300/core.py`, `ai300/azure.py`, `app/configs/m2-demo3.json`, `app/jobs/train_lora.py`, `app/jobs/common.py`, `environments/train-conda.yml`.

## Jump to a Step

| Step | Action |
|---|---|
| [Step 1](#step-1) | Configure Qwen3-0.6B supervised training with Transformers and PEFT, choosing LoRA rank, target modules, learning rate, batch size, and response-only loss |
| [Step 2](#step-2) | Submit the CPU command job, then track training and validation loss for the completed run in Azure ML through MLflow |
| [Step 3](#step-3) | Diagnose divergence between training and validation loss, then inspect base and adapted validation responses for memorization and task errors before further tuning |

## Step-to-Learning-Objective Mapping

| Step | Live Command | Outline LO & Sub-Element (TO*/EO*) | What This Proves & Engineering Decision |
|---|---|---|---|
| Step 1 | `./module2/demo3-train-lora-adapter/scripts/lab-step.sh 1` | TO2 · EO2a (LoRA & response-only loss config) | Configures Qwen3-0.6B PEFT LoRA with prompt labels masked to -100 so only JSON response and EOS contribute to loss. |
| Step 2 | `./module2/demo3-train-lora-adapter/scripts/lab-step.sh 2` | TO2 · EO2c (CPU LoRA job & MLflow loss) | Submits bounded CPU LoRA training job and collects genuine training/validation loss history in MLflow. |
| Step 3 | `./module2/demo3-train-lora-adapter/scripts/lab-step.sh 3` | TO2 · EO2a · EO2c (divergence diagnosis) | Detects train/val divergence and inspects actual base vs adapted outputs before any hyperparameter tuning. |

## Timing & Off-Camera Workload Choreography

- **Clip Budget & Scope:** This demo retains all **3 approved numbered steps** without simulating CPU LoRA training durations.
- **Off-Camera Async Execution & Clean Cut:** **Step 2** submits the `Qwen3-0.6B` CPU LoRA job (`train_lora`) and verifies `Completed` status. Allow the CPU training job to finish **off-camera** between initial submission and final Step 2 inspection; clean cut into **Step 3** once `report.json` records matching `run_id`, `job_name`, and UTC timestamps.
- **Resuming an Incomplete Step:** Rerun `./module2/demo3-train-lora-adapter/scripts/lab-step.sh 2` after the Azure ML job finishes (or `./run-live-validation --demo m2-demo3 --resume --confirm-live`).

## Approved Live Azure Lab Steps (3 Steps)

<a id="step-1"></a>

### Step 1 — Configure Qwen3-0.6B supervised training with Transformers and PEFT, choosing LoRA rank, target modules, learning rate, batch size, and response-only loss

```bash
./module2/demo3-train-lora-adapter/scripts/lab-step.sh 1
```

**Result:** the terminal prints the exact retained report path. Open `step-1-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `configuration`, `data_assets`, `response_only_loss`. These are contracts, not promised values.

**Decision and failure action:** Keep data/environment/model identities with the completed CPU job. Read actual training/validation loss and human-readable model outputs; do not infer task quality from loss alone. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-2"></a>

### Step 2 — Submit the CPU command job, then track training and validation loss for the completed run in Azure ML through MLflow

```bash
./module2/demo3-train-lora-adapter/scripts/lab-step.sh 2
```

**Result:** the terminal prints the exact retained report path. Open `step-2-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `job_name`, `status`, `output_path`, `result`. These are contracts, not promised values.

**Decision and failure action:** Keep data/environment/model identities with the completed CPU job. Read actual training/validation loss and human-readable model outputs; do not infer task quality from loss alone. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-3"></a>

### Step 3 — Diagnose divergence between training and validation loss, then inspect base and adapted validation responses for memorization and task errors before further tuning

```bash
./module2/demo3-train-lora-adapter/scripts/lab-step.sh 3
```

**Result:** the terminal prints the exact retained report path. Open `step-3-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `history`, `divergence_observed`, `base`, `adapted`, `selected_epoch`. These are contracts, not promised values.

**Decision and failure action:** Keep data/environment/model identities with the completed CPU job. Read actual training/validation loss and human-readable model outputs; do not infer task quality from loss alone. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.

## Interpretation and Next Action

Keep data/environment/model identities with the completed CPU job. Read actual training/validation loss and human-readable model outputs; do not infer task quality from loss alone.

A source check, completed job, passing validation gate, frozen final test and rollback proof are distinct states. If a gate rejects a candidate, retain the baseline and inspect individual failures.

## Cleanup and Evidence Retention

```bash
./module2/demo3-train-lora-adapter/scripts/lab-down.sh
```

Cleanup uses the retained resource/config snapshot. It only deletes candidate deployments created by the owning run; it leaves unrelated/name-collision deployments in place. Keep dependency artifacts, manual reviews and consumed-test ledgers. Do not clean up a live prerequisite endpoint until its dependent exercises are complete; retained endpoints/storage can remain billable. See [cleanup options](../../setup/README.md#troubleshooting-and-cleanup).


To clear only transient local `.state` pointers (preserving immutable `app/evidence/` and `.state/consumed-final-tests/`): `./lab reset m2-demo3` or `./setup/reset-lab.sh m2-demo3`.

## What You Achieved

You followed the stated objective actions, retained actual response identities and made an evidence-based decision. Azure runtime is NOT RUN in this source revision; validate it in your own authorized lab.

[Previous exercise](../../module2/demo2-generate-and-version-synthetic-data/README.md) · [Next exercise](../../module2/demo4-tune-lora-rank-and-checkpoints/README.md)

