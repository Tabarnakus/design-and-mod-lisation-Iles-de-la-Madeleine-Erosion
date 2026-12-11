"""
A0 model v0.5 — EXPLORATORY. Round 5 (integrator, 2026-12-10 18:05 EST).

New evidence (now SEEN: everything below is a FIT, not a validation):
- A2 v0.2, same-month (September) tide-corrected Sentinel-2, Pointe-aux-Loups
  F0110 waterline: +18.9 m from 2022-09 to 2023-09; then -15.5 m by 2026-09;
  net 2018 -> 2026 -9.4 m.
  READING USED HERE: d1 = change 2022-09 -> 2023-09 = +18.9 m;
  d2 = change 2023-09 -> 2026-09 = -15.5 m (so 2022 -> 2026 = +3.4 m and,
  by subtraction, 2018 -> 2022 = -12.8 m, i.e. about -3.2 m/yr before the
  placement). If the integrator meant -15.5 m relative to 2022-09, the target
  changes: run `fit_rows(d2_target=-15.5 - 18.9)` (flag below).
- Goudreault 2025 (UQAR thesis, level B): Pointe-aux-Loups Dec 2018 - May 2019,
  ~7,950 m3 eroded and ~6,600 m3 left the study reach, without accumulating on
  the lower foreshore; La Martinique: Dorian removed almost all of ~9,260 m3;
  design slope ~1:2, relatively fine sand.

Tasks:
(a) Fit the 110,000 m3 in-reach placement (2023, model t = 0.5 yr) to d1 and d2
    at a transect at the centre of the placement footprint (assumption: F0110
    is inside the nourished section; reach mean reported as a check).
    Fit window: each model change within +/-12.3 m of the observed change
    (the A2 two-date threshold, used as the error bar); tight window +/-6.15 m.
    Report which (f_active, k) combinations reproduce both the rise and the decay.
(b) Campaign vs annual (and in-reach vs updrift) under the fitted settings only.
(c) New variant of cause (b): alongshore LEAKAGE out of the reach. Sand seaward of
    the reference line is advected downdrift at speed u (m/yr), on top of the
    diffusive one-line transport. Sand stays in the system (it moves to downdrift
    nodes or leaves through the downdrift boundary), so the budget stays closed.
    u in {0, 100, 300, 1000} m/yr (assumption). This term is ASYMMETRIC: unlike
    pure diffusion, it carries sand downdrift.

All runs labelled "exploratory". v0.1 frozen predictions unchanged.
"""
from __future__ import annotations

import itertools
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import experiment_v0_2 as v2  # noqa: E402
import experiment_v0_4 as v4  # noqa: E402

VERSION = "0.5"
LABEL = "exploratory"
D1_OBS, D2_OBS = 18.9, -15.5
WIN, WIN_TIGHT = 12.3, 6.15
T_PLACE = 0.5           # placement in 2023, between the 2022-09 and 2023-09 images
V_CASE = 110_000.0

F_ACTIVE = [1.0, 0.8, 0.6, 0.45, 0.3]
K_CROSS = [0.0, 0.1, 0.2, 0.4, 0.8]
U_LEAK = [0.0, 100.0, 300.0, 1000.0]
BACKGROUND = [0.34, 0.98, 3.2]     # 3.2 = derived from F0110 2018-2022 (seen data)
QMAX = v2.QMAX
D_RANGE = [6.0, 10.0, 15.0]
SHARE = [0.0, 0.25]


class ModelV5(v4.ModelV4):
    """ModelV4 + downdrift advective leakage of sand seaward of the reference line."""

    def __init__(self, *a, u_leak=0.0, **kw):
        super().__init__(*a, **kw)
        self.u_leak = u_leak

    def face_transport(self):
        Q = super().face_transport()
        if self.u_leak > 0:
            # upwind (drift is +x): node i sends u * (positive anomaly per metre)
            # across its downdrift face i+1. Face N is the downdrift boundary.
            Q[1:] += self.u_leak * np.maximum(self.beach, 0.0) / self.p.dx
        return Q


def run(cfg, placements, horizon=30.0, dx=50.0, probe=None):
    n, x, reach, W = v2.geometry(dx)
    p = v2.make_params(n, dx, cfg["Qmax"], cfg["D"], cfg["share"], cfg["sl"], cfg["bruun"])
    p.offshore_loss_rate = cfg["bg"] * cfg["D"]
    m = ModelV5(p, np.zeros(n), np.zeros(n), np.zeros(n), k_cross=cfg.get("k", 0.0),
                u_leak=cfg.get("u", 0.0))
    spy = max(1, math.ceil(1.0 / m.stable_dt()))
    if cfg.get("u", 0.0) > 0:                          # advective CFL <= 0.5
        spy = max(spy, math.ceil(cfg["u"] / (0.5 * dx)))
    dt = 1.0 / spy
    n_steps = int(round(horizon / dt))
    fa = cfg.get("f_active", 1.0)
    beach_s, dune_s = {}, {}
    for year, key, vol in placements:
        k = min(int(round(year * spy)), n_steps - 1)
        w = W[key]
        for i in np.where(w > 0)[0]:
            beach_s.setdefault(k, {})[int(i)] = beach_s.get(k, {}).get(int(i), 0.0) + fa * vol * w[i]
            if fa < 1.0:
                dune_s.setdefault(k, {})[int(i)] = dune_s.get(k, {}).get(int(i), 0.0) + (1 - fa) * vol * w[i]
    hist_y, hist_store, min_nd = [m.y.copy()], [0.0], np.inf
    with np.errstate(all="ignore"):
        for k in range(n_steps):
            m.step(dt, beach_s.get(k), dune_s.get(k))
            min_nd = min(min_nd, m.net_diffusivity_min())
            if not np.all(np.isfinite(m.y)):
                return dict(ok=False, min_nd=-np.inf)
            if (k + 1) % spy == 0:
                hist_y.append(m.y.copy())
                hist_store.append(m.beach[reach].sum() + m.dune[reach].sum())
    return dict(ok=True, reach=reach, x=x, model=m, hist_y=np.array(hist_y),
                hist_store=np.array(hist_store), min_nd=min_nd, dxD=dx * cfg["D"])


