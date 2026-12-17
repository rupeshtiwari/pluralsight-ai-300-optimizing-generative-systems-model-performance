"""Curated Pluralsight-palette terminal summaries (NO_COLOR-aware) across all 34 steps."""
from __future__ import annotations
import os


def _use_color() -> bool:
    return not os.environ.get("NO_COLOR")


def _style(text: str, rgb: tuple[int, int, int], *, bold: bool = False) -> str:
    if not _use_color():
        return text
    r, g, b = rgb
    prefix = "\033[1;" if bold else "\033["
    return f"{prefix}38;2;{r};{g};{b}m{text}\033[0m"


PINK = (255, 22, 117)
CYAN = (0, 163, 255)
GREEN = (2, 224, 136)
GOLD = (255, 201, 66)
MUTED = (161, 161, 170)
WHITE = (248, 250, 252)


def _fmt_num(val, suffix: str = "") -> str:
    if isinstance(val, float):
        return f"{val:.4f}{suffix}"
    return f"{val}{suffix}"


def _extract_token_breakdown(payload: dict) -> dict | None:
    if isinstance(payload.get("token_usage"), dict) and payload["token_usage"]:
        return payload["token_usage"]
    rows = payload.get("rows")
    if isinstance(rows, list):
        p_tok = 0
        c_tok = 0
        found = False
        for row in rows:
            if not isinstance(row, dict):
                continue
            ge = row.get("generation_evidence") or {}
            usage = ge.get("usage") if isinstance(ge, dict) else None
            if isinstance(usage, dict) and (usage.get("prompt_tokens") is not None or usage.get("completion_tokens") is not None):
                p_tok += int(usage.get("prompt_tokens") or 0)
                c_tok += int(usage.get("completion_tokens") or 0)
                found = True
            elif row.get("output_tokens") is not None:
                c_tok += int(row["output_tokens"])
                found = True
        if found:
            return {
                "prompt_tokens": p_tok if p_tok else None,
                "completion_tokens": c_tok,
                "total_tokens": (p_tok + c_tok) if p_tok else c_tok,
            }
    return None


def _is_offline_sample(payload: dict, title: str) -> bool:
    if payload.get("is_offline_sample") is True:
        return True
    if "OFFLINE SAMPLE" in title.upper():
        return True
    if payload.get("mode") == "OFFLINE_LOGIC_CHECKS_NOT_AZURE_PROOF":
        return True
    return False


def _format_kv(d: dict) -> str:
    return ", ".join(f"{k}={v}" for k, v in d.items())


def _format_metric_block(m: dict) -> str:
    keys = (
        ("recall@k", "recall_at_k", ""),
        ("ndcg@k", "ndcg_at_k", ""),
        ("boundary_fail", "boundary_failure", ""),
        ("p95", "p95_latency_ms", " ms"),
        ("correct", "manual_correctness", ""),
        ("support", "manual_answer_support", ""),
        ("schema", "schema_validity", ""),
        ("val_loss", "validation_loss", ""),
        ("elapsed", "elapsed_seconds", "s"),
    )
    parts = []
    for short, k, unit in keys:
        if k in m and m[k] is not None:
            parts.append(f"{short}={_fmt_num(m[k], unit)}")
    if not parts:
        return _format_kv({k: v for k, v in list(m.items())[:5] if not isinstance(v, (dict, list))})
    return ", ".join(parts)


