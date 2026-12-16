#!/usr/bin/env bash
# Run from a Linux checkout, without changing system Python or installing OS packages.
set -euo pipefail
cd "$(dirname "$0")/.."
if [[ ! -x .venv/bin/python ]]; then
    python3 -m venv .venv
fi
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/check_cloud.py
