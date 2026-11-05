"""Round 1 (master v2): one narrative-pattern label per video, from the full re-read on 5 Nov 2026.
NukeIt and Epaphra: labelled by hand from every transcript (NukeIt in full, Epaphra from structure skeletons).
Think School: labelled by hand from per-video signals and structure notes; the few left go through title rules (marked 'rule').
usage: python3 docs/skill_build_log/master_v2/pattern_labels.py  -> writes pattern_labels.json and prints counts/medians
"""
import json, os, re, statistics as st, sys
sys.path.insert(0, os.path.dirname(__file__)); import corpus

NK_REEL = {
 'guess_ladder_skit': 'DY4a2CzPWzz DeEbQVWDbiI DeCToafEg63 DZNEUwDPfsF DZPJ_mOOOXf DeD_xyTgTop DeDupqKk_5L',
 'named_idea_reveal': 'DY9aIR1PYSW DZ4td-1PO7C Dd_tUOOllSX Dd_gc0-kxG3 Dd_X2zziUgX DZe-59uP5zj',
 'chant_interrogation_teaser': 'DeUQF_4inOe DeVzpMBjIRS DeZFEHuDRT- DeWLr7dgO2G DeUWRCCjAoZ',
 'loophole_or_rule_explainer': 'DZxALKivVOH DZuYXJ7vitn DZpPUplv8jG DaNa1Dtvv5P',
 'self_check_stake': 'Da5EEuBvBtG',
 'countdown_list': 'DZjVXu_v6ui DZhcBdzPcaV DZUn9jyPBlY',
 'mini_case_story': 'DYzJSEWvqQ0 DemAi4bDzss DYYvTWVPkwW DYhjGe7PaBm DZ7QfX9vBY- DeeRXQPCUxJ',
 'country_hack_story': 'DaVA8E9ydYK DYep0WkPnhc DaAcEe0P6W8',
 'paradox_comparison': 'DYl8WgHOHRw DZHuSxTPltv',
 'news_peg_explainer': 'DY_8zG-Pb4u DYUbq5-PSCi DYW41RstScr DaiBfG8vyIw DebtMpLgU0f DeYkUoim9g5 DZFNvtEPLWp DZzikiOvR1t',
 'debate_question': 'DYMBgnvPbiZ DbS1Gx-Pg_u DbHoO5spUSi DbM9C8gvwH2',
 'longform_teaser_cut': 'DbDr7JGvYYH Ddtk11cyLoe Dd6Vdt-PKNP Dbfzqv7vPKb DbhkqhMvWL3 DeUG3Sdgoej DbF3fpQPQ6X',
 'business_model_walk': 'DeOx-XajavS DeLZ9hPk2QY DeL948_ji8Y',
 'science_future_claim': 'DeJoZy-kRAj DeHbmc1E1fO DeHFfbFElqE DeGZlzZDPaG DYt6GjXPVAu',
 'pure_skit_or_other': 'DZXPqCjvYI7 DZr3YMDBl-G DZKRp3UPhUV DZZywOlPv89',
}
NK_LF = {
 'system_xray_held_back_reveal': 'twjVzCNhnME',
 'cast_as_characters': 'Va2KQnDwaHc AWpD714clhI',
 'hierarchy_ladder': 'KS7AELgcSwA',
 'rewind_numbered_triggers': '3WdBlJcdeSo',
 'problem_analogy_case_steps': 'wcAjXgILKyU',
 'product_origin_obstacle': '13BPK6LvtBs',
 'news_peg_numbered_reasons': '0zqJ-rUnI4A',
 'concept_examples_skit': 'EsR0MeKh0mU',
 'can_x_math_audit': '0mmOUEluVG4',
 'both_sides_civic': '7wi1If5Xz1g',
 'study_led_experiment_story': 'dll7jEI4cBA',
}
EP = {
 'whodunit_culprit_lineup': 'YGVdJ1ILQ30 d0VGwJeFVwA',
 'memoir_lessons_acronym': 'LC7v1onTPtI 1PtRiRbdQ2s',
 'problem_mechanism_fixes': 'Q9Jw_QdRd5I 81FB1ni4CQ4 rJg3Q6UJylg rQ-E9ero8ZU',
 'layer_stack_riddle': 'r-9U-U9Wu34',
 'question_experiment_double_reversal': 'PRMgf_IE6VU iYBzPI0sHx4',
 'documentary_witness_guests': '4Ix09pTY6BY Kv_0a7_6HWA 4-MRx14-sgw Urhz5VfgaaA sWBezjmUttc',
 'civic_money_trail_audit': 'kfw_aRvB0JE 10KXePpMslU VzFl-mFN9fs wTZvupTXhuQ sbAoV9hqJ3U -6pfUvkCP8Y ftsA0zl81fg HhgDHkGucGA gGWxkaQJP3Q 6BVF-erFlEQ Vm5bmuawqRM ahGWxR7SPY4',
 'stage_ladder_framing_story': '87S_9yiorIo YO9ROEnhsXI enjynopqx3w',
 'toy_model_decode': '206djWHGLlQ g59y0PV86_0',
 'founder_builder_story': 'trw_V6MEDuA mN8ZJef6fhA',
 'listicle_tools_skills': 'h_R3FafQrU8 V6Sf196hAOU',
 'reaction_book_lessons': 'dKWVHO8x-Bg oaFX4bIWuQk',
 'primer_explainer': '6c0vhEi70pQ VI5kWyxfpTc',
}
TS = {
 'inmedias_res_chronicle': '023 001 009 033 043 046 069 081 083 092 105 110 117 121 060 173 175 178 147 180 106 103 064 086 037 017 029 006',
 'framework_xray': '073 140 108 123 094 174 114 058 125 177 161 170 196 136 099 036 012 013 089',
 'document_teardown': '018 026 104 120 190 115 090 051 143 129 127 019 021 040',
 'numbered_diagnosis': '130 010 011 044 052 068 109 158 154 145 057 066 102 112 097 187 008',
 'map_geopolitics_escalation': '002 004 053 152 162 126 148 079 042 195 074 100 171 050',
 'historical_saga': '047 045 049 065 054 063 076 122 186 192 101 198 027 041 015 007',
 'promise_audit_scorecard': '150 139 091 153 188 165 082 156 098 132 199 200',
 'control_country_lessons': '028 055 118 077 025 113 160 070 184 078 185 024 044',
 'investigation_expose': '016 135 111 137 119',
 'crisis_explainer': '014 020 084 194 032 039 048 167 088 003 061 191 176 146 133 142 034 022',
 'rivalry_business_war': '059 064 155 151 089 166 107 134 030 080',
 'opportunity_map': '128 131 183 157 193 197 181 182 087 159 149 093 056 062 116',
 'debate_steelman_verdict': '095 141 038 035 031 172 189 071 072 075 067 144 179 168 096 163 169 124 138 157 116',
}