def _step_projection_lines(demo: str | None, step: int | None, payload: dict) -> list[str]:
    out: list[str] = []

    def add(label: str, value: str, color=WHITE):
        out.append(f"  {_style(f'{label:<26}', CYAN, bold=True)}  {_style(value, color)}")

    # Common top identity/decision scalars when present
    if payload.get("indexed_chunks") is not None:
        add("Indexed Chunks", f"{payload['indexed_chunks']} chunks")
    if payload.get("decision") is not None:
        dval = str(payload["decision"])
        dcol = GREEN if dval in ("ADOPT", "PASS") else (GOLD if dval in ("COLLECT_MORE_EVIDENCE", "RETAIN_BASELINE", "REJECT", "STOP_PROMOTION", "ELIGIBLE_PENDING_ROLLBACK") else WHITE)
        add("Decision", dval, dcol)
    if payload.get("release_decision") is not None:
        rval = str(payload["release_decision"])
        add("Release Decision", rval, GREEN if rval == "PASS" else GOLD)
    if payload.get("rollback_verified") is not None:
        add("Rollback Verified", str(payload["rollback_verified"]), GREEN if payload["rollback_verified"] else GOLD)
    if payload.get("status") is not None:
        add("Status", str(payload["status"]))
    if payload.get("runtime") is not None:
        add("Runtime", str(payload["runtime"]), GOLD if "NOT RUN" in str(payload["runtime"]) else WHITE)
    if payload.get("mode") is not None:
        add("Mode", str(payload["mode"]))

    # Retrieval / variant metrics table (M1-D1, M1-D2, M1-D3, M2-D1)
    for map_key, title in (("variants", "Variants"), ("comparison", "Comparison"), ("arm_summary", "A/B Arm Summary"), ("baseline", "Baseline Variants"), ("tuned", "Tuned Variants")):
        block = payload.get(map_key)
        if isinstance(block, dict):
            nested = block.get("variants") if isinstance(block.get("variants"), dict) else block
            if isinstance(nested, dict) and nested:
                parts = []
                for name, metrics in nested.items():
                    if isinstance(metrics, dict):
                        parts.append(f"{name}({_format_metric_block(metrics)})")
                    else:
                        parts.append(f"{name}={metrics}")
                add(title, " | ".join(parts))

    # M1-D1 Step 2: Explicit retained vs rejected chunk examples with cosine_similarity vs cutoff
    if demo == "m1-demo1" and step == 2 or (isinstance(payload.get("rows"), list) and any(isinstance(r, dict) and ("retained" in r or "rejected" in r) for r in payload["rows"])):
        for r in (payload.get("rows") or [])[:4]:
            if not isinstance(r, dict):
                continue
            rset = r.get("settings") or {}
            cutoff = rset.get("cutoff")
            kept = r.get("retained") or []
            rej = r.get("rejected") or []
            kept_ex = ", ".join(
                f"{k.get('source_id')}(cos={_fmt_num(k.get('cosine_similarity'))}>={cutoff})"
                for k in kept[:2] if isinstance(k, dict)
            ) or "none"
            rej_ex = ", ".join(
                f"{j.get('source_id')}(cos={_fmt_num(j.get('cosine_similarity'))}<{cutoff})"
                for j in rej[:2] if isinstance(j, dict)
            ) or "none"
            add(f"Cutoff [{r.get('variant', rset.get('depth', ''))}]", f"settings={_format_kv(rset)} | retained({len(kept)}): {kept_ex} | rejected({len(rej)}): {rej_ex}")

    # Direct top-level retained/rejected lists (for standalone fixtures)
    if isinstance(payload.get("retained"), list) and isinstance(payload.get("rejected"), list):
        kept_ex = ", ".join(f"{k.get('source_id')}(cos={_fmt_num(k.get('cosine_similarity'))})" for k in payload["retained"][:2] if isinstance(k, dict)) or "none"
        rej_ex = ", ".join(f"{j.get('source_id')}(cos={_fmt_num(j.get('cosine_similarity'))})" for j in payload["rejected"][:2] if isinstance(j, dict)) or "none"
        add("Retained vs Rejected", f"retained({len(payload['retained'])}): {kept_ex} | rejected({len(payload['rejected'])}): {rej_ex}")

    # M1-D2 score inspection (@search.score, @search.rerankerScore)
    if demo == "m1-demo2" or payload.get("score_types") or payload.get("query_type_regressions") is not None:
        if payload.get("score_types"):
            add("Score Types", _format_kv(payload["score_types"]))
        sample_src = payload.get("example_rows") or payload.get("rows") or []
        scored_samples = []
        for r in sample_src[:3]:
            if not isinstance(r, dict):
                continue
            rset = r.get("settings") or {}
            docs = r.get("retained") or [r]
            first_doc = docs[0] if docs and isinstance(docs[0], dict) else {}
            sc = first_doc.get("@search.score", r.get("@search.score"))
            rr = first_doc.get("@search.rerankerScore", r.get("@search.rerankerScore"))
            scored_samples.append(f"{r.get('variant', rset.get('mode', 'row'))}: @search.score={sc}, @search.rerankerScore={rr}")
        if scored_samples:
            add("Search & Reranker Scores", " | ".join(scored_samples))
        if payload.get("query_type_regressions") is not None:
            regs = payload["query_type_regressions"] or []
            reg_str = ", ".join(f"{x.get('variant')}/{x.get('query_type')}:{x.get('regressed_metrics')}" for x in regs[:3] if isinstance(x, dict)) or "none"
            add("Query-Type Regressions", f"{len(regs)} ({reg_str})", GOLD if regs else GREEN)

    # Selection & latency budget
    if payload.get("selected_variant") is not None:
        add("Selected Variant", str(payload["selected_variant"]))
    if isinstance(payload.get("selected_settings"), dict):
        add("Selected Settings", _format_kv(payload["selected_settings"]))
    if payload.get("latency_budget_ms") is not None:
        add("Latency Budget (ms)", f"<= {payload['latency_budget_ms']} ms")
    if payload.get("selection_rule"):
        add("Selection Rule", str(payload["selection_rule"]))

    # M1-D3 A/B contract & provenance
    if isinstance(payload.get("fixed_generation"), dict):
        add("Fixed Generation", _format_kv(payload["fixed_generation"]))
    if payload.get("primary_metric"):
        add("Primary Metric", str(payload["primary_metric"]))
    if payload.get("stop_rule"):
        add("Stop Rule", str(payload["stop_rule"]))
    if payload.get("assigned_sessions") is not None:
        add("A/B Sessions", f"assigned={payload.get('assigned_sessions')} completed={payload.get('completed_outcomes')} failed={payload.get('failed_outcomes', 0)}")
    if payload.get("difference_B_minus_A") is not None:
        add("Difference (B - A)", _fmt_num(payload["difference_B_minus_A"]))
    if payload.get("uncertainty"):
        add("Uncertainty Note", str(payload["uncertainty"]))
    if payload.get("regressions") is not None and payload.get("regression_observed") is not None:
        add("Regressions", f"observed={payload['regression_observed']} count={len(payload['regressions'])}")

    # Retrieval provenance & receipt
    if payload.get("retrieval_provenance"):
        add("Retrieval Provenance", str(payload["retrieval_provenance"]), GREEN if payload["retrieval_provenance"] == "VERIFIED_RETRIEVAL_RECEIPT" else GOLD)
    if isinstance(payload.get("retrieval_decision_receipt"), dict):
        rec = payload["retrieval_decision_receipt"]
        add("Decision Receipt", f"decision={rec.get('decision')} field={rec.get('settings', {}).get('field')} sha={str(rec.get('evidence_sha256', ''))[:16]}...")

    # M2-D1 embedding & M2-D3/M2-D4/M3-D1 jobs
    if payload.get("job_name"):
        add("Azure ML Job", f"{payload['job_name']} (id={payload.get('job_id', 'N/A')})")
    if payload.get("environment_id"):
        add("Environment ID", str(payload["environment_id"]))
    if payload.get("studio_url"):
        add("Studio URL", str(payload["studio_url"]))
    if payload.get("checkpoint_job"):
        add("Checkpoint Job", str(payload["checkpoint_job"]))
    if payload.get("query_and_document_encoder_identical") is not None:
        add("Encoder Parity", str(payload["query_and_document_encoder_identical"]))
    if payload.get("result_sha256"):
        add("Result SHA-256", str(payload["result_sha256"])[:24] + "...")
    if payload.get("output_path"):
        add("Output Path", str(payload["output_path"]))

    # M2-D2 synthetic data
    if payload.get("examples") is not None:
        add("Examples Generated", str(payload["examples"]))
    if "accepted" in payload and "rejected" in payload:
        add("Accepted / Rejected", f"accepted={payload['accepted']} rejected={payload['rejected']}")
    if payload.get("data_path"):
        add("Reviewed Data Path", str(payload["data_path"]))
    if isinstance(payload.get("data_assets"), dict):
        add("Data Assets", f"{len(payload['data_assets'])} registered ({', '.join(list(payload['data_assets'].keys())[:4])})")
    if payload.get("version"):
        add("Asset Version", str(payload["version"]))
    if payload.get("final_test_separate") is not None:
        add("Final Test Separate", str(payload["final_test_separate"]), GREEN)

    # M2-D3 LoRA training & history
    if isinstance(payload.get("configuration"), dict):
        cfg = payload["configuration"]
        add("Training Config", f"rank={cfg.get('rank')} lr={cfg.get('learning_rate')} batch_size={cfg.get('batch_size')} epochs={cfg.get('epochs')}")
    if payload.get("response_only_loss"):
        add("Response-Only Loss", str(payload["response_only_loss"]))
    if isinstance(payload.get("history"), list) and payload["history"]:
        hist_str = " | ".join(f"ep{h.get('epoch', i+1)}(train={_fmt_num(h.get('training_loss'))}, val={_fmt_num(h.get('validation_loss'))})" for i, h in enumerate(payload["history"][:4]) if isinstance(h, dict))
        add("Loss History", hist_str)
    if payload.get("divergence_observed") is not None:
        add("Divergence Observed", str(payload["divergence_observed"]), GOLD if payload["divergence_observed"] else GREEN)
    if payload.get("selected_epoch") is not None:
        add("Selected Epoch", str(payload["selected_epoch"]))

    # M2-D4 rank comparison
    if isinstance(payload.get("first"), dict) and isinstance(payload.get("second"), dict):
        r1 = payload["first"].get("result", {})
        r2 = payload["second"].get("result", {})
        add("Rank Comparison", f"first(val_loss={_fmt_num(r1.get('validation_loss'))}, s={r1.get('elapsed_seconds')}) vs second(val_loss={_fmt_num(r2.get('validation_loss'))}, s={r2.get('elapsed_seconds')})")
    if isinstance(payload.get("controlled_factors"), list):
        add("Controlled Factors", f"{len(payload['controlled_factors'])} fixed ({', '.join(payload['controlled_factors'][:4])}...)")
    if isinstance(payload.get("candidate_versions"), list):
        add("Candidate Versions", " | ".join(f"{c.get('job')}(val_loss={_fmt_num(c.get('validation_loss'))}, s={c.get('elapsed_seconds')})" for c in payload["candidate_versions"]))
    if payload.get("selected_job"):
        add("Selected Job", str(payload["selected_job"]))

    # M3-D1 base vs candidate & failure rows & gate checks
    if isinstance(payload.get("failure_rows"), dict):
        counts = ", ".join(f"{k}={len(v)}" for k, v in payload["failure_rows"].items() if isinstance(v, list))
        sample_fail = ""
        for vname, frows in payload["failure_rows"].items():
            if frows and isinstance(frows[0], dict):
                sample_fail = f" | sample {vname}: {frows[0].get('query_id')}"
                break
        add("Failure Rows", f"{counts}{sample_fail}")
    if isinstance(payload.get("base"), dict) and isinstance(payload.get("candidate"), dict):
        bsum = payload["base"].get("summary", payload["base"])
        csum = payload["candidate"].get("summary", payload["candidate"])
        add("Base vs Candidate", f"base({_format_metric_block(bsum)}) vs candidate({_format_metric_block(csum)})")
    if isinstance(payload.get("adapted"), dict):
        asum = payload["adapted"].get("summary", payload["adapted"])
        add("Adapted Validation", _format_metric_block(asum))
    if payload.get("evaluation_job"):
        add("Evaluation Job", f"{payload['evaluation_job']} (val_hash={str(payload.get('validation_hash', ''))[:12]}...)")

    # M3-D2 deployment & smoke
    if payload.get("model_id"):
        add("Model ID", str(payload["model_id"]))
    if isinstance(payload.get("model_identity"), dict):
        mi = payload["model_identity"]
        add("Model Identity", f"{mi.get('model_name', '')}:{mi.get('model_version', '')} train={mi.get('training_job', '')}")
    if isinstance(payload.get("bundle_hashes"), dict):
        add("Bundle Hashes", f"{len(payload['bundle_hashes'])} verified files")
    if payload.get("candidate_deployment"):
        add("Candidate Deployment", str(payload["candidate_deployment"]))
    if payload.get("provisioning_state"):
        add("Provisioning State", str(payload["provisioning_state"]), GREEN if payload["provisioning_state"] == "Succeeded" else GOLD)
    if payload.get("traffic_before") is not None:
        add("Traffic Before", _format_kv(payload["traffic_before"]) if isinstance(payload["traffic_before"], dict) else str(payload["traffic_before"]))
    if payload.get("traffic") is not None:
        add("Traffic Split", _format_kv(payload["traffic"]) if isinstance(payload["traffic"], dict) else str(payload["traffic"]))
    if payload.get("scoring_sha256"):
        add("Scoring SHA-256", str(payload["scoring_sha256"])[:24] + "...")
    if isinstance(payload.get("smoke_response"), dict) and isinstance(payload.get("baseline_response"), dict):
        add("Smoke vs Baseline", f"candidate={payload['smoke_response'].get('deployment')} ({payload.get('latency_ms', 0):.1f} ms) | baseline={payload['baseline_response'].get('deployment')}")

    # M3-D3 benchmarks, frozen release, final test
    if isinstance(payload.get("benchmarks"), dict):
        bparts = []
        for lim, b in payload["benchmarks"].items():
            if isinstance(b, dict):
                bparts.append(f"max_new_tokens={lim}: {_format_metric_block(b.get('summary', {}))}, rows={len(b.get('rows', []))}")
        if bparts:
            add("Endpoint Benchmarks", " | ".join(bparts))
    if payload.get("selected_max_new_tokens") is not None:
        add("Selected Max New Tokens", str(payload["selected_max_new_tokens"]), GREEN)
    if isinstance(payload.get("frozen_release"), dict):
        fr = payload["frozen_release"]
        add("Frozen Release", f"max_new_tokens={fr.get('max_new_tokens')} timeout={fr.get('request_timeout_ms')} ms sha={str(payload.get('frozen_release_sha256', ''))[:16]}...")
    if isinstance(payload.get("final_test"), dict):
        ft = payload["final_test"]
        bc = ft.get("baseline_comparison") or {}
        add("Final Test Scope", f"candidate_rows={len(ft.get('rows', []))} | baseline_rows={len(bc.get('rows', []))}")
    if isinstance(payload.get("semantic_quality_summary"), dict):
        add("Semantic Quality", _format_metric_block(payload["semantic_quality_summary"]))
    if payload.get("utilization_evidence") is not None:
        ue = payload["utilization_evidence"]
        cnt = len(ue) if isinstance(ue, dict) else 1
        add("Utilization Evidence", f"{cnt} Azure Monitor window(s) verified (CPU/Mem <= 90%)")

    # M3-D4 canary & rollback
    if isinstance(payload.get("sample_counts"), dict):
        add("Canary Sample Counts", " | ".join(f"{dep}:{_format_kv(c)}" for dep, c in payload["sample_counts"].items() if isinstance(c, dict)))
    if payload.get("alert_id"):
        add("Monitor Alert ID", f"{payload['alert_id']} (telemetry={payload.get('telemetry_status', 'N/A')})")
    if payload.get("failed_gates") is not None:
        fg = payload["failed_gates"] or []
        add("Failed Gates", f"{len(fg)} ({', '.join(fg) if fg else 'none'})", GOLD if fg else GREEN)
    if isinstance(payload.get("gate_checks"), dict) and payload["gate_checks"]:
        passed = sum(1 for v in payload["gate_checks"].values() if v)
        failed = [k for k, v in payload["gate_checks"].items() if not v]
        add("Gate Checks", f"{passed}/{len(payload['gate_checks'])} passed" + (f" | FAILED: {', '.join(failed[:4])}" if failed else ""), GREEN if not failed else GOLD)
    if isinstance(payload.get("routed_responses"), dict):
        rr = payload["routed_responses"]
        ids = payload.get("routed_model_identities") or []
        add("Routed Recovery", f"responses={len(rr.get('rows', []))} unique_identities={len({str(x) for x in ids})}")
    if payload.get("recovery_metrics") is not None or payload.get("metric_snapshot") is not None:
        snap = payload.get("recovery_metrics") or payload.get("metric_snapshot") or {}
        add("Azure Monitor Snapshot", f"window={snap.get('window_start', '?')}..{snap.get('window_end', '?')} scopes={len(snap.get('snapshots', []))}")

    # Manual review, MLflow, next_action, raw counts
    if payload.get("manual_review_path"):
        add("Manual Review Action", f"REQUIRED: fill {payload['manual_review_path']} before next step", GOLD)
    elif isinstance(payload.get("manual_semantic_review"), dict):
        msr = payload["manual_semantic_review"]
        msum = msr.get("summary") or {}
        if msum:
            add("Manual Semantic Review", _format_metric_block(msum))
    if payload.get("mlflow_run_id"):
        add("MLflow Run ID", str(payload["mlflow_run_id"]))
    if payload.get("next_action"):
        add("Next Action", str(payload["next_action"]))
    if isinstance(payload.get("checks"), list) and payload["checks"]:
        add("Preflight Checks", f"{len(payload['checks'])} observed")
    if isinstance(payload.get("cleanup_actions"), list):
        add("Cleanup Actions", f"{len(payload['cleanup_actions'])} action(s); {payload.get('retained', '')[:80]}")

    return out


