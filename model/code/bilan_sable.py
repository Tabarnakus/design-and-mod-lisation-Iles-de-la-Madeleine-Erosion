"""
A0 model — cell-based sand budget + shoreline (one-line) model.

Branch A0, Îles-de-la-Madeleine project. Version 0 (structure, before data).

PRINCIPLE
- The coast is discretised into N alongshore nodes (spacing dx, m). Sediment
  cells are groups of nodes.
- Each node carries three stocks (m³): beach (relative to a reference line,
  may be negative), dune (>= 0), nearshore (relative).
- Five external accounts: updrift inflow, downdrift outflow, dredged
  deposits, offshore losses, sand removed from the road.
- Every change goes through a named flux recorded in the ledger. The budget
  is checked at every step:
      sum(stocks) - initial = updrift_net - downdrift_net + dredging - offshore - road
- NO default physical values. Every parameter must be supplied explicitly
  with its source (or declared unconstrained).

Units: m, m³, years. Angles in degrees, measured from the reference shore
normal; positive = wave pushing sand towards +x.
"""
from __future__ import annotations

from dataclasses import dataclass, field
import math
import numpy as np


@dataclass
class WaveClimate:
    """Discrete wave climate: list of (angle_deg, weight). Weights sum to 1."""
    angles_deg: np.ndarray
    weights: np.ndarray

    def __post_init__(self):
        self.angles_deg = np.asarray(self.angles_deg, dtype=float)
        self.weights = np.asarray(self.weights, dtype=float)
        if not math.isclose(self.weights.sum(), 1.0, rel_tol=1e-9):
            raise ValueError("Wave climate weights must sum to 1.")


@dataclass
class Params:
    """Physical parameters. No defaults: every value must be sourced."""
    dx: float                  # alongshore spacing (m)
    D_active: float            # active height = berm + depth of closure (m)
    Qmax: float                # maximum potential transport (m³/yr) at 45°
    climate: WaveClimate
    Q_updrift: float           # drift entering at the updrift boundary (m³/yr, signed)
    width_ref: np.ndarray      # beach width at y = 0, per node (m)
    width_min_aeolian: float   # width below which wind moves nothing (m)
    aeolian_rate: float        # aeolian flux beach -> backshore (m³/m/yr)
    trap_natural: float        # fraction of aeolian flux kept by the dune without fences
    trap_fenced: float         # fraction kept with fences + vegetation
    fence: np.ndarray          # boolean per node
    offshore_loss_rate: float  # storm loss beach -> offshore (m³/m/yr)
    dune_to_beach_rate: float  # storm feeding of the beach by the dune (m³/m/yr)
    f_ice: float               # fraction of the year when ice blocks waves (0-1)
    sea_level_rate: float      # relative sea-level rise (m/yr)
    bruun_factor: float        # retreat (m) per m of rise (≈ 1/active slope)


@dataclass
class Ledger:
    updrift_net: float = 0.0
    downdrift_net: float = 0.0
    dredging: float = 0.0
    offshore: float = 0.0
    road: float = 0.0
    residuals: list = field(default_factory=list)

    def external_net(self) -> float:
        return self.updrift_net - self.downdrift_net + self.dredging - self.offshore - self.road


