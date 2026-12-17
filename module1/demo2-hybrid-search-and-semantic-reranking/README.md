<!-- nav:start -->
<p align="center">
  <a href="../../README.md"><b>← Course Home</b></a> ·
  <a href="../../app/docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 1 Overview</b></a> ·
  <a href="../../module1/demo1-tune-chunk-sizes-and-cutoffs/README.md"><b>← Module 1 · Demo 1</b></a> ·
  <a href="../../module1/demo3-evaluate-rag-variants/README.md"><b>Module 1 · Demo 3 →</b></a>
</p>
<!-- nav:end -->

# Module 1 · Demo 2, Run hybrid search and semantic reranking in Azure

> ⚡ **Run offline walkthrough from anywhere:** `./lab demo m1-demo2` or `./lab run m1-demo2 1` from the repository root, or run `./steps/0N-*.sh` from this directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m1-demo2` (or `--m1d2` / `--clip ai300-m103`).

<div align="center">

<img width="100%" src="../../app/docs/learner-diagrams/nav-module1.svg" alt="Module 1 Demo 2 architecture" />

</div>

## Your scenario

Pure vector search misses exact policy identifiers like `E17`, while keyword BM25 misses paraphrases. You compare keyword, vector, and hybrid RRF retrieval on one Free-tier Azure AI Search index, test vector weighting and `semantic_candidates` (`50`) with L2 semantic reranking, inspect query-type slices (`exact_identifier`, `paraphrase`, `general`), and reject any configuration that hides a slice regression.

## Your learning goals

- **TO1**: Optimize retrieval-augmented generation (RAG) performance and accuracy
- **EO1c**: Implement and optimize hybrid search approaches combining semantic and keyword-based retrieval

1. Compare keyword BM25, single-vector cosine, and RRF hybrid search side by side *(TO1, EO1c)*
2. Inspect RRF fusion (`@search.score`) vs separate semantic reranker scores (`@search.rerankerScore`) over `50` candidates *(EO1c)*
3. Guard against per-query-type regressions inside `latency_budget_ms` before adopting hybrid + semantic reranking *(TO1, EO1c)*

## Your evidence path

```mermaid
flowchart LR
  S1["app/configs/m1-demo2.json<br/>(semantic_candidates=50)"]
  S2["app/ai300/demos.py::hybrid_search<br/>(keyword · vector · hybrid · semantic)"]
  S3["app/ai300/core.py<br/>(by_query_type regression guard)"]
  S4["m1-demo2-azure-report.json<br/>(scores · comparison · decision)"]
  S1 --> S2 --> S3 --> S4
