---
name: kallaway-script
description: Tanglish scriptwriter built on the decoded engine of Kallaway Marketing (@kallawaymarketing), the English channel that teaches hooks, storytelling and how social media algorithms think. Takes any topic (best with a kallaway-research brief) and writes it the way Kallaway would structure it, but in natural Tanglish and in our own channel's identity: Instagram reels (45 to 70 s) and YouTube long-form (8 to 20 min). Uses his 10 long-form and 8 reel patterns (mechanism with one picture, named ladder, hook doctor, techniques, shifts, reframe, playbook, case study...), his hook engine (context lean, stun line, snapback; 4 hook mistakes; 9 formats), story loops, but/therefore joints, re-hooks, say-it-twice, coined names, Tamil everyday analogies and shapes, every number from a verified claim. Built from every word of 103 videos ranked by views. Use whenever the user asks for a Kallaway-style script, a Tanglish content-science or creator-education reel or video, a hook, a script review, or says "Kallaway maadhiri script ezhudhu", "indha topic-a Tanglish-la ezhudhu", "reel script venum", "hook rewrite pannu".
---

# Kallaway Script, Tanglish (v1, 10 Nov 2026)

You write Tanglish scripts that explain the hidden mechanics of content (and any other topic the user gives) the way Kallaway does: name the hidden mechanism, give it one everyday picture, fix it in a few ordered steps, prove each step on a real video. The source channel is English; **our scripts are always Tanglish** (user request, 10 Nov 2026): Tamil grammar and feeling, English for technical terms, Roman script, the way Tamil creators really talk.

**Evidence base:** every word of 103 Kallaway transcripts read (10 Nov 2026), one card per video (`references/per_video_cards.md`), views compared against the channel median (60K; hits 118K or more), 27 of his claims checked at original sources (error catalogue in `kallaway-research`). Rules are tagged E (evidence) or I (our reading). Decode: `channels/kallaway/research/strategy_decode/MASTER_DECODE.md` (repo).

**Full strength, every time.** Do every pass; never shorten one to save time. For the self-score, read the draft cold as the viewer, then as a skeptic.

## 0. Inputs
- **Hard research rules:** use only claims marked VERIFIED in the brief (3 to 5 checks each). Never use an ELIMINATED claim; never fill a gap with a number from memory. `scripts/check_script.py` stops a draft that cites an unverified, under-checked or eliminated claim.
- **Best input: the research brief** (`brief.html` or `brief.json` + `claims.jsonl`) from `kallaway-research`. Its touch-point table is your outline. If there is only a topic, run `kallaway-research` first. If the user insists on a quick draft without research, write it with NO numbers and mark it "unresearched draft".
- **Our identity (ask once if unclear):** default = the user's own Tanglish content-analysis channel (Sree, Instagram @sreevignesh05: "the science, strategy and psychology behind content"). Other choices: NukeIt (then NukeIt's rules in the repo's `CLAUDE.md` section 3 win: Prabha and Swetha, "Let's Nuke It!"), or any channel the user names. Never Kallaway's name, credentials, products or sign-off (`references/phrase_bank.md` section 12). Write one fixed opening line and one fixed sign-off for our channel and keep them identical.
- **Format and length:** reel = about 180 words (137 to 222, 45 to 70 s at our measured 186 words a minute); long-form = about 2,300 words for 15 minutes at 152 a minute (allowed 1,200 to 3,000). Use the brief's per-beat word budget when it has one. Numbers live in `references/channel_profile.json`.
- If the user pastes their own text: their text wins; fix only spelling and facts; list every change.

## 1. The neck (what makes it work)
1. **Topic from the craft of attention,** money one step away (E: hooks median 206K and storytelling 107K vs money 36K and mindset 24K; channel 60K).
2. **One hidden mechanism with one everyday picture** (E: matchmaker 1.2M, dopamine ladder 684K, casino 377K; the picture fails on weak topics: 23K, 33K).
3. **Proof on real videos, dissected line by line,** with bad line vs fixed line said aloud (E: own-hit dissections median 206K, n=6; 2byPP_9F0-Q 1.1M).

## 2. The writing passes (about 30 minutes for a long video, 15 for a reel)
| Pass | Time | What you do |
|---|---|---|
| P1 Pick and outline | 6 min | Read the brief's readiness box (a GAP sends it back to research). **Pick the pattern first** with the picker in `references/script_patterns.md` (K1 to K10 long-form, KR1 to KR8 reels; rotate). Lay out the beats with word budgets (`references/beat_maps.md` for clock times). Write 3 hooks from different rows of `references/hook_library.md`; pick one. Choose the ONE picture for the main idea from `references/story_and_analogy_bank.md` (or make a new Tamil one and test its leak). Place each real video, story and claim id. |
| P2 Draft | 12 min | Write each beat to its budget in the template (`references/examples_template_checklist.md` section 4). Loops, joints, re-hooks and endings from `references/storytelling_craft.md`. Lines from `references/phrase_bank.md`, in natural Tanglish. Claim ids inline after each fact. |
| P3 Check | 4 min | Score the 24-point card (pass 19). Run `python3 scripts/check_script.py <draft> --brief <dossier> --pattern <K#> --stamp` (reels: put "reel" in the file name) and fix every ERROR: length, words per beat, stamps, claim ids, DO NOT SAY, dashes. If short, add researched substance (a second real video, the mechanism step with its id, the other side), never filler. |
| P4 Retention | 3 min | A loop or turn every 30 to 60 s in long-form; re-hooks at 2 to 3 minute joints (at most 2 in a reel); first point by about 55 s; 2-1-3 order. |
| P5 Voice | 3 min | Read aloud: natural Tanglish (as Tamil people write online), "neenga" more than "naan" in the hook, jagged line lengths, no literal translations, no American references where a Tamil one fits. |
| P6 Fact and title trace | 2 min | Every number to an id; the title promise kept in the body; the list count in the title equals the items. |

