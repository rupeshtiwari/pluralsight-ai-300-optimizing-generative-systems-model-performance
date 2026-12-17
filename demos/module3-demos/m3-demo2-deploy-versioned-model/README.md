<!-- nav:start -->
<p align="center">
  <a href="../../../README.md"><b>← Course Home</b></a> ·
  <a href="../../../docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 3 Overview</b></a> ·
  <a href="../../../demos/module3-demos/m3-demo1-evaluate-fine-tuned-candidates/README.md"><b>← M3 D1: Evaluate Candidates</b></a> ·
  <a href="../../../demos/module3-demos/m3-demo3-optimize-test-model-endpoint/README.md"><b>M3 D3: Optimize & Test Endpoint →</b></a> ·
  <a href="../../../module3/m3-c3/README.md"><b>Live Azure Lab Guide</b></a>
</p>
<!-- nav:end -->

# Module 3 · Demo 2, Deploy a versioned model to Azure ML

> ⚡ **Run from anywhere:** `./lab demo m3-demo2` or `./lab run m3-demo2 1` from the repository root, or run `./steps/0N-*.sh` from this demo directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m3-demo2` (or `--m3d2` / `--clip ai300-m303`).
>
> ☁️ **Full Live Azure Exercise:** [module3/m3-c3/README.md](../../../module3/m3-c3/README.md) (`m3-demo2-before` / `m3-demo2-after` branches & `lab-up.sh` / `lab-step.sh`).

<div align="center">

<img width="100%" src="../../../docs/learner-diagrams/nav-m3.svg" alt="M3 D2: Deploy Versioned Model architecture" />

</div>

## Your scenario

Shipping an unverified adapter straight to live traffic risks serving mismatched tokenizer or base weights. You package a self-contained `custom_model` bundle with `identity.json`, deploy it to the managed online endpoint at `0%` candidate traffic (`100%` baseline), and verify the direct `azureml-model-deployment` header and JSON schema smoke test via `serving/score.py`.

## Your learning goals

- **TO2**: Implement advanced fine-tuning and model customization
- **EO2d**: Manage a fine-tuned model from development through production deployment

1. Register a self-contained `custom_model` bundle containing base model, LoRA adapter, tokenizer, and SHA-256 identity *(TO2, EO2d)*
2. Deploy the candidate to the Azure ML managed online endpoint with `traffic=0` (`100%` baseline) *(EO2d)*
3. Run a direct targeted smoke test against `serving/score.py` verifying HTTP 200, model identity, and schema validity *(TO2, EO2d)*

## Your evidence path

```mermaid
flowchart LR
  S1["configs/m3-demo2.json<br/>(traffic=0)"]
  S2["serving/score.py<br/>(init · run · runtime_versions · model_identity)"]
  S3["ai300/demos.py::model_deploy<br/>(custom_model · 0% traffic · direct smoke)"]
  S4["m3-demo2-azure-report.json<br/>(HTTP 200 · schema_valid=true)"]
  S1 --> S2 --> S3 --> S4
```

## Your steps

| Step | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Step 1 | `./steps/01-inspect-zero-traffic-config.sh` | `configs/m3-demo2.json` (`traffic=0`), `ai300/demos.py` (`model_deploy`) |
| Step 2 | `./steps/02-inspect-serving-score-contract.sh` | `serving/score.py` (`init`, `run`, `max_new_tokens` bounds) |
| Step 3 | `./steps/03-run-offline-preflight-and-smoke-report.sh` | `module3/m3-c3/scripts/preflight_check.sh --offline` & `docs/sample-reports/m3-demo2-azure-report.json` (`traffic`, `direct_smoke_test`) |
| Step 4 | `./steps/04-verify-deploy-readiness.sh` | `docs/sample-reports/m3-demo2-azure-report.json` (`decision`) |
