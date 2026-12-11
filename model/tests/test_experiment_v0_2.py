"""Tests for model v0.2 run table (synthetic settings)."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
import experiment_v0_2 as ex  # noqa: E402

P = dict(Qmax_m3_per_yr=30e3)


def test_equal_total_volume_across_scenarios():
    for sc in ("S1", "S2a", "S2b"):
        r = ex.run(sc, 30e3, 8.0, 0.25, 0.87, 25.0)
        assert np.isclose(r["model"].ledger.dredging, ex.V_TOT, rtol=1e-12)


def test_every_row_labelled_exploratory():
    base = ex.run("S0", 30e3, 8.0, 0.0, 0.87, 25.0)
    for sc in ("S0", "S1", "S2a"):
        r = ex.row(sc, ex.run(sc, 30e3, 8.0, 0.0, 0.87, 25.0), base, P)
        assert r["label"] == "exploratory"


def test_sea_level_scenarios_differ_in_absolute_metrics():
    a = ex.run("S0", 30e3, 8.0, 0.0, 0.87, 25.0)
    b = ex.run("S0", 30e3, 8.0, 0.0, 1.60, 25.0)
    ra, rb = ex.row("S0", a, a, P), ex.row("S0", b, b, P)
    assert rb["reach_min_shoreline_change_y30_m"] < ra["reach_min_shoreline_change_y30_m"]


def test_sea_level_does_not_change_project_effect():
    out = []
    for sl in (0.87, 1.60):
        base = ex.run("S0", 30e3, 8.0, 0.0, sl, 25.0)
        out.append(ex.row("S2b", ex.run("S2b", 30e3, 8.0, 0.0, sl, 25.0), base, P)
                   ["retained_fraction_reach_y30"])
    assert np.isclose(out[0], out[1], atol=1e-9)


def test_half_high_angle_single_placement_invalid():
    base = ex.run("S0", 30e3, 8.0, 0.5, 0.87, 25.0)
    r = ex.row("S2a", ex.run("S2a", 30e3, 8.0, 0.5, 0.87, 25.0), base, P)
    assert r["status"].startswith("INVALID")


def test_budget_closed_with_mixed_climate():
    base = ex.run("S0", 30e3, 8.0, 0.25, 1.41, 100.0)
    r = ex.row("S1", ex.run("S1", 30e3, 8.0, 0.25, 1.41, 100.0), base, P)
    assert r["status"] == "ok" and r["budget_residual_rel"] < 1e-12
