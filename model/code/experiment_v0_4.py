"""
A0 model v0.4 — EXPLORATORY. Round 4 (integrator, 2026-12-10).

1. Conflict C-A0-1: model predicts a detectable advance after a 110,000 m3
   in-reach placement; A2 sees no change beyond +/-12.3 m at Pointe-aux-Loups
   (2020/2022 -> 2026). Candidate causes tested on the 110,000 m3 in-reach case:
   (a) only part of the volume on the active beach (~19,000 t in tubes, the rest
       partly in the dune core): f_active in {1.0, 0.6, 0.45, 0.3}; the non-active
       part goes to the dune stock (inactive, still counted in the budget);
   (b) cross-shore loss offshore faster than expected (CFIM 2024, level C):
       first-order loss k in {0, 0.1, 0.2, 0.4} /yr on sand seaward of the 2026
       line (assumption: functional form and k values);
   (c) higher background retreat {0.34 (V), 0.98 (2060 probable, V)} m/yr and
       larger active depth D in {6, 10, 15} m (15 m = assumption).
   Consistency window: placement at year 1 (2023), observation at year 4 (2026)
   relative to year 0 (2022). Consistent if max |change| in the reach <= 12.3 m
   (strict) and, separately, if |mean change| <= 12.3 m (lenient).
2. Downdrift barrier (headland / groyne) at the downdrift end of the reach,
   bypass fraction in {0, 0.5}: shows where an updrift feeder can work.
3. Route 199 shoulder sand ~2,500 m3/yr (5,000 t), reused at Dune du Nord
   (GHD 2016, level B, ministry staff communication) -> aeolian loss to the road
   account along the reach: {0, 2.5, 5.0} m3/m/yr (2.5 = all 2,500 m3/yr over the
   1 km reach, an upper bound per metre; 5.0 = x2 stress test).

All runs are labelled "exploratory". Predictions frozen in v0.1 are unchanged.
Settings that make the model consistent with A2 are CONDITIONED on data already
seen; they are not a validation.
"""
from __future__ import annotations

import itertools
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import experiment_v0_2 as v2  # noqa: E402
from bilan_sable import Model  # noqa: E402

VERSION = "0.4"
LABEL = "exploratory"
THRESH = v2.DETECTION_THRESHOLD_M
V_CASE = 110_000.0

F_ACTIVE = [1.0, 0.6, 0.45, 0.3]
K_CROSS = [0.0, 0.1, 0.2, 0.4]
BACKGROUND = [0.34, 0.98]
D_RANGE = [6.0, 10.0, 15.0]
SHARE = [0.0, 0.25]
BRUUN = [25.0, 100.0]


class ModelV4(Model):
    """Core model + barrier, placement cross-shore loss, reach-only aeolian loss.
    Every extra flux is booked in the ledger, so the budget stays closed."""

    def __init__(self, p, y0, dune0, near0, barrier_face=None, bypass=1.0,
                 k_cross=0.0, aeolian_per_node=None):
        super().__init__(p, y0, dune0, near0)
        self.barrier_face, self.bypass = barrier_face, bypass
        self.k_cross = k_cross
        self.aeolian = np.zeros(len(y0)) if aeolian_per_node is None else aeolian_per_node

    def face_transport(self):
        Q = super().face_transport()
        if self.barrier_face is not None:
            # the structure, not the local shoreline angle, sets transport here:
            # bypass fraction of the transport arriving from updrift (>= 0)
            b = self.barrier_face
            Q[b] = self.bypass * max(Q[b - 1], 0.0)
        return Q

    def net_diffusivity_min(self):
        """As v0.2, but the barrier face is excluded (transport there is imposed)."""
        c = self.p.climate
        alpha = np.degrees(np.arctan(np.diff(self.y) / self.p.dx))
        phi = c.angles_deg[:, None] - alpha[None, :]
        nd = (c.weights[:, None] * np.cos(2 * np.radians(phi))).sum(axis=0)
        if self.barrier_face is not None:
            nd = np.delete(nd, self.barrier_face - 1)    # diff index j <-> face j + 1
        return float(nd.min())

    def step(self, dt, deposits=None, dune_deposits=None):
        if dune_deposits:
            for i, v in dune_deposits.items():
                self.dune[i] += v
                self.ledger.dredging += v
        super().step(dt, deposits)
        L = self.ledger
        if self.k_cross > 0:
            f = self.k_cross * dt * np.maximum(self.beach, 0.0)
            self.beach -= f
            L.offshore += math.fsum(f)
        if np.any(self.aeolian > 0):
            f = self.aeolian * self.p.dx * dt
            self.beach -= f
            L.road += math.fsum(f)
        L.residuals[-1] = self.residual()


