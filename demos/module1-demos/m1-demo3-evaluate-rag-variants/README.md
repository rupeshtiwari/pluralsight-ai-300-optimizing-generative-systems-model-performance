<!-- nav:start -->
<p align="center">
  <a href="../../../README.md"><b>← Course Home</b></a> ·
  <a href="../../../docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 1 Overview</b></a> ·
  <a href="../../../demos/module1-demos/m1-demo2-hybrid-search-semantic-reranking/README.md"><b>← M1 D2: Hybrid & Semantic Rerank</b></a> ·
  <a href="../../../demos/module2-demos/m2-demo1-fine-tune-domain-embeddings/README.md"><b>M2 D1: Fine-Tune Embeddings →</b></a> ·
  <a href="../../../module1/m1-c5/README.md"><b>Live Azure Lab Guide</b></a>
</p>
<!-- nav:end -->

# Module 1 · Demo 3, Evaluate RAG variants with Azure services

> ⚡ **Run from anywhere:** `./lab demo m1-demo3` or `./lab run m1-demo3 1` from the repository root, or run `./steps/0N-*.sh` from this demo directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m1-demo3` (or `--m1d3` / `--clip ai300-m105`).
>
> ☁️ **Full Live Azure Exercise:** [module1/m1-c5/README.md](../../../module1/m1-c5/README.md) (`m1-demo3-before` / `m1-demo3-after` branches & `lab-up.sh` / `lab-step.sh`).

<div align="center">

<img width="100%" src="../../../docs/learner-diagrams/nav-m1.svg" alt="M1 D3: Structured RAG Evaluation architecture" />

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
  S1["configs/m1-demo3.json<br/>(sessions=24 · fixed_sessions_no_early_efficacy)"]
  S2["ai300/demos.py::ab_experiment_contract<br/>&amp; rag_ab"]
  S3["ai300/core.py<br/>(assignment · answer_metrics · manual_review)"]
  S4["m1-demo3-azure-report.json<br/>(baseline vs candidate · decision)"]
  S1 --> S2 --> S3 --> S4
```

## Your steps

| Step | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Step 1 | `./steps/01-inspect-ab-contract-config.sh` | `configs/m1-demo3.json` (`sessions`, `primary_metric`, `stop_rule`), `ai300/demos.py` (`ab_experiment_contract`) |
| Step 2 | `./steps/02-inspect-rag-metrics-and-assignment.sh` | `ai300/core.py` (`assignment`, `answer_metrics`, `manual_review`), `ai300/demos.py` (`rag_ab`) |
| Step 3 | `./steps/03-run-offline-preflight-and-variants.sh` | `module1/m1-c5/scripts/preflight_check.sh --offline` & `docs/sample-reports/m1-demo3-azure-report.json` (`baseline`, `candidate`) |
| Step 4 | `./steps/04-verify-ab-decision.sh` | `docs/sample-reports/m1-demo3-azure-report.json` (`decision`) |