def probe_index(dx=50.0):
    n, x, reach, W = v2.geometry(dx)
    return int(np.argmax(W["S2b"]))       # centre of the in-reach placement footprint


# ---------------------------------------------------------------- (a) fit
def fit_rows(d2_target=D2_OBS):
    rows = []
    ip = probe_index()
    for Qmax, D, share, bg, fa, k, u in itertools.product(
            QMAX, D_RANGE, SHARE, BACKGROUND, F_ACTIVE, K_CROSS, U_LEAK):
        cfg = dict(Qmax=Qmax, D=D, share=share, sl=0.87, bruun=25.0, bg=bg, f_active=fa, k=k, u=u)
        r = run(cfg, [(T_PLACE, "S2b", V_CASE)], horizon=4.0)
        row = dict(label=LABEL, model_version=VERSION, Qmax_m3_per_yr=Qmax, D_active_m=D,
                   high_angle_share=share, background_retreat_m_per_yr=bg, f_active=fa,
                   k_cross_per_yr=k, u_leak_m_per_yr=u)
        if not v4.valid(r):
            row["status"] = "INVALID: net local diffusivity < 0"
            rows.append(row)
            continue
        y = r["hist_y"]
        d1, d2 = y[1, ip] - y[0, ip], y[4, ip] - y[1, ip]
        reach = r["reach"]
        d1m, d2m = (y[1, reach] - y[0, reach]).mean(), (y[4, reach] - y[1, reach]).mean()
        e1, e2 = d1 - D1_OBS, d2 - d2_target
        row.update(status="ok", d1_probe_m=float(d1), d2_probe_m=float(d2),
                   d1_reach_mean_m=float(d1m), d2_reach_mean_m=float(d2m),
                   misfit_rms_m=float(math.sqrt((e1 ** 2 + e2 ** 2) / 2)),
                   rise_ok=bool(abs(e1) <= WIN), decay_ok=bool(abs(e2) <= WIN),
                   fit=bool(abs(e1) <= WIN and abs(e2) <= WIN),
                   fit_tight=bool(abs(e1) <= WIN_TIGHT and abs(e2) <= WIN_TIGHT),
                   budget_residual_rel=v4.residual_rel(r["model"]))
        rows.append(row)
    return rows


# ---------------------------------------------------------------- (b) decisions
SCEN = {
    "110k": (V_CASE, {"S1": [(yr, "S1", V_CASE / 30) for yr in range(30)],
                      "S2a": [(0, "S2a", V_CASE)], "S2b": [(0, "S2b", V_CASE)]}),
    "GE-campaign": (200_000.0, {"GE-ann": [(yr, "S1", 200_000.0 / 30) for yr in range(30)],
                                "GE-up": [(0, "S2a", 200_000.0)], "GE-in": [(0, "S2b", 200_000.0)]}),
}


def decision_rows(settings, tag):
    rows = []
    for cfg in settings:
        base = run(cfg, [])
        for fam, (tot, scen) in SCEN.items():
            for name, pl in scen.items():
                r = run(cfg, pl)
                row = dict(label=LABEL, model_version=VERSION, setting_set=tag, family=fam,
                           scenario=name, **{f"cfg_{k}": v for k, v in cfg.items()})
                if not v4.valid(r, base):
                    row["status"] = "INVALID"
                    rows.append(row)
                    continue
                reach = r["reach"]
                dy = r["hist_y"] - base["hist_y"]
                row.update(
                    status="ok",
                    retained_fraction_reach_y30=float(dy[-1, reach].sum() * r["dxD"] / tot),
                    time_mean_min_advance_vs_S0_reach_m=float(dy[1:, reach].min(axis=1).mean()),
                    reach_years_at_or_seaward_of_2026=int((r["hist_y"][1:, reach].min(axis=1) >= 0).sum()),
                    max_retreat_outside_reach_vs_S0_m=float(max(0.0, -dy[:, ~reach].min())),
                    max_advance_downdrift_of_reach_vs_S0_m=float(
                        dy[:, np.where(reach)[0][-1] + 1:].max()),
                    budget_residual_rel=v4.residual_rel(r["model"]))
                rows.append(row)
    return rows


def main(outdir: Path):
    import pandas as pd
    outdir.mkdir(parents=True, exist_ok=True)
    fit = pd.DataFrame(fit_rows())
    fit.to_csv(outdir / "A0_v0.5_F0110_fit.csv", index=False, float_format="%.6g")
    ok = fit[(fit.status == "ok") & (fit.fit == True)]  # noqa: E712
    settings = [dict(Qmax=r.Qmax_m3_per_yr, D=r.D_active_m, share=r.high_angle_share, sl=0.87,
                     bruun=25.0, bg=r.background_retreat_m_per_yr, f_active=r.f_active,
                     k=r.k_cross_per_yr, u=r.u_leak_m_per_yr) for r in ok.itertuples()]
    pd.DataFrame(decision_rows(settings, "F0110_fit")).to_csv(
        outdir / "A0_v0.5_decisions_under_F0110_fit.csv", index=False, float_format="%.6g")


if __name__ == "__main__":
    main(Path(__file__).resolve().parents[1] / "results")
