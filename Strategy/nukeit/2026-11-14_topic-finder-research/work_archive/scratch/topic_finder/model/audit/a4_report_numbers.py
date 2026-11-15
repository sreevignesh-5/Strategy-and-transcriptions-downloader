"""Audit: print the numbers the report quotes, straight from backtest_results.json."""
import json
from pathlib import Path

M = Path(__file__).resolve().parent.parent
R = json.load(open(M / "backtest_results.json", encoding="utf-8"))
W = json.load(open(M / "weights_v1.json", encoding="utf-8"))
f = lambda x: None if x is None else (round(x, 3) if isinstance(x, float) else x)


def show(block, models, keys):
    for m in models:
        if m not in block["weighted"]:
            continue
        wm = block["weighted"][m]
        ci = block["ci95_weighted"].get(m, {})
        print(" ", m, {k: (f(wm.get(k)), [f(v) for v in ci[k]] if ci.get(k) else None) for k in keys})


K = ["spearman", "pair_concordance", "pair_concordance_clear_2x_gap", "within_channel_auc_2x", "within_channel_auc_flop", "r2",
     "auc_2x_from_score", "top10pct_2x_rate"]
for name, blk in (("LCO all", R["lco"]["all"]), ("LCO business", R["lco"]["business"]), ("LCO general", R["lco"]["general"]),
                  ("TIME all", R["time_split"]["all"]), ("TIME business", R["time_split"]["business"])):
    print(f"== {name}: n {blk['n']} channels {blk['n_channels']} base 2x {f(blk['base_rate_2x_weighted'])} flop {f(blk['base_rate_flop_weighted'])}")
    show(blk, ["B0", "B1", "B1lab", "P", "Pgate", "L", "S", "S2", "G"], K)
print("\n== paired diffs LCO all")
for m in ("S2", "L", "S"):
    ci = R["lco"]["all"]["ci95_weighted"][m]
    print(m, {k: [f(v) for v in ci[k]] for k in ci if k.startswith("diff")})
ci = R["time_split"]["all"]["ci95_weighted"]
print("time S2 diff vs P", {k: [f(v) for v in ci["S2"][k]] for k in ci["S2"] if k.startswith("diff")})
print("time L diff vs P", {k: [f(v) for v in ci["L"][k]] for k in ci["L"] if k.startswith("diff")})
print("\n== tails", json.dumps(R["tail_lifts_lco"], indent=0)[:3000])
print("\n== prob method", json.dumps(R["probability_method"]["business_cross_fitted"], indent=0)[:2500])
print("\n== calib business", json.dumps(R["calibration_lco_business"], indent=0)[:2500])
print("\n== descriptive gates", {k: v for k, v in R["descriptive"].items() if k.startswith(("gate", "tips"))})
print("\n== selection", json.dumps(R["selection"], indent=0))
print("\n== hp summary", R["lco_hp_summary"])
print("final hp", R["final_hyperparameters"])
print("\n== coefficients chosen", W["long"]["intercept"], dict(zip(W["features"], [round(c, 5) for c in W["long"]["coefficients"]])))
print("learned ridge", {k: round(v, 3) for k, v in R["coefficients_final"]["learned_ridge"].items() if abs(v) > 0.03})
print("\n== population keyword", R["population_keyword_baseline_lco"], R["time_split"]["population_keyword_baseline"])
print("\n== sensitivity", R["sensitivity_unweighted_fit_S"]["spearman"], R["sensitivity_business_only_training"])
print("\n== agreement drivers", {k: (f(v["icc_2_1_single"]), f(v.get("friedman_p"))) for k, v in R["anchor_agreement"]["drivers"].items()})
print("tags", {k: (f(v["fleiss_kappa"])) for k, v in R["anchor_agreement"]["tags"].items()})
print("\n== conf", {k: v for k, v in W["confidence_rule"].items() if k != "tail_lifts"})
print("\n== table business")
for r in W["long"]["calibration_table_business"]:
    print({k: f(v) for k, v in r.items()})
print("residual sd", W["long"]["residual_sd"])
print("\n== features", R["features"]["vein_counts_competitor"])
print("medians", W["channel_medians"])
