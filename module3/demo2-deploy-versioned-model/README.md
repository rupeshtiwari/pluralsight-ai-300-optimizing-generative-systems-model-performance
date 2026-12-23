<!-- nav:start -->
<p align="center">
  <a href="../../README.md"><b>← Course Home</b></a> ·
  <a href="../../app/docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 3 Overview</b></a> ·
  <a href="../../module3/demo1-evaluate-fine-tuned-candidates/README.md"><b>← Module 3 · Demo 1</b></a> ·
  <a href="../../module3/demo3-optimize-and-test-endpoint/README.md"><b>Module 3 · Demo 3 →</b></a>
</p>
<!-- nav:end -->

# Module 3 · Demo 2, Deploy a versioned model to Azure ML

> ⚡ **Run offline walkthrough from anywhere:** `./lab demo m3-demo2` or `./lab run m3-demo2 1` from the repository root, or run `./steps/0N-*.sh` from this directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m3-demo2` (or `--m3d2` / `--clip ai300-m303`).

<div align="center">

<img width="100%" src="../../app/docs/learner-diagrams/nav-module3.svg" alt="Module 3 Demo 2 architecture" />

</div>

## Your scenario

Shipping an unverified adapter straight to live traffic risks serving mismatched tokenizer or base weights. You package a self-contained `custom_model` bundle with `identity.json`, deploy it to the managed online endpoint at `0%` candidate traffic (`100%` baseline), and verify the direct `azureml-model-deployment` header and JSON schema smoke test via `app/serving/score.py`.

## Your learning goals

- **TO2**: Implement advanced fine-tuning and model customization
- **EO2d**: Manage a fine-tuned model from development through production deployment

1. Register a self-contained `custom_model` bundle containing base model, LoRA adapter, tokenizer, and SHA-256 identity *(TO2, EO2d)*
2. Deploy the candidate to the Azure ML managed online endpoint with `traffic=0` (`100%` baseline) *(EO2d)*
3. Run a direct targeted smoke test against `app/serving/score.py` verifying HTTP 200, model identity, and schema validity *(TO2, EO2d)*

## Your evidence path

```mermaid
flowchart LR
  S1["app/configs/m3-demo2.json<br/>(traffic=0)"]
  S2["app/serving/score.py<br/>(init · run · runtime_versions · model_identity)"]
  S3["app/ai300/demos.py::model_deploy<br/>(custom_model · 0% traffic · direct smoke)"]
  S4["retained live report<br/>(deployment and identity observed)"]
  S1 --> S2 --> S3 --> S4
