<!-- nav:start -->
<p align="center">
  <a href="../../README.md"><b>← Course Home</b></a> ·
  <a href="../../app/docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 2 Overview</b></a> ·
  <a href="../../module1/demo3-evaluate-rag-variants/README.md"><b>← Module 1 · Demo 3</b></a> ·
  <a href="../../module2/demo2-generate-and-version-synthetic-data/README.md"><b>Module 2 · Demo 2 →</b></a>
</p>
<!-- nav:end -->

# Module 2 · Demo 1, Fine-tune domain embeddings in Azure ML

> ⚡ **Run offline walkthrough from anywhere:** `./lab demo m2-demo1` or `./lab run m2-demo1 1` from the repository root, or run `./steps/0N-*.sh` from this directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m2-demo1` (or `--m2d1` / `--clip ai300-m202`).

<div align="center">

<img width="100%" src="../../app/docs/learner-diagrams/nav-module2.svg" alt="Module 2 Demo 1 architecture" />

</div>

## Your scenario

General embeddings confuse near-miss policy codes like `NS-404` (`t-token`) and `NS-101` (`t-reset`). You submit an Azure ML CPU contrastive fine-tuning job on `BAAI/bge-small-en-v1.5` using reviewed triplets (`app/data/embedding-pairs.jsonl`) with the BGE query instruction, index the tuned checkpoint into its own `tuned_vector` field so vector spaces never mix, and adopt it only if it beats both baselines on held-out nDCG@5.

## Your learning goals

- **TO1**: Optimize retrieval-augmented generation (RAG) performance and accuracy
- **EO1b**: Select and fine-tune embedding models for domain-specific use cases and accuracy improvements

1. Submit and verify a CPU contrastive embedding training job (`app/jobs/train_embedding.py`) in Azure ML *(TO1, EO1b)*
2. Keep `mini_vector`, `bge_vector`, and `tuned_vector` separated in Azure AI Search (384-dim) with identical query/doc encoder *(EO1b)*
3. Compare held-out validation `ndcg_at_k` against both baselines before adopting `tuned_vector` *(TO1, EO1b)*

## Your evidence path

```mermaid
flowchart LR
  S1["app/configs/m2-demo1.json &amp; app/data/embedding-pairs.jsonl<br/>(seed=17 · margin=0.2)"]
  S2["app/jobs/train_embedding.py<br/>(BGE query instruction · CPU contrastive loss)"]
  S3["app/ai300/demos.py::index_tuned_checkpoint<br/>(384-dim tuned_vector field)"]
  S4["m2-demo1-azure-report.json<br/>(mini vs bge vs tuned nDCG@5)"]
  S1 --> S2 --> S3 --> S4
