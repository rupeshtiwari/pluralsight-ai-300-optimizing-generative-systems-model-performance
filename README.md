<!-- nav:start -->
<p align="center">
  <a href="README.md"><b>Home</b></a> ·
  <a href="app/docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="#project-architecture"><b>Project Architecture</b></a> ·
  <a href="#team-quickstart-2-minutes--offline-walkthrough--live-azure-lab"><b>Team Quickstart</b></a> ·
  <a href="#course-learning-objectives-complete-to--eo-guide"><b>Complete TO &amp; EO Guide</b></a> ·
  <a href="#what-you-will-learn-grouped-by-demonstration"><b>All Demonstrations</b></a> ·
  <a href="setup/README.md"><b>Setup</b></a> ·
  <a href="module1/README.md"><b>Module 1</b></a> ·
  <a href="module2/README.md"><b>Module 2</b></a> ·
  <a href="module3/README.md"><b>Module 3</b></a>
</p>
<!-- nav:end -->

# AI-300: Optimizing Generative AI Systems and Model Performance

[![Watch on Pluralsight](https://img.shields.io/badge/Watch_on-Pluralsight-FF1675?labelColor=2D2D2D)](https://www.pluralsight.com/authors/rupesh-tiwari)

A support assistant can retrieve the right policy fragment and still omit a crucial condition. Fine-tuning can lower training loss while making its answers worse. In this course you use actual Azure retrieval, CPU training, labeled evaluation and endpoint evidence to decide which change to keep and when to restore a baseline.

**Intermediate · 75-minute course · 11 operational demos. Watch all course modules on Pluralsight.** Source code is implemented and offline logic is checked. Live Azure execution is **NOT RUN** in this checkout's source-editing environment. Bundled sanitized sample reports under `app/docs/sample-reports/` let you walk through every demo locally with zero Azure credentials.

## Project Architecture

What real-world application are you optimizing? You operate the **Enterprise Account & Policy Support Assistant** (`app/ai300/` + `app/serving/score.py`), answering real customer account-reset (`E17`) and token-revocation (`NS-*`) support queries with cited JSON responses across three progressive Azure engineering layers:

<div align="center">

<img width="100%" src="app/docs/learner-diagrams/project-architecture.svg" alt="Enterprise Account and Policy Support Assistant Project Architecture" />

<sub>Real application architecture · Actual findings come from your Azure lab</sub>

</div>

## Jump Straight to Any Module or Demo

<div align="center">

<a href="app/docs/learning-story/README.md"><img src="app/docs/learner-diagrams/nav-learning-story.svg" alt="Open the Story to Learn Hub" width="520"></a>

<a href="module1/README.md"><img src="app/docs/learner-diagrams/nav-module1.svg" alt="Module 1: Optimize Retrieval and Evaluate RAG" width="520"></a>

<a href="module2/README.md"><img src="app/docs/learner-diagrams/nav-module2.svg" alt="Module 2: Adapt Embeddings and Fine-Tune Models" width="520"></a>

<a href="module3/README.md"><img src="app/docs/learner-diagrams/nav-module3.svg" alt="Module 3: Evaluate, Optimize, and Release Deployments" width="520"></a>

</div>

<p align="center">
  <a href="module1/demo1-tune-chunk-sizes-and-cutoffs/README.md"><img src="https://img.shields.io/badge/Module%201%20Demo%201-Chunk_%26_Cutoff-FF1675?style=for-the-badge" alt="Module 1 Demo 1"></a>
  <a href="module1/demo2-hybrid-search-and-semantic-reranking/README.md"><img src="https://img.shields.io/badge/Module%201%20Demo%202-Hybrid_%26_Rerank-00A3FF?style=for-the-badge" alt="Module 1 Demo 2"></a>
  <a href="module1/demo3-evaluate-rag-variants/README.md"><img src="https://img.shields.io/badge/Module%201%20Demo%203-Evaluate_RAG-585FA2?style=for-the-badge" alt="Module 1 Demo 3"></a>
  <a href="module2/demo1-fine-tune-domain-embeddings/README.md"><img src="https://img.shields.io/badge/Module%202%20Demo%201-Tune_Embeddings-FFC942?style=for-the-badge" alt="Module 2 Demo 1"></a>
  <a href="module2/demo2-generate-and-version-synthetic-data/README.md"><img src="https://img.shields.io/badge/Module%202%20Demo%202-Synthetic_Data-FFC942?style=for-the-badge" alt="Module 2 Demo 2"></a>
  <a href="module2/demo3-train-lora-adapter/README.md"><img src="https://img.shields.io/badge/Module%202%20Demo%203-Train_LoRA-FFC942?style=for-the-badge" alt="Module 2 Demo 3"></a>
  <a href="module2/demo4-tune-lora-rank-and-checkpoints/README.md"><img src="https://img.shields.io/badge/Module%202%20Demo%204-Tune_LoRA_Rank-FFC942?style=for-the-badge" alt="Module 2 Demo 4"></a>
  <a href="module3/demo1-evaluate-fine-tuned-candidates/README.md"><img src="https://img.shields.io/badge/Module%203%20Demo%201-Eval_Candidates-02E088?style=for-the-badge" alt="Module 3 Demo 1"></a>
  <a href="module3/demo2-deploy-versioned-model/README.md"><img src="https://img.shields.io/badge/Module%203%20Demo%202-Deploy_Model-02E088?style=for-the-badge" alt="Module 3 Demo 2"></a>
  <a href="module3/demo3-optimize-and-test-endpoint/README.md"><img src="https://img.shields.io/badge/Module%203%20Demo%203-Test_Endpoint-02E088?style=for-the-badge" alt="Module 3 Demo 3"></a>
  <a href="module3/demo4-monitor-canary-and-verify-rollback/README.md"><img src="https://img.shields.io/badge/Module%203%20Demo%204-Canary_%26_Rollback-02E088?style=for-the-badge" alt="Module 3 Demo 4"></a>
</p>

## Course Outline & Azure Foundry Model Substitution Gate

> **Tech-Stack Substitution Warning (`OWNER_APPROVED_SUBSTITUTION`):** The canonical approved course outline (`P037`, `P047`, `P092`, `P127`) specifies **`gpt-5.6-luna` (version `2026-07-09`)** in Microsoft Foundry and remains unchanged. Under explicit owner approval by **Rupesh Tiwari** (`app/course-contract.json` → `model_substitution_approval`, `status: "OWNER_APPROVED_SUBSTITUTION"`), `app/config.example.json` defaults to **`gpt-5.4-mini` (version `2026-03-17`)** with `require_deployment_identity_match: true`.

- **Strict Deployment Identity Enforcement (`P047`):** Foundry is called strictly by deployment name (`foundry_deployment`). Configuration and runtime checks (`cli.py:check_config`, `preflight.py`, `azure.py:generate`) enforce exact `foundry_deployment`, `foundry_model`, and `foundry_version` identity parity against your declared configuration and Azure Foundry deployment metadata, rejecting any model or version mismatch with `HOLD`. Zero Python code changes are needed to switch between **`gpt-5.6-luna` (`2026-07-09`)** and owner-approved **`gpt-5.4-mini` (`2026-03-17`)**.
- **Repository Slug Traceability (`P042`):** The outline records the author working slug `pluralsight-author-14-ai-300-optimizing-generative-systems-model-performance` alongside this published learner repository `pluralsight-ai-300-optimizing-generative-systems-model-performance`.

## Team Quickstart (2 Minutes — Offline Walkthrough + Live Azure Lab)

Clone on any macOS, Linux, or Windows (Git Bash) machine and play through **all 11 demonstrations** immediately without Azure credentials, or switch to live Azure lab execution when ready:

```bash
git clone https://github.com/rupeshtiwari/pluralsight-ai-300-optimizing-generative-systems-model-performance.git
cd pluralsight-ai-300-optimizing-generative-systems-model-performance

# 0. (Optional on macOS) One-click local .venv & readiness setup with verbose logs
./setup-mac.sh --check   # run without --check to create/update .venv

# 1. Verify all 11 demos, contracts, and offline unit tests (zero Azure credentials needed)
./preflight-check --all

# 2. Explore and run any of the 11 guided walkthroughs locally
./lab list all
./lab demo m1-demo1
./lab run m1-demo1 1     # or backwards-compatible: ./lab run 01-inspect
```

When running the complete reference source directly on `main` (or `git switch m1-demo1-after`) against your own Azure subscription ([setup/README.md](setup/README.md)):

```bash
cp app/config.example.json config.local.json   # fill in your Azure resource IDs & Foundry deployment
./module1/demo1-tune-chunk-sizes-and-cutoffs/scripts/lab-up.sh
./module1/demo1-tune-chunk-sizes-and-cutoffs/scripts/lab-step.sh 1
./module1/demo1-tune-chunk-sizes-and-cutoffs/scripts/lab-step.sh 2
./module1/demo1-tune-chunk-sizes-and-cutoffs/scripts/lab-step.sh 3
./module1/demo1-tune-chunk-sizes-and-cutoffs/scripts/lab-down.sh

# Or use the optional resumable live validation helper (primary walkthroughs use the per-demo ./lab-* commands above):
./run-live-validation --demo m1-demo1 --dry-run

# Safely reset transient state (preserves immutable evidence & consumed final-test ledger):
./lab reset m1-demo1
```

> **Want the hands-on coding challenge first?** Switch to `git switch m1-demo1-before` and implement `retrieval_chunks` in `app/ai300/demos.py` before running `lab-up.sh` (the `-before` starter intentionally stops with `STARTER` until completed; see [app/docs/exercise-branches.md](app/docs/exercise-branches.md)).

## Course Learning Objectives (Complete TO & EO Guide)

Every Terminal Objective (`TO*`) and Enabling Objective (`EO*`) referenced across this repository is defined below in plain English alongside the engineering question you will answer:

| Code | Learning Objective | Engineering Question You Will Answer | Practiced In |
|---|---|---|---|
| **TO1** | Optimize retrieval-augmented generation (RAG) performance and accuracy | Why did the assistant miss the policy—bad chunking, weak ranking, or outdated embeddings—and how do we measure the fix? | [Module 1 Overview](module1/README.md) |
| **EO1a** | Optimize retrieval performance by tuning similarity thresholds, chunk sizes, and retrieval strategies | Which chunk size keeps exception clauses whole and what cosine cutoff removes noise without dropping valid rules? | [Module 1 Demo 1](module1/demo1-tune-chunk-sizes-and-cutoffs/README.md) |
| **EO1b** | Select and fine-tune embedding models for domain-specific use cases and accuracy improvements | When does domain contrastive tuning on `bge-small-en-v1.5` outperform baseline `all-MiniLM-L6-v2` on held-out queries? | [Module 2 Demo 1](module2/demo1-fine-tune-domain-embeddings/README.md) |
| **EO1c** | Implement and optimize hybrid search approaches combining semantic and keyword-based retrieval | How do BM25 + vector RRF weights and semantic reranking improve relevance without regressing exact identifiers? | [Module 1 Demo 2](module1/demo2-hybrid-search-and-semantic-reranking/README.md) |
| **EO1d** | Evaluate and improve RAG system performance by using relevance metrics and A/B testing frameworks | Does the candidate retrieval config improve Recall@k, nDCG@k, and groundedness inside the latency budget? | [Module 1 Demo 3](module1/demo3-evaluate-rag-variants/README.md) |
| **TO2** | Implement advanced fine-tuning and model customization | When retrieval is already solid, how do we customize `Qwen3-0.6B` with verifiable data, LoRA training, and safe release gates? | [Module 2 Overview](module2/README.md) |
| **EO2a** | Design and implement advanced fine-tuning methods | How do SFT, LoRA rank tuning, and response-only loss compare against full-weight updates and DPO? | [Module 2 Demo 3](module2/demo3-train-lora-adapter/README.md) · [Module 2 Demo 4](module2/demo4-tune-lora-rank-and-checkpoints/README.md) |
| **EO2b** | Create and manage synthetic data for fine-tuning | How do we generate, leak-check, human-review, and version synthetic JSONL splits with Foundry? | [Module 2 Demo 2](module2/demo2-generate-and-version-synthetic-data/README.md) |
| **EO2c** | Monitor and optimize fine-tuned model performance | How do we spot train/val loss divergence, tune inference limits, and watch Request Latency P95 in Azure Monitor? | [Module 3 Demo 1](module3/demo1-evaluate-fine-tuned-candidates/README.md) · [Module 3 Demo 3](module3/demo3-optimize-and-test-endpoint/README.md) |
| **EO2d** | Manage a fine-tuned model from development through production deployment | How do we register, deploy at 0% traffic, gate promotion on untouched tests, and verify 100% rollback? | [Module 3 Demo 2](module3/demo2-deploy-versioned-model/README.md) · [Module 3 Demo 4](module3/demo4-monitor-canary-and-verify-rollback/README.md) |

## What you will learn, grouped by demonstration

Each demonstration isolates one measurable Azure retrieval or model-customization decision using real configs, code, and bundled sample reports (`app/docs/sample-reports/`):

### Module 1 · Demo 1, Tune chunk sizes and similarity cutoffs on Azure AI Search results

- Optimize retrieval-augmented generation (RAG) performance and accuracy *(TO1)*
- Optimize retrieval performance by tuning similarity thresholds, chunk sizes, and retrieval strategies *(EO1a)*

[Open Module 1 Demo 1 →](module1/demo1-tune-chunk-sizes-and-cutoffs/README.md) · `./lab demo m1-demo1`
### Module 1 · Demo 2, Run hybrid search and semantic reranking in Azure

- Optimize retrieval-augmented generation (RAG) performance and accuracy *(TO1)*
- Implement and optimize hybrid search approaches combining semantic and keyword-based retrieval *(EO1c)*

[Open Module 1 Demo 2 →](module1/demo2-hybrid-search-and-semantic-reranking/README.md) · `./lab demo m1-demo2`
### Module 1 · Demo 3, Evaluate RAG variants with Azure services

- Optimize retrieval-augmented generation (RAG) performance and accuracy *(TO1)*
- Evaluate and improve RAG system performance by using relevance metrics and A/B testing frameworks *(EO1d)*

[Open Module 1 Demo 3 →](module1/demo3-evaluate-rag-variants/README.md) · `./lab demo m1-demo3`
### Module 2 · Demo 1, Fine-tune domain embeddings in Azure ML

- Optimize retrieval-augmented generation (RAG) performance and accuracy *(TO1)*
- Select and fine-tune embedding models for domain-specific use cases and accuracy improvements *(EO1b)*

[Open Module 2 Demo 1 →](module2/demo1-fine-tune-domain-embeddings/README.md) · `./lab demo m2-demo1`
### Module 2 · Demo 2, Generate and version synthetic data with Foundry

- Implement advanced fine-tuning and model customization *(TO2)*
- Create and manage synthetic data for fine-tuning *(EO2b)*

[Open Module 2 Demo 2 →](module2/demo2-generate-and-version-synthetic-data/README.md) · `./lab demo m2-demo2`
### Module 2 · Demo 3, Train a LoRA adapter in Azure ML

- Implement advanced fine-tuning and model customization *(TO2)*
- Design and implement advanced fine-tuning methods *(EO2a)*
- Monitor and optimize fine-tuned model performance *(EO2c)*

[Open Module 2 Demo 3 →](module2/demo3-train-lora-adapter/README.md) · `./lab demo m2-demo3`
### Module 2 · Demo 4, Tune LoRA rank and select checkpoints in Azure ML

- Implement advanced fine-tuning and model customization *(TO2)*
- Design and implement advanced fine-tuning methods *(EO2a)*
- Monitor and optimize fine-tuned model performance *(EO2c)*

[Open Module 2 Demo 4 →](module2/demo4-tune-lora-rank-and-checkpoints/README.md) · `./lab demo m2-demo4`
### Module 3 · Demo 1, Evaluate fine-tuned candidates in Azure ML

- Implement advanced fine-tuning and model customization *(TO2)*
- Monitor and optimize fine-tuned model performance *(EO2c)*

[Open Module 3 Demo 1 →](module3/demo1-evaluate-fine-tuned-candidates/README.md) · `./lab demo m3-demo1`
### Module 3 · Demo 2, Deploy a versioned model to Azure ML

- Implement advanced fine-tuning and model customization *(TO2)*
- Manage a fine-tuned model from development through production deployment *(EO2d)*

[Open Module 3 Demo 2 →](module3/demo2-deploy-versioned-model/README.md) · `./lab demo m3-demo2`
### Module 3 · Demo 3, Optimize and test the Azure model endpoint

- Implement advanced fine-tuning and model customization *(TO2)*
- Monitor and optimize fine-tuned model performance *(EO2c)*
- Manage a fine-tuned model from development through production deployment *(EO2d)*

[Open Module 3 Demo 3 →](module3/demo3-optimize-and-test-endpoint/README.md) · `./lab demo m3-demo3`
### Module 3 · Demo 4, Monitor canary traffic and verify rollback in Azure ML

- Implement advanced fine-tuning and model customization *(TO2)*
- Monitor and optimize fine-tuned model performance *(EO2c)*
- Manage a fine-tuned model from development through production deployment *(EO2d)*

[Open Module 3 Demo 4 →](module3/demo4-monitor-canary-and-verify-rollback/README.md) · `./lab demo m3-demo4`

## Repository Layout

Only five clean top-level folders keep your workspace focused:

| Path | Purpose |
|---|---|
| `setup/` | One-time Python, Azure identity, and subscription setup ([setup/README.md](setup/README.md)) |
| `module1/` | Module 1 overview & 3 descriptive retrieval/RAG demos |
| `module2/` | Module 2 overview & 4 descriptive embedding/LoRA fine-tuning demos |
| `module3/` | Module 3 overview & 4 descriptive evaluation, deploy & rollback demos |
| `app/` | Application engine (`ai300/`, `jobs/`, `serving/`), configs, data, diagrams, sample reports, and tests |

## Exercises & Branches

`main` contains the complete project. Each of the eleven demos also has a real `-before` starter and a complete `-after` reference. The starter leaves only its own orchestration function unfinished in `app/ai300/demos.py`; shared setup, prior dependencies and recovery code remain. Use [the branch guide](app/docs/exercise-branches.md) and [the complete run guide](app/docs/run-demos.md) to run safely.

| Demo | Module · clip | Starter | Complete reference |
|---|---|---|---|
| [Demo: Tune chunk sizes and similarity cutoffs on Azure AI Search results](module1/demo1-tune-chunk-sizes-and-cutoffs/README.md) | 1 · 2 | `m1-demo1-before` | `m1-demo1-after` |
| [Demo: Run hybrid search and semantic reranking in Azure](module1/demo2-hybrid-search-and-semantic-reranking/README.md) | 1 · 3 | `m1-demo2-before` | `m1-demo2-after` |
| [Demo: Evaluate RAG variants with Azure services](module1/demo3-evaluate-rag-variants/README.md) | 1 · 5 | `m1-demo3-before` | `m1-demo3-after` |
| [Demo: Fine-tune domain embeddings in Azure ML](module2/demo1-fine-tune-domain-embeddings/README.md) | 2 · 2 | `m2-demo1-before` | `m2-demo1-after` |
| [Demo: Generate and version synthetic data with Foundry](module2/demo2-generate-and-version-synthetic-data/README.md) | 2 · 4 | `m2-demo2-before` | `m2-demo2-after` |
| [Demo: Train a LoRA adapter in Azure ML](module2/demo3-train-lora-adapter/README.md) | 2 · 5 | `m2-demo3-before` | `m2-demo3-after` |
| [Demo: Tune LoRA rank and select checkpoints in Azure ML](module2/demo4-tune-lora-rank-and-checkpoints/README.md) | 2 · 6 | `m2-demo4-before` | `m2-demo4-after` |
| [Demo: Evaluate fine-tuned candidates in Azure ML](module3/demo1-evaluate-fine-tuned-candidates/README.md) | 3 · 2 | `m3-demo1-before` | `m3-demo1-after` |
| [Demo: Deploy a versioned model to Azure ML](module3/demo2-deploy-versioned-model/README.md) | 3 · 3 | `m3-demo2-before` | `m3-demo2-after` |
| [Demo: Optimize and test the Azure model endpoint](module3/demo3-optimize-and-test-endpoint/README.md) | 3 · 4 | `m3-demo3-before` | `m3-demo3-after` |
| [Demo: Monitor canary traffic and verify rollback in Azure ML](module3/demo4-monitor-canary-and-verify-rollback/README.md) | 3 · 5 | `m3-demo4-before` | `m3-demo4-after` |

## Evidence and limits

The original dataset (`app/data/`) is intentionally tiny. Source-group separation prevents policy paraphrases leaking across model splits. Validation selects changes; final test is consumed once after settings freeze. The automatic `answer_support_proxy` is a conservative reference-match check; a human reviews semantic correctness/support before quality and release gates. [Data details](app/data/README.md) and [primary technical sources](app/docs/technical-sources.md) describe those boundaries.

## Finish and verify

Run your exercise's `lab-down.sh`. Retained baselines, storage and monitoring can remain billable: see [cleanup and troubleshooting](setup/README.md#troubleshooting-and-cleanup). To check the full source without Azure:

```bash
python3 app/scripts/check_source.py
./preflight-check --all
```
