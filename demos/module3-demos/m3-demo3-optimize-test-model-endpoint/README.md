<!-- nav:start -->
<p align="center">
  <a href="../../../README.md"><b>← Course Home</b></a> ·
  <a href="../../../docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 3 Overview</b></a> ·
  <a href="../../../demos/module3-demos/m3-demo2-deploy-versioned-model/README.md"><b>← M3 D2: Deploy Versioned Model</b></a> ·
  <a href="../../../demos/module3-demos/m3-demo4-monitor-canary-verify-rollback/README.md"><b>M3 D4: Canary & Rollback →</b></a> ·
  <a href="../../../module3/m3-c4/README.md"><b>Live Azure Lab Guide</b></a>
</p>
<!-- nav:end -->

# Module 3 · Demo 3, Optimize and test the Azure model endpoint

> ⚡ **Run from anywhere:** `./lab demo m3-demo3` or `./lab run m3-demo3 1` from the repository root, or run `./steps/0N-*.sh` from this demo directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m3-demo3` (or `--m3d3` / `--clip ai300-m304`).
>
> ☁️ **Full Live Azure Exercise:** [module3/m3-c4/README.md](../../../module3/m3-c4/README.md) (`m3-demo3-before` / `m3-demo3-after` branches & `lab-up.sh` / `lab-step.sh`).

<div align="center">

<img width="100%" src="../../../docs/learner-diagrams/nav-m3.svg" alt="M3 D3: Optimize & Test Endpoint architecture" />

</div>

## Your scenario

Capping `max_new_tokens=64` lowers latency but clips multi-step revocation answers (`NS-922`). You benchmark `64` vs `96` output tokens on validation queries against P95 latency (`<=30000` ms), CPU/memory resource gates, and manual semantic review, freeze the winning setting, and record a single-use final-test ledger so the test split is never re-opened for tuning.

## Your learning goals

- **TO2**: Implement advanced fine-tuning and model customization
- **EO2c**: Monitor and optimize fine-tuned model performance
- **EO2d**: Manage a fine-tuned model from development through production deployment

1. Benchmark `max_new_tokens` (`64` vs `96`) on the candidate endpoint at `0%` live traffic *(TO2, EO2c)*
2. Freeze the winning endpoint timeout and token limit only after manual semantic and resource gates pass *(EO2c, EO2d)*
3. Run the single-use held-out final test and record its immutable `.state/consumed-final-tests` ledger *(EO2d)*

## Your evidence path

```mermaid
flowchart LR
  S1["configs/m3-demo3.json<br/>(token_limits=[64,96] · resource_gates)"]
  S2["ai300/demos.py::endpoint_test<br/>(validation benchmark + frozen release)"]
  S3["ai300/gates.py &amp; single-use ledger<br/>(.state/consumed-final-tests)"]
  S4["m3-demo3-azure-report.json<br/>(FREEZE max_new_tokens=96)"]
  S1 --> S2 --> S3 --> S4
```

## Your steps

| Step | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Step 1 | `./steps/01-inspect-endpoint-optimization-config.sh` | `configs/m3-demo3.json` (`token_limits`, `latency_budget_ms`, `resource_gates`, `request_timeout_ms`) |
| Step 2 | `./steps/02-inspect-single-use-test-ledger.sh` | `ai300/demos.py` (`endpoint_test`, `consumed-final-tests`, `frozen-release.json`) |
| Step 3 | `./steps/03-run-offline-preflight-and-benchmark.sh` | `module3/m3-c4/scripts/preflight_check.sh --offline` & `docs/sample-reports/m3-demo3-azure-report.json` (`benchmark`) |
| Step 4 | `./steps/04-verify-frozen-token-decision.sh` | `docs/sample-reports/m3-demo3-azure-report.json` (`final_test_ledger`, `decision`) |
