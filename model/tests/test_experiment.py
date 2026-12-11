"""Smoke tests for the equal-volume experiment (synthetic settings)."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
import experiment_equal_volume as ex  # noqa: E402


def test_equal_total_volume_across_scenarios():
    vols = {sc: ex.run(sc, 30e3, 8.0, 25.0, 110e3)["model"].ledger.dredging
            for sc in ("S1", "S2a", "S2b")}
    for v in vols.values():
        assert np.isclose(v, 110e3, rtol=1e-12)


def test_high_angle_flagged_invalid():
    base = ex.run("S0", 30e3, 8.0, 60.0, 110e3)
    met = ex.metrics(ex.run("S2b", 30e3, 8.0, 60.0, 110e3), base, 110e3)
    assert met["status"].startswith("INVALID")


def test_low_angle_valid_and_closed():
    base = ex.run("S0", 30e3, 8.0, 25.0, 110e3)
    met = ex.metrics(ex.run("S2b", 30e3, 8.0, 25.0, 110e3), base, 110e3)
    assert met["status"] == "ok" and met["budget_residual_rel"] < 1e-12