```

## Optional Offline Preview Walkthrough (Sample Reports — No Azure Needed)

| Preview | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Preview 1 | `./steps/01-inspect-hybrid-config.sh` | `app/configs/m1-demo2.json` (`semantic_candidates`, `latency_budget_ms`, `policy_filter`), `app/ai300/azure.py` |
| Preview 2 | `./steps/02-inspect-rerank-and-regression-guard.sh` | `app/ai300/demos.py` (`hybrid_search`, `by_query_type`, `RETAIN_BASELINE`), `app/ai300/core.py` (`retrieval_metrics`) |
| Preview 3 | `./steps/03-run-offline-preflight-and-scores.sh` | `preflight_check.sh --offline` & `app/docs/sample-reports/m1-demo2-azure-report.json` (`scores`) |
| Preview 4 | `./steps/04-verify-comparison-and-decision.sh` | `app/docs/sample-reports/m1-demo2-azure-report.json` (`comparison`, `decision`) |

---

## Live Azure Exercise (`m1-demo2-before` / `m1-demo2-after`)

[Course index](../../README.md) · [Setup](../../setup/README.md) · [Run guide](../../app/docs/run-demos.md)

**Module 1 · Clip 3 · 5 minutes · CPU Azure lab**

## What you will learn

- **TO1** — Optimize retrieval-augmented generation (RAG) performance and accuracy
- **EO1c** — Implement and optimize hybrid search approaches combining semantic and keyword-based retrieval

You operate the support-assistant project and make a decision from real retained evidence. Source is supplied; offline tests are not successful Azure execution.

## Prerequisites and Starting State

Complete [the shared setup](../../setup/README.md), authenticate your permitted Azure identity, configure existing course-owned resources, and inspect the declared controls in [`app/configs/m1-demo2.json`](../../app/configs/m1-demo2.json). Preserve your own changes before switching branches.

## Open and Check

From the cloned repository root:

```bash
git switch m1-demo2-before
# Activate .venv (Windows Git Bash: source .venv/Scripts/activate)
source .venv/bin/activate
./module1/demo2-hybrid-search-and-semantic-reranking/scripts/preflight_check.sh --offline
```

The offline command needs only Python standard-library source. Live checks use your actual resources; provisioning/inference/jobs can incur charges. `lab-up` prints a unique `evidence/m1-demo2/<UTC-uuid>/` folder. Stay at the repo root.

## Complete the Starter

The before branch intentionally leaves `app/ai300/demos.py:hybrid_search` unfinished. Open that function in VS Code and implement the numbered actions below using the supplied helpers and configuration. Shared infrastructure, earlier demo implementations and cleanup stay available. Live startup/steps stop with `STARTER` until the placeholder is replaced. An offline preflight checks prerequisites and reports the source state; it does not certify an unfinished solution.

Inspect the complete reference without switching or losing edits:

```bash
git fetch origin
git diff HEAD origin/m1-demo2-after -- app/ai300/demos.py
```

To run the supplied complete source instead of authoring the function, restore the reference file into this starter checkout, then run the full source checks:

```bash
git restore --source=origin/m1-demo2-after -- app/ai300/demos.py
python3 app/scripts/check_source.py
```

This restore replaces local edits to that file; commit your work first. [All before/after branches](../../app/docs/exercise-branches.md) explains safe switching and dependency evidence.

## Initialize the Live Run

Finish the source and prerequisite runs, then initialize from the repository root:

```bash
./module1/demo2-hybrid-search-and-semantic-reranking/scripts/preflight_check.sh --live
./module1/demo2-hybrid-search-and-semantic-reranking/scripts/lab-up.sh
```

## Source to Inspect

Open `app/ai300/demos.py:hybrid_search` in VS Code (file and named function). Related source: `app/ai300/demos.py`, `ai300/core.py`, `ai300/azure.py`, `app/configs/m1-demo2.json`, `data/queries.jsonl`.

## Jump to a Step

| Step | Action |
|---|---|
| [Step 1](#step-1) | Send text and vector queries together to Azure AI Search; compare its reciprocal rank fusion results with separate keyword and vector searches |
| [Step 2](#step-2) | Vary vector weight and candidate depth, then enable semantic reranking with 50 vector candidates and inspect search and reranker scores separately |
| [Step 3](#step-3) | Compare exact-identifier and paraphrased questions on the same validation set; accept a relevance gain only when no query type regresses |

## Step-to-Learning-Objective Mapping

| Step | Live Command | Outline LO & Sub-Element (TO*/EO*) | What This Proves & Engineering Decision |
|---|---|---|---|
| Step 1 | `./module1/demo2-hybrid-search-and-semantic-reranking/scripts/lab-step.sh 1` | TO1 · EO1c (BM25 + vector RRF baseline) | Establishes keyword, vector, and hybrid RRF retrieval baselines on the same Search index. |
| Step 2 | `./module1/demo2-hybrid-search-and-semantic-reranking/scripts/lab-step.sh 2` | TO1 · EO1c (vector weight & semantic reranker) | Proves 50-candidate semantic reranking returns distinct @search.rerankerScore evidence alongside RRF. |
| Step 3 | `./module1/demo2-hybrid-search-and-semantic-reranking/scripts/lab-step.sh 3` | TO1 · EO1c (per-query-type regression guard) | Blocks aggregate gains that hide exact_identifier or paraphrase regressions; decides ADOPT vs RETAIN_BASELINE. |

## Timing & Off-Camera Workload Choreography

- **Clip Budget & Scope:** Executes its **3 approved live steps** synchronously against Azure AI Search inside the planned clip duration.
- **Resuming an Incomplete Step:** On `HOLD`, fix the prerequisite and rerun the incomplete `./module1/demo2-hybrid-search-and-semantic-reranking/scripts/lab-step.sh <N>` command (or `./run-live-validation --demo m1-demo2 --resume --confirm-live`).

## Approved Live Azure Lab Steps (3 Steps)

<a id="step-1"></a>

### Step 1 — Send text and vector queries together to Azure AI Search; compare its reciprocal rank fusion results with separate keyword and vector searches

```bash
./module1/demo2-hybrid-search-and-semantic-reranking/scripts/lab-step.sh 1
```

**Result:** the terminal prints the exact retained report path. Open `step-1-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `rows`, `variants`, `@search.score`. These are contracts, not promised values.

