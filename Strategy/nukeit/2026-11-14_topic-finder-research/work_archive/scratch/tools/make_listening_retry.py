"""Build a one-agent workflow script that reruns only agent 4 (Tamil audience listening),
copying the shared CONTEXT and the agent 4 prompt exactly from the original research script.
usage: python -X utf8 make_listening_retry.py <original.js> <out.js>"""
import sys
from pathlib import Path

src = Path(sys.argv[1]).read_text(encoding="utf-8")
lines = src.splitlines()
start_ctx = next(i for i, l in enumerate(lines) if l.startswith("const A = args"))
end_ctx = next(i for i, l in enumerate(lines) if l.startswith("phase('Our videos')"))
start_r4 = next(i for i, l in enumerate(lines) if l.startswith("const r4 = await agent("))
end_r4 = next(i for i, l in enumerate(lines) if "label: 'Tamil audience listening'" in l)

context = "\n".join(lines[start_ctx:end_ctx]).rstrip()
r4 = "\n".join(lines[start_r4:end_r4 + 1])

note = (
    "NOTE: this is a rerun. The first attempt at this task stopped after a few minutes because the internet "
    "connection dropped (API error ENOTFOUND); it saved nothing, so start fresh. Save raw data to files as you go "
    "(one file per video or feed) so work is not lost if the connection drops again. If a request fails with a "
    "network error, wait 30 to 60 seconds and retry a few times before moving on.\\n"
)
# put the rerun note right after the task line of agent 4
marker = "YOUR TASK (agent 4 of 5):"
assert r4.count(marker) == 1
r4 = r4.replace(marker, note + marker, 1)

meta = """export const meta = {
  name: 'nukeit-topic-finder-listening-retry',
  description: 'Rerun of agent 4 only (Tamil audience listening) after a network cut stopped it',
  phases: [
    { title: 'Listening', detail: 'Tamil viewer comments, Reddit, Tamil news, Instagram (rerun)' },
  ],
}
"""
body = f"""{meta}
{context}

phase('Listening')
{r4}

const t = typeof r4 === 'string' ? r4 : JSON.stringify(r4 || '')
return {{ r4: {{ chars: t.length, head: t.slice(0, 600) }} }}
"""
Path(sys.argv[2]).write_text(body, encoding="utf-8", newline="\n")
print("written", sys.argv[2], len(body), "chars")
