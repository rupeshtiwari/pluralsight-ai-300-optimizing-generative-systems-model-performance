<!-- nav:start -->
<p align="center">
  <a href="../../README.md"><b>← Course Home</b></a> ·
  <a href="../../app/docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 1 Overview</b></a> ·
  <a href="../../module1/demo2-hybrid-search-and-semantic-reranking/README.md"><b>Module 1 · Demo 2 →</b></a>
</p>
<!-- nav:end -->

# Module 1 · Demo 1, Tune chunk sizes and similarity cutoffs on Azure AI Search results

> ⚡ **Run offline walkthrough from anywhere:** `./lab demo m1-demo1` or `./lab run m1-demo1 1` from the repository root, or run `./steps/0N-*.sh` from this directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m1-demo1` (or `--m1d1` / `--clip ai300-m102`).

<div align="center">

<img width="100%" src="../../app/docs/learner-diagrams/m1-demo1-architecture.svg" alt="Module 1 Demo 1 architecture" />

</div>

## Your scenario

An `E17` account-reset support question fails when short 64-token chunks slice its exception clause across chunk boundaries. You compare 64-, 128-, and 192-token chunks in one Azure AI Search Free-tier index using a `chunk_size` pre-filter, keep both policy versions eligible via `policy_filter`, embed with a fixed `all-MiniLM-L6-v2` encoder, restore true cosine similarity (`2 - 1 / @search.score`) from Azure AI Search's transformed vector score, apply a similarity cutoff, and choose the winning configuration inside your `latency_budget_ms` (`30000` ms).

## Your learning goals

- **TO1**: Optimize retrieval-augmented generation (RAG) performance and accuracy
- **EO1a**: Optimize retrieval performance by tuning similarity thresholds, chunk sizes, and retrieval strategies

1. Query one Azure AI Search Free-tier index with a `chunk_size` pre-filter to compare 64-, 128-, and 192-token chunks *(EO1a)*
2. Convert pure single-vector `@search.score` values back to true cosine similarity (`2 - 1 / @search.score`) and apply a client-side cutoff while inspecting retained and rejected chunks *(EO1a)*
3. Compare Recall@5, boundary failures, and latency while changing one control at a time inside the latency budget *(TO1, EO1a)*

## Your evidence path

```mermaid
flowchart LR
  S1["app/configs/m1-demo1.json<br/>(64 · 128 · 192 chunks)"]
  S2["app/ai300/azure.py &amp; app/ai300/core.py<br/>(policy_filter · encode · cosine_from_score · boundary_failure)"]
  S3["chunk_sweep &amp; cutoff_sweep<br/>(Recall@5 · retained vs rejected)"]
  S4["app/ai300/demos.py<br/>(decision inside latency_budget_ms)"]
  S1 --> S2 --> S3 --> S4
