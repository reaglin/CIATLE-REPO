# -*- coding: utf-8 -*-
"""Batch 292: write the ten drafts.   python scratchpad/b292/build.py   (from Tools/)"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g_cai  # noqa: E402
import g_cet  # noqa: E402
import g_cts  # noqa: E402

CONV = "Florida's convention of 15 contact hours per credit (20 a credit for a combined lecture-and-laboratory course)."


def off(inst, name, title, cr, hrs=None, note=''):
    return dict(institution=inst, institution_name=name, title=title, credits=cr, contact_hours=hrs, note=note)


MDC = 'Miami Dade College'
NOTES = {
    'CAI4420C': dict(summary='Miami Dade College only, 3 credits; its syllabus gives 2 lecture and 2 laboratory hours a week.',
                     hours_source='derived', derived_contact_hours=60, derivation='4 published weekly hours over a 15-week term.',
                     offerings=[off('MDC', MDC, 'Applied Decision and Optimization Theory', 3, None, 'Prerequisite CAI4505C. Blended in Spring 2027.')]),
    'CAI4505C': dict(summary='Miami Dade College only, 3 credits; 2 lecture and 2 laboratory hours a week.',
                     hours_source='derived', derived_contact_hours=60, derivation='4 published weekly hours over a 15-week term.',
                     offerings=[off('MDC', MDC, 'Artificial Intelligence', 3, None,
                                    'Prerequisites COP 3530 and CAI 3822C (syllabus); the competency sheet says COP3350.')]),
    'CAI4510C': dict(summary='Miami Dade College only, 3 credits; 2 lecture and 2 laboratory hours a week.',
                     hours_source='derived', derived_contact_hours=60, derivation='4 published weekly hours over a 15-week term.',
                     offerings=[off('MDC', MDC, 'Machine Intelligence', 3, None,
                                    'Prerequisites COP 3530 and CAI 3822C (syllabus); the competency sheet says COP3350.')]),
    'CET1270': dict(summary='No public carrier: only CBT Technology Institute (private) carries it, at 3 credits.',
                    hours_source='derived', derived_contact_hours=45, derivation=CONV, offerings=[]),
    'CET1271': dict(summary='No public carrier: only CBT Technology Institute (private) carries it, at 3 credits.',
                    hours_source='derived', derived_contact_hours=45, derivation=CONV, offerings=[]),
    'CET1660': dict(summary='No public carrier: only CBT Technology Institute (private) carries it, at 4 credits. Gulf Coast State '
                               '(to 2009) and Northwest Florida State (to 2018) once did.',
                    hours_source='derived', derived_contact_hours=60, derivation=CONV, offerings=[]),
    'CET1660C': dict(summary='South Florida State College only, 3 credits; contact hours not published.',
                     hours_source='derived', derived_contact_hours=60, derivation=CONV,
                     offerings=[off('SFSC', 'South Florida State College', 'Computer Network Security', 3, None,
                                    'Prerequisites CET1600C and CGS1061C. Network Security CCC.')]),
    'CET2615C': dict(summary='Six state colleges, all at 3 credits. Valencia publishes 2 lecture and 2 laboratory hours a week.',
                     hours_source='derived', derived_contact_hours=60, derivation="Valencia's 4 weekly hours over a 15-week term.",
                     offerings=[off('BC', 'Broward College', 'Cisco Networking III', 3, None, 'Not in the 2026-27 catalogue; CET3620C requires it (C).'),
                                off('FGC', 'Florida Gateway College', 'Scaling Networks', 3, None, 'Catalogue not reachable.'),
                                off('NWFSC', 'Northwest Florida State College', 'LAN Switching and Wireless', 3, None, 'Not found in the online catalogue.'),
                                off('SJRSC', 'St. Johns River State College', 'LAN Switching and Wireless', 3, None, 'Catalogue not reachable.'),
                                off('SSCF', 'Seminole State College of Florida', 'Enterprise Networking, Security, and Automation', 3, None,
                                    'Third of three CCNA courses; prerequisites CET1600C and CET1610C; lab fee.'),
                                off('VC', 'Valencia College', 'Cisco Advanced Router Technology', 3, None,
                                    'Catalogue: Routing & Switching in the Enterprise; 2 lecture + 2 lab a week; prerequisite CET1610C; third of four.')]),
    'CTS0018': dict(summary='Thirteen technical colleges, all at 600 clock hours (the framework figure).', hours_source='published',
                    offerings=[off(c, n, 'Cybersecurity Associate', 0, 600) for c, n in g_cts.CTS0018_SCHOOLS]),
    'CTS0068': dict(summary='Four technical colleges, all at 150 clock hours (the framework figure).', hours_source='published',
                    offerings=[off(c, n, 'Cybersecurity Essentials', 0, 150) for c, n in g_cts.CTS0068_SCHOOLS]),
}
GUIDES = {'CAI4420C': g_cai.CAI4420C, 'CAI4505C': g_cai.CAI4505C, 'CAI4510C': g_cai.CAI4510C,
          'CET1270': g_cet.CET1270, 'CET1271': g_cet.CET1271, 'CET1660': g_cet.CET1660, 'CET1660C': g_cet.CET1660C,
          'CET2615C': g_cet.CET2615C, 'CTS0018': g_cts.CTS0018, 'CTS0068': g_cts.CTS0068}

for cid, g in GUIDES.items():
    d = {'title': g['title'], 'html_content': g['html'].strip(), 'credits': g['credits'], 'contact_hours': g['contact_hours'],
         'prerequisites': g['prerequisites'], 'version': '1.0'}
    # No public carrier: offering_notes lists PUBLIC offerings only, so it is left out (as ETI1180C was); the HTML has the table.
    if NOTES[cid]['offerings']:
        d['offering_notes'] = NOTES[cid]
    json.dump(d, open('drafts/%s_guide.json' % cid, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(cid, len(d['html_content']), len(d['prerequisites']))
