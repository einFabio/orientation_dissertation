"""Shared helpers for Project 2 figure JSON schemas."""


def collect_contextual_pfwer(fig4_ctx: dict) -> list[float]:
    """Collect all contextual_inference p_fwer values from figure_4_results.json."""
    values: list[float] = []
    for ctx in fig4_ctx.values():
        if not isinstance(ctx, dict):
            continue
        for fam in ("cnn", "vit"):
            if fam not in ctx:
                continue
            for bn in ("bin_0", "bin_3"):
                cell = ctx[fam].get(bn)
                if isinstance(cell, dict) and "p_fwer" in cell:
                    values.append(float(cell["p_fwer"]))
        blocked = ctx.get("cnn_vs_vit_blocked")
        if isinstance(blocked, dict):
            for bn in ("bin_0", "bin_3"):
                bcell = blocked.get(bn)
                if isinstance(bcell, dict) and "p_fwer" in bcell:
                    values.append(float(bcell["p_fwer"]))
    return values
