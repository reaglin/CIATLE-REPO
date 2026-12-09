"""Fetch pages and print text windows around a pattern.
    python -I scratchpad/b282/fetch.py <pattern> <url> [<url> ...]
"""
import html, io, re, sys, urllib.request
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
BRIEF = '--brief' in sys.argv
sys.argv = [a for a in sys.argv if a != '--brief']
pat = re.compile(sys.argv[1], re.I)
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36'}
for url in sys.argv[2:]:
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=40) as r:
            raw = r.read()
            ctype = r.headers.get('Content-Type', '')
            code = r.status
    except Exception as e:
        print('##', url, 'ERROR', e); continue
    print('##', url, code, ctype, len(raw))
    if 'pdf' in ctype or raw[:4] == b'%PDF':
        open('scratchpad/b282/last.pdf', 'wb').write(raw)
        print('   saved pdf'); continue
    t = raw.decode('utf-8', 'replace')
    t = re.sub(r'(?is)<(script|style).*?</\1>', ' ', t)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    t = re.sub(r'\s+', ' ', t)
    hits = [m.start() for m in pat.finditer(t)]
    print('   hits', len(hits))
    tm = re.search(r'(?is)<title[^>]*>(.*?)</title>', raw.decode('utf-8', 'replace'))
    print('   title:', html.unescape(tm.group(1)).strip()[:160] if tm else None)
    if '--brief' in sys.argv[0:1] or BRIEF:
        if hits:
            print('   ...', t[max(0, hits[0] - 150): hits[0] + 350])
        continue
    last = -10000
    for h in hits[:6]:
        if h - last < 1200:
            continue
        last = h
        print('   ...', t[max(0, h - 100): h + 1400])
