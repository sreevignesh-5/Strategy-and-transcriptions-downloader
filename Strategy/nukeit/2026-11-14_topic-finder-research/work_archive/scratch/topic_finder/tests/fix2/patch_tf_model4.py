import sys
sys.path.insert(0, r"<work folder>/tests/fix2")
from patchlib import patch, SK
F = SK + "/scripts/tf_model.py"
patch(F, """def score_step(p):
    if p >= RULES["p_go"]:""", """def score_step(p, calibrated=True):
    \"\"\"Step 7 bands. The bands sit on the blind labellers' scale; without scorer offsets the label says they are
    uncalibrated for this scorer (review round 2).\"\"\"
    if p >= RULES["p_go"]:""", "score_step sig")
patch(F, """    return {"step": 7, "status": st, "label": "JUDGMENT (rubric scores by Claude)",""",
"""    lab = "JUDGMENT (rubric scores by Claude" + ("" if calibrated else "; no scorer calibration, so the bands are rough") + ")"
    return {"step": 7, "status": st, "label": lab,""", "score_step label")
patch(F, """    steps.append(score_step(p))""", """    steps.append(score_step(p, calibrated=bool(scorer_offsets)))""", "score_step call")
