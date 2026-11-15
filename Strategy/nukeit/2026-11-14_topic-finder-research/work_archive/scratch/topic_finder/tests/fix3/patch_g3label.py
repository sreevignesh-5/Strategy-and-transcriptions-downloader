import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from patchlib import patch, SK
patch(SK + "/scripts/tf_model.py", '''("pass, but no primary source read yet (MAYBE at most)" if cap else "pass")''',
      '''("pass (primary not read)" if cap else "pass")''', "G3 label")
patch(SK + "/scripts/selftest.py", '''and "no primary source read yet" in capped["SY"]["steps"][1]["gates"]["G3_data"]''',
      '''and capped["SY"]["steps"][1]["gates"]["G3_data"] == "pass (primary not read)"''', "test label")
print("g3 label done")
