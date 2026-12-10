# -*- coding: utf-8 -*-
"""Batch 293, group B: write drafts/CTS1170, CTS2123, CTS2126C _guide.json.   python scratchpad/b293/g_sec2.py   (from Tools/)"""
import json

LI = '<li class="list-group-item">%s</li>'


def lg(items):
    return '<ul class="list-group list-group-flush">\n' + '\n'.join(LI % i for i in items) + '\n</ul>'


SECPLUS = '<a href="https://www.comptia.org/en-us/certifications/security/">CompTIA Security+</a>'
MESSER = '<a href="https://www.professormesser.com/">Professor Messer</a>'
CSF = '<a href="https://www.nist.gov/cyberframework">NIST Cybersecurity Framework (CSF 2.0)</a>'
NICE = '<a href="https://niccs.cisa.gov/tools/nice-framework">NICE Workforce Framework for Cybersecurity</a> (CISA)'
ONET_ISA = '<a href="https://www.onetonline.org/link/summary/15-1212.00">15-1212.00 Information Security Analysts</a>'
ONET_SYS = '<a href="https://www.onetonline.org/link/summary/15-1244.00">15-1244.00 Network and Computer Systems Administrators</a>'
ONET_PEN = '<a href="https://www.onetonline.org/link/summary/15-1299.04">15-1299.04 Penetration Testers</a>'

