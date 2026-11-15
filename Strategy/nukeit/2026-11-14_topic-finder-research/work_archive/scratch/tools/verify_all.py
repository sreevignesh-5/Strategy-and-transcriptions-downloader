"""Full check of a fresh clone. usage: python -I verify_all.py <clone> <content_dir> <local_memory_dir>"""
import filecmp
import hashlib
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

R, CONTENT, MEM = (Path(a) for a in sys.argv[1:4])
ACT = CONTENT / "action points"
results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))


def read(p):
    return (R / p).read_text(encoding="utf-8")


# 1. folders and key files exist
must = ["Strategy/README.md", "Strategy/_template/README.md",
        "Strategy/nukeit/2026-11-11_growth-strategy/README.md",
        "Strategy/nukeit/2026-11-11_growth-strategy/NukeIt_Growth_Action_Plan.html",
        "Strategy/nukeit/2026-11-11_growth-strategy/NukeIt_Competitor_Analysis.html",
        "Operations/README.md", "Operations/_template/README.md",
        "Operations/general/2026-11-11_strategist-role-time-split/README.md",
        "Automations/README.md", "Automations/BACKLOG.md", "Automations/_template/README.md",
        "Automations/_template/run.py", "Automations/_shared/repo_context.py",
        "docs/claude_memory/repo-folders.md", "docs/claude_memory/strategist-role.md",
        "archive/chats/chat_2026-11-11_4c0091c7.md"]
missing = [m for m in must if not (R / m).exists()]
check("All new folders and files are on GitHub", not missing, ", ".join(missing))
reports = sorted(p.name for p in (R / "Strategy/nukeit/2026-11-11_growth-strategy/research").glob("*.md"))
check("6 research reports present", len(reports) == 6, ", ".join(reports))

# 2. keep-it-complete checklist in all 4 READMEs
for f in ["README.md", "Strategy/README.md", "Operations/README.md", "Automations/README.md"]:
    t = read(f)
    ok = ("Keep it complete" in t or "must be complete" in t) and "PROJECT_HISTORY" in t and "claude_memory" in t
    check(f"Completeness checklist in {f}", ok)

# 3. indexes point at real folders
check("Strategy index has the growth strategy row", "nukeit/2026-11-11_growth-strategy/" in read("Strategy/README.md"))
check("Operations index has the role time-split row", "general/2026-11-11_strategist-role-time-split/" in read("Operations/README.md"))
check("Automations README links BACKLOG", "BACKLOG.md" in read("Automations/README.md"))

# 4. trend rule and time split content
b = read("Automations/BACKLOG.md")
check("Trend rule: pillars + 'No topic for today' + never pad", "No topic for today" in b and "4 pillars" in b and "Never pad" in b)
check("Backlog says not built / build only when asked", "Nothing here runs yet" in b and "only when the user asks" in b)
rows = re.findall(r"^\| \d+ \| ", b, re.M)
check("Backlog lists 12 automations", len(rows) == 12, f"{len(rows)} rows")
ops = read("Operations/general/2026-11-11_strategist-role-time-split/README.md")
pcts = [int(x) for x in re.findall(r"^\| \d+[^|]*\| [^|]+ \| (\d+)% \|", ops, re.M)]
check("Time split rows add up to 100%", sum(pcts) == 100, f"sum {sum(pcts)} over {len(pcts)} rows")
duties = set(int(x) for x in re.findall(r"^\| (\d+)\.", ops, re.M)) | set(int(x) for x in re.findall(r"^\| (\d+) and (\d+)\.", ops, re.M)[0]) if re.search(r"^\| \d+ and \d+\.", ops, re.M) else set()
check("All 27 Clause 4 points in the time split", duties >= set(range(1, 28)), f"missing {sorted(set(range(1, 28)) - duties)}")

# 5. CLAUDE.md rules and memory imports
c = read("CLAUDE.md")
for rule in ["Where new work goes", "Owner-proof repo", "Automations are planned, not built", "Trend scans", "git remote get-url origin"]:
    check(f"CLAUDE.md has rule: {rule}", rule in c)
imports = re.findall(r"^@(docs/claude_memory/\S+)", c, re.M)
bad_imp = [i for i in imports if not (R / i).exists()]
check("CLAUDE.md memory imports all exist", imports and not bad_imp, f"{len(imports)} imports; missing {bad_imp}")
mem_files = sorted(p.name for p in (R / "docs/claude_memory").glob("*.md") if p.name != "MEMORY.md")
idx = read("docs/claude_memory/MEMORY.md")
not_indexed = [m for m in mem_files if f"({m})" not in idx]
check("MEMORY.md indexes every memory note", not not_indexed, f"not indexed: {not_indexed}")
check("repo-folders memory has keep-complete rule", "Keep-complete rule" in read("docs/claude_memory/repo-folders.md"))

# 6. history and guide
h = read("docs/PROJECT_HISTORY.md")
check("PROJECT_HISTORY has items 26 to 29", all(re.search(rf"^{n}\. \*\*", h, re.M) for n in (26, 27, 28, 29)))
g = read("docs/MASTER_GUIDE.md")
check("MASTER_GUIDE map shows Strategy, Operations, Automations, BACKLOG",
      all(x in g for x in ("Strategy/", "Operations/", "Automations/", "BACKLOG.md")))

# 7. links in every new or changed doc
docs = ["README.md", "CLAUDE.md", "docs/MASTER_GUIDE.md", "docs/STARTER_PROMPTS.md", "tools/cloud_gpu/README.md"]
docs += [str(p.relative_to(R)) for d in ("Strategy", "Operations", "Automations") for p in (R / d).rglob("*.md")
         if "/sources/" not in p.as_posix() and "/data/" not in p.as_posix()]