```

## Optional Offline Preview Walkthrough (Sample Reports — No Azure Needed)

| Preview | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Preview 1 | `./steps/01-inspect-chunk-and-filter-config.sh` | `app/configs/m1-demo1.json` (`chunk_sizes`, `latency_budget_ms`), `app/ai300/azure.py` (`policy_filter`, `encode`, `rejected`) |
| Preview 2 | `./steps/02-inspect-cosine-and-boundary-checks.sh` | `app/ai300/core.py` (`cosine_from_score`, `boundary_failure`), `app/ai300/demos.py` (`retrieval_chunks`, `cutoff`, `latency_budget_ms`) |
| Preview 3 | `./steps/03-read-chunk-sweep-recall.sh` | `app/docs/sample-reports/m1-demo1-azure-report.json` (`chunk_sweep`) + offline preflight |
| Preview 4 | `./steps/04-read-cutoff-sweep-evidence.sh` | `app/docs/sample-reports/m1-demo1-azure-report.json` (`cutoff_sweep`) |
| Preview 5 | `./steps/05-verify-latency-budget-selection.sh` | `app/docs/sample-reports/m1-demo1-azure-report.json` (`decision`) |

---

## Live Azure Exercise (`m1-demo1-before` / `m1-demo1-after`)

[Course index](../../README.md) · [Setup](../../setup/README.md) · [Run guide](../../app/docs/run-demos.md)

**Module 1 · Clip 2 · 5 minutes · CPU Azure lab**

## What you will learn

- **TO1** — Optimize retrieval-augmented generation (RAG) performance and accuracy
- **EO1a** — Optimize retrieval performance by tuning similarity thresholds, chunk sizes, and retrieval strategies

You operate the support-assistant project and make a decision from real retained evidence. Source is supplied; offline tests are not successful Azure execution.

## Prerequisites and Starting State

Complete [the shared setup](../../setup/README.md), authenticate your permitted Azure identity, configure existing course-owned resources, and inspect the declared controls in [`app/configs/m1-demo1.json`](../../app/configs/m1-demo1.json). Preserve your own changes before switching branches.

## Open and Check

From the cloned repository root:

```bash
git switch m1-demo1-before
# Activate .venv (Windows Git Bash: source .venv/Scripts/activate)
source .venv/bin/activate
./module1/demo1-tune-chunk-sizes-and-cutoffs/scripts/preflight_check.sh --offline
```

The offline command needs only Python standard-library source. Live checks use your actual resources; provisioning/inference/jobs can incur charges. `lab-up` prints a unique `evidence/m1-demo1/<UTC-uuid>/` folder. Stay at the repo root.

## Complete the Starter

The before branch intentionally leaves `app/ai300/demos.py:retrieval_chunks` unfinished. Open that function in VS Code and implement the numbered actions below using the supplied helpers and configuration. Shared infrastructure, earlier demo implementations and cleanup stay available. Live startup/steps stop with `STARTER` until the placeholder is replaced. An offline preflight checks prerequisites and reports the source state; it does not certify an unfinished solution.

Inspect the complete reference without switching or losing edits:

```bash
git fetch origin
git diff HEAD origin/m1-demo1-after -- app/ai300/demos.py
```

To run the supplied complete source instead of authoring the function, restore the reference file into this starter checkout, then run the full source checks:

```bash
git restore --source=origin/m1-demo1-after -- app/ai300/demos.py
python3 app/scripts/check_source.py
```

This restore replaces local edits to that file; commit your work first. [All before/after branches](../../app/docs/exercise-branches.md) explains safe switching and dependency evidence.

## Initialize the Live Run

Finish the source and prerequisite runs, then initialize from the repository root:

```bash
./module1/demo1-tune-chunk-sizes-and-cutoffs/scripts/preflight_check.sh --live
./module1/demo1-tune-chunk-sizes-and-cutoffs/scripts/lab-up.sh
```

## Source to Inspect

Open `app/ai300/demos.py:retrieval_chunks` in VS Code (file and named function). Related source: `app/ai300/demos.py`, `ai300/core.py`, `ai300/azure.py`, `app/configs/m1-demo1.json`, `data/corpus.jsonl`, `data/queries.jsonl`.

## Jump to a Step

| Step | Action |
|---|---|
| [Step 1](#step-1) | Query one Azure AI Search Free-tier index with a chunk_size pre-filter to select 64-, 128-, or 192-token chunks of the same corpus, encoded with all-MiniLM-L6-v2 |
| [Step 2](#step-2) | Vary vector candidate depth, convert single-vector query scores back to cosine similarity in the Python client, and apply a cutoff; inspect retained and rejected results |
| [Step 3](#step-3) | Compare Recall@k, boundary failures, and latency while changing one control at a time; keep the configuration with the best recall within the latency budget |

## Step-to-Learning-Objective Mapping

| Step | Live Command | Outline LO & Sub-Element (TO*/EO*) | What This Proves & Engineering Decision |
|---|---|---|---|
| Step 1 | `./module1/demo1-tune-chunk-sizes-and-cutoffs/scripts/lab-step.sh 1` | TO1 · EO1a (chunk_size pre-filter) | Compares whether chunk boundaries preserve complete policy clauses across candidate sizes (64, 128, 192 tokens) without cross-contamination; measures Recall@k and boundary_failure per size. |
| Step 2 | `./module1/demo1-tune-chunk-sizes-and-cutoffs/scripts/lab-step.sh 2` | TO1 · EO1a (cosine similarity & cutoff) | Proves single-vector score-to-cosine conversion and cutoff filtering; sets candidate depth and similarity threshold. |
| Step 3 | `./module1/demo1-tune-chunk-sizes-and-cutoffs/scripts/lab-step.sh 3` | TO1 · EO1a (recall vs boundary vs latency) | Proves whether Recall@k improves inside latency_budget_ms without boundary failures; selects winning chunk/cutoff config. |

## Timing & Off-Camera Workload Choreography

- **Clip Budget & Scope:** Executes its **3 approved live steps** synchronously against the Free Azure AI Search index inside the planned clip duration (no multi-minute training/canary window required).
- **Resuming an Incomplete Step:** If Azure AI Search indexing or permissions produce `HOLD`, fix the named prerequisite and rerun the incomplete `./module1/demo1-tune-chunk-sizes-and-cutoffs/scripts/lab-step.sh <N>` command (or `./run-live-validation --demo m1-demo1 --resume --confirm-live`).

## Approved Live Azure Lab Steps (3 Steps)

<a id="step-1"></a>

### Step 1 — Query one Azure AI Search Free-tier index with a chunk_size pre-filter to select 64-, 128-, or 192-token chunks of the same corpus, encoded with all-MiniLM-L6-v2

```bash
./module1/demo1-tune-chunk-sizes-and-cutoffs/scripts/lab-step.sh 1
```

Step 1 compares whether chunk boundaries preserve complete policy clauses across candidate chunk sizes (`64`, `128`, and `192` tokens) rather than promising all chunk sizes succeed — expect smaller `64`-token chunks to expose `boundary_failure` regressions for `E17` clauses.

**Result:** the terminal prints the exact retained report path. Open `step-1-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `indexed_chunks`, `rows`, `variants`, `chunk_size`. These are contracts, not promised values.

