"""Audit round 2, check 5a: is tf_model_proto.py valid Python 3.11 with standard-library imports only?
Python 3.11 is not installed, so: (1) ast.parse with feature_version=(3, 11); (2) a tokenizer scan for PEP 701 f-strings
(3.12+): an expression part that reuses the outer quote, contains a backslash, or contains a comment; (3) imports."""
import ast
import io
import sys
import tokenize
from pathlib import Path

M = Path(__file__).resolve().parents[2]
path = Path(sys.argv[1]) if len(sys.argv) > 1 else M / "tf_model_proto.py"
src = path.read_text(encoding="utf-8")
ast.parse(src, feature_version=(3, 11))
print("ast.parse feature_version=(3, 11): OK")

problems = []
stack = []  # (quote, start line)
toks = list(tokenize.generate_tokens(io.StringIO(src).readline))
depth_expr = []
for i, t in enumerate(toks):
    name = tokenize.tok_name[t.type]
    if name == "FSTRING_START":
        q = t.string.lstrip("rRbBfFuU")
        if stack:
            outer_q = stack[-1][0]
            if q[0] == outer_q[0]:
                problems.append((t.start[0], "nested f-string reuses the outer quote", t.line.strip()))
        stack.append((q, t.start[0]))
    elif name == "FSTRING_END":
        stack.pop()
    elif stack:
        if name == "STRING":
            body = t.string.lstrip("rRbBuU")
            if body[0] == stack[-1][0][0]:
                problems.append((t.start[0], "string inside f-string expression reuses the outer quote", t.line.strip()))
            if "\\" in t.string:
                problems.append((t.start[0], "backslash inside f-string expression", t.line.strip()))
        if name == "COMMENT":
            problems.append((t.start[0], "comment inside f-string", t.line.strip()))
        if name == "FSTRING_START":
            pass
    if name == "NL" and stack and stack[-1][1] != t.start[0] and len(stack[-1][0]) == 1:
        problems.append((t.start[0], "single-quoted f-string spans lines (3.12+)", t.line.strip()))
print("PEP 701 problems:", problems if problems else "none")

tree = ast.parse(src)
mods = set()
for n in ast.walk(tree):
    if isinstance(n, ast.Import):
        mods |= {a.name.split(".")[0] for a in n.names}
    elif isinstance(n, ast.ImportFrom):
        mods.add((n.module or "").split(".")[0])
print("imports:", sorted(mods), "| all stdlib:", all(m in sys.stdlib_module_names for m in mods))
# other 3.12+ features: PEP 695 type params, 'type' statements
p695 = [n.lineno for n in ast.walk(tree) if getattr(n, "type_params", None)]
print("PEP 695 type params:", p695 or "none", "| type statements:",
      [n.lineno for n in ast.walk(tree) if type(n).__name__ == "TypeAlias"] or "none")
# library calls that are newer than 3.11 (spot list)
newer = ["itertools.batched", "math.sumprod", "sys.monitoring", "datetime.UTC", "math.fma", "str.removeprefix"]
print("newer-than-3.11 calls:", [x for x in newer if x.split(".")[-1] in src] or "none (str.removeprefix is 3.9, fine)")