docs += [str(p.relative_to(R)) for p in (R / "docs/claude_memory").glob("*.md")]
broken = []
for d in docs:
    p = R / d
    for m in re.finditer(r"\]\(([^)\s]+)\)", p.read_text(encoding="utf-8")):
        u = m.group(1)
        if re.match(r"^(https?:|#|mailto:)", u) or "<" in u:
            continue
        if not (p.parent / unquote(u.split("#")[0])).exists():
            broken.append(f"{d} -> {u}")
check(f"No broken relative links ({len(docs)} docs)", not broken, "; ".join(broken[:8]))

# 8. house style: no en/em dashes in new files we wrote
new_files = [p for d in ("Strategy", "Operations", "Automations") for p in (R / d).rglob("*")
             if p.is_file() and p.suffix in (".md", ".html", ".py") and "/sources/" not in p.as_posix() and "/data/" not in p.as_posix()]
new_files += [R / "docs/claude_memory/repo-folders.md", R / "docs/claude_memory/strategist-role.md"]
dash = [str(p.relative_to(R)) for p in new_files if re.search("[–—]", p.read_text(encoding="utf-8"))]
check(f"No en/em dashes in our new files ({len(new_files)})", not dash, ", ".join(dash))

# 9. owner-proof: no typed owner in code or workflows
code = [p for p in R.rglob("*") if p.is_file() and p.suffix in (".py", ".yml", ".yaml", ".ps1", ".sh")
        and ".git" not in p.parts and "archive" not in p.parts]
owner_code = [p.relative_to(R).as_posix() for p in code if "<owner>" in p.read_text(encoding="utf-8", errors="ignore")]
check("No owner name in code or workflows", not owner_code, ", ".join(owner_code))
info = subprocess.run([sys.executable, "-I", str(R / "Automations/_shared/repo_context.py")], capture_output=True, text=True)
check("repo_context.py finds the repo from the remote", info.returncode == 0 and '"slug"' in info.stdout and "Strategy-and-transcriptions-downloader" in info.stdout)
dry = subprocess.run([sys.executable, "-I", str(R / "Automations/_template/run.py"), "--dry-run"], capture_output=True, text=True, cwd=str(Path.home()))
check("Template run.py --dry-run works from another folder", dry.returncode == 0 and "Dry run" in dry.stdout, dry.stderr[-200:])

# 10. pages and memory match your local copies
placed = {"NukeIt_Growth_Action_Plan.html": "Strategy/nukeit/2026-11-11_growth-strategy",
          "NukeIt_Competitor_Analysis.html": "Strategy/nukeit/2026-11-11_growth-strategy",
          "NukeIt_6_Month_Strategy.html": "Strategy/nukeit/2026-11-11_growth-strategy",
          "NukeIt_Sree_Action_Points.html": "Operations/nukeit/2026-11-14_six-month-action-points",
          "NukeIt_Team_Action_Points.html": "Operations/nukeit/2026-11-14_six-month-action-points"}
for n, d in placed.items():
    a = ((ACT / n) if (ACT / n).exists() else (CONTENT / n)).read_bytes().replace(b"\r\n", b"\n")
    b2 = (R / d / n).read_bytes().replace(b"\r\n", b"\n")
    check(f"{n} on GitHub = your Content copy", hashlib.md5(a).digest() == hashlib.md5(b2).digest())
check("Operations index has the six-month action points row", "nukeit/2026-11-14_six-month-action-points/" in read("Operations/README.md"))
check("Plan README filled (roles, review, live pages)", all(x in read("Operations/nukeit/2026-11-14_six-month-action-points/README.md") for x in ("## Roles", "every Friday", "## Live pages")))
check("README lists the 3 live pages for Prabha", read("README.md").count("claude.ai/artifact/") >= 5)
check("PROJECT_HISTORY has items 30 to 33", all(re.search(rf"^{n}\. \*\*", read("docs/PROJECT_HISTORY.md"), re.M) for n in (30, 31, 32, 33)))
diff = []
for p in (R / "docs/claude_memory").glob("*.md"):
    q = MEM / p.name
    if not q.exists() or q.read_bytes().replace(b"\r\n", b"\n") != p.read_bytes().replace(b"\r\n", b"\n"):
        diff.append(p.name)
check("Local Claude memory = repo memory", not diff, f"different: {diff}")

# 11. size and secrets
big = [str(p.relative_to(R)) for d in ("Strategy", "Operations", "Automations") for p in (R / d).rglob("*") if p.is_file() and p.stat().st_size > 50e6]
check("No file over 50 MB", not big, ", ".join(big))
sec = [str(p.relative_to(R)) for d in ("Strategy", "Operations", "Automations") for p in (R / d).rglob("*")
       if p.is_file() and p.suffix in (".md", ".py", ".json", ".tsv", ".csv", ".txt")
       and re.search(r"apify_api_[A-Za-z0-9]{20,}|AIza[0-9A-Za-z_-]{30,}|ghp_[A-Za-z0-9]{30,}", p.read_text(encoding="utf-8", errors="ignore"))]
check("No API keys or tokens in new folders", not sec, ", ".join(sec))
chat = read("archive/chats/chat_2026-11-11_4c0091c7.md")
check("Chat copy has the latest requests", "make the read me clear" in chat and "push all the things to GitHub" in chat)
check("Chat copy has no personal email", "<email-user>@" not in chat)

ok = sum(1 for _, o, _ in results if o)
print(f"PASSED {ok}/{len(results)}")
for n, o, d in results:
    if not o or d:
        print(("PASS " if o else "FAIL ") + n + (f"  [{d}]" if d else ""))
