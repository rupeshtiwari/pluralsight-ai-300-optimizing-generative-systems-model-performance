<!-- nav:start -->
<p align="center">
  <a href="../../../README.md"><b>← Course Home</b></a> ·
  <a href="../../../docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 2 Overview</b></a> ·
  <a href="../../../demos/module2-demos/m2-demo1-fine-tune-domain-embeddings/README.md"><b>← M2 D1: Fine-Tune Embeddings</b></a> ·
  <a href="../../../demos/module2-demos/m2-demo3-train-lora-adapter/README.md"><b>M2 D3: Train LoRA Adapter →</b></a> ·
  <a href="../../../module2/m2-c4/README.md"><b>Live Azure Lab Guide</b></a>
</p>
<!-- nav:end -->

# Module 2 · Demo 2, Generate and version synthetic data with Foundry

> ⚡ **Run from anywhere:** `./lab demo m2-demo2` or `./lab run m2-demo2 1` from the repository root, or run `./steps/0N-*.sh` from this demo directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m2-demo2` (or `--m2d2` / `--clip ai300-m204`).
>
> ☁️ **Full Live Azure Exercise:** [module2/m2-c4/README.md](../../../module2/m2-c4/README.md) (`m2-demo2-before` / `m2-demo2-after` branches & `lab-up.sh` / `lab-step.sh`).

<div align="center">

<img width="100%" src="../../../docs/learner-diagrams/nav-m2.svg" alt="M2 D2: Synthetic Data & Splits architecture" />

</div>

## Your scenario

Unreviewed synthetic training examples can leak test policies into training or hallucinate wrong policy numbers. You generate candidate JSONL pairs from training-only sources via Microsoft Foundry (`gpt-5.4-mini`), enforce `source_group` split separation (`train`, `validation`, `test`), require human acceptance (`manual_review_required=true`), and register versioned immutable Azure ML data assets with SHA-256 provenance.

## Your learning goals

- **TO2**: Implement advanced fine-tuning and model customization
- **EO2b**: Create and manage synthetic data for fine-tuning

1. Generate synthetic support JSONL examples solely from `train` split source documents via Foundry *(TO2, EO2b)*
2. Enforce `source_group` isolation and human review to reject policy-drift examples before training *(EO2b)*
3. Register immutable versioned Azure ML data assets with SHA-256 lineage for downstream LoRA training *(TO2, EO2b)*

## Your evidence path

```mermaid
flowchart LR
  S1["configs/m2-demo2.json &amp; data/corpus.jsonl<br/>(manual_review_required=true)"]
  S2["ai300/core.py::validate_splits<br/>(train · val · test source_group isolation)"]
  S3["ai300/demos.py::synthetic_data<br/>(Foundry generation + human review)"]
  S4["m2-demo2-azure-report.json<br/>(36 approved · 12 rejected · versioned assets)"]
  S1 --> S2 --> S3 --> S4
```

## Your steps

| Step | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Step 1 | `./steps/01-inspect-synthetic-config-and-splits.sh` | `configs/m2-demo2.json` (`manual_review_required`), `ai300/core.py` (`validate_splits`) |
| Step 2 | `./steps/02-inspect-synthetic-data-workflow.sh` | `ai300/demos.py` (`synthetic_data`), `ai300/core.py` (`prepare_manual_review`, `manual_review`) |
| Step 3 | `./steps/03-run-offline-preflight-and-review-counts.sh` | `module2/m2-c4/scripts/preflight_check.sh --offline` & `docs/sample-reports/m2-demo2-azure-report.json` |
| Step 4 | `./steps/04-verify-registered-data-assets.sh` | `docs/sample-reports/m2-demo2-azure-report.json` (`decision`) |
