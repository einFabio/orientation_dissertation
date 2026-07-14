"""Shared formatting helpers for inline Quarto stats."""


def fmt_rho(val: float) -> str:
    return f"{val:.2f}"


def fmt_p(val: float) -> str:
    if val < 0.001:
        return "< .001"
    if val < 0.1:
        return f"= {val:.3f}"
    return f"= {val:.2f}"


def fmt_p_bare(val: float) -> str:
    if val < 0.001:
        return "< .001"
    return f"{val:.3f}"


def require_file(path, howto: str):
    if not path.is_file():
        raise FileNotFoundError(f"Missing required statistics file:\n  {path}\n{howto}")
    return path
