# -*- coding: utf-8 -*-
"""Batch 296: read every outside link the drafts will cite."""
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
URLS = [
    ('https://www.isc2.org/certifications/cissp', r'five years|experience|Associate|domains?'),
    ('https://www.cisco.com/site/us/en/learn/training-certifications/certifications/enterprise/ccna/index.html', r'200-301|security fundamentals'),
    ('https://www.comptia.org/en-us/certifications/cloud/', r'CV0-00\d|launch|retire'),
    ('https://www.comptia.org/en-us/certifications/cybersecurity-analyst/', r'CS0-00\d|retire|V4'),
    ('https://csrc.nist.gov/pubs/sp/800/125/final', r'Guide to Security for Full Virtualization'),
    ('https://www.cisecurity.org/cis-benchmarks', r'Linux|configuration'),
    ('https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final', r'Contingency Planning'),
    ('https://www.onetonline.org/link/summary/11-3021.00', r'Computer and Information Systems Managers'),
    ('https://www.onetonline.org/link/summary/15-1242.00', r'Database Administrators'),
    ('https://www.onetonline.org/link/summary/15-1212.00', r'Information Security Analysts'),
    ('https://www.onetonline.org/link/summary/15-1244.00', r'Network and Computer Systems Administrators'),
    ('https://www.onetonline.org/link/summary/15-1231.00', r'Computer Network Support Specialists'),
    ('https://csrc.nist.gov/pubs/sp/800/61/r3/final', r'Incident Response'),
    ('https://niccs.cisa.gov/tools/nice-framework', r'NICE'),
    ('https://www.nist.gov/cyberframework', r'Cybersecurity Framework'),
    ('https://linuxcommand.org/tlcl.php', r'Linux Command Line'),
    ('https://www.comptia.org/en-us/certifications/linux/', r'XK0-00\d'),
    ('https://www.comptia.org/en-us/certifications/security/', r'SY0-70\d|retire'),
    ('https://owasp.org/www-project-top-ten/', r'Top 10'),
    ('https://attack.mitre.org/', r'ATT&CK'),
    ('https://www.lockheedmartin.com/en-us/capabilities/cyber/cyber-kill-chain.html', r'Kill Chain'),
    ('https://www.floridajobs.org/', r'Employ|Career'),
    ('https://www.netacad.com/courses/network-security', r'Network Security'),
]
args = [sys.executable, 'scratchpad/b296/fetch.py', '--grep', '|'.join('(%s)' % p for _, p in URLS)] + [u for u, _ in URLS]
r = subprocess.run(args, capture_output=True, timeout=900, encoding='utf-8', errors='replace')
# print only the status line and first match per URL
out, cur, shown = [], None, 0
for line in r.stdout.splitlines():
    if line.startswith('== ') or line.startswith('ERR'):
        out.append(line)
        shown = 0
    elif line.startswith('  ...') and shown < 2:
        out.append(line[:600])
        shown += 1
print('\n'.join(out))
print(r.stderr[-500:])
