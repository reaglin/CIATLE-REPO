import sys, re, glob, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
pat = re.compile(r'(CTS ?2314C?|CTS ?1650|CTS ?1134|CTS ?2120\b|CET ?2660)', re.I)
files = sys.argv[1:] or glob.glob('scratchpad/b29[23]/pages/*.txt')
for f in files:
    t = open(f, encoding='utf-8', errors='replace').read()
    hits = list(pat.finditer(t))
    if not hits: continue
    print('#####', f, len(t), '|', t[:150].replace('\n', ' '))
    seen = 0
    for m in hits[:6]:
        if m.start() < seen: continue
        print('  >>', t[max(0, m.start()-100):m.start()+700].replace('\n', ' '))
        seen = m.start() + 700
