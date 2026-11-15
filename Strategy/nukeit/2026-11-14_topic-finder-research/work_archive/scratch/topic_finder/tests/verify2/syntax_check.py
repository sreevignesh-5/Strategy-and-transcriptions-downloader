import ast, sys, io, tokenize, re
bad = 0
for p in sys.argv[1:]:
    src = open(p, encoding='utf-8').read()
    try:
        ast.parse(src, feature_version=(3, 11))
        r = 'ok'
    except SyntaxError as e:
        r = f'FAIL {e}'; bad += 1
    # nested f-string reusing outer quote, at any depth
    stack = []
    for tok in tokenize.generate_tokens(io.StringIO(src).readline):
        if tok.type == tokenize.FSTRING_START:
            q = tok.string.lstrip('rRfFbB')
            if stack and stack[-1][1] > 0 and q[0] == stack[-1][0][0]:
                print(f'{p}:{tok.start[0]} nested fstring reuses quote'); bad += 1
            stack.append([q, 0])
        elif tok.type == tokenize.FSTRING_END and stack:
            stack.pop()
        elif stack:
            if tok.type == tokenize.OP and tok.string == '{': stack[-1][1] += 1
            elif tok.type == tokenize.OP and tok.string == '}': stack[-1][1] -= 1
            elif stack[-1][1] > 0 and tok.type == tokenize.COMMENT:
                print(f'{p}:{tok.start[0]} comment in fstring'); bad += 1
    # 3.12+ only APIs
    for pat in [r'itertools\.batched', r'\bbatched\(', r'\.walk\(\)', r'typing\.override', r'@override', r'\bdatetime\.UTC\b', r'Path\(.*\)\.walk', r'calendar\.Month\b', r'sys\.monitoring', r'\btype \w+ =']:
        for m in re.finditer(pat, src):
            ln = src[:m.start()].count('\n') + 1
            print(f'{p}:{ln} possible 3.12 api {pat}')
    ctrl = [i for i, ch in enumerate(src) if ord(ch) < 32 and ch not in '\n\r\t']
    if ctrl: print(f'{p}: control chars {len(ctrl)}'); bad += 1
    # imports
    tree = ast.parse(src)
    mods = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for a in n.names: mods.add(a.name.split('.')[0])
        elif isinstance(n, ast.ImportFrom) and n.module and n.level == 0:
            mods.add(n.module.split('.')[0])
    nonstd = sorted(m for m in mods if m not in sys.stdlib_module_names)
    print(p.rsplit('/',1)[-1], r, 'non-stdlib imports:', nonstd)
print('bad', bad)
sys.exit(1 if bad else 0)