# ---------------------------------------------------------------- CTS1170
CTS1170 = '\n'.join([
    '<h2>Course Description</h2>',
    '<p><strong>CTS1170 Foundations of Information Security</strong> is a 3-credit introductory course in information security. Two '
    'Florida public colleges carry it, <strong>Florida Gateway College</strong> (under the statewide title) and <strong>Tallahassee '
    'State College</strong> (as <em>Cybersecurity Fundamentals</em>), both at 3 credits. It is a first course: neither college lists a '
    'prerequisite, and at Florida Gateway it is in the first semester of the Cybersecurity A.S.</p>',
    '<p>Florida Gateway\'s description (2026-27 catalogue): <em>"This course teaches the basic concepts and principles of information '
    'security, and the fundamental approaches to secure computers and networks. Its main topics include security basics, security '
    'management and risk assessment, software security, operating systems security, database security, cryptography algorithms and '
    'protocols, network authentication and secure network applications, malicious malware, network threats and defenses, web security, '
    'mobile security, legal and ethical issues, and privacy."</em></p>',
    '<p>Tallahassee State\'s description (2025-26 catalogue): <em>"This course provides a foundation of knowledge in the information '
    'technology security field. Students will learn general network security concepts; compliance and operational security; threats and '
    'vulnerabilities; application, data, and host security; access control and identity management; cryptography. Hands on training '
    'benefits the novice as well as the experienced network professional."</em> It lists 3 contact hours.</p>',
    '<p>The two read as the same subject at different angles: Florida Gateway\'s is broader (software, operating-system, database, web '
    'and mobile security, law, ethics and privacy); Tallahassee State\'s is organised around network and IT operations and includes hands-on '
    'training.</p>',
    '<h2>Learning Outcomes</h2>',
    '<h3>Required Outcomes</h3>',
    lg(['Explain the basic concepts and principles of information security.',
        'Describe common threats and vulnerabilities, including malicious software and network threats, and the defences against them.',
        'Explain the role of cryptography and of authentication in securing systems and networks.',
        'Describe access control and identity management.',
        'Describe how security is managed in an organisation, including risk assessment and compliance.']),
    '<h3>Optional Outcomes</h3>',
    lg(['Florida Gateway: explain security issues in software, operating systems, databases, the web and mobile devices.',
        'Florida Gateway: discuss the legal and ethical issues of information security and privacy.',
        'Tallahassee State: apply security concepts in hands-on exercises on application, data and host security.']),
    '<h2>Major Topics</h2>',
    '<h3>Required Topics</h3>',
    lg(['Security basics: confidentiality, integrity and availability.',
        'Threats, vulnerabilities and malware.',
        'Cryptography and network authentication.',
        'Access control and identity management.',
        'Security management, risk assessment and compliance.',
        'Network security concepts and defences.']),
    '<h3>Optional Topics</h3>',
    lg(['Software, operating-system and database security (Florida Gateway).',
        'Web and mobile security (Florida Gateway).',
        'Legal and ethical issues and privacy (Florida Gateway).',
        'Operational security; application, data and host security (Tallahassee State).']),
    '<h2>Resources &amp; Tools</h2>',
    '<ul>',
    '<li><a href="https://csrc.nist.gov/pubs/sp/800/12/r1/final">NIST SP 800-12 Rev. 1, <em>An Introduction to Information Security</em></a>: '
    'a free federal primer on the elements, roles and controls of information security.</li>',
    '<li>' + CSF + ': the federal framework for managing cybersecurity risk, useful for the security-management and risk topics.</li>',
    '<li>' + MESSER + ': free video courses for CompTIA exams, including Security+, which covers much of this course\'s ground.</li>',
    '</ul>',
    '<h2>Career Pathways</h2>',
    '<ul>',
    '<li>A first course toward security work (O*NET ' + ONET_ISA + ') and IT support and administration roles (O*NET ' + ONET_SYS + ').</li>',
    '<li>' + NICE + ': describes cybersecurity work roles and the knowledge and skills each needs.</li>',
    '</ul>',
    '<h2>Where to Learn More</h2>',
    '<ul>',
    '<li>Florida Gateway: the <a href="https://catalog.fgc.edu/mime/media/view/27/2938/2026-2027+Final+Published.pdf">2026-27 printed '
    'catalogue</a> (course description and programmes) and its <a href="https://fgc.edu/academics/documents/Cybersecurity%20AS%20Degree%20Path.pdf">'
    'Cybersecurity A.S. degree path</a> (2024-25), which places CTS 1170 in the first semester.</li>',
    '<li>Tallahassee State: <a href="https://catalog.tsc.fl.edu/preview_course_nopop.php?catoid=23&amp;coid=27205">catalogue entry for '
    'CTS1170 Cybersecurity Fundamentals</a> (2025-26).</li>',
    '<li>Other Florida introductions to the subject: <a href="/courses/CTS1120">CTS1120</a> and <a href="/courses/CTS1120C">CTS1120C</a> '
    '(statewide <em>Security+</em>, at ten colleges and universities between them), <a href="/courses/CNT1401">CNT1401 Principles of '
    'Information Security</a> (Hillsborough, Pasco-Hernando, Seminole State). The Florida Gateway courses it leads to: '
    '<a href="/courses/CNT2414">CNT2414 Computer &amp; Network Security</a>, <a href="/courses/CIS2774">CIS2774 Cyber Warfare</a> and '
    '<a href="/courses/CTS2318">CTS2318 Information Security Risk Management</a>.</li>',
    '</ul>',
    '<h2>Special Information</h2>',
    '<h3>Offering Notes</h3>',
    '<table class="table table-sm">',
    '<thead><tr><th>Institution</th><th>Its title</th><th>Credits</th><th>Contact hours</th></tr></thead>',
    '<tbody>',
    '<tr><td>Florida Gateway College (state record from Sept. 2023)</td><td>Foundations of Information Security</td><td>3</td><td>not published</td></tr>',
    '<tr><td>Tallahassee State College (state record from July 2024)</td><td>Cybersecurity Fundamentals</td><td>3</td><td>3 a week</td></tr>',
    '</tbody></table>',
    '<p>Both colleges carry it at 3 credits. The guide\'s 45 hours is Tallahassee State\'s 3 contact hours a week over a 15-week term, the '
    'usual figure for a 3-credit lecture course.</p>',
    '<p>At Florida Gateway the course meets the Associate in Arts transfer requirement (AATR) and is the prerequisite for CNT 2414, '
    'CIS 2774 and CTS 2318. It appears in the Cybersecurity A.S., the Computer Programming and Analysis A.S. and the Computer Office Specialist '
    'with Programming certificate. All core courses of Florida Gateway\'s Cybersecurity A.S. need a grade of C or better.</p>',
    '<h3>Transfer</h3>',
    '<p>The number is shared, so the course should be accepted between the two colleges as the same course. Elsewhere the introductory '
    'security course usually carries another number (CTS1120, CTS1120C, CNT1401): ask the receiving college how CTS1170 counts toward its '
    'programme.</p>',
    '<h2>AI Integration (Optional)</h2>',
    '<p>AI assistants explain security terms well and are useful for drilling vocabulary, but they also state wrong port numbers, '
    'outdated standards and invented acronyms with confidence: check what they say against the textbook or a primary source such as NIST. '
    'Follow your instructor\'s policy on AI-assisted work.</p>',
])

