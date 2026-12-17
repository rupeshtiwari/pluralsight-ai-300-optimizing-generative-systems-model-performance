<!-- nav:start -->
<p align="center">
  <a href="../../../README.md"><b>← Course Home</b></a> ·
  <a href="../../../docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 1 Overview</b></a> ·
  <a href="../../../demos/module1-demos/m1-demo1-retrieval-chunk-cutoff-sweep/README.md"><b>← M1 D1: Chunk & Cutoff Sweep</b></a> ·
  <a href="../../../demos/module1-demos/m1-demo3-evaluate-rag-variants/README.md"><b>M1 D3: Structured RAG Evaluation →</b></a> ·
  <a href="../../../module1/m1-c3/README.md"><b>Live Azure Lab Guide</b></a>
</p>
<!-- nav:end -->

# Module 1 · Demo 2, Run hybrid search and semantic reranking in Azure

> ⚡ **Run from anywhere:** `./lab demo m1-demo2` or `./lab run m1-demo2 1` from the repository root, or run `./steps/0N-*.sh` from this demo directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m1-demo2` (or `--m1d2` / `--clip ai300-m103`).
>
> ☁️ **Full Live Azure Exercise:** [module1/m1-c3/README.md](../../../module1/m1-c3/README.md) (`m1-demo2-before` / `m1-demo2-after` branches & `lab-up.sh` / `lab-step.sh`).

<div align="center">

<img width="100%" src="../../../docs/learner-diagrams/nav-m1.svg" alt="M1 D2: Hybrid & Semantic Rerank architecture" />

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
  S1["configs/m1-demo2.json<br/>(semantic_candidates=50)"]
  S2["ai300/demos.py::hybrid_search<br/>(keyword · vector · hybrid · semantic)"]
  S3["ai300/core.py<br/>(by_query_type regression guard)"]
  S4["m1-demo2-azure-report.json<br/>(scores · comparison · decision)"]
  S1 --> S2 --> S3 --> S4
```

## Your steps

| Step | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Step 1 | `./steps/01-inspect-hybrid-config.sh` | `configs/m1-demo2.json` (`semantic_candidates`, `latency_budget_ms`, `policy_filter`), `ai300/azure.py` |
| Step 2 | `./steps/02-inspect-rerank-and-regression-guard.sh` | `ai300/demos.py` (`hybrid_search`, `by_query_type`, `RETAIN_BASELINE`), `ai300/core.py` (`retrieval_metrics`) |
| Step 3 | `./steps/03-run-offline-preflight-and-scores.sh` | `module1/m1-c3/scripts/preflight_check.sh --offline` & `docs/sample-reports/m1-demo2-azure-report.json` (`scores`) |
| Step 4 | `./steps/04-verify-comparison-and-decision.sh` | `docs/sample-reports/m1-demo2-azure-report.json` (`comparison`, `decision`) |
