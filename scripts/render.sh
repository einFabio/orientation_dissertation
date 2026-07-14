#!/usr/bin/env bash
# Render the dissertation PDF after refreshing stats coverage.
set -euo pipefail
cd "$(dirname "$0")/.."

echo "==> Checking inline stat coverage"
python check_stats_coverage.py

echo "==> Rendering Quarto book"
quarto render

echo "==> Done: _book/"
