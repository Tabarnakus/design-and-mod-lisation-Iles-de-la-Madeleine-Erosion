"""
A0 model v0.2 — EXPLORATORY run table.

One large updrift placement vs repeated small placements at equal total
volume; sea level as separate scenarios; drift rate and share of high-angle
waves (> 45 deg) as sensitivity ranges.

Every run is labelled "exploratory": no calibration against measured volumes
is possible with open data (A0_INPUTS_from_integrator_2026-12-10.md, items 1, 9).

Changes from v0.1 (DOI 10.5281/zenodo.25057041, code/experiment_equal_volume.py):
- Wave climate is a two-component mix: low-angle component at 25 deg and
  high-angle component at 60 deg, with high-angle share s in {0, 0.25, 0.5}.
- Validity is judged on the NET local diffusivity sum_k w_k cos 2(theta_k - alpha)
  at every face and every step (v0.1 flagged any single component > 45 deg).
- Sea level is run explicitly: 0.87 m and 1.41-1.60 m by 2100, linear from 2026,
  with a Bruun factor range (assumption). Absolute shoreline and storage change
  vs 2026 are reported, so sea-level scenarios differ in the table.

INPUTS (handoff section; status V/NV; evidence level):
- V_tot 110,000 m3: midpoint of the planned 100,000-120,000 m3 placement,
  Pointe-aux-Loups (s5, NV, A-C).
- Drift south -> north at Pointe-aux-Loups (s4, NV, B): +x.
- f_ice = 0: no reliable ice protection (s8).
- Background retreat 0.34 m/yr, tombolo / barrier 1963-2008 (s3, V, B).
- Sea-level rise to 2100: 0.87 m (s2, V, B); 1.41 and 1.60 m (s2, V, A).

ASSUMPTIONS (labelled, not data):
- Qmax {10k, 30k, 100k, 300k} m3/yr (drift rates per cell: introuvable).
- D_active {6, 10} m (depth of closure, berm height: introuvable).
- High-angle share s {0, 0.25, 0.5} (share of waves > 45 deg: introuvable).
- Bruun factor {25, 100} m per m of rise (active slope: introuvable).
- Sea-level rise linear from 2026 to 2100 (baseline year of the 2100 values
  not given).
- Reach 1,000 m ("more than one kilometre"); single placement footprint
  800 m, cosine bell, just updrift (S2a) or at the upstream end of the reach (S2b);
  repeated placements over the reach, cosine bell, 1/30 of V_tot each year (S1).
- Horizon 30 years (2026-2056). Aeolian and dune exchange off: no data.
"""
from __future__ import annotations

import csv
import itertools
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bilan_sable import Model, Params, WaveClimate  # noqa: E402

VERSION = "0.2"
LABEL = "exploratory"
DETECTION_THRESHOLD_M = 12.3
BACKGROUND_RETREAT = 0.34
HORIZON_YR = 30.0
DOMAIN_M = 8000.0
REACH_M = 1000.0
PLACEMENT_M = 800.0
V_TOT = 110e3
LOW_ANGLE, HIGH_ANGLE = 25.0, 60.0

SEA_LEVEL = {"SL-0.87": 0.87, "SL-1.41": 1.41, "SL-1.60": 1.60}
QMAX = [10e3, 30e3, 100e3, 300e3]
D_ACTIVE = [6.0, 10.0]
HIGH_SHARE = [0.0, 0.25, 0.5]
BRUUN = [25.0, 100.0]


def hann(x, start, length):
    u = (x - start) / length
    w = np.where((u >= 0) & (u <= 1), np.sin(np.pi * u) ** 2, 0.0)
    return w / w.sum()


def geometry(dx):
    n = int(DOMAIN_M / dx)
    x = (np.arange(n) + 0.5) * dx
    r0 = DOMAIN_M / 2 - REACH_M / 2
    reach = (x >= r0) & (x < r0 + REACH_M)
    w = {"S0": np.zeros(n), "S1": hann(x, r0, REACH_M),
         "S2a": hann(x, r0 - PLACEMENT_M, PLACEMENT_M), "S2b": hann(x, r0, PLACEMENT_M)}
    return n, x, reach, w


