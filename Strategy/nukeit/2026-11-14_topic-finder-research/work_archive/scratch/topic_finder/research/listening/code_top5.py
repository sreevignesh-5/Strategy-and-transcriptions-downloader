"""Hand codes (by the analyst, after reading) for the top 5 most-liked viewer comments of each video.
Codes: REV extends or repeats the reveal / cynic agreement; OWN adds own example, experience or nostalgia;
PROD production, editing or presenter praise; CLAR clarity or 'I learned' praise; CORR correction or pushback;
POL political; LOC Tamil or local pride / local brand loyalty; SKEP suspects promotion or hype; JOKE joke, meme, movie reference;
PAIN money pain or anger at system; REQ topic request; GREET fan greeting; ANS answers a riddle the video asked; FMT format complaint or confusion.
Output: top5_coded.tsv and a summary printed to stdout."""
import os, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
codes = ('FMT PROD JOKE PROD JOKE JOKE JOKE JOKE JOKE JOKE '      # 0-9
         'PROD REQ PROD CORR REQ LOC LOC LOC REV REV '            # 10-19
         'CLAR CLAR JOKE CLAR PAIN PAIN PAIN OWN POL PAIN '       # 20-29
         'PAIN PAIN PAIN PAIN PAIN POL PROD POL POL POL '         # 30-39
         'CORR OWN OWN SKEP GREET CLAR CLAR SKEP JOKE LOC '       # 40-49
         'GREET GREET GREET GREET GREET REQ GREET GREET GREET GREET '  # 50-59
         'GREET GREET GREET GREET GREET OWN PAIN FMT JOKE PAIN '  # 60-69
         'CORR CORR JOKE CORR CORR REV REV REV PAIN REV '         # 70-79
         'OWN OWN CLAR LOC OWN CORR JOKE CORR CORR CORR '         # 80-89
         'REV PROD CLAR PROD PROD PROD CORR REQ OWN OWN '         # 90-99
         'CORR CORR JOKE REV PROD GREET REQ PROD CLAR CLAR '      # 100-109
         'POL POL POL PROD JOKE PROD PAIN PROD CLAR JOKE '        # 110-119
         'PROD PROD PROD LOC PROD OWN OWN REV PROD CLAR '         # 120-129
         'REV REV CORR PROD POL JOKE CORR PROD REQ CORR '         # 130-139
         'JOKE JOKE REV OWN REV SKEP JOKE CORR CORR CORR '        # 140-149
         'CLAR PROD OWN OWN REV CORR FMT JOKE OWN OWN '           # 150-159
         'OWN GREET OWN REQ PROD SKEP SKEP CORR SKEP CORR '       # 160-169
         'OWN OWN OWN OWN OWN CORR PROD OWN OWN PROD '            # 170-179
         'ANS ANS ANS ANS ANS OWN OWN SKEP OWN OWN '              # 180-189
         'PAIN OWN PROD REQ CORR').split()                        # 190-194
d = pd.read_csv(os.path.join(HERE, 'top5_for_coding.tsv'), sep='\t')
assert len(codes) == len(d), (len(codes), len(d))
d['code'] = codes
d['side'] = d.group.map(lambda g: 'nukeit' if g.startswith('nukeit') else 'competitor')
d.to_csv(os.path.join(HERE, 'top5_coded.tsv'), sep='\t', index=False)
for side, s in [('ALL', d), ('nukeit', d[d.side == 'nukeit']), ('nukeit_long', d[d.group == 'nukeit_long']),
                ('nukeit_shorts', d[d.group == 'nukeit_shorts']), ('competitor', d[d.side == 'competitor'])]:
    t = s.groupby('code').agg(n=('likes', 'size'), likes=('likes', 'sum')).sort_values('likes', ascending=False)
    t['n_pct'] = (100 * t.n / t.n.sum()).round(1)
    t['like_pct'] = (100 * t.likes / t.likes.sum()).round(1)
    # share of videos where this code is the #1 comment
    top1 = s[s['rank'] == 1].code.value_counts()
    t['top1_videos'] = top1.reindex(t.index).fillna(0).astype(int)
    print('=====', side, 'comments', len(s), 'videos', s.video_id.nunique())
    print(t.to_string())
