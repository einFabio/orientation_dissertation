#!/usr/bin/env bash
# Copy publication figures from sibling repos into figures/ch*/.
# Requires THESIS_PROJECT1/2/3 or default parallel layout under Code/.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CODE_ROOT="$(cd "$ROOT/.." && pwd)"

PROJECT1="${THESIS_PROJECT1:-$CODE_ROOT/vwm_vae}"
PROJECT2="${THESIS_PROJECT2:-$CODE_ROOT/abstraction_ventral_models}"
PROJECT3="${THESIS_PROJECT3:-$CODE_ROOT/cueless_mri}"

mkdir -p "$ROOT/figures/ch1" "$ROOT/figures/ch2" "$ROOT/figures/ch3"

copy_one() {
  local src="$1"
  local dst="$2"
  if [[ ! -f "$src" ]]; then
    echo "WARN: missing $src" >&2
    return 1
  fi
  cp "$src" "$dst"
  echo "  $dst"
}

echo "Chapter 1 (vwm_vae)"
copy_one "$PROJECT1/outputs/phase2/20260702_vwmvae_phase2-rsa_v01.png" "$ROOT/figures/ch1/phase2-rsa.png"
copy_one "$PROJECT1/outputs/phase3/20260706_vwmvae_phase3-rsa_v01.png" "$ROOT/figures/ch1/phase3-rsa.png"

echo "Chapter 2 (abstraction_ventral_models)"
copy_one "$PROJECT2/manuscript/figures/fig2.png" "$ROOT/figures/ch2/fig2.png"
copy_one "$PROJECT2/manuscript/figures/fig3.png" "$ROOT/figures/ch2/fig3.png"

echo "Chapter 3 (cueless_mri)"
if [[ -d "$PROJECT3/presentations" ]]; then
  shopt -s nullglob
  ch3_figs=("$PROJECT3/presentations"/*.png "$PROJECT3/outputs"/*.png)
  if ((${#ch3_figs[@]})); then
    for f in "${ch3_figs[@]}"; do
      copy_one "$f" "$ROOT/figures/ch3/$(basename "$f")" || true
    done
  else
    echo "  (no PNGs found yet — chapter 3 figures pending)"
  fi
else
  echo "  (cueless_mri figures pending)"
fi

echo "Done."
