import sys, re
from pypdf import PdfReader
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
r = PdfReader(sys.argv[1])
for i, p in enumerate(r.pages):
    t = p.extract_text() or ''
    if re.search(r'PLC|[Rr]obotic|Programmable Logic|ETS', t):
        for m in re.finditer(r'PLC|[Rr]obotic|Programmable Logic|ETS ?\d{4}', t):
            pass
        print('=== page', i+1)
        print(t[:200].replace('\n',' | '))
        for para in re.split(r'\n', t):
            if re.search(r'PLC|[Rr]obot|Programmable|ETS|Engineering Tech', para):
                print('  >', para)
