import ast, sys, os, glob, sys
SK = sys.argv[1]
stdlib = set(sys.stdlib_module_names)
for f in sorted(glob.glob(os.path.join(SK, 'scripts', '*.py'))):
    src = open(f, encoding='utf-8').read()
    res = []
    for fv in [(3, 10), (3, 11)]:
        try:
            ast.parse(src, feature_version=fv); res.append(f'{fv}:ok')
        except SyntaxError as e:
            res.append(f'{fv}:FAIL line {e.lineno} {e.msg}')
    tree = ast.parse(src)
    bad = []
    # imports outside try
    def walk(node, in_try=False):
        for ch in ast.iter_child_nodes(node):
            t = in_try or isinstance(ch, ast.Try)
            if isinstance(ch, (ast.Import, ast.ImportFrom)):
                mods = [a.name for a in ch.names] if isinstance(ch, ast.Import) else [ch.module or '']
                for m in mods:
                    top = m.split('.')[0]
                    if top and top not in stdlib and top not in ('tf_common', 'tf_model') and not in_try:
                        bad.append((ch.lineno, m))
            walk(ch, t)
    walk(tree)
    # 3.11 stdlib-only names used: tomllib, datetime.UTC, etc
    uses = [n for n in ('tomllib', 'datetime.UTC', 'ExceptionGroup', 'except*', 'TaskGroup', 'Self', 'fromisoformat') if n in src]
    print(os.path.basename(f), res, 'nonstd-outside-try:', bad, 'uses:', uses)
