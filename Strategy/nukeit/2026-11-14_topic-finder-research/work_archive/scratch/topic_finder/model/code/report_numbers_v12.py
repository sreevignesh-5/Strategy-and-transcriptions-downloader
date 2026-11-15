"""Print the numbers the v1.2 report (reports/m5_v12.md) quotes, straight from backtest_results.json and weights_v1.json."""
import json
from pathlib import Path

M = Path(__file__).resolve().parent.parent
r = json.load(open(M / "backtest_results.json", encoding="utf-8"))
W = json.load(open(M / "weights_v1.json", encoding="utf-8"))


def ci(v, nd=2):
    return "n/a" if not v else f"{v[0]:.{nd}f} to {v[1]:.{nd}f}"


print("== shipped terms with |coefficient| >= 0.045 (coefficients_final.chosen)")
co = r["coefficients_final"]["chosen"]
for k, v in sorted(co.items(), key=lambda kv: -abs(kv[1])):
    if abs(v) >= 0.045:
        print(f"  {k:28s} {v:+.3f}")
print("  intercept", round(r["coefficients_final"]["intercept"], 4))
s = r["selection"]["v12_honest_count"]
print("\n== selection honest count:", s["summary"])
for t, d in s["paired_differences_vs_P_business"].items():
    print("  business", t, {k: [round(x, 3) for x in v] for k, v in d["S2"].items()})
print("  all-channel paired:", {t: {k: [round(x, 3) for x in v] for k, v in d["S2"].items()} for t, d in r["selection"]["paired_differences_vs_P"].items()})
print("  guard conditions", r["selection"]["stage2_conditions"], "NukeIt diff", r["selection"]["stage2_nukeit_diff_vs_P"])
c = W["confidence_rule"]
print("\n== confidence: upper", c["upper_tail_beat_chance"], "low", c["low_ceiling_beat_chance"], "flop", c["flop_tail_beat_chance"],
      "challenger upper", c["challenger_upper_tail_beat_chance"])
for nm, tn in (("P", c["challenger_upper_tail_numbers"]), ("S2", c["shipped_upper_tail_numbers"])):
    print(f"  {nm}: LCO bus top-fifth rate {tn['lco_business_top_fifth_2x_rate']:.3f} base {tn['lco_business_base_2x']:.3f} lift "
          f"{tn['lco_business_top_fifth_lift']:.2f} ({ci(tn['lco_business_top_fifth_lift_ci95'])}); time {tn['time_split_business_top_fifth_lift']:.2f}; "
          f"lco-time {tn['lco_time_business_top_fifth_lift']:.2f}; own LCO {tn['own_top_fifth_lco_business']['lift']:.2f} "
          f"({ci(tn['own_top_fifth_lco_business']['ci95'])}) {tn['own_top_fifth_lco_business']['rate_top']:.3f} vs {tn['own_top_fifth_lco_business']['rate_rest']:.3f}; "
          f"own newest {tn['own_top_fifth_time_split_business']['lift']:.2f} ({ci(tn['own_top_fifth_time_split_business']['ci95'])})")
for m in ("S2", "P"):
    b = r["within_channel_tails"][m]["lco_business"]["centred"]
    print(f"  {m} bottom20 2x lift {b['bottom20_2x']['lift']:.2f} ({ci(b['bottom20_2x']['ci95'])}); time {r['within_channel_tails'][m]['time_split_business']['centred']['bottom20_2x']['lift']:.2f}; "
          f"lco-time {r['within_channel_tails'][m]['lco_time_business']['centred']['bottom20_2x']['lift']:.2f}")
print("  cap", c["gate_safety_p2x_cap"], c["gate_safety_cap_detail"])
print("  tail table", W["long"]["tail_tables"]["p_2x"])
pm = r["probability_method"]["business_cross_fitted"]["tail_table_within_business"]
print("  brier tail vs base", pm["brier_2x"], pm["brier_2x_minus_base"])
print("\n== table rows (centred)")
for row in W["long"]["calibration_table_within_business"]:
    print("  ", {k: round(v, 4) for k, v in row.items() if k in ("pred_lr_mean", "mult_p10", "mult_mid", "mult_p90", "p_2x", "n")})
print("  residual sd", W["score_to_multiple"]["residual_sd"], W["score_to_multiple"]["residual_sd_nukeit"], "widen", W["nukeit_range"]["widen_factor"])
print("  coverage business", W["nukeit_range"]["coverage_business_cross_fitted"])
print("  coverage NukeIt", W["nukeit_range"]["coverage_on_nukeit_15"])
print("\n== gate check competitors")
for g, d in r["gate_check_competitors"]["results"].items():
    for k, v in d.items():
        print(f"  {g} {k}: pass {v['n_pass']} fail {v['n_fail']} share fail (weighted) {v['share_fail_weighted']:.3f} "
              f"2x pass {v['rate_2x_pass']:.3f} fail {v['rate_2x_fail']:.3f} diff {v['diff_pass_minus_fail']:+.3f} ({ci(v['ci95'])})")
n = r["nukeit_long_check"]
print("\n== NukeIt: 2x", n["actual_2x_count"], "flop", n["actual_flop_count"], "mean p2x", round(n["mean_pred_p2x"], 4), "pflop", round(n["mean_pred_pflop"], 4))
for k in ("chosen", "chosen_rank_with_gates", "P", "L", "G", "B1_keywords"):
    print(f"  {k}: {n[k]['spearman']:+.3f} ({ci(n[k]['ci95'])}) p {n[k]['perm_p_one_sided']:.3f}")
print("  auc 2x chosen", n["auc_2x_chosen"], "P", n["auc_2x_P"])
for k in ("top_fifth_calls", "bottom_fifth_calls", "gates", "challenger_top_fifth_calls", "leans_low_flags"):
    print(" ", k, n[k])
print("  rows:")
for row in n["rows"]:
    print(f"    {row['lr']:+.3f} {row['title'][:50]}")
print("\n== Shorts", {k: r["shorts_check"][k] for k in ("n", "n_base_rates", "base_rate_2x", "base_rate_flop", "under_14_days",
                                                     "all_shorts_multiples_p10_p50_p90", "base_rate_2x_all_incl_under_14_days",
                                                     "base_rate_flop_all_incl_under_14_days")})
print("  prior", r["shorts_check"]["shorts_prior"]["spearman"], r["shorts_check"]["shorts_prior"]["ci95"],
      "long model", r["shorts_check"]["long_chosen_model_on_shorts"]["spearman"], r["shorts_check"]["long_chosen_model_on_shorts"]["ci95"])
print("\n== medians", W["channel_medians"])
print("== challenger P centre", W["challenger"]["centre_nukeit"], W["challenger"]["centred_quantiles_business"])
rt = W["retrain"]
print("== retrain: lambda", rt["lambda_current"], "grid", rt["lambda_grid"], "floor", round(rt["move_floor_std"], 4),
      "neg terms", sum(v < 0 for v in rt["beta0_std"]), "checked", rt["recompute_after_every_retrain"]["checked"])
print("== backtest summary", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in W["backtest_summary"].items() if not isinstance(v, (dict, list))})
print("== top-level blocks", len(W), list(W))
