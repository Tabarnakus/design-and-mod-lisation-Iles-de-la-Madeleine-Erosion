"""
A0 v0.3 — paired comparison (EXPLORATORY).

For each parameter set (sea level, Qmax, D_active, high-angle share, Bruun factor)
and each supply source, compare a large / stockpiled placement with its annual
counterpart at equal total volume. Only pairs where BOTH runs are valid are kept,
so invalid runs never bias the comparison.

Metrics compared (large minus annual):
- time_mean_min_advance_vs_S0_reach_m : protection averaged over 30 years
  (includes the cost of waiting while sand sits in a stockpile);
- reach_years_at_or_seaward_of_2026  : Route 199 protection, years;
- retained_fraction_reach_y30        : sand still in the reach at year 30. Note: a
  stockpile placed at year 30 is counted as fully retained; this favours stockpiling
  at that one date, so the time-mean metric is the primary one.
"""
from pathlib import Path
import sys

import pandas as pd

PARAMS = ["sea_level", "Qmax_m3_per_yr", "D_active_m", "high_angle_share", "bruun_factor"]
METRICS = ["time_mean_min_advance_vs_S0_reach_m", "reach_years_at_or_seaward_of_2026",
           "retained_fraction_reach_y30", "max_retreat_outside_reach_vs_S0_m"]


def main(results: Path):
    d = pd.read_csv(results / "A0_v0.3_runs.csv")
    d = d[d.scenario != "S0"]
    ok = d[d.status == "ok"]
    rows = []
    for (fam, src), g in ok.groupby(["family", "source"]):
        ann = g[g.scenario.str.endswith("-ann")].set_index(PARAMS)
        for (sc, N), h in g[~g.scenario.str.endswith("-ann")].groupby(["scenario", "stockpile_years"]):
            h = h.set_index(PARAMS)
            common = h.index.intersection(ann.index)
            n_total = len(d[(d.source == src) & (d.scenario == sc) & (d.stockpile_years == N)])
            r = dict(label="exploratory", family=fam, source=src, scenario=sc,
                     annual_counterpart=ann.scenario.iloc[0] if len(ann) else "",
                     stockpile_years=N, placement_m3=h.placement_m3.iloc[0],
                     in_integrator_scale_range=h.in_integrator_scale_range.iloc[0],
                     n_param_sets=n_total, n_valid_pairs=len(common))
            if len(common):
                diff = h.loc[common, METRICS] - ann.loc[common, METRICS]
                for m in METRICS:
                    r[f"diff_{m}_min"] = diff[m].min()
                    r[f"diff_{m}_max"] = diff[m].max()
                r["share_pairs_large_better_time_mean"] = float(
                    (diff["time_mean_min_advance_vs_S0_reach_m"] > 0).mean())
                r["share_pairs_large_better_years_2026"] = float(
                    (diff["reach_years_at_or_seaward_of_2026"] > 0).mean())
            rows.append(r)
    out = pd.DataFrame(rows)
    out.to_csv(results / "A0_v0.3_paired_comparison.csv", index=False, float_format="%.6g")
    return out


if __name__ == "__main__":
    main(Path(__file__).resolve().parents[1] / "results")
