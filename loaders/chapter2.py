"""Chapter 2 stats: feedforward vision models (abstraction_ventral_models).

Reads Project 2 JSON summaries directly so the dissertation does not depend on
the sibling manuscript module staying in sync.
"""

from __future__ import annotations

import json

from loaders._fmt import fmt_p_bare, fmt_rho, require_file
from loaders.paths import PROJECT2

RESULTS_DIR = PROJECT2 / "output" / "results_summaries"
FIG2 = RESULTS_DIR / "figure_2_results.json"
FIG3 = RESULTS_DIR / "figure_3_results.json"
FIG4 = RESULTS_DIR / "figure_4_results.json"

PATH_CH2_FIG2_JSON = str(FIG2)
PATH_CH2_FIG3_JSON = str(FIG3)
PATH_CH2_FIG4_JSON = str(FIG4)
ch2_project_root = str(PROJECT2)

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
ch2_cnn_180w_rho_range = f"{min(_cnn_180w_rho):.2f}\u2013{max(_cnn_180w_rho):.2f}"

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

_f4_ctx = fig4["contextual_inference"]
_bias_pfwer: list[float] = []
for _ctx in _f4_ctx.values():
    if not isinstance(_ctx, dict):
        continue
    for _fam in ("cnn", "vit"):
        if _fam not in _ctx:
            continue
        for _bn in ("bin_0", "bin_3"):
            _cell = _ctx[_fam].get(_bn)
            if isinstance(_cell, dict) and "p_fwer" in _cell:
                _bias_pfwer.append(float(_cell["p_fwer"]))
    _blk = _ctx.get("cnn_vs_vit_blocked")
    if isinstance(_blk, dict):
        for _bn in ("bin_0", "bin_3"):
            _bcell = _blk.get(_bn)
            if isinstance(_bcell, dict) and "p_fwer" in _bcell:
                _bias_pfwer.append(float(_bcell["p_fwer"]))

if not _bias_pfwer:
    raise ValueError(f"No contextual_inference p_fwer values in {FIG4}")

ch2_bias_contextual_pfwer_min = min(_bias_pfwer)
ch2_bias_contextual_pfwer_min_fmt = fmt_p_bare(ch2_bias_contextual_pfwer_min)