# ---------------------------------------------------------------- CTS2123
CTS2123 = '\n'.join([
    '<h2>Course Description</h2>',
    '<div class="alert alert-warning"><strong>Two readings of one number.</strong> The statewide title of CTS2123 is <em>Security+ '
    'Preparation</em>. Pasco-Hernando State College teaches it under that subject as <em>Network Security and Intrusion Detection</em>; '
    'Tallahassee State College titles it <em>Network Defense and Countermeasures</em> and publishes no description that could be found. '
    'This guide follows Pasco-Hernando\'s description and marks what a network-defence course commonly covers. Check Tallahassee State\'s '
    'syllabus before relying on it for that college.</div>',
    '<p><strong>CTS2123</strong> is a 3-credit course at two Florida colleges. Pasco-Hernando\'s description (2026-27 catalogue): <em>"In '
    'the course, students will learn what constitutes a threat, types of attacks, and the vulnerabilities associated. The course will '
    'allow students to utilize technologies and tools, providing hands-on experience concerning firewalls, network intrusion, and systems '
    'information and event management. The course offers architecture concepts, implementation of secure system design, and Identity and '
    'Access Management concepts and controls. The course will dive into risk management, addressing policies, procedures, processes, and '
    'concepts. Cryptography concepts, characteristics, and implementation will be covered. The course will prepare students to take the '
    'CompTIA Security+ exam."</em> Prerequisites at Pasco-Hernando: CNT 1401 and CNT 1000.</p>',
    '<p>Tallahassee State\'s title, <em>Network Defense and Countermeasures</em>, is the statewide title of a different number, '
    '<a href="/courses/CTS2314">CTS2314</a> (and <a href="/courses/CTS1314">CTS1314</a>). A course of that name commonly covers designing and '
    'defending a network against attack: firewalls, intrusion detection, VPNs and incident response. It overlaps Security+ preparation '
    'heavily, but is not necessarily aimed at the exam.</p>',
    '<h2>Learning Outcomes</h2>',
    '<h3>Required Outcomes</h3>',
    lg(['Explain what constitutes a threat, the types of attacks and the vulnerabilities they exploit.',
        'Use firewalls, intrusion-detection tools and security information and event management (SIEM) to protect and monitor a network.',
        'Describe secure architecture and secure system design.',
        'Apply identity and access management concepts and controls.',
        'Explain cryptography concepts and their implementation.',
        'Describe risk management through policies, procedures and processes.']),
    '<h3>Optional Outcomes</h3>',
    lg(['Pasco-Hernando: prepare for the CompTIA Security+ certification exam.',
        'Commonly covered in a network-defence course: plan and harden a network so that it can sustain an attack, document events and limit the damage.',
        'Commonly covered: respond to a detected intrusion and record what happened.']),
    '<h2>Major Topics</h2>',
    '<h3>Required Topics</h3>',
    lg(['Threats, attacks and vulnerabilities.',
        'Firewalls and network intrusion detection.',
        'Security information and event management (SIEM).',
        'Security architecture and secure system design.',
        'Identity and access management.',
        'Risk management: policies, procedures and processes.',
        'Cryptography.']),
    '<h3>Optional Topics</h3>',
    lg(['The CompTIA Security+ exam objectives (Pasco-Hernando).',
        'Commonly covered: VPNs and network segmentation.',
        'Commonly covered: incident response.',
        'Commonly covered: open-source intrusion detection such as Snort.']),
    '<h2>Resources &amp; Tools</h2>',
    '<ul>',
    '<li>' + SECPLUS + ': the exam Pasco-Hernando\'s version prepares for, with its current exam objectives.</li>',
    '<li>' + MESSER + ': free Security+ video courses.</li>',
    '<li><a href="https://www.snort.org/">Snort</a>: open-source network intrusion detection and prevention, widely used to teach IDS rules.</li>',
    '<li><a href="https://docs.securityonion.net/">Security Onion documentation</a>: a free platform for network security monitoring and log management.</li>',
    '<li><a href="https://csrc.nist.gov/pubs/sp/800/61/r3/final">NIST SP 800-61 Rev. 3</a>: incident response recommendations.</li>',
    '</ul>',
    '<h2>Career Pathways</h2>',
    '<ul>',
    '<li>Security analysis and monitoring (O*NET ' + ONET_ISA + ').</li>',
    '<li>Network and systems administration with security duties (O*NET ' + ONET_SYS + ').</li>',
    '<li>' + NICE + ': describes cybersecurity work roles and the knowledge and skills each needs.</li>',
    '</ul>',
    '<h2>Where to Learn More</h2>',
    '<ul>',
    '<li>Pasco-Hernando: <a href="https://phsc.smartcatalogiq.com/en/2026-2027/catalog-and-student-handbook/courses/cts-computer-technology-and-skills/2000/cts-2123">'
    'catalogue entry for CTS 2123</a> (the description and prerequisites above).</li>',
    '<li>Security+ preparation under other Florida numbers: <a href="/courses/CTS1120">CTS1120</a>, <a href="/courses/CTS1120C">CTS1120C</a> '
    'and <a href="/courses/CTS2120C">CTS2120C</a>. Network defence and countermeasures: <a href="/courses/CTS2314">CTS2314</a>, '
    '<a href="/courses/CTS2314C">CTS2314C</a>, <a href="/courses/CTS1314">CTS1314</a>. Pasco-Hernando\'s prerequisites: '
    '<a href="/courses/CNT1401">CNT1401</a> and <a href="/courses/CNT1000">CNT1000</a>.</li>',
    '<li>A similar course outside Florida, not an equivalent for transfer: Grayson College (Texas) '
    '<a href="https://catalog.grayson.edu/2026-2027/courses/itsy/itsy-2345.php">ITSY 2345 Network Defense and Countermeasures</a>, which '
    'builds a network that must sustain an attack, document events and mitigate the effects.</li>',
    '</ul>',
    '<h2>Special Information</h2>',
    '<h3>Offering Notes</h3>',
    '<table class="table table-sm">',
    '<thead><tr><th>Institution</th><th>Its title</th><th>Credits</th><th>Contact hours</th></tr></thead>',
    '<tbody>',
    '<tr><td>Pasco-Hernando State College (state record from Oct. 2023)</td><td>Network Security and Intrusion Detection</td><td>3</td><td>not published</td></tr>',
    '<tr><td>Tallahassee State College (state record from May 2019)</td><td>Network Defense and Countermeasures</td><td>3</td><td>not published</td></tr>',
    '</tbody></table>',
    '<p>Both carry it at 3 credits. The guide\'s 45 hours is Florida\'s usual 15 contact hours per credit for a lecture course; neither '
    'college\'s published page gives a figure.</p>',
    '<h3>Transfer</h3>',
    '<p>The shared number should carry the course between the two colleges, but the content may differ: a student moving between them '
    'should compare syllabi. A student who has passed Security+ preparation under CTS1120, CTS1120C or CTS2120C should not expect to take '
    'CTS2123 for the same material without asking first.</p>',
    '<h2>AI Integration (Optional)</h2>',
    '<p>AI tools can draft firewall rules, IDS signatures and log queries quickly, and can get them subtly wrong: an over-broad rule '
    'opens a hole, an over-narrow signature misses the attack. Test everything in a lab before trusting it, use AI only on systems you are '
    'authorised to work on, and follow your instructor\'s policy on AI-assisted work.</p>',
])

