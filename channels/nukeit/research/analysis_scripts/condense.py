# condense.py: one-off reading helper. Removes [cite: N] markers and turns SRT-style transcripts
# (the Gemini files) into one '[m:ss] text' line per caption.
# Run from the repo root: python -I channels/nukeit/research/analysis_scripts/condense.py <transcript.txt> [more files]
import re,sys
sys.stdout.reconfigure(encoding='utf-8')
for f in sys.argv[1:]:
    t=open(f,encoding='utf-8').read()
    t=re.sub(r"\[cite: ?\d+\]","",t)
    print("=====",f)
    if "-->" in t:
        blocks=re.split(r"\n\s*\n",t.strip())
        out=[]
        for b in blocks:
            ls=b.strip().splitlines()
            ts=None;txt=[]
            for l in ls:
                m=re.match(r"(\d+):(\d+):(\d+),\d+ -->",l)
                if m: ts=int(m.group(1))*3600+int(m.group(2))*60+int(m.group(3)); continue
                if re.fullmatch(r"\d+",l.strip()): continue
                txt.append(l.strip())
            if ts is not None: out.append(f"[{ts//60}:{ts%60:02d}] "+" ".join(txt))
        print("\n".join(out))
    else:
        print(t)
