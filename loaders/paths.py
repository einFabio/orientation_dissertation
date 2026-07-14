"""Resolve sibling project roots for the three thesis legs.

Default layout (parallel repos under the same parent directory):

    Code/
      orientation_dissertation/   <- this repo
      vwm_vae/
      abstraction_ventral_models/
      cueless_mri/

Override any path with environment variables:
  THESIS_PROJECT1, THESIS_PROJECT2, THESIS_PROJECT3
"""

from __future__ import annotations

import os
from pathlib import Path

DISSERTATION_ROOT = Path(__file__).resolve().parent.parent
CODE_ROOT = DISSERTATION_ROOT.parent


def _resolve(name: str, default: Path) -> Path:
    override = os.environ.get(name)
    if override:
        return Path(override).expanduser().resolve()
    return default.resolve()


PROJECT1 = _resolve("THESIS_PROJECT1", CODE_ROOT / "vwm_vae")
PROJECT2 = _resolve("THESIS_PROJECT2", CODE_ROOT / "abstraction_ventral_models")
PROJECT3 = _resolve("THESIS_PROJECT3", CODE_ROOT / "cueless_mri")

PROJECT_PATHS = {
    "vwm_vae": PROJECT1,
    "abstraction_ventral_models": PROJECT2,
    "cueless_mri": PROJECT3,
}
