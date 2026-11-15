"""Print the numbers the v1.1 report quotes, straight from backtest_results.json and weights_v1.json."""
import json
from pathlib import Path

M = Path(__file__).resolve().parent.parent
r = json.load(open(M / "backtest_results.json", encoding="utf-8"))
W = json.load(open(M / "weights_v1.json", encoding="utf-8"))


def f(v, nd=3):
    return "n/a" if v is None else (f"{v:.{nd}f}" if isinstance(v, float) else str(v))


def ci(v, nd=2):
    return "n/a" if not v else f"{v[0]:.{nd}f} to {v[1]:.{nd}f}"


print("== labels / offsets")
print(r["batch_offsets_applied"])
for d in ("D1", "D5", "D6", "D7", "D8", "D9", "D10"):
    x = r["anchor_agreement"]["drivers"][d]
    print(d, "friedman", f(x["friedman_p"]), "kruskal", f(x["kruskal_p_nonanchors"]), "comb", [round(v, 3) for v in x["offset_combined"]])
for blk in ("lco", "time_split", "lco_time"):
    for g in ("all", "business") + (("general",) if blk == "lco" else ()):
        b = r[blk][g]
        print(f"\n== {blk} {g}: n {b['n']}, ch {b['n_channels']}, base 2x {b['base_rate_2x_weighted']:.3f}, flop {b['base_rate_flop_weighted']:.3f}")
        for m, mt in b["weighted"].items():
            c = b["ci95_weighted"].get(m, {})
            print(f"  {m:6s} sp {f(mt['spearman'])} ({ci(c.get('spearman'))}) pairs {f(mt['pair_concordance'])} ({ci(c.get('pair_concordance'))}) "
                  f"clear {f(mt['pair_concordance_clear_2x_gap'])} wc2x {f(mt['within_channel_auc_2x'])} ({ci(c.get('within_channel_auc_2x'))}) "
                  f"wcflop {f(mt['within_channel_auc_flop'])} ({ci(c.get('within_channel_auc_flop'))}) r2 {f(mt['r2'])} ({ci(c.get('r2'), 3)})")
print("\n== selection", {k: v for k, v in r["selection"].items() if k not in ("paired_differences_vs_P",)})
for t, d in r["selection"]["paired_differences_vs_P"].items():
    print(t, {m: {k: [round(x, 3) for x in v] for k, v in mm.items()} for m, mm in d.items() if m in ("S2", "L")})
print("\n== tails")
for m, tt in r["within_channel_tails"].items():
    for s, x in tt.items():
        c, o, p = x["centred"], x["own_top20_2x"], x["pooled"]
        print(f"{m:3s} {s:20s} n {x['n']} base {x['base_2x']:.3f} | centred top20 {c['top20_2x']['rate']:.3f} lift {c['top20_2x']['lift']:.2f} ({ci(c['top20_2x']['ci95'])}) "
              f"| own {o['rate_top']:.3f} vs {o['rate_rest']:.3f} lift {o['lift']:.2f} ({ci(o['ci95'])}) | pooled {p['top20_2x']['lift']:.2f} ({ci(p['top20_2x']['ci95'])}) "
              f"| bot20 2x {c['bottom20_2x']['lift']:.2f} ({ci(c['bottom20_2x']['ci95'])}) | bot flop {c['bottom20_flop']['lift']:.2f} ({ci(c['bottom20_flop']['ci95'])})"
              + (f" | FE {x['fixed_effects_logit_slope_per_sd']['slope']:.3f} ({ci(x['fixed_effects_logit_slope_per_sd']['ci95'], 3)})" if "fixed_effects_logit_slope_per_sd" in x else ""))
print("\n== confidence", {k: W["confidence_rule"][k] for k in ("upper_tail_beat_chance", "low_ceiling_beat_chance", "flop_tail_beat_chance", "centred_quantiles_business")})
pm = r["probability_method"]
print("chosen", pm["chosen"], "first rule", pm["first_v11_rule_choice"])
for k, v in pm["business_cross_fitted"].items():
    print(k, {a: (round(b, 4) if isinstance(b, float) else b) for a, b in v.items()})
print("forward", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in pm["forward_check_lco_time_business"].items() if k != "table_rows_older"})
print("calib within 5-bin", [(b["bin"], round(b["pred_mean"], 3), round(b["actual_rate"], 3)) for b in r["calibration_lco_business_within"]["p2x"]])
print("\n== shipped table (centred)")
for row in W["long"]["calibration_table_within_business"]:
    print({k: round(v, 3) for k, v in row.items()})
print("tail tables", W["long"]["tail_tables"]["p_2x"])
print("cap", W["long"]["gate_safety_p2x_cap"], "base", W["long"]["base_rates_business"], "residual sd", W["long"]["residual_sd"])
print("centre", W["long"]["centre"], "widen", W["nukeit_range"])
print("score_to_multiple", W["score_to_multiple"])
print("medians", W["channel_medians"], W["default_usual"])
print("scorer", {k: v for k, v in W["scorer_calibration"].items() if k not in ("procedure",)})
n = r["nukeit_long_check"]
print("\n== NukeIt", {k: v for k, v in n.items() if k not in ("rows",)})
print("anchors", r["anchor_tests_05"])
print("descriptive gates", {k: r["descriptive"][k] for k in ("gate_fit_fail", "gate_safety_fail", "tips_or_warning_list")})
s = r["shorts_check"]
print("\n== Shorts", {k: s[k] for k in ("base_rate_2x", "base_rate_flop", "all_shorts_multiples_p10_p50_p90")},
      "prior", s["shorts_prior"]["spearman"], s["shorts_prior"]["ci95"], "long model", s["long_chosen_model_on_shorts"],
      "challenger", s["challenger_on_shorts"]["spearman"], "refit", s["refit_blocked_cv_L"]["spearman"], s["refit_blocked_cv_S2"]["spearman"])
print("keyword pop", r["population_keyword_baseline_lco"]["r2_oos"], r["time_split"]["population_keyword_baseline"]["r2_oos"])
print("final hp", r["final_hyperparameters"], "lco hp summary", r["lco_hp_summary"])
co = r["coefficients_final"]
print("shipped coefs top", sorted(co["chosen"].items(), key=lambda kv: -abs(kv[1]))[:12])
print("sens", r["sensitivity_unweighted_fit_S"]["spearman"], r["sensitivity_business_only_training"]["spearman"])
print("descr tips", r["descriptive"]["tips_or_warning_list"])
