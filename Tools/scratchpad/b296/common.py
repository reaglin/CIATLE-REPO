# -*- coding: utf-8 -*-
"""Batch 296: shared helpers for the draft writers."""
import io
import json


def ul(items):
    return '<ul class="list-group list-group-flush">\n' + '\n'.join(
        '<li class="list-group-item">%s</li>' % i for i in items) + '\n</ul>'


def table(rows, head=('Institution', 'Its title', 'Credits', 'Contact hours')):
    body = '\n'.join('<tr>' + ''.join('<td>%s</td>' % c for c in r) + '</tr>' for r in rows)
    return ('<table class="table table-sm">\n<thead><tr>' + ''.join('<th>%s</th>' % h for h in head)
            + '</tr></thead>\n<tbody>\n%s\n</tbody></table>' % body)


def lo(req_out, opt_out, req_top, opt_top):
    return ('<h2>Learning Outcomes</h2>\n<h3>Required Outcomes</h3>\n' + ul(req_out) + '\n<h3>Optional Outcomes</h3>\n' + ul(opt_out)
            + '\n<h2>Major Topics</h2>\n<h3>Required Topics</h3>\n' + ul(req_top) + '\n<h3>Optional Topics</h3>\n' + ul(opt_top))


def off(inst, name, title, cr, hrs=None, note=''):
    return dict(institution=inst, institution_name=name, title=title, credits=cr, contact_hours=hrs, note=note)


def write(cid, title, html, credits, hours, prereq, notes):
    d = dict(title=title, html_content=html, credits=credits, contact_hours=hours, prerequisites=prereq, version='1.0',
             offering_notes=notes)
    io.open('drafts/%s_guide.json' % cid, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
    print('%-8s html %6d prereq %4d' % (cid, len(html), len(prereq or '')))


O_SEC = ('<li>Security analysis and security operations (O*NET <a href="https://www.onetonline.org/link/summary/15-1212.00">15-1212.00 '
         'Information Security Analysts</a>).</li>\n')
O_ADMIN = ('<li>Network and systems administration (O*NET <a href="https://www.onetonline.org/link/summary/15-1244.00">15-1244.00 '
           'Network and Computer Systems Administrators</a>).</li>\n')
O_SUPPORT = ('<li>Network support, a common first job (O*NET <a href="https://www.onetonline.org/link/summary/15-1231.00">15-1231.00 '
             'Computer Network Support Specialists</a>).</li>\n')
O_MGR = ('<li>Security management, after years of experience (O*NET <a href="https://www.onetonline.org/link/summary/11-3021.00">11-3021.00 '
         'Computer and Information Systems Managers</a>).</li>\n')
O_DBA = ('<li>Database administration (O*NET <a href="https://www.onetonline.org/link/summary/15-1242.00">15-1242.00 '
         'Database Administrators</a>).</li>\n')
NICE = ('<li><a href="https://niccs.cisa.gov/tools/nice-framework">NICE Workforce Framework for Cybersecurity</a> (CISA): the work roles in '
        'cybersecurity and the knowledge and skills each needs.</li>\n')
CSF = '<li><a href="https://www.nist.gov/cyberframework">NIST Cybersecurity Framework (CSF) 2.0</a>.</li>\n'
IR = ('<li><a href="https://csrc.nist.gov/pubs/sp/800/61/r3/final">NIST SP 800-61 Rev. 3</a> (April 2025), incident response recommendations '
      'built on CSF 2.0; it supersedes Rev. 2 (2012), which older textbooks still follow.</li>\n')
ATTACK = '<li><a href="https://attack.mitre.org/">MITRE ATT&amp;CK</a>: a public knowledge base of attacker tactics and techniques.</li>\n'
SECPLUS = ('<li><a href="https://www.comptia.org/en-us/certifications/security/">CompTIA Security+</a>, the entry-level security certification '
           'most of these programmes build on.</li>\n')
CYSA = ('<li><a href="https://www.comptia.org/en-us/certifications/cybersecurity-analyst/">CompTIA CySA+</a>. CompTIA recommends V4, the new '
        'version; the English V3 exam retires December 22, 2026.</li>\n')
LINUXPLUS = ('<li><a href="https://www.comptia.org/en-us/certifications/linux/">CompTIA Linux+</a> (V8, exam XK0-006, launched July 15, '
             '2025).</li>\n')
TLCL = ('<li>William Shotts, <a href="https://linuxcommand.org/tlcl.php"><em>The Linux Command Line</em></a>: a free book (Creative Commons '
        'BY-NC-ND) for the new command-line user.</li>\n')

AI_SEC = '''<h2>AI Integration (Optional)</h2>
<p>AI tools now sit on both sides of security work: defenders use them to summarise alerts and logs and to draft rules and policies, and
attackers use them to write convincing phishing and to automate reconnaissance. A generated rule, script or policy can look right and still
be wrong, so test it in the lab before trusting it. Never paste real passwords, keys, logs or company data into an AI tool, test only systems
you are authorised to test (unauthorised access is a crime under federal law and Chapter 815 of the Florida Statutes), and follow your
instructor's policy on AI-assisted work. Certification exams are taken without AI help.</p>'''

AI_LINUX = '''<h2>AI Integration (Optional)</h2>
<p>AI assistants are useful at the Linux command line: they explain an unfamiliar command, draft a shell script and suggest why a service
will not start. They are also confidently wrong about options that differ between distributions and versions, and a generated command can
delete files or open a system to the network. Read every command before running it, check it against the <code>man</code> page, try it in a
virtual machine first, never paste real passwords, keys or an employer's configuration into an AI tool, and follow your instructor's policy
on AI-assisted work.</p>'''

PSAV_SCHOOLS = [('ECTC', 'Emerald Coast Technical College'), ('GSTC', 'George Stone Technical College'),
                ('ITECH', 'Immokalee Technical College'), ('LMLTC', 'Lively Technical College'),
                ('LTC', 'Lake Technical College'), ('MTC', 'Marion Technical College'),
                ('MTI', 'Manatee Technical College'), ('OTCSC', 'Orange Technical College – South Campus'),
                ('RLTC', 'Locklin Technical College'), ('SCTI', 'Suncoast Technical College'),
                ('WHTC', 'Florida Panhandle Technical College'), ('WMTC', 'McFatter Technical College'),
                ('WTI', 'Withlacoochee Technical College')]
