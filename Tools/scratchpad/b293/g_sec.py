# -*- coding: utf-8 -*-
"""Batch 293 group A: write drafts for CTS1120, CTS1120C, CTS2120C (statewide title "Security+").
    python scratchpad/b293/g_sec.py   (from Tools/)"""
import json

CONV_L = "Florida's convention of 15 contact hours per credit for a lecture course."
CONV_C = "Florida's convention of 20 contact hours per credit for a combined lecture-and-laboratory course."


def off(inst, name, title, cr, hrs=None, note=''):
    return dict(institution=inst, institution_name=name, title=title, credits=cr, contact_hours=hrs, note=note)


def ul(items):
    return '<ul class="list-group list-group-flush">\n' + '\n'.join(
        '<li class="list-group-item">%s</li>' % i for i in items) + '\n</ul>'


def table(rows):
    body = '\n'.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in rows)
    return ('<table class="table table-sm">\n<thead><tr><th>Institution</th><th>Its title</th><th>Credits</th>'
            '<th>Contact hours</th></tr></thead>\n<tbody>\n%s\n</tbody></table>' % body)


SIBLINGS = {
    'CTS1120': 'lecture course at seven public colleges and universities',
    'CTS1120C': 'lecture-and-laboratory course at Florida State College at Jacksonville, Polk State and Valencia',
    'CTS2120C': '2000-level lecture-and-laboratory course at Broward, Eastern Florida and Pensacola State',
}


def siblings(me):
    parts = ['<a href="/courses/%s">%s</a> (%s)' % (k, k, v) for k, v in SIBLINGS.items() if k != me]
    return ('<li><strong>The same subject under other Florida numbers.</strong> The state titles three numbers '
            '<em>Security+</em>: this one, %s. Security+ preparation also appears as <a href="/courses/CET1660C">CET1660C</a> '
            '(South Florida State), <a href="/courses/CET1660">CET1660</a> (a private institution only) and, as a clock-hour '
            'career course, <a href="/courses/CTS0018">CTS0018 Cybersecurity Associate</a> at the technical colleges. '
            '<a href="/courses/CTS2120">CTS2120 Security Essentials</a> (no <code>C</code>) is a separate number at four '
            'colleges.</li>' % ' and '.join(parts))


RESOURCES = '''<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://www.comptia.org/en-us/certifications/security/">CompTIA Security+</a>: the certification this course prepares for. CompTIA
now recommends Security+ V8; the English V7 exam retires June 11, 2027, so check which version your section's materials follow.</li>
<li><a href="https://www.professormesser.com/">Professor Messer</a>: free video courses, notes and practice questions for CompTIA A+, Network+
and Security+.</li>
<li><a href="https://www.nist.gov/cyberframework">NIST Cybersecurity Framework (CSF 2.0)</a>: the federal framework for managing cybersecurity
risk, the vocabulary of the governance and risk-management part of the course.</li>
<li>Virtual machines or a vendor lab platform for the hands-on work (several carriers name one, for example TestOut Security Pro at Chipola and
Cengage MindTap at Gulf Coast).</li>
</ul>'''

CAREERS = '''<h2>Career Pathways</h2>
<ul>
<li>Network and systems administration and IT support, where Security+ is a common early credential (O*NET
<a href="https://www.onetonline.org/link/summary/15-1244.00">15-1244.00 Network and Computer Systems Administrators</a>).</li>
<li>Security analysis and security operations, usually after experience in support or administration (O*NET
<a href="https://www.onetonline.org/link/summary/15-1212.00">15-1212.00 Information Security Analysts</a>).</li>
<li><a href="https://niccs.cisa.gov/tools/nice-framework">NICE Workforce Framework for Cybersecurity</a> (CISA): the work roles in
cybersecurity and the knowledge and skills each needs.</li>
</ul>'''

AI = '''<h2>AI Integration (Optional)</h2>
<p>AI tools can explain a concept, quiz you on terms and walk through a scenario question, and the same tools write convincing phishing
and help attackers automate reconnaissance. Do not paste real passwords, keys, logs or company data into an AI tool, test only systems you
are authorised to test (unauthorised access is a crime under federal law and Chapter 815 of the Florida Statutes), and follow your
instructor's policy on AI-assisted work. Certification exams are taken without AI help, so check that you can answer on your own.</p>'''

