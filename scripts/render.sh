#!/usr/bin/env bash
# Render dissertation PDF. Uses system python3 + Quarto jupyter: python3 kernel.
set -euo pipefail
cd "$(dirname "$0")/.."

echo "==> Copying figures from sibling repos"
./scripts/copy_figures.sh

echo "==> Checking inline stat coverage"
python3 check_stats_coverage.py

echo "==> Rendering Quarto book"
quarto render

echo "==> Done: _book/"
