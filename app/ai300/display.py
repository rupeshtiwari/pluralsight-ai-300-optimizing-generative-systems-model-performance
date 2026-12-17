"""Curated Pluralsight-palette terminal summaries (NO_COLOR-aware)."""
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


def _curated_rows(payload: dict) -> list[tuple[str, str]]:
    rows: list[tuple[str, str]] = []
    priority_keys = (
        ("Mode", "mode"),
        ("Status", "status"),
        ("Runtime", "runtime"),
        ("Decision", "decision"),
        ("Release Decision", "release_decision"),
        ("Rollback Verified", "rollback_verified"),
        ("Selected Variant", "selected_variant"),
        ("Selected Settings", "selected_settings"),
        ("Selected Max Tokens", "selected_max_new_tokens"),
        ("Selected Job", "selected_job"),
        ("Checkpoint Job", "checkpoint_job"),
        ("Model ID", "model_id"),
        ("Model Identity", "model_identity"),
        ("Fixed Generation", "fixed_generation"),
        ("Retrieval Provenance", "retrieval_provenance"),
        ("Assigned Sessions", "assigned_sessions"),
        ("Completed Outcomes", "completed_outcomes"),
        ("Difference (B - A)", "difference_B_minus_A"),
        ("Examples Generated", "examples"),
        ("Accepted / Rejected", None),
        ("Latency Budget (ms)", "latency_budget_ms"),
        ("Traffic", "traffic"),
        ("Exercise State", "exercise"),
        ("Source Files", "source_files"),
        ("Data Splits", "data"),
        ("MLflow Run ID", "mlflow_run_id"),
        ("Next Action", "next_action"),
    )
    for label, key in priority_keys:
        if key is None:
            if "accepted" in payload and "rejected" in payload:
                rows.append((label, f"accepted={payload['accepted']} rejected={payload['rejected']}"))
            continue
        if key in payload and payload[key] is not None:
            val = payload[key]
            if isinstance(val, dict):
                formatted = ", ".join(f"{k}={v}" for k, v in val.items())
            elif isinstance(val, list):
                formatted = ", ".join(str(x) for x in val)
            else:
                formatted = str(val)
            rows.append((label, formatted))

    for mkey in ("variants", "comparison", "semantic_quality_summary", "gate_checks"):
        if isinstance(payload.get(mkey), dict) and payload[mkey]:
            summary_parts = []
            for k, v in payload[mkey].items():
                if isinstance(v, dict):
                    sub = ", ".join(
                        f"{sk}={sv:.4f}" if isinstance(sv, float) else f"{sk}={sv}"
                        for sk, sv in v.items()
                        if sk in ("recall_at_k", "ndcg_at_k", "p95_latency_ms", "manual_correctness", "manual_answer_support", "schema_validity", "boundary_failure")
                    )
                    summary_parts.append(f"{k}({sub or len(v)})")
                else:
                    summary_parts.append(f"{k}={v}")
            rows.append((mkey.replace("_", " ").title(), " | ".join(summary_parts)))

    if isinstance(payload.get("checks"), list) and payload["checks"]:
        rows.append(("Preflight Checks", f"{len(payload['checks'])} observed"))
    return rows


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
    lines: list[str] = [""]
    banner = f"  {title}  "
    lines.append(_style("=" * max(64, len(banner)), PINK, bold=True))
    lines.append(_style(banner, WHITE, bold=True))
    header_parts = []
    if demo or payload.get("demo"):
        header_parts.append(f"demo={demo or payload.get('demo')}")
    if payload.get("step") is not None:
        header_parts.append(f"step={payload.get('step')}")
    if run_id or payload.get("run_id"):
        header_parts.append(f"run_id={run_id or payload.get('run_id')}")
    if source_sha:
        header_parts.append(f"commit={source_sha[:12]}")
    if header_parts:
        lines.append("  " + _style(" | ".join(header_parts), CYAN))
    lines.append(_style("=" * max(64, len(banner)), PINK, bold=True))
    lines.append("")

    for label, value in _curated_rows(payload):
        color = GREEN if value in ("PASS", "ADOPT", "IMPLEMENTED", "True") else (GOLD if "NOT RUN" in value or "HOLD" in value or "COLLECT_MORE_EVIDENCE" in value else WHITE)
        lines.append(f"  {_style(f'{label:<22}', CYAN, bold=True)}  {_style(value, color)}")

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