REQ_OUT = [
    'Compare types of threat actors, attacks and vulnerabilities, including malware, social engineering, password attacks, spoofing, '
    'session hijacking and denial of service.',
    'Explain the security goals of confidentiality, integrity and availability, with authentication and non-repudiation.',
    'Describe secure network architecture and perimeter defences such as firewalls, VPNs and intrusion detection.',
    'Explain identity and access management: authentication, authorisation and account management.',
    'Compare basic cryptography concepts and their uses, including encryption, hashing and public key infrastructure.',
    'Explain risk management, security policies and procedures, business continuity and incident response.',
    'Prepare for the CompTIA Security+ certification exam.',
]
OPT_OUT = [
    'Commonly covered: install and configure security components on hosts and networks in a lab.',
    'Commonly covered: analyse indicators of compromise and the output of security tools.',
    'Commonly covered: describe wireless, mobile, cloud and application security.',
    'Commonly covered: relate controls to compliance requirements and frameworks.',
]
REQ_TOP = [
    'Threats, attacks and vulnerabilities.',
    'Security architecture and network defences (firewalls, VPN and remote access, intrusion detection).',
    'Host, application and data security.',
    'Identity and access management.',
    'Cryptography and PKI.',
    'Risk management, governance and compliance; security policies.',
    'Security operations and incident response.',
]
OPT_TOP = [
    'Wireless and mobile device security.',
    'Vulnerability assessment and security audits.',
    'Business continuity and recovery.',
    'Legal issues and ethics.',
]


def outcomes():
    return ('<h2>Learning Outcomes</h2>\n<h3>Required Outcomes</h3>\n' + ul(REQ_OUT) + '\n<h3>Optional Outcomes</h3>\n' + ul(OPT_OUT)
            + '\n<h2>Major Topics</h2>\n<h3>Required Topics</h3>\n' + ul(REQ_TOP) + '\n<h3>Optional Topics</h3>\n' + ul(OPT_TOP))


VERSION_NOTE = ('<h3>Exam versions</h3>\n<p>The certification behind this course changes every few years and course descriptions lag behind: '
                'Florida State College at Jacksonville\'s description lists five exam domains and Gulf Coast\'s syllabus lists six, each the '
                'outline of an earlier version. CompTIA now recommends Security+ V8, and the English V7 exam retires June 11, 2027. A student '
                'planning to sit the exam should ask which version the section prepares for.</p>')

