<!-- nav:start -->
<p align="center">
  <a href="../../README.md"><b>← Course Home</b></a> ·
  <a href="../../app/docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 2 Overview</b></a> ·
  <a href="../../module2/demo1-fine-tune-domain-embeddings/README.md"><b>← Module 2 · Demo 1</b></a> ·
  <a href="../../module2/demo3-train-lora-adapter/README.md"><b>Module 2 · Demo 3 →</b></a>
</p>
<!-- nav:end -->

# Module 2 · Demo 2, Generate and version synthetic data with Foundry

> ⚡ **Run offline walkthrough from anywhere:** `./lab demo m2-demo2` or `./lab run m2-demo2 1` from the repository root, or run `./steps/0N-*.sh` from this directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m2-demo2` (or `--m2d2` / `--clip ai300-m204`).

<div align="center">

<img width="100%" src="../../app/docs/learner-diagrams/nav-module2.svg" alt="Module 2 Demo 2 architecture" />

</div>

## Your scenario

Unreviewed synthetic training examples can leak test policies into training or hallucinate wrong policy numbers. You generate candidate JSONL pairs from training-only sources via Microsoft Foundry (`gpt-5.6-luna` per outline / `gpt-5.4-mini` owner-approved default), enforce `source_group` split separation (`train`, `validation`, `test`), require human acceptance (`manual_review_required=true`), and register versioned immutable Azure ML data assets with SHA-256 provenance.

## Your learning goals

- **TO2**: Implement advanced fine-tuning and model customization
- **EO2b**: Create and manage synthetic data for fine-tuning

1. Generate synthetic support JSONL examples solely from `train` split source documents via Foundry *(TO2, EO2b)*
2. Enforce `source_group` isolation and human review to reject policy-drift examples before training *(EO2b)*
3. Register immutable versioned Azure ML data assets with SHA-256 lineage for downstream LoRA training *(TO2, EO2b)*

## Your evidence path

```mermaid
flowchart LR
  S1["app/configs/m2-demo2.json &amp; app/data/corpus.jsonl<br/>(manual_review_required=true)"]
  S2["app/ai300/core.py::validate_splits<br/>(train · val · test source_group isolation)"]
  S3["app/ai300/demos.py::synthetic_data<br/>(Foundry generation + human review)"]
  S4["m2-demo2-azure-report.json<br/>(36 approved · 12 rejected · versioned assets)"]
  S1 --> S2 --> S3 --> S4
