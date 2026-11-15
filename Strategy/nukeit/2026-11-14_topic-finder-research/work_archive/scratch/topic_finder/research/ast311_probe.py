import ast
cases = {'pep701_nested_quotes': 'd={"k":1}\nx=f"{d["k"]}"\n', 'type_alias_312': 'type X = int\n', 'generic_def_312': 'def f[T](x: T) -> T: return x\n', 'except_star_311': 'try:\n    pass\nexcept* ValueError:\n    pass\n'}
for k, src in cases.items():
    try:
        ast.parse(src, feature_version=(3, 11)); print(k, 'accepted as 3.11')
    except SyntaxError as e:
        print(k, 'REJECTED:', e.msg)
