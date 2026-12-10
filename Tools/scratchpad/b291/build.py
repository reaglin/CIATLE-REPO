# -*- coding: utf-8 -*-
"""Batch 291: assemble drafts/BCN1272_guide.json from the HTML and the offering data.  python scratchpad/b291/build.py"""
import json

html = open('scratchpad/b291/BCN1272.html', encoding='utf-8').read().strip()
pre = ("None published at the institutions checked (Broward, FIU, Indian River State, Miami Dade, Valencia). "
       "3 credits at six of eight carriers; 2 credits at Broward and St. Petersburg. Indian River State's version covers "
       "residential plans only. At Broward it is, with BCN1210C, the prerequisite for BCN2253C (grade C or better).")
O = [
    ('BC', 'Broward College', 'Building Construction Plans Interpretation', 2, 32,
     'Published: 32 contact hours, all lecture. With BCN1210C, prerequisite for BCN2253C (minimum grade C).'),
    ('FIU', 'Florida International University', 'Plans Interpretation', 3, None,
     'Description covers residential, commercial building and civil construction drawings.'),
    ('FSWSC', 'Florida Southwestern State College', 'Blueprint Reading', 3, None, 'No description checked.'),
    ('IRSC', 'Indian River State College', 'Plan Interpretation - Residential', 3, None,
     'Residential plans only; adds builder\'s math calculations.'),
    ('LSSC', 'Lake-Sumter State College', 'Blueprint Reading', 3, None, 'No description checked.'),
    ('MDC', 'Miami Dade College', 'Building Construction Plans Interpretation 1', 3, None,
     'Competencies published (Fall 2025). Followed by BCN1275 Plans Interpretation 2.'),
    ('SPC', 'St. Petersburg College', 'Blueprint Reading', 2, None, 'No description checked.'),
    ('VC', 'Valencia College', 'Construction Blueprint Reading', 3, None,
     'Catalogue lists 3 contact hours a week and 0 laboratory hours; no description.'),
]
d = {
    'title': 'Plans Interpretation (Blueprint Reading)',
    'html_content': html,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': pre,
    'version': '1.0',
    'offering_notes': {
        'summary': 'Eight public carriers: six at 3 credits, Broward and St. Petersburg at 2. Broward publishes 32 contact hours; '
                   'Valencia publishes 3 lecture hours a week.',
        'hours_source': 'mixed',
        'derived_contact_hours': 45,
        'derivation': "Florida's convention of 15 contact hours per credit for a lecture course.",
        'offerings': [dict(institution=a, institution_name=b, title=c, credits=e, contact_hours=f, note=g)
                      for a, b, c, e, f, g in O],
    },
}
json.dump(d, open('drafts/BCN1272_guide.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(html), len(pre))
