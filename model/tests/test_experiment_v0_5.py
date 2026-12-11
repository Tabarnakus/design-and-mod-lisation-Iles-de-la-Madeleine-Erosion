"""Tests for model v0.5 (leakage variant), synthetic settings."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
import experiment_v0_4 as v4  # noqa: E402
import experiment_v0_5 as ex  # noqa: E402

BASE = dict(Qmax=30e3, D=8.0, share=0.0, sl=0.87, bruun=25.0, bg=0.34, f_active=1.0, k=0.0, u=0.0)


def test_budget_closed_with_leakage():
    r = ex.run(dict(BASE, u=300.0, k=0.2, f_active=0.6), [(0.5, "S2b", 110e3)], horizon=10.0)
    assert v4.residual_rel(r["model"]) < 1e-12


def test_zero_leakage_equals_v04():
    a = ex.run(BASE, [(0, "S2b", 110e3)], horizon=5.0)
    cfg4 = {k: v for k, v in BASE.items() if k != "u"}
    b = v4.run(cfg4, [(0, "S2b", 110e3)], horizon=5.0)
    assert np.allclose(a["hist_y"], b["hist_y"], atol=1e-9)


def test_leakage_moves_placement_downdrift():
    def centroid(u):
        base = ex.run(dict(BASE, u=u), [], horizon=3.0)
        r = ex.run(dict(BASE, u=u), [(0, "S2b", 110e3)], horizon=3.0)
        dv = np.clip(r["model"].beach - base["model"].beach, 0, None)
        return (r["x"] * dv).sum() / dv.sum()
    assert centroid(300.0) > centroid(0.0) + 100.0


def test_probe_inside_reach():
    import experiment_v0_2 as v2
    n, x, reach, W = v2.geometry(50.0)
    assert reach[ex.probe_index()]


def test_label():
    assert ex.LABEL == "exploratory"
