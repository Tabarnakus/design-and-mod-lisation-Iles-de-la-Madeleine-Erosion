"""Tests for model v0.4 (synthetic settings)."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
import experiment_v0_4 as ex  # noqa: E402

BASE = dict(Qmax=30e3, D=8.0, share=0.0, sl=0.87, bruun=25.0, bg=0.34, f_active=1.0, k=0.0)


def test_budget_closed_with_all_v04_fluxes():
    cfg = dict(BASE, f_active=0.45, k=0.2, bypass=0.5, aeolian=2.5)
    r = ex.run(cfg, [(0, "S2a", 110e3), (5, "S2b", 50e3)])
    assert ex.residual_rel(r["model"]) < 1e-12


def test_inactive_share_goes_to_dune_and_is_counted():
    r = ex.run(dict(BASE, f_active=0.3), [(0, "S2b", 110e3)], horizon=1.0)
    m = r["model"]
    assert np.isclose(m.ledger.dredging, 110e3, rtol=1e-12)
    assert np.isclose(m.dune.sum(), 0.7 * 110e3, rtol=1e-12)  # dune exchange off


def test_full_barrier_blocks_transport_at_its_face():
    r = ex.run(dict(BASE, bypass=0.0), [], horizon=1.0)
    m = r["model"]
    assert m.face_transport()[r["barrier"]] == 0.0


def test_aeolian_loss_equals_rate_times_length_times_time():
    r = ex.run(dict(BASE, aeolian=2.5), [], horizon=10.0)
    assert np.isclose(r["model"].ledger.road, 2.5 * 1000.0 * 10.0, rtol=1e-9)


def test_cross_shore_loss_reduces_placement_signal():
    a = ex.run(BASE, [(1, "S2b", 110e3)], horizon=4.0)
    b = ex.run(dict(BASE, k=0.4), [(1, "S2b", 110e3)], horizon=4.0)
    reach = a["reach"]
    assert (b["hist_y"][4][reach]).max() < (a["hist_y"][4][reach]).max()


def test_label():
    assert ex.LABEL == "exploratory"
