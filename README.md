<!-- nav:start -->
<p align="center">
  <a href="README.md"><b>Home</b></a> ·
  <a href="docs/learning-story/README.md"><b>Learning Story Hub</b></a> ·
  <a href="#team-quickstart-2-minutes--offline-walkthrough--live-azure-lab"><b>Team Quickstart</b></a> ·
  <a href="#course-learning-objectives-complete-to--eo-guide"><b>Complete TO &amp; EO Guide</b></a> ·
  <a href="#what-you-will-learn-grouped-by-demonstration"><b>All Demonstrations</b></a> ·
  <a href="demos/module1-demos/README.md"><b>M1</b></a> ·
  <a href="demos/module2-demos/README.md"><b>M2</b></a> ·
  <a href="demos/module3-demos/README.md"><b>M3</b></a>
</p>
<!-- nav:end -->

# AI-300: Optimizing Generative AI Systems and Model Performance

A support assistant can retrieve the right policy fragment and still omit a crucial condition. Fine-tuning can lower training loss while making its answers worse. In this course you use actual Azure retrieval, CPU training, labeled evaluation and endpoint evidence to decide which change to keep and when to restore a baseline.

**Intermediate · 75-minute course · 11 operational demos. Course video: pending publication.** Source code is implemented and offline logic is checked. Live Azure execution is **NOT RUN** in this checkout's source-editing environment. No successful cloud output is included or simulated; bundled sample reports under `docs/sample-reports/` let you walk through every demo locally with zero Azure credentials.

<div align="center">

<img width="100%" src="docs/learner-diagrams/course-architecture.svg" alt="AI-300 Retrieval and Model Optimization Architecture" />

<sub>Illustrative architecture · Actual findings come from your Azure lab</sub>

</div>

## Jump Straight to Any Module or Demo

<div align="center">

<a href="docs/learning-story/README.md"><img src="docs/learner-diagrams/nav-learning-story.svg" alt="Open the Story to Learn Hub" width="520"></a>

<a href="demos/module1-demos/README.md"><img src="docs/learner-diagrams/nav-m1.svg" alt="Module 1: Optimize Retrieval and Evaluate RAG" width="520"></a>

<a href="demos/module2-demos/README.md"><img src="docs/learner-diagrams/nav-m2.svg" alt="Module 2: Adapt Embeddings and Fine-Tune Models" width="520"></a>

<a href="demos/module3-demos/README.md"><img src="docs/learner-diagrams/nav-m3.svg" alt="Module 3: Evaluate, Optimize, and Release Deployments" width="520"></a>

</div>

<p align="center">
  <a href="demos/module1-demos/m1-demo1-retrieval-chunk-cutoff-sweep/README.md"><img src="https://img.shields.io/badge/M1_D1-Chunk_%26_Cutoff-FF1675?style=for-the-badge" alt="M1D1"></a>
  <a href="demos/module1-demos/m1-demo2-hybrid-search-semantic-reranking/README.md"><img src="https://img.shields.io/badge/M1_D2-Hybrid_%26_Rerank-00A3FF?style=for-the-badge" alt="M1D2"></a>
  <a href="demos/module1-demos/m1-demo3-evaluate-rag-variants/README.md"><img src="https://img.shields.io/badge/M1_D3-Evaluate_RAG-585FA2?style=for-the-badge" alt="M1D3"></a>
  <a href="demos/module2-demos/m2-demo1-fine-tune-domain-embeddings/README.md"><img src="https://img.shields.io/badge/M2_D1-Tune_Embeddings-FFC942?style=for-the-badge" alt="M2D1"></a>
  <a href="demos/module2-demos/m2-demo2-generate-version-synthetic-data/README.md"><img src="https://img.shields.io/badge/M2_D2-Synthetic_Data-FFC942?style=for-the-badge" alt="M2D2"></a>
  <a href="demos/module2-demos/m2-demo3-train-lora-adapter/README.md"><img src="https://img.shields.io/badge/M2_D3-Train_LoRA-FFC942?style=for-the-badge" alt="M2D3"></a>
  <a href="demos/module2-demos/m2-demo4-tune-lora-rank-select-checkpoints/README.md"><img src="https://img.shields.io/badge/M2_D4-Tune_LoRA_Rank-FFC942?style=for-the-badge" alt="M2D4"></a>
  <a href="demos/module3-demos/m3-demo1-evaluate-fine-tuned-candidates/README.md"><img src="https://img.shields.io/badge/M3_D1-Eval_Candidates-02E088?style=for-the-badge" alt="M3D1"></a>
  <a href="demos/module3-demos/m3-demo2-deploy-versioned-model/README.md"><img src="https://img.shields.io/badge/M3_D2-Deploy_Model-02E088?style=for-the-badge" alt="M3D2"></a>
  <a href="demos/module3-demos/m3-demo3-optimize-test-model-endpoint/README.md"><img src="https://img.shields.io/badge/M3_D3-Test_Endpoint-02E088?style=for-the-badge" alt="M3D3"></a>
  <a href="demos/module3-demos/m3-demo4-monitor-canary-verify-rollback/README.md"><img src="https://img.shields.io/badge/M3_D4-Canary_%26_Rollback-02E088?style=for-the-badge" alt="M3D4"></a>
