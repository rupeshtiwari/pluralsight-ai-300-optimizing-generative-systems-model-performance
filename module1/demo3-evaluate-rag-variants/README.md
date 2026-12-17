<!-- nav:start -->
<p align="center">
  <a href="../../README.md"><b>← Course Home</b></a> ·
  <a href="../../app/docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 1 Overview</b></a> ·
  <a href="../../module1/demo2-hybrid-search-and-semantic-reranking/README.md"><b>← Module 1 · Demo 2</b></a> ·
  <a href="../../module2/demo1-fine-tune-domain-embeddings/README.md"><b>Module 2 · Demo 1 →</b></a>
</p>
<!-- nav:end -->

# Module 1 · Demo 3, Evaluate RAG variants with Azure services

> ⚡ **Run offline walkthrough from anywhere:** `./lab demo m1-demo3` or `./lab run m1-demo3 1` from the repository root, or run `./steps/0N-*.sh` from this directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m1-demo3` (or `--m1d3` / `--clip ai300-m105`).

<div align="center">

<img width="100%" src="../../app/docs/learner-diagrams/nav-module1.svg" alt="Module 1 Demo 3 architecture" />

</div>

## Your scenario

Higher retrieval recall means little if the generated answer still cites obsolete `30m` policy text. You predeclare an A/B experiment contract (`sessions=24`, `primary_metric=manual_answer_support`, `stop_rule=fixed_sessions_no_early_efficacy`), keep Foundry generation fixed, compare retrieval variants A and B with manual semantic review, and separate diagnostic `answer_support_proxy` mismatches from human review.

## Your learning goals

- **TO1**: Optimize retrieval-augmented generation (RAG) performance and accuracy
- **EO1d**: Evaluate and improve RAG system performance by using relevance metrics and A/B testing frameworks

1. Predeclare the fixed-session A/B experiment contract before the first retrieval or assignment *(TO1, EO1d)*
2. Run end-to-end RAG evaluation with fixed Foundry generation while inspecting retrieved sources and manual answer support *(EO1d)*
3. Interpret A/B deltas and synthetic-session correlation limits without early stopping *(TO1, EO1d)*

## Your evidence path

```mermaid
flowchart LR
  S1["app/configs/m1-demo3.json<br/>(sessions=24 · fixed_sessions_no_early_efficacy)"]
  S2["app/ai300/demos.py::ab_experiment_contract<br/>&amp; rag_ab"]
  S3["app/ai300/core.py<br/>(assignment · answer_metrics · manual_review)"]
  S4["m1-demo3-azure-report.json<br/>(baseline vs candidate · decision)"]
  S1 --> S2 --> S3 --> S4