def climate(share):
    if share == 0.0:
        return WaveClimate([LOW_ANGLE], [1.0])
    return WaveClimate([LOW_ANGLE, HIGH_ANGLE], [1 - share, share])


def make_params(n, dx, Qmax, D, share, sl_2100, bruun):
    c = climate(share)
    q_eq = Qmax * float((c.weights * np.sin(2 * np.radians(c.angles_deg))).sum())
    return Params(
        dx=dx, D_active=D, Qmax=Qmax, climate=c, Q_updrift=q_eq,
        width_ref=np.full(n, 1e6), width_min_aeolian=0.0,
        aeolian_rate=0.0, trap_natural=0.0, trap_fenced=0.0, fence=np.zeros(n, bool),
        offshore_loss_rate=BACKGROUND_RETREAT * D,
        dune_to_beach_rate=0.0, f_ice=0.0,
        sea_level_rate=sl_2100 / (2100 - 2026), bruun_factor=bruun,
    )


def net_diffusivity_min(m):
    """min over faces of sum_k w_k cos 2(theta_k - alpha). < 0 = anti-diffusive."""
    c = m.p.climate
    alpha = np.degrees(np.arctan(np.diff(m.y) / m.p.dx))
    phi = c.angles_deg[:, None] - alpha[None, :]
    return float((c.weights[:, None] * np.cos(2 * np.radians(phi))).sum(axis=0).min())


def run(scenario, Qmax, D, share, sl_2100, bruun, dx=50.0):
    n, x, reach, W = geometry(dx)
    p = make_params(n, dx, Qmax, D, share, sl_2100, bruun)
    m = Model(p, np.zeros(n), np.zeros(n), np.zeros(n))
    spy = max(1, math.ceil(1.0 / m.stable_dt()))
    dt = 1.0 / spy
    n_steps = int(round(HORIZON_YR / dt))
    w = W[scenario]
    nodes = np.where(w > 0)[0]
    sched = {}
    if scenario in ("S2a", "S2b"):
        sched = {0: {int(i): V_TOT * w[i] for i in nodes}}
    elif scenario == "S1":
        sched = {k * spy: {int(i): V_TOT / HORIZON_YR * w[i] for i in nodes}
                 for k in range(int(HORIZON_YR))}
    hist_y, hist_store, min_nd = [], [], np.inf
    dxD = dx * D
    with np.errstate(all="ignore"):
        for k in range(n_steps):
            m.step(dt, sched.get(k))
            min_nd = min(min_nd, net_diffusivity_min(m))
            if not np.all(np.isfinite(m.y)):
                return dict(ok=False, min_nd=-np.inf)
            if (k + 1) % spy == 0:
                hist_y.append(m.y.copy())
                hist_store.append((m.beach[reach].sum() + m.dune[reach].sum()))
    return dict(ok=True, x=x, reach=reach, model=m, hist_y=np.array(hist_y),
                hist_store=np.array(hist_store), min_nd=min_nd, dxD=dxD)


def row(scenario, res, base, params):
    out = dict(label=LABEL, model_version=VERSION, scenario=scenario, **params)
    if not (res["ok"] and base["ok"]) or min(res["min_nd"], base["min_nd"]) < 0:
        out["status"] = "INVALID: net local diffusivity < 0 (anti-diffusive, ill-posed in v0.2)"
        return out
    m, reach = res["model"], res["reach"]
    y, y0 = res["hist_y"], base["hist_y"]
    dy = y - y0
    min_abs = y[:, reach].min(axis=1)              # vs 2026 shoreline, includes SLR + background
    out.update(
        status="ok",
        min_net_diffusivity=round(min(res["min_nd"], base["min_nd"]), 3),
        # Route 199 protection (absolute, vs 2026 line)
        reach_min_shoreline_change_y30_m=float(min_abs[-1]),
        reach_years_at_or_seaward_of_2026=int((min_abs >= 0).sum()),
        # beach + dune storage in reach (absolute, vs 2026)
        reach_beach_dune_storage_change_y30_m3=float(res["hist_store"][-1]),
        # project effect (vs S0, same parameters)
        retained_fraction_reach_y10=float(dy[9, reach].sum() * res["dxD"] / V_TOT),
        retained_fraction_reach_y30=float(dy[-1, reach].sum() * res["dxD"] / V_TOT),
        reach_min_advance_vs_S0_y30_m=float(dy[-1, reach].min()),
        # erosion beyond target reach
        max_retreat_outside_reach_vs_S0_m=float(max(0.0, -dy[:, ~reach].min())),
        max_retreat_outside_reach_vs_2026_y30_m=float(max(0.0, -y[-1, ~reach].min())),
        peak_change_vs_S0_m=float(np.abs(dy).max()),
        detectable_by_A2=bool(np.abs(dy).max() > DETECTION_THRESHOLD_M),
        budget_residual_rel=max(abs(r) for r in m.ledger.residuals) / (
            abs(m.total_initial) + m.ledger.dredging + abs(m.ledger.updrift_net) + m.ledger.offshore),
    )
    return out


