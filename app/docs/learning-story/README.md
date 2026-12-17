<!-- nav:start -->
<p align="center">
  <a href="../../../README.md"><b>← Course Home</b></a> ·
  <a href="README.md"><b>Learning Story Hub</b></a> ·
  <a href="../../../module1/README.md"><b>Module 1</b></a> ·
  <a href="../../../module2/README.md"><b>Module 2</b></a> ·
  <a href="../../../module3/README.md"><b>Module 3</b></a>
</p>
<!-- nav:end -->

# Story to Learn: AI-300 Optimizing Generative AI Systems and Model Performance

> Follow one practitioner thread across every demonstration instead of memorizing isolated commands:
> **Here is the input → Here is what the system changes → This evidence tells me … → My next engineering decision is …**

Imagine you own a customer support assistant that misses exact `E17` account-reset policy rules and continues giving unreliable answers even after fine-tuning lowers training loss. Every module answers one concrete engineering question with measured Azure evidence.

## Study Plan & Engineering Questions You Will Answer

| Module · Demo | Real Engineering Question | Evidence You Inspect | Engineering Decision | Launch Demo |
|---|---|---|---|---|
| **Module 1 · Demo 1** Retrieval Chunk & Cutoff *(TO1, EO1a)* | Which chunk size keeps exception clauses whole and what cosine cutoff removes noise without dropping policies? | `chunk_sweep`, `cutoff_sweep`, `boundary_failure`, `2 - 1/@search.score` | Adopt `chunk_size=128`, `overlap=16`, `cosine_cutoff=0.5` | [Launch →](../../../module1/demo1-tune-chunk-sizes-and-cutoffs/README.md) |
| **Module 1 · Demo 2** Hybrid & Semantic Reranking *(TO1, EO1c)* | Does BM25 + vector RRF + L2 semantic reranking beat vector-only retrieval without hurting exact policy IDs? | `rrf_fused_score`, `semantic_reranker_score`, `by_query_type` | Adopt hybrid + semantic ranker (top 50) with zero slice regression | [Launch →](../../../module1/demo2-hybrid-search-and-semantic-reranking/README.md) |
| **Module 1 · Demo 3** Evaluate RAG Variants *(TO1, EO1d)* | Does improved retrieval actually raise end-to-end groundedness inside our latency budget? | `manual_answer_support`, `mean_latency_ms`, fixed 24-session A/B | Promote candidate (`+0.208` support) and declare synthetic-session limits | [Launch →](../../../module1/demo3-evaluate-rag-variants/README.md) |
| **Module 2 · Demo 1** Fine-Tune Domain Embeddings *(TO1, EO1b)* | When does contrastive domain tuning on `bge-small-en-v1.5` outperform baseline `all-MiniLM-L6-v2`? | `mini_vector` vs `bge_vector` vs `tuned_vector` nDCG@5 | Adopt `tuned_vector` in its own 384-dim Search field | [Launch →](../../../module2/demo1-fine-tune-domain-embeddings/README.md) |
| **Module 2 · Demo 2** Synthetic Data & Splits *(TO2, EO2b)* | How do we generate synthetic examples without leaking test policies or training on policy drift? | 48 generated, 36 human-approved, 12 rejected drift, `source_group` splits | Register versioned train/val JSONL assets in Azure ML | [Launch →](../../../module2/demo2-generate-and-version-synthetic-data/README.md) |
| **Module 2 · Demo 3** Train LoRA Adapter *(TO2, EO2a, EO2c)* | How do we adapt `Qwen3-0.6B` on CPU compute with response-only loss masking? | MLflow `epoch_1_val_loss=0.642`, `epoch_2_val_loss=0.418`, `-100` mask | Shortlist rank-4 adapter checkpoint for controlled rank comparison | [Launch →](../../../module2/demo3-train-lora-adapter/README.md) |
| **Module 2 · Demo 4** Tune LoRA Rank *(TO2, EO2a, EO2c)* | Does rank-8 beat rank-4 on validation loss when seed, LR, and splits stay locked? | `rank=4` (`4.8 MB`, `0.418`) vs `rank=8` (`9.5 MB`, `0.371`) | Shortlist both adapters for held-out Module 3 evaluation | [Launch →](../../../module2/demo4-tune-lora-rank-and-checkpoints/README.md) |
| **Module 3 · Demo 1** Evaluate Candidates *(TO2, EO2c)* | Which candidate adapter improves policy support over identical retrieved context with zero regression? | `schema_valid`, `policy_support`, `retrieved_context_sha256` | Register rank-8 `custom_model` bundle with SHA-256 lineage | [Launch →](../../../module3/demo1-evaluate-fine-tuned-candidates/README.md) |
| **Module 3 · Demo 2** Deploy Versioned Model *(TO2, EO2d)* | Can we deploy the candidate to Azure ML at 0% live exposure and verify it before routing users? | `traffic: {baseline: 100, candidate_r8: 0}`, direct smoke HTTP 200 | Approve deployment for 0%-exposure token-cap benchmarking | [Launch →](../../../module3/demo2-deploy-versioned-model/README.md) |
| **Module 3 · Demo 3** Optimize & Test Endpoint *(TO2, EO2c, EO2d)* | What output token limit stops answer clipping inside our 30s P95 latency ceiling? | `max_new_tokens=64` (clipped) vs `96` (`14.8s P95`, unclipped) | Freeze `max_new_tokens=96` and consume single-use final test once | [Launch →](../../../module3/demo3-optimize-and-test-endpoint/README.md) |
| **Module 3 · Demo 4** Monitor Canary & Rollback *(TO2, EO2c, EO2d)* | Do live Azure Monitor telemetry and 100% baseline rollback hold up under bounded traffic? | `canary_90_10`, P95 `14.92s`, CPU `64%`, 100% baseline verified | Approve release with verified rollback and archived ledger | [Launch →](../../../module3/demo4-monitor-canary-and-verify-rollback/README.md) |

