import ast,sys,os,glob,subprocess
sk=sys.argv[1]; fcheck=sys.argv[2]
std=set(sys.stdlib_module_names)
NEW={'batched','sumprod','splitroot','override','is_junction','isjunction','onexc','binomialvariate','kde','fma','getHandlerByName','deprecated','shutdown','walk_up','from_uri','full_match','TypeAliasType','monitoring','templatelib','annotationlib','compression','UTC_','fromisocalendar_'}
for p in sorted(glob.glob(os.path.join(sk,'scripts','*.py'))):
    src=open(p,encoding='utf-8').read()
    try: t=ast.parse(src,feature_version=(3,11)); ok='ok'
    except SyntaxError as e: ok=f'FAIL {e}'; t=ast.parse(src)
    top=set(); intry=set()
    def walk(node,in_try=False):
        for ch in ast.iter_child_nodes(node):
            it=in_try or isinstance(ch,ast.Try)
            if isinstance(ch,(ast.Import,ast.ImportFrom)):
                mods=[a.name for a in ch.names] if isinstance(ch,ast.Import) else ([ch.module] if ch.module and ch.level==0 else [])
                for m in mods: (intry if in_try else top).add(m.split('.')[0])
            walk(ch,it)
    walk(t)
    local={os.path.splitext(os.path.basename(x))[0] for x in glob.glob(os.path.join(sk,'scripts','*.py'))}
    nonstd=sorted(m for m in top if m not in std and m not in local)
    attrs=sorted({n.attr for n in ast.walk(t) if isinstance(n,ast.Attribute) and n.attr in NEW} | {k.arg for n in ast.walk(t) if isinstance(n,ast.Call) for k in n.keywords if k.arg in NEW})
    timeouts = src.count('timeout')
    print(f'{os.path.basename(p):22s} py311:{ok} nonstd_top:{nonstd} optional_in_try:{sorted(m for m in intry if m not in std and m not in local)} new_api:{attrs} urlopen:{src.count("urlopen(")} timeout_mentions:{timeouts}')
r=subprocess.run([sys.executable,'-X','utf8',fcheck]+sorted(glob.glob(os.path.join(sk,'scripts','*.py'))),capture_output=True,text=True)
print('fstring311_check exit',r.returncode, r.stdout[-500:], r.stderr[-300:])
