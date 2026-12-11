"""
A0 core experiment (EXPLORATORY): one large placement vs repeated small
placements at equal total volume, same waves / ice / sea level.

Status: EXPLORATORY. No calibration against measured volumes is possible with
open data (integrator handoff 2026-12-10, items 1 and 9).

Inputs from the handoff (A0_INPUTS_from_integrator_2026-12-10.md):
- Total volume V_tot = 110,000 m³: midpoint of the 100,000-120,000 m³ planned
  placement at Pointe-aux-Loups (section 5, NV). 100k and 120k run as checks.
- Drift direction south -> north at Pointe-aux-Loups (section 4, NV): +x.
- No reliable ice protection (section 8): f_ice = 0.
- Background retreat -0.34 m/yr, tombolo / barrier, 1963-2008 (section 3, V).
- Target reach length 1,000 m: "more than one kilometre" (brief) -> lower bound.

ASSUMPTIONS (labelled, not data):
- Qmax (drift rate at 45°): introuvable -> sensitivity {10k, 30k, 100k, 300k} m³/yr.
- D_active (berm + depth of closure): introuvable -> sensitivity {6, 10} m.
- Wave angle: share > 45° introuvable -> 25° (low angle) runnable; 60° (high
  angle) attempted and flagged.
- Placement footprint: cosine bell (Hann) shape, 800 m long for the single
  deposit and the full 1,000 m reach for repeated deposits. A rectangular block
  creates shoreline steps whose local angle exceeds 45 deg and triggers a
  spurious high-angle instability (found in the first run on 2026-12-10).
- Horizon: 30 years from 2026.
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

DETECTION_THRESHOLD_M = 12.3  # A2 round 2, two-date Sentinel-2 (handoff section 6)
BACKGROUND_RETREAT = 0.34     # m/yr, tombolo / barrier (handoff section 3, V)
HORIZON_YR = 30.0
DOMAIN_M = 8000.0
REACH_M = 1000.0
PLACEMENT_M = 800.0


def hann(x, start, length):
    u = (x - start) / length
    w = np.where((u >= 0) & (u <= 1), np.sin(np.pi * u) ** 2, 0.0)
    return w / w.sum()


def geometry(dx: float):
    n = int(DOMAIN_M / dx)
    x = (np.arange(n) + 0.5) * dx
    r0 = DOMAIN_M / 2 - REACH_M / 2
    reach = (x >= r0) & (x < r0 + REACH_M)
    w_reach = hann(x, r0, REACH_M)                    # S1: repeated, over the reach
    w_up = hann(x, r0 - PLACEMENT_M, PLACEMENT_M)     # S2a: just south (updrift) of reach
    w_in = hann(x, r0, PLACEMENT_M)                   # S2b: upstream part of reach
    return n, x, reach, w_reach, w_up, w_in


def make_params(n, dx, Qmax, D, angle):
    c = WaveClimate([angle], [1.0])
    q_eq = Qmax * float(np.sin(2 * np.radians(angle)))   # straight-coast transport
    return Params(
        dx=dx, D_active=D, Qmax=Qmax, climate=c, Q_updrift=q_eq,
        width_ref=np.full(n, 1e6), width_min_aeolian=0.0,
        aeolian_rate=0.0, trap_natural=0.0, trap_fenced=0.0,   # aeolian: no data
        fence=np.zeros(n, bool),
        offshore_loss_rate=BACKGROUND_RETREAT * D,             # uniform background sink
        dune_to_beach_rate=0.0, f_ice=0.0,
        sea_level_rate=0.0, bruun_factor=0.0,                  # see sea-level table
    )


def schedule(scenario, n_steps, dt, V_tot, weights):
    """Deposit schedule {step: {node: m³}}. weights sum to 1."""
    nodes = np.where(weights > 0)[0]
    if scenario == "S0":
        return {}
    if scenario in ("S2a", "S2b"):
        return {0: {int(i): V_tot * weights[i] for i in nodes}}
    if scenario == "S1":
        per_year = V_tot / HORIZON_YR
        steps_per_year = int(round(1.0 / dt))
        return {k * steps_per_year: {int(i): per_year * weights[i] for i in nodes}
                for k in range(int(HORIZON_YR)) if k * steps_per_year < n_steps}
    raise ValueError(scenario)


def run(scenario, Qmax, D, angle, V_tot, dx=50.0, refine=1):
    dx = dx / refine
    n, x, reach, w_reach, w_up, w_in = geometry(dx)
    p = make_params(n, dx, Qmax, D, angle)
    m = Model(p, np.zeros(n), np.zeros(n), np.zeros(n))
    # dt: stable step, rounded so that one year is an integer number of steps
    steps_per_year = max(1, math.ceil(1.0 / (m.stable_dt() / refine)))
    dt = 1.0 / steps_per_year
    n_steps = int(round(HORIZON_YR / dt))
    weights = {"S0": w_reach, "S1": w_reach, "S2a": w_up, "S2b": w_in}[scenario]
    sched = schedule(scenario, n_steps, dt, V_tot, weights)
    hist_y, hist_t = [], []
    max_local_angle = 0.0
    with np.errstate(all="ignore"):
        for k in range(n_steps):
            m.step(dt, sched.get(k))
            alpha = np.degrees(np.arctan(np.diff(m.y) / dx))
            max_local_angle = max(max_local_angle, float(np.abs(angle - alpha).max()))
            if (k + 1) % steps_per_year == 0:
                hist_y.append(m.y.copy()); hist_t.append(m.t)
            if not np.all(np.isfinite(m.y)):
                return dict(ok=False, x=x, reach=reach, model=m, hist_y=hist_y,
                            hist_t=hist_t, max_local_angle=max_local_angle)
    return dict(ok=True, x=x, reach=reach, model=m, hist_y=np.array(hist_y),
                hist_t=np.array(hist_t), deposited=m.ledger.dredging,
                max_local_angle=max_local_angle)


def metrics(res, base, V_tot):
    """Compare a scenario run with its S0 run (same parameters)."""
    if not (res["ok"] and base["ok"]):
        return dict(status="INVALID: numerical blow-up")
    if max(res["max_local_angle"], base["max_local_angle"]) > 45.0:
        return dict(status="INVALID: local wave angle > 45 deg (anti-diffusive, ill-posed in v0)",
                    max_local_angle_deg=round(max(res["max_local_angle"], base["max_local_angle"]), 1))
    m, m0 = res["model"], base["model"]
    reach = res["reach"]
    dV = m.beach - m0.beach
    dy_hist = res["hist_y"] - base["hist_y"]                # yearly, m
    min_dy_reach = dy_hist[:, reach].min(axis=1)
    outside = ~reach
    dy_end = dy_hist[-1]
    dxD = m.p.dx * m.p.D_active
    ret = {f"retained_fraction_reach_year{k}": float(dy_hist[k - 1, reach].sum() * dxD / V_tot)
           for k in (3, 10)}
    scale = abs(m.total_initial) + m.ledger.dredging + abs(m.ledger.updrift_net) + m.ledger.offshore
    return dict(
        status="ok",
        max_local_angle_deg=round(res["max_local_angle"], 1),
        **ret,
        retained_fraction_reach_30y=dV[reach].sum() / V_tot,
        mean_over_time_min_dy_reach_m=float(min_dy_reach.mean()),
        end_min_dy_reach_m=float(min_dy_reach[-1]),
        years_reach_fully_advanced=int((min_dy_reach > 0).sum()),
        max_retreat_outside_reach_m=float(-min(0.0, dy_end[outside].min())),
        max_abs_dy_any_time_m=float(np.abs(dy_hist).max()),
        detectable_by_A2=bool(np.abs(dy_hist).max() > DETECTION_THRESHOLD_M),
        budget_residual_rel=max(abs(r) for r in m.ledger.residuals) / scale,
    )


def main(outdir: Path):
    outdir.mkdir(parents=True, exist_ok=True)
    rows = []
    grid = list(itertools.product([10e3, 30e3, 100e3, 300e3], [6.0, 10.0], [25.0, 60.0]))
    for Qmax, D, angle in grid:
        base = run("S0", Qmax, D, angle, 110e3)
        for sc in ("S1", "S2a", "S2b"):
            res = run(sc, Qmax, D, angle, 110e3)
            met = metrics(res, base, 110e3)
            rows.append(dict(scenario=sc, Qmax_m3_per_yr=Qmax, D_active_m=D,
                             wave_angle_deg=angle, V_tot_m3=110e3, **met))
    # volume checks (one central combination)
    for V in (100e3, 120e3):
        base = run("S0", 30e3, 6.0, 25.0, V)
        for sc in ("S1", "S2a", "S2b"):
            rows.append(dict(scenario=sc, Qmax_m3_per_yr=30e3, D_active_m=6.0,
                             wave_angle_deg=25.0, V_tot_m3=V,
                             **metrics(run(sc, 30e3, 6.0, 25.0, V), base, V)))
    # grid refinement check (dx/2) on low-angle runs
    ref_rows = []
    for Qmax, D in itertools.product([10e3, 300e3], [6.0, 10.0]):
        for refine in (1, 2):
            base = run("S0", Qmax, D, 25.0, 110e3, refine=refine)
            for sc in ("S1", "S2a", "S2b"):
                met = metrics(run(sc, Qmax, D, 25.0, 110e3, refine=refine), base, 110e3)
                ref_rows.append(dict(scenario=sc, Qmax_m3_per_yr=Qmax, D_active_m=D,
                                     wave_angle_deg=25.0, dx_m=50.0 / refine, status=met["status"],
                                     retained_fraction_reach_30y=met.get("retained_fraction_reach_30y"),
                                     max_retreat_outside_reach_m=met.get("max_retreat_outside_reach_m")))
    write_csv(outdir / "A0_runs.csv", rows)
    write_csv(outdir / "A0_grid_refinement.csv", ref_rows)
    write_csv(outdir / "A0_sea_level_2056.csv", sea_level_rows())
    write_csv(outdir / "A0_cost_labels.csv", cost_rows())
    return rows, ref_rows


def sea_level_rows():
    """Rise 2026-2056 under a linear-to-2100 assumption (baseline year of the
    2100 values not given in the handoff -> labelled assumption)."""
    out = []
    for name, v in (("SSP5-8.5 Cap-aux-Meules (B, V)", 0.87),
                    ("High scenario, low end (A, V)", 1.41),
                    ("High scenario, high end (A, V)", 1.60)):
        rate = v / (2100 - 2026)
        out.append(dict(scenario=name, rise_by_2100_m=v,
                        assumed_linear_rate_m_per_yr=round(rate, 5),
                        rise_2026_2056_m=round(rate * HORIZON_YR, 3),
                        shoreline_recession_m="Bruun factor x rise; active slope introuvable",
                        effect_on_S_minus_S0_metrics="none (uniform sink cancels; see test)"))
    return out


def cost_rows():
    return [
        dict(item="Pointe-aux-Loups", amount_CAD=37.3e6, amount_type="announced (V)",
             divisor="planned placement 110,000 m³ (NV, midpoint)",
             value=round(37.3e6 / 110e3), unit="CAD per m³ placed",
             note="whole project incl. tubes and other works; not sand cost alone"),
        dict(item="Pointe-aux-Loups", amount_CAD=37.3e6, amount_type="announced (V)",
             divisor="reach length 1,000 m (lower bound of 'more than 1 km')",
             value=round(37.3e6 / 1000), unit="CAD per m of shore (upper bound)",
             note="per year of protection: not computable (no years-to-threshold without initial width and minimum width)"),
    ]


def write_csv(path: Path, rows):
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
