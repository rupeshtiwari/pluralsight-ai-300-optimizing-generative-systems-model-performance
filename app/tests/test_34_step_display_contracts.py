"""SF-02: Snapshot and contract tests for all 34 step terminal summaries."""
import os
import subprocess
import unittest
from pathlib import Path
from unittest.mock import patch

from ai300 import core
from ai300.display import render_hold, render_summary


def _fixture_for(stem: str, step: int) -> dict:
    if stem == "m1-demo1":
        if step == 1:
            return {
                "indexed_chunks": 42,
                "variants": {
                    "64": {"recall_at_k": 0.7, "ndcg_at_k": 0.65, "boundary_failure": 1, "p95_latency_ms": 110.0},
                    "128": {"recall_at_k": 1.0, "ndcg_at_k": 0.92, "boundary_failure": 0, "p95_latency_ms": 125.0},
                },
                "rows": [{"variant": "64", "settings": {"chunk_size": 64}, "retained": [{"source_id": "v-e17-v2", "cosine_similarity": 0.81}], "rejected": []}],
            }
        if step == 2:
            return {
                "settings": {"size": 128, "depth": 20, "cutoff": 0.5},
                "rows": [{
                    "variant": "depth20-cut05",
                    "settings": {"size": 128, "depth": 20, "cutoff": 0.5},
                    "retained": [{"source_id": "v-e17-v2", "cosine_similarity": 0.78}],
                    "rejected": [{"source_id": "v-old-1", "cosine_similarity": 0.31}],
                }],
                "retained": [{"source_id": "v-e17-v2", "cosine_similarity": 0.78}],
                "rejected": [{"source_id": "v-old-1", "cosine_similarity": 0.31}],
            }
        return {
            "comparison": {"1-128": {"recall_at_k": 1.0, "boundary_failure": 0, "p95_latency_ms": 125.0}},
            "selected_variant": "2-depth20-cut05",
            "selected_settings": {"size": 128, "depth": 20, "cutoff": 0.5},
            "latency_budget_ms": 30000,
        }
    if stem == "m1-demo2":
        if step == 1:
            return {
                "variants": {"keyword": {"ndcg_at_k": 0.7}, "hybrid": {"ndcg_at_k": 0.88}},
                "rows": [{"variant": "hybrid", "retained": [{"source_id": "v-e17-v2", "@search.score": 0.032}]}],
            }
        if step == 2:
            return {
                "settings": {"mode": "semantic", "weight": 2.0, "depth": 50},
                "variants": {"semantic-w2-k50": {"ndcg_at_k": 0.94}},
                "rows": [{"variant": "semantic-w2-k50", "retained": [{"source_id": "v-e17-v2", "@search.score": 0.033, "@search.rerankerScore": 2.81}]}],
            }
        return {
            "decision": "RETAIN_BASELINE",
            "query_type_regressions": [{"variant": "semantic-w2-k50", "query_type": "exact_identifier", "regressed_metrics": ["ndcg_at_k"]}],
            "score_types": {"keyword": "BM25", "hybrid": "RRF"},
            "example_rows": [{"variant": "hybrid", "retained": [{"source_id": "v-e17-v2", "@search.score": 0.032, "@search.rerankerScore": None}]}],
        }
    if stem == "m1-demo3":
        if step == 1:
            return {
                "fixed_generation": {"deployment": "dep", "model": "gpt-5.4-mini", "model_version": "2026-03-17"},
                "variants": {"A": {"recall_at_k": 0.9}, "B": {"recall_at_k": 0.95}},
                "rows": [{"variant": "A", "generation_evidence": {"usage": {"prompt_tokens": 50, "completion_tokens": 20}}}],
                "manual_review_path": "/tmp/rag-variants-review.jsonl",
                "token_usage": {"prompt_tokens": 50, "completion_tokens": 20, "total_tokens": 70},
            }
        if step == 2:
            return {
                "comparison": {"A": {"manual_answer_support": 0.8}, "B": {"manual_answer_support": 0.9}},
                "regressions": [],
                "regression_observed": False,
                "manual_semantic_review": {"summary": {"manual_correctness": 0.9, "manual_answer_support": 0.85}},
            }
        return {
            "decision": "COLLECT_MORE_EVIDENCE",
            "primary_metric": "manual_answer_support",
            "stop_rule": "fixed 24 sessions; no early efficacy stopping",
            "arm_summary": {"A": {"manual_answer_support": 0.8}, "B": {"manual_answer_support": 0.8}},
            "difference_B_minus_A": 0.0,
            "uncertainty": "Not estimated: synthetic sessions cover 10 distinct questions.",
            "mlflow_run_id": "mlflow-ab-1",
            "manual_semantic_review": {"summary": {"manual_answer_support": 0.8}},
            "assigned_sessions": 24,
            "completed_outcomes": 24,
            "failed_outcomes": 0,
            "retrieval_decision_receipt": {"decision": "COLLECT_MORE_EVIDENCE", "settings": {"field": "mini_vector"}, "evidence_sha256": "a" * 64},
            "token_usage": {"prompt_tokens": 120, "completion_tokens": 48, "total_tokens": 168},
        }
    if stem == "m2-demo1":
        if step == 1:
            return {"job_name": "emb-job-1", "job_id": "id-1", "config": {"epochs": 2}, "environment_id": "env-1", "studio_url": "https://ml.azure.com/job/1"}
        if step == 2:
            return {"status": "Completed", "result": {"validation_ndcg": 0.91}, "output_path": "/tmp/emb-out", "result_sha256": "b" * 64}
        return {
            "decision": "ADOPT",
            "baseline": {"variants": {"minilm": {"ndcg_at_k": 0.72}, "bge": {"ndcg_at_k": 0.78}}},
            "tuned": {"variants": {"tuned": {"ndcg_at_k": 0.91}}},
            "checkpoint_job": "emb-job-1",
            "query_and_document_encoder_identical": True,
            "retrieval_decision_receipt": {"decision": "ADOPT", "settings": {"field": "tuned_vector"}, "evidence_sha256": "c" * 64},
        }
    if stem == "m2-demo2":
        if step == 1:
            return {"generated_path": "/tmp/generated.jsonl", "review_path": "/tmp/review.jsonl", "examples": 6, "token_usage": {"prompt_tokens": 300, "completion_tokens": 150, "total_tokens": 450}}
        if step == 2:
            return {"accepted": 5, "rejected": 1, "data_path": "/tmp/reviewed-data", "hashes": {"accepted.jsonl": "d" * 64}}
        return {"data_assets": {"accepted": "id1", "test": "id2"}, "version": "20261217", "final_test_separate": True}
    if stem == "m2-demo3":
        if step == 1:
            return {"configuration": {"rank": 4, "learning_rate": 0.0002, "batch_size": 1, "epochs": 2}, "data_assets": {"training_bundle": "b1"}, "response_only_loss": "Prompt labels are -100."}
        if step == 2:
            return {"job_name": "lora-r4", "status": "Completed", "output_path": "/tmp/lora-r4", "result": {"validation_loss": 0.41}}
        return {
            "job_name": "lora-r4",
            "history": [{"epoch": 1, "training_loss": 0.8, "validation_loss": 0.5}, {"epoch": 2, "training_loss": 0.4, "validation_loss": 0.42}],
            "divergence_observed": False,
            "base": {"summary": {"schema_validity": 0.5}},
            "adapted": {"summary": {"schema_validity": 1.0}},
            "selected_epoch": 2,
        }
    if stem == "m2-demo4":
        if step == 1:
            return {"job_name": "lora-r8", "config": {"rank": 8}, "inputs": {"training_data": "bundle"}}
        if step == 2:
            return {"first": {"result": {"validation_loss": 0.42, "elapsed_seconds": 60}}, "second": {"result": {"validation_loss": 0.35, "elapsed_seconds": 85}}, "controlled_factors": ["learning_rate", "seed"]}
        return {"selected_job": "lora-r8", "candidate_versions": [{"job": "lora-r4", "validation_loss": 0.42, "elapsed_seconds": 60}, {"job": "lora-r8", "validation_loss": 0.35, "elapsed_seconds": 85}], "selection_rule": "lowest validation loss", "result": {"validation_loss": 0.35}}
    if stem == "m3-demo1":
        if step == 1:
            return {"job_name": "eval-1", "config": {"retrieval_provenance": "VERIFIED_RETRIEVAL_RECEIPT"}, "inputs": {"adapter": "u1"}}
        if step == 2:
            return {"status": "Completed", "failure_rows": {"base": [{"query_id": "v-e17"}], "adapter": []}, "result": {"results": {}}, "manual_review_path": "/tmp/model-validation-review.jsonl"}
        return {
            "decision": "PASS",
            "gate_checks": {"manual_correctness": True, "schema_validity": True},
            "base": {"manual_correctness": 0.5, "schema_validity": 0.8},
            "candidate": {"manual_correctness": 1.0, "schema_validity": 1.0},
            "evaluation_job": "eval-1",
            "validation_hash": "e" * 64,
            "manual_semantic_review": {"summary": {"manual_correctness": 1.0, "manual_answer_support": 1.0}},
            "retrieval_provenance": "VERIFIED_RETRIEVAL_RECEIPT",
        }
    if stem == "m3-demo2":
        if step == 1:
            return {"model_id": "ai300-support-lora:1", "model_identity": {"model_name": "ai300-support-lora", "model_version": "1", "training_job": "lora-r8"}, "bundle_hashes": {"identity.json": "f" * 64}}
        if step == 2:
            return {"candidate_deployment": "candidate", "environment": "serve-env:1", "scoring_sha256": "1" * 64, "traffic_before": {"baseline": 100}, "status": "SUBMITTED"}
        return {"provisioning_state": "Succeeded", "traffic": {"baseline": 100, "candidate": 0}, "model_identity": {"model_name": "ai300-support-lora", "model_version": "1"}, "smoke_response": {"deployment": "candidate"}, "baseline_response": {"deployment": "baseline"}, "latency_ms": 84.2}
    if stem == "m3-demo3":
        if step == 1:
            return {
                "benchmarks": {"64": {"rows": [{}], "summary": {"p95_latency_ms": 400}}, "96": {"rows": [{}], "summary": {"p95_latency_ms": 510}}},
                "utilization_evidence": {"64": {"snapshots": []}, "96": {"snapshots": []}},
                "selected_max_new_tokens": 96,
                "token_usage": {"prompt_tokens": 200, "completion_tokens": 80, "total_tokens": 280},
            }
        if step == 2:
            return {
                "frozen_release": {"max_new_tokens": 96, "request_timeout_ms": 180000},
                "frozen_release_sha256": "2" * 64,
                "final_test": {"rows": [{}], "baseline_comparison": {"rows": [{}]}},
                "manual_review_path": "/tmp/final-test-review.jsonl",
            }
        return {
            "release_decision": "PASS",
            "gate_checks": {"p95_latency_ms": True, "candidate_CpuUtilizationPercentage": True},
            "baseline_comparison": {"rows": [{}]},
            "mlflow_run_id": "mlflow-final-1",
        }
    # m3-demo4
    if step == 1:
        return {"traffic": {"baseline": 90, "candidate": 10}, "rows": [{}], "sample_counts": {"baseline": {"general": 10}, "candidate": {"general": 2}}, "manual_review_path": "/tmp/canary-review.jsonl"}
    if step == 2:
        return {"alert_id": "/alerts/ai300-p95", "alert": {"properties": {"enabled": True}}, "metric_snapshot": {"window_start": "2026-12-17T00:00:00Z", "window_end": "2026-12-17T00:03:00Z", "snapshots": [{}, {}]}, "telemetry_status": "AVAILABLE"}
    if step == 3:
        return {"decision": "ELIGIBLE_PENDING_ROLLBACK", "failed_gates": [], "gate_checks": {"operational_p95": True, "manual_answer_support": True}, "manual_semantic_review": {"summary": {"manual_correctness": 1.0, "manual_answer_support": 1.0}}}
    return {"traffic": {"baseline": 100, "candidate": 0}, "rollback_verified": True, "routed_responses": {"rows": [{}]}, "recovery_metrics": {"window_start": "2026-12-17T00:05:00Z", "window_end": "2026-12-17T00:07:00Z", "snapshots": [{}]}}