</p>

## Team Quickstart (2 Minutes — Offline Walkthrough + Live Azure Lab)

Clone on any macOS, Linux, or Windows (Git Bash) machine and play through **all 11 demonstrations** immediately without Azure credentials, or switch to live Azure lab execution when ready:

```bash
git clone https://github.com/rupeshtiwari/pluralsight-ai-300-optimizing-generative-systems-model-performance.git
cd pluralsight-ai-300-optimizing-generative-systems-model-performance

# 1. Verify all 11 demos, contracts, and 77 offline unit tests (zero Azure credentials needed)
./preflight-check --all

# 2. Explore and run any of the 11 guided walkthroughs locally
./lab list all
./lab demo m1-demo1
./lab run m1-demo1 1     # or backwards-compatible: ./lab run 01-inspect
```

When running against your own Azure subscription ([setup/README.md](setup/README.md)):

```bash
git switch m1-demo1-before
cp config.example.json config.local.json   # fill in your Azure resource IDs & Foundry deployment
./module1/m1-c2/scripts/lab-up.sh
./module1/m1-c2/scripts/lab-step.sh 1
./module1/m1-c2/scripts/lab-step.sh 2
./module1/m1-c2/scripts/lab-step.sh 3
./module1/m1-c2/scripts/lab-down.sh
```

## Course Learning Objectives (Complete TO & EO Guide)

Every Terminal Objective (`TO*`) and Enabling Objective (`EO*`) referenced across this repository is defined below in plain English alongside the engineering question you will answer:

| Code | Learning Objective | Engineering Question You Will Answer | Practiced In |
|---|---|---|---|
| **TO1** | Optimize retrieval-augmented generation (RAG) performance and accuracy | Why did the assistant miss the policy—bad chunking, weak ranking, or outdated embeddings—and how do we measure the fix? | [Module 1 Overview](demos/module1-demos/README.md) |
| **EO1a** | Optimize retrieval performance by tuning similarity thresholds, chunk sizes, and retrieval strategies | Which chunk size keeps exception clauses whole and what cosine cutoff removes noise without dropping valid rules? | [M1 Demo 1](demos/module1-demos/m1-demo1-retrieval-chunk-cutoff-sweep/README.md) |
| **EO1b** | Select and fine-tune embedding models for domain-specific use cases and accuracy improvements | When does domain contrastive tuning on `bge-small-en-v1.5` outperform baseline `all-MiniLM-L6-v2` on held-out queries? | [M2 Demo 1](demos/module2-demos/m2-demo1-fine-tune-domain-embeddings/README.md) |
| **EO1c** | Implement and optimize hybrid search approaches combining semantic and keyword-based retrieval | How do BM25 + vector RRF weights and semantic reranking improve relevance without regressing exact identifiers? | [M1 Demo 2](demos/module1-demos/m1-demo2-hybrid-search-semantic-reranking/README.md) |
| **EO1d** | Evaluate and improve RAG system performance by using relevance metrics and A/B testing frameworks | Does the candidate retrieval config improve Recall@k, nDCG@k, and groundedness inside the latency budget? | [M1 Demo 3](demos/module1-demos/m1-demo3-evaluate-rag-variants/README.md) |
| **TO2** | Implement advanced fine-tuning and model customization | When retrieval is already solid, how do we customize `Qwen3-0.6B` with verifiable data, LoRA training, and safe release gates? | [Module 2 Overview](demos/module2-demos/README.md) |
| **EO2a** | Design and implement advanced fine-tuning methods | How do SFT, LoRA rank tuning, and response-only loss compare against full-weight updates and DPO? | [M2 Demo 3](demos/module2-demos/m2-demo3-train-lora-adapter/README.md) · [M2 Demo 4](demos/module2-demos/m2-demo4-tune-lora-rank-select-checkpoints/README.md) |
| **EO2b** | Create and manage synthetic data for fine-tuning | How do we generate, leak-check, human-review, and version synthetic JSONL splits with Foundry? | [M2 Demo 2](demos/module2-demos/m2-demo2-generate-version-synthetic-data/README.md) |
| **EO2c** | Monitor and optimize fine-tuned model performance | How do we spot train/val loss divergence, tune inference limits, and watch Request Latency P95 in Azure Monitor? | [M3 Demo 1](demos/module3-demos/m3-demo1-evaluate-fine-tuned-candidates/README.md) · [M3 Demo 3](demos/module3-demos/m3-demo3-optimize-test-model-endpoint/README.md) |
| **EO2d** | Manage a fine-tuned model from development through production deployment | How do we register, deploy at 0% traffic, gate promotion on untouched tests, and verify 100% rollback? | [M3 Demo 2](demos/module3-demos/m3-demo2-deploy-versioned-model/README.md) · [M3 Demo 4](demos/module3-demos/m3-demo4-monitor-canary-verify-rollback/README.md) |

