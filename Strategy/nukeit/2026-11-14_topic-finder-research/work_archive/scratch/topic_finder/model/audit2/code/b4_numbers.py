"""Audit round 2, check 3: pull every number the report quotes from backtest_results.json and weights_v1.json."""
import json
from pathlib import Path

M = Path(__file__).resolve().parents[2]
R = json.load(open(M / "backtest_results.json", encoding="utf-8"))
W = json.load(open(M / "weights_v1.json", encoding="utf-8"))


def f(x, nd=3):
    if x is None:
        return "None"
    if isinstance(x, list):
        return "[" + ", ".join(f(v, nd) for v in x) + "]"
    return f"{x:.{nd}f}" if isinstance(x, float) else str(x)


# all R2 values
r2 = []
for test, blocks in (("lco", ("all", "business", "general")), ("time_split", ("all", "business")), ("lco_time", ("all", "business"))):
    for b in blocks:
        for m, v in R[test][b]["weighted"].items():
            r2.append((v["r2"], test, b, m))
r2.sort()
print("R2 min", r2[:3])
print("R2 max", r2[-4:])

print("\nLCO all base", f(R["lco"]["all"]["base_rate_2x_weighted"]), f(R["lco"]["all"]["base_rate_flop_weighted"]), "n", R["lco"]["all"]["n"])
for test, b in (("lco", "all"), ("lco", "business"), ("time_split", "all"), ("time_split", "business"), ("lco_time", "all"), ("lco_time", "business")):
    blk = R[test][b]
    print(f"\n== {test} {b}: n {blk['n']} ch {blk['n_channels']} base2x {f(blk['base_rate_2x_weighted'])} baseflop {f(blk['base_rate_flop_weighted'])}")
    for m in ("B1", "P", "L", "S2", "G", "Pgate", "S"):
        if m not in blk["weighted"]:
            continue
        v = blk["weighted"][m]
        ci = blk["ci95_weighted"].get(m, {})
        print(f"  {m:5s} sp {f(v['spearman'])} {f(ci.get('spearman'), 2)} pairs {f(v['pair_concordance'])} {f(ci.get('pair_concordance'), 2)} "
              f"clear {f(v['pair_concordance_clear_2x_gap'])} wAUC2x {f(v['within_channel_auc_2x'])} {f(ci.get('within_channel_auc_2x'), 2)} "
              f"wAUCflop {f(v['within_channel_auc_flop'])} {f(ci.get('within_channel_auc_flop'), 2)} r2 {f(v['r2'])}")
    for m in ("S2", "L", "S"):
        ci = blk["ci95_weighted"].get(m, {})
        print(f"  {m} - P: sp {f(ci.get('diff_vs_P_spearman'), 3)} pairs {f(ci.get('diff_vs_P_pair_concordance'), 3)} "
              f"wauc {f(ci.get('diff_vs_P_within_channel_auc_2x'), 3)}")

print("\nkeyword pop", R["population_keyword_baseline_lco"]["r2_oos"], R["time_split"]["population_keyword_baseline"]["r2_oos"])
print("selection", json.dumps(R["selection"]["stage1_scores"]), R["selection"]["stage2_conditions"], R["selection"]["clean_tests_favouring_pick"])
print("nk diff", R["selection"]["stage2_nukeit_diff_vs_P"])
T = R["within_channel_tails"]
for m in ("P", "S2"):
    for k in ("lco_business", "time_split_business", "lco_time_business"):
        t = T[m][k]
        print(f"tails {m} {k}: n {t['n']} base {f(t['base_2x'])} top20 {f(t['centred']['top20_2x']['rate'])} lift {f(t['centred']['top20_2x']['lift'], 2)} {f(t['centred']['top20_2x']['ci95'], 2)}"
              f" | bottom20_2x lift {f(t['centred']['bottom20_2x']['lift'], 2)} {f(t['centred']['bottom20_2x']['ci95'], 2)} | bottom20_flop lift {f(t['centred']['bottom20_flop']['lift'], 2)} {f(t['centred']['bottom20_flop']['ci95'], 2)}"
              f" | own {f(t['own_top20_2x']['rate_top'])} vs {f(t['own_top20_2x']['rate_rest'])} lift {f(t['own_top20_2x']['lift'], 2)} {f(t['own_top20_2x']['ci95'], 2)}"
              f" | pooled top20 lift {f(t['pooled']['top20_2x']['lift'], 2)} | fe {t.get('fixed_effects_logit_slope_per_sd')}")
pm = R["probability_method"]
print("\nprob chosen", pm["chosen"], "first rule", pm["first_v11_rule_choice"])
for k, v in pm["business_cross_fitted"].items():
    print(" ", k, f(v["brier_2x"], 4), f(v["brier_flop"], 4), v.get("brier_2x_minus_base"))
fw = pm["forward_check_lco_time_business"]
print("forward", {k: fw[k] for k in fw if k != "table_rows_older"})
L = W["long"]
print("\ntail tables", json.dumps(L["tail_tables"]), "\nthresholds", L["tail_thresholds"], "\ncentred quantiles", W["confidence_rule"]["centred_quantiles_business"])
print("base business", L["base_rates_business"], "cap", L["gate_safety_p2x_cap"], "centre", L["centre"])
for r in L["calibration_table_within_business"]:
    print("  bin", f(r["pred_lr_lo"]), f(r["pred_lr_hi"]), "n", r["n"], "p2x", f(r["p_2x"]), "pflop", f(r["p_flop"]), "mult", f(r["mult_p10"], 2), f(r["mult_mid"], 2), f(r["mult_p90"], 2))
print("residual sd", L["residual_sd"], "widen", W["nukeit_range"]["widen_factor"])
print("sens unweighted S", f(R["sensitivity_unweighted_fit_S"]["spearman"]), "business-only", {k: R["sensitivity_business_only_training"][k] for k in ("spearman", "nukeit_long_spearman")})
nk = R["nukeit_long_check"]
print("nukeit", {k: nk[k] for k in ("actual_2x_count", "actual_flop_count", "mean_pred_p2x", "mean_pred_pflop", "auc_2x_chosen", "top_fifth_calls", "bottom_fifth_calls", "gates", "coverage_80pct_range")})
for m in ("chosen", "chosen_rank_with_gates", "P", "L", "G", "B1_keywords"):
    print("  nk", m, f(nk[m]["spearman"]), f(nk[m]["ci95"], 2), f(nk[m]["perm_p_one_sided"]))
print("coefs top", sorted(R["coefficients_final"]["chosen"].items(), key=lambda kv: kv[1])[:7], sorted(R["coefficients_final"]["chosen"].items(), key=lambda kv: -kv[1])[:6])
print("agreement", {c: round(R["anchor_agreement"]["drivers"][c]["icc_2_1_single"], 3) for c in R["anchor_agreement"]["drivers"]})
print("kappa", {c: (round(v["fleiss_kappa"], 2) if v["fleiss_kappa"] is not None else None) for c, v in R["anchor_agreement"]["tags"].items()})
print("medians", W["channel_medians"])
print("shorts", {k: W["shorts"][k] for k in ("base_rate_2x", "base_rate_flop", "multiples_p10_p50_p90")})
print("scorer", {k: W["scorer_calibration"][k] for k in ("pred_lr_shift_if_all_drivers_move_0_15", "gap_between_business_p50_and_p80_centred", "largest_labeller_offset_seen")})
print("top-level keys", list(W.keys()))
