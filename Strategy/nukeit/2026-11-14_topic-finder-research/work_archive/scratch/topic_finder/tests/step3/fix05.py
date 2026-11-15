import sys
bad_start = '> **Update, 14 Nov 2026 (skill build step 3).**'
good = ('> **Update, 14 Nov 2026 (skill build step 3).** The retrain that shipped follows lead decision 5 and the `retrain` block in the skill\'s '
        '`model/weights.json` (audit 2), not items 3 and 4 below where they differ: the target is the training target (ln of views over the median '
        'of the same channel\'s 20 nearest uploads, the video excluded), all 38 features, negative terms allowed, and lambda from 1 to 10,000 on '
        'the standardised scale. Items 5 (side models) and 6 (timing table updates) are not built yet. See the skill\'s '
        '`references/retrain_guide.md`, section 9.')
for p in sys.argv[1:]:
    lines = open(p, encoding='utf-8').read().split('\n')
    n = 0
    for i, l in enumerate(lines):
        if l.startswith(bad_start):
            lines[i] = good
            n += 1
    assert n == 1, (p, n)
    open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
    print('fixed', p)