## What you will learn, grouped by demonstration

Each demonstration isolates one measurable Azure retrieval or model-customization decision using real configs, code, and bundled sample reports (`docs/sample-reports/`):

### Module 1 · Demo 1, Tune chunk sizes and similarity cutoffs on Azure AI Search results

- Optimize retrieval-augmented generation (RAG) performance and accuracy *(TO1)*
- Optimize retrieval performance by tuning similarity thresholds, chunk sizes, and retrieval strategies *(EO1a)*

[Open Guided Walkthrough →](demos/module1-demos/m1-demo1-retrieval-chunk-cutoff-sweep/README.md) · [Live Azure Exercise Guide](module1/m1-c2/README.md) · `./lab demo m1-demo1`
### Module 1 · Demo 2, Run hybrid search and semantic reranking in Azure

- Optimize retrieval-augmented generation (RAG) performance and accuracy *(TO1)*
- Implement and optimize hybrid search approaches combining semantic and keyword-based retrieval *(EO1c)*

[Open Guided Walkthrough →](demos/module1-demos/m1-demo2-hybrid-search-semantic-reranking/README.md) · [Live Azure Exercise Guide](module1/m1-c3/README.md) · `./lab demo m1-demo2`
### Module 1 · Demo 3, Evaluate RAG variants with Azure services

- Optimize retrieval-augmented generation (RAG) performance and accuracy *(TO1)*
- Evaluate and improve RAG system performance by using relevance metrics and A/B testing frameworks *(EO1d)*

[Open Guided Walkthrough →](demos/module1-demos/m1-demo3-evaluate-rag-variants/README.md) · [Live Azure Exercise Guide](module1/m1-c5/README.md) · `./lab demo m1-demo3`
### Module 2 · Demo 1, Fine-tune domain embeddings in Azure ML

- Optimize retrieval-augmented generation (RAG) performance and accuracy *(TO1)*
- Select and fine-tune embedding models for domain-specific use cases and accuracy improvements *(EO1b)*

[Open Guided Walkthrough →](demos/module2-demos/m2-demo1-fine-tune-domain-embeddings/README.md) · [Live Azure Exercise Guide](module2/m2-c2/README.md) · `./lab demo m2-demo1`
### Module 2 · Demo 2, Generate and version synthetic data with Foundry

- Implement advanced fine-tuning and model customization *(TO2)*
- Create and manage synthetic data for fine-tuning *(EO2b)*

[Open Guided Walkthrough →](demos/module2-demos/m2-demo2-generate-version-synthetic-data/README.md) · [Live Azure Exercise Guide](module2/m2-c4/README.md) · `./lab demo m2-demo2`
### Module 2 · Demo 3, Train a LoRA adapter in Azure ML

- Implement advanced fine-tuning and model customization *(TO2)*
- Design and implement advanced fine-tuning methods *(EO2a)*
- Monitor and optimize fine-tuned model performance *(EO2c)*

[Open Guided Walkthrough →](demos/module2-demos/m2-demo3-train-lora-adapter/README.md) · [Live Azure Exercise Guide](module2/m2-c5/README.md) · `./lab demo m2-demo3`
### Module 2 · Demo 4, Tune LoRA rank and select checkpoints in Azure ML

- Implement advanced fine-tuning and model customization *(TO2)*
- Design and implement advanced fine-tuning methods *(EO2a)*
- Monitor and optimize fine-tuned model performance *(EO2c)*

[Open Guided Walkthrough →](demos/module2-demos/m2-demo4-tune-lora-rank-select-checkpoints/README.md) · [Live Azure Exercise Guide](module2/m2-c6/README.md) · `./lab demo m2-demo4`
### Module 3 · Demo 1, Evaluate fine-tuned candidates in Azure ML

