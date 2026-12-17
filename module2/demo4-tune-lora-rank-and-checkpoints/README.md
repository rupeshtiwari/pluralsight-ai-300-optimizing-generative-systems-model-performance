<!-- nav:start -->
<p align="center">
  <a href="../../README.md"><b>← Course Home</b></a> ·
  <a href="../../app/docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 2 Overview</b></a> ·
  <a href="../../module2/demo3-train-lora-adapter/README.md"><b>← Module 2 · Demo 3</b></a> ·
  <a href="../../module3/demo1-evaluate-fine-tuned-candidates/README.md"><b>Module 3 · Demo 1 →</b></a>
</p>
<!-- nav:end -->

# Module 2 · Demo 4, Tune LoRA rank and select checkpoints in Azure ML

> ⚡ **Run offline walkthrough from anywhere:** `./lab demo m2-demo4` or `./lab run m2-demo4 1` from the repository root, or run `./steps/0N-*.sh` from this directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m2-demo4` (or `--m2d4` / `--clip ai300-m206`).

<div align="center">

<img width="100%" src="../../app/docs/learner-diagrams/nav-module2.svg" alt="Module 2 Demo 4 architecture" />

</div>

## Your scenario

Changing LoRA rank without holding learning rate, seed, data SHA-256, and environment constant invalidates any comparison. You launch a controlled `rank=8` Azure ML CPU run holding every other factor fixed against the `rank=4` run, enforce zero factor drift in `lora_select`, and shortlist both checkpoints for downstream evaluation.

## Your learning goals

- **TO2**: Implement advanced fine-tuning and model customization
- **EO2a**: Design and implement advanced fine-tuning methods
- **EO2c**: Monitor and optimize fine-tuned model performance

1. Sweep LoRA rank (`r=8` vs `r=4`) while enforcing zero controlled-factor drift *(TO2, EO2a)*
2. Inspect MLflow validation loss and adapter footprint across rank runs *(EO2c)*
3. Shortlist candidate adapter checkpoints for held-out Module 3 evaluation *(TO2, EO2c)*

## Your evidence path

```mermaid
flowchart LR
  S1["app/configs/m2-demo4.json<br/>(rank=8 vs baseline rank=4)"]
  S2["app/ai300/demos.py::lora_select<br/>(Controlled factor drift guard)"]
  S3["m2-demo4-azure-report.json<br/>(r=4 vs r=8 val_loss &amp; adapter_mb)"]
  S4["Shortlisted adapters<br/>(forwarded to Module 3 eval)"]
  S1 --> S2 --> S3 --> S4