```

## Optional Offline Preview Walkthrough (Sample Reports — No Azure Needed)

| Preview | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Preview 1 | `./steps/01-inspect-synthetic-config-and-splits.sh` | `app/configs/m2-demo2.json` (`manual_review_required`), `app/ai300/core.py` (`validate_splits`) |
| Preview 2 | `./steps/02-inspect-synthetic-data-workflow.sh` | `app/ai300/demos.py` (`synthetic_data`), `app/ai300/core.py` (`prepare_manual_review`, `manual_review`) |
| Preview 3 | `./steps/03-run-offline-preflight-and-review-counts.sh` | `preflight_check.sh --offline` & `app/docs/sample-reports/m2-demo2-azure-report.json` |
| Preview 4 | `./steps/04-verify-registered-data-assets.sh` | `app/docs/sample-reports/m2-demo2-azure-report.json` (`decision`) |

---

## Live Azure Exercise (`m2-demo2-before` / `m2-demo2-after`)

[Course index](../../README.md) · [Setup](../../setup/README.md) · [Run guide](../../app/docs/run-demos.md)

**Module 2 · Clip 4 · 4 minutes · CPU Azure lab**

## What you will learn

- **TO2** — Implement advanced fine-tuning and model customization
- **EO2b** — Create and manage synthetic data for fine-tuning

You operate the support-assistant project and make a decision from real retained evidence. Source is supplied; offline tests are not successful Azure execution.

## Prerequisites and Starting State

Complete [the shared setup](../../setup/README.md), authenticate your permitted Azure identity, configure existing course-owned resources, and inspect the declared controls in [`app/configs/m2-demo2.json`](../../app/configs/m2-demo2.json). Preserve your own changes before switching branches.

## Open and Check

From the cloned repository root:

```bash
git switch m2-demo2-before
# Activate .venv (Windows Git Bash: source .venv/Scripts/activate)
source .venv/bin/activate
./module2/demo2-generate-and-version-synthetic-data/scripts/preflight_check.sh --offline
```

The offline command needs only Python standard-library source. Live checks use your actual resources; provisioning/inference/jobs can incur charges. `lab-up` prints a unique `evidence/m2-demo2/<UTC-uuid>/` folder. Stay at the repo root.

## Complete the Starter

The before branch intentionally leaves `app/ai300/demos.py:synthetic_data` unfinished. Open that function in VS Code and implement the numbered actions below using the supplied helpers and configuration. Shared infrastructure, earlier demo implementations and cleanup stay available. Live startup/steps stop with `STARTER` until the placeholder is replaced. An offline preflight checks prerequisites and reports the source state; it does not certify an unfinished solution.

Inspect the complete reference without switching or losing edits:

```bash
git fetch origin
git diff HEAD origin/m2-demo2-after -- app/ai300/demos.py
```

To run the supplied complete source instead of authoring the function, restore the reference file into this starter checkout, then run the full source checks:

```bash
git restore --source=origin/m2-demo2-after -- app/ai300/demos.py
python3 app/scripts/check_source.py
```

This restore replaces local edits to that file; commit your work first. [All before/after branches](../../app/docs/exercise-branches.md) explains safe switching and dependency evidence.

## Initialize the Live Run

Finish the source and prerequisite runs, then initialize from the repository root:

```bash
./module2/demo2-generate-and-version-synthetic-data/scripts/preflight_check.sh --live
./module2/demo2-generate-and-version-synthetic-data/scripts/lab-up.sh
```

## Source to Inspect

Open `app/ai300/demos.py:synthetic_data` in VS Code (file and named function). Related source: `app/ai300/demos.py`, `ai300/core.py`, `ai300/azure.py`, `app/configs/m2-demo2.json`, `data/corpus.jsonl`.

> **Tech-Stack Substitution Notice (`OWNER_APPROVED_SUBSTITUTION` — `P047`, `P127`):** The canonical approved outline specifies **`gpt-5.6-luna` (`2026-07-09`)**, called strictly by `foundry_deployment` (`app/course-contract.json` → `model_substitution_approval`, approved by Rupesh Tiwari). `app/config.example.json` defaults to **`gpt-5.4-mini` (`2026-03-17`)** with `require_deployment_identity_match: true`, rejecting any model/version mismatch with `HOLD`.

## Jump to a Step

| Step | Action |
|---|---|
| [Step 1](#step-1) | Call the Microsoft Foundry deployment (gpt-5.6-luna per canonical outline / gpt-5.4-mini owner-approved default) to generate support-response examples from training-source documents, logging source, prompt, and generator versions |
| [Step 2](#step-2) | Check JSONL structure, duplicate prompts, source references, and split leakage with Python; manually accept or reject examples by checking their claims against the source |
| [Step 3](#step-3) | Register accepted examples, rejection reasons, hashes, and separate validation and test files as versioned Azure ML data assets |

## Step-to-Learning-Objective Mapping

| Step | Live Command | Outline LO & Sub-Element (TO*/EO*) | What This Proves & Engineering Decision |
|---|---|---|---|
| Step 1 | `./module2/demo2-generate-and-version-synthetic-data/scripts/lab-step.sh 1` | TO2 · EO2b (Foundry synthetic generation) | Generates training-only JSONL pairs via Foundry deployment with source, prompt, generator version, and token tracking. |
| Step 2 | `./module2/demo2-generate-and-version-synthetic-data/scripts/lab-step.sh 2` | TO2 · EO2b (leakage checks & human review) | Enforces train-only source_group isolation and mandatory human ACCEPT/REJECT review before training. |
| Step 3 | `./module2/demo2-generate-and-version-synthetic-data/scripts/lab-step.sh 3` | TO2 · EO2b (immutable versioned data assets) | Registers accepted/rejected/validation/test JSONLs as SHA-256-tagged Azure ML data assets with test split isolated. |

## Timing & Off-Camera Workload Choreography

- **Clip Budget & Scope:** Keeps its **3 approved live steps** inside the planned clip duration.
- **Exact Human-Review `HOLD` Checkpoint & Resumption:** After **Step 1** generates `generated.jsonl` and `review.jsonl`, edit `review.jsonl` in VS Code (`ACCEPT`/`REJECT`, `reason`, `reviewer`), then continue with `./module2/demo2-generate-and-version-synthetic-data/scripts/lab-step.sh 2` (or `./run-live-validation --demo m2-demo2 --resume --confirm-live`).

## Approved Live Azure Lab Steps (3 Steps)

<a id="step-1"></a>

### Step 1 — Call the Microsoft Foundry deployment (gpt-5.6-luna per canonical outline / gpt-5.4-mini owner-approved default) to generate support-response examples from training-source documents, logging source, prompt, and generator versions

```bash
./module2/demo2-generate-and-version-synthetic-data/scripts/lab-step.sh 1
```

**Result:** the terminal prints the exact retained report path. Open `step-1-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `generated_path`, `review_path`, `examples`. These are contracts, not promised values.

