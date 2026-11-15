"""Pull every 'please make a video on X' style comment (Tamil script, Tanglish, English) into requests_raw.txt,
grouped by channel and sorted by likes, for a human to cluster into topics.
Usage: python -X utf8 requests_extract.py"""
import os, re, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
PAT = re.compile(r'(?:pathi|patthi|pathiya|about|regarding)\b.{0,40}(?:video|vdo|vedio|vidio)'
                 r'|(?:video|vdo|vedio|vidio|explain).{0,20}(?:podunga|poduga|podu\b|pannunga|pannuga|pannu\b|venum|please|pls|plz|make|do\b)'
                 r'|next video|part ?2|make (?:a |one )?video|do (?:a |one )?video|video on |video for '
                 r'|சொல்லுங்க|போடுங்க|போடவும்|பற்றி.{0,20}வீடியோ|வீடியோ போட|explain pannu|sollunga|solunga|suggest', re.I)
d = pd.read_csv(os.path.join(HERE, 'comments_all.tsv'), sep='\t')
d = d[~d.is_uploader]
m = d[d.text.fillna('').str.contains(PAT)]
with open(os.path.join(HERE, 'requests_raw.txt'), 'w', encoding='utf8') as f:
    f.write(f'{len(m)} request-like comments\n')
    for g, s in m.groupby('group'):
        f.write(f'===== {g} {len(s)}\n')
        for _, r in s.sort_values('likes', ascending=False).iterrows():
            f.write(f'[{r.likes}] {str(r.text)[:200]}\n')
print('requests', len(m))
