"""Copy text files with private local paths replaced by neutral labels.
usage: python -X utf8 clean_paths.py <src_dir> <dst_dir> src=dst ..."""
import re
import sys
import pathlib

BS = chr(92)
SEP = '[/' + BS + BS + ']+'
HOME = 'C:' + SEP + 'Users' + SEP + '(?:<user>|<user>)'
TMP = HOME + SEP + 'AppData' + SEP + 'Local' + SEP + 'Temp' + SEP + 'claude' + SEP + '[0-9a-f]+' + SEP + '[0-9a-f-]+' + SEP + 'scratchpad'
PATS = [
    (TMP + SEP + 'topic_finder', '<work folder>'),
    (TMP + SEP + 'repo', '<repo>'),
    (TMP, '<scratch folder>'),
    (HOME + SEP + BS + '.claude' + SEP + 'projects' + SEP + '[^' + BS + 's"\x27\x60)' + BS + ']]+', '<claude session folder>'),
    (HOME, '<home>'),
    ('<user>|<user>', '<user>'),
    ('<email-user>@[A-Za-z0-9.]+', '<email>'),
]
LEFT = 'AppData|Users[/' + BS + BS + ']|<user>|<user>|<email-user>@|<owner>'

src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
dst.mkdir(parents=True, exist_ok=True)
for pair in sys.argv[3:]:
    s, d = pair.split('=', 1)
    t = (src / s).read_text(encoding='utf-8')
    for p, r in PATS:
        t = re.sub(p, r, t)
    (dst / d).write_text(t, encoding='utf-8', newline='\n')
    print(d, len(t), 'leftover:', re.findall(LEFT, t)[:5])
