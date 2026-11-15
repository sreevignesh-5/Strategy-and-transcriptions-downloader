#!/usr/bin/env bash
S="<scratch folder>"
R="$S/repo"; SK="$R/.claude/skills/nukeit-topic-finder"; V3="$S/topic_finder/tests/verify3"; V2="$S/topic_finder/tests/verify2"
D="$R/Strategy/nukeit/2026-11-14_topic-finder-research"
echo "== selftest"
(cd "$V3" && python -X utf8 "$SK/scripts/selftest.py" > "$V3/selftest_out.txt" 2>&1; echo "selftest exit $?"); tail -2 "$V3/selftest_out.txt"
echo "== validate"
(cd "$R" && python -X utf8 docs/skill_build_log/master_v2/validate_skills.py nukeit-topic-finder > "$V3/validate_out.txt" 2>&1; echo "validate exit $?"; tail -2 "$V3/validate_out.txt"
 python -X utf8 docs/skill_build_log/master_v2/validate_skills.py > "$V3/validate_all_out.txt" 2>&1; echo "validate all exit $?"; tail -1 "$V3/validate_all_out.txt")
echo "== syntax"
(cd "$SK/scripts" && python -X utf8 "$V2/syntax_check.py" *.py > "$V3/syntax_out.txt" 2>&1; echo "syntax exit $?"
 python -X utf8 "$S/topic_finder/research/fstring311_check.py" *.py > "$V3/fstring_out.txt" 2>&1; echo "fstring311 exit $?")
grep -c " ok " "$V3/syntax_out.txt"; tail -1 "$V3/syntax_out.txt"
echo "== zip"
rm -rf "$V3/zipx"; mkdir -p "$V3/zipx"
(cd "$V3" && python -X utf8 "$V2/zipcheck.py" "$R/deliverables/channel_skills_master_2026-11-05.zip" "$SK" "$V3/zipx" > "$V3/zipcheck_out.txt" 2>&1; echo "zipcheck exit $?")
sed 's#C:.*scratchpad#<w>#g' "$V3/zipcheck_out.txt"
echo "== offline example from zip, network blocked (dead proxy + in-process socket block)"
Z="$V3/zipx/nukeit-topic-finder"; rm -rf "$V3/chat_sim"; mkdir -p "$V3/chat_sim"
(cd "$V3/chat_sim" && env -u CLAUDECODE HTTPS_PROXY=http://127.0.0.1:9 HTTP_PROXY=http://127.0.0.1:9 python -X utf8 "$V3/netblock.py" "$Z/scripts/env_check.py" > env_out.txt 2>&1; echo "env exit $?"; grep "MODE=" env_out.txt
 env -u CLAUDECODE HTTPS_PROXY=http://127.0.0.1:9 HTTP_PROXY=http://127.0.0.1:9 python -X utf8 "$V3/netblock.py" "$Z/scripts/score_topics.py" "$Z/assets/candidates_example.json" --out-dir "$V3/chat_sim/out" --run-date 2026-11-14 > score_out.txt 2>&1; echo "score exit $?"
 env -u CLAUDECODE HTTPS_PROXY=http://127.0.0.1:9 HTTP_PROXY=http://127.0.0.1:9 python -X utf8 "$V3/netblock.py" "$Z/scripts/make_page.py" "$V3/chat_sim/out/2026-11-14/scored.json" --out "$V3/chat_sim/example.html" > page_out.txt 2>&1; echo "page exit $?"
 env -u CLAUDECODE HTTPS_PROXY=http://127.0.0.1:9 HTTP_PROXY=http://127.0.0.1:9 python -X utf8 "$V3/netblock.py" "$Z/scripts/selftest.py" > selftest_zip_out.txt 2>&1; echo "zip selftest exit $?"; tail -1 selftest_zip_out.txt)
cmp "$V3/chat_sim/example.html" "$D/example_topics_page_2026-11-14.html" && echo "EXAMPLE PAGE IDENTICAL TO DOSSIER"
echo "== today page reproduces"
rm -rf "$V3/rerun"; mkdir -p "$V3/rerun"
(cd "$V3/rerun" && python -X utf8 "$SK/scripts/score_topics.py" "$R/channels/nukeit/research/topic_finder/2026-11-14/candidates.json" --scorer-offsets "$R/channels/nukeit/research/topic_finder/scorer_offsets.json" --out-dir "$V3/rerun/out" > score.txt 2>&1; echo "score exit $?"
 python -X utf8 "$SK/scripts/make_page.py" "$V3/rerun/out/2026-11-14/scored.json" --out "$V3/rerun/page.html" > page.txt 2>&1; echo "page exit $?"; grep -i warn page.txt)
cmp "$V3/rerun/page.html" "$R/channels/nukeit/briefs/topic_finder/2026-11-14_topics.html" && echo "TODAY PAGE IDENTICAL"
echo "checks done $(date)" >> "$V3/progress.txt"