def main(outdir: Path):
    outdir.mkdir(parents=True, exist_ok=True)
    rows = []
    for (sl_name, sl), Qmax, D, share, bruun in itertools.product(
            SEA_LEVEL.items(), QMAX, D_ACTIVE, HIGH_SHARE, BRUUN):
        params = dict(sea_level=sl_name, sea_level_2100_m=sl, Qmax_m3_per_yr=Qmax,
                      D_active_m=D, high_angle_share=share, bruun_factor=bruun, V_tot_m3=V_TOT)
        base = run("S0", Qmax, D, share, sl, bruun)
        rows.append(row("S0", base, base, params))
        for sc in ("S1", "S2a", "S2b"):
            rows.append(row(sc, run(sc, Qmax, D, share, sl, bruun), base, params))
    write_csv(outdir / "A0_v0.2_runs.csv", rows)
    write_csv(outdir / "A0_v0.2_summary.csv", summarise(rows))
    write_csv(outdir / "A0_v0.2_grid_refinement.csv", refinement())
    return rows


SUMMARY_METRICS = ["reach_min_shoreline_change_y30_m", "reach_years_at_or_seaward_of_2026",
                   "reach_beach_dune_storage_change_y30_m3", "retained_fraction_reach_y30",
                   "max_retreat_outside_reach_vs_S0_m", "max_retreat_outside_reach_vs_2026_y30_m"]


def summarise(rows):
    out = []
    keys = sorted({(r["sea_level"], r["high_angle_share"], r["scenario"]) for r in rows})
    for sl, s, sc in keys:
        grp = [r for r in rows if (r["sea_level"], r["high_angle_share"], r["scenario"]) == (sl, s, sc)]
        ok = [r for r in grp if r["status"] == "ok"]
        d = dict(label=LABEL, sea_level=sl, high_angle_share=s, scenario=sc,
                 n_runs=len(grp), n_valid=len(ok))
        for k in SUMMARY_METRICS:
            vals = [r[k] for r in ok if k in r]
            d[k + "_min"] = min(vals) if vals else ""
            d[k + "_max"] = max(vals) if vals else ""
        out.append(d)
    return out


def refinement():
    out = []
    for Qmax, D, share in itertools.product([10e3, 300e3], [6.0, 10.0], [0.0, 0.5]):
        for dx in (50.0, 25.0):
            base = run("S0", Qmax, D, share, 0.87, 25.0, dx=dx)
            for sc in ("S1", "S2a"):
                r = row(sc, run(sc, Qmax, D, share, 0.87, 25.0, dx=dx), base,
                        dict(Qmax_m3_per_yr=Qmax, D_active_m=D, high_angle_share=share, dx_m=dx))
                out.append({k: r.get(k, "") for k in ("label", "scenario", "Qmax_m3_per_yr", "D_active_m",
                            "high_angle_share", "dx_m", "status", "retained_fraction_reach_y30",
                            "max_retreat_outside_reach_vs_S0_m")})
    return out


def write_csv(path, rows):
    keys = []
    for r in rows:
        for k in r:
            if k not in keys:
                keys.append(k)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        for r in rows:
            w.writerow({k: (f"{v:.6g}" if isinstance(v, float) else v) for k, v in r.items()})


if __name__ == "__main__":
    main(Path(__file__).resolve().parents[1] / "results")
