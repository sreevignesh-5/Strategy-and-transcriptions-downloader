---
name: nukeit-deliverable-preferences
description: How the user wants NukeIt topic briefs and scripts written and laid out (voice, length, format rules learned from corrections)
metadata:
  type: feedback
---
Rules the user gave while reviewing the NukeIt briefs and scripts (Oct 2026). CLAUDE.md section 3 has the same rules; keep both in sync.

General:
- Write as "we/our" (speaking to the founder as a teammate), never "his/he". No "pick any" lines, no long intros, no "how these were picked" section. Short reasoning only.
- Very short, point-wise, easy English a 10-year-old can follow. Chat replies very short too, unless the user asks for detail.
- Every claim backed by verified data with a source link; flag tracker/estimate numbers. Never present rumours as fact.
- No em dashes or en dashes anywhere. No emojis/icons in layouts (looks "AI"); clean centred text instead.
- Name things precisely (cricket teams by league, exact dated events like "IPL auction likely 15-16 Dec 2026, Goa").
- Add Tamil cinema references only where they are factual (e.g. Ajith Kumar for Campa Energy).
- When the user rewrites text: apply their text, fix only spellings/facts and say what was changed.
- Big work (topics, research, decodes): read every source fully, analyse first, 3-4 rounds, independent judges and a skeptical fact-check, say what is evidence vs judgment. Depth over speed. Small fixes: fast, change nothing else, list what changed.
- One agent only while building (user rule, 5 Nov 2026, clarified the same day): do big creation work in one session, no subagents or parallel agents (they burn tokens too fast); time is fine. Never skip or shorten a step to save tokens: do the full request with 100% accuracy, and save tokens by working smarter (scripts, summaries first, write to disk once, focused searches). The finished skills run at full strength when used later.
- Research hard rules (5 Nov 2026; the user researches in Claude Code): Deep Research runs 60 to 120 minutes by type and category, never less, never idle; every claim checked 3 to 5 times against independent sources (5 for hook, title and payoff numbers, with the original document); conflicts searched until the original settles them; anything still unclear or wrong is eliminated; only verified claims reach the brief and script. Enforced by research_guard.py, make_brief.py and check_script.py. After a refusal (HOLD) it must do the real work at once (the printed DO NOW list: more checks, originals, conflicts, stories, the other side); it never waits, sleeps or ends the turn to come back later. The clock counts only worked minutes (a gap over 6 minutes between logged actions is idle), and at least half of the logged actions must be real checks (user rule, 5 Nov 2026).
- Never delete the user's audio or vocals (decision 21 Oct 2026): Desktop\Transcription download\audio and \vocals, Downloads\Nuke assets\auidos, or any audio/video file. They are not on GitHub.

Topics:
- Mix NOW topics (dated news peg, posting window) with TIMELESS ones, and label each. Every pick is a different subject area.
- No repeats of a subject NukeIt already made, unless it has a clearly new angle or fresh hook (e.g. Sun TV through the Anirudh and Kaviya Maran wedding).
- Titles must copy NukeIt's own title templates (e.g. "X Is NOT Y 😳 It's a ₹… Empire #tamil", "This One Family Controls…!", "Don't Buy X Until You Know This One Thing").
- Angles must flip a familiar thing the way NukeIt does ("X is not Y, it's Z"), told in layman terms.

Briefs:
- Long-form (model channels/nukeit/briefs/nukeit_topic_brief.html): top line "N tied to this month's news, N timeless. Every number checked on <date>." Each card: 2 titles, Why this topic ("Strategy:" first line), Why now, Why Tamil people will click, The angle, Opening, Money map (4-6 plain boxes as cause and effect, one number each, no icons), Video flow (7-8 steps linked by But/So), Numbers (checked), Careful ("we should..."). End with "Also checked (backups)".
- Reels (model channels/nukeit/briefs/nukeit_reels_brief.html): topic, angle, why this, why now, story flow, checked numbers, careful line. No titles, no money map. 2-3 pages in total.
- Each deliverable type gets its own new page. When revising, keep the same size and layout. Render at desktop and phone width before publishing.
- Openings: replicate NukeIt's opening structure and words (Tanglish), one punchy line per row with zigzag line lengths, end "Let's Nuke It!". Zigzag = join the first two short sentences into one long line, then a short punch line, alternating. The user often rewrites openings.

Scripts:
- Headings: Hook, then "Layer 1: <short name>" to "Layer N: <short name>", then Payoff. Crisp, info-packed, NukeIt's own wording. Reference: channels/nukeit/scripts/reels/Reel1_Anirudh_Hukum_Script.md.
- Speakers: Prabha (never "Host"; user correction, 20 Oct 2026) and Swetha. NukeIt's own published reels use Swetha and Prasanna; still use Prabha + Swetha in new scripts, including "Prasanna skit" cards, unless the user says otherwise.
- Natural Tanglish: check wording against how Tamil people write online (Tamil Reddit, Instagram comments).
- Claude's drafts start from the playbook checklist, but the user has final say. Never re-add items they cut. Approved scripts (Reel 1) stay exactly as written; see channels/nukeit/scripts/reels/Reel1_review_notes.md.

**Why:** the brief is handed to the NukeIt founder, so it must read like the channel and be instantly explainable.
**How to apply:** follow these on every NukeIt brief/script; ask before adding sections the user removed. Related: [[nukeit-project-context]], [[nukeit-scripting-playbook]].