def run(cfg, placements, horizon=30.0, dx=50.0):
    """cfg keys: Qmax, D, share, sl, bruun, bg, f_active, k, bypass, aeolian.
    placements: list of (year, footprint_key, volume)."""
    n, x, reach, W = v2.geometry(dx)
    p = v2.make_params(n, dx, cfg["Qmax"], cfg["D"], cfg["share"], cfg["sl"], cfg["bruun"])
    p.offshore_loss_rate = cfg["bg"] * cfg["D"]
    barrier = None
    if cfg.get("bypass") is not None:
        barrier = int(np.where(reach)[0][-1] + 1)        # face at downdrift end of reach
    aeo = np.where(reach, cfg.get("aeolian", 0.0), 0.0)
    m = ModelV4(p, np.zeros(n), np.zeros(n), np.zeros(n), barrier_face=barrier,
                bypass=cfg.get("bypass") if barrier is not None else 1.0,
                k_cross=cfg.get("k", 0.0), aeolian_per_node=aeo)
    spy = max(1, math.ceil(1.0 / m.stable_dt()))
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
                hist_store=np.array(hist_store), min_nd=min_nd, dxD=dx * cfg["D"],
                barrier=barrier)


def valid(*res):
    return all(r["ok"] for r in res) and min(r["min_nd"] for r in res) >= 0


def residual_rel(m):
    return max(abs(r) for r in m.ledger.residuals) / (
        abs(m.total_initial) + m.ledger.dredging + abs(m.ledger.updrift_net) + m.ledger.offshore + m.ledger.road)


# ---------------------------------------------------------------- part 1
def consistency_rows():
    rows = []
    for Qmax, D, share, bruun, bg, fa, k in itertools.product(
            v2.QMAX, D_RANGE, SHARE, BRUUN, BACKGROUND, F_ACTIVE, K_CROSS):
        cfg = dict(Qmax=Qmax, D=D, share=share, sl=0.87, bruun=bruun, bg=bg, f_active=fa, k=k)
        r = run(cfg, [(1, "S2b", V_CASE)], horizon=4.0)
        row = dict(label=LABEL, model_version=VERSION, Qmax_m3_per_yr=Qmax, D_active_m=D,
                   high_angle_share=share, bruun_factor=bruun, background_retreat_m_per_yr=bg,
                   f_active=fa, k_cross_per_yr=k, sea_level="SL-0.87")
        if not valid(r):
            row["status"] = "INVALID: net local diffusivity < 0"
        else:
            dy = (r["hist_y"][4] - r["hist_y"][0])[r["reach"]]
            row.update(status="ok", reach_mean_change_2022_2026_m=float(dy.mean()),
                       reach_max_abs_change_2022_2026_m=float(np.abs(dy).max()),
                       consistent_strict=bool(np.abs(dy).max() <= THRESH),
                       consistent_lenient=bool(abs(dy.mean()) <= THRESH),
                       sign_matches_A2_retreat=bool(dy.mean() < 0),
                       budget_residual_rel=residual_rel(r["model"]))
        rows.append(row)
    return rows


# ---------------------------------------------------------------- comparisons
def compare(cfg, scen, total):
    """30-year runs: scenario metrics vs S0 under identical cfg."""
    base = run(cfg, [])
    out = {}
    for name, pl in scen.items():
        r = run(cfg, pl)
        if not valid(r, base):
            out[name] = None
            continue
        reach = r["reach"]
        dy = r["hist_y"] - base["hist_y"]
        out[name] = dict(
            retained_fraction_reach_y30=float(dy[-1, reach].sum() * r["dxD"] / total),
            time_mean_min_advance_vs_S0_reach_m=float(dy[1:, reach].min(axis=1).mean()),
            reach_years_at_or_seaward_of_2026=int((r["hist_y"][1:, reach].min(axis=1) >= 0).sum()),
            reach_beach_dune_storage_change_y30_m3=float(r["hist_store"][-1]),
            max_retreat_outside_reach_vs_S0_m=float(max(0.0, -dy[:, ~reach].min())),
            road_removed_m3=float(r["model"].ledger.road),
            budget_residual_rel=residual_rel(r["model"]))
    return out


