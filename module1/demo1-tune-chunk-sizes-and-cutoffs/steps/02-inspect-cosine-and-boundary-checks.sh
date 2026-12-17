#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
from pathlib import Path

core_src = Path("app/ai300/core.py").read_text()
for sym in ("cosine_from_score", "boundary_failure"):
    assert sym in core_src, f"missing {sym} in app/ai300/core.py"
demos_src = Path("app/ai300/demos.py").read_text()
for sym in ("retrieval_chunks", "cutoff", "latency_budget_ms"):
    assert sym in demos_src, f"missing {sym} in app/ai300/demos.py"
print("Step 02 OK: app/ai300/core.py & app/ai300/demos.py verified")
PY
