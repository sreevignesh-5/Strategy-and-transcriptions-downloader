"""Find f-strings that only parse on Python 3.12+ (PEP 701): an inner string that reuses the outer quote,
or a backslash inside a replacement field. ast.parse(feature_version=(3, 11)) does not catch these.
Needs Python 3.12+ to run (it reads the FSTRING_* tokens). usage: python fstring311_check.py file.py [...]"""
import io
import sys
import tokenize


def check(src):
    bad = []
    stack = []  # one entry per open f-string: [quote, brace depth]
    for tok in tokenize.generate_tokens(io.StringIO(src).readline):
        if tok.type == tokenize.FSTRING_START:
            q = tok.string.lstrip('rRfFbB')
            stack.append([q, 0])
        elif tok.type == tokenize.FSTRING_END and stack:
            stack.pop()
        elif stack:
            q, depth = stack[-1]
            if tok.type == tokenize.OP and tok.string == '{':
                stack[-1][1] += 1
            elif tok.type == tokenize.OP and tok.string == '}':
                stack[-1][1] -= 1
            elif depth > 0 and tok.type == tokenize.STRING:
                inner = tok.string.lstrip('rRbBuU')
                if inner.startswith(q[0]):
                    bad.append((tok.start[0], 'inner string reuses the outer quote'))
                if '\\' in tok.string:
                    bad.append((tok.start[0], 'backslash inside a replacement field'))
    return bad


if __name__ == '__main__':
    n = 0
    for p in sys.argv[1:]:
        for line, why in check(open(p, encoding='utf-8').read()):
            print(f'{p}:{line}: {why} (Python 3.12+ only)')
            n += 1
    if not sys.argv[1:]:
        demo = 'd={"k":1}\nx=f"{d["k"]}"\ny=f"{d[\'k\']}"\n'
        print(check(demo))
    sys.exit(1 if n else 0)
