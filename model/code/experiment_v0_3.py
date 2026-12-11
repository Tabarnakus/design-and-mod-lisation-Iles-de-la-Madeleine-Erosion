"""
A0 model v0.3 — EXPLORATORY run table at local sand-supply scale.

Scale update (integrator, from A4 round 3, 2026-12-10):
- DFO fishing harbours, all combined: ~25,500-45,000 m3/yr (2020-21 to 2022-23;
  media table, level C, partially cross-checked).
- Grande-Entree channel (Mines Seleine): ~200,000 m3 per campaign; in 2014 only
  108,875 m3 of sand was reusable after 78,000 m3 of capped fines (BAPE PR5.1.1, A).
- Large placements: 100,000-250,000 m3, not Bacton / Sand Engine scale.
- Legal: urgent Route 199 works exempt (decree 1661-2023); annual recharges under
  authorization 3216-02-086. A planned large deposit likely needs the full
  procedure -> recorded as a TIME COST in the description, NOT a model input.

Scenario families (equal total volume within each family, 30-year horizon):
- GE  (Grande-Entree campaign): one placement of V at year 0, V in
  {108,875 (2014 reusable, A), 200,000 (per campaign, A)}, updrift (GE-up)
  or in reach (GE-in), vs the same V split into 30 annual placements (GE-ann).
- SP  (stockpiled harbour sand): annual supply q in {25,500, 45,000} m3/yr (C).
  Stockpile N years, place N*q at the end of each N-year period (years N, 2N, ..),
  N in {3, 5, 10}; updrift (SP-up) or in reach (SP-in). Compared with q placed
  every year in the reach (SP-ann). Totals are equal (30 q) because N divides 30.
  Rows report whether N*q falls in the 100,000-250,000 m3 range set by the integrator.
- ASSUMPTION: all harbour sand goes to this one reach (upper bound for the reach).

Physics, inputs and other assumptions: as v0.2 (code/experiment_v0_2.py header).
Every row is labelled "exploratory".
"""
from __future__ import annotations

import csv
import itertools
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import experiment_v0_2 as v2  # noqa: E402
from bilan_sable import Model  # noqa: E402

VERSION = "0.3"
LABEL = "exploratory"
GE_VOLUMES = {"GE-2014-reusable": 108_875.0, "GE-campaign": 200_000.0}
HARBOUR_Q = [25_500.0, 45_000.0]
STOCKPILE_N = [3, 5, 10]
SCALE_RANGE = (100_000.0, 250_000.0)
HIGH_SHARE = [0.0, 0.25]          # s = 0.5 unresolved in v0.2 -> not rerun


def run(placements, Qmax, D, share, sl, bruun, dx=50.0):
    """placements: list of (year, footprint_key, volume_m3); year 0 = start."""
    n, x, reach, W = v2.geometry(dx)
    p = v2.make_params(n, dx, Qmax, D, share, sl, bruun)
    m = Model(p, np.zeros(n), np.zeros(n), np.zeros(n))
    spy = max(1, math.ceil(1.0 / m.stable_dt()))
    dt = 1.0 / spy
    n_steps = int(round(v2.HORIZON_YR / dt))
    sched = {}
    for year, key, vol in placements:
        # clamp to the last step so that a placement at the horizon is applied
        # (bug found 2026-12-10: year-30 stockpile placements were dropped)
        k = min(int(round(year * spy)), n_steps - 1)
        w = W[key]
        d = sched.setdefault(k, {})
        for i in np.where(w > 0)[0]:
            d[int(i)] = d.get(int(i), 0.0) + vol * w[i]
    hist_y, hist_store, min_nd = [], [], np.inf
    with np.errstate(all="ignore"):
        for k in range(n_steps):
            m.step(dt, sched.get(k))
            min_nd = min(min_nd, v2.net_diffusivity_min(m))
            if not np.all(np.isfinite(m.y)):
                return dict(ok=False, min_nd=-np.inf)
            if (k + 1) % spy == 0:
                hist_y.append(m.y.copy())
                hist_store.append(m.beach[reach].sum() + m.dune[reach].sum())
    return dict(ok=True, reach=reach, model=m, hist_y=np.array(hist_y),
                hist_store=np.array(hist_store), min_nd=min_nd, dxD=dx * D)


def annual(total, key="S1"):
    return [(yr, key, total / 30.0) for yr in range(30)]


def stockpile_schedule(q, N, key):
    # placements at the end of each N-year period, years N, 2N, ..., 30.
    # The final one (year 30) falls at the horizon: it is placed but has had no
    # time to act; that is the real cost of stockpiling and is kept on purpose.
    yrs = list(range(N, 31, N))
    return [(y, key, q * N) for y in yrs]


