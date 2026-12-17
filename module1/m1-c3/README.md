<!-- nav:start -->
<p align="center">
  <a href="../../README.md"><b>← Course Home</b></a> ·
  <a href="../../docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../../demos/module1-demos/m1-demo2-hybrid-search-semantic-reranking/README.md"><b>Guided Walkthrough (M1D2)</b></a> ·
  <a href="../README.md"><b>Module 1 Exercises</b></a>
</p>
<!-- nav:end -->

# Demo: Run hybrid search and semantic reranking in Azure

[Course index](../../README.md) · [Setup](../../setup/README.md) · [Run guide](../../docs/run-demos.md)

**Module 1 · Clip 3 · 5 minutes · CPU Azure lab**

## What you will learn

- **TO1** — Optimize retrieval-augmented generation (RAG) performance and accuracy
- **EO1c** — Implement and optimize hybrid search approaches combining semantic and keyword-based retrieval

You operate the support-assistant project and make a decision from real retained evidence. Source is supplied; offline tests are not successful Azure execution.

## Prerequisites and Starting State

Complete [the shared setup](../../setup/README.md), authenticate your permitted Azure identity, configure existing course-owned resources, and inspect the declared controls in [`configs/m1-demo2.json`](../../configs/m1-demo2.json). Preserve your own changes before switching branches.

## Open and Check

From the cloned repository root:

```bash
git switch m1-demo2-before
# Activate .venv (Windows Git Bash: source .venv/Scripts/activate)
source .venv/bin/activate
./module1/m1-c3/scripts/preflight_check.sh --offline
```

The offline command needs only Python standard-library source. Live checks use your actual resources; provisioning/inference/jobs can incur charges. `lab-up` prints a unique `evidence/m1-demo2/<UTC-uuid>/` folder. Stay at the repo root.

## Complete the Starter

The before branch intentionally leaves `ai300/demos.py:hybrid_search` unfinished. Open that function in VS Code and implement the numbered actions below using the supplied helpers and configuration. Shared infrastructure, earlier demo implementations and cleanup stay available. Live startup/steps stop with `STARTER` until the placeholder is replaced. An offline preflight checks prerequisites and reports the source state; it does not certify an unfinished solution.

Inspect the complete reference without switching or losing edits:

```bash
git fetch origin
git diff HEAD origin/m1-demo2-after -- ai300/demos.py
```

To run the supplied complete source instead of authoring the function, restore the reference file into this starter checkout, then run the full source checks:

```bash
git restore --source=origin/m1-demo2-after -- ai300/demos.py
python scripts/check_source.py
```

This restore replaces local edits to that file; commit your work first. [All before/after branches](../../docs/exercise-branches.md) explains safe switching and dependency evidence.

## Initialize the Live Run

Finish the source and prerequisite runs, then initialize from the repository root:

```bash
./module1/m1-c3/scripts/preflight_check.sh --live
./module1/m1-c3/scripts/lab-up.sh
```

## Source to Inspect

Open `ai300/demos.py:hybrid_search` in VS Code (file and named function). Related source: `ai300/demos.py`, `ai300/core.py`, `ai300/azure.py`, `configs/m1-demo2.json`, `data/queries.jsonl`.

## Jump to a Step

| Step | Action |
|---|---|
| [Step 1](#step-1) | Send text and vector queries together to Azure AI Search; compare its reciprocal rank fusion results with separate keyword and vector searches |
| [Step 2](#step-2) | Vary vector weight and candidate depth, then enable semantic reranking with 50 vector candidates and inspect search and reranker scores separately |
| [Step 3](#step-3) | Compare exact-identifier and paraphrased questions on the same validation set; accept a relevance gain only when no query type regresses |

## Numbered Steps

<a id="step-1"></a>

### Step 1 — Send text and vector queries together to Azure AI Search; compare its reciprocal rank fusion results with separate keyword and vector searches

```bash
./module1/m1-c3/scripts/lab-step.sh 1
```

**Result:** the terminal prints the exact retained report path. Open `step-1-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `rows`, `variants`, `@search.score`. These are contracts, not promised values.

**Decision and failure action:** Inspect RRF and semantic reranker scores separately. A candidate is adopted only with improved relevance, no query-type Recall@k or nDCG@k regression and latency inside the declared budget. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-2"></a>

### Step 2 — Vary vector weight and candidate depth, then enable semantic reranking with 50 vector candidates and inspect search and reranker scores separately

```bash
./module1/m1-c3/scripts/lab-step.sh 2
```

**Result:** the terminal prints the exact retained report path. Open `step-2-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `settings`, `@search.score`, `@search.rerankerScore`. These are contracts, not promised values.

**Decision and failure action:** Inspect RRF and semantic reranker scores separately. A candidate is adopted only with improved relevance, no query-type Recall@k or nDCG@k regression and latency inside the declared budget. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.
<a id="step-3"></a>

### Step 3 — Compare exact-identifier and paraphrased questions on the same validation set; accept a relevance gain only when no query type regresses

```bash
./module1/m1-c3/scripts/lab-step.sh 3
```

**Result:** the terminal prints the exact retained report path. Open `step-3-<attempt>/report.json` in your run folder; inspect `raw/` beside it. Expected field names: `query_type_regressions`, `score_types`, `example_rows`. These are contracts, not promised values.

**Decision and failure action:** Inspect RRF and semantic reranker scores separately. A candidate is adopted only with improved relevance, no query-type Recall@k or nDCG@k regression and latency inside the declared budget. Missing permissions, incomplete jobs, unfilled manual reviews or delayed telemetry produce HOLD. Correct the named prerequisite and retry only the incomplete step. Completed steps are immutable; preserve every failed attempt.

## Interpretation and Next Action

Inspect RRF and semantic reranker scores separately. A candidate is adopted only with improved relevance, no query-type Recall@k or nDCG@k regression and latency inside the declared budget.

A source check, completed job, passing validation gate, frozen final test and rollback proof are distinct states. If a gate rejects a candidate, retain the baseline and inspect individual failures. Canary step3 can stop promotion; still run step4 to exercise baseline restoration.

## Cleanup and Evidence Retention

```bash
./module1/m1-c3/scripts/lab-down.sh
```

Cleanup uses the retained resource/config snapshot. It only deletes candidate deployments created by the owning run; it leaves unrelated/name-collision deployments in place. Keep dependency artifacts, manual reviews and consumed-test ledgers. Do not clean up a live prerequisite endpoint until its dependent exercises are complete; retained endpoints/storage can remain billable. See [cleanup options](../../setup/README.md#troubleshooting-and-cleanup).

## What You Achieved

You followed the stated objective actions, retained actual response identities and made an evidence-based decision. Azure runtime is NOT RUN in this source revision; validate it in your own authorized lab.

[Previous exercise](../../module1/m1-c2/README.md) · [Next exercise](../../module1/m1-c5/README.md)
