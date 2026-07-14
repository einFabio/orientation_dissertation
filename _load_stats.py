"""
Aggregate statistics for inline ``{python}`` tokens in the dissertation.

Chapter 1 (vwm_vae) and Chapter 2 (abstraction_ventral_models) load from sibling
repos on disk. Chapter 3 is stubbed until cueless_mri exports JSON summaries.
"""

from loaders.chapter1 import *  # noqa: F403
from loaders.chapter2 import *  # noqa: F403
from loaders.chapter3 import *  # noqa: F403
