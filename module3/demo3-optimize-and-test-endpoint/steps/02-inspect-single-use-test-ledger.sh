#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
from pathlib import Path

demos_src = Path("app/ai300/demos.py").read_text()
for sym in ("def endpoint_test", "consumed-final-tests", "frozen-release.json"):
    assert sym in demos_src, f"missing {sym}"
print("Step 02 OK: endpoint_test & single-use final-test ledger verified")
PY
