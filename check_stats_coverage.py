"""Pre-render gate: every ``{python}`` token in .qmd files must resolve in _load_stats."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT))

import _load_stats  # noqa: E402

TOKEN_RE = re.compile(r"`\{python\}\s+(\w+)`")


def tokens_in_qmd(path: Path) -> set[str]:
    text = path.read_text(encoding="utf-8")
    return set(TOKEN_RE.findall(text))


def main() -> int:
    qmd_files = sorted(ROOT.glob("*.qmd"))
    all_tokens: set[str] = set()
    for qmd in qmd_files:
        all_tokens |= tokens_in_qmd(qmd)

    defined = set(_load_stats.__all__)
    missing = all_tokens - defined

    if missing:
        print("MISSING variables in _load_stats.py:")
        for name in sorted(missing):
            print(f"  {name}")
        return 1

    print(f"OK -- all {len(all_tokens)} inline variables resolve across {len(qmd_files)} chapters.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
