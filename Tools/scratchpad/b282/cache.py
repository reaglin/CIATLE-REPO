import io, json, os, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
ids = sys.argv[1:]
for fn in ('fscj_courses.json', 'nwfsc_courses.json', 'fiu_courses.json', 'fau_courses.json'):
    for base in ('.', 'scratchpad'):
        p = os.path.join(base, fn)
        if os.path.exists(p):
            break
    else:
        print('missing', fn); continue
    data = json.load(io.open(p, encoding='utf-8'))
    rows = data if isinstance(data, list) else list(data.values()) if isinstance(data, dict) else []
    for r in rows:
        if not isinstance(r, dict):
            continue
        code = (str(r.get('code') or r.get('courseNumber') or r.get('subjectCode', '') + str(r.get('courseNumber', '')))).replace(' ', '').upper()
        if any(code.startswith(i) for i in ids):
            print('==', fn, code)
            keep = {k: v for k, v in r.items() if k in ('code', 'name', 'longName', 'description', 'credits', 'requisites',
                                                      'prerequisites', 'notes', 'status', 'effectiveStartDate', 'cipCode', 'components')}
            print(json.dumps(keep, ensure_ascii=False)[:3000])