**Decision and failure action:** After step1, open review.jsonl in VS Code. Compare every example with its exact training-source document; fill ACCEPT or REJECT, a reason and reviewer. Do not alter hashes or auto-approve. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-2"></a>

### Step 2 — Check JSONL structure, duplicate prompts, source references, and split leakage with Python; manually accept or reject examples by checking their claims against the source

```bash
./module2/demo2-generate-and-version-synthetic-data/scripts/lab-step.sh 2
```

**Result:** the terminal prints the exact retained report path. Open `step-2-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `accepted`, `rejected`, `data_path`, `hashes`. These are contracts, not promised values.

**Decision and failure action:** After step1, open review.jsonl in VS Code. Compare every example with its exact training-source document; fill ACCEPT or REJECT, a reason and reviewer. Do not alter hashes or auto-approve. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-3"></a>

### Step 3 — Register accepted examples, rejection reasons, hashes, and separate validation and test files as versioned Azure ML data assets

```bash
./module2/demo2-generate-and-version-synthetic-data/scripts/lab-step.sh 3
```

**Result:** the terminal prints the exact retained report path. Open `step-3-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `data_assets`, `version`, `final_test_separate`. These are contracts, not promised values.

**Decision and failure action:** After step1, open review.jsonl in VS Code. Compare every example with its exact training-source document; fill ACCEPT or REJECT, a reason and reviewer. Do not alter hashes or auto-approve. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.

## Interpretation and Next Action

After step1, open review.jsonl in VS Code. Compare every example with its exact training-source document; fill ACCEPT or REJECT, a reason and reviewer. Do not alter hashes or auto-approve.

A source check, completed job, passing validation gate, frozen final test and rollback proof are distinct states. If a gate rejects a candidate, retain the baseline and inspect individual failures.

## Cleanup and Evidence Retention

```bash
./module2/demo2-generate-and-version-synthetic-data/scripts/lab-down.sh
```

Cleanup uses the retained resource/config snapshot. It only deletes candidate deployments created by the owning run; it leaves unrelated/name-collision deployments in place. Keep dependency artifacts, manual reviews and consumed-test ledgers. Do not clean up a live prerequisite endpoint until its dependent exercises are complete; retained endpoints/storage can remain billable. See [cleanup options](../../setup/README.md#troubleshooting-and-cleanup).


To clear only transient local `.state` pointers (preserving immutable `app/evidence/` and `.state/consumed-final-tests/`): `./lab reset m2-demo2` or `./setup/reset-lab.sh m2-demo2`.

## What You Achieved

You followed the stated objective actions, retained actual response identities and made an evidence-based decision. Azure runtime is NOT RUN in this source revision; validate it in your own authorized lab.

[Previous exercise](../../module2/demo1-fine-tune-domain-embeddings/README.md) · [Next exercise](../../module2/demo3-train-lora-adapter/README.md)

