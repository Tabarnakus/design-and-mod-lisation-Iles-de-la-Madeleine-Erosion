# Branch A0 — sand-budget model

One-line (Pelnard-Considère) shoreline model of the Route 199 reaches, with a closed sand budget, cross-shore loss *k*, active-beach share *f_active*, a Bruun sea-level term and, from v0.5, alongshore leakage *u*. Every v0.2–v0.5 run is labelled **exploratory**; the only pre-registered statements are the frozen v0.1 predictions in [`docs/A0_predictions_frozen.md`](docs/A0_predictions_frozen.md).

## Layout

| Path | Content |
|---|---|
| `code/bilan_sable.py` | Model core (wave climate, parameters, closed budget) |
| `code/experiment_*.py` | One script per round: equal-volume (v0.1), v0.2, v0.3, v0.4, v0.5 |
| `code/compare_v0_3.py` | Paired comparison table for v0.3 |
| `tests/` | 32 unit tests (budget closure, grid refinement, labels, leakage direction) |
| `results/` | Committed outputs of every round (CSV) |
| `docs/` | Model descriptions v0.2–v0.5, frozen predictions, inputs used, branch log |
| `reproduce.py` | Regenerates the results in a temporary folder and compares them with `results/` |

## Run

```bash
pip install -r requirements.txt          # from the repository root
python -m pytest -q model/tests          # 32 tests, ~3 s
python model/reproduce.py                # equal-volume + v0.2 + v0.3, ~2 min
python model/reproduce.py --all          # adds v0.4 (~5–10 min) and v0.5 (30+ min)
```

## Reproducibility check (integrator, 2026-12-11)

Regenerated on Python 3.13, numpy 2.5, pandas 3.0, from the code as delivered by A0:

| Round | Files | Result |
|---|---|---|
| equal-volume (v0.1) | 4 | byte-identical |
| v0.2 | 3 | byte-identical |
| v0.3 | 3 | byte-identical |
| v0.4 | 4 | byte-identical |
| v0.5 | `A0_v0.5_F0110_fit.csv` | byte-identical |
| v0.5 | `A0_v0.5_decisions_under_F0110_fit.csv` | see the repository README for the current status |
| v0.5 | `A0_v0.5_F0110_fit_alt_reading.csv` | **no script in the delivered code produces this file**; requested from A0 |

## Main v0.5 results (exploratory, fitted to data already seen)

- F0110 same-month series (+18.9 m in 2022→2023, −15.5 m in 2023→2026): 3,380 of 6,869 valid settings fit within ±12.3 m.
- *f_active* = 0.3 (the v0.4 resolution of conflict C-A0-1) is **not supported**: 2 tight fits.
- Fast leakage (*u* = 1,000 m/yr) is ruled out; *u* ≤ ~300 m/yr remains possible.
- One Grande-Entrée campaign at once beats annual placement in only **27 %** of fitted settings: annual placement is the more robust choice.
- In-reach placement beats updrift in **84–87 %**; updrift can win only with leakage near 300 m/yr, which no input constrains yet.
- Frozen prediction P5 (detectability) is consistent with the observed +18.9 m. P1–P4 need volume surveys.

Details and caveats: [`docs/A0_model_description_v0.5.md`](docs/A0_model_description_v0.5.md).
