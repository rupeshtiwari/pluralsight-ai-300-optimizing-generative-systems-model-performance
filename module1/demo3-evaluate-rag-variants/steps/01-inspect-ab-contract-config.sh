#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
import json
from pathlib import Path

cfg = json.loads(Path("app/configs/m1-demo3.json").read_text())
assert cfg["sessions"] == 24
assert cfg["primary_metric"] == "manual_answer_support"
assert cfg["stop_rule"] == "fixed_sessions_no_early_efficacy"
demos_src = Path("app/ai300/demos.py").read_text()
assert "ab_experiment_contract" in demos_src and "rag_ab" in demos_src
print("Step 01 OK: app/configs/m1-demo3.json & ab_experiment_contract verified")
PY
