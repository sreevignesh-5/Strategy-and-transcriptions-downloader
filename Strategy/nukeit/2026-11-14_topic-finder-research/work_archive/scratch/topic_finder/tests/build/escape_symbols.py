"""Build helper: turn literal dash, arrow, emoji-range and joiner characters in the skill's .py files back into
escape sequences (the runtime strings stay identical). Tamil letters and the rupee sign are left as they are."""
import glob
import sys

SK = "<repo>/.claude/skills/nukeit-topic-finder"
BS = chr(92)
changed = 0
for p in sorted(glob.glob(SK + "/scripts/*.py")):
    s = open(p, encoding="utf-8").read()
    out = []
    for ch in s:
        o = ord(ch)
        if o > 127 and not (0x0B80 <= o <= 0x0BFF) and o != 0x20B9:
            out.append(BS + ("u%04x" % o if o <= 0xFFFF else "U%08x" % o))
        else:
            out.append(ch)
    t = "".join(out)
    if t != s:
        open(p, "w", encoding="utf-8").write(t)
        changed += 1
        print("escaped", p.rsplit("/", 1)[-1].rsplit(chr(92), 1)[-1])
print("files changed:", changed)
sys.exit(0)
