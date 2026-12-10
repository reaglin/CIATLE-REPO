# -*- coding: utf-8 -*-
"""Batch 292: which of the given programme CIPs contain a course number (programstructure).
    python scratchpad/b292/findcourse.py CTS0068 0511100124 0511100123 ..."""
import io
import json
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.path.insert(0, 'scratchpad')
import cpalms  # noqa: E402

course = sys.argv[1]
for cip in sys.argv[2:]:
    try:
        s = cpalms._req('ProgramFrontend/programstructure?programCIP=%s&version=' % cip)
    except Exception as e:  # noqa: BLE001
        print(cip, 'ERR', e)
        continue
    blob = json.dumps(s)
    print(cip, 'HIT' if course in blob else '-', len(blob))