## Visual Navigation Cards

<div align="center">

<a href="../../../module1/README.md"><img src="../learner-diagrams/nav-module1.svg" alt="Module 1 Study Card" width="520"></a>

<a href="../../../module2/README.md"><img src="../learner-diagrams/nav-module2.svg" alt="Module 2 Study Card" width="520"></a>

<a href="../../../module3/README.md"><img src="../learner-diagrams/nav-module3.svg" alt="Module 3 Study Card" width="520"></a>

</div>

<p align="center">
  <a href="../../../module1/demo1-tune-chunk-sizes-and-cutoffs/README.md"><img src="https://img.shields.io/badge/Module%201%20Demo%201-Chunk_%26_Cutoff-FF1675?style=for-the-badge" alt="Module 1 Demo 1"></a>
  <a href="../../../module1/demo2-hybrid-search-and-semantic-reranking/README.md"><img src="https://img.shields.io/badge/Module%201%20Demo%202-Hybrid_%26_Rerank-00A3FF?style=for-the-badge" alt="Module 1 Demo 2"></a>
  <a href="../../../module1/demo3-evaluate-rag-variants/README.md"><img src="https://img.shields.io/badge/Module%201%20Demo%203-Evaluate_RAG-585FA2?style=for-the-badge" alt="Module 1 Demo 3"></a>
  <a href="../../../module2/demo1-fine-tune-domain-embeddings/README.md"><img src="https://img.shields.io/badge/Module%202%20Demo%201-Tune_Embeddings-FFC942?style=for-the-badge" alt="Module 2 Demo 1"></a>
  <a href="../../../module2/demo2-generate-and-version-synthetic-data/README.md"><img src="https://img.shields.io/badge/Module%202%20Demo%202-Synthetic_Data-FFC942?style=for-the-badge" alt="Module 2 Demo 2"></a>
  <a href="../../../module2/demo3-train-lora-adapter/README.md"><img src="https://img.shields.io/badge/Module%202%20Demo%203-Train_LoRA-FFC942?style=for-the-badge" alt="Module 2 Demo 3"></a>
  <a href="../../../module2/demo4-tune-lora-rank-and-checkpoints/README.md"><img src="https://img.shields.io/badge/Module%202%20Demo%204-Tune_LoRA_Rank-FFC942?style=for-the-badge" alt="Module 2 Demo 4"></a>
  <a href="../../../module3/demo1-evaluate-fine-tuned-candidates/README.md"><img src="https://img.shields.io/badge/Module%203%20Demo%201-Eval_Candidates-02E088?style=for-the-badge" alt="Module 3 Demo 1"></a>
  <a href="../../../module3/demo2-deploy-versioned-model/README.md"><img src="https://img.shields.io/badge/Module%203%20Demo%202-Deploy_Model-02E088?style=for-the-badge" alt="Module 3 Demo 2"></a>
  <a href="../../../module3/demo3-optimize-and-test-endpoint/README.md"><img src="https://img.shields.io/badge/Module%203%20Demo%203-Test_Endpoint-02E088?style=for-the-badge" alt="Module 3 Demo 3"></a>
  <a href="../../../module3/demo4-monitor-canary-and-verify-rollback/README.md"><img src="https://img.shields.io/badge/Module%203%20Demo%204-Canary_%26_Rollback-02E088?style=for-the-badge" alt="Module 3 Demo 4"></a>
</p>