```

## Optional Offline Preview Walkthrough (Sample Reports — No Azure Needed)

| Preview | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Preview 1 | `./steps/01-inspect-ab-contract-config.sh` | `app/configs/m1-demo3.json` (`sessions`, `primary_metric`, `stop_rule`), `app/ai300/demos.py` (`ab_experiment_contract`) |
| Preview 2 | `./steps/02-inspect-rag-metrics-and-assignment.sh` | `app/ai300/core.py` (`assignment`, `answer_metrics`, `manual_review`), `app/ai300/demos.py` (`rag_ab`) |
| Preview 3 | `./steps/03-run-offline-preflight-and-variants.sh` | `preflight_check.sh --offline` & `app/docs/sample-reports/m1-demo3-azure-report.json` (`baseline`, `candidate`) |
| Preview 4 | `./steps/04-verify-ab-decision.sh` | `app/docs/sample-reports/m1-demo3-azure-report.json` (`decision`) |

---

## Live Azure Exercise (`m1-demo3-before` / `m1-demo3-after`)

[Course index](../../README.md) · [Setup](../../setup/README.md) · [Run guide](../../app/docs/run-demos.md)

**Module 1 · Clip 5 · 6 minutes · CPU Azure lab**

## What you will learn

- **TO1** — Optimize retrieval-augmented generation (RAG) performance and accuracy
- **EO1d** — Evaluate and improve RAG system performance by using relevance metrics and A/B testing frameworks

You operate the support-assistant project and make a decision from real retained evidence. Source is supplied; offline tests are not successful Azure execution.

## Prerequisites and Starting State

Complete [the shared setup](../../setup/README.md), authenticate your permitted Azure identity, configure existing course-owned resources, and inspect the declared controls in [`app/configs/m1-demo3.json`](../../app/configs/m1-demo3.json). Preserve your own changes before switching branches.

## Open and Check

From the cloned repository root:

```bash
git switch m1-demo3-before
# Activate .venv (Windows Git Bash: source .venv/Scripts/activate)
source .venv/bin/activate
./module1/demo3-evaluate-rag-variants/scripts/preflight_check.sh --offline
```

The offline command needs only Python standard-library source. Live checks use your actual resources; provisioning/inference/jobs can incur charges. `lab-up` prints a unique `evidence/m1-demo3/<UTC-uuid>/` folder. Stay at the repo root.

## Complete the Starter

The before branch intentionally leaves `app/ai300/demos.py:rag_ab` unfinished. Open that function in VS Code and implement the numbered actions below using the supplied helpers and configuration. Shared infrastructure, earlier demo implementations and cleanup stay available. Live startup/steps stop with `STARTER` until the placeholder is replaced. An offline preflight checks prerequisites and reports the source state; it does not certify an unfinished solution.

Inspect the complete reference without switching or losing edits:

```bash
git fetch origin
git diff HEAD origin/m1-demo3-after -- app/ai300/demos.py
```

To run the supplied complete source instead of authoring the function, restore the reference file into this starter checkout, then run the full source checks:

```bash
git restore --source=origin/m1-demo3-after -- app/ai300/demos.py
python3 app/scripts/check_source.py
```

This restore replaces local edits to that file; commit your work first. [All before/after branches](../../app/docs/exercise-branches.md) explains safe switching and dependency evidence.

## Initialize the Live Run

Finish the source and prerequisite runs, then initialize from the repository root:

```bash
./module1/demo3-evaluate-rag-variants/scripts/preflight_check.sh --live
./module1/demo3-evaluate-rag-variants/scripts/lab-up.sh
```

## Source to Inspect

Open `app/ai300/demos.py:rag_ab` in VS Code (file and named function). Related source: `app/ai300/demos.py`, `ai300/core.py`, `ai300/azure.py`, `app/configs/m1-demo3.json`, `data/queries.jsonl`.

## Predeclared Experiment Contract

Before the first retrieval, `rag_ab` retains `ab-experiment-contract.json` in the run root. It records `primary_metric`, the fixed session count and stop rule, A/B retrieval settings, generation settings and declaration time. The shipped configuration declares `manual_answer_support` and `fixed_sessions_no_early_efficacy` for 24 synthetic sessions. Open this file before dispatching the experiment. Assignments retain its SHA-256; changing the contract or its settings requires a new run. Preserve the original run and its failed or interrupted observations.

> **Tech-Stack Substitution Notice (`OWNER_APPROVED_SUBSTITUTION` — `P047`, `P092`):** The canonical approved outline specifies **`gpt-5.6-luna` (`2026-07-09`)**, called strictly by `foundry_deployment` (`app/course-contract.json` → `model_substitution_approval`, approved by Rupesh Tiwari). `app/config.example.json` defaults to **`gpt-5.4-mini` (`2026-03-17`)** with `require_deployment_identity_match: true`, rejecting any model/version mismatch with `HOLD`.

## Jump to a Step

| Step | Action |
|---|---|
| [Step 1](#step-1) | Run the Python experiment runner against two configurations of the same Azure AI Search index and the same Microsoft Foundry deployment (gpt-5.6-luna per canonical outline / gpt-5.4-mini owner-approved default), holding the prompt and generation settings fixed |
| [Step 2](#step-2) | Compare Recall@k, nDCG@k, manually reviewed answer support, and latency; inspect a response against its source and check for regressions |
| [Step 3](#step-3) | Assign synthetic sessions consistently to A or B, log exposures and outcomes to Azure ML with MLflow, and check the primary metric, declared before the run, against its stop rule |

## Step-to-Learning-Objective Mapping

| Step | Live Command | Outline LO & Sub-Element (TO*/EO*) | What This Proves & Engineering Decision |
|---|---|---|---|
| Step 1 | `./module1/demo3-evaluate-rag-variants/scripts/lab-step.sh 1` | TO1 · EO1d (fixed-generation RAG A/B) | Runs variants A and B with fixed Foundry generation settings and records token breakdown + manual review template. |
| Step 2 | `./module1/demo3-evaluate-rag-variants/scripts/lab-step.sh 2` | TO1 · EO1d (semantic review vs proxy) | Separates conservative automatic answer_support_proxy mismatches from human semantic correctness/support. |
| Step 3 | `./module1/demo3-evaluate-rag-variants/scripts/lab-step.sh 3` | TO1 · EO1d (predeclared stop rule & receipt) | Enforces fixed-session assignment, logs MLflow run, records hash-bound retrieval receipt, and notes synthetic-session limits. |

### Automatic Retrieval Configuration Handoff (`M1-D3` → `M2-D1`)

When Step 3 completes with `COLLECT_MORE_EVIDENCE`, it retains baseline Arm A (`mode: "vector"`, `size: 64`, `depth: 10`, `field: "mini_vector"`, `policy_filter: "all"`), writes the hash-bound receipt to `app/.state/retrieval-decision-receipt.json`, and **automatically propagates** those verified settings into `config.local.json` (`adopted_retrieval`). `app/config.example.json` also defaults to `size: 64`, and `M2-D1` `lab-up.sh` verifies and snapshots the propagated `size: 64` configuration automatically before benchmarking embeddings.

## Timing & Off-Camera Workload Choreography

- **Clip Budget & Scope:** Keeps its **3 approved live steps**; **Step 1** and **Step 3** execute 24 synthetic A/B sessions against Search and Microsoft Foundry. Allow the session loop to complete **off-camera** if Foundry latency stretches beyond the walkthrough cut, retaining matching `run_id` and `ab-observations.json` timestamps.
- **Exact Human-Review `HOLD` Checkpoints & Resumption:**
  1. **Before Step 2 (`rag-variants-review.jsonl`):** Complete `correct`, `supported`, `reason`, `reviewer` in VS Code, then run `./module1/demo3-evaluate-rag-variants/scripts/lab-step.sh 2`.
  2. **During Step 3 (`rag-ab-review.jsonl`):** Step 3 writes `rag-ab-review.jsonl` after all 24 sessions complete and stops at `HOLD` for human review; fill the review file and resume the **same Step 3** (`./module1/demo3-evaluate-rag-variants/scripts/lab-step.sh 3` or `./run-live-validation --demo m1-demo3 --resume --confirm-live`).

## Approved Live Azure Lab Steps (3 Steps)

<a id="step-1"></a>

### Step 1 — Run the Python experiment runner against two configurations of the same Azure AI Search index and the same Microsoft Foundry deployment (gpt-5.6-luna per canonical outline / gpt-5.4-mini owner-approved default), holding the prompt and generation settings fixed

```bash
./module1/demo3-evaluate-rag-variants/scripts/lab-step.sh 1
```

**Result:** the terminal prints the exact retained report path. Open `step-1-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `fixed_generation`, `rows`, `variants`, `manual_review_path`. These are contracts, not promised values.