class Model:
    def __init__(self, p: Params, y0: np.ndarray, dune0: np.ndarray, nearshore0: np.ndarray):
        self.p = p
        n = len(y0)
        for name, a in (("dune0", dune0), ("nearshore0", nearshore0),
                        ("width_ref", p.width_ref), ("fence", p.fence)):
            if len(a) != n:
                raise ValueError(f"{name} must have {n} values.")
        if np.any(np.asarray(dune0) < 0):
            raise ValueError("Dune stock cannot be negative.")
        self.beach = np.asarray(y0, float) * p.dx * p.D_active
        self.dune = np.asarray(dune0, float).copy()
        self.nearshore = np.asarray(nearshore0, float).copy()
        self.ledger = Ledger()
        self.total_initial = self._total()
        self.t = 0.0

    # --- state ---------------------------------------------------------
    def _total(self) -> float:
        return math.fsum(self.beach) + math.fsum(self.dune) + math.fsum(self.nearshore)

    @property
    def y(self) -> np.ndarray:
        return self.beach / (self.p.dx * self.p.D_active)

    def width(self) -> np.ndarray:
        return self.p.width_ref + self.y

    def residual(self) -> float:
        """Gap to the closed budget (m³). Must stay at rounding level."""
        return (self._total() - self.total_initial) - self.ledger.external_net()

    # --- longshore flux -------------------------------------------------
    def face_transport(self) -> np.ndarray:
        """Q at the N+1 faces (m³/yr). Face 0 imposed, face N zero-gradient."""
        p = self.p
        y = self.y
        alpha = np.degrees(np.arctan(np.diff(y) / p.dx))  # local orientation
        phi = p.climate.angles_deg[:, None] - alpha[None, :]
        q_int = (1 - p.f_ice) * p.Qmax * (
            p.climate.weights[:, None] * np.sin(2 * np.radians(phi))).sum(axis=0)
        Q = np.empty(len(y) + 1)
        Q[0] = p.Q_updrift
        Q[1:-1] = q_int
        Q[-1] = q_int[-1] if len(q_int) else p.Q_updrift
        return Q

    def stable_dt(self) -> float:
        """Stable explicit step (diffusion |ε|), with a 0.4 margin."""
        p = self.p
        eps = 2 * (1 - p.f_ice) * p.Qmax * np.abs(
            (p.climate.weights * np.cos(2 * np.radians(p.climate.angles_deg))).sum()) / p.D_active
        eps = max(eps, 1e-12)
        return 0.4 * p.dx ** 2 / eps

    # --- one step ---------------------------------------------------------
    def step(self, dt: float, deposits: dict[int, float] | None = None):
        p, L = self.p, self.ledger

        # 1. Longshore drift
        Q = self.face_transport()
        self.beach += (Q[:-1] - Q[1:]) * dt
        L.updrift_net += Q[0] * dt
        L.downdrift_net += Q[-1] * dt

        # 2. Dredged deposits (external source)
        if deposits:
            for i, v in deposits.items():
                self.beach[i] += v
                L.dredging += v

        # 3. Aeolian transport beach -> dune / road
        active = self.width() > p.width_min_aeolian
        f_aeo = np.where(active, p.aeolian_rate * p.dx * dt, 0.0)
        trap = np.where(p.fence, p.trap_fenced, p.trap_natural)
        to_dune = f_aeo * trap
        to_road = f_aeo - to_dune
        self.beach -= f_aeo
        self.dune += to_dune
        L.road += math.fsum(to_road)

        # 4. Storms: dune -> beach (natural cycle), capped at the stock
        f_db = np.minimum(self.dune, (1 - p.f_ice) * p.dune_to_beach_rate * p.dx * dt)
        self.dune -= f_db
        self.beach += f_db

        # 5. Storms: beach -> offshore (external loss)
        f_off = (1 - p.f_ice) * p.offshore_loss_rate * p.dx * dt
        self.beach -= f_off
        L.offshore += f_off * len(self.beach)

        # 6. Sea level (Bruun): beach -> nearshore (internal transfer)
        f_bruun = p.bruun_factor * p.sea_level_rate * dt * p.dx * p.D_active
        self.beach -= f_bruun
        self.nearshore += f_bruun

        self.t += dt
        L.residuals.append(self.residual())

    def run(self, duration: float, dt: float,
            schedule: dict[int, dict[int, float]] | None = None):
        """schedule: {step_index: {node: volume m³}}."""
        if dt > self.stable_dt():
            raise ValueError(f"dt={dt} > stable step {self.stable_dt():.4g} yr.")
        n = int(round(duration / dt))
        for k in range(n):
            self.step(dt, (schedule or {}).get(k))
        return self


# --- pass/fail criteria ------------------------------------------------
def years_to_threshold(width_history: list[np.ndarray], times: list[float],
                       zone: np.ndarray, width_min: float) -> float | None:
    """First time when the minimum width in the zone drops below the threshold."""
    for t, w in zip(times, width_history):
        if w[zone].min() < width_min:
            return t
    return None


def retained_fraction(beach_initial: np.ndarray, beach_final: np.ndarray,
                      cell: np.ndarray, deposited_volume: float) -> float:
    """Share of the deposited volume still in the cell (relative to status quo
    when given the difference between two runs)."""
    if deposited_volume <= 0:
        raise ValueError("deposited_volume must be > 0")
    return (beach_final[cell].sum() - beach_initial[cell].sum()) / deposited_volume


def hotspots_outside_zone(dy: np.ndarray, zone: np.ndarray, retreat_threshold: float) -> np.ndarray:
    """Nodes outside the zone whose retreat (vs status quo) exceeds the threshold."""
    outside = ~zone
    return np.where(outside & (dy < -retreat_threshold))[0]
