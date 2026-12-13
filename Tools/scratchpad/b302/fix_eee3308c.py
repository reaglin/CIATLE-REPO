# -*- coding: utf-8 -*-
"""Batch 302: correct EEE3308C (UF has carried it at 4 credits since August 2022; the v1.0 guide said 3), apply the
2026-09-17 packaging rule, and link the new bare EEE3308 guide.   python scratchpad/b302/fix_eee3308c.py  (from Tools/)"""
import io
import json

P = 'drafts/EEE3308C_guide.json'
d = json.load(io.open(P, encoding='utf-8'))
h = d['html_content']

REPL = [
    ('<p><strong>Consequences:</strong> the integrated version is <strong>3 credits</strong>; the split is <strong>4</strong>. ⚠ '
     '<strong>Register for both halves</strong>, and on transfer expect the credit difference to need reconciling.',
     '<p><strong>Consequences:</strong> both forms carry <strong>4 credits</strong> (UF\'s <code>EEE 3308C</code> has been 4 credits '
     'since August 2022). In Florida a lecture plus its laboratory completes the same course as the combined form. ⚠ <strong>Where your '
     'institution splits it, register for both halves.</strong> UNF and Florida Poly also carry the bare <code>EEE 3308</code>; see the '
     '<a href="/courses/EEE3308">EEE3308</a> guide.'),
    ('<p><strong>3 credits, 60 contact hours</strong> in the integrated <code>C</code> form.',
     '<p><strong>4 credits</strong> in the integrated <code>C</code> form at UF, about <strong>75 contact hours</strong> (derived: UF\'s '
     'lecture meets three 50-minute periods a week, about 45 hours a term, plus a weekly laboratory whose hours UF does not publish).'),
    ('<p>⚠ <strong>The suffix and the credit count are the transfer issue.</strong> <code>EEE3308C</code> (3 credits, integrated) and '
     '<code>EEE3308</code> + <code>EEE3308L</code> (4 credits, split) carry the same subject under different identifiers, and '
     '<strong>SCNS equivalency does not cross the suffix automatically.</strong></p>',
     '<p><code>EEE3308C</code> (4 credits, integrated) and <code>EEE3308</code> + <code>EEE3308L</code> (4 credits, split) are two '
     'packagings of the same course, and lecture plus laboratory transfers as the combined course does. ⚠ <strong>A lecture-only '
     '<code>EEE3308</code> with no laboratory is a different matter</strong>: a receiving programme may ask how you met the laboratory.</p>'),
    ('<p>⚠⚠ <strong>Compounding it, the exclusion above shows', '<p>⚠⚠ <strong>The exclusion above shows'),
]
for old, new in REPL:
    n = h.count(old)
    assert n == 1, (n, old[:80])
    h = h.replace(old, new)
d['html_content'] = h
d['credits'] = 4
d['contact_hours'] = 75
d['version'] = '1.1'
old_p = 'UF carries EEE 3308C (integrated, 3 cr); UWF splits it into EEE 3308 (3 sh) plus EEE 3308L (1 sh), each a concurrent prerequisite of the other -- 4 credits, register for both.'
assert d['prerequisites'].count(old_p) == 1
d['prerequisites'] = ('UF: EEL 3111C with a C or better. ' + d['prerequisites'].replace(
    old_p, 'UF carries EEE 3308C (integrated, 4 cr); UWF splits it into EEE 3308 (3 sh) plus EEE 3308L (1 sh), each a concurrent '
           'prerequisite of the other -- also 4 credits, register for both.'))
d.pop('pushed_utc', None)
io.open(P, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
print('EEE3308C v1.1 credits 4 hrs 75 prereq', len(d['prerequisites']))