# ---------------------------------------------------------------- CTS2126C
CTS2126C = '\n'.join([
    '<h2>Course Description</h2>',
    '<div class="alert alert-warning"><strong>Two different courses on one number.</strong> The statewide title of CTS2126C is '
    '<em>Cybersecurity Analyst (CySA+)</em>, and Polk State College teaches that course. <strong>Broward College titles it '
    '<em>PenTest+</em></strong> and teaches penetration testing for a different CompTIA certification. The two share a subject area, not a '
    'syllabus or an exam. This guide covers each, labelled. Check which one your college teaches.</div>',
    '<h3>Polk State College: Cybersecurity Analyst (CySA+), 3 credits</h3>',
    '<p>3 hours of lecture and 1 hour of laboratory a week. Polk State\'s description: <em>"This course includes information and skillsets '
    'necessary for response to cybersecurity threats and attacks, including application of environmental reconnaissance techniques such as '
    'OS fingerprinting, e-mail harvesting, and social media profiling using various tools (e.g., Nmap, netstat, and Syslog). Training enables '
    'the participant to analyze the results of network reconnaissance, recommend or implement countermeasures, and secure a corporate '
    'environment by scanning for vulnerabilities. Additionally, the course covers how to respond to cyber incidents with a forensics '
    'toolkit, maintain the chain of custody, and analyze the severity of an incident."</em> Prerequisite: CTS 1120C (2024-25 catalogue; '
    'earlier catalogues named CTS 2376C). Polk State marks it <em>AA Elective: No</em>.</p>',
    '<h3>Broward College: PenTest+, 4 credits</h3>',
    '<p>64 contact hours, 32 lecture and 32 laboratory, with a $100 laboratory fee. Broward\'s description: <em>"This course will help the '
    'students learn concepts and techniques of penetration testing like planning and scoping a penetration testing assessment, exploiting '
    'wired and wireless networks, exploiting application-based vulnerabilities, performing exploitation techniques, understanding how to '
    'finalize a penetration test, and more. This course will help to prepare to pass the CompTIA PenTest+ certification exam."</em> '
    'Prerequisites: CTS 1134C and CTS 2120C, each with a grade of C or better. It is one of the courses of Broward\'s 30-credit Cybersecurity '
    'technical certificate.</p>',
    '<h2>Learning Outcomes</h2>',
    '<h3>Required Outcomes</h3>',
    '<p>What both versions share: the reconnaissance and vulnerability work that sits between attack and defence.</p>',
    lg(['Gather information about a target network with reconnaissance tools and techniques.',
        'Identify vulnerabilities in networks and applications.',
        'Recommend countermeasures for what was found.',
        'Work within the legal and professional limits of authorised security testing.']),
    '<h3>Optional Outcomes</h3>',
    lg(['Polk State (CySA+): analyse the results of network reconnaissance and secure a corporate environment by scanning for vulnerabilities.',
        'Polk State (CySA+): respond to a cyber incident with a forensics toolkit, maintain the chain of custody and analyse the incident\'s severity.',
        'Polk State (CySA+): prepare for the CompTIA CySA+ exam.',
        'Broward (PenTest+): plan and scope a penetration test.',
        'Broward (PenTest+): exploit wired and wireless networks and application-based vulnerabilities.',
        'Broward (PenTest+): finalise a penetration test and report its findings; prepare for the CompTIA PenTest+ exam.']),
    '<h2>Major Topics</h2>',
    '<h3>Required Topics</h3>',
    lg(['Environmental and network reconnaissance (for example Nmap).',
        'Vulnerability identification and scanning.',
        'Countermeasures and remediation.',
        'Rules of engagement, authorisation and ethics.']),
    '<h3>Optional Topics</h3>',
    lg(['CySA+ (Polk State): log analysis (Syslog, netstat), security monitoring, incident response, digital forensics and chain of custody.',
        'PenTest+ (Broward): planning and scoping, exploitation of networks, wireless and applications, post-exploitation, reporting.']),
    '<h2>Resources &amp; Tools</h2>',
    '<ul>',
    '<li><a href="https://www.comptia.org/en-us/certifications/cybersecurity-analyst/">CompTIA CySA+</a>: Polk State\'s exam. CompTIA now '
    'offers CySA+ V4; the English V3 exam retires on 22 December 2026.</li>',
    '<li><a href="https://www.comptia.org/en-us/certifications/pentest/">CompTIA PenTest+</a>: Broward\'s exam, version V3 (PT0-003), '
    'launched December 2024. CompTIA recommends 3–4 years in a penetration-tester role with Network+ and Security+ knowledge.</li>',
    '<li><a href="https://attack.mitre.org/">MITRE ATT&amp;CK</a>: the public knowledge base of adversary tactics and techniques, used by '
    'both analysts and testers.</li>',
    '<li><a href="https://csrc.nist.gov/pubs/sp/800/115/final">NIST SP 800-115</a>: the federal technical guide to information security testing and assessment.</li>',
    '<li><a href="https://owasp.org/www-project-top-ten/">OWASP Top 10</a>: the reference list of critical web application security risks.</li>',
    '<li><a href="https://www.kali.org/docs/">Kali Linux documentation</a>: the testing distribution most penetration-testing labs use.</li>',
    '</ul>',
    '<h2>Career Pathways</h2>',
    '<ul>',
    '<li>CySA+: security operations and analysis (O*NET ' + ONET_ISA + ').</li>',
    '<li>PenTest+: penetration testing (O*NET ' + ONET_PEN + '; O*NET reports its employment and wages within the larger "all other" '
    'computer occupations group, so they are not figures for testers alone).</li>',
    '<li>' + NICE + ': describes cybersecurity work roles and the knowledge and skills each needs.</li>',
    '</ul>',
    '<h2>Where to Learn More</h2>',
    '<ul>',
    '<li>Polk State: <a href="https://catalog.polk.edu/preview_course_nopop.php?catoid=51&amp;coid=82080">catalogue entry for CTS2126C</a> '
    '(Basic Course Information 2024-25).</li>',
    '<li>Broward: <a href="https://catalog.broward.edu/course-descriptions/cts/">CTS course descriptions</a> and the '
    '<a href="https://catalog.broward.edu/technical-certificates/cybersecurity/">Cybersecurity technical certificate</a>.</li>',
    '<li>The same subjects under other Florida numbers. CySA+: <a href="/courses/CIS2350">CIS2350 Cybersecurity Analysis</a> (Daytona State, '
    'Florida Gateway, Miami Dade) and <a href="/courses/CIS3122C">CIS3122C Cybersecurity Analyst</a> (Pensacola State). Penetration testing: '
    '<a href="/courses/CIS2222C">CIS2222C</a> (Pensacola State; Tallahassee State as <em>PenTest+</em>, with the same description Broward uses), '
    '<a href="/courses/CIS2222">CIS2222</a>, and the upper-division <a href="/courses/CIS4200">CIS4200</a>. Broward\'s prerequisites: '
    '<a href="/courses/CTS1134C">CTS1134C</a> and <a href="/courses/CTS2120C">CTS2120C</a>; Polk State\'s: <a href="/courses/CTS1120C">CTS1120C</a>.</li>',
    '<li>Legal places to practise: <a href="https://overthewire.org/wargames/">OverTheWire wargames</a>.</li>',
    '</ul>',
    '<h2>Special Information</h2>',
    '<h3>Offering Notes</h3>',
    '<table class="table table-sm">',
    '<thead><tr><th>Institution</th><th>Its title</th><th>Credits</th><th>Contact hours</th></tr></thead>',
    '<tbody>',
    '<tr><td>Broward College (state record from Aug. 2024)</td><td>PenTest+</td><td>4</td><td>64 (32 lecture, 32 lab)</td></tr>',
    '<tr><td>Polk State College (state record from Aug. 2024)</td><td>Cybersecurity Analyst (CySA+)</td><td>3</td><td>3 lecture + 1 lab a week</td></tr>',
    '</tbody></table>',
    '<p>The two carriers differ in credits as well as subject: Broward 4 credits and 64 published hours, Polk State 3 credits. The guide\'s '
    '3 credits and 60 hours are Polk State\'s, the version that matches the statewide title: 4 weekly hours over a 15-week term.</p>',
    '<h3>Transfer</h3>',
    '<p>⚠ The shared number does not mean shared content. A Broward student who took CTS2126C has studied penetration testing, not '
    'cybersecurity analysis, and the reverse holds for Polk State. Before transferring, show the receiving department the syllabus; a '
    'student aiming at CySA+ who took Broward\'s course will still need the analyst material.</p>',
    '<h2>AI Integration (Optional)</h2>',
    '<p>AI now helps attackers and defenders alike: it summarises logs, drafts detection rules, writes exploit code and automates '
    'reconnaissance. Testing a system without written authorisation is a crime under the federal Computer Fraud and Abuse Act and Chapter 815, '
    'Florida Statutes, whether or not AI wrote the commands. Use AI tools only in the lab environments your course provides, and follow '
    'your instructor\'s policy on AI-assisted work.</p>',
])


