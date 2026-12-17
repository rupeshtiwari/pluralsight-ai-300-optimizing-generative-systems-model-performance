<!-- nav:start -->
<p align="center">
  <a href="../../../README.md"><b>← Course Home</b></a> ·
  <a href="../../../docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 2 Overview</b></a> ·
  <a href="../../../demos/module1-demos/m1-demo3-evaluate-rag-variants/README.md"><b>← M1 D3: Structured RAG Evaluation</b></a> ·
  <a href="../../../demos/module2-demos/m2-demo2-generate-version-synthetic-data/README.md"><b>M2 D2: Synthetic Data & Splits →</b></a> ·
  <a href="../../../module2/m2-c2/README.md"><b>Live Azure Lab Guide</b></a>
</p>
<!-- nav:end -->

# Module 2 · Demo 1, Fine-tune domain embeddings in Azure ML

> ⚡ **Run from anywhere:** `./lab demo m2-demo1` or `./lab run m2-demo1 1` from the repository root, or run `./steps/0N-*.sh` from this demo directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m2-demo1` (or `--m2d1` / `--clip ai300-m202`).
>
> ☁️ **Full Live Azure Exercise:** [module2/m2-c2/README.md](../../../module2/m2-c2/README.md) (`m2-demo1-before` / `m2-demo1-after` branches & `lab-up.sh` / `lab-step.sh`).

<div align="center">

<img width="100%" src="../../../docs/learner-diagrams/nav-m2.svg" alt="M2 D1: Fine-Tune Embeddings architecture" />

</div>

## Your scenario

General embeddings confuse near-miss policy codes like `NS-404` (`t-token`) and `NS-101` (`t-reset`). You submit an Azure ML CPU contrastive fine-tuning job on `BAAI/bge-small-en-v1.5` using reviewed triplets (`data/embedding-pairs.jsonl`) with the BGE query instruction, index the tuned checkpoint into its own `tuned_vector` field so vector spaces never mix, and adopt it only if it beats both baselines on held-out nDCG@5.

## Your learning goals

- **TO1**: Optimize retrieval-augmented generation (RAG) performance and accuracy
- **EO1b**: Select and fine-tune embedding models for domain-specific use cases and accuracy improvements

1. Submit and verify a CPU contrastive embedding training job (`jobs/train_embedding.py`) in Azure ML *(TO1, EO1b)*
2. Keep `mini_vector`, `bge_vector`, and `tuned_vector` separated in Azure AI Search (384-dim) with identical query/doc encoder *(EO1b)*
3. Compare held-out validation `ndcg_at_k` against both baselines before adopting `tuned_vector` *(TO1, EO1b)*

## Your evidence path

```mermaid
flowchart LR
  S1["configs/m2-demo1.json &amp; data/embedding-pairs.jsonl<br/>(seed=17 · margin=0.2)"]
  S2["jobs/train_embedding.py<br/>(BGE query instruction · CPU contrastive loss)"]
  S3["ai300/demos.py::index_tuned_checkpoint<br/>(384-dim tuned_vector field)"]
  S4["m2-demo1-azure-report.json<br/>(mini vs bge vs tuned nDCG@5)"]
  S1 --> S2 --> S3 --> S4
```

## Your steps

| Step | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Step 1 | `./steps/01-inspect-embedding-config-and-pairs.sh` | `configs/m2-demo1.json` (`seed`, `epochs`, `learning_rate`, `margin`), `data/embedding-pairs.jsonl` |
| Step 2 | `./steps/02-inspect-bge-job-and-index-isolation.sh` | `jobs/train_embedding.py` (BGE query instruction), `ai300/demos.py` (`embedding_train`, `index_tuned_checkpoint`, `tuned_vector`) |
| Step 3 | `./steps/03-run-offline-preflight-and-metrics.sh` | `module2/m2-c2/scripts/preflight_check.sh --offline` & `docs/sample-reports/m2-demo1-azure-report.json` (`metrics`) |
| Step 4 | `./steps/04-verify-embedding-adoption-decision.sh` | `docs/sample-reports/m2-demo1-azure-report.json` (`decision`) |
