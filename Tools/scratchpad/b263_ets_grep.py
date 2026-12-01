import sys, re
from pypdf import PdfReader
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
r = PdfReader(sys.argv[1]); pat = re.compile(sys.argv[2]); w = int(sys.argv[3]) if len(sys.argv)>3 else 900
for i, p in enumerate(r.pages):
    t = p.extract_text() or ''
    for m in pat.finditer(t):
        print(f'=== p{i+1}'); print(t[max(0,m.start()-200):m.start()+w]); print()
