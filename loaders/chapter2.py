"""Chapter 2 stats: feedforward vision models (abstraction_ventral_models).

Reads Project 2 JSON summaries directly so the dissertation does not depend on
the sibling manuscript module staying in sync.
"""

from __future__ import annotations

import json

from loaders._fmt import fmt_p_bare, fmt_rho, require_file
from loaders._p2schema import collect_contextual_pfwer
from loaders.paths import PROJECT2

RESULTS_DIR = PROJECT2 / "output" / "results_summaries"
FIG2 = RESULTS_DIR / "figure_2_results.json"
FIG3 = RESULTS_DIR / "figure_3_results.json"
FIG4 = RESULTS_DIR / "figure_4_results.json"

ch2_repo_name = "abstraction_ventral_models"
ch2_fig2_json_relpath = "output/results_summaries/figure_2_results.json"
ch2_fig3_json_relpath = "output/results_summaries/figure_3_results.json"
ch2_fig4_json_relpath = "output/results_summaries/figure_4_results.json"

N_MODELS = 13
N_CNNS = 7
N_VITS = 6
N_OBJECTS = 144
N_ORIENTATIONS = 16

ch2_N_MODELS = N_MODELS
ch2_N_CNNS = N_CNNS
ch2_N_VITS = N_VITS
ch2_N_OBJECTS = N_OBJECTS
ch2_N_ORIENTATIONS = N_ORIENTATIONS


def _load(path):
    return json.loads(require_file(path, f"Run Project 2 analysis; expected under {PROJECT2}/output/").read_text())


fig2 = _load(FIG2)
fig3 = _load(FIG3)
fig4 = _load(FIG4)

_f2_within = fig2["rdm_results"]
_f3_between = fig3["rdm_results"]

_cnn_180w_rho = _f2_within["180_pure"]["cnn"]["subgroup_median_rho_per_bin"]
_cnn_180w_pfwer = _f2_within["180_pure"]["cnn"]["p_fwer_per_bin"]
ch2_cnn_180w_rho_range = f"{min(_cnn_180w_rho):.2f}\u2013{max(_cnn_180w_rho):.2f}"
ch2_cnn_180w_all_p001 = all(p < 0.001 for p in _cnn_180w_pfwer)
ch2_cnn_180w_pfwer_max = float(max(_cnn_180w_pfwer))
ch2_cnn_180w_pfwer_max_fmt = fmt_p_bare(ch2_cnn_180w_pfwer_max)

_cnn_180b_aligned_rho = _f3_between["180_pure"]["cnn"]["subgroup_median_rho_per_bin"]
ch2_cnn_180b_aligned_rho_range = (
    f"{min(_cnn_180b_aligned_rho):.2f}\u2013{max(_cnn_180b_aligned_rho):.2f}"
)

_vit_180b_aligned_rho = _f3_between["180_pure"]["vit"]["subgroup_median_rho_per_bin"]
ch2_vit_180b_aligned_rho_range = (
    f"{min(_vit_180b_aligned_rho):.2f}\u2013{max(_vit_180b_aligned_rho):.2f}"
)

_cnn_360w_rho = _f2_within["360_pure"]["cnn"]["subgroup_median_rho_per_bin"]
ch2_cnn_360w_rho_bin3 = fmt_rho(_cnn_360w_rho[3])

_bias_pfwer = collect_contextual_pfwer(fig4["contextual_inference"])
if not _bias_pfwer:
    raise ValueError(f"No contextual_inference p_fwer values in {FIG4}")

ch2_bias_contextual_pfwer_min = min(_bias_pfwer)
ch2_bias_contextual_pfwer_min_fmt = fmt_p_bare(ch2_bias_contextual_pfwer_min)
ch2_bias_contextual_all_pfwer_gt_052 = all(p > 0.52 for p in _bias_pfwer)

__all__ = [
    "ch2_repo_name",
    "ch2_fig2_json_relpath",
    "ch2_fig3_json_relpath",
    "ch2_fig4_json_relpath",
    "ch2_N_MODELS",
    "ch2_N_CNNS",
    "ch2_N_VITS",
    "ch2_N_OBJECTS",
    "ch2_N_ORIENTATIONS",
    "ch2_cnn_180w_rho_range",
    "ch2_cnn_180w_all_p001",
    "ch2_cnn_180w_pfwer_max",
    "ch2_cnn_180w_pfwer_max_fmt",
    "ch2_cnn_180b_aligned_rho_range",
    "ch2_vit_180b_aligned_rho_range",
    "ch2_cnn_360w_rho_bin3",
    "ch2_bias_contextual_pfwer_min",
    "ch2_bias_contextual_pfwer_min_fmt",
    "ch2_bias_contextual_all_pfwer_gt_052",
]
