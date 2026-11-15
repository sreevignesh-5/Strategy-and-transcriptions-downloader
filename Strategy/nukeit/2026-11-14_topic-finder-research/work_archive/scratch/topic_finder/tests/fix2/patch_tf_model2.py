import sys
sys.path.insert(0, r"<work folder>/tests/fix2")
from patchlib import patch, SK
F = SK + "/scripts/tf_model.py"
patch(F, """    p_table = p
    pob = t.get("peak_over_baseline")
    if decision is None:""", """    p_table = p
    pob = t.get("peak_over_baseline")
    from_table = decision is None   # hard-rule decisions (dated events) are never overridden below
    if decision is None:""", "from_table")
patch(F, """    if decision is not None and (floor_ok is False or near_normal) and p_table is not None:""",
"""    if from_table and (floor_ok is False or near_normal):""", "too small cond")
patch(F, """    elif decision is not None and before_peg and p_table is not None:""", """    elif from_table and before_peg:""", "before peg cond")
patch(F, """    elif decision is not None and p_table is not None:
        if decision == "GO NEWS" and floor_ok is not True:""", """    elif from_table:
        if decision == "GO NEWS" and floor_ok is not True:""", "table cond")
patch(F, """        near_normal = _is_number(pob) and pob < RULES["timing_min_peak_over_baseline"]
        if status == "past_peak\"""", """    near_normal = from_table and _is_number(pob) and pob < RULES["timing_min_peak_over_baseline"]
    if from_table:
        if status == "past_peak\"""", "near_normal outside")