**Decision and failure action:** The selection must fit the declared p95 latency budget. Chunk size, candidate depth and cutoff comparisons retain their exact settings; a rejected cutoff cannot be disguised as server-side filtering. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-2"></a>

### Step 2 — Vary vector candidate depth, convert single-vector query scores back to cosine similarity in the Python client, and apply a cutoff; inspect retained and rejected results

```bash
./module1/demo1-tune-chunk-sizes-and-cutoffs/scripts/lab-step.sh 2
```

**Result:** the terminal prints the exact retained report path. Open `step-2-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `retained`, `rejected`, `cosine_similarity`, `settings`. These are contracts, not promised values.

**Decision and failure action:** The selection must fit the declared p95 latency budget. Chunk size, candidate depth and cutoff comparisons retain their exact settings; a rejected cutoff cannot be disguised as server-side filtering. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-3"></a>

### Step 3 — Compare Recall@k, boundary failures, and latency while changing one control at a time; keep the configuration with the best recall within the latency budget

```bash
./module1/demo1-tune-chunk-sizes-and-cutoffs/scripts/lab-step.sh 3
```

**Result:** the terminal prints the exact retained report path. Open `step-3-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `comparison`, `selected_variant`, `selected_settings`, `latency_budget_ms`. These are contracts, not promised values.

**Decision and failure action:** The selection must fit the declared p95 latency budget. Chunk size, candidate depth and cutoff comparisons retain their exact settings; a rejected cutoff cannot be disguised as server-side filtering. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.

## Interpretation and Next Action

The selection must fit the declared p95 latency budget. Chunk size, candidate depth and cutoff comparisons retain their exact settings; a rejected cutoff cannot be disguised as server-side filtering.

A source check, completed job, passing validation gate, frozen final test and rollback proof are distinct states. If a gate rejects a candidate, retain the baseline and inspect individual failures.

## Cleanup and Evidence Retention

```bash
./module1/demo1-tune-chunk-sizes-and-cutoffs/scripts/lab-down.sh
```

Cleanup uses the retained resource/config snapshot. It only deletes candidate deployments created by the owning run; it leaves unrelated/name-collision deployments in place. Keep dependency artifacts, manual reviews and consumed-test ledgers. Do not clean up a live prerequisite endpoint until its dependent exercises are complete; retained endpoints/storage can remain billable. See [cleanup options](../../setup/README.md#troubleshooting-and-cleanup).


To clear only transient local `.state` pointers (preserving immutable `app/evidence/` and `.state/consumed-final-tests/`): `./lab reset m1-demo1` or `./setup/reset-lab.sh m1-demo1`.

## What You Achieved

You followed the stated objective actions, retained actual response identities and made an evidence-based decision. Azure runtime is NOT RUN in this source revision; validate it in your own authorized lab.

[Previous exercise](../../README.md) · [Next exercise](../../module1/demo2-hybrid-search-and-semantic-reranking/README.md)

