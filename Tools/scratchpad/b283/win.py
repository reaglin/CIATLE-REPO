"""Batch 283: fetch a page and print the text between two regexes (or N chars after the first).
    python -I scratchpad/b283/win.py <start-regex> <url> [chars]
"""
import html, io, re, sys, urllib.request
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36'}
pat, url = sys.argv[1], sys.argv[2]
n = int(sys.argv[3]) if len(sys.argv) > 3 else 3000
try:
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
        raw = r.read(); code = r.status
except Exception as e:
    print('ERROR', e); sys.exit()
t = raw.decode('utf-8', 'replace')
t = re.sub(r'(?is)<(script|style).*?</\1>', ' ', t)
t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
print(code, len(t))
for m in re.finditer(pat, t, re.I):
    print('...', t[m.start(): m.start() + n])
    print()