SCEN_110 = {"S1": [(yr, "S1", V_CASE / 30) for yr in range(30)],
            "S2a": [(0, "S2a", V_CASE)], "S2b": [(0, "S2b", V_CASE)]}
SCEN_GE = {"GE-ann": [(yr, "S1", 200_000.0 / 30) for yr in range(30)],
           "GE-up": [(0, "S2a", 200_000.0)], "GE-in": [(0, "S2b", 200_000.0)]}


def comparison_rows(settings, tag):
    rows = []
    for cfg in settings:
        for fam, scen, tot in (("110k", SCEN_110, V_CASE), ("GE-campaign", SCEN_GE, 200_000.0)):
            res = compare(cfg, scen, tot)
            for name, met in res.items():
                row = dict(label=LABEL, model_version=VERSION, setting_set=tag, family=fam, scenario=name,
                           **{f"cfg_{k}": v for k, v in cfg.items()})
                row.update(status="ok", **met) if met else row.update(status="INVALID")
                rows.append(row)
    return rows


def barrier_rows():
    rows = []
    for Qmax, D, bypass in itertools.product(v2.QMAX, [6.0, 10.0], [None, 0.0, 0.5]):
        cfg = dict(Qmax=Qmax, D=D, share=0.0, sl=0.87, bruun=25.0, bg=0.34, f_active=1.0, k=0.0,
                   bypass=bypass)
        res = compare(cfg, SCEN_110, V_CASE)
        for name, met in res.items():
            row = dict(label=LABEL, model_version=VERSION, Qmax_m3_per_yr=Qmax, D_active_m=D,
                       barrier="none" if bypass is None else f"bypass {bypass}", scenario=name)
            row.update(status="ok", **met) if met else row.update(status="INVALID")
            rows.append(row)
    return rows


def aeolian_rows():
    rows = []
    for Qmax, D, aeo in itertools.product(v2.QMAX, [6.0, 10.0], [0.0, 2.5, 5.0]):
        cfg = dict(Qmax=Qmax, D=D, share=0.0, sl=0.87, bruun=25.0, bg=0.34, f_active=1.0, k=0.0,
                   aeolian=aeo)
        res = compare(cfg, SCEN_110, V_CASE)
        base = run(cfg, [])
        for name, met in res.items():
            row = dict(label=LABEL, model_version=VERSION, Qmax_m3_per_yr=Qmax, D_active_m=D,
                       aeolian_loss_m3_per_m_per_yr=aeo, scenario=name,
                       S0_reach_storage_change_y30_m3=float(base["hist_store"][-1]))
            row.update(status="ok", **met) if met else row.update(status="INVALID")
            rows.append(row)
    return rows


def main(outdir: Path, parts=("consistency", "barrier", "aeolian")):
    import pandas as pd
    outdir.mkdir(parents=True, exist_ok=True)
    if "barrier" in parts:
        pd.DataFrame(barrier_rows()).to_csv(outdir / "A0_v0.4_barrier.csv", index=False, float_format="%.6g")
    if "aeolian" in parts:
        pd.DataFrame(aeolian_rows()).to_csv(outdir / "A0_v0.4_aeolian_route199.csv", index=False,
                                            float_format="%.6g")
    if "consistency" not in parts:
        return
    cons = pd.DataFrame(consistency_rows())
    cons.to_csv(outdir / "A0_v0.4_C-A0-1_consistency.csv", index=False, float_format="%.6g")
    # settings consistent (strict) -> rerun the conclusions under them
    ok = cons[(cons.status == "ok") & (cons.consistent_strict == True)]  # noqa: E712
    settings = [dict(Qmax=r.Qmax_m3_per_yr, D=r.D_active_m, share=r.high_angle_share, sl=0.87,
                     bruun=r.bruun_factor, bg=r.background_retreat_m_per_yr, f_active=r.f_active,
                     k=r.k_cross_per_yr) for r in ok.itertuples()]
    pd.DataFrame(comparison_rows(settings, "consistent_strict")).to_csv(
        outdir / "A0_v0.4_conclusions_under_consistent_settings.csv", index=False, float_format="%.6g")


if __name__ == "__main__":
    main(Path(__file__).resolve().parents[1] / "results", tuple(sys.argv[1:]) or
         ("consistency", "barrier", "aeolian"))
