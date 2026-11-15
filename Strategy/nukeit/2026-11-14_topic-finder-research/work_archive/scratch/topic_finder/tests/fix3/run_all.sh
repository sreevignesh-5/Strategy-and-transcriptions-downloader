#!/usr/bin/env bash
# Fix round 3: rescore, pages, and every check. Safe to rerun.
S="<scratch folder>"
R="$S/repo"; SK="$R/.claude/skills/nukeit-topic-finder"; F3="$S/topic_finder/tests/fix3"
D="$R/Strategy/nukeit/2026-11-14_topic-finder-research"
cd "$R" || exit 9
echo "== rescore today"
python -X utf8 "$SK/scripts/score_topics.py" channels/nukeit/research/topic_finder/2026-11-14/candidates.json \
  --scorer-offsets channels/nukeit/research/topic_finder/scorer_offsets.json > "$F3/score_out.txt" 2>&1; echo "score exit $?"
python -X utf8 "$SK/scripts/make_page.py" channels/nukeit/research/topic_finder/2026-11-14/scored.json > "$F3/page_out.txt" 2>&1; echo "page exit $?"
grep -i "warn" "$F3/page_out.txt"
echo "== example page"
rm -rf "$F3/ex_run"; mkdir -p "$F3/ex_run"
(cd "$F3/ex_run" && python -X utf8 "$SK/scripts/score_topics.py" "$SK/assets/candidates_example.json" --out-dir "$F3/ex_run/out" --run-date 2026-11-14 > "$F3/ex_score_out.txt" 2>&1; echo "ex score exit $?"
 python -X utf8 "$SK/scripts/make_page.py" "$F3/ex_run/out/2026-11-14/scored.json" --out "$D/example_topics_page_2026-11-14.html" > "$F3/ex_page_out.txt" 2>&1; echo "ex page exit $?")
echo "== selftest"
(cd "$F3" && python -X utf8 "$SK/scripts/selftest.py" > "$F3/selftest_out.txt" 2>&1; echo "selftest exit $?"); tail -1 "$F3/selftest_out.txt"
echo "== syntax"
(cd "$SK/scripts" && python -X utf8 "$S/topic_finder/tests/verify2/syntax_check.py" *.py > "$F3/syntax_out.txt" 2>&1; echo "syntax exit $?"
 python -X utf8 "$S/topic_finder/research/fstring311_check.py" *.py > "$F3/fstring_out.txt" 2>&1; echo "fstring311 exit $?")
grep -c " ok" "$F3/syntax_out.txt"; tail -1 "$F3/syntax_out.txt"
echo "== validate"
python -X utf8 docs/skill_build_log/master_v2/validate_skills.py nukeit-topic-finder > "$F3/validate_out.txt" 2>&1; echo "validate exit $?"; tail -1 "$F3/validate_out.txt"
python -X utf8 docs/skill_build_log/master_v2/validate_skills.py > "$F3/validate_all_out.txt" 2>&1; echo "validate all exit $?"; tail -1 "$F3/validate_all_out.txt"
echo "== snapshots and zip"
python -X utf8 docs/skill_build_log/master_v2/build_snapshots.py > "$F3/build_snapshots_out.txt" 2>&1; echo "snapshots exit $?"
python -X utf8 docs/skill_build_log/master_v2/build_zip.py > "$F3/build_zip_out.txt" 2>&1; echo "zip exit $?"; tail -1 "$F3/build_zip_out.txt" | sed 's#C:.*scratchpad#<w>#'
rm -rf "$F3/zipx"; mkdir -p "$F3/zipx"
(cd "$F3" && python -X utf8 "$S/topic_finder/tests/verify2/zipcheck.py" "$R/deliverables/channel_skills_master_2026-11-05.zip" "$SK" "$F3/zipx" > "$F3/zipcheck_out.txt" 2>&1; echo "zipcheck exit $?")
sed 's#C:.*scratchpad#<w>#g' "$F3/zipcheck_out.txt"
echo "== offline example from the zip"
Z="$F3/zipx/nukeit-topic-finder"; rm -rf "$F3/chat_sim"; mkdir -p "$F3/chat_sim"
(cd "$F3/chat_sim" && env -u CLAUDECODE HTTPS_PROXY=http://127.0.0.1:9 HTTP_PROXY=http://127.0.0.1:9 python -X utf8 "$Z/scripts/env_check.py" > env_out.txt 2>&1; echo "env exit $?"; grep "MODE=" env_out.txt
 env -u CLAUDECODE HTTPS_PROXY=http://127.0.0.1:9 HTTP_PROXY=http://127.0.0.1:9 python -X utf8 "$Z/scripts/score_topics.py" "$Z/assets/candidates_example.json" --out-dir "$F3/chat_sim/out" --run-date 2026-11-14 > score_out.txt 2>&1; echo "score exit $?"
 env -u CLAUDECODE python -X utf8 "$Z/scripts/make_page.py" "$F3/chat_sim/out/2026-11-14/scored.json" --out "$F3/chat_sim/example.html" > page_out.txt 2>&1; echo "page exit $?")
cmp "$F3/chat_sim/example.html" "$D/example_topics_page_2026-11-14.html" && echo "EXAMPLE PAGE IDENTICAL"
echo "== today page reproduces"
rm -rf "$F3/rerun"; mkdir -p "$F3/rerun"
(cd "$F3/rerun" && python -X utf8 "$SK/scripts/score_topics.py" "$R/channels/nukeit/research/topic_finder/2026-11-14/candidates.json" --scorer-offsets "$R/channels/nukeit/research/topic_finder/scorer_offsets.json" --out-dir "$F3/rerun/out" > score.txt 2>&1
 python -X utf8 "$SK/scripts/make_page.py" "$F3/rerun/out/2026-11-14/scored.json" --out "$F3/rerun/page.html" > page.txt 2>&1)
cmp "$F3/rerun/page.html" "$R/channels/nukeit/briefs/topic_finder/2026-11-14_topics.html" && echo "TODAY PAGE IDENTICAL"
echo "== privacy"
grep -rln -i "<user>\|AppData\|C:/Users\|sreev\|d82a46ded03a310c" "$D" "$SK" channels/nukeit/research/topic_finder/2026-11-14 channels/nukeit/research/topic_finder/prediction_log.csv channels/nukeit/research/topic_finder/scorer_offsets.json channels/nukeit/briefs/topic_finder | grep -v "/cache/" ; echo "privacy grep done"
echo "== page length"
python -X utf8 "$F3/measure3.py" "$F3/measure" "$R/channels/nukeit/briefs/topic_finder/2026-11-14_topics.html" 375 812 390 844 360 800 412 915 | grep "x"
echo "run_all done $(date)" >> "$F3/progress.txt"
