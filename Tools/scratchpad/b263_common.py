# -*- coding: utf-8 -*-
"""Batch 262: shared helpers for the build scripts (same shapes as b261_build2.py)."""
import io
import json


def li(items):
    return '<ul class="list-group list-group-flush">%s</ul>' % ''.join(
        '<li class="list-group-item">%s</li>' % i for i in items)


def ul(items):
    return '<ul>%s</ul>' % ''.join('<li>%s</li>' % i for i in items)


def table(head, rows):
    return ('<table class="table table-sm table-bordered"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (
        ''.join('<th>%s</th>' % h for h in head),
        ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows)))


def a(href, text):
    return '<a href="%s">%s</a>' % (href, text)


def c(cid, text=None):
    return a('/courses/%s' % cid, text or cid)


def write(cid, guide):
    with io.open('drafts/%s_guide.json' % cid, 'w', encoding='utf-8') as f:
        json.dump(guide, f, ensure_ascii=False, indent=2)
    print(cid, len(guide['html_content']), len(guide['prerequisites'] or ''))


def off(inst, name, title, credits, note='', hours=None):
    return {'institution': inst, 'institution_name': name, 'title': title, 'credits': credits,
            'contact_hours': hours, 'note': note}


GE_RULE = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-14-0303'
OSX_CHEM = 'https://openstax.org/details/books/chemistry-2e'
