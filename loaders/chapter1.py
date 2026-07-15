"""Chapter 1 stats: generative VWM-VAE (vwm_vae).

Reads Phase-2 encoded RSA and Phase-3 retrieved-vs-encoded RSA JSON exports.
"""

from __future__ import annotations

import json

from loaders._fmt import fmt_p, fmt_p_bare, fmt_rho, require_file
from loaders.paths import PROJECT1

PHASE2_RSA = PROJECT1 / "outputs" / "phase2" / "rsa_results.json"
PHASE3_RSA = PROJECT1 / "outputs" / "phase3" / "rsa_retrieved.json"

ch1_repo_name = "vwm_vae"
ch1_phase2_rsa_relpath = "outputs/phase2/rsa_results.json"
ch1_phase3_rsa_relpath = "outputs/phase3/rsa_retrieved.json"

N_ORIENTATIONS = 16
ANGULAR_STEP = 22.5
ANGULAR_OFFSET = 11.25
N_PERMUTATIONS = 10000
SEED = 100

_decode = json.loads(require_file(PHASE2_RSA, "Run Phase 2: python -m vwm_rsa.run_rsa").read_text())
_orient = _decode["results"]["orient"]
_shape = _decode["results"]["shape"]

ch1_orient_within_180_r = float(_orient["within"]["model_180"]["spearman_r"])
ch1_orient_within_180_r_fmt = fmt_rho(ch1_orient_within_180_r)
ch1_orient_within_180_pfwer = float(_orient["within"]["model_180"]["spearman_p_fwer"])
ch1_orient_within_180_pfwer_fmt = fmt_p(ch1_orient_within_180_pfwer)

ch1_orient_within_360_r = float(_orient["within"]["model_360"]["spearman_r"])
ch1_orient_within_360_r_fmt = fmt_rho(ch1_orient_within_360_r)
ch1_orient_within_360_pfwer = float(_orient["within"]["model_360"]["spearman_p_fwer"])
ch1_orient_within_360_pfwer_fmt = fmt_p(ch1_orient_within_360_pfwer)

ch1_orient_between_180_r = float(_orient["between"]["model_180"]["spearman_r"])
ch1_orient_between_180_r_fmt = fmt_rho(ch1_orient_between_180_r)
ch1_orient_between_180_pfwer = float(_orient["between"]["model_180"]["spearman_p_fwer"])
ch1_orient_between_180_pfwer_fmt = fmt_p(ch1_orient_between_180_pfwer)

ch1_shape_within_180_r = float(_shape["within"]["model_180"]["spearman_r"])
ch1_shape_within_180_r_fmt = fmt_rho(ch1_shape_within_180_r)
ch1_shape_within_180_pfwer = float(_shape["within"]["model_180"]["spearman_p_fwer"])
ch1_shape_within_180_pfwer_fmt = fmt_p(ch1_shape_within_180_pfwer)

_phase3 = json.loads(require_file(PHASE3_RSA, "Run Phase 3 retrieved RSA").read_text())
_retrieved = _phase3["retrieved"]["within"]
_encoded = _phase3["encoded"]["within"]

ch1_retrieved_within_180_r = float(_retrieved["model_180"]["spearman_r"])
ch1_retrieved_within_180_r_fmt = fmt_rho(ch1_retrieved_within_180_r)
ch1_retrieved_within_180_pfwer = float(_retrieved["model_180"]["spearman_p_fwer"])
ch1_retrieved_within_180_pfwer_fmt = fmt_p_bare(ch1_retrieved_within_180_pfwer)

ch1_encoded_within_180_r = float(_encoded["model_180"]["spearman_r"])
ch1_encoded_within_180_r_fmt = fmt_rho(ch1_encoded_within_180_r)

ch1_bp_portion = int(_phase3["operating_point"]["bpPortion"])
ch1_bp_k = int(_phase3["operating_point"]["K"])

__all__ = [
    "ch1_repo_name",
    "ch1_phase2_rsa_relpath",
    "ch1_phase3_rsa_relpath",
    "N_ORIENTATIONS",
    "ANGULAR_STEP",
    "ANGULAR_OFFSET",
    "N_PERMUTATIONS",
    "SEED",
    "ch1_orient_within_180_r",
    "ch1_orient_within_180_r_fmt",
    "ch1_orient_within_180_pfwer",
    "ch1_orient_within_180_pfwer_fmt",
    "ch1_orient_within_360_r",
    "ch1_orient_within_360_r_fmt",
    "ch1_orient_within_360_pfwer",
    "ch1_orient_within_360_pfwer_fmt",
    "ch1_orient_between_180_r",
    "ch1_orient_between_180_r_fmt",
    "ch1_orient_between_180_pfwer",
    "ch1_orient_between_180_pfwer_fmt",
    "ch1_shape_within_180_r",
    "ch1_shape_within_180_r_fmt",
    "ch1_shape_within_180_pfwer",
    "ch1_shape_within_180_pfwer_fmt",
    "ch1_retrieved_within_180_r",
    "ch1_retrieved_within_180_r_fmt",
    "ch1_retrieved_within_180_pfwer",
    "ch1_retrieved_within_180_pfwer_fmt",
    "ch1_encoded_within_180_r",
    "ch1_encoded_within_180_r_fmt",
    "ch1_bp_portion",
    "ch1_bp_k",
]
