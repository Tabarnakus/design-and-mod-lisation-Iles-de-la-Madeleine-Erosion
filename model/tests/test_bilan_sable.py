"""A0 non-regression tests.

The numerical values below are SYNTHETIC (chosen to exercise the equations).
They are not Îles-de-la-Madeleine data.
"""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
from bilan_sable import WaveClimate, Params, Model, retained_fraction  # noqa: E402

N = 80


def params(angle=20.0, **kw):
    base = dict(
        dx=50.0, D_active=8.0, Qmax=1.0e5,
        climate=WaveClimate([angle], [1.0]),
        Q_updrift=None, width_ref=np.full(N, 30.0), width_min_aeolian=10.0,
        aeolian_rate=5.0, trap_natural=0.3, trap_fenced=0.8,
        fence=np.zeros(N, bool), offshore_loss_rate=0.5,
        dune_to_beach_rate=1.0, f_ice=0.25,
        sea_level_rate=0.004, bruun_factor=50.0,
    )
    base.update(kw)
    if base["Q_updrift"] is None:  # updrift equilibrium: same transport as a straight coast
        c = base["climate"]
        base["Q_updrift"] = (1 - base["f_ice"]) * base["Qmax"] * float(
            (c.weights * np.sin(2 * np.radians(c.angles_deg))).sum())
    return Params(**base)


def bump(amp=20.0):
    x = np.arange(N)
    return amp * np.exp(-((x - N / 2) / 5.0) ** 2)


def test_budget_closed_to_machine_precision():
    rng = np.random.default_rng(0)
    p = params(angle=35.0, fence=rng.random(N) > 0.5)
    m = Model(p, bump(), np.full(N, 2000.0), np.zeros(N))
    dt = m.stable_dt() / 2
    sched = {k: {int(rng.integers(N)): 5000.0} for k in range(0, 400, 37)}
    m.run(400 * dt, dt, sched)
    scale = abs(m.total_initial) + m.ledger.dredging + abs(m.ledger.updrift_net) + m.ledger.offshore
    assert max(abs(r) for r in m.ledger.residuals) / scale < 1e-12


def test_low_angle_diffusion_conserves_and_spreads():
    p = params(angle=20.0, aeolian_rate=0.0, offshore_loss_rate=0.0,
               dune_to_beach_rate=0.0, sea_level_rate=0.0)
    m = Model(p, bump(), np.zeros(N), np.zeros(N))
    v0 = m.beach.sum()
    dt = m.stable_dt() / 2
    m.run(200 * dt, dt)
    assert m.y.max() < bump().max()  # the bump flattens
    assert np.isclose(m.beach.sum(), v0 + m.ledger.updrift_net - m.ledger.downdrift_net, rtol=1e-12)


def amplitude_after(angle):
    x = np.arange(N)
    y0 = 0.5 * np.sin(2 * np.pi * x / 20)
    p = params(angle=angle, aeolian_rate=0.0, offshore_loss_rate=0.0,
               dune_to_beach_rate=0.0, sea_level_rate=0.0)
    m = Model(p, y0, np.zeros(N), np.zeros(N))
    dt = m.stable_dt() / 2
    m.run(50 * dt, dt)
    interior = slice(10, N - 10)
    return np.abs(m.y[interior]).max(), np.abs(y0[interior]).max()


def test_low_angle_waves_damp():
    a, a0 = amplitude_after(20.0)
    assert a < a0


def test_high_angle_waves_amplify():
    # High-angle instability (> 45°): undulations grow.
    a, a0 = amplitude_after(65.0)
    assert a > a0


def test_fences_reduce_sand_on_road():
    res = []
    for fence in (np.zeros(N, bool), np.ones(N, bool)):
        m = Model(params(fence=fence), np.zeros(N), np.full(N, 1000.0), np.zeros(N))
        dt = m.stable_dt() / 2
        m.run(100 * dt, dt)
        res.append(m.ledger.road)
    assert res[1] < res[0]


def test_retained_fraction():
    a = np.zeros(10); b = a.copy(); b[3:6] = 100.0
    cell = np.zeros(10, bool); cell[2:7] = True
    assert retained_fraction(a, b, cell, 300.0) == pytest.approx(1.0)


def test_unstable_dt_rejected():
    m = Model(params(), np.zeros(N), np.zeros(N), np.zeros(N))
    with pytest.raises(ValueError):
        m.run(1.0, m.stable_dt() * 10)


def test_uniform_sinks_cancel_in_scenario_differences():
    # Background retreat and Bruun recession are uniform alongshore: they move
    # every node by the same amount, so S - S0 differences do not depend on them.
    def run(sink, sl):
        p = params(angle=25.0, aeolian_rate=0.0, dune_to_beach_rate=0.0,
                   offshore_loss_rate=sink, sea_level_rate=sl, bruun_factor=40.0, f_ice=0.0)
        out = []
        for y0 in (np.zeros(N), bump()):
            m = Model(p, y0, np.zeros(N), np.zeros(N))
            dt = m.stable_dt() / 2
            m.run(100 * dt, dt)
            out.append(m.y)
        return out[1] - out[0]
    assert np.allclose(run(0.0, 0.0), run(3.0, 0.01), atol=1e-9)