**Decision and failure action:** Inspect RRF and semantic reranker scores separately. A candidate is adopted only with improved relevance, no query-type Recall@k or nDCG@k regression and latency inside the declared budget. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-2"></a>

### Step 2 — Vary vector weight and candidate depth, then enable semantic reranking with 50 vector candidates and inspect search and reranker scores separately

```bash
./module1/demo2-hybrid-search-and-semantic-reranking/scripts/lab-step.sh 2
```

**Result:** the terminal prints the exact retained report path. Open `step-2-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `settings`, `@search.score`, `@search.rerankerScore`. These are contracts, not promised values.

**Decision and failure action:** Inspect RRF and semantic reranker scores separately. A candidate is adopted only with improved relevance, no query-type Recall@k or nDCG@k regression and latency inside the declared budget. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-3"></a>

### Step 3 — Compare exact-identifier and paraphrased questions on the same validation set; accept a relevance gain only when no query type regresses

```bash
./module1/demo2-hybrid-search-and-semantic-reranking/scripts/lab-step.sh 3
```

**Result:** the terminal prints the exact retained report path. Open `step-3-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `query_type_regressions`, `score_types`, `example_rows`. These are contracts, not promised values.

**Decision and failure action:** Inspect RRF and semantic reranker scores separately. A candidate is adopted only with improved relevance, no query-type Recall@k or nDCG@k regression and latency inside the declared budget. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.

## Interpretation and Next Action

Inspect RRF and semantic reranker scores separately. A candidate is adopted only with improved relevance, no query-type Recall@k or nDCG@k regression and latency inside the declared budget.

A source check, completed job, passing validation gate, frozen final test and rollback proof are distinct states. If a gate rejects a candidate, retain the baseline and inspect individual failures.

## Cleanup and Evidence Retention

```bash
./module1/demo2-hybrid-search-and-semantic-reranking/scripts/lab-down.sh
```

Cleanup uses the retained resource/config snapshot. It only deletes candidate deployments created by the owning run; it leaves unrelated/name-collision deployments in place. Keep dependency artifacts, manual reviews and consumed-test ledgers. Do not clean up a live prerequisite endpoint until its dependent exercises are complete; retained endpoints/storage can remain billable. See [cleanup options](../../setup/README.md#troubleshooting-and-cleanup).


To clear only transient local `.state` pointers (preserving immutable `app/evidence/` and `.state/consumed-final-tests/`): `./lab reset m1-demo2` or `./setup/reset-lab.sh m1-demo2`.

## What You Achieved

You followed the stated objective actions, retained actual response identities and made an evidence-based decision. Azure runtime is NOT RUN in this source revision; validate it in your own authorized lab.

[Previous exercise](../../module1/demo1-tune-chunk-sizes-and-cutoffs/README.md) · [Next exercise](../../module1/demo3-evaluate-rag-variants/README.md)