def off(inst, name, title, cr, hrs=None, note=''):
    return dict(institution=inst, institution_name=name, title=title, credits=cr, contact_hours=hrs, note=note)


G = {
    'CTS1170': dict(
        title='Foundations of Information Security', html=CTS1170, credits=3, contact_hours=45,
        prerequisites=('None listed at Florida Gateway (2026-27 catalogue) or Tallahassee State (2025-26). Both carry it at 3 credits; '
                       'Tallahassee State titles it Cybersecurity Fundamentals. At Florida Gateway it is the prerequisite for CNT 2414, '
                       'CIS 2774 and CTS 2318, and Cybersecurity A.S. core courses need a C or better.'),
        notes=dict(summary='Two state colleges, both 3 credits. Tallahassee State publishes 3 contact hours; Florida Gateway publishes none.',
                   hours_source='mixed', derived_contact_hours=45,
                   derivation="Tallahassee State's 3 weekly contact hours over a 15-week term.",
                   offerings=[off('FGC', 'Florida Gateway College', 'Foundations of Information Security', 3, None,
                                  'AATR. First semester of the Cybersecurity A.S.; prerequisite for CNT 2414, CIS 2774, CTS 2318.'),
                              off('TSC', 'Tallahassee State College', 'Cybersecurity Fundamentals', 3, None,
                                  'Catalogue: Contact: 3 hours. No prerequisite listed.')])),
    'CTS2123': dict(
        title='Security+ Preparation / Network Security and Intrusion Detection', html=CTS2123, credits=3, contact_hours=45,
        prerequisites=('Pasco-Hernando: CNT 1401 and CNT 1000 (2026-27 catalogue). Tallahassee State: none found. Both 3 credits. '
                       'Pasco-Hernando\'s version prepares for CompTIA Security+; Tallahassee State titles it Network Defense and '
                       'Countermeasures and publishes no description that could be found.'),
        notes=dict(summary='Two state colleges, both 3 credits; neither publishes contact hours.',
                   hours_source='derived', derived_contact_hours=45,
                   derivation="Florida's convention of 15 contact hours per credit for a lecture course.",
                   offerings=[off('PHSC', 'Pasco-Hernando State College', 'Network Security and Intrusion Detection', 3, None,
                                  'Prepares for CompTIA Security+. Prerequisites CNT 1401 and CNT 1000.'),
                              off('TSC', 'Tallahassee State College', 'Network Defense and Countermeasures', 3, None,
                                  'No description found; the title is the statewide title of CTS2314.')])),
    'CTS2126C': dict(
        title='Cybersecurity Analyst (CySA+) / PenTest+', html=CTS2126C, credits=3, contact_hours=60,
        prerequisites=('Polk State (CySA+, 3 credits, 3 lecture + 1 lab hours a week): CTS 1120C (2024-25 catalogue; earlier CTS 2376C); '
                       'not an AA elective. Broward (PenTest+, 4 credits, 64 hours, $100 lab fee): CTS 1134C and CTS 2120C, minimum grade C '
                       'each. The two colleges teach different subjects for different CompTIA exams under this one number.'),
        notes=dict(summary='Two state colleges teaching different subjects: Polk State CySA+ at 3 credits (3 lecture + 1 lab a week), '
                           'Broward PenTest+ at 4 credits and 64 published contact hours.',
                   hours_source='mixed', derived_contact_hours=60,
                   derivation="Polk State's 4 weekly hours (3 lecture + 1 lab) over a 15-week term.",
                   offerings=[off('BC', 'Broward College', 'PenTest+', 4, 64,
                                  'Penetration testing (CompTIA PenTest+). 32 lecture + 32 lab hours; $100 lab fee; prerequisites CTS1134C and CTS2120C (C).'),
                              off('PSC', 'Polk State College', 'Cybersecurity Analyst (CySA+)', 3, None,
                                  '3 lecture + 1 lab a week; prerequisite CTS 1120C; AA Elective: No.')])),
}

for cid, g in G.items():
    d = {'title': g['title'], 'html_content': g['html'].strip(), 'credits': g['credits'], 'contact_hours': g['contact_hours'],
         'prerequisites': g['prerequisites'], 'version': '1.0', 'offering_notes': g['notes']}
    json.dump(d, open('drafts/%s_guide.json' % cid, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(cid, len(d['html_content']), len(d['prerequisites']))
