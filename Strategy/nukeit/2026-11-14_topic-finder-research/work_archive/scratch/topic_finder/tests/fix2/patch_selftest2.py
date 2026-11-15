import sys
sys.path.insert(0, r"<work folder>/tests/fix2")
from patchlib import patch, SK
F = SK + "/scripts/selftest.py"
patch(F, '''    doc["candidates"] = [c for c in doc["candidates"] if c["format"] == "long"]''',
'''    doc["candidates"] = [c for c in doc["candidates"] if c["id"] in ("T1", "T2", "T4")]   # T3 is a Short; T5 becomes one''', "filter")