class Display34StepContractTests(unittest.TestCase):
    def test_all_34_step_summaries_render_projected_fields_paths_and_labels(self):
        contract = core.read(core.ROOT / "course-contract.json")
        total = 0
        with patch.dict(os.environ, {"NO_COLOR": "1"}):
            for demo in contract["demos"]:
                stem = demo["stem"]
                for step in demo["steps"]:
                    total += 1
                    n = step["n"]
                    payload = _fixture_for(stem, n)
                    out = render_summary(
                        f"AI-300 {stem} · Step {n} Complete",
                        {**payload, "demo": stem, "step": n},
                        demo=stem,
                        run_id=f"RUN-{stem}-{n}",
                        source_sha="abcdef1234567890",
                        report_path=f"/tmp/{stem}-step-{n}/report.json",
                        log_path=f"/tmp/{stem}-run.log",
                    )
                    with self.subTest(demo=stem, step=n):
                        self.assertIn(f"demo={stem}", out)
                        self.assertIn(f"step={n}", out)
                        self.assertIn(f"Raw JSON Report: /tmp/{stem}-step-{n}/report.json", out)
                        self.assertIn(f"Command Log:     /tmp/{stem}-run.log", out)
                        if stem == "m1-demo1" and n == 2:
                            self.assertIn("retained(1): v-e17-v2(cos=0.7800>=0.5)", out)
                            self.assertIn("rejected(1): v-old-1(cos=0.3100<0.5)", out)
                        if stem == "m1-demo2" and n == 2:
                            self.assertIn("@search.score=0.033", out)
                            self.assertIn("@search.rerankerScore=2.81", out)
                        if stem == "m1-demo3" and n == 3:
                            self.assertIn("COLLECT_MORE_EVIDENCE", out)
                            self.assertIn("Token Breakdown", out)
                        if stem == "m2-demo2" and n == 2:
                            self.assertIn("accepted=5 rejected=1", out)
                        if stem == "m3-demo1" and n == 2:
                            self.assertIn("Failure Rows", out)
                        if stem == "m3-demo3" and n == 1:
                            self.assertIn("Selected Max New Tokens", out)
                            self.assertIn("96", out)
                            self.assertIn("Token Breakdown", out)
                        if stem == "m3-demo4" and n == 4:
                            self.assertIn("Rollback Verified", out)
                            self.assertIn("True", out)
        self.assertEqual(total, 34)

    def test_offline_sample_tagging_and_meaningful_hold_output(self):
        with patch.dict(os.environ, {"NO_COLOR": "1"}):
            off = render_summary(
                "AI-300 m1-demo1 · Preflight Check",
                {"mode": "OFFLINE_LOGIC_CHECKS_NOT_AZURE_PROOF", "runtime": "NOT RUN", "is_offline_sample": True},
                demo="m1-demo1",
            )
            self.assertIn("[OFFLINE SAMPLE]", off)
            self.assertIn("OFFLINE_SAMPLE_NOT_AZURE_EXECUTION", off)

            hold_msg = render_hold(
                "m3-demo3",
                "Manual semantic review required in final-test-review.jsonl",
                attempt_dir="/tmp/attempt",
                next_command="./run-live-validation --demo m3-demo3 --resume --confirm-live",
                log_path="/tmp/run.log",
            )
            self.assertIn("HOLD · m3-demo3 · Action Required Before Continuing", hold_msg)
            self.assertIn("final-test-review.jsonl", hold_msg)
            self.assertIn("--resume --confirm-live", hold_msg)

        # Verify offline sample step scripts print [OFFLINE SAMPLE]
        r = subprocess.run(
            ["bash", str(core.REPO_ROOT / "module1/demo1-tune-chunk-sizes-and-cutoffs/steps/03-read-chunk-sweep-recall.sh")],
            capture_output=True,
            text=True,
            timeout=20,
        )
        self.assertEqual(r.returncode, 0)
        self.assertIn("[OFFLINE SAMPLE]", r.stdout)


if __name__ == "__main__":
    unittest.main()