def families():
    out = []
    for name, V in GE_VOLUMES.items():
        out.append(dict(family="GE", source=name, total_m3=V, placement_m3=V, stockpile_years=0,
                        scenario="GE-up", placements=[(0, "S2a", V)]))
        out.append(dict(family="GE", source=name, total_m3=V, placement_m3=V, stockpile_years=0,
                        scenario="GE-in", placements=[(0, "S2b", V)]))
        out.append(dict(family="GE", source=name, total_m3=V, placement_m3=V / 30, stockpile_years=0,
                        scenario="GE-ann", placements=annual(V)))
    for q in HARBOUR_Q:
        tot = 30 * q
        out.append(dict(family="SP", source=f"harbour-q{int(q)}", total_m3=tot, placement_m3=q,
                        stockpile_years=1, scenario="SP-ann", placements=annual(tot)))
        for N in STOCKPILE_N:
            for sc, key in (("SP-up", "S2a"), ("SP-in", "S2b")):
                out.append(dict(family="SP", source=f"harbour-q{int(q)}", total_m3=tot,
                                placement_m3=q * N, stockpile_years=N, scenario=sc,
                                placements=stockpile_schedule(q, N, key)))
    for f in out:
        f["in_integrator_scale_range"] = (SCALE_RANGE[0] <= f["placement_m3"] <= SCALE_RANGE[1]) \
            if f["scenario"] not in ("GE-ann", "SP-ann") else ""
    return out


def metrics(res, base, total):
    if not (res["ok"] and base["ok"]) or min(res["min_nd"], base["min_nd"]) < 0:
        return dict(status="INVALID: net local diffusivity < 0 (anti-diffusive, ill-posed)")
    reach = res["reach"]
    y, y0 = res["hist_y"], base["hist_y"]
    dy = y - y0
    m = res["model"]
    min_abs = y[:, reach].min(axis=1)
    min_adv = dy[:, reach].min(axis=1)
    return dict(
        status="ok",
        deposited_m3=float(m.ledger.dredging),
        retained_fraction_reach_y30=float(dy[-1, reach].sum() * res["dxD"] / total),
        time_mean_min_advance_vs_S0_reach_m=float(min_adv.mean()),
        years_reach_fully_advanced_vs_S0=int((min_adv > 0).sum()),
        reach_min_shoreline_change_y30_m=float(min_abs[-1]),
        reach_years_at_or_seaward_of_2026=int((min_abs >= 0).sum()),
        reach_beach_dune_storage_change_y30_m3=float(res["hist_store"][-1]),
        max_retreat_outside_reach_vs_S0_m=float(max(0.0, -dy[:, ~reach].min())),
        peak_change_vs_S0_m=float(np.abs(dy).max()),
        detectable_by_A2=bool(np.abs(dy).max() > v2.DETECTION_THRESHOLD_M),
        budget_residual_rel=max(abs(r) for r in m.ledger.residuals) / (
            abs(m.total_initial) + m.ledger.dredging + abs(m.ledger.updrift_net) + m.ledger.offshore),
    )


def main(outdir: Path):
    outdir.mkdir(parents=True, exist_ok=True)
    fams = families()
    rows = []
    for (sl_name, sl), Qmax, D, share, bruun in itertools.product(
            v2.SEA_LEVEL.items(), v2.QMAX, v2.D_ACTIVE, HIGH_SHARE, v2.BRUUN):
        base = run([], Qmax, D, share, sl, bruun)
        common = dict(label=LABEL, model_version=VERSION, sea_level=sl_name, sea_level_2100_m=sl,
                      Qmax_m3_per_yr=Qmax, D_active_m=D, high_angle_share=share, bruun_factor=bruun)
        rows.append(dict(**common, family="S0", scenario="S0", **metrics(base, base, 1.0)))
        for f in fams:
            res = run(f["placements"], Qmax, D, share, sl, bruun)
            meta = {k: f[k] for k in ("family", "source", "scenario", "total_m3", "placement_m3",
                                      "stockpile_years", "in_integrator_scale_range")}
            rows.append(dict(**common, **meta, **metrics(res, base, f["total_m3"])))
    v2.write_csv(outdir / "A0_v0.3_runs.csv", rows)
    v2.write_csv(outdir / "A0_v0.3_summary.csv", summarise(rows))
    return rows


KEYS = ["retained_fraction_reach_y30", "time_mean_min_advance_vs_S0_reach_m",
        "years_reach_fully_advanced_vs_S0", "reach_years_at_or_seaward_of_2026",
        "reach_min_shoreline_change_y30_m", "max_retreat_outside_reach_vs_S0_m"]


def summarise(rows):
    groups = {}
    for r in rows:
        if r["scenario"] == "S0":
            continue
        k = (r["family"], r["source"], r["scenario"], r["stockpile_years"], r["high_angle_share"])
        groups.setdefault(k, []).append(r)
    out = []
    for (fam, src, sc, N, s), g in sorted(groups.items(), key=lambda kv: tuple(map(str, kv[0]))):
        ok = [r for r in g if r["status"] == "ok"]
        d = dict(label=LABEL, family=fam, source=src, scenario=sc, stockpile_years=N,
                 high_angle_share=s, placement_m3=g[0]["placement_m3"], total_m3=g[0]["total_m3"],
                 in_integrator_scale_range=g[0]["in_integrator_scale_range"],
                 n_runs=len(g), n_valid=len(ok))
        for k in KEYS:
            v = [r[k] for r in ok]
            d[k + "_min"] = min(v) if v else ""
            d[k + "_max"] = max(v) if v else ""
        out.append(d)
    return out


if __name__ == "__main__":
    main(Path(__file__).resolve().parents[1] / "results")
