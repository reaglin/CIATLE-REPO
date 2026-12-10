# -*- coding: utf-8 -*-
"""Batch 297: drafts for CTS0060, CTS0085, CTS0089 (Applied Cybersecurity OCP B).   python scratchpad/b297/g_a.py (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import (ATTACK, CSF, IR, NICE, O_SEC, O_SUPPORT, PSAV_SCHOOLS, SECPLUS, lo, off, table, write)  # noqa: E402

O_SWDEV = ('<li>Software development with a security focus (O*NET <a href="https://www.onetonline.org/link/summary/15-1252.00">15-1252.00 '
           'Software Developers</a>).</li>\n')
O_WEBDEV = ('<li>Web development (O*NET <a href="https://www.onetonline.org/link/summary/15-1254.00">15-1254.00 Web Developers</a>).</li>\n')
O_PEN = ('<li>Penetration testing, after experience (O*NET <a href="https://www.onetonline.org/link/summary/15-1299.04">15-1299.04 '
         'Penetration Testers</a>; a detailed occupation inside the 15-1299 "all other" group, so federal wage and job figures are the '
         'group\'s, not the specialism\'s).</li>\n')
OWASP = ('<li><a href="https://owasp.org/www-project-top-ten/">OWASP Top 10</a>: the reference list of the most critical web application '
         'security risks.</li>\n')
CWE = ('<li><a href="https://cwe.mitre.org/top25/">CWE Top 25 Most Dangerous Software Weaknesses</a> (MITRE; the 2025 list is current): the '
       'coding mistakes behind most exploited vulnerabilities, each with examples and fixes.</li>\n')
SP115 = ('<li><a href="https://csrc.nist.gov/pubs/sp/800/115/final">NIST SP 800-115</a>, <em>Technical Guide to Information Security Testing '
         'and Assessment</em> (September 2008): planning, running and reporting a security test.</li>\n')
CAREER_FW = ('<li>The state framework ties all five OCP B courses to <strong>Computer Network Support Specialists</strong> (O*NET '
             '<a href="https://www.onetonline.org/link/summary/15-1231.00">15-1231.00</a>), the entry job the certificate leads to.</li>\n')


def psav_table(schools):
    return table([(n, '150 clock hours') for _, n in schools], head=('College', 'Hours'))


STRUCT = '''<h3>Programme structure</h3>
<p>Applied Cybersecurity career certificate (programme 0511100302, CIP 11.1003): OCP A is <a href="/courses/CTS0018">CTS0018</a> Cybersecurity
Associate (600 hours); OCP B is <strong>one</strong> of five 150-hour specialist courses: <a href="/courses/CTS0019">CTS0019</a> Information
Security Manager, <a href="/courses/CTS0021">CTS0021</a> Data Security Specialist, <a href="/courses/CTS0060">CTS0060</a> Software Security
Specialist, <a href="/courses/CTS0085">CTS0085</a> Web Security Specialist or <a href="/courses/CTS0089">CTS0089</a> Information Security
Administrator. 750 hours in all. The framework's standards for these courses were updated for 2026-27. Each OCP B course is a choice:
ask which of the five your college actually runs, since not every college offers all five every year.</p>
<h3>Credit toward a degree</h3>
<p>Clock hours are not college credit. Some state colleges award credit toward an A.S. for a completed career certificate or for industry
certifications; ask the receiving college what it accepts before you enrol.</p>'''
PRE = ("CTS0018 Cybersecurity Associate (600 hours, OCP A) first; this is one of the five OCP B choices of the Applied Cybersecurity career "
       "certificate. The programme runs 450 hours or more, so Rule 6A-10.040 F.A.C. basic-skills levels apply before completion.")
OFFNOTE = '<p>All thirteen carry it at 150 clock hours, the framework\'s figure. Clock-hour courses earn no college credit.</p>\n'


def intro(cid, name, what):
    return ('<h2>Course Description</h2>\n<p><strong>%s %s</strong> is a <strong>150-clock-hour</strong> postsecondary career course: one of '
            'the five specialist courses (OCP B) a student chooses after <a href="/courses/CTS0018">CTS0018</a> Cybersecurity Associate to '
            'finish Florida\'s <strong>Applied Cybersecurity</strong> career certificate. Thirteen technical colleges carry it, all at 150 '
            'hours; no state college does.</p>\n<p>%s</p>\n' % (cid, name, what))


def offs(title):
    return dict(summary='Thirteen technical colleges, all 150 clock hours.', hours_source='published',
                offerings=[off(c, n, title, 0, 150, '') for c, n in PSAV_SCHOOLS])


# ================================================================ CTS0060
H = intro('CTS0060', 'Software Security Specialist',
          'It is the <strong>secure coding</strong> option: how software is built and run, how attackers exploit it, and how to write programs '
          'that resist them. The state framework\'s six standards are the required outcomes below; the framework publishes no benchmarks '
          'under them, so how far each goes (and in which programming language) is the college\'s choice.') + lo([
    'Explain software design, structure and operation.',
    'Describe the common attack vectors used against software.',
    'Validate input syntax.',
    'Apply best practices for processing input data so that program code is safe and secure.',
    'Explain the role of environment variables in how software applications run.',
    'Use program design strategies that inhibit privilege-escalation attacks.',
], [
    'Commonly covers: buffer overflows, injection and other weaknesses on the CWE Top 25 list.',
    'Commonly covers: code review and automated scanning tools (static and dynamic analysis).',
    'Commonly covers: least privilege, safe error handling and secure defaults.',
], [
    'How programs are structured and executed.',
    'Software attack vectors.',
    'Input validation.',
    'Safe handling of input data.',
    'Environment variables and the runtime environment.',
    'Privilege and privilege escalation.',
], [
    'Memory-safety errors (buffer overflows).',
    'Injection weaknesses.',
    'Secure development life cycle and code review.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + CWE + OWASP + '''<li>A programming environment the college chooses (the framework does not name a language) and a virtual machine for testing.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + CAREER_FW + O_SWDEV + O_SEC + NICE + '''</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + psav_table(PSAV_SCHOOLS) + OFFNOTE + STRUCT + '''
<h3>Is this the right OCP B for you?</h3>
<p>This option suits a student who already programs or wants to. It is the only one of the five centred on writing code; if you have not
programmed before, ask the college what language it uses and whether a programming course comes first.</p>
<h2>AI Integration (Optional)</h2>
<p>AI coding assistants write working code quickly, and they also reproduce the weaknesses this course teaches you to find: unchecked input,
string-built queries, secrets left in code. Treat generated code as code from a stranger: read it, test it with hostile input, and scan it.
Never paste an employer's source code or secrets into a public AI tool, and follow your instructor's policy on AI-assisted work.</p>'''
write('CTS0060', 'Software Security Specialist (Applied Cybersecurity, OCP B)', H, 0, 150, PRE, offs('Software Security Specialist'))

# ================================================================ CTS0085
H = intro('CTS0085', 'Web Security Specialist',
          'Despite the name, it is the <strong>secure communications</strong> option: the protocols that protect traffic and identity across '
          'the Internet and an intranet (SSL/TLS, IPsec, S/MIME email, Kerberos and identity federation) rather than web application '
          'coding. The state framework\'s six standards are the required outcomes below.') + '''<p>⚠ The framework still says <em>SSL</em>. SSL 3.0, the last
version, was deprecated by the IETF in June 2015 (RFC 7568); what protects web traffic now is its successor, TLS, currently version 1.3.
Expect the course to teach the SSL/TLS family and to use the two names loosely.</p>
''' + lo([
    'Explain the primary security services used in Internet and intranet environments.',
    'Describe the SSL/TLS protocol stack and its elements.',
    'Explain IPsec: its uses, elements and mechanisms.',
    'Explain S/MIME: its uses, functions, cryptographic algorithms and key certificates.',
    'Explain Kerberos and its role in third-party authentication on a distributed network.',
    'Explain identity management and how identity information is exchanged securely across domains.',
], [
    'Commonly covers: certificates and public key infrastructure.',
    'Commonly covers: single sign-on and federation standards (SAML, OAuth, OpenID Connect).',
    'Commonly covers: configuring HTTPS and a VPN in a lab.',
], [
    'Security services: confidentiality, integrity, authentication, non-repudiation.',
    'SSL/TLS.',
    'IPsec.',
    'S/MIME email security.',
    'Kerberos.',
    'Identity management and federation.',
], [
    'Public key infrastructure and certificates.',
    'Web application risks (OWASP Top 10).',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>The standards themselves, free from the RFC Editor: <a href="https://www.rfc-editor.org/rfc/rfc8446">RFC 8446</a> (TLS 1.3),
<a href="https://www.rfc-editor.org/rfc/rfc7568">RFC 7568</a> (deprecating SSL 3.0), <a href="https://www.rfc-editor.org/rfc/rfc4301">RFC 4301</a>
(IPsec architecture), <a href="https://www.rfc-editor.org/rfc/rfc8551">RFC 8551</a> (S/MIME 4.0) and
<a href="https://www.rfc-editor.org/rfc/rfc4120">RFC 4120</a> (Kerberos V5).</li>
''' + OWASP + SECPLUS + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + CAREER_FW + O_SEC + O_WEBDEV + NICE + '''</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + psav_table(PSAV_SCHOOLS) + OFFNOTE + STRUCT + '''
<h3>Is this the right OCP B for you?</h3>
<p>The title suggests web development; the standards are about network protocols and identity. A student who wants to secure web
applications will find more of that in <a href="/courses/CTS0060">CTS0060</a> Software Security Specialist.</p>
<h2>AI Integration (Optional)</h2>
<p>AI assistants explain protocols well and are often out of date: they still recommend TLS 1.0, old cipher suites or SSL settings that
are now deprecated. Check any configuration they suggest against the current RFC or vendor guidance, never paste private keys or
certificates into an AI tool, and follow your instructor's policy on AI-assisted work.</p>'''
write('CTS0085', 'Web Security Specialist (Applied Cybersecurity, OCP B)', H, 0, 150, PRE, offs('Web Security Specialist'))

# ================================================================ CTS0089
H = intro('CTS0089', 'Information Security Administrator',
          'It is the <strong>project</strong> option: a team penetration test, from plan to presentation, that applies what OCP A taught. Its '
          'thirteen state standards are mostly about running a project (planning, teamwork, records, time and resources, safety, '
          'presentation); the technical ones are detecting and fixing vulnerabilities and forensic analysis. The last standard asks the '
          'student to show competence in the area of the Applied Cybersecurity programme the project is based on.') + '''<p>⚠ Do not confuse it with
<a href="/courses/CTS0021">CTS0021</a>: SCNS still gives CTS0021 the old statewide title <em>Information Security Administrator I</em>, though
every college calls that course <em>Data Security Specialist</em>.</p>
''' + lo([
    'Plan, organise and carry out a penetration-testing plan.',
    'Detect and resolve system vulnerabilities.',
    'Conduct forensic analysis proficiently.',
    'Work as a member of a team, manage time to a plan and manage resources.',
    'Keep acceptable records of progress, problems and solutions.',
    'Use tools, materials and processes safely, and complete a safety skills inventory.',
    'Research the project\'s subject and document the results.',
    'Present the progress, results and outcomes with suitable media.',
    'Demonstrate acceptable project values and competence in the programme area the project is based on.',
], [
    'Commonly covers: written rules of engagement and a scope signed before testing.',
    'Commonly covers: a final report with findings ranked by risk and recommended fixes.',
], [
    'Penetration-test planning and scope.',
    'Vulnerability scanning, exploitation in a lab, and remediation.',
    'Forensic analysis.',
    'Project management: time, resources, records.',
    'Teamwork.',
    'Reporting and presentation.',
], [
    'Testing methodology (NIST SP 800-115).',
    'Adversary techniques (MITRE ATT&amp;CK).',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + SP115 + ATTACK + IR + CSF + '''<li>An isolated lab network of virtual machines to test against.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + CAREER_FW + O_SEC + O_PEN + O_SUPPORT.replace('a common first job', 'the entry job') + '''</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + psav_table(PSAV_SCHOOLS) + OFFNOTE + STRUCT + '''
<h3>Authorisation</h3>
<p>Penetration testing without written permission is a crime under federal law and Chapter 815 of the Florida Statutes, whatever the
intent. Test only the lab systems the course provides, inside the agreed scope.</p>
<h2>AI Integration (Optional)</h2>
<p>AI tools can summarise scan output, suggest next steps and draft a report, and they will also invent vulnerabilities, misread tool
output and propose commands that reach outside the scope. Verify every finding yourself before it goes in the report, never paste a
client's or employer's data into a public AI tool, and follow your instructor's policy on AI-assisted work.</p>'''
write('CTS0089', 'Information Security Administrator (Applied Cybersecurity, OCP B)', H, 0, 150, PRE,
      offs('Information Security Administrator'))