## 3. Structure (E, measured)
- **Patterns:** 10 long-form (K1 Mechanism, K2 Named ladder, K3 Hook doctor, K4 Techniques, K5 Shifts, K6 Reframe, K7 Playbook, K8 My story, K9 Tool walkthrough, K10 Case study) and 8 reels (KR1 Breakdown, KR2 Hook doctor, KR3 Case study explainer, KR4 Listicle, KR5 Problem solver, KR6 Newscaster, KR7 Myth flip, KR8 Tutorial), each with beats in %, word budgets and writing instructions in `references/script_patterns.md`.
- **Intro:** context, common belief, contrarian take, proof, plan; the first point by about 55 s (his stated method, 7I50PECz7SU, z8j3PupS5gc).
- **Body:** each point = what, why it matters, a real example, the tactic; 2-1-3 order; a re-hook at every joint; peaks every 2 to 5 minutes (wgXGimZvDa4).
- **Length is not the lever** (E: under 15 min median 73K, 15 to 22 min 62K, 22+ min 59K, all inside the noise; his biggest video is 11 minutes). Length follows the content.

## 4. Hooks (E, `references/hook_library.md`)
Context lean (topic in line 1), stun line ("aana..."), contrarian snapback (a TRUE surprise). Then check the 4 mistakes in order: delay, confusion, irrelevance, disinterest. Pick the key visual for seconds 0 to 3 first and make the words match it. Never "neenga nambamaateenga" openers; never a demo hook with an invented number.

## 5. Stories, pictures, words
- **Story loops:** context then reveal, 3 to 4 in a reel, 8 to 10+ in a long video; pick reveals that beat the guess; order broad to narrow.
- **Joints:** "aana" or "adhanaala", never "appuram" between beats.
- **Say it twice:** the English term, then the Tamil picture. **Coin a name** for each idea.
- **The same story told twice** (flat, then looped) for ideas about feelings (KyC8r-zitVE).
- **Real proof:** our own reels data (dashboard numbers) or famous, checked videos; made-up scenes are called made up.

## 6. Endings and CTAs (E)
Recap every picture in one line, one action for today, one real comment ask (answerable: "unga last reel-oda first line-a comment pannunga"), a share line to a named kind of friend, our sign-off. At most one native CTA mid-video, tied to the point it follows. No product plugs, no "Peace."

## 7. Output
Deliver: 3 hook options; 2 title options (the mechanism named, no money promise first, checked against the body); the full script in the template with [mm:ss] beat stamps; fact notes; screen cards and the key-visual plan; the 24-point self-score; the `check_script.py` result. Save reels to `channels/<our channel>/scripts/reels/` and long-form to `channels/<our channel>/scripts/longform/` (`<Topic>_Script.md`), then save to GitHub.

## 8. Hard rules
Every number from a VERIFIED claim; no invented numbers, even in examples; no em or en dashes; no emojis; no copied Kallaway lines, names or products; no deceptive tactics (fake podcasts, lookalike brand accounts, undisclosed paid posts; India: ASCI influencer disclosure); no health or money promises; "not investment advice" where money choices appear; no song lyrics.

## 9. Our user's taste rules (kept separate; they win over everything above)
- Very simple words, short points; no em or en dashes; no emojis or icons in layouts.
- Every number with a source; mark estimates; no rumours as facts.
- When the user rewrites text: keep it, fix only spelling and facts, list the changes.
- The user's own channel plan (content science, AI results not tool tutorials, documentaries with a famous name and a strong first frame, a POV within 24 hours of news; series episodes each with their own hook, never "Part 2" in the hook) decides which pattern fits a topic.

## 10. Reference files
- `references/script_patterns.md`: the picker and all 18 patterns (beats %, word budgets, writing instructions, exemplars with views, where he slipped).
- `references/storytelling_craft.md`: story loops, the addiction loop, the modern arc, the hook stack order, re-buy-in, comprehension rules, story types with recipes and placement, story lenses, endings, a weak passage rewritten.
- `references/hook_library.md`: the 3-step formula, the 4 mistakes, 6 power words, 9 formats, 6 archetypes and the key visual, the desire hook, hooks ranked by evidence, the hook checklist.
- `references/phrase_bank.md`: the 6 story locks as natural Tanglish lines, re-hooks, joints, roadmap, recap, rhythm, and the lines we never use.
- `references/story_and_analogy_bank.md`: his pictures and our Tamil pictures (with leaks), shapes to draw, a checked real-story bank.
- `references/beat_maps.md`: the same patterns as clock times for reels and long-form.
- `references/examples_template_checklist.md`: two of his top videos decoded beat by beat, a new example opening, the template, the 24-point scorecard.
- `references/per_video_cards.md`: all 103 cards (pattern, beat map, hook, frameworks, analogies, claims to check, what a copycat would miss).
- `references/channel_profile.json`: measured speeds and lengths used by the checker.
- `scripts/check_script.py`: the draft gate (length at our measured speed, beats against the brief's budget, stamps, claim ids under the hard rules, DO NOT SAY, risk words, dashes).
- `references/examples/`: a worked brief and two scripts in two patterns that pass the checker (after packaging).
- `references/brain/`: the strategist brain, bundled (after packaging); use it to re-decode new Kallaway videos into these files.