# Repost groups (same script posted more than once): count each group once, best version (evidence rule 5)
DUP = [['DeEbQVWDbiI', 'DeCToafEg63', 'DeD_xyTgTop', 'DeDupqKk_5L'], ['DeUQF_4inOe', 'DeVzpMBjIRS', 'DeZFEHuDRT-', 'DeWLr7dgO2G', 'DeUWRCCjAoZ'],
       ['Dd_tUOOllSX', 'Dd_gc0-kxG3', 'Dd_X2zziUgX'], ['DeJoZy-kRAj', 'DeHbmc1E1fO', 'DeHFfbFElqE', 'DeGZlzZDPaG'], ['DYep0WkPnhc', 'DaAcEe0P6W8'],
       ['DeOx-XajavS', 'DeLZ9hPk2QY', 'DeL948_ji8Y'], ['DebtMpLgU0f', 'DeYkUoim9g5']]

def ids(s): return s.split()

def build():
    V = corpus.load(); by = {(v['ch'], v['id']): v for v in V}
    out = []
    for name, s in NK_REEL.items():
        for i in ids(s): out.append(dict(ch='nukeit', fmt='reel', id=i, pattern=name))
    for name, s in NK_LF.items():
        for i in ids(s): out.append(dict(ch='nukeit', fmt='longform', id=i, pattern=name))
    for name, s in EP.items():
        for i in ids(s): out.append(dict(ch='epaphra', fmt='longform', id=i, pattern=name))
    seen = set()
    for name, s in TS.items():
        for i in ids(s):
            if i in seen: continue
            seen.add(i); out.append(dict(ch='thinkschool', fmt='longform', id=i, pattern=name))
    # Think School leftovers by title rules
    rules = [(r'IPO|Budget|PAPER|Manifesto', 'document_teardown'), (r' vs |VS |beat |War', 'rivalry_business_war'),
             (r'Rise|Built|Became|became|Empire|Legend|saved', 'inmedias_res_chronicle'), (r'Crisis|CRISIS|Panic|Recession|War', 'crisis_explainer'),
             (r'Report Card|Failed|failing|FAILING|Model', 'promise_audit_scorecard'), (r'Goldmine|GOLDMINE|Opportunit|Game Changer|GAME', 'opportunity_map'),
             (r'Scam|SCAM|Dirty|DIRTY|Secret|SECRET|Mafia', 'investigation_expose'), (r'Genius or|Masterstroke or|or a Disaster|or Blunder', 'debate_steelman_verdict')]
    for v in V:
        if v['ch'] != 'thinkschool' or v['id'] in seen: continue
        lab = next((p for r, p in rules if re.search(r, v['title'])), 'framework_xray')
        out.append(dict(ch='thinkschool', fmt='longform', id=v['id'], pattern=lab, how='rule'))
    for o in out:
        v = by.get((o['ch'], o['id']))
        o['title'] = v['title'] if v else '?'; o['views'] = v['views'] if v else None
    return out

if __name__ == '__main__':
    L = build()
    json.dump(L, open(os.path.join(os.path.dirname(__file__), 'pattern_labels.json'), 'w'), ensure_ascii=False, indent=0)
    for ch, fmt in (('nukeit', 'reel'), ('nukeit', 'longform'), ('epaphra', 'longform'), ('thinkschool', 'longform')):
        g = [o for o in L if o['ch'] == ch and o['fmt'] == fmt]
        print(f'\n== {ch} {fmt}: {len(g)} labelled')
        pats = {}
        for o in g: pats.setdefault(o['pattern'], []).append(o)
        for p, xs in sorted(pats.items(), key=lambda kv: -len(kv[1])):
            keep = []
            for x in xs:
                grp = next((g for g in DUP if x['id'] in g), None)
                if grp and any(y['id'] in grp and (y['views'] or 0) > (x['views'] or 0) for y in xs):
                    continue
                keep.append(x)
            vs = [x['views'] for x in keep if x['views']]
            med = int(st.median(vs)) if vs else None
            print(f'  {p}: n={len(xs)} unique_scripts={len(keep)} median_views={med:,} examples={[x["title"][:28] or x["id"] for x in sorted(keep, key=lambda z: -(z["views"] or 0))[:2]]}' if med else f'  {p}: n={len(xs)}')
    print('\nrule-labelled TS:', [(o['id'], o['pattern'], o['title'][:50]) for o in L if o.get('how') == 'rule'])
