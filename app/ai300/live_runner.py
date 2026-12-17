"""Optional per-demo/batch resumable live Azure validation helper (SF-05).

Approved per-demo ./moduleN/demoX-.../scripts/lab-*.sh commands remain primary
for walkthroughs and recordings. This optional helper streams unbuffered output,
stops cleanly at human-review HOLD checkpoints without auto-approving reviews,
persists checkpoint/resume state across incomplete steps, preserves upstream
dependencies between linked demos, and guarantees failure-safe cleanup and
secret-redacted plain-text logs.
"""
from __future__ import annotations

import argparse
import json
import os
import signal
import subprocess
import sys
from pathlib import Path

from .core import ROOT, REPO_ROOT, config_path, git_commit_sha, now, read, redact_secrets, write

ALL_DEMOS = (
    "m1-demo1", "m1-demo2", "m1-demo3",
    "m2-demo1", "m2-demo2", "m2-demo3", "m2-demo4",
    "m3-demo1", "m3-demo2", "m3-demo3", "m3-demo4",
)
DEPENDENT_CHAIN = {"m1-demo3", "m2-demo1", "m2-demo2", "m2-demo3", "m2-demo4", "m3-demo1", "m3-demo2", "m3-demo3"}
MANUAL_REVIEW_HINTS = ("review.jsonl", "manual semantic review required", "manual review is incomplete")


def demo_map() -> dict[str, dict]:
    contract = read(ROOT / "course-contract.json")
    return {d["stem"]: d for d in contract["demos"]}


def checkpoint_path(target: str) -> Path:
    safe = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in target)
    return ROOT / ".state" / f"live-validation-{safe}.json"


def _python_bin() -> str:
    venv_py = REPO_ROOT / ".venv" / "bin" / "python3"
    return str(venv_py) if venv_py.is_file() and os.access(venv_py, os.X_OK) else sys.executable


def _is_manual_review_hold(output_text: str) -> bool:
    low = output_text.lower()
    return "hold" in low and any(marker in low for marker in MANUAL_REVIEW_HINTS)


def _log_line(log_file: Path, text: str) -> None:
    line = f"[{now()}] {redact_secrets(text)}"
    print(line, flush=True)
    log_file.parent.mkdir(parents=True, exist_ok=True)
    with log_file.open("a", encoding="utf-8") as fh:
        fh.write(line + "\n")


def _stream_command(cmd: list[str], *, cwd: Path, log_file: Path) -> tuple[int, str]:
    _log_line(log_file, f"COMMAND: {' '.join(cmd)}")
    env = {**os.environ, "PYTHONUNBUFFERED": "1", "PYTHONPATH": f"{ROOT}{os.pathsep}{os.environ.get('PYTHONPATH', '')}".rstrip(os.pathsep)}
    proc = subprocess.Popen(
        cmd,
        cwd=str(cwd),
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
    )
    captured: list[str] = []
    assert proc.stdout is not None
    for raw_line in proc.stdout:
        clean = redact_secrets(raw_line.rstrip("\n"))
        print(clean, flush=True)
        with log_file.open("a", encoding="utf-8") as fh:
            fh.write(clean + "\n")
        captured.append(clean)
    rc = proc.wait()
    _log_line(log_file, f"EXIT_STATUS: {rc}")
    return rc, "\n".join(captured)


def _safe_cleanup(demo: str, demo_folder: Path, *, log_file: Path) -> None:
    down_script = demo_folder / "scripts" / "lab-down.sh"
    if not down_script.is_file():
        return
    _log_line(log_file, f"FAILURE_SAFE_CLEANUP: running {down_script} to restore/release owned resources safely.")
    _stream_command(["bash", str(down_script)], cwd=REPO_ROOT, log_file=log_file)