# ---------------------------------------------------------------- CTS1120
H1120 = '''<h2>Course Description</h2>
<p><strong>CTS1120</strong> carries the statewide title <em>Security+</em>: an introductory course in computer and network security that
prepares students for the CompTIA Security+ certification. Seven public institutions offer it, under six titles, as a lecture course: at
3 credits at six of them and at <strong>4 credits at Miami Dade College</strong>.</p>
<p>The descriptions agree on the core. Gulf Coast State: <em>"This course introduces students to the terminology and concepts associated
with network and systems security. Topics addressed include operating system security viruses, worms and malicious software; authentication,
encryption and account-based security; wireless security; web, remote access /VPN; perimeter defenses; and security management. This course
prepares students to pass the CompTIA Security+ exam."</em> Miami Dade's covers general network security concepts, compliance and operational
security, threats and vulnerabilities, application, data and host security, access control and identity management, and cryptography, with
hands-on training. Seminole State adds password crackers, operating-system exploits, IP spoofing, session hijacking, denial of service,
company-wide security policy, security audits and recovery from attacks. St. Petersburg College adds security policies, intrusion detection,
firewalls, log auditing and current hacker techniques. Chipola's includes legal issues and policies, managing risks and e-commerce needs, and
says the course has both lecture and structured lab experiences.</p>
<p>FIU, the one university carrier, describes a general-audience course (<em>"Don't get hacked, be safe, and protect your digital footprint
... Recognize and prevent threats."</em>), so FIU's section may differ from the certification-preparation courses at the state colleges.</p>
''' + outcomes() + '\n' + RESOURCES + '\n' + CAREERS + '''
<h2>Where to Learn More</h2>
<ul>
<li>Carriers' own pages: <a href="https://www.mdc.edu/asa/documents/competencies/pdf/CTS1120%20Cybersecurity%20Fundamentals.pdf">Miami Dade's
competencies for CTS1120</a> (eight competencies, updated Fall 2025), <a href="https://www.gulfcoast.edu/catalog/current/courses/cts/index.html">Gulf
Coast State's CTS course list</a>, <a href="https://www.seminolestate.edu/catalog/courses/cts1120">Seminole State's course page</a>,
<a href="https://courses.spcollege.edu/description/CTS-1120/expopup">St. Petersburg College's description</a> and
<a href="https://www.chipola.edu/archived-course-syllabi/cts1120/">Chipola's syllabus page</a>.</li>
''' + siblings('CTS1120') + '''
<li>Courses that follow it: <a href="/courses/CTS2314">CTS2314 Network Defense and Countermeasures</a> and
<a href="/courses/CTS2315">CTS2315 Intrusion Detection and Firewalls</a> at Gulf Coast both require CTS1120.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Chipola College', 'Introduction to Network Security', '3', 'not published; lecture with structured labs'),
    ('Florida International University', 'Fundamentals of Cybersecurity', '3', 'not published (lecture)'),
    ('Gulf Coast State College', 'Computer &amp; Network Security (Security +)', '3', '3 lecture hours a week'),
    ('Miami Dade College', 'Cybersecurity Fundamentals', '<strong>4</strong>', 'not published'),
    ('Santa Fe College (state record from July 2026)', 'Fundamentals of Information Security', '3', 'not published'),
    ('St. Petersburg College', 'Network Security Foundations', '3', 'not published'),
    ('Seminole State College of Florida', 'Introduction to Internetworking Security (Security+)', '3', 'not published; lab fee'),
]) + '''
<p>The guide's 45 hours is 3 credits at 15 contact hours a credit (Gulf Coast's 3 lecture hours a week over a 15-week term). Miami Dade's
4-credit version is the exception. Prerequisites differ by school: Gulf Coast requires CTS1650 or instructor permission; Seminole State requires
CET1179; Chipola requires college-ready reading and CTS1110 and CTS1131 (or equivalent certifications or department consent); Miami Dade has
none but recommends prior networking knowledge; St. Petersburg recommends previous network training or experience. At St. Petersburg, credit is
given for CTS1120 or CJE1678, not both, and the course is paired with CIS1358 for Security+ preparation. Gulf Coast offers it in spring.</p>
''' + VERSION_NOTE + '''
<h3>Transfer</h3>
<p>CTS1120 is a workforce (A.S.-side) course at the state colleges. The number is the same everywhere, but the content and credit are not
quite: a student moving between colleges with a 4-credit Miami Dade CTS1120, or moving between CTS1120 and the <code>C</code> or 2000-level
numbers above, should ask the receiving department how the course will count toward its programme.</p>
''' + AI

# ---------------------------------------------------------------- CTS1120C
H1120C = '''<h2>Course Description</h2>
<p><strong>CTS1120C</strong> carries the statewide title <em>Security+</em>. The <code>C</code> marks lecture and laboratory taken together
as one course. Three public colleges offer it, each at 3 credits: Florida State College at Jacksonville (<em>Fundamentals of Information
Security</em>), Polk State College (<em>Cybersecurity Fundamentals</em>) and Valencia College (<em>Introduction to Network Security</em>).</p>
<p>Florida State College at Jacksonville's description: <em>"This course provides the fundamental knowledge necessary for a student to become
proficient in the field of Information Security. This course is vendor-neutral and focused on the industry recognized Security+ certification
competencies to prepare the student for a wide variety of security responsibilities."</em> It covers <em>"Attacks, Threats and Vulnerabilities;
Architecture and Design; Implementation; Operations and Incident Response; Governance, Risk, and Compliance."</em> Valencia's catalogue lists the
course without a description. Polk State's catalogue entry was not read for this guide; at Polk it is the prerequisite (with CTS2321C) for
<a href="/courses/CAI2003C">CAI2003C Artificial Intelligence for Cybersecurity</a>.</p>
''' + outcomes() + '\n' + RESOURCES + '\n' + CAREERS + '''
<h2>Where to Learn More</h2>
<ul>
<li>Carriers' own pages: <a href="https://catalog.fscj.edu/courses/1063611">Florida State College at Jacksonville's catalogue entry</a> and
<a href="https://catalog.valenciacollege.edu/coursedescriptions/coursesoffered/cts/">Valencia's CTS course list</a>.</li>
''' + siblings('CTS1120C') + '''
<li>Courses that follow it: <a href="/courses/CTS2317C">CTS2317C Advanced Network Security</a> at Valencia (prerequisite CIS1354 or CTS1120C)
and <a href="/courses/CAI2003C">CAI2003C</a> at Polk State.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Florida State College at Jacksonville', 'Fundamentals of Information Security', '3', '<strong>60</strong> (4 lecture/laboratory hours a week)'),
    ('Polk State College', 'Cybersecurity Fundamentals', '3', 'not read'),
    ('Valencia College', 'Introduction to Network Security', '3', 'catalogue: 2 contact, 1 lab'),
]) + '''
<p>The guide's 60 hours is Florida State College at Jacksonville's published figure. Valencia's catalogue lists the course as 3 credits with
2 contact and 1 laboratory hours. A private institution also carries the number; it is not listed here.</p>
<p>Prerequisites at Florida State College at Jacksonville: CTS1131C and CTS1133C, <strong>or</strong> CGS1060C, CNT1015C and CNT2001C, each with a
grade of C or higher. It counts toward FSCJ's bachelor's, A.S. and technical certificate programmes.</p>
''' + VERSION_NOTE + '''
<h3>Transfer</h3>
<p>CTS1120C is a workforce (A.S.-side) course. It shares its statewide title with the lecture number <a href="/courses/CTS1120">CTS1120</a> and the
2000-level <a href="/courses/CTS2120C">CTS2120C</a>; a student moving between colleges should ask the receiving department how it will count
toward its programme.</p>
''' + AI