```

## Optional Offline Preview Walkthrough (Sample Reports — No Azure Needed)

| Preview | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Preview 1 | `./steps/01-inspect-embedding-config-and-pairs.sh` | `app/configs/m2-demo1.json` (`seed`, `epochs`, `learning_rate`, `margin`), `app/data/embedding-pairs.jsonl` |
| Preview 2 | `./steps/02-inspect-bge-job-and-index-isolation.sh` | `app/jobs/train_embedding.py` (BGE query instruction), `app/ai300/demos.py` (`embedding_train`, `index_tuned_checkpoint`, `tuned_vector`) |
| Preview 3 | `./steps/03-run-offline-preflight-and-metrics.sh` | `preflight_check.sh --offline` & `app/docs/sample-reports/m2-demo1-azure-report.json` (`metrics`) |
| Preview 4 | `./steps/04-verify-embedding-adoption-decision.sh` | `app/docs/sample-reports/m2-demo1-azure-report.json` (`decision`) |

---

## Live Azure Exercise (`m2-demo1-before` / `m2-demo1-after`)

[Course index](../../README.md) · [Setup](../../setup/README.md) · [Run guide](../../app/docs/run-demos.md)

**Module 2 · Clip 2 · 5 minutes · CPU Azure lab**

## What you will learn

- **TO1** — Optimize retrieval-augmented generation (RAG) performance and accuracy
- **EO1b** — Select and fine-tune embedding models for domain-specific use cases and accuracy improvements

You operate the support-assistant project and make a decision from real retained evidence. Source is supplied; offline tests are not successful Azure execution.

## Prerequisites and Starting State

Complete [the shared setup](../../setup/README.md), authenticate your permitted Azure identity, configure existing course-owned resources, and inspect the declared controls in [`app/configs/m2-demo1.json`](../../app/configs/m2-demo1.json). Preserve your own changes before switching branches.

## Open and Check

From the cloned repository root:

```bash
git switch m2-demo1-before
# Activate .venv (Windows Git Bash: source .venv/Scripts/activate)
source .venv/bin/activate
./module2/demo1-fine-tune-domain-embeddings/scripts/preflight_check.sh --offline
```

The offline command needs only Python standard-library source. Live checks use your actual resources; provisioning/inference/jobs can incur charges. `lab-up` prints a unique `evidence/m2-demo1/<UTC-uuid>/` folder. Stay at the repo root.

## Complete the Starter

The before branch intentionally leaves `app/ai300/demos.py:embedding_train` unfinished. Open that function in VS Code and implement the numbered actions below using the supplied helpers and configuration. Shared infrastructure, earlier demo implementations and cleanup stay available. Live startup/steps stop with `STARTER` until the placeholder is replaced. An offline preflight checks prerequisites and reports the source state; it does not certify an unfinished solution.

Inspect the complete reference without switching or losing edits:

```bash
git fetch origin
git diff HEAD origin/m2-demo1-after -- app/ai300/demos.py
```

To run the supplied complete source instead of authoring the function, restore the reference file into this starter checkout, then run the full source checks:

```bash
git restore --source=origin/m2-demo1-after -- app/ai300/demos.py
python3 app/scripts/check_source.py
```

This restore replaces local edits to that file; commit your work first. [All before/after branches](../../app/docs/exercise-branches.md) explains safe switching and dependency evidence.

## Initialize the Live Run

Finish the source and prerequisite runs, then initialize from the repository root:

```bash
./module2/demo1-fine-tune-domain-embeddings/scripts/preflight_check.sh --live
./module2/demo1-fine-tune-domain-embeddings/scripts/lab-up.sh
```

## Source to Inspect

Open `app/ai300/demos.py:embedding_train` in VS Code (file and named function). Related source: `app/ai300/demos.py`, `ai300/core.py`, `ai300/azure.py`, `app/configs/m2-demo1.json`, `app/jobs/train_embedding.py`, `ai300/ml.py`, `data/embedding-pairs.jsonl`.

## Jump to a Step

| Step | Action |
|---|---|
| [Step 1](#step-1) | Configure a Sentence Transformers contrastive training script for the selected bge-small-en-v1.5 model with reviewed positive pairs and hard negatives, then submit an Azure ML CPU command job |
| [Step 2](#step-2) | Inspect the completed job and confirm its code, environment, and data versions; select the checkpoint with the best validation metrics and keep the job output |
| [Step 3](#step-3) | Encode corpus and queries with the selected checkpoint; populate its dedicated vector field in the same index, filter to the same chunk_size, and keep the tuned field only if its held-out relevance beats both the all-MiniLM-L6-v2 and base bge-small-en-v1.5 fields |

## Step-to-Learning-Objective Mapping

| Step | Live Command | Outline LO & Sub-Element (TO*/EO*) | What This Proves & Engineering Decision |
|---|---|---|---|
| Step 1 | `./module2/demo1-fine-tune-domain-embeddings/scripts/lab-step.sh 1` | TO1 · EO1b (contrastive BGE training) | Submits CPU Azure ML contrastive training job on BAAI/bge-small-en-v1.5 with reviewed positive/hard-negative pairs. |
| Step 2 | `./module2/demo1-fine-tune-domain-embeddings/scripts/lab-step.sh 2` | TO1 · EO1b (checkpoint lineage verification) | Verifies completed job code, environment, and data versions and selects the best validation checkpoint. |
| Step 3 | `./module2/demo1-fine-tune-domain-embeddings/scripts/lab-step.sh 3` | TO1 · EO1b (held-out tuned vs baseline gate) | Indexes tuned_vector with identical query/document encoder and adopts only if it beats both MiniLM and base BGE. |

### Automatic Retrieval Configuration Handoff (`M1-D3` → `M2-D1` → Module 3)

`M2-D1` automatically inherits the verified `M1-D3` retrieval receipt settings (`mode: "vector"`, `size: 64`, `depth: 10`, `policy_filter: "all"`) in `config.local.json` (`adopted_retrieval`) during `lab-up.sh` so `mini_vector`, `bge_vector`, and `tuned_vector` are compared at identical chunk size `64`. When Step 3 finishes, it records the hash-chained `m2-demo1` receipt (`baseline_receipt_sha256` linked to `M1-D3`) and **automatically propagates** the verified field selection (`field: "tuned_vector"` on `ADOPT`, or baseline field on `REJECT`) into `config.local.json` for `M3-D1`, `M3-D3`, and `M3-D4`.

## Timing & Off-Camera Workload Choreography

- **Clip Budget & Scope:** This demo keeps its approved **3 numbered live steps** inside the planned clip budget while preserving real Azure ML CPU job completion.
- **Off-Camera Async Execution & Clean Cut:** **Step 1** submits the real Azure ML CPU training job (`train_embedding`) and records `job_name` / `job_id`. The CPU job execution window runs **off-camera** until Azure ML reports `Completed`. A clean cut occurs between **Step 1** (submission) and **Step 2** (artifact/checkpoint verification using the exact matching `run_id` and `job_name` timestamp).
- **Resuming an Incomplete Step:** If Step 2 returns `HOLD` while the job is `Queued` or `Running`, wait for Azure ML completion and rerun `./module2/demo1-fine-tune-domain-embeddings/scripts/lab-step.sh 2` (or `./run-live-validation --demo m2-demo1 --resume --confirm-live`). Completed Step 1 evidence is never overwritten.

## Approved Live Azure Lab Steps (3 Steps)

<a id="step-1"></a>

### Step 1 — Configure a Sentence Transformers contrastive training script for the selected bge-small-en-v1.5 model with reviewed positive pairs and hard negatives, then submit an Azure ML CPU command job

```bash
./module2/demo1-fine-tune-domain-embeddings/scripts/lab-step.sh 1
```

**Result:** the terminal prints the exact retained report path. Open `step-1-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `job_name`, `job_id`, `config`, `environment_id`, `studio_url`. These are contracts, not promised values.

