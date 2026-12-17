#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
from pathlib import Path

score_src = Path("app/serving/score.py").read_text()
for sym in ("def init", "def run", "max_new_tokens", "PeftModel"):
    assert sym in score_src, f"missing {sym} in app/serving/score.py"
print("Step 02 OK: app/serving/score.py contract verified")
PY