```

## Optional Offline Preview Walkthrough (Sample Reports — No Azure Needed)

| Preview | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Preview 1 | `./steps/01-inspect-rank-sweep-config.sh` | `app/configs/m2-demo4.json` (`rank`), `app/ai300/demos.py` (`lora_select`) |
| Preview 2 | `./steps/02-inspect-checkpoint-lineage.sh` | `app/jobs/train_lora.py` (`result.json`, `data_sha256`, `validation_sha256`) |
| Preview 3 | `./steps/03-run-offline-preflight-and-rank-runs.sh` | `preflight_check.sh --offline` & `app/docs/sample-reports/m2-demo4-azure-report.json` (`runs`) |
| Preview 4 | `./steps/04-verify-shortlist-decision.sh` | `app/docs/sample-reports/m2-demo4-azure-report.json` (`decision`) |

---

## Live Azure Exercise (`m2-demo4-before` / `m2-demo4-after`)

[Course index](../../README.md) · [Setup](../../setup/README.md) · [Run guide](../../app/docs/run-demos.md)

**Module 2 · Clip 6 · 5 minutes · CPU Azure lab**

## What you will learn

- **TO2** — Implement advanced fine-tuning and model customization
- **EO2a** — Design and implement advanced fine-tuning methods
- **EO2c** — Monitor and optimize fine-tuned model performance

You operate the support-assistant project and make a decision from real retained evidence. Source is supplied; offline tests are not successful Azure execution.

## Prerequisites and Starting State

Complete [the shared setup](../../setup/README.md), authenticate your permitted Azure identity, configure existing course-owned resources, and inspect the declared controls in [`app/configs/m2-demo4.json`](../../app/configs/m2-demo4.json). Preserve your own changes before switching branches.

Required retained runs: `m2-demo3`, `m2-demo2`. Enter their actual run folders in `config.local.json` → `runs` before initializing this exercise. Their source/config/artifact hashes must match.

## Open and Check

From the cloned repository root:

```bash
git switch m2-demo4-before
# Activate .venv (Windows Git Bash: source .venv/Scripts/activate)
source .venv/bin/activate
./module2/demo4-tune-lora-rank-and-checkpoints/scripts/preflight_check.sh --offline
```

The offline command needs only Python standard-library source. Live checks use your actual resources; provisioning/inference/jobs can incur charges. `lab-up` prints a unique `evidence/m2-demo4/<UTC-uuid>/` folder. Stay at the repo root.

## Complete the Starter

The before branch intentionally leaves `app/ai300/demos.py:lora_select` unfinished. Open that function in VS Code and implement the numbered actions below using the supplied helpers and configuration. Shared infrastructure, earlier demo implementations and cleanup stay available. Live startup/steps stop with `STARTER` until the placeholder is replaced. An offline preflight checks prerequisites and reports the source state; it does not certify an unfinished solution.

Inspect the complete reference without switching or losing edits:

```bash
git fetch origin
git diff HEAD origin/m2-demo4-after -- app/ai300/demos.py
```

To run the supplied complete source instead of authoring the function, restore the reference file into this starter checkout, then run the full source checks:

```bash
git restore --source=origin/m2-demo4-after -- app/ai300/demos.py
python3 app/scripts/check_source.py
```

This restore replaces local edits to that file; commit your work first. [All before/after branches](../../app/docs/exercise-branches.md) explains safe switching and dependency evidence.

## Prepare Dependencies Under the Same Source

The evidence checks hash the complete engine, including `app/ai300/demos.py`. To reuse prior proof, restore the exact after source as shown above; the completed source matches main and every after reference. If you keep your own implementation, finish all source edits first, then rerun these prerequisite exercises in this order under that same unchanged working tree:

1. [m2-demo2](../../module2/demo2-generate-and-version-synthetic-data/README.md): complete its setup and numbered steps, retain its run folder, and set `config.local.json` → `runs.m2-demo2` to that folder.
2. [m2-demo3](../../module2/demo3-train-lora-adapter/README.md): complete its setup and numbered steps, retain its run folder, and set `config.local.json` → `runs.m2-demo3` to that folder.

Stay on this source tree while running prerequisite wrappers; do not switch to their starter branches or edit source between runs. After all accepted/completed dependency reports are available, initialize this demo. Configuration must also match each dependency’s consumed settings. A mismatch means rerun the affected proof, never rewrite its manifest. [Dependency evidence rules](../../app/docs/exercise-branches.md#preserve-dependency-evidence).

## Initialize the Live Run

Finish the source and prerequisite runs, then initialize from the repository root:

```bash
./module2/demo4-tune-lora-rank-and-checkpoints/scripts/preflight_check.sh --live
./module2/demo4-tune-lora-rank-and-checkpoints/scripts/lab-up.sh
```

## Source to Inspect

Open `app/ai300/demos.py:lora_select` in VS Code (file and named function). Related source: `app/ai300/demos.py`, `ai300/core.py`, `ai300/azure.py`, `app/configs/m2-demo4.json`, `app/jobs/train_lora.py`, `ai300/ml.py`.

## Jump to a Step

| Step | Action |
|---|---|
| [Step 1](#step-1) | Configure a second CPU command job that changes only the LoRA rank, with the alpha-to-rank ratio, base model, data splits, seed, learning rate, target modules, and training budget held fixed |
| [Step 2](#step-2) | Compare both completed runs in MLflow using validation loss, elapsed time, and task outputs, and judge whether the higher rank earns its extra CPU cost |
| [Step 3](#step-3) | Shortlist the best checkpoint from each run by validation loss, then save each adapter with the exact base-model revision, tokenizer, data, and environment versions |

## Step-to-Learning-Objective Mapping

| Step | Live Command | Outline LO & Sub-Element (TO*/EO*) | What This Proves & Engineering Decision |
|---|---|---|---|
| Step 1 | `./module2/demo4-tune-lora-rank-and-checkpoints/scripts/lab-step.sh 1` | TO2 · EO2a (controlled rank-only sweep) | Changes only LoRA rank while holding alpha/rank=2, data, seed, learning rate, and budget fixed. |
| Step 2 | `./module2/demo4-tune-lora-rank-and-checkpoints/scripts/lab-step.sh 2` | TO2 · EO2c (MLflow cost vs validation loss) | Verifies zero controlled-factor drift and compares validation loss and elapsed CPU time across ranks. |
| Step 3 | `./module2/demo4-tune-lora-rank-and-checkpoints/scripts/lab-step.sh 3` | TO2 · EO2a · EO2c (adapter shortlisting) | Shortlists best checkpoint per rank with immutable base revision, tokenizer, data, and environment lineage. |

## Timing & Off-Camera Workload Choreography

- **Clip Budget & Scope:** Preserves all **3 approved numbered steps** with genuine Azure ML CPU rank-8 training (`rank=8`, `alpha=16`).
- **Off-Camera Async Execution & Clean Cut:** **Step 1** submits the second CPU LoRA job. The CPU training window completes **off-camera** before **Step 2** compares both MLflow runs under matching `run_id` and UTC timestamps.
- **Resuming an Incomplete Step:** Rerun `./module2/demo4-tune-lora-rank-and-checkpoints/scripts/lab-step.sh 2` (or `./run-live-validation --demo m2-demo4 --resume --confirm-live`) once the rank-8 job is `Completed`.

## Approved Live Azure Lab Steps (3 Steps)

<a id="step-1"></a>

### Step 1 — Configure a second CPU command job that changes only the LoRA rank, with the alpha-to-rank ratio, base model, data splits, seed, learning rate, target modules, and training budget held fixed

```bash
./module2/demo4-tune-lora-rank-and-checkpoints/scripts/lab-step.sh 1
```

**Result:** the terminal prints the exact retained report path. Open `step-1-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `job_name`, `config`, `inputs`. These are contracts, not promised values.

