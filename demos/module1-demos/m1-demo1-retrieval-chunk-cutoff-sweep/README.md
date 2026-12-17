<!-- nav:start -->
<p align="center">
  <a href="../../../README.md"><b>← Course Home</b></a> ·
  <a href="../../../docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 1 Overview</b></a> ·
  <a href="../../../demos/module1-demos/m1-demo2-hybrid-search-semantic-reranking/README.md"><b>M1 D2: Hybrid & Semantic Rerank →</b></a> ·
  <a href="../../../module1/m1-c2/README.md"><b>Live Azure Lab Guide</b></a>
</p>
<!-- nav:end -->

# Module 1 · Demo 1, Tune chunk sizes and similarity cutoffs on Azure AI Search results

> ⚡ **Run from anywhere:** `./lab demo m1-demo1` or `./lab run m1-demo1 1` from the repository root, or run `./steps/0N-*.sh` from this demo directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m1-demo1` (or `--m1d1` / `--clip ai300-m102`).
>
> ☁️ **Full Live Azure Exercise:** [module1/m1-c2/README.md](../../../module1/m1-c2/README.md) (`m1-demo1-before` / `m1-demo1-after` branches & `lab-up.sh` / `lab-step.sh`).

<div align="center">

<img width="100%" src="../../../docs/learner-diagrams/m1-demo1-architecture.svg" alt="M1 D1: Chunk & Cutoff Sweep architecture" />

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
  S1["configs/m1-demo1.json<br/>(64 · 128 · 192 chunks)"]
  S2["ai300/azure.py &amp; ai300/core.py<br/>(policy_filter · encode · cosine_from_score · boundary_failure)"]
  S3["chunk_sweep &amp; cutoff_sweep<br/>(Recall@5 · retained vs rejected)"]
  S4["ai300/demos.py<br/>(decision inside latency_budget_ms)"]
  S1 --> S2 --> S3 --> S4
```

## Your steps

| Step | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Step 1 | `./steps/01-inspect-chunk-and-filter-config.sh` | `configs/m1-demo1.json` (`chunk_sizes`, `latency_budget_ms`), `ai300/azure.py` (`policy_filter`, `encode`, `rejected`) |
| Step 2 | `./steps/02-inspect-cosine-and-boundary-checks.sh` | `ai300/core.py` (`cosine_from_score`, `boundary_failure`), `ai300/demos.py` (`retrieval_chunks`, `cutoff`, `latency_budget_ms`) |
| Step 3 | `./steps/03-read-chunk-sweep-recall.sh` | `docs/sample-reports/m1-demo1-azure-report.json` (`chunk_sweep`) + offline preflight |
| Step 4 | `./steps/04-read-cutoff-sweep-evidence.sh` | `docs/sample-reports/m1-demo1-azure-report.json` (`cutoff_sweep`) |
| Step 5 | `./steps/05-verify-latency-budget-selection.sh` | `docs/sample-reports/m1-demo1-azure-report.json` (`decision`) |