def render_summary(
    title: str,
    payload: dict,
    *,
    demo: str | None = None,
    run_id: str | None = None,
    source_sha: str | None = None,
    report_path: str | None = None,
    log_path: str | None = None,
) -> str:
    offline_tag = "[OFFLINE SAMPLE] " if _is_offline_sample(payload, title) and not title.startswith("[OFFLINE SAMPLE]") else ""
    display_title = f"{offline_tag}{title}"
    lines: list[str] = [""]
    banner = f"  {display_title}  "
    lines.append(_style("=" * max(68, len(banner)), PINK, bold=True))
    lines.append(_style(banner, WHITE, bold=True))
    header_parts = []
    eff_demo = demo or payload.get("demo")
    eff_step = payload.get("step")
    if eff_demo:
        header_parts.append(f"demo={eff_demo}")
    if eff_step is not None:
        header_parts.append(f"step={eff_step}")
    if run_id or payload.get("run_id"):
        header_parts.append(f"run_id={run_id or payload.get('run_id')}")
    if source_sha:
        header_parts.append(f"commit={source_sha[:12]}")
    if offline_tag:
        header_parts.append("source=OFFLINE_SAMPLE_NOT_AZURE_EXECUTION")
    if header_parts:
        lines.append("  " + _style(" | ".join(header_parts), CYAN))
    lines.append(_style("=" * max(68, len(banner)), PINK, bold=True))
    lines.append("")

    lines.extend(_step_projection_lines(eff_demo, eff_step, payload))

    tokens = _extract_token_breakdown(payload)
    if tokens:
        lines.append("")
        lines.append(f"  {_style('Token Breakdown', GOLD, bold=True)}")
        lines.append(
            f"    prompt_tokens={tokens.get('prompt_tokens', 'N/A')}  "
            f"completion_tokens={tokens.get('completion_tokens', 'N/A')}  "
            f"total_tokens={tokens.get('total_tokens', 'N/A')}"
        )

    if report_path or log_path or payload.get("evidence_path"):
        lines.append("")
        if report_path:
            lines.append(f"  {_style('Raw JSON Report:', MUTED)} {report_path}")
        elif payload.get("evidence_path"):
            lines.append(f"  {_style('Evidence Path:', MUTED)}   {payload['evidence_path']}")
        if log_path:
            lines.append(f"  {_style('Command Log:', MUTED)}     {log_path}")

    lines.append("")
    return "\n".join(lines)


def render_hold(
    demo: str,
    message: str,
    *,
    attempt_dir: str | None = None,
    next_command: str | None = None,
    log_path: str | None = None,
) -> str:
    lines: list[str] = [""]
    banner = f"  HOLD · {demo} · Action Required Before Continuing  "
    lines.append(_style("=" * max(68, len(banner)), GOLD, bold=True))
    lines.append(_style(banner, GOLD, bold=True))
    lines.append(_style("=" * max(68, len(banner)), GOLD, bold=True))
    lines.append(f"  {_style('Reason:', CYAN, bold=True)}      {message}")
    if attempt_dir:
        lines.append(f"  {_style('Attempt Dir:', CYAN, bold=True)} {attempt_dir}")
    if next_command:
        lines.append(f"  {_style('Resume Cmd:', GREEN, bold=True)}  {next_command}")
    if log_path:
        lines.append(f"  {_style('Command Log:', MUTED)} {log_path}")
    lines.append("")
    return "\n".join(lines)
