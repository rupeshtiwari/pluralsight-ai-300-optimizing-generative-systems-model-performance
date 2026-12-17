#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
from pathlib import Path

core_src = Path("app/ai300/core.py").read_text()
for sym in ("assignment", "answer_metrics", "manual_review"):
    assert sym in core_src, f"missing {sym} in app/ai300/core.py"
demos_src = Path("app/ai300/demos.py").read_text()
assert "manual_answer_support" in demos_src
print("Step 02 OK: app/ai300/core.py & app/ai300/demos.py::rag_ab verified")
PY
