<!-- nav:start -->
<p align="center">
  <a href="../../../README.md"><b>← Course Home</b></a> ·
  <a href="../../../docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 2 Overview</b></a> ·
  <a href="../../../demos/module2-demos/m2-demo2-generate-version-synthetic-data/README.md"><b>← M2 D2: Synthetic Data & Splits</b></a> ·
  <a href="../../../demos/module2-demos/m2-demo4-tune-lora-rank-select-checkpoints/README.md"><b>M2 D4: Tune LoRA Rank →</b></a> ·
  <a href="../../../module2/m2-c5/README.md"><b>Live Azure Lab Guide</b></a>
</p>
<!-- nav:end -->

# Module 2 · Demo 3, Train a LoRA adapter in Azure ML

> ⚡ **Run from anywhere:** `./lab demo m2-demo3` or `./lab run m2-demo3 1` from the repository root, or run `./steps/0N-*.sh` from this demo directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m2-demo3` (or `--m2d3` / `--clip ai300-m205`).
>
> ☁️ **Full Live Azure Exercise:** [module2/m2-c5/README.md](../../../module2/m2-c5/README.md) (`m2-demo3-before` / `m2-demo3-after` branches & `lab-up.sh` / `lab-step.sh`).

<div align="center">

<img width="100%" src="../../../docs/learner-diagrams/nav-m2.svg" alt="M2 D3: Train LoRA Adapter architecture" />

</div>

## Your scenario

Full-weight fine-tuning of a base LLM on small support JSONL datasets risks overfitting and exceeds bounded CPU budgets. You train a rank-4 LoRA adapter (`q_proj`, `v_proj`) on `Qwen3-0.6B` in FP32 on Azure ML CPU compute using response-only loss masking (`-100` on prompt tokens, `batch_size=1`, `seed=17`) and log epoch training vs validation loss to MLflow.

## Your learning goals

- **TO2**: Implement advanced fine-tuning and model customization
- **EO2a**: Design and implement advanced fine-tuning methods
- **EO2c**: Monitor and optimize fine-tuned model performance

1. Configure bounded FP32 LoRA training (`r=4`, `q_proj`/`v_proj`, `batch_size=1`) in Azure ML *(TO2, EO2a)*
2. Verify response-only label masking (`-100` on prompt tokens, no silent target truncation) in `jobs/common.py` *(EO2a)*
3. Monitor epoch training vs validation loss in MLflow and reload the selected best checkpoint *(EO2c)*

## Your evidence path

```mermaid
flowchart LR
  S1["configs/m2-demo3.json<br/>(rank=4 · seed=17 · max_length=512)"]
  S2["jobs/common.py::response_features<br/>(prompt mask -100 · no truncation)"]
  S3["jobs/train_lora.py &amp; ai300/demos.py::lora_train<br/>(CPU FP32 LoRA · MLflow)"]
  S4["m2-demo3-azure-report.json<br/>(epoch_1 vs epoch_2 val_loss)"]
  S1 --> S2 --> S3 --> S4
```

## Your steps

| Step | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Step 1 | `./steps/01-inspect-lora-config.sh` | `configs/m2-demo3.json` (`rank`, `target_modules`, `max_length`, `batch_size`) |
| Step 2 | `./steps/02-inspect-response-only-masking-and-lora-job.sh` | `jobs/common.py` (`response_features`), `jobs/train_lora.py`, `ai300/demos.py` (`lora_train`) |
| Step 3 | `./steps/03-run-offline-preflight-and-mlflow-loss.sh` | `module2/m2-c5/scripts/preflight_check.sh --offline` & `docs/sample-reports/m2-demo3-azure-report.json` (`lora`, `mlflow`) |
| Step 4 | `./steps/04-verify-shortlist-decision.sh` | `docs/sample-reports/m2-demo3-azure-report.json` (`decision`) |
