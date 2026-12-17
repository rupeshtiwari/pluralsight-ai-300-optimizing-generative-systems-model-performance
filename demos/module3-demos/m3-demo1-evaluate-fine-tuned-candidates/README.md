<!-- nav:start -->
<p align="center">
  <a href="../../../README.md"><b>← Course Home</b></a> ·
  <a href="../../../docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 3 Overview</b></a> ·
  <a href="../../../demos/module2-demos/m2-demo4-tune-lora-rank-select-checkpoints/README.md"><b>← M2 D4: Tune LoRA Rank</b></a> ·
  <a href="../../../demos/module3-demos/m3-demo2-deploy-versioned-model/README.md"><b>M3 D2: Deploy Versioned Model →</b></a> ·
  <a href="../../../module3/m3-c2/README.md"><b>Live Azure Lab Guide</b></a>
</p>
<!-- nav:end -->

# Module 3 · Demo 1, Evaluate fine-tuned candidates in Azure ML

> ⚡ **Run from anywhere:** `./lab demo m3-demo1` or `./lab run m3-demo1 1` from the repository root, or run `./steps/0N-*.sh` from this demo directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m3-demo1` (or `--m3d1` / `--clip ai300-m302`).
>
> ☁️ **Full Live Azure Exercise:** [module3/m3-c2/README.md](../../../module3/m3-c2/README.md) (`m3-demo1-before` / `m3-demo1-after` branches & `lab-up.sh` / `lab-step.sh`).

<div align="center">

<img width="100%" src="../../../docs/learner-diagrams/nav-m3.svg" alt="M3 D1: Evaluate Candidates architecture" />

</div>

## Your scenario

Lower validation loss does not guarantee schema-valid or policy-grounded answers. You run one Azure ML CPU evaluation job comparing the base `Qwen3-0.6B` model and both LoRA adapters (`r=4`, `r=8`) over identical `retrieved_context`, enforce per-query-type floors and `max_regression=0.0` via manual semantic review, and promote only a candidate that clears every gate.

## Your learning goals

- **TO2**: Implement advanced fine-tuning and model customization
- **EO2c**: Monitor and optimize fine-tuned model performance

1. Evaluate base, `r=4`, and `r=8` models over identical SHA-256-locked `retrieved_context` *(TO2, EO2c)*
2. Enforce `schema_validity`, `manual_correctness`, `manual_answer_support`, and zero slice regression *(EO2c)*
3. Record full training/validation SHA-256 lineage for the winning candidate *(TO2, EO2c)*

## Your evidence path

```mermaid
flowchart LR
  S1["configs/m3-demo1.json<br/>(gates · minimum_by_query_type)"]
  S2["jobs/evaluate.py &amp; ai300/gates.py<br/>(identical retrieved_context · quality_checks)"]
  S3["ai300/demos.py::model_evaluate<br/>(manual semantic review + gate checks)"]
  S4["m3-demo1-azure-report.json<br/>(REGISTER rank-8 candidate)"]
  S1 --> S2 --> S3 --> S4
```

## Your steps

| Step | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Step 1 | `./steps/01-inspect-eval-gates-config.sh` | `configs/m3-demo1.json` (`gates`, `minimum_by_query_type`, `max_new_tokens`) |
| Step 2 | `./steps/02-inspect-evaluate-job-and-quality-checks.sh` | `jobs/evaluate.py` (`retrieved_context_sha256`), `ai300/gates.py` (`quality_checks`), `ai300/demos.py` (`model_evaluate`) |
| Step 3 | `./steps/03-run-offline-preflight-and-candidates.sh` | `module3/m3-c2/scripts/preflight_check.sh --offline` & `docs/sample-reports/m3-demo1-azure-report.json` (`candidates`) |
| Step 4 | `./steps/04-verify-registration-decision.sh` | `docs/sample-reports/m3-demo1-azure-report.json` (`decision`) |
