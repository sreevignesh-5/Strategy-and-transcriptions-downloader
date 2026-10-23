# longform_transcript_stats.py: one-off pace check on 4 long-form NukeIt transcripts
# (Land, Kinder Joy, Gold, Banks): words, words per second, connector words, numbers per minute, question marks.
# Used while decoding the long-form style (chat 2, 20 Oct 2026).
# Run from the repo root: python -I channels/nukeit/research/analysis_scripts/longform_transcript_stats.py
# Paths were changed on 21 Oct 2026 from the old laptop folder (tanglish/...) to the repo folders below.
import re,sys
files={"land":"channels/nukeit/transcripts/longform_tanglish/Nuke by me transcripts/gemini-code-1792501277732.txt","kinder":"channels/nukeit/transcripts/longform_tanglish/Nuke by me transcripts/gemini-code-1792500908138.txt","gold":"channels/nukeit/transcripts/longform_tanglish/Nuke by me transcripts/gemini-code-1792502090773.txt","banks":"channels/nukeit/transcripts/longform_tanglish/AWpD714clhI.txt"}
conn=["aana","aanaa","so","seri","inga","ingadhaan","ingathaan","enna","ennanaa","ennanna","ippo","adhukku","adhukkapuram","because","enaa","yaena","yenenraal","actually","mukkiyama","mukkiyamaa","example","for example","think","paatheenganna","nu","theriyumaa","theriyuma"]
for k,f in files.items():
    t=open(f,encoding="utf-8").read()
    t=re.sub(r"\[cite: \d+\]","",t)
    if k!="banks":
        lines=[l for l in t.splitlines() if l.strip() and not re.match(r"^\d+$",l.strip()) and "-->" not in l]
        times=re.findall(r"--> (\d+):(\d+):(\d+)",t); h,m,s=map(int,times[-1]); dur=h*3600+m*60+s
    else:
        lines=[re.sub(r"^\[\d+:\d+\]\s*","",l) for l in t.splitlines() if l.strip()]
        dur=8*60+8  # Banks video length: 488 seconds (channels/nukeit/data/video_meta.json, id AWpD714clhI)
    text=" ".join(lines)
    text2=re.sub(r"\[\?\]|\[unclear\]","",text)
    words=re.findall(r"[\w₹%,.']+",text2)
    words=[w for w in text2.split() if w.strip()]
    low=text2.lower()
    print(k,"dur",dur,"words",len(words),"wps",round(len(words)/dur,2),"lines",len(lines))
    toks=re.findall(r"[a-z]+",low)
    from collections import Counter
    c=Counter(toks)
    print("  ",{w:c[w] for w in ["aana","aanaa","so","seri","inga","ingadhaan","ingathaan","ippo","enaa","because","mukkiyama","mukkiyamaa","paatheenganna","example","actually","adhukkapuram","yenenraal","yaena","think","sollanumna","sollanumnaa","adhaavadhu","ithu","idhu"]})
    nums=re.findall(r"\d[\d,.]*\s*(?:%|percentage|crore|crores|lakh|lakhs|billion|tonnes|tonne|dollars|rupees|years|months|days|weeks|x)?",text2)
    print("   numbers",len(nums),"per min",round(len(nums)/(dur/60),1))
    qs=text2.count("?")
    print("   question marks",qs)