```

## Optional Offline Preview Walkthrough (Sample Reports — No Azure Needed)

The bundled HTTP 200 report is an offline example, not proof of a deployed endpoint. Start this live exercise only after a passing, reviewed candidate decision and verify the candidate and baseline identities on the actual endpoint.

| Preview | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Preview 1 | `./steps/01-inspect-zero-traffic-config.sh` | `app/configs/m3-demo2.json` (`traffic=0`), `app/ai300/demos.py` (`model_deploy`) |
| Preview 2 | `./steps/02-inspect-serving-score-contract.sh` | `app/serving/score.py` (`init`, `run`, `max_new_tokens` bounds) |
| Preview 3 | `./steps/03-run-offline-preflight-and-smoke-report.sh` | `preflight_check.sh --offline` & `app/docs/sample-reports/m3-demo2-azure-report.json` (`traffic`, `direct_smoke_test`) |
| Preview 4 | `./steps/04-verify-deploy-readiness.sh` | `app/docs/sample-reports/m3-demo2-azure-report.json` (`decision`) |

---

## Live Azure Exercise (`m3-demo2-before` / `m3-demo2-after`)

[Course index](../../README.md) · [Setup](../../setup/README.md) · [Run guide](../../app/docs/run-demos.md)

**Module 3 · Clip 3 · 5 minutes · CPU Azure lab**

## What you will learn

- **TO2** — Implement advanced fine-tuning and model customization
- **EO2d** — Manage a fine-tuned model from development through production deployment

You operate the support-assistant project and make a decision from real retained evidence. Source is supplied; offline tests are not successful Azure execution.

## Prerequisites and Starting State

Complete [the shared setup](../../setup/README.md), authenticate your permitted Azure identity, configure existing course-owned resources, and inspect the declared controls in [`app/configs/m3-demo2.json`](../../app/configs/m3-demo2.json). Preserve your own changes before switching branches.

Required retained runs: `m3-demo1`. Enter their actual run folders in `config.local.json` → `runs` before initializing this exercise. Their source/config/artifact hashes must match.

The dedicated baseline endpoint must already exist. If cleanup removed deployments, use `python -m ai300.setup restore-endpoint --from-run YOUR_RETAINED_RUN` with exact saved versions; do not replay a consumed final test.

## Open and Check

From the cloned repository root:

```bash
git switch m3-demo2-before
# Activate .venv (Windows Git Bash: source .venv/Scripts/activate)
source .venv/bin/activate
./module3/demo2-deploy-versioned-model/scripts/preflight_check.sh --offline
```

The offline command needs only Python standard-library source. Live checks use your actual resources; provisioning/inference/jobs can incur charges. `lab-up` prints a unique `evidence/m3-demo2/<UTC-uuid>/` folder. Stay at the repo root.

## Complete the Starter

The before branch intentionally leaves `app/ai300/demos.py:model_deploy` unfinished. Open that function in VS Code and implement the numbered actions below using the supplied helpers and configuration. Shared infrastructure, earlier demo implementations and cleanup stay available. Live startup/steps stop with `STARTER` until the placeholder is replaced. An offline preflight checks prerequisites and reports the source state; it does not certify an unfinished solution.

Inspect the complete reference without switching or losing edits:

```bash
git fetch origin
git diff HEAD origin/m3-demo2-after -- app/ai300/demos.py
```

To run the supplied complete source instead of authoring the function, restore the reference file into this starter checkout, then run the full source checks:

```bash
git restore --source=origin/m3-demo2-after -- app/ai300/demos.py
python3 app/scripts/check_source.py
```

This restore replaces local edits to that file; commit your work first. [All before/after branches](../../app/docs/exercise-branches.md) explains safe switching and dependency evidence.

## Prepare Dependencies Under the Same Source

The evidence checks hash the complete engine, including `app/ai300/demos.py`. To reuse prior proof, restore the exact after source as shown above; the completed source matches main and every after reference. If you keep your own implementation, finish all source edits first, then rerun these prerequisite exercises in this order under that same unchanged working tree:

1. [m2-demo2](../../module2/demo2-generate-and-version-synthetic-data/README.md): complete its setup and numbered steps, retain its run folder, and set `config.local.json` → `runs.m2-demo2` to that folder.
2. [m2-demo3](../../module2/demo3-train-lora-adapter/README.md): complete its setup and numbered steps, retain its run folder, and set `config.local.json` → `runs.m2-demo3` to that folder.
3. [m2-demo4](../../module2/demo4-tune-lora-rank-and-checkpoints/README.md): complete its setup and numbered steps, retain its run folder, and set `config.local.json` → `runs.m2-demo4` to that folder.
4. [m3-demo1](../../module3/demo1-evaluate-fine-tuned-candidates/README.md): complete its setup and numbered steps, retain its run folder, and set `config.local.json` → `runs.m3-demo1` to that folder.

Stay on this source tree while running prerequisite wrappers; do not switch to their starter branches or edit source between runs. After all accepted/completed dependency reports are available, initialize this demo. Configuration must also match each dependency’s consumed settings. A mismatch means rerun the affected proof, never rewrite its manifest. [Dependency evidence rules](../../app/docs/exercise-branches.md#preserve-dependency-evidence).

## Initialize the Live Run

Finish the source and prerequisite runs, then initialize from the repository root:

```bash
./module3/demo2-deploy-versioned-model/scripts/preflight_check.sh --live
./module3/demo2-deploy-versioned-model/scripts/lab-up.sh
```

## Source to Inspect

Open `app/ai300/demos.py:model_deploy` in VS Code (file and named function). Related source: `app/ai300/demos.py`, `ai300/core.py`, `ai300/azure.py`, `app/configs/m3-demo2.json`, `app/serving/score.py`, `environments/serve-conda.yml`.

## Jump to a Step

| Step | Action |
|---|---|
| [Step 1](#step-1) | Register a custom model asset containing the base-model revision, adapter, and tokenizer, linked to training data and validation evidence |
| [Step 2](#step-2) | Deploy the candidate with versioned scoring code and an Azure ML CPU inference environment to an existing managed online endpoint at zero traffic |
| [Step 3](#step-3) | Inspect the completed deployment and invoke it directly; verify the model identity and smoke-test responses while the baseline deployment continues serving |

## Step-to-Learning-Objective Mapping

| Step | Live Command | Outline LO & Sub-Element (TO*/EO*) | What This Proves & Engineering Decision |
|---|---|---|---|
| Step 1 | `./module3/demo2-deploy-versioned-model/scripts/lab-step.sh 1` | TO2 · EO2d (versioned custom model asset) | Packages base revision, LoRA adapter, tokenizer, and validation evidence into a registered Azure ML model. |
| Step 2 | `./module3/demo2-deploy-versioned-model/scripts/lab-step.sh 2` | TO2 · EO2d (zero-traffic candidate deploy) | Deploys candidate with pinned CPU serving environment and score.py at 0% routed traffic. |
| Step 3 | `./module3/demo2-deploy-versioned-model/scripts/lab-step.sh 3` | TO2 · EO2d (direct smoke & snapshot proof) | Verifies direct candidate model_identity while routed traffic stays 100% on baseline. |

## Timing & Off-Camera Workload Choreography

- **Clip Budget & Scope:** Preserves all **3 approved numbered steps** inside the planned clip duration.
- **Off-Camera Provisioning & Clean Cut:** **Step 2** submits the zero-traffic `ManagedOnlineDeployment` (`candidate`) creation. Endpoint container image pull and provisioning complete **off-camera** before a clean cut to **Step 3** (`provisioning_state == Succeeded` + direct smoke test), verified with matching `run_id` and timestamps.
- **Resuming an Incomplete Step:** If Step 3 reports `HOLD` while provisioning is still in progress, rerun `./module3/demo2-deploy-versioned-model/scripts/lab-step.sh 3` (or `./run-live-validation --demo m3-demo2 --resume --confirm-live`) after deployment reaches `Succeeded`.

## Approved Live Azure Lab Steps (3 Steps)

<a id="step-1"></a>

### Step 1 — Register a custom model asset containing the base-model revision, adapter, and tokenizer, linked to training data and validation evidence

```bash
./module3/demo2-deploy-versioned-model/scripts/lab-step.sh 1
```

**Result:** the terminal prints the exact retained report path. Open `step-1-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `model_id`, `model_identity`, `bundle_hashes`. These are contracts, not promised values.