# ---------------------------------------------------------------- CTS2120C
H2120C = '''<h2>Course Description</h2>
<p><strong>CTS2120C</strong> carries the statewide title <em>Security+</em>: a 2000-level lecture-and-laboratory course that prepares students
for the CompTIA Security+ certification. Three state colleges carry it: Broward College (<em>Security+</em>), Eastern Florida State College
(<em>Network Security Fundamentals</em>) and Pensacola State College (<em>Security +</em>). The state record gives 3 credits at all three;
<strong>Broward's catalogue lists it at 4 credits</strong> (see Offering Notes).</p>
<p>Pensacola State's description: <em>"Serves the needs of individuals interested in understanding the field of network-security and how the
field relates to other areas of Information Technology. Provides the broad-based knowledge necessary to prepare the student for further study in
specialized security fields or may be used as a course for those interested in a general introduction to field network security. Prepares the
student for the CompTIA Security + certification exam."</em> Broward's: <em>"This course provides the student with an understanding of the
computer, network, infrastructure, and information security issues faced by industry worldwide. Expertise necessary to combat and protect
intellectual property from theft and destruction are also developed. The skills developed by students who complete this course will prepare them
for the Security+ certification exam."</em> Eastern Florida's catalogue did not list the course when checked.</p>
''' + outcomes() + '\n' + RESOURCES + '\n' + CAREERS + '''
<h2>Where to Learn More</h2>
<ul>
<li>Carriers' own pages: <a href="https://catalog.broward.edu/course-descriptions/cts/">Broward's CTS course descriptions</a> and
<a href="https://pensacolastate.smartcatalogiq.com/en/2025-2026/catalog/courses/cts-computer-technology-and-skills/2000/cts-2120c">Pensacola State's
catalogue entry</a> (2025-26).</li>
''' + siblings('CTS2120C') + '''
<li>What it leads to at Broward: <a href="/courses/CTS2126C">CTS2126C PenTest+</a> requires CTS1134C and CTS2120C (grade C), and Broward's
upper-division CTS3128C CISSP accepts CTS2120C (grade C) or CET2688C as its prerequisite.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Broward College', 'Security+', '3 in the state record; <strong>4.00 in Broward\'s catalogue</strong>', '<strong>64</strong> (32 lecture + 32 lab)'),
    ('Eastern Florida State College', 'Network Security Fundamentals', '3', 'not published (no catalogue entry found)'),
    ('Pensacola State College', 'Security +', '3', 'not published'),
]) + '''
<p>The guide's 60 hours is 3 credits at 20 contact hours a credit for a lecture-and-laboratory course; Broward publishes 64. Prerequisites:
Broward, CTS1134C (Network+) or CTS1661C (Cisco CCNA1), grade C, with a $55 laboratory fee; Pensacola State, (CIS1350C and CET1588) or
(CIS1350C and CNT1700C), offered fall, spring and summer, A.S. only, with a lab fee.</p>
''' + VERSION_NOTE + '''
<h3>Transfer</h3>
<p>CTS2120C is a workforce (A.S.-side) course and Pensacola State marks it A.S. only. Its statewide title is shared with
<a href="/courses/CTS1120">CTS1120</a> and <a href="/courses/CTS1120C">CTS1120C</a>; a student with one of those should not expect to take
CTS2120C as well without asking, and a student moving between colleges should ask the receiving department how it will count.</p>
''' + AI

PRE = {
    'CTS1120': ('Varies by college: Gulf Coast, CTS1650 or instructor permission; Seminole State, CET1179; Chipola, college-ready reading and '
                'CTS1110 and CTS1131 (or equivalent certifications or department consent); Miami Dade, none (networking knowledge recommended); '
                'St. Petersburg, previous network training or experience recommended. FIU, Santa Fe: none found.'),
    'CTS1120C': ('Florida State College at Jacksonville: CTS1131C and CTS1133C, or CGS1060C, CNT1015C and CNT2001C (grade C or higher). '
                 'Polk State and Valencia: not found.'),
    'CTS2120C': ('Broward: CTS1134C or CTS1661C (grade C). Pensacola State: (CIS1350C and CET1588) or (CIS1350C and CNT1700C); A.S. only. '
                 'Eastern Florida: not found.'),
}

NOTES = {
    'CTS1120': dict(
        summary='Seven public carriers: six at 3 credits, Miami Dade at 4. Gulf Coast publishes 3 lecture hours a week.',
        hours_source='derived', derived_contact_hours=45, derivation=CONV_L,
        offerings=[off('CC', 'Chipola College', 'Introduction to Network Security', 3, None, 'Lecture with structured labs; prereq CTS1110 and CTS1131.'),
                   off('FIU', 'Florida International University', 'Fundamentals of Cybersecurity', 3, None, 'General-audience description; lecture.'),
                   off('GCSC', 'Gulf Coast State College', 'Computer & Network Security (Security +)', 3, None, '3 lecture hours a week; prereq CTS1650; spring.'),
                   off('MDC', 'Miami Dade College', 'Cybersecurity Fundamentals', 4, None, 'Competencies published (Fall 2025); no prerequisite.'),
                   off('SFC', 'Santa Fe College', 'Fundamentals of Information Security', 3, None, 'State record from 2026-07-22; no description read.'),
                   off('SPC', 'St. Petersburg College', 'Network Security Foundations', 3, None, 'Credit for CTS1120 or CJE1678, not both.'),
                   off('SSCF', 'Seminole State College of Florida', 'Introduction to Internetworking Security (Security+)', 3, None, 'Prereq CET1179; lab fee.')]),
    'CTS1120C': dict(
        summary='Three public carriers, all at 3 credits. FSCJ publishes 60 contact hours (4 a week); Valencia lists 2 contact and 1 lab.',
        hours_source='published',
        offerings=[off('FSCJ', 'Florida State College at Jacksonville', 'Fundamentals of Information Security', 3, 60, '4 lecture/laboratory hours a week.'),
                   off('PSC', 'Polk State College', 'Cybersecurity Fundamentals', 3, None, 'Catalogue not read; prerequisite of CAI2003C.'),
                   off('VC', 'Valencia College', 'Introduction to Network Security', 3, None, 'Catalogue: 3 credits, 2 contact, 1 lab; no description.')]),
    'CTS2120C': dict(
        summary='Three state colleges at 3 credits in the state record; Broward\'s catalogue lists 4.00 credits and 64 contact hours.',
        hours_source='derived', derived_contact_hours=60, derivation=CONV_C,
        offerings=[off('BC', 'Broward College', 'Security+', 3, 64, 'Catalogue: 4.00 credits, 32 lecture + 32 lab hours; prereq CTS1134C or CTS1661C.'),
                   off('EFSC', 'Eastern Florida State College', 'Network Security Fundamentals', 3, None, 'No catalogue entry found.'),
                   off('PESC', 'Pensacola State College', 'Security +', 3, None, 'A.S. only; offered FA, SP, SU; lab fee.')]),
}

GUIDES = {
    'CTS1120': ('Security+ (CTS1120)', H1120, 3, 45),
    'CTS1120C': ('Security+ (CTS1120C, lecture and laboratory)', H1120C, 3, 60),
    'CTS2120C': ('Security+ (CTS2120C, lecture and laboratory)', H2120C, 3, 60),
}

for cid, (title, html, cr, hrs) in GUIDES.items():
    d = {'title': title, 'html_content': html.strip(), 'credits': cr, 'contact_hours': hrs, 'prerequisites': PRE[cid], 'version': '1.0',
         'offering_notes': NOTES[cid]}
    json.dump(d, open('drafts/%s_guide.json' % cid, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(cid, len(d['html_content']), len(d['prerequisites']))
