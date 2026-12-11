"""Tests for model v0.3 (local supply scale), synthetic settings."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
import experiment_v0_3 as ex  # noqa: E402


def test_every_family_places_its_full_total():
    # Regression test: the year-30 stockpile placement must be applied.
    for f in ex.families():
        res = ex.run(f["placements"], 300e3, 10.0, 0.0, 0.87, 25.0)
        assert np.isclose(res["model"].ledger.dredging, f["total_m3"], rtol=1e-12), f["scenario"]


def test_stockpile_totals_equal_annual():
    fams = ex.families()
    for q in ex.HARBOUR_Q:
        tots = {f["total_m3"] for f in fams if f["source"] == f"harbour-q{int(q)}"}
        assert tots == {30 * q}


def test_scale_range_flag():
    fl = {(f["source"], f["stockpile_years"], f["scenario"]): f["in_integrator_scale_range"]
          for f in ex.families()}
    assert fl[("harbour-q25500", 5, "SP-in")] is True        # 127,500 m3
    assert fl[("harbour-q45000", 10, "SP-in")] is False      # 450,000 m3
    assert fl[("GE-campaign", 0, "GE-in")] is True           # 200,000 m3


def test_rows_labelled_and_budget_closed():
    base = ex.run([], 30e3, 8.0, 0.0, 0.87, 25.0)
    res = ex.run([(0, "S2b", 108_875.0)], 30e3, 8.0, 0.0, 0.87, 25.0)
    m = ex.metrics(res, base, 108_875.0)
    assert m["status"] == "ok" and m["budget_residual_rel"] < 1e-12
    assert ex.LABEL == "exploratory"