**Decision and failure action:** The candidate stays at zero traffic while the baseline serves100percent. Model, code and environment identities are checked. A name collision is retained and cannot be deleted by an unrelated run. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-2"></a>

### Step 2 — Deploy the candidate with versioned scoring code and an Azure ML CPU inference environment to an existing managed online endpoint at zero traffic

```bash
./module3/demo2-deploy-versioned-model/scripts/lab-step.sh 2
```

**Result:** the terminal prints the exact retained report path. Open `step-2-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `candidate_deployment`, `environment`, `scoring_sha256`, `traffic_before`, `status`. These are contracts, not promised values.

**Decision and failure action:** The candidate stays at zero traffic while the baseline serves100percent. Model, code and environment identities are checked. A name collision is retained and cannot be deleted by an unrelated run. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-3"></a>

### Step 3 — Inspect the completed deployment and invoke it directly; verify the model identity and smoke-test responses while the baseline deployment continues serving

```bash
./module3/demo2-deploy-versioned-model/scripts/lab-step.sh 3
```

**Result:** the terminal prints the exact retained report path. Open `step-3-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `provisioning_state`, `traffic`, `model_identity`, `smoke_response`, `baseline_response`. These are contracts, not promised values.

**Decision and failure action:** The candidate stays at zero traffic while the baseline serves100percent. Model, code and environment identities are checked. A name collision is retained and cannot be deleted by an unrelated run. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.

## Interpretation and Next Action

The candidate stays at zero traffic while the baseline serves100percent. Model, code and environment identities are checked. A name collision is retained and cannot be deleted by an unrelated run.

A source check, completed job, passing validation gate, frozen final test and rollback proof are distinct states. If a gate rejects a candidate, retain the baseline and inspect individual failures.

## Cleanup and Evidence Retention

```bash
./module3/demo2-deploy-versioned-model/scripts/lab-down.sh
```

Cleanup uses the retained resource/config snapshot. It only deletes candidate deployments created by the owning run; it leaves unrelated/name-collision deployments in place. Keep dependency artifacts, manual reviews and consumed-test ledgers. Do not clean up a live prerequisite endpoint until its dependent exercises are complete; retained endpoints/storage can remain billable. See [cleanup options](../../setup/README.md#troubleshooting-and-cleanup).


To clear only transient local `.state` pointers (preserving immutable `app/evidence/` and `.state/consumed-final-tests/`): `./lab reset m3-demo2` or `./setup/reset-lab.sh m3-demo2`.

## What You Achieved

You followed the stated objective actions, retained actual response identities and made an evidence-based decision. Azure runtime is NOT RUN in this source revision; validate it in your own authorized lab.

[Previous exercise](../../module3/demo1-evaluate-fine-tuned-candidates/README.md) · [Next exercise](../../module3/demo3-optimize-and-test-endpoint/README.md)