def _read_demo_run_folder(demo: str) -> str | None:
    pointer = ROOT / ".state" / f"{demo}.json"
    if not pointer.is_file():
        return None
    try:
        data = read(pointer)
        return data.get("path")
    except Exception:
        return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="./run-live-validation",
        description="Optional resumable live Azure validation helper (primary walkthroughs use per-demo ./moduleN/demoX-.../scripts/lab-*.sh).",
    )
    parser.add_argument("--demo", required=True, help="Target demo (m1-demo1..m3-demo4) or all")
    parser.add_argument("--dry-run", action="store_true", help="Print planned commands without calling Azure")
    parser.add_argument("--confirm-live", action="store_true", help="Explicit opt-in required for billable live Azure calls")
    parser.add_argument("--resume", action="store_true", help="Resume from saved checkpoint without wiping completed steps")
    args = parser.parse_args(argv)

    demos = demo_map()
    if args.demo != "all" and args.demo not in demos:
        print(f"Unknown demo: {args.demo}", file=sys.stderr)
        return 2
    targets = list(ALL_DEMOS) if args.demo == "all" else [args.demo]

    stamp = now().replace(":", "").replace("-", "").split(".")[0] + "Z"
    log_file = ROOT / "runs" / "logs" / f"live-validation-{args.demo}-{stamp}.log"
    py_bin = _python_bin()
    _log_line(
        log_file,
        f"AI-300 Optional Live Validation Helper | demo={args.demo} | git_sha={git_commit_sha()} | dry_run={args.dry_run} | resume={args.resume}",
    )

    if args.dry_run:
        for d in targets:
            meta = demos[d]
            folder = meta["folder"]
            _log_line(log_file, f"[dry-run] Would execute for {d} ({REPO_ROOT / folder}):")
            _log_line(log_file, f"  ./{folder}/scripts/preflight_check.sh --live")
            _log_line(log_file, f"  ./{folder}/scripts/lab-up.sh")
            if d == "m3-demo4":
                _log_line(log_file, f"  {py_bin} -m ai300.cli --demo m3-demo4 prepare-alert")
            for step in meta["steps"]:
                _log_line(log_file, f"  ./{folder}/scripts/lab-step.sh {step['n']}")
            if args.demo == "all" and d in DEPENDENT_CHAIN:
                _log_line(log_file, f"  [dependency-safe retention] defer cleanup for {d} until dependent demos complete")
            else:
                _log_line(log_file, f"  ./{folder}/scripts/lab-down.sh")
        _log_line(log_file, f"DRY_RUN_COMPLETE (no Azure calls executed). Log: {log_file}")
        return 0

    if not args.confirm_live:
        _log_line(log_file, "HOLD: Explicit opt-in required for live billable Azure execution. Rerun with --confirm-live after verifying config.local.json and az login.")
        return 2

    cfg_file = config_path()
    if not cfg_file.is_file():
        _log_line(log_file, "HOLD: config.local.json not found. Run: cp app/config.example.json config.local.json")
        return 2

    ckpt_file = checkpoint_path(args.demo)
    state = {"target": args.demo, "demos": {}, "completed_demos": [], "status": "RUNNING"}
    if args.resume and ckpt_file.is_file():
        state = read(ckpt_file)
        _log_line(log_file, f"RESUMING from checkpoint: {ckpt_file} (completed_demos={state.get('completed_demos', [])})")
    else:
        write(ckpt_file, state)

    def save_ckpt(status: str = "RUNNING"):
        state["status"] = status
        state["updated_at"] = now()
        write(ckpt_file, state)

    active_demo: str | None = None
    active_folder: Path | None = None
    deferred_cleanup: list[tuple[str, Path]] = []

    def handle_signal(signum, frame):
        _log_line(log_file, f"HOLD: Received signal {signum}; executing failure-safe cleanup.")
        if active_demo and active_folder:
            _safe_cleanup(active_demo, active_folder, log_file=log_file)
        save_ckpt("INTERRUPTED")
        raise SystemExit(124)

    old_sigint = signal.getsignal(signal.SIGINT)
    old_sigterm = signal.getsignal(signal.SIGTERM)
    signal.signal(signal.SIGINT, handle_signal)
    signal.signal(signal.SIGTERM, handle_signal)

    try:
        for d in targets:
            if d in state.get("completed_demos", []):
                _log_line(log_file, f"SKIP already completed demo: {d}")
                continue
            meta = demos[d]
            folder = REPO_ROOT / meta["folder"]
            active_demo = d
            active_folder = folder
            d_state = state["demos"].setdefault(d, {"preflight": False, "up": False, "prepare_alert": False, "completed_steps": [], "down": False})

            commands: list[tuple[str, list[str]]] = []
            if not d_state.get("preflight"):
                commands.append(("preflight", ["bash", str(folder / "scripts" / "preflight_check.sh"), "--live"]))
            if not d_state.get("up"):
                commands.append(("up", ["bash", str(folder / "scripts" / "lab-up.sh")]))
            if d == "m3-demo4" and not d_state.get("prepare_alert"):
                commands.append(("prepare_alert", [py_bin, "-m", "ai300.cli", "--demo", "m3-demo4", "prepare-alert"]))
            for step in meta["steps"]:
                n = int(step["n"])
                if n not in d_state.get("completed_steps", []):
                    commands.append((f"step:{n}", ["bash", str(folder / "scripts" / "lab-step.sh"), str(n)]))

            for phase, cmd in commands:
                rc, out = _stream_command(cmd, cwd=REPO_ROOT, log_file=log_file)
                if rc != 0:
                    if _is_manual_review_hold(out):
                        save_ckpt("HOLD_MANUAL_REVIEW")
                        _log_line(
                            log_file,
                            f"HOLD_CHECKPOINT: Manual review required for {d} ({phase}). Complete the named *-review.jsonl file in VS Code (never auto-approved), then resume exact incomplete step with: ./run-live-validation --demo {args.demo} --resume --confirm-live",
                        )
                        return 3
                    save_ckpt("FAILED")
                    _log_line(
                        log_file,
                        f"CORRECTIVE_ACTION: {d} {phase} failed (exit={rc}). Fix the prerequisite and resume with: ./run-live-validation --demo {args.demo} --resume --confirm-live",
                    )
                    if d == "m3-demo4" or not (args.demo == "all" and d in DEPENDENT_CHAIN):
                        _safe_cleanup(d, folder, log_file=log_file)
                    return rc

                if phase == "preflight":
                    d_state["preflight"] = True
                elif phase == "up":
                    d_state["up"] = True
                    d_state["run_path"] = _read_demo_run_folder(d)
                elif phase == "prepare_alert":
                    d_state["prepare_alert"] = True
                elif phase.startswith("step:"):
                    step_num = int(phase.split(":")[1])
                    d_state.setdefault("completed_steps", []).append(step_num)
                save_ckpt("RUNNING")

            if args.demo == "all" and d in DEPENDENT_CHAIN:
                _log_line(log_file, f"DEPENDENCY_RETENTION: preserving {d} resources/state while downstream demos execute.")
                deferred_cleanup.append((d, folder))
            elif not d_state.get("down"):
                rc, _ = _stream_command(["bash", str(folder / "scripts" / "lab-down.sh")], cwd=REPO_ROOT, log_file=log_file)
                if rc != 0:
                    save_ckpt("FAILED")
                    return rc
                d_state["down"] = True

            state.setdefault("completed_demos", []).append(d)
            save_ckpt("RUNNING")

        for dep_demo, dep_folder in reversed(deferred_cleanup):
            dep_state = state["demos"].get(dep_demo, {})
            if not dep_state.get("down"):
                rc, _ = _stream_command(["bash", str(dep_folder / "scripts" / "lab-down.sh")], cwd=REPO_ROOT, log_file=log_file)
                if rc != 0:
                    save_ckpt("FAILED")
                    return rc
                dep_state["down"] = True
                save_ckpt("RUNNING")

        save_ckpt("COMPLETE")
        _log_line(log_file, f"LIVE_VALIDATION_COMPLETE | log={log_file}")
        return 0
    finally:
        signal.signal(signal.SIGINT, old_sigint)
        signal.signal(signal.SIGTERM, old_sigterm)


if __name__ == "__main__":
    raise SystemExit(main())