- Implement advanced fine-tuning and model customization *(TO2)*
- Monitor and optimize fine-tuned model performance *(EO2c)*

[Open Guided Walkthrough →](demos/module3-demos/m3-demo1-evaluate-fine-tuned-candidates/README.md) · [Live Azure Exercise Guide](module3/m3-c2/README.md) · `./lab demo m3-demo1`
### Module 3 · Demo 2, Deploy a versioned model to Azure ML

- Implement advanced fine-tuning and model customization *(TO2)*
- Manage a fine-tuned model from development through production deployment *(EO2d)*

[Open Guided Walkthrough →](demos/module3-demos/m3-demo2-deploy-versioned-model/README.md) · [Live Azure Exercise Guide](module3/m3-c3/README.md) · `./lab demo m3-demo2`
### Module 3 · Demo 3, Optimize and test the Azure model endpoint

- Implement advanced fine-tuning and model customization *(TO2)*
- Monitor and optimize fine-tuned model performance *(EO2c)*
- Manage a fine-tuned model from development through production deployment *(EO2d)*

[Open Guided Walkthrough →](demos/module3-demos/m3-demo3-optimize-test-model-endpoint/README.md) · [Live Azure Exercise Guide](module3/m3-c4/README.md) · `./lab demo m3-demo3`
### Module 3 · Demo 4, Monitor canary traffic and verify rollback in Azure ML

- Implement advanced fine-tuning and model customization *(TO2)*
- Monitor and optimize fine-tuned model performance *(EO2c)*
- Manage a fine-tuned model from development through production deployment *(EO2d)*

[Open Guided Walkthrough →](demos/module3-demos/m3-demo4-monitor-canary-verify-rollback/README.md) · [Live Azure Exercise Guide](module3/m3-c5/README.md) · `./lab demo m3-demo4`

## Who this is for

You already understand Python, JSONL, embeddings, RAG and train/validation/test splits, and you are familiar with Azure AI Search, Microsoft Foundry and Azure ML. You need the subscription permissions, regional model/semantic availability and CPU/endpoint quota listed in [setup](setup/README.md). Training and serving use CPU only.

## The system you operate

One small Free-tier Search index holds the original support corpus in 64-, 128- and 192-token windows. Its distinct baseline and tuned vector fields prevent encoder-version mixing. The Python runner sends real retrieval requests and fixed Foundry generation calls. Azure ML hosts contrastive embedding and Qwen LoRA CPU jobs, tracks actual results with MLflow, and serves a versioned baseline/candidate pair. Azure Monitor records operational evidence for the controlled canary and rollback.

[Open the complete run guide](docs/run-demos.md) for every demo command, dependency and manual-review checkpoint.

## Start once, then run an exercise

Follow [setup/README.md](setup/README.md) for exact installation, configuration, identity and cleanup. Your changes are resource/model configuration and a manual synthetic-data review; implementation source is supplied for inspection and controlled parameter edits in VS Code.

```bash
./module1/m1-c2/scripts/preflight_check.sh --offline
./module1/m1-c2/scripts/lab-up.sh
./module1/m1-c2/scripts/lab-step.sh 1
./module1/m1-c2/scripts/lab-step.sh 2
./module1/m1-c2/scripts/lab-step.sh 3
```

The offline check needs no credentials. The live commands fail closed when dependencies, permissions, matching jobs or required evidence are missing. Every run and attempted step gets a unique directory. Read the raw responses next to the report; field names are contracts, not canned observations.

## Exercises

