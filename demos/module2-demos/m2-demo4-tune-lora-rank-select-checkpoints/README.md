<!-- nav:start -->
<p align="center">
  <a href="../../../README.md"><b>← Course Home</b></a> ·
  <a href="../../../docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 2 Overview</b></a> ·
  <a href="../../../demos/module2-demos/m2-demo3-train-lora-adapter/README.md"><b>← M2 D3: Train LoRA Adapter</b></a> ·
  <a href="../../../demos/module3-demos/m3-demo1-evaluate-fine-tuned-candidates/README.md"><b>M3 D1: Evaluate Candidates →</b></a> ·
  <a href="../../../module2/m2-c6/README.md"><b>Live Azure Lab Guide</b></a>
</p>
<!-- nav:end -->

# Module 2 · Demo 4, Tune LoRA rank and select checkpoints in Azure ML

> ⚡ **Run from anywhere:** `./lab demo m2-demo4` or `./lab run m2-demo4 1` from the repository root, or run `./steps/0N-*.sh` from this demo directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m2-demo4` (or `--m2d4` / `--clip ai300-m206`).
>
> ☁️ **Full Live Azure Exercise:** [module2/m2-c6/README.md](../../../module2/m2-c6/README.md) (`m2-demo4-before` / `m2-demo4-after` branches & `lab-up.sh` / `lab-step.sh`).

<div align="center">

<img width="100%" src="../../../docs/learner-diagrams/nav-m2.svg" alt="M2 D4: Tune LoRA Rank architecture" />

</div>

## Your scenario

Changing LoRA rank without holding learning rate, seed, data SHA-256, and environment constant invalidates any comparison. You launch a controlled `rank=8` Azure ML CPU run holding every other factor fixed against the `rank=4` run, enforce zero factor drift in `lora_select`, and shortlist both checkpoints for downstream evaluation.

## Your learning goals

- **TO2**: Implement advanced fine-tuning and model customization
- **EO2a**: Design and implement advanced fine-tuning methods
- **EO2c**: Monitor and optimize fine-tuned model performance

1. Sweep LoRA rank (`r=8` vs `r=4`) while enforcing zero controlled-factor drift *(TO2, EO2a)*
2. Inspect MLflow validation loss and adapter footprint across rank runs *(EO2c)*
3. Shortlist candidate adapter checkpoints for held-out Module 3 evaluation *(TO2, EO2c)*

## Your evidence path

```mermaid
flowchart LR
  S1["configs/m2-demo4.json<br/>(rank=8 vs baseline rank=4)"]
  S2["ai300/demos.py::lora_select<br/>(Controlled factor drift guard)"]
  S3["m2-demo4-azure-report.json<br/>(r=4 vs r=8 val_loss &amp; adapter_mb)"]
  S4["Shortlisted adapters<br/>(forwarded to Module 3 eval)"]
  S1 --> S2 --> S3 --> S4
```

## Your steps

| Step | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Step 1 | `./steps/01-inspect-rank-sweep-config.sh` | `configs/m2-demo4.json` (`rank`), `ai300/demos.py` (`lora_select`) |
| Step 2 | `./steps/02-inspect-checkpoint-lineage.sh` | `jobs/train_lora.py` (`result.json`, `data_sha256`, `validation_sha256`) |
| Step 3 | `./steps/03-run-offline-preflight-and-rank-runs.sh` | `module2/m2-c6/scripts/preflight_check.sh --offline` & `docs/sample-reports/m2-demo4-azure-report.json` (`runs`) |
| Step 4 | `./steps/04-verify-shortlist-decision.sh` | `docs/sample-reports/m2-demo4-azure-report.json` (`decision`) |
