"""Pre-render gate: every ``{python}`` token in .qmd files must resolve in _load_stats."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT))

import _load_stats  # noqa: E402

TOKEN_RE = re.compile(r"`\{python\}\s+(\w+)`|\{python\}\s+(\w+)")


def tokens_in_qmd(path: Path) -> set[str]:
    text = path.read_text(encoding="utf-8")
    found: set[str] = set()
    for m in TOKEN_RE.finditer(text):
        found.add(m.group(1) or m.group(2))
    return found


def main() -> int:
    qmd_files = sorted(ROOT.glob("*.qmd"))
    all_tokens: set[str] = set()
    for qmd in qmd_files:
        all_tokens |= tokens_in_qmd(qmd)

    defined = set(dir(_load_stats))
    missing = {t for t in all_tokens if t not in defined and not t.startswith("_")}

    if missing:
        print("MISSING variables in _load_stats.py:")
        for name in sorted(missing):
            print(f"  {name}")
        return 1

    print(f"OK -- all {len(all_tokens)} inline variables resolve across {len(qmd_files)} chapters.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