**Decision and failure action:** Review both per-example variants and all synthetic-session outcomes manually. The fixed session count and response settings are declared before the run; repeated questions cannot establish real-user improvement. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-2"></a>

### Step 2 — Compare Recall@k, nDCG@k, manually reviewed answer support, and latency; inspect a response against its source and check for regressions

```bash
./module1/demo3-evaluate-rag-variants/scripts/lab-step.sh 2
```

**Result:** the terminal prints the exact retained report path. Open `step-2-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `comparison`, `regressions`, `regression_observed`, `manual_semantic_review`. These are contracts, not promised values.

**Decision and failure action:** Review both per-example variants and all synthetic-session outcomes manually. The fixed session count and response settings are declared before the run; repeated questions cannot establish real-user improvement. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-3"></a>

### Step 3 — Assign synthetic sessions consistently to A or B, log exposures and outcomes to Azure ML with MLflow, and check the primary metric, declared before the run, against its stop rule

```bash
./module1/demo3-evaluate-rag-variants/scripts/lab-step.sh 3
```

**Result:** the terminal prints the exact retained report path. Open `step-3-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `primary_metric`, `stop_rule`, `arm_summary`, `difference_B_minus_A`, `uncertainty`, `mlflow_run_id`, `manual_semantic_review`, `assigned_sessions`, `completed_outcomes`, `failed_outcomes`. These are contracts, not promised values.

**Decision and failure action:** Review both per-example variants and all synthetic-session outcomes manually. The fixed session count and response settings are declared before the run; repeated questions cannot establish real-user improvement. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.

## Interpretation and Next Action

Review both per-example variants and all synthetic-session outcomes manually. The fixed session count and response settings are declared before the run; repeated questions cannot establish real-user improvement.

A source check, completed job, passing validation gate, frozen final test and rollback proof are distinct states. If a gate rejects a candidate, retain the baseline and inspect individual failures.

## Cleanup and Evidence Retention

```bash
./module1/demo3-evaluate-rag-variants/scripts/lab-down.sh
```

Cleanup uses the retained resource/config snapshot. It only deletes candidate deployments created by the owning run; it leaves unrelated/name-collision deployments in place. Keep dependency artifacts, manual reviews and consumed-test ledgers. Do not clean up a live prerequisite endpoint until its dependent exercises are complete; retained endpoints/storage can remain billable. See [cleanup options](../../setup/README.md#troubleshooting-and-cleanup).


To clear only transient local `.state` pointers (preserving immutable `app/evidence/` and `.state/consumed-final-tests/`): `./lab reset m1-demo3` or `./setup/reset-lab.sh m1-demo3`.

## What You Achieved

You followed the stated objective actions, retained actual response identities and made an evidence-based decision. Azure runtime is NOT RUN in this source revision; validate it in your own authorized lab.

[Previous exercise](../../module1/demo2-hybrid-search-and-semantic-reranking/README.md) · [Next exercise](../../module2/demo1-fine-tune-domain-embeddings/README.md)

