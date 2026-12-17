#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd() / "app"))
from ai300.core import validate_splits

cfg = json.loads(Path("app/configs/m2-demo2.json").read_text())
assert cfg["manual_review_required"] is True
splits = validate_splits()
assert splits["sources"] == 15 and splits["queries"] == 30
print("Step 01 OK: split isolation verified:", json.dumps(splits))
PY
