"""Batch 260: active public offerings whose institution or statewide title matches a pattern (run from Tools/).

    python scratchpad/b260_title.py "INTRO.*MANUFACTURING" ["PREFIX"]
"""
import collections
import io
import json
import os
import re
import sys

sys.path.insert(0, 'scratchpad')
import scns

MAP = json.load(io.open(os.path.join('scratchpad', 'inst_map.json'), encoding='utf-8'))
scns.institution_map = lambda o=None: MAP
import list_missing as lm  # noqa: E402

pat = re.compile(sys.argv[1], re.I)
pfx = sys.argv[2] if len(sys.argv) > 2 else None
hits = collections.defaultdict(list)
for r in scns.parse_flatfile(lm.FLAT):
    if r['status'] != 'A':
        continue
    c = lm.cid_of(r)
    if pfx and not c.startswith(pfx):
        continue
    if pat.search(r.get('inst_title') or '') or pat.search(r.get('state_title') or ''):
        code = MAP.get(r['institution'].lstrip('0'), '?').split('-')[0].strip()
        if scns.is_public(code):
            hits[(c, (r.get('state_title') or '').strip())].append('%s:%s(%s)' % (code, (r.get('inst_title') or '').strip(), r.get('credit')))
for (c, st), v in sorted(hits.items(), key=lambda kv: -len(kv[1])):
    print('%-9s %-45s %2d  %s' % (c, st[:45], len(v), '; '.join(v)[:300]))
