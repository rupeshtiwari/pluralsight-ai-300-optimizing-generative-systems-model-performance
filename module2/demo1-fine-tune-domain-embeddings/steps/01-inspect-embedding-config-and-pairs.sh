#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT"
python3 - <<'PY'
import json
from pathlib import Path

cfg = json.loads(Path("app/configs/m2-demo1.json").read_text())
assert cfg["seed"] == 17 and cfg["epochs"] == 2 and cfg["margin"] == 0.2
pairs = [json.loads(x) for x in Path("app/data/embedding-pairs.jsonl").read_text().splitlines() if x.strip()]
assert len(pairs) > 0 and all("query" in p and "positive" in p and "negative" in p for p in pairs)
print(f"Step 01 OK: app/configs/m2-demo1.json & {len(pairs)} embedding pairs verified")
PY