**Decision and failure action:** Use the same chunk_size for both base fields and the tuned field. A tuned checkpoint must beat both baselines. Its retained checkpoint identity is required if later retrieval uses tuned_vector. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-2"></a>

### Step 2 — Inspect the completed job and confirm its code, environment, and data versions; select the checkpoint with the best validation metrics and keep the job output

```bash
./module2/demo1-fine-tune-domain-embeddings/scripts/lab-step.sh 2
```

**Result:** the terminal prints the exact retained report path. Open `step-2-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `status`, `result`, `output_path`, `result_sha256`. These are contracts, not promised values.

**Decision and failure action:** Use the same chunk_size for both base fields and the tuned field. A tuned checkpoint must beat both baselines. Its retained checkpoint identity is required if later retrieval uses tuned_vector. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-3"></a>

### Step 3 — Encode corpus and queries with the selected checkpoint; populate its dedicated vector field in the same index, filter to the same chunk_size, and keep the tuned field only if its held-out relevance beats both the all-MiniLM-L6-v2 and base bge-small-en-v1.5 fields

```bash
./module2/demo1-fine-tune-domain-embeddings/scripts/lab-step.sh 3
```

**Result:** the terminal prints the exact retained report path. Open `step-3-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `baseline`, `tuned`, `checkpoint_job`, `query_and_document_encoder_identical`. These are contracts, not promised values.

**Decision and failure action:** Use the same chunk_size for both base fields and the tuned field. A tuned checkpoint must beat both baselines. Its retained checkpoint identity is required if later retrieval uses tuned_vector. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.

## Interpretation and Next Action

Use the same chunk_size for both base fields and the tuned field. A tuned checkpoint must beat both baselines. Its retained checkpoint identity is required if later retrieval uses tuned_vector.

A source check, completed job, passing validation gate, frozen final test and rollback proof are distinct states. If a gate rejects a candidate, retain the baseline and inspect individual failures.

## Cleanup and Evidence Retention

```bash
./module2/demo1-fine-tune-domain-embeddings/scripts/lab-down.sh
```

Cleanup uses the retained resource/config snapshot. It only deletes candidate deployments created by the owning run; it leaves unrelated/name-collision deployments in place. Keep dependency artifacts, manual reviews and consumed-test ledgers. Do not clean up a live prerequisite endpoint until its dependent exercises are complete; retained endpoints/storage can remain billable. See [cleanup options](../../setup/README.md#troubleshooting-and-cleanup).


To clear only transient local `.state` pointers (preserving immutable `app/evidence/` and `.state/consumed-final-tests/`): `./lab reset m2-demo1` or `./setup/reset-lab.sh m2-demo1`.

## What You Achieved

You followed the stated objective actions, retained actual response identities and made an evidence-based decision. Azure runtime is NOT RUN in this source revision; validate it in your own authorized lab.

[Previous exercise](../../module1/demo3-evaluate-rag-variants/README.md) · [Next exercise](../../module2/demo2-generate-and-version-synthetic-data/README.md)