| Demo | Module · clip | Starter | Complete reference | Walkthrough |
|---|---|---|---|---|
| [Demo: Tune chunk sizes and similarity cutoffs on Azure AI Search results](module1/m1-c2/README.md) | 1 · 2 | `m1-demo1-before` | `m1-demo1-after` | [Walkthrough](demos/module1-demos/m1-demo1-retrieval-chunk-cutoff-sweep/README.md) |
| [Run hybrid search and semantic reranking in azure](module1/m1-c3/README.md) | 1 · 3 | `m1-demo2-before` | `m1-demo2-after` | [Walkthrough](demos/module1-demos/m1-demo2-hybrid-search-semantic-reranking/README.md) |
| [Evaluate rag variants with azure services](module1/m1-c5/README.md) | 1 · 5 | `m1-demo3-before` | `m1-demo3-after` | [Walkthrough](demos/module1-demos/m1-demo3-evaluate-rag-variants/README.md) |
| [Fine-tune domain embeddings in azure ml](module2/m2-c2/README.md) | 2 · 2 | `m2-demo1-before` | `m2-demo1-after` | [Walkthrough](demos/module2-demos/m2-demo1-fine-tune-domain-embeddings/README.md) |
| [Generate and version synthetic data with foundry](module2/m2-c4/README.md) | 2 · 4 | `m2-demo2-before` | `m2-demo2-after` | [Walkthrough](demos/module2-demos/m2-demo2-generate-version-synthetic-data/README.md) |
| [Train a lora adapter in azure ml](module2/m2-c5/README.md) | 2 · 5 | `m2-demo3-before` | `m2-demo3-after` | [Walkthrough](demos/module2-demos/m2-demo3-train-lora-adapter/README.md) |
| [Tune lora rank and select checkpoints in azure ml](module2/m2-c6/README.md) | 2 · 6 | `m2-demo4-before` | `m2-demo4-after` | [Walkthrough](demos/module2-demos/m2-demo4-tune-lora-rank-select-checkpoints/README.md) |
| [Evaluate fine-tuned candidates in azure ml](module3/m3-c2/README.md) | 3 · 2 | `m3-demo1-before` | `m3-demo1-after` | [Walkthrough](demos/module3-demos/m3-demo1-evaluate-fine-tuned-candidates/README.md) |
| [Deploy a versioned model to azure ml](module3/m3-c3/README.md) | 3 · 3 | `m3-demo2-before` | `m3-demo2-after` | [Walkthrough](demos/module3-demos/m3-demo2-deploy-versioned-model/README.md) |
| [Optimize and test the azure model endpoint](module3/m3-c4/README.md) | 3 · 4 | `m3-demo3-before` | `m3-demo3-after` | [Walkthrough](demos/module3-demos/m3-demo3-optimize-test-model-endpoint/README.md) |
| [Monitor canary traffic and verify rollback in azure ml](module3/m3-c5/README.md) | 3 · 5 | `m3-demo4-before` | `m3-demo4-after` | [Walkthrough](demos/module3-demos/m3-demo4-monitor-canary-verify-rollback/README.md) |

## Files and branches

| Path | Purpose |
|---|---|
| `ai300/` | Shared real Azure engine, evidence checks, metrics and CLI |
| `jobs/` | CPU embedding, response-only LoRA and validation jobs |
| `serving/score.py` | FP32 scoring and observable model identity |
| `configs/` | Small per-demo controls and declared quality gates |
| `data/` | Original policies, grouped labels and reviewed embedding pairs |
| `demos/` | Guided 11-demo walkthroughs and executable `./steps/*.sh` scripts |
| `docs/sample-reports/` | Portable sanitized JSON reports for credential-free walkthroughs |
| `environments/` | Separate pinned CPU training and serving environments |
| `module*/` | Standalone learner pages and stable live Azure wrappers |
| `tests/` | Labeled offline logic tests, never cloud proof |
| `course-contract.json` | Exact objectives, dependencies, commands and expected fields |
| `evidence/` | Ignored local real-run outputs; never committed secrets |

`main` contains the complete project. Each of the eleven demos also has a real `-before` starter and a complete `-after` reference. The starter leaves only its own orchestration function unfinished; shared setup, prior dependencies and recovery code remain. Use [the branch guide](docs/exercise-branches.md) to choose, implement, compare and run a demo safely. A completed source branch does not supply Azure credentials, completed jobs or cloud proof.

## Evidence and limits

The original dataset is intentionally tiny. Source-group separation prevents policy paraphrases leaking across model splits. Validation selects changes; final test is consumed once after settings freeze. The automatic `answer_support_proxy` is a conservative reference-match check; a human reviews semantic correctness/support before quality and release gates. It is narrow and the synthetic-session experiment cannot establish real-user impact. Read failures before trusting averages. [Data details](data/README.md) and [primary technical sources](docs/technical-sources.md) describe those boundaries.

A completed training job, passing source check, zero-traffic deployment and passing release gate are different states. Use only genuine Azure responses and matching artifacts. Failed quality gates retain the baseline; missing telemetry remains missing.

## Finish and verify

Run your exercise's `lab-down.sh`. It removes the course candidate and alert when applicable, restores baseline traffic for rollback, and checks CPU scale-down configuration. Endpoint deletion is explicit and scoped to the dedicated course endpoint. Retained baselines, storage and monitoring can remain billable: see [cleanup and troubleshooting](setup/README.md#troubleshooting-and-cleanup). Keep the consumed-test ledger and raw evidence with your reports.

To check the source without Azure:

```bash
python3 scripts/check_source.py
./preflight-check --all
```
