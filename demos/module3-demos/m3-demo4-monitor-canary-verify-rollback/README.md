<!-- nav:start -->
<p align="center">
  <a href="../../../README.md"><b>← Course Home</b></a> ·
  <a href="../../../docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="../README.md"><b>Module 3 Overview</b></a> ·
  <a href="../../../demos/module3-demos/m3-demo3-optimize-test-model-endpoint/README.md"><b>← M3 D3: Optimize & Test Endpoint</b></a> ·
  <a href="../../../module3/m3-c5/README.md"><b>Live Azure Lab Guide</b></a>
</p>
<!-- nav:end -->

# Module 3 · Demo 4, Monitor canary traffic and verify rollback in Azure ML

> ⚡ **Run from anywhere:** `./lab demo m3-demo4` or `./lab run m3-demo4 1` from the repository root, or run `./steps/0N-*.sh` from this demo directory.
>
> 🧪 **Self-test before you start:** `./preflight-check --m3-demo4` (or `--m3d4` / `--clip ai300-m305`).
>
> ☁️ **Full Live Azure Exercise:** [module3/m3-c5/README.md](../../../module3/m3-c5/README.md) (`m3-demo4-before` / `m3-demo4-after` branches & `lab-up.sh` / `lab-step.sh`).

<div align="center">

<img width="100%" src="../../../docs/learner-diagrams/nav-m3.svg" alt="M3 D4: Canary & Rollback architecture" />

</div>

## Your scenario

A release is not safe just because a canary answers a few prompts—you must verify live Azure Monitor telemetry and prove rollback works before promotion. You shift traffic to `90/10`, inspect latency P95, CPU/memory, and 2xx/4xx/5xx metrics, then restore `100%` baseline traffic and verify recovery gates pass.

## Your learning goals

- **TO2**: Implement advanced fine-tuning and model customization
- **EO2c**: Monitor and optimize fine-tuned model performance
- **EO2d**: Manage a fine-tuned model from development through production deployment

1. Route bounded `90/10` canary traffic (`requests=60`) with fail-safe baseline restoration on error *(TO2, EO2d)*
2. Verify Azure Monitor telemetry (`RequestLatency_P95`, CPU/memory, 2xx/4xx/5xx) and manual semantic gates *(EO2c)*
3. Rehearse and verify `100%` baseline rollback recovery before approving release *(TO2, EO2d)*

## Your evidence path

```mermaid
flowchart LR
  S1["configs/m3-demo4.json<br/>(requests=60 · quality &amp; resource gates)"]
  S2["ai300/demos.py::_canary_step<br/>(90/10 split · Azure Monitor telemetry)"]
  S3["ai300/demos.py::canary_rollback<br/>(100% baseline restoration &amp; recovery gates)"]
  S4["m3-demo4-azure-report.json<br/>(RELEASE APPROVED · rollback verified)"]
  S1 --> S2 --> S3 --> S4
```

## Your steps

| Step | Script | Files, Functions & Sample Report Verified |
|---|---|---|
| Step 1 | `./steps/01-inspect-canary-and-rollback-config.sh` | `configs/m3-demo4.json` (`requests`, `latency_budget_ms`, `quality_gates`, `resource_gates`) |
| Step 2 | `./steps/02-inspect-canary-safety-restore.sh` | `ai300/demos.py` (`_canary_step`, `canary_rollback`), `ai300/gates.py` (`sample_counts`) |
| Step 3 | `./steps/03-run-offline-preflight-and-canary-metrics.sh` | `module3/m3-c5/scripts/preflight_check.sh --offline` & `docs/sample-reports/m3-demo4-azure-report.json` (`canary_90_10`, `rollback_rehearsal`) |
| Step 4 | `./steps/04-verify-release-approval.sh` | `docs/sample-reports/m3-demo4-azure-report.json` (`decision`) |
