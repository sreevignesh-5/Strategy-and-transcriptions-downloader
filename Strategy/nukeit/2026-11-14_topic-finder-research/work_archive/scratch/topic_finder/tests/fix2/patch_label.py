import sys
sys.path.insert(0, r"<work folder>/tests/fix2")
from patchlib import patch, SK
F = SK + "/scripts/tf_model.py"
patch(F, '''    rough = curve_based and not measured
    return {"decision": decision, "p_publish": p, "p_quarter": p25, "horizon_days": horizon, "days_to_publish": L,
            "method": method, "analyst": analyst, "plain": plain, "notes": notes, "floor_ok": floor_ok,
            "floor_capped": floor_capped, "held_by_rough_curve": held, "rough": rough, "cross_checks": cross,
            "label": "EVIDENCE (03 tables)" + ("; inputs estimated from news counts, so JUDGMENT (rough)" if rough else "")}''',
'''    rough = curve_based and not measured
    if too_small:
        label = "JUDGMENT (the curve is too small for the 03 tables, so no table chance is used)"
    elif before_peg:
        label = "JUDGMENT (the curve ends before the news, so no table chance is used)"
    else:
        label = "EVIDENCE (03 tables)" + ("; inputs estimated from news counts, so JUDGMENT (rough)" if rough else "")
    return {"decision": decision, "p_publish": p, "p_quarter": p25, "horizon_days": horizon, "days_to_publish": L,
            "method": method, "analyst": analyst, "plain": plain, "notes": notes, "floor_ok": floor_ok,
            "floor_capped": floor_capped, "held_by_rough_curve": held, "rough": rough, "cross_checks": cross,
            "too_small": too_small, "curve_before_peg": before_peg, "label": label}''', "timing label")
F = SK + "/scripts/selftest.py"
patch(F, '''          and any("too small" in n for n in r10["notes"]), r10["plain"])''',
'''          and any("too small" in n for n in r10["notes"]) and r10["label"].startswith("JUDGMENT"), r10["plain"])''', "label check")
