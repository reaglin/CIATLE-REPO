# -*- coding: utf-8 -*-
"""Batch 312: drafts for CIS3360, CIS4204, CIS4362, CNT4406, CIS3361.
    python scratchpad/b312/g.py   (from Tools/)"""
import re
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import AI_SEC, ATTACK, CSF, IR, NICE, O_ADMIN, O_MGR, O_SEC, SECPLUS, lo, off, table, write  # noqa: E402

CONV = "Florida's convention of 15 contact hours per credit for a lecture course."
# Outside links: every one fetched and read 2026-12-22 (or in batches 293-301 for those in common.py)
N = 'https://csrc.nist.gov/pubs/'
S815 = 'https://www.flsenate.gov/Laws/Statutes/2026/Chapter815/All'
S501 = 'https://www.flsenate.gov/Laws/Statutes/2026/501.171'
S282 = 'https://www.flsenate.gov/Laws/Statutes/2026/282.318'
CISM = 'https://www.isaca.org/credentialing/cism'
CISSP = 'https://www.isc2.org/certifications/cissp'
CC = 'https://www.isc2.org/certifications/cc'
PENT = 'https://www.comptia.org/en-us/certifications/pentest/'
OSCP = 'https://www.offsec.com/courses/pen-200/'
SEED = 'https://seedsecuritylabs.org/'
ANDERSON = 'https://www.cl.cam.ac.uk/archive/rja14/book.html'


def a(url, text):
    return '<a href="%s">%s</a>' % (url, text)


def c(cid, label=None):
    return a('/courses/' + cid, label or cid)


def onet(code, name, note):
    return '<li>%s (O*NET %s).</li>\n' % (note, a('https://www.onetonline.org/link/summary/' + code, code + ' ' + name))


O_PEN = onet('15-1299.04', 'Penetration Testers', 'Penetration testing and vulnerability assessment')
O_ENG = onet('15-1299.05', 'Information Security Engineers', 'Security engineering')
O_DEV = onet('15-1252.00', 'Software Developers', 'Software development, including secure software')
O_MATH = onet('15-2021.00', 'Mathematicians', 'Cryptography research, usually after graduate study; O*NET lists cryptographer among this occupation\'s job titles')
LEGAL = ('<p>⚠ Practise only on systems you own or have written permission to test: your course\'s lab, a virtual machine, or a site built for '
         'practice. Under ' + a(S815, 'Chapter 815, Florida Statutes') + ' (the Florida Computer Crimes Act), accessing a computer, system or '
         'network knowingly and without authorisation is an offence, and federal law has its own computer crime statute. Good intentions and a '
         'lack of damage do not make it lawful.</p>')
ANDERSON_LI = '<li>Ross Anderson, ' + a(ANDERSON, '<em>Security Engineering</em>') + ': chapters free to read online from the author\'s Cambridge page.</li>\n'
SEED_LI = '<li>' + a(SEED, 'SEED Labs') + ': more than 40 free hands-on labs in software, network, web and system security.</li>\n'
SP12 = '<li>' + a(N + 'sp/800/12/r1/final', 'NIST SP 800-12 Rev. 1') + ', <em>An Introduction to Information Security</em> (June 2017), free.</li>\n'
WIRESHARK = '<li>' + a('https://www.wireshark.org/docs/', 'Wireshark documentation') + ': the standard free tool for capturing and reading network traffic.</li>\n'
OWASP10 = '<li>' + a('https://owasp.org/projects/top-ten', 'OWASP Top 10') + ': the most critical web application security risks.</li>\n'

HEAD = ('Institution', 'Its title', 'Credits', 'Prerequisite and notes')


def rows(L):
    return table([('%s (%s)' % (n, k), t, str(cr), p) for k, n, t, cr, p in L], head=HEAD)


def offs(L):
    return [off(k, n.replace('&amp;', '&'), t.replace('&amp;', '&'), cr, None, re.sub(r'<[^>]+>', '', p)[:1].upper() + re.sub(r'<[^>]+>', '', p)[1:] + '.')
            for k, n, t, cr, p in L]


FAMU, FLP, UF, USF = 'Florida A&amp;M University', 'Florida Polytechnic University', 'University of Florida', 'University of South Florida'
MDC, UNF, FSW = 'Miami Dade College', 'University of North Florida', 'Florida SouthWestern State College'

