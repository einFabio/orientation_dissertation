# Orientation Dissertation

Parallel Quarto dissertation integrating three thesis legs via live statistics loaders.

## Three sibling repositories

| Chapter | Repository | Role |
|---------|------------|------|
| 1 | [`vwm_vae`](../vwm_vae) | Generative VWM-VAE + scratchpad |
| 2 | [`abstraction_ventral_models`](../abstraction_ventral_models) | 13 feedforward vision models |
| 3 | [`cueless_mri`](../cueless_mri) | Cueless perceptual fMRI |

Expected layout:

```
Code/
  orientation_dissertation/    # this repo
  vwm_vae/
  abstraction_ventral_models/
  cueless_mri/
```

Override paths with environment variables: `THESIS_PROJECT1`, `THESIS_PROJECT2`, `THESIS_PROJECT3`.

## How it works

Pattern adapted from `abstraction_ventral_models/manuscript/`:

1. **Analysis code** runs in each sibling repo and writes JSON summaries under `output/`.
2. **`loaders/chapterN.py`** reads JSON summaries from each sibling repo (Chapter 2 reads `output/results_summaries/figure_*_results.json` directly).
3. **`_load_stats.py`** aggregates all chapter variables for Quarto inline `` `{python} var` `` tokens.
4. **Figures** are committed under `figures/ch*/` (sync from siblings via `./scripts/copy_figures.sh`).
5. **`quarto render`** produces `_book/` PDF via LaTeX `report` class.

## Prerequisites

- [Quarto](https://quarto.org/) CLI (tested with 1.9.x)
- LaTeX distribution (for PDF)
- Python 3.11+ (stdlib-only loaders; no conda env required for stat import)
- Jupyter kernel named `python3` registered for Quarto execution:
  `python3 -m ipykernel install --user --name python3`
- Sibling repos cloned with analysis outputs present:
  - `vwm_vae/outputs/phase2/rsa_results.json`
  - `vwm_vae/outputs/phase3/rsa_retrieved.json`
  - `abstraction_ventral_models/output/results_summaries/figure_*_results.json`

## Render

```bash
cd orientation_dissertation
./scripts/copy_figures.sh           # sync PNGs from sibling repos
python3 check_stats_coverage.py     # gate: all {python} tokens resolve
./scripts/render.sh                 # copy + check + quarto render
# or: quarto render
```

Output: `_book/` (gitignored).

## Project map

| Path | Purpose |
|------|---------|
| `_quarto.yml` | Book config (chapters, PDF format, bibliography) |
| `index.qmd` | Abstract, introduction, thesis arc table |
| `chapter1-generative-memory.qmd` | Project 1 draft |
| `chapter2-feedforward-models.qmd` | Project 2 headline stats (full prose in sibling manuscript) |
| `chapter3-perceptual-fmri.qmd` | Project 3 stub |
| `discussion.qmd` | Cross-chapter synthesis |
| `loaders/` | Per-chapter stat loaders + sibling path resolution |
| `_load_stats.py` | Aggregator imported by every `.qmd` |
| `check_stats_coverage.py` | Pre-render variable coverage gate |
| `scripts/copy_figures.sh` | Sync publication PNGs from sibling repos |
| `scripts/render.sh` | Copy figures + check + render |
| `references.bib` | Shared bibliography (merge from chapters as needed) |
| `figures/ch{1,2,3}/` | Committed publication figure exports |

## Migrating chapter prose

Chapter 2 full text currently lives in `abstraction_ventral_models/manuscript/`. To migrate:

1. Copy `results.qmd` / `methods.qmd` sections into `chapter2-feedforward-models.qmd`.
2. Prefix inline tokens with `ch2_` (already namespaced by `loaders/chapter2.py`).
3. Re-run `check_stats_coverage.py`.

Chapter 3: add JSON export runner in `cueless_mri`, then flesh out `loaders/chapter3.py`.

## Thesis arc reference

See `vwm_vae/docs/THESIS_ARC.md` for the three-chapter framing (concrete 180° vs abstract 360°).
