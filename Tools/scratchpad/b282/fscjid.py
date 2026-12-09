import io, json, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
data = json.load(io.open('scratchpad/fscj_courses.json', encoding='utf-8'))
rows = data if isinstance(data, list) else list(data.values())
want = set(sys.argv[1:])
for r in rows:
    if not isinstance(r, dict):
        continue
    ids = {str(r.get(k)) for k in ('courseGroupId', 'id', 'sisId', 'courseNumber', 'groupId')}
    if ids & want:
        print(r.get('code'), '|', r.get('longName') or r.get('name'), '|', {k: r.get(k) for k in ('courseGroupId', 'id', 'sisId')})