**Decision and failure action:** Change only rank4 to rank8. The learning rate, seed, data, training budget and targets stay fixed; alpha/rank stays2. Both best-validation adapters are shortlisted for module3. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-2"></a>

### Step 2 — Compare both completed runs in MLflow using validation loss, elapsed time, and task outputs, and judge whether the higher rank earns its extra CPU cost

```bash
./module2/demo4-tune-lora-rank-and-checkpoints/scripts/lab-step.sh 2
```

**Result:** the terminal prints the exact retained report path. Open `step-2-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `first`, `second`, `controlled_factors`. These are contracts, not promised values.

**Decision and failure action:** Change only rank4 to rank8. The learning rate, seed, data, training budget and targets stay fixed; alpha/rank stays2. Both best-validation adapters are shortlisted for module3. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-3"></a>

### Step 3 — Shortlist the best checkpoint from each run by validation loss, then save each adapter with the exact base-model revision, tokenizer, data, and environment versions

```bash
./module2/demo4-tune-lora-rank-and-checkpoints/scripts/lab-step.sh 3
```

**Result:** the terminal prints the exact retained report path. Open `step-3-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `selected_job`, `candidate_versions`, `selection_rule`, `result`. These are contracts, not promised values.

**Decision and failure action:** Change only rank4 to rank8. The learning rate, seed, data, training budget and targets stay fixed; alpha/rank stays2. Both best-validation adapters are shortlisted for module3. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.

## Interpretation and Next Action

Change only rank4 to rank8. The learning rate, seed, data, training budget and targets stay fixed; alpha/rank stays2. Both best-validation adapters are shortlisted for module3.

A source check, completed job, passing validation gate, frozen final test and rollback proof are distinct states. If a gate rejects a candidate, retain the baseline and inspect individual failures.

## Cleanup and Evidence Retention

```bash
./module2/demo4-tune-lora-rank-and-checkpoints/scripts/lab-down.sh
```

Cleanup uses the retained resource/config snapshot. It only deletes candidate deployments created by the owning run; it leaves unrelated/name-collision deployments in place. Keep dependency artifacts, manual reviews and consumed-test ledgers. Do not clean up a live prerequisite endpoint until its dependent exercises are complete; retained endpoints/storage can remain billable. See [cleanup options](../../setup/README.md#troubleshooting-and-cleanup).


To clear only transient local `.state` pointers (preserving immutable `app/evidence/` and `.state/consumed-final-tests/`): `./lab reset m2-demo4` or `./setup/reset-lab.sh m2-demo4`.

## What You Achieved

You followed the stated objective actions, retained actual response identities and made an evidence-based decision. Azure runtime is NOT RUN in this source revision; validate it in your own authorized lab.

[Previous exercise](../../module2/demo3-train-lora-adapter/README.md) · [Next exercise](../../module3/demo1-evaluate-fine-tuned-candidates/README.md)

