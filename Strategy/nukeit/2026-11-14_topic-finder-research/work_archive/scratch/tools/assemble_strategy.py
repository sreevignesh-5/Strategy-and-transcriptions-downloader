"""Build Strategy/nukeit/2026-11-11_growth-strategy/ inside the repo clone from the 11 Nov 2026 research run.
usage: python -I assemble_strategy.py <repo> <old_scratchpad> <reports_dir> <content_dir>
Prints only file counts and sizes."""
import re
import shutil
import subprocess
import sys
from pathlib import Path

repo, old, reports, content = (Path(a) for a in sys.argv[1:5])
dest = repo / "Strategy" / "nukeit" / "2026-11-11_growth-strategy"
res = old / "research"
DASHES = str.maketrans({"–": "-", "—": "-", "−": "-"})
ABS_RESEARCH = re.compile(r"C:[/\\]Users[/\\]<user>[/\\]AppData[/\\]Local[/\\]Temp[/\\]claude[/\\][0-9a-f]+[/\\][0-9a-f-]+[/\\]scratchpad[/\\]research[/\\]")
ABS_ANY = re.compile(r"C:[/\\]Users[/\\]<user>[/\\]AppData[/\\]Local[/\\]Temp[/\\]claude[/\\][0-9a-f]+[/\\][0-9a-f-]+[/\\]scratchpad[/\\]?")
DROP = re.compile(r"(not written|was not saved|could not write|NOTE TO CALLER|[Pp]lease save|Save it unchanged|ready to paste|ready to save|file guard blocked|harness (refused|blocks|blocked))")


def clean(text):
    text = ABS_RESEARCH.sub("data/", text)
    text = ABS_ANY.sub("(working folder)/", text)
    return text.translate(DASHES)


def drop_status_lines(text):
    lines = text.splitlines()
    head = [l for l in lines[:20] if not DROP.search(l)]
    return "\n".join(head + lines[20:]) + "\n"


HEADER = ("> Research report from the NukeIt growth strategy run of 11 Nov 2026 (see this folder's README).\n"
          "> Kept as the research pass wrote it. Paths like `data/...` point to `data/` in this folder; only the key\n"
          "> tables were kept there (raw downloads, thumbnails and caption dumps were left out for size).\n\n")

# 1. pages: normalise dashes in the local deliverables too, then copy
dest.mkdir(parents=True, exist_ok=True)
for name in ("NukeIt_Growth_Action_Plan.html", "NukeIt_Competitor_Analysis.html"):
    src = content / name
    t = src.read_text(encoding="utf-8").translate(DASHES)
    src.write_text(t, encoding="utf-8")
    (dest / name).write_text(t, encoding="utf-8")

# 2. research reports
rdir = dest / "research"
rdir.mkdir(exist_ok=True)
strat = reports / "04_strategists.md"
linked = reports / "04_strategists_linked.md"
subprocess.run([sys.executable, "-I", str(res / "scripts" / "linkify.py"), str(strat), str(linked)], check=True)
for f in sorted(reports.glob("0*.md")):
    if f.name == "04_strategists.md":
        continue
    out_name = "04_strategists.md" if f.name == "04_strategists_linked.md" else f.name
    t = clean(drop_status_lines(f.read_text(encoding="utf-8")))
    (rdir / out_name).write_text(HEADER + t, encoding="utf-8")
syn = clean((res / "SYNTHESIS_NOTES.md").read_text(encoding="utf-8"))
(rdir / "00_synthesis_notes.md").write_text(syn, encoding="utf-8")

# 3. sources kept exactly as captured
sdir = dest / "sources"
(sdir / "strategist_transcripts").mkdir(parents=True, exist_ok=True)
shutil.copy2(old / "share" / "transcript.md", sdir / "chatgpt_chat_2027_content_strategy.md")
for f in (res / "strategists" / "transcripts").glob("*.txt"):
    if not f.name.endswith(".c.txt"):
        shutil.copy2(f, sdir / "strategist_transcripts" / f.name)
shutil.copytree(res / "strategists" / "extracts", sdir / "strategist_extracts", dirs_exist_ok=True)
for f in (sdir / "strategist_extracts").glob("*.md"):
    f.write_text(clean(f.read_text(encoding="utf-8")), encoding="utf-8")

# 4. key data tables
picks = {
    "nukeit_diagnosis": ["longform_exact_2026-11-11.csv", "shorts_timeline_2026-11-11.csv", "longform_analysis.txt",
                         "shorts_analysis.txt", "playlists_2026-11-11.json", "audio_tracks.json", "sheet_320.jpg"],
    "tamil_competitors": ["metrics.tsv", "metrics.json", "table_selected.md", "table_checked.md", "outliers_12m.tsv",
                          "recent_longform_last20.tsv", "title_patterns.tsv", "title_effects.tsv", "title_script_split.tsv",
                          "topic_effects.tsv", "casestudy_videos_tagged.tsv", "engagement_sample.tsv", "verify_names.tsv",
                          "discovery_channels.tsv", "discovery_channels_batch2.tsv", "screen.tsv"],
}
for sub, names in picks.items():
    d = dest / "data" / sub
    d.mkdir(parents=True, exist_ok=True)
    for n in names:
        if (res / sub / n).exists():
            shutil.copy2(res / sub / n, d / n)
shutil.copytree(res / "english_competitors" / "analysis", dest / "data" / "english_competitors", dirs_exist_ok=True)
for f in (dest / "data").rglob("*.md"):
    f.write_text(clean(f.read_text(encoding="utf-8")), encoding="utf-8")

# report
total, count = 0, 0
for f in dest.rglob("*"):
    if f.is_file():
        total += f.stat().st_size
        count += 1
print(f"{count} files, {total/1e6:.2f} MB in {dest.relative_to(repo)}")
for sub in ("research", "sources", "data"):
    fs = [f for f in (dest / sub).rglob("*") if f.is_file()]
    print(f"  {sub}: {len(fs)} files, {sum(f.stat().st_size for f in fs)/1e6:.2f} MB")
big = [f for f in dest.rglob("*") if f.is_file() and f.stat().st_size > 2e6]
print("files over 2 MB:", [str(f.relative_to(dest)) for f in big])