# ---------------------------------------------------------------------------------------------------------------- CIS3360
L = [
    ('FSWSC', FSW, 'Principles of Security', 3, 'CTS 2120, minimum grade C'),
    ('MDC', MDC, 'Principles of Information Security', 4, 'CTS 1134 or CTS 1650 (college competency document, Spring 2021)'),
    ('SJRSC', 'St. Johns River State College', 'Principles of Information Security', 3, 'none in the state record; check the college catalogue'),
    ('SSCF', 'Seminole State College of Florida', 'Principles of Security', 3, 'CET 1179 or equivalent; offered fall, spring and summer'),
    ('UCF', 'University of Central Florida', 'Security in Computing', 3,
     'state record: COP 3223C or EGN 3211, grade C (C programming); confirm in the current catalogue'),
    ('USF', USF, 'Principles of Information Security', 3, 'none; restricted to majors, and noted for Applied Science (BSAS) students'),
]
h = '''<h2>Course Description</h2>
<p><strong>CIS3360 Principles of Information Security</strong> is an upper-division introduction to information security: what has to be
protected and from whom, how attacks work, and the policies, people and technical controls that defend an organisation. The statewide title is
<em>Introduction to Computer Security</em>. <strong>Six Florida public institutions</strong> carry it: UCF, USF, Miami Dade, Florida
SouthWestern, St. Johns River State and Seminole State. It is <strong>4 credits at Miami Dade and 3 credits at the other five</strong>.</p>
<p>Seminole State describes <em>"an introduction and overview of security issues for organizational and institutional computing. Physical,
software and computing systems security will be discussed. Students will be required to perform introductory security analyses, write code to
automate some security preparedness tasks and set up a protection scheme for a simple PC computer."</em> St. Johns River uses almost the same
words. Miami Dade and Florida SouthWestern stress the link between policy and the mechanisms that enforce it.</p>
<h3>⚠ Two emphases on one number</h3>
''' + table([
    ('Technical (UCF, <em>Security in Computing</em>)', 'Malware, intrusion patterns and tools; Windows, UNIX, TCP/IP and application vulnerabilities; detection',
     'C programming is required first; a computer science textbook such as Goodrich and Tamassia'),
    ('Organisational (USF)', 'Terminology, history, risk, law, planning and security programme management',
     'No prerequisite; written to suit information systems, criminal justice, political science and accounting students'),
    ('Between the two (Miami Dade, Florida SouthWestern, Seminole State, St. Johns River)', 'Policy and controls together with applied cryptography, access control and network defence',
     'An earlier networking, operating systems or security course at most of them'),
], head=('Version', 'What it stresses', 'How to recognise it')) + '''
<p>Both are sound introductions, but they prepare you for different next courses. If yours is the organisational version and you plan to take
ethical hacking or network security, add programming and networking first.</p>
''' + lo(
    ['Define confidentiality, integrity and availability, with authenticity and accountability, and use them to analyse a system.',
     'Apply core security principles such as defence in depth, least privilege, separation of privilege and open design.',
     'Classify threats and attacks: social engineering, malware, password attacks, spoofing, denial of service and software exploitation.',
     'Explain what symmetric encryption, public-key encryption, hashing, digital signatures and certificates each do, and where each is used.',
     'Compare authentication methods and access control models, including multi-factor authentication and discretionary, mandatory and '
     'role-based access control.',
     'Explain the roles of firewalls, intrusion detection systems and virtual private networks.',
     'Identify the main legal, ethical and professional duties of people who work in information security.',
     'Explain how security policy, risk assessment and technical controls fit together.'],
    ['Write code or scripts to automate security preparedness tasks (Seminole State, St. Johns River).',
     'Exploit and correct software, operating system and network vulnerabilities in a lab (UCF\'s technical emphasis).',
     'Conduct an initial risk assessment and outline business continuity and disaster recovery plans (USF, Seminole State).',
     'Analyse vulnerability scans and choose a response to an incident (Florida SouthWestern).'],
    ['Security goals, terminology and design principles.',
     'Threats, attacks and the typical phases of an attack.',
     'Cryptography as a tool: ciphers, hashes, signatures, certificates and key management.',
     'Authentication and access control.',
     'Network security controls: firewalls, demilitarised zones, intrusion detection, VPNs.',
     'Security policy and risk management.',
     'Law, ethics and professional conduct.'],
    ['Software security: buffer overflows, SQL injection, cross-site scripting.',
     'Windows and UNIX/Linux security.',
     'Physical security, personnel security and security maintenance.',
     'Business continuity, disaster recovery and incident response.',
     'Introductory digital forensics (USF).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Texts named in college records: Whitman and Mattord, <em>Principles of Information Security</em> (USF, Seminole State); Goodrich and
Tamassia, <em>Introduction to Computer Security</em> (UCF); Maymi and Harris, <em>CISSP All-in-One Exam Guide</em>, 9th edition (a Seminole
State section, Spring 2027). Several of those records are old, so buy the edition your instructor names.</li>
''' + SP12 + CSF + ANDERSON_LI + SEED_LI + '''</ul>
<h2>Career Pathways</h2>
<p>This is a first course, not job preparation by itself. It opens the security electives that employers look for.</p>
<ul>
''' + O_SEC + O_ADMIN + O_ENG + NICE + '''</ul>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + rows(L) + '''
<p>No carrier publishes a term total of contact hours. The guide's 45 are derived from ''' + CONV + ''' Miami Dade's 4 credits would be
60 by the same rule. A student moving from a 3-credit version to Miami Dade's programme should ask how the missing credit is made up.</p>
<h3>What it leads to</h3>
<p>At Miami Dade, CIS3360 is the prerequisite for ''' + c('CIS4204') + ''' Ethical Hacking and ''' + c('CIS3361') + ''' Information Security
Management; at Florida SouthWestern it is required for CIS3361; at Seminole State it is required, with CET 3505, for ''' + c('CIS4361') + '''.
Take it early in the upper-division sequence.</p>
<h3>Similar courses under other numbers</h3>
<p>''' + c('CIS4360') + ''' Introduction to Computer Security (Daytona State, FAMU, FSU, UF, UNF) covers similar ground at senior level. The
state-college courses ''' + c('CTS1120') + ''' and ''' + c('CTS2120') + ''' teach security fundamentals at lower division, often toward
Security+. They are not equivalent numbers: a 1000- or 2000-level course cannot supply upper-division hours toward a Florida bachelor's degree,
so expect some repeated ground at greater depth, and ask the department about substitution before you enrol.</p>
<h3>Certification</h3>
<p>No carrier says the course prepares for one particular exam. The content overlaps with ''' + a(CC, 'ISC2 Certified in Cybersecurity (CC)') + ''',
which requires no work experience, and with CompTIA Security+. Seminole State's use of a CISSP text does not make a student eligible for that
credential: ''' + a(CISSP, 'CISSP') + ''' requires five years of work experience.</p>
<ul>
''' + SECPLUS + '''</ul>
<h3>Stay inside the law</h3>
''' + LEGAL + '\n' + AI_SEC
write('CIS3360', 'CIS3360: Principles of Information Security', h, 3, 45,
      'Varies. MDC: CTS 1134 or CTS 1650. Florida SouthWestern: CTS 2120, grade C. Seminole State: CET 1179 or equivalent. UCF: C programming '
      '(COP 3223C or EGN 3211, grade C, in the state record; confirm in the current catalogue). USF: none, but restricted to majors. St. Johns '
      'River: none in the state record. ⚠ 4 credits at Miami Dade, 3 elsewhere. ⚠ UCF\'s version is technical and assumes programming; USF\'s is '
      'an organisational overview. Check which one you are taking before planning ethical hacking or network security after it.',
      dict(summary='Six Florida public institutions carry CIS3360: Miami Dade at 4 credits, the other five at 3. None publishes contact hours.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV, offerings=offs(L)))

# ---------------------------------------------------------------------------------------------------------------- CIS4204
L = [
    ('FAMU', FAMU, 'Ethical Hacking and Penetration Testing', 3, 'CIS 4360 and CNT 4504 (computer security and computer networks)'),
    ('FLPOLY', FLP, 'Ethical Hacking', 3, 'CIS 4367 Computer Security (Spring 2026 syllabus)'),
    ('MDC', MDC, 'Ethical Hacking I', 4, 'CIS 3360 (competency document, Fall 2025)'),
    ('UF', UF, 'Penetration Testing: Ethical Hacking', 3, 'COP 3530 (data structures)'),
    ('USF', USF, 'Ethical Hacking', 3, 'COP 2030 and MAD 2104, grade C in each (programming and discrete mathematics)'),
]
h = '''<h2>Course Description</h2>
<p><strong>CIS4204 Ethical Hacking</strong> teaches penetration testing: finding and exploiting weaknesses in computers, networks and
applications, with permission, so that they can be fixed. Students work through the stages of a test, from planning and reconnaissance to
exploitation and a written report, in an isolated lab. <strong>Five Florida public institutions</strong> carry it: FAMU, Florida Polytechnic,
Miami Dade, UF and USF. It is <strong>4 credits at Miami Dade and 3 credits at the other four</strong>.</p>
<p>UF's catalogue says the course <em>"covers planning, reconnaissance, scanning, exploitation, post-exploitation, and result reporting.
Discover how system vulnerabilities can be exploited and learn to avoid such problems."</em> Florida Polytechnic approaches computer security
<em>"from the hacker's perspective. Latest hacking tools are explored and countermeasures are proposed."</em></p>
<h3>Depth differs with the prerequisites</h3>
<p>The entry requirements show what each course assumes. FAMU and Florida Polytechnic require an earlier security course, and FAMU a networks
course too. Miami Dade builds on ''' + c('CIS3360') + '''. UF requires data structures, and USF requires programming and discrete mathematics
but no security course; USF's state record goes furthest into low-level work, with buffer and heap overflows, format strings, assembly language
and shellcode. If your programme does not require networking first, learn TCP/IP, ports and the Linux command line before the term starts.</p>
''' + lo(
    ['Explain the role of an ethical hacker and the legal and contractual limits of a penetration test, including scope and written permission.',
     'Describe the stages of a penetration test: planning, reconnaissance, scanning and enumeration, exploitation, post-exploitation, reporting.',
     'Gather information about a target using passive and active footprinting.',
     'Scan and enumerate hosts and services in a lab network and interpret the results.',
     'Identify and exploit known vulnerabilities in isolated lab systems.',
     'Explain common attacks: password attacks, malware, sniffing, denial of service, social engineering and web attacks.',
     'Recommend countermeasures and report findings clearly.'],
    ['Write simple exploits involving buffer overflows, heap overflows, format strings and shellcode (USF).',
     'Use vulnerability identifiers and scoring systems, CVE, NVD and CVSS, to set priorities (Miami Dade).',
     'Test web applications for SQL injection and cross-site scripting (Miami Dade).',
     'Assess wireless networks and mobile platforms (Miami Dade; USF for wireless).',
     'Write shell scripts to automate testing tasks.',
     'Explain how attackers evade firewalls, intrusion detection and honeypots, and how defenders respond (Miami Dade).'],
    ['Ethics, law, rules of engagement and testing methodology.',
     'Reconnaissance and footprinting; social engineering and phishing.',
     'Port scanning, enumeration and vulnerability analysis.',
     'Exploitation of Windows and Linux systems; password cracking.',
     'Malware, backdoors and rootkits.',
     'Packet sniffing, spoofing and denial of service.',
     'Countermeasures and reporting.'],
    ['Memory layout, overflows, format strings, assembly and shellcode.',
     'Web application testing and fuzzing.',
     'Wireless and mobile security testing.',
     'Evading and strengthening firewalls, IDS and IPS.',
     'Post-exploitation, persistence and clean-up.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Texts in use: Georgia Weidman, <em>Penetration Testing: A Hands-On Introduction to Hacking</em>, with Daniel Graham, <em>Ethical Hacking: A
Hands-on Introduction to Breaking In</em>, as an additional text (Florida Polytechnic, Spring 2026). State records also name Jon Erickson,
<em>Hacking: The Art of Exploitation</em> (USF) and <em>Hacking Exposed</em> (UF).</li>
<li>''' + a('https://www.kali.org/docs/', 'Kali Linux documentation') + ''': the testing distribution Florida Polytechnic uses, run in VirtualBox.
Allow for a computer that can run two virtual machines, and disk space for them (that syllabus asks for a 128 GB USB drive).</li>
<li>''' + a(N + 'sp/800/115/final', 'NIST SP 800-115') + ''', <em>Technical Guide to Information Security Testing and Assessment</em> (September
2008): old, but still NIST's final version, and clear on planning and reporting.</li>
<li>''' + a('https://owasp.org/projects/web-security-testing-guide', 'OWASP Web Security Testing Guide') + ''': free, and the usual reference for web
application tests.</li>
''' + OWASP10 + ATTACK + '''<li>''' + a('https://overthewire.org/wargames/', 'OverTheWire wargames') + ''': free, legal practice at the command line; begin with Bandit.</li>
</ul>
<h2>Career Pathways</h2>
<p>Penetration testing is rarely a first job. Many testers start in systems administration, networking, software or a security operations
centre. The course also makes better defenders, which is where most of the jobs are.</p>
<ul>
''' + O_PEN + O_SEC + O_ENG + '''</ul>
<h2>Special Information</h2>
<h3>⚠ Permission comes first</h3>
''' + LEGAL + '''
<p>In paid work the authority to test is a signed agreement that names the systems, the dates and the methods. If a tool reaches a system
outside the agreed scope, stop and report it. Colleges also apply their own acceptable-use rules to students.</p>
<h3>Credits and prerequisites by institution</h3>
''' + rows(L) + '''
<p>No carrier publishes a term total of contact hours; the guide's 45 are derived from ''' + CONV + ''' Miami Dade's 4 credits would be 60 by the
same rule. Lab practice takes substantial time beyond class.</p>
<h3>⚠ One subject, several numbers and levels</h3>
<ul>
<li><strong>State colleges, lower division:</strong> ''' + c('CIS2352') + ''' Ethical Hacking (Central Florida, Florida Gateway, Gulf Coast,
Northwest Florida, Pasco-Hernando, State College of Florida, Santa Fe, St. Petersburg, Tallahassee State).</li>
<li><strong>Upper division under another number:</strong> ''' + c('CIS4200') + ''' Penetration Testing (Gulf Coast, Indian River State, St.
Petersburg, USF). USF carries both CIS4200 and CIS4204, so check which one your degree names.</li>
<li><strong>Second course:</strong> ''' + c('CIS4378') + ''' Ethical Hacking II (Miami Dade).</li>
<li><strong>Graduate:</strong> ''' + c('CIS5209') + ''' (UF, Florida Polytechnic).</li>
</ul>
<p>CIS2352 is a 2000-level course and cannot supply upper-division hours toward a Florida bachelor's degree. A student who took it at a state
college may be asked to take CIS4204 as well; get the department's answer in writing before relying on a substitution.</p>
<h3>Certification</h3>
<p>None of the five catalogue descriptions promises preparation for an exam. Related credentials are ''' + a(PENT, 'CompTIA PenTest+') + ''' (V3,
PT0-003; CompTIA recommends three to four years in a penetration tester role), EC-Council's Certified Ethical Hacker (CEH; Florida Polytechnic
lists a CEH study guide as an additional text) and ''' + a(OSCP, 'OffSec\'s OSCP') + ''', which is earned through a hands-on exam.</p>
''' + AI_SEC.replace('<p>AI tools', '<p>AI assistants can explain a tool\'s output, suggest where to look next and help draft a report. They also invent '
                     'exploits, options and vulnerability numbers that do not exist, so confirm each finding by hand. AI tools', 1)
write('CIS4204', 'CIS4204: Ethical Hacking', h, 3, 45,
      'Varies. FAMU: CIS 4360 and CNT 4504. Florida Polytechnic: CIS 4367. Miami Dade: CIS 3360. UF: COP 3530. USF: COP 2030 and MAD 2104, grade '
      'C in each. ⚠ 4 credits at Miami Dade, 3 elsewhere. Know TCP/IP, ports and the Linux command line before starting, even where they are not '
      'required. ⚠ Test only systems you have written permission to test: unauthorised access is a crime under Chapter 815, Florida Statutes. '
      'The 2000-level CIS 2352 taught at state colleges is a different number and cannot supply upper-division hours.',
      dict(summary='Five Florida public institutions carry CIS4204: Miami Dade at 4 credits, the other four at 3. None publishes contact hours.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV, offerings=offs(L)))

# ---------------------------------------------------------------------------------------------------------------- CIS4362
L = [
    ('FAMU', FAMU, 'Introduction to Cryptology', 3, 'COT 2104 (Mathematics for Computing) in the state record; check the catalogue'),
    ('FAU', 'Florida Atlantic University', 'Cryptography and Information Security', 3,
     'MAS 2103 (linear algebra) and MAD 2502 (computational mathematics), grade C in each'),
    ('FLPOLY', FLP, 'Applied Cryptography', 3,
     'statistics (STA 2023 or STA 3032) and data structures (COP 3530, or COP 4415 with COP 4531), from the Spring 2026 syllabus'),
    ('UF', UF, 'Introduction to Cryptology', 3, 'COT 3100 (discrete structures) or equivalent'),
    ('UNF', UNF, 'Computer Cryptography', 3, 'COP 3530 (data structures) in the state record'),
]
h = '''<h2>Course Description</h2>
<p><strong>CIS4362 Introduction to Cryptology</strong> is a senior-level course on how encryption, digital signatures and related tools work,
why they are believed to be secure, and how they fail. It runs from classical ciphers to the algorithms that protect web traffic today. The
statewide title is <em>Cryptography and Information Security</em>. <strong>Five Florida public universities</strong> carry it, all at
<strong>3 credits</strong>: FAMU, Florida Atlantic, Florida Polytechnic, UF and UNF.</p>
<p>UF's course <em>"introduces classical and modern cryptography and cryptanalysis, including symmetric and asymmetric (public key) ciphers.
Covers cryptographic hash functions, block and stream ciphers, as well as differential and linear cryptanalysis"</em> and <em>"analyzes case
studies of failed implementations."</em></p>
<h3>Mathematics, computing, or both</h3>
''' + table([
    ('FAU', 'Mathematical', 'Entropy, primality and factorisation, discrete logarithms, one-way and trap-door functions, secret sharing; linear algebra is required first'),
    ('UNF', 'Mathematics with programming', 'The needed algebra and number theory are taught in the course, with coding theory; students write software that implements ciphers'),
    ('UF', 'Broad', 'Classical and modern ciphers, cryptanalysis, standards, failed implementations'),
    ('Florida Polytechnic', 'Applied', 'How cryptographic primitives are built into applications, key exchange, public key infrastructure'),
    ('FAMU', 'Broad, close to FAU\'s outline', 'Classical cryptography, stream and block ciphers, public-key systems, computer and network security issues'),
], head=('Institution', 'Emphasis', 'What its record names')) + '''
''' + lo(
    ['Explain the goals of cryptography (confidentiality, integrity, authentication, non-repudiation) and what an attacker is assumed to know.',
     'Describe and break simple classical ciphers.',
     'Explain how stream ciphers and block ciphers such as AES work, and why the mode of operation matters.',
     'Use modular arithmetic and basic number theory to explain public-key methods, including RSA and Diffie-Hellman.',
     'Explain what hash functions, message authentication codes and digital signatures provide.',
     'Compare symmetric and public-key cryptography and choose a suitable tool for a given situation.',
     'Explain how well-designed algorithms fail when they are badly implemented or their keys are badly managed.'],
    ['Write software that implements encryption techniques (UNF).',
     'Apply linear and differential cryptanalysis to a cipher (UF).',
     'Analyse primality testing, factoring and discrete logarithm problems (FAU).',
     'Explain secret sharing schemes and identification protocols (FAU).',
     'Explain elliptic curve cryptography (UF\'s state record).',
     'Describe the new post-quantum standards and why they are being adopted.'],
    ['Classical ciphers and their cryptanalysis.',
     'Entropy, randomness and the idea of security.',
     'Stream ciphers; block ciphers, DES and AES; modes of operation.',
     'Number theory for cryptography.',
     'Public-key cryptography: RSA, Diffie-Hellman, ElGamal.',
     'Hash functions, message authentication and digital signatures.',
     'Key management, certificates and protocols.'],
    ['Linear and differential cryptanalysis.',
     'Elliptic curves.',
     'Secret sharing and identification schemes.',
     'Coding theory (UNF).',
     'Case studies of failed implementations (UF).',
     'Post-quantum cryptography.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Texts in use: William Stallings, <em>Cryptography and Network Security: Principles and Practice</em> (Florida Polytechnic, 8th edition,
Spring 2026; an earlier edition in UF's record), with Wenliang Du, <em>Internet Security: A Hands-on Approach</em> (Florida Polytechnic);
Stinson, <em>Cryptography: Theory and Practice</em> (FAU).</li>
<li>Dan Boneh and Victor Shoup, ''' + a('https://toc.cryptobook.us/', '<em>A Graduate Course in Applied Cryptography</em>') + ''': a free book, harder
than this course but excellent for going further.</li>
<li>Menezes, van Oorschot and Vanstone, ''' + a('https://cacr.uwaterloo.ca/hac/', '<em>Handbook of Applied Cryptography</em>') + ''': every chapter free
to download. It predates AES, so use it for the mathematics.</li>
<li>''' + a('https://cryptopals.com/', 'The Cryptopals challenges') + ''': free programming exercises that show how real cryptography is broken.</li>
<li>Standards: ''' + a(N + 'fips/197/final', 'FIPS 197') + ''' (AES); ''' + a(N + 'fips/203/final', 'FIPS 203') + ''' and
''' + a(N + 'fips/204/final', 'FIPS 204') + ''' (post-quantum key encapsulation and signatures, August 2024).</li>
<li>''' + a('https://ocw.mit.edu/courses/6-875-cryptography-and-cryptanalysis-spring-2005/', 'MIT OpenCourseWare 6.875') + ''': graduate course materials
(Spring 2005) for students who want the theory.</li>
</ul>
<h2>Career Pathways</h2>
<p>Few jobs consist only of cryptography, and most of those expect graduate study. The course is more often used by people who build or defend
systems that depend on it.</p>
<ul>
''' + O_DEV + O_ENG + O_SEC + O_MATH + '''</ul>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + rows(L) + '''
<p>All five carry it at <strong>3 credits</strong>. FAU, and Florida Polytechnic's syllabus, list three lecture hours a week, which matches the
guide's 45, derived from ''' + CONV + '''</p>
<p>USF has also filed a CIS 4362, <em>Cryptography: Theory and Practice</em> (3 credits), in the statewide inventory, with post-quantum methods
and work in OpenSSL. We did not find it in USF's public course inventory or in our copy of the statewide list of active offerings, so it is not
counted above. USF students should ask the department.</p>
<h3>Prepare the mathematics</h3>
<p>The hard part for most students is proof and modular arithmetic, not programming. Discrete mathematics (''' + c('MAD2104') + ''' or COT 3100) is
the best preparation even where only data structures is listed. ⚠ FAU's linear algebra requirement is unusual: a computing student transferring
there may need to add MAS 2103 first.</p>
<h3>The same subject under other numbers</h3>
<ul>
<li>''' + c('CIS3362') + ''' Cryptography and Information Security (UCF, USF): junior level. UCF's Fall 2026 syllabus asks only for a first
programming course.</li>
<li>''' + c('MAD4472') + ''' Modern Cryptography (UCF, USF): the mathematics department's course.</li>
<li>''' + c('CIS5371') + ''' Cryptography: the graduate course at FAMU, FAU, FIU, Florida Polytechnic, FSU and UF. Taking CIS4362 first is useful
preparation; ask whether both count.</li>
<li>''' + c('CNT4406') + ''' Network Security and Cryptography: less mathematics, more protocols and configuration.</li>
</ul>
<p>State equivalency does not cross numbers. When transferring, send a topic list as well as the title.</p>
<h3>Older outlines, current practice</h3>
<p>Some state records still list DES and RC4. They are worth studying as history and as lessons in failure, but neither belongs in a new system.
NIST published its first post-quantum standards in August 2024 because a large quantum computer would break RSA and Diffie-Hellman; ask whether
your section covers them.</p>
<h2>AI Integration (Optional)</h2>
<p>AI assistants explain number theory patiently and can generate practice problems, but they make arithmetic slips in modular calculations and
write proofs that look right and are not. Work each step yourself. Generated cryptographic code is a particular risk: it may run correctly and
still reuse a nonce, choose a weak mode or generate predictable random numbers, and no ordinary test will show it. In real systems use a
well-reviewed library, never your own or an AI's implementation. Follow your instructor's policy on AI-assisted work.</p>'''
write('CIS4362', 'CIS4362: Introduction to Cryptology', h, 3, 45,
      'Varies. UF: COT 3100 or equivalent. FAU: MAS 2103 and MAD 2502, grade C in each. Florida Polytechnic: statistics (STA 2023 or STA 3032) and '
      'data structures (COP 3530, or COP 4415 with COP 4531). UNF: COP 3530. FAMU: COT 2104 (state record). All five carry it at 3 credits. '
      '⚠ Discrete mathematics is the best preparation everywhere, even where only data structures is listed; FAU also needs linear algebra. '
      'UCF and USF teach the subject as CIS 3362, which is a different number for transfer.',
      dict(summary='Five Florida public universities carry CIS4362, all at 3 credits. FAU and Florida Polytechnic list three lecture hours a week.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV, offerings=offs(L)))

# ---------------------------------------------------------------------------------------------------------------- CNT4406
L = [
    ('FAMU', FAMU, 'Network Security and Cryptography', 3, 'state record: COP 2532, a number no Florida public institution now carries; ask the department'),
    ('FSU', 'Florida State University', 'Network Security', 3, 'COP 4530 and discrete mathematics (MAD 2104 or MAD 3107 in the state record), or instructor consent'),
    ('IRSC', 'Indian River State College', 'Network Security and Cryptography', 3, 'CTS 1650 and ISM 3321; $20 lab fee (2026–27 catalogue)'),
    ('PBSC', 'Palm Beach State College', 'Network Security and Cryptography', 3,
     'ISM 4320 before or with it, and ISM 4220 with it, grade C or higher in each (2026–27 catalogue)'),
    ('UNF', UNF, 'Network Security and Management', 3, 'CNT 4504 (computer networks) in the state record'),
]
h = '''<h2>Course Description</h2>
<p><strong>CNT4406 Network Security and Cryptography</strong> is an upper-division course on protecting data as it crosses a network. It joins
two subjects: the cryptography that keeps traffic private and proves who sent it, and the protocols and defences that put cryptography to work,
such as TLS, SSH, IPsec, virtual private networks, firewalls and intrusion detection. The statewide title is <em>Security and
Cryptography</em>. <strong>Five Florida public institutions</strong> carry it, all at <strong>3 credits</strong>: FAMU, FSU, Indian River State,
Palm Beach State and UNF.</p>
<p>Indian River State's 2026–27 catalogue is the most current description: students <em>"learn symmetric and asymmetric encryption, public key
infrastructure, and the cryptographic foundations of protocols such as TLS, HTTPS, SSH, IPsec, and PGP. Topics include wireless security, VPN
configuration, email protection, and modern authentication frameworks including multi-factor authentication and federated identity."</em></p>
<h3>Three emphases on one number</h3>
''' + table([
    ('Applied cryptography (Indian River State, Palm Beach State)', 'Set up a public key infrastructure that issues certificates; secure web and remote access; build VPNs',
     'Bachelor\'s programmes in information technology at state colleges'),
    ('Attack and defence (FSU; FAMU is close)', 'Threats and network vulnerabilities, passive and active defence, forensic analysis of attacks, formal methods',
     'Computer science; data structures and discrete mathematics required at FSU'),
    ('Management (UNF)', 'VLANs, firewall and proxy filtering, network management protocols such as SNMP and their security',
     'Follows a computer networks course'),
], head=('Emphasis', 'What stands out', 'Setting')) + '''
''' + lo(
    ['Identify network vulnerabilities and the threats that use them.',
     'Explain how symmetric ciphers, public-key ciphers, hashes and digital signatures protect data, and the limits of each.',
     'Explain how a public key infrastructure issues, validates and revokes certificates.',
     'Explain how TLS, SSH and IPsec use cryptography to secure communication.',
     'Compare methods of authenticating users and systems.',
     'Explain what firewalls, intrusion detection and VPNs each protect against.',
     'Select suitable controls for a given network and justify the choice.'],
    ['Configure a certificate authority and issue certificates (Indian River State, Palm Beach State).',
     'Configure an IPsec or TLS virtual private network (Indian River State, Palm Beach State).',
     'Capture packets and trace a TCP connection (Palm Beach State).',
     'Configure VLANs and firewall filtering, and secure network management protocols (UNF).',
     'Apply formal methods to the analysis of a security protocol (FSU).',
     'Write programs that carry out or detect network attacks in a lab.'],
    ['Threats, vulnerabilities and security services in networks.',
     'Symmetric and public-key cryptography; hashing and message integrity.',
     'Digital signatures, certificates and public key infrastructure.',
     'Authentication protocols.',
     'Web security with TLS and HTTPS; remote access with SSH.',
     'IPsec and virtual private networks.',
     'Firewalls and intrusion detection.'],
    ['Wireless network security.',
     'Email security, including PGP.',
     'Multi-factor authentication and federated identity (Indian River State).',
     'VLANs, SNMP and NetFlow (UNF).',
     'Secret sharing, privacy and formal protocol analysis (FSU).',
     'Security of operating systems (Palm Beach State).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>The records we read name no required text for CNT4406. FSU's syllabus for the paired graduate course, CNT 5412, requires Wenliang Du,
<em>Internet Security: A Hands-on Approach</em>; William Stallings, <em>Cryptography and Network Security</em>, is widely used for this subject.
Buy what your instructor names.</li>
''' + SEED_LI + WIRESHARK + '''<li>''' + a('https://www.rfc-editor.org/rfc/rfc8446', 'RFC 8446') + ''': the specification of TLS 1.3.</li>
<li>''' + a(N + 'sp/800/77/r1/final', 'NIST SP 800-77 Rev. 1') + ''' (IPsec VPNs, June 2020) and ''' + a(N + 'sp/800/52/r2/final', 'SP 800-52 Rev. 2') + '''
(TLS, August 2019; NIST has announced that it will be revised).</li>
''' + CSF + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_ADMIN + O_SEC + O_ENG + '''</ul>
<p>Certificates, VPNs and TLS settings are daily work for network and security staff in hospitals, banks, government and defence contractors, all
large employers in Florida.</p>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + rows(L) + '''
<p>All five carry it at <strong>3 credits</strong>. FSU's record lists three contact hours a week, which matches the guide's 45, derived from
''' + CONV + '''</p>
<h3>⚠ The prerequisites are not alike</h3>
<p>FSU expects data structures and discrete mathematics; UNF expects a networks course; Indian River State and Palm Beach State expect earlier
information technology and security courses. ⚠ At Palm Beach State, ISM 4220 is a corequisite, so plan both courses for the same term. Whatever
your college requires, know IP addressing, ports and the TCP handshake before you begin.</p>
<h3>Older terms in the records</h3>
<p>Some state records still say "SSL". SSL has been replaced by TLS, and TLS 1.3 is the current version. One college's older outcomes also expand
WAP as "Wireless Application Protocol" where wireless network security is meant; the current standards for that are WPA2 and WPA3.</p>
<h3>Related courses</h3>
<ul>
<li>''' + c('CNT4403') + ''' Computing and Network Security (FAU, FGCU, FIU, Florida Polytechnic, UCF, USF, UWF): the nearest equivalent subject at
those universities, with less cryptography. FIU carried CNT 4406 until 2024, when it was withdrawn in a statewide numbering review.</li>
<li>''' + c('CIS4362') + ''' Introduction to Cryptology: the mathematics of the ciphers in more depth.</li>
<li>''' + c('CNT5412') + ''': the graduate network security course at FAMU and FSU. FSU has taught the two together; ask whether taking CNT4406
affects credit for the graduate course.</li>
<li>''' + c('CTS2314') + ''' Network Defense and Countermeasures: a lower-division state college course.</li>
</ul>
<p>No institution in the list above carries both CNT4403 and CNT4406, and state equivalency does not cross numbers. Send a syllabus when you
transfer.</p>
<h3>Stay inside the law</h3>
''' + LEGAL + '''
<p>This includes capturing other people's traffic: use lab networks and published capture files.</p>
''' + AI_SEC.replace('<p>AI tools', '<p>AI assistants can draft firewall rules, VPN settings and TLS configurations, but they often repeat outdated advice such as '
                     'old protocol versions and weak cipher suites. Check each setting against the current standard. AI tools', 1)
write('CNT4406', 'CNT4406: Network Security and Cryptography', h, 3, 45,
      'Varies. FSU: COP 4530 and discrete mathematics, or instructor consent. UNF: CNT 4504. Indian River State: CTS 1650 and ISM 3321. Palm Beach '
      'State: ISM 4320 before or with it, and ISM 4220 with it, grade C or higher in each. FAMU: ask the department (its state record names COP 2532, which no public institution now carries). All '
      'five carry it at 3 credits. Know IP addressing, ports and the TCP handshake before starting, whatever your college requires. ⚠ CNT 4403, '
      'taught at seven other universities, is a similar course under a different number.',
      dict(summary='Five Florida public institutions carry CNT4406, all at 3 credits. FSU lists three contact hours a week.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV, offerings=offs(L)))

# ---------------------------------------------------------------------------------------------------------------- CIS3361
L = [
    ('FLPOLY', FLP, 'Fundamentals of Computer Security', 3, 'COP 3337 (object-oriented programming) in the state record. ⚠ A technical computer security course'),
    ('FSWSC', FSW, 'Information Technology Security Management', 3, 'CIS 3360, minimum grade C'),
    ('MDC', MDC, 'Information Security Management', 4, 'CIS 3360'),
    ('PESC', 'Pensacola State College', 'Security Testing and Auditing', 3,
     'CTS 2120C and admission to the BAS in Cybersecurity, in the state record. ⚠ A penetration testing course'),
]
h = '''<h2>Course Description</h2>
<p><strong>CIS3361 Information Security Management</strong> is, by its statewide title (<em>Information Technology Security Management</em>), an
upper-division course on running an organisation's security: setting strategy, writing policy, managing risk, building a security programme, and
planning for incidents and disasters. It is about decisions, documents and people more than tools. <strong>Four Florida public
institutions</strong> carry the number. It is <strong>4 credits at Miami Dade and 3 credits at Florida SouthWestern, Florida Polytechnic and
Pensacola State</strong>.</p>
<h3>⚠ Three different courses share this number</h3>
''' + table([
    ('Miami Dade, Florida SouthWestern', '<strong>Security management</strong>, the statewide subject', 'Governance, policy, risk, security programme, continuity planning; follows CIS 3360'),
    ('Florida Polytechnic', '<strong>Computer security fundamentals</strong>', 'Access control, authentication, operating system and database security, malicious code; follows object-oriented programming'),
    ('Pensacola State', '<strong>Penetration testing</strong>', 'Information gathering, scanning, enumeration, exploitation and reporting; its record cites the CPTE certification exam'),
], head=('Institution', 'What it teaches', 'How to recognise it')) + '''
<p><strong>This guide describes the management course.</strong> At Florida Polytechnic, the guides to ''' + c('CIS3360') + ''' and
''' + c('CIS4360') + ''' are closer to what is taught; at Pensacola State, the guide to ''' + c('CIS4204') + ''' is. An evaluator who matches on the number
alone cannot tell the three apart, so send the syllabus when you transfer.</p>
<p>Miami Dade says the course <em>"covers how to manage, design, oversee and assess an organization's information security. The student will learn
how to develop an information security strategy, how to write information security policies, and how to manage information risk. Other topics
include security program development and management, business continuity planning and disaster recovery planning."</em> Florida SouthWestern adds
access control models and has students prepare a strategy and supporting documents for a system.</p>
''' + lo(
    ['Explain information security governance and align a security strategy with an organisation\'s goals.',
     'Write information security policy, and distinguish policy from standards, procedures and guidelines.',
     'Carry out a structured risk assessment and choose to accept, avoid, transfer or mitigate each risk.',
     'Plan a security programme, including awareness training, roles and responsibilities, and resources.',
     'Explain business impact analysis, business continuity planning and disaster recovery planning.',
     'Plan for the detection of, response to and recovery from security incidents.',
     'Identify laws, regulations and ethical duties that affect information security management.'],
    ['Build a business case for security spending and gain senior management support (Miami Dade).',
     'Define metrics that show whether a security programme works (Miami Dade).',
     'Write security requirements into contracts with vendors and partners (Miami Dade).',
     'Compare security management models and access control models (Florida SouthWestern).',
     '<strong>Florida Polytechnic\'s course:</strong> explain access control, authentication, and attacks and defences in operating systems and databases.',
     '<strong>Pensacola State\'s course:</strong> plan, perform and document a penetration test.'],
    ['Governance and strategic planning for security.',
     'Law, compliance and ethics.',
     'Security policy, standards and procedures.',
     'Risk management: assessing and treating risk.',
     'Developing and managing the security programme.',
     'Incident response, disaster recovery and business continuity.'],
    ['Security management models and practices.',
     'Metrics, audit and programme assessment.',
     'Third-party and contract security.',
     'Security in system development and acquisition.',
     '<strong>Florida Polytechnic:</strong> malicious code, security kernels, vulnerability detection.',
     '<strong>Pensacola State:</strong> scanning, enumeration, exploitation, wireless and web attacks, reporting.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Neither management carrier's record names a text. Whitman and Mattord, <em>Management of Information Security</em>, covers this subject and its
chapters resemble Florida SouthWestern's topic list. Pensacola State's record lists a Mile2 CPTE book. Buy what your instructor names.</li>
''' + CSF + '''<li>''' + a(N + 'sp/800/100/final', 'NIST SP 800-100') + ''', <em>Information Security Handbook: A Guide for Managers</em> (October 2006): dated in
detail, still a clear outline of a security programme.</li>
<li>''' + a(N + 'sp/800/30/r1/final', 'NIST SP 800-30 Rev. 1') + ''' (risk assessments, September 2012) and ''' + a(N + 'sp/800/34/r1/upd1/final', 'SP 800-34 Rev. 1') + '''
(contingency planning, 2010).</li>
<li>''' + a(N + 'sp/800/53/r5/upd1/final', 'NIST SP 800-53 Rev. 5') + ''': the catalogue of security and privacy controls used across federal systems.</li>
''' + IR + '''</ul>
<h2>Career Pathways</h2>
<p>Management posts follow years of experience. The first jobs this course supports are analyst roles in risk, compliance, policy and audit.</p>
<ul>
''' + O_SEC + O_MGR + NICE + '''</ul>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + rows(L) + '''
<p>No carrier publishes a term total of contact hours; the guide's 45 are derived from ''' + CONV + ''' Miami Dade's 4 credits would be 60 by the
same rule.</p>
<h3>Florida law you will meet</h3>
<ul>
<li>''' + a(S501, 'Section 501.171, Florida Statutes') + ''': businesses and government bodies that hold personal information must report a breach. A breach
affecting 500 or more people in Florida goes to the Department of Legal Affairs within 30 days.</li>
<li>''' + a(S282, 'Section 282.318, Florida Statutes') + ''': the cybersecurity duties of state agencies, a useful model of a security programme set out in
law.</li>
</ul>
<h3>Certification</h3>
<p>Miami Dade's competencies follow the same areas as ISACA's ''' + a(CISM, 'Certified Information Security Manager (CISM)') + ''': governance, risk
management, the security programme and incident management. CISM and ''' + a(CISSP, 'CISSP') + ''' are credentials for experienced professionals, and
CISSP asks for five years of work, so treat the course as a foundation and not as exam eligibility.</p>
<h3>The same subject under other numbers</h3>
<ul>
<li>''' + c('CNT3406') + ''' Information Security Management (Eastern Florida, Seminole State).</li>
<li>''' + c('ISM4323') + ''' (ten institutions, among them FAU, FGCU, FIU and USF): security management and policy in business and information systems
programmes.</li>
<li>''' + c('CTS2318') + ''' Information Security Risk Management: a lower-division course on one part of the subject.</li>
<li>CIS 3361C <em>Information Assurance and Security</em> (Broward): a separate, integrated lecture and laboratory listing.</li>
</ul>
<p>State equivalency does not cross numbers; ask the receiving department which one it accepts.</p>
<h2>AI Integration (Optional)</h2>
<p>AI assistants draft policies, risk registers and awareness messages quickly, and the results usually sound authoritative. They are also generic:
a policy that does not match how the organisation works will not be followed, and invented legal requirements are common. Use a draft as a starting
point, check every legal or standards reference at its source, and have the people affected review it. Deciding which risks to accept is a human
responsibility. AI use is itself a subject for policy now, so expect to write rules for it. Never paste confidential documents into a public AI
tool, and follow your instructor's policy on AI-assisted work.</p>'''
write('CIS3361', 'CIS3361: Information Security Management', h, 3, 45,
      'Miami Dade and Florida SouthWestern (security management): CIS 3360, with a grade of C at Florida SouthWestern. Florida Polytechnic: COP 3337. '
      'Pensacola State: CTS 2120C and admission to the BAS in Cybersecurity. ⚠ Three different courses share this number: security management '
      '(Miami Dade, Florida SouthWestern), computer security fundamentals (Florida Polytechnic) and penetration testing (Pensacola State). '
      'Send the syllabus, not just the number, when you transfer. ⚠ 4 credits at Miami Dade, 3 elsewhere.',
      dict(summary='Four Florida public institutions carry CIS3361: Miami Dade at 4 credits, the other three at 3. The number carries three '
                   'different courses. None publishes contact hours.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV, offerings=offs(L)))
