# -*- coding: utf-8 -*-
"""Batch 313: shared helpers.  [[CIS4204]] in text becomes a course link; {{NAME}} becomes the block or link of that name."""
import re
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import AI_SEC, ATTACK, CSF, IR, NICE, O_ADMIN, O_MGR, O_SEC, SECPLUS, lo, off, table, write  # noqa: E402,F401

CONV = "Florida's convention of 15 contact hours per credit for a lecture course."
N = 'https://csrc.nist.gov/pubs/'


def a(url, text):
    return '<a href="%s">%s</a>' % (url, text)


def onet(code, name, note):
    return '<li>%s (O*NET %s).</li>\n' % (note, a('https://www.onetonline.org/link/summary/' + code, code + ' ' + name))


B = dict(
    SEC=O_SEC, ADMIN=O_ADMIN, MGR=O_MGR, NICE=NICE, CSF=CSF, IR=IR, ATTACK=ATTACK, SECPLUS=SECPLUS, AI=AI_SEC,
    PEN=onet('15-1299.04', 'Penetration Testers', 'Penetration testing and vulnerability assessment'),
    ENG=onet('15-1299.05', 'Information Security Engineers', 'Security engineering'),
    DFA=onet('15-1299.06', 'Digital Forensics Analysts', 'Digital forensics, in police agencies, government, consultancies and corporate security teams'),
    BCP=onet('13-1199.04', 'Business Continuity Planners', 'Business continuity and disaster recovery planning'),
    CMP=onet('11-9199.02', 'Compliance Managers', 'Compliance management, usually after several years of experience'),
    DEV=onet('15-1252.00', 'Software Developers', 'Software development'),
    LEGAL='<p>⚠ Practise only on systems you own or have written permission to test: your course\'s lab, a virtual machine, or a site built for '
          'practice. Under ' + a('https://www.flsenate.gov/Laws/Statutes/2026/Chapter815/All', 'Chapter 815, Florida Statutes') + ' (the Florida '
          'Computer Crimes Act), accessing a computer, system or network knowingly and without authorisation is an offence, and federal law has its '
          'own computer crime statute. Good intentions and a lack of damage do not make it lawful.</p>',
    S115='<li>' + a(N + 'sp/800/115/final', 'NIST SP 800-115') + ', <em>Technical Guide to Information Security Testing and Assessment</em> '
         '(September 2008): old, but still NIST\'s final version, and clear on planning and reporting.</li>\n',
    S86='<li>' + a(N + 'sp/800/86/final', 'NIST SP 800-86') + ', <em>Guide to Integrating Forensic Techniques into Incident Response</em> (August '
        '2006). It is written from an IT view, not a law enforcement view.</li>\n',
    S101='<li>' + a(N + 'sp/800/101/r1/final', 'NIST SP 800-101 Rev. 1') + ', <em>Guidelines on Mobile Device Forensics</em> (May 2014).</li>\n',
    S94='<li>' + a(N + 'sp/800/94/final', 'NIST SP 800-94') + ', <em>Guide to Intrusion Detection and Prevention Systems</em> (February 2007). It is '
        'still the final version: a 2012 draft revision was retired without being finished. Use it for the concepts, not the products.</li>\n',
    S92='<li>' + a(N + 'sp/800/92/final', 'NIST SP 800-92') + ', <em>Guide to Computer Security Log Management</em> (September 2006).</li>\n',
    AUTOPSY='<li>' + a('https://www.sleuthkit.org/autopsy/', 'Autopsy and The Sleuth Kit') + ': free, open-source forensic tools for examining disk '
            'images.</li>\n',
    CFREDS='<li>' + a('https://cfreds.nist.gov/', 'NIST CFReDS portal') + ': reference data sets for practising forensic examination.</li>\n',
    KALI='<li>' + a('https://www.kali.org/docs/', 'Kali Linux documentation') + ': the usual testing distribution, run in a virtual machine.</li>\n',
    WSTG='<li>' + a('https://owasp.org/projects/web-security-testing-guide', 'OWASP Web Security Testing Guide') + ': the free, standard reference for '
         'testing web applications.</li>\n',
    OTW='<li>' + a('https://overthewire.org/wargames/', 'OverTheWire wargames') + ': free, legal practice at the command line; begin with Bandit.</li>\n',
    WIRE='<li>' + a('https://www.wireshark.org/docs/', 'Wireshark documentation') + ': the standard free tool for capturing and reading network '
         'traffic.</li>\n',
    IDS='<li>Free detection tools: ' + a('https://www.snort.org/', 'Snort') + ' and ' + a('https://docs.suricata.io/en/latest/', 'Suricata')
        + ' (rule-based detection), ' + a('https://zeek.org/', 'Zeek') + ' (network monitoring) and '
        + a('https://docs.securityonion.net/', 'Security Onion') + ', which packages several tools for a lab.</li>\n',
    MTA='<li>' + a('https://www.malware-traffic-analysis.net/', 'malware-traffic-analysis.net') + ': traffic captures from real infections, for '
        'practice. ⚠ The files can contain live malware; open them only in an isolated virtual machine.</li>\n',
    PENT=a('https://www.comptia.org/en-us/certifications/pentest/', 'CompTIA PenTest+'),
    OSCP=a('https://www.offsec.com/courses/pen-200/', "OffSec's OSCP"),
    CYSA=a('https://www.comptia.org/en-us/certifications/cybersecurity-analyst/', 'CompTIA CySA+'),
    GCFE=a('https://www.giac.org/certifications/certified-forensic-examiner-gcfe', 'GIAC Certified Forensic Examiner (GCFE)'),
    CH90=a('https://www.flsenate.gov/Laws/Statutes/2026/Chapter90/All', 'Chapter 90, Florida Statutes'),
    S501=a('https://www.flsenate.gov/Laws/Statutes/2026/501.171', 'Section 501.171, Florida Statutes'),
    S282=a('https://www.flsenate.gov/Laws/Statutes/2026/282.318', 'Section 282.318, Florida Statutes'),
)


def x(s):
    s = re.sub(r'\{\{(\w+)\}\}', lambda m: B[m.group(1)], s)
    return re.sub(r'\[\[(\w+)\]\]', lambda m: a('/courses/' + m.group(1), m.group(1)), s)


def rows(L):
    return table([('%s (%s)' % (n, k), t, str(cr), x(p)) for k, n, t, cr, p in L],
                 head=('Institution', 'Its title', 'Credits', 'Prerequisite and notes'))


def bullets(items):
    return '<ul>\n' + '\n'.join('<li>%s</li>' % i for i in items) + '\n</ul>\n'


def ai(first):
    """The common security AI section with a first sentence of the course's own."""
    return AI_SEC.replace('<p>AI tools', '<p>%s AI tools' % first, 1)


def guide(cid, title, L, body, prereq, summary, hours=45):
    clean = [(k, n.replace('&amp;', '&'), t.replace('&amp;', '&'), cr, re.sub(r'<[^>]+>|\[\[|\]\]', '', p)) for k, n, t, cr, p in L]
    offs = [off(k, n, t, cr, None, p[:1].upper() + p[1:] + '.') for k, n, t, cr, p in clean]
    html = x(body)
    left = re.findall(r'\{\{|\}\}|\[\[|\]\]', html)
    assert not left, (cid, left)
    write(cid, '%s: %s' % (cid, title), html, 3, hours, prereq,
          dict(summary=summary, hours_source='derived', derived_contact_hours=hours, derivation=CONV, offerings=offs))
