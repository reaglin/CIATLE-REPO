# -*- coding: utf-8 -*-
"""Batch 294: write drafts for CTS2314, CTS1650, CTS1134, CTS2120, CET2660 (network fundamentals and network security).
    python scratchpad/b294/g_net.py   (from Tools/)"""
import json
import re

CONV_L = "Florida's convention of 15 contact hours per credit for a lecture course."


def off(inst, name, title, cr, hrs=None, note=''):
    return dict(institution=inst, institution_name=name, title=title, credits=cr, contact_hours=hrs, note=note)


def ul(items):
    return '<ul class="list-group list-group-flush">\n' + '\n'.join(
        '<li class="list-group-item">%s</li>' % i for i in items) + '\n</ul>'


def table(rows):
    body = '\n'.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in rows)
    return ('<table class="table table-sm">\n<thead><tr><th>Institution</th><th>Its title</th><th>Credits</th>'
            '<th>Contact hours</th></tr></thead>\n<tbody>\n%s\n</tbody></table>' % body)


def lo(req_out, opt_out, req_top, opt_top):
    return ('<h2>Learning Outcomes</h2>\n<h3>Required Outcomes</h3>\n' + ul(req_out) + '\n<h3>Optional Outcomes</h3>\n' + ul(opt_out)
            + '\n<h2>Major Topics</h2>\n<h3>Required Topics</h3>\n' + ul(req_top) + '\n<h3>Optional Topics</h3>\n' + ul(opt_top))


ONET_NET = ('<li>Network and computer systems administration (O*NET <a href="https://www.onetonline.org/link/summary/15-1244.00">15-1244.00 '
            'Network and Computer Systems Administrators</a>).</li>\n'
            '<li>Network support and help-desk work, a common first job (O*NET <a href="https://www.onetonline.org/link/summary/15-1231.00">'
            '15-1231.00 Computer Network Support Specialists</a>).</li>')
ONET_SEC = ('<li>Security analysis and security operations, usually after experience in support or administration (O*NET '
            '<a href="https://www.onetonline.org/link/summary/15-1212.00">15-1212.00 Information Security Analysts</a>).</li>\n'
            '<li><a href="https://niccs.cisa.gov/tools/nice-framework">NICE Workforce Framework for Cybersecurity</a> (CISA): the work roles in '
            'cybersecurity and the knowledge and skills each needs.</li>')

AI_NET = '''<h2>AI Integration (Optional)</h2>
<p>AI assistants are good at explaining a protocol, checking a subnetting answer step by step and suggesting why a ping fails, and they
are often confidently wrong about the exact command syntax of a particular device or software version. Check every command against the
device's own help or documentation before running it, never paste real configurations, passwords or addresses from an employer's network
into an AI tool, and follow your instructor's policy on AI-assisted work. Certification exams are taken without AI help, so make sure you
can subnet and troubleshoot on your own.</p>'''

AI_SEC = '''<h2>AI Integration (Optional)</h2>
<p>AI tools now sit on both sides of network security: defenders use them to summarise alerts and logs and draft firewall rules or
policies, and attackers use them to write convincing phishing and automate reconnaissance. A generated firewall rule or policy can look right
and still leave a hole, so test it in the lab before trusting it. Do not paste real passwords, keys, logs or company data into an AI tool, test
only systems you are authorised to test (unauthorised access is a crime under federal law and Chapter 815 of the Florida Statutes), and follow
your instructor's policy on AI-assisted work.</p>'''

# ================================================================ CTS2314
H2314 = '''<h2>Course Description</h2>
<p><strong>CTS2314</strong> carries the statewide title <em>Network Defense and Countermeasures</em>: a second-year course in protecting a
network once the basics of networking and security are in place. Five public colleges carry it: Florida Gateway, Gulf Coast State, Miami Dade,
Palm Beach State and Santa Fe. Four list it at 3 credits; <strong>Miami Dade lists it at 4</strong>, with 3 lecture and 2 laboratory hours a
week.</p>
<p>Florida Gateway, Gulf Coast State and Santa Fe use almost the same description. Gulf Coast's: <em>"In this course, students take an in-depth
look at network defense concepts and techniques. Students examine theoretical concepts that make the world of networking unique. This course
also adopts a practical hands-on approach when examining network defense techniques. Along with examining different network defense strategies,
this course will explore the advancement of network implementation, as well as timeless problem solving strategies. The course also covers such
essential practices as developing a security policy and then implementing that policy by performing network address translation, packet
filtering, and installing proxy servers, firewalls, and virtual private networks."</em> Miami Dade's says the same in fewer words (<em>"network
defensive concepts; policy development; problem solving; and implementation of firewalls, DMZ, VPN, IDS, NAT and proxy servers"</em>) and
publishes four competencies: defensive concepts, vulnerabilities and attack vectors, security policy and incident response, and implementing
the defences in a lab, ending in a security audit.</p>
<p>Palm Beach State titles it <em>Attack Prevention and Detection</em>: <em>"This course will address the tools, procedures and policies
necessary to effectively prevent and detect cyber attacks."</em> Its objectives cover intrusion detection and prevention systems, multi-layer
security policies, defending against malware, spyware, Trojans and viruses, VPNs, hardening operating systems, encryption and firewalls. It is
the same subject with more weight on detection.</p>
''' + lo([
    'Explain defensive principles for a network: defence in depth, least privilege, compartmentalisation and the confidentiality, integrity and '
    'availability of data.',
    'Identify common attacks and the vulnerabilities in devices, protocols, services and people that they exploit.',
    'Develop a network security policy and explain how it controls the design and operation of the network.',
    'Configure and test perimeter defences: packet filtering, firewalls, network address translation, proxy servers and a DMZ.',
    'Set up a virtual private network with authentication and encryption.',
    'Explain how intrusion detection and prevention systems work and how their alerts are used.',
], [
    'Commonly covered (Miami Dade): assemble an incident response plan and describe communication with management and law enforcement.',
    'Commonly covered (Miami Dade): carry out a network security audit and document the results.',
    'Commonly covered (Palm Beach State): compare effective and ineffective uses of IDS and IPS; defend against specific classes of malware.',
    'Commonly covered: harden operating systems and network devices; deploy a honeypot.',
], [
    'Network defence concepts and security architecture.',
    'Threats, attacks and vulnerabilities.',
    'Security policy development.',
    'Packet filtering, firewalls, NAT and proxy servers; the DMZ.',
    'Virtual private networks.',
    'Intrusion detection and prevention.',
], [
    'Incident response and disaster recovery procedures.',
    'Wireless and mobile network security.',
    'Encryption and authentication protocols.',
    'Operating-system hardening and patching.',
    'Laws and regulations that require organisations to protect their networks.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>A lab of virtual machines or physical devices for configuring firewalls, a VPN and an intrusion detection system (Miami Dade's competencies
require each to be implemented).</li>
<li><a href="https://www.nist.gov/cyberframework">NIST Cybersecurity Framework (CSF 2.0)</a>: the federal framework for managing cybersecurity
risk, useful when writing the security policy.</li>
<li><a href="https://attack.mitre.org/">MITRE ATT&amp;CK</a>: a public knowledge base of attacker tactics and techniques, the vocabulary of the
"attack vectors" half of the course.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + ONET_NET + '\n' + ONET_SEC + '''
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Carriers' own pages: <a href="https://www.gulfcoast.edu/catalog/current/courses/cts/index.html">Gulf Coast State's CTS course list</a>,
<a href="https://mdc.simplesyllabus.com/doc/77oz7fdqz">a Miami Dade Spring 2027 syllabus</a> (with the competencies),
<a href="https://sfcollege.simplesyllabus.com/doc/my1j93lzj">a Santa Fe Spring 2027 syllabus</a> and
<a href="https://pbsc.simplesyllabus.com/doc/7b4lm61wo">a Palm Beach State syllabus</a>.</li>
<li>The same subject under other Florida numbers: <a href="/courses/CTS2314C">CTS2314C</a>, the lecture-and-laboratory form (Eastern Florida
and Northwest Florida State teach network defence under it; <strong>Florida State College at Jacksonville uses it for <em>Offensive Security
(Advanced Penetration Testing)</em></strong>, a different subject), and <a href="/courses/CTS1314">CTS1314</a> at Florida Southwestern and
St. Petersburg.</li>
<li>Courses before it: <a href="/courses/CTS1120">CTS1120 Security+</a> (Gulf Coast and Miami Dade require it) and
<a href="/courses/CTS1134">CTS1134</a> (Florida Gateway and Miami Dade). Gulf Coast's <a href="/courses/CTS2315">CTS2315 Intrusion Detection and
Firewalls</a> goes further into the same tools.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Florida Gateway College', 'Network Defense &amp; Countermeasures', '3', 'not published'),
    ('Gulf Coast State College', 'Network Defense and Countermeasures', '3', '3 lecture hours a week'),
    ('Miami Dade College', 'Network Defense and Countermeasures (syllabus); <em>Network Penetration Testing and Forensics</em> in the state record',
     '<strong>4</strong>', '3 lecture + 2 lab hours a week'),
    ('Palm Beach State College', 'Attack Prevention and Detection', '3', 'not published'),
    ('Santa Fe College', 'Network Defense and Countermeasures', '3', 'not published'),
]) + '''
<p>The guide's 45 hours is 3 credits at 15 contact hours a credit (Gulf Coast's 3 lecture hours a week over a 15-week term). Miami Dade's
4-credit version, with its weekly laboratory, is the exception.</p>
<p><strong>Prerequisites differ by college:</strong> Gulf Coast, CTS1120 or instructor permission; Florida Gateway, CNT2414 and CTS1134; Miami
Dade, CTS1120 and CTS1134; Palm Beach State, CNT2000 with a grade of C or higher. Santa Fe's was not found. At Florida Gateway it is one of the
electives in the Cybersecurity A.S., and the catalogue advises students heading for risk management to take it with CTS2318.</p>
<h3>Miami Dade's title</h3>
<p>The state course record gives Miami Dade's CTS2314 the title <em>Network Penetration Testing and Forensics</em>, but Miami Dade's own
syllabi for Spring 2027 title it <em>Network Defense and Countermeasures</em> and describe the defence course above. Go by the syllabus, and
ask the department if a transcript or advising sheet shows the other title.</p>
<h3>Transfer</h3>
<p>CTS2314 is a workforce (A.S.-side) course. A student moving between colleges should check two things: the credit (4 at Miami Dade, 3
elsewhere) and, if the other college uses <code>CTS2314C</code>, whether its version is network defence or Florida State College at
Jacksonville's penetration-testing course, which shares the number but not the subject.</p>
''' + AI_SEC

# ================================================================ CTS1650
H1650 = '''<h2>Course Description</h2>
<p><strong>CTS1650</strong> carries the statewide title <em>Networking Essentials</em>: a first course in computer networking. Five public
colleges carry it: Chipola, Gulf Coast State, Indian River State, Miami Dade and Palm Beach State. Four list it at 3 credits; <strong>Miami
Dade lists it at 4</strong>, with 3 lecture and 2 laboratory hours a week.</p>
<p>The colleges agree on the core: the OSI and TCP/IP models, network standards and topologies, media and devices, and IP addressing with
subnetting. Gulf Coast's description: <em>"This course introduces students to learn and apply the basics of computer networking using common
network devices. The course covers the OSI model, industry standards, network topologies, IP addressing/subnetting, and network design. This is
the first of a series of courses to prepare students for industry certification including the Cisco CCNA."</em></p>
<p><strong>The certification it leads to differs by college.</strong> Three teach it as the first course of the Cisco CCNA sequence: Indian
River State (<em>CCNA1: Introduction to Networks</em>, building a simple Ethernet network with routers and switches and using IPv4 and IPv6
addressing), Miami Dade (<em>"the first course of the four-course Cisco curriculum"</em>) and Gulf Coast. Chipola's (<em>Introduction to
Networking and Communications</em>, lecture with structured labs) prepares for CompTIA Network+ instead. Palm Beach State's (<em>Network
Essentials</em>) is a fundamentals course of numbering systems, the OSI model, IP addressing and subnetting, media and network components.</p>
''' + lo([
    'Describe the devices, media and services that make up a data network and the Internet.',
    'Explain the layers of the OSI and TCP/IP models and the protocols that work at each.',
    'Convert between binary, decimal and hexadecimal and use them in addressing.',
    'Design an IPv4 addressing scheme with subnetting.',
    'Compare network topologies, Ethernet standards and LAN and WAN technologies.',
    'Use common utilities (ping, traceroute, ipconfig) to check a small network.',
], [
    'Commonly covered (Cisco sections): build and configure a small switched and routed network; use IPv6 addressing.',
    'Commonly covered (Chipola): prepare for the CompTIA Network+ exam.',
    'Commonly covered: describe security, access control and naming issues on a networked system.',
    'Commonly covered: explain how TCP and UDP ports, IP addresses and MAC addresses deliver data across a network.',
], [
    'Network models: OSI and TCP/IP.',
    'Number systems and IP addressing; subnetting.',
    'Topologies, media and cabling.',
    'Ethernet and LAN/WAN technologies.',
    'Network devices: switches and routers.',
    'Application-layer protocols (DNS, HTTP, email, file transfer).',
], [
    'Basic router and switch configuration (Cisco sections).',
    'IPv6.',
    'Wireless networking.',
    'Network security basics.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://www.netacad.com/courses/ccna-introduction-networks">Cisco Networking Academy: CCNA Introduction to Networks</a>: the
curriculum the Cisco sections use; its simulator, <a href="https://www.netacad.com/cisco-packet-tracer">Cisco Packet Tracer</a>, is free with a
Networking Academy account.</li>
<li><a href="https://www.comptia.org/en-us/certifications/network/">CompTIA Network+</a>: the certification Chipola's section names. The current
exam is V9 (N10-009, launched June 20, 2024); CompTIA estimates its retirement in 2027.</li>
<li>Free practice: Professor Messer's <a href="https://www.professormesser.com/">videos and notes for Network+</a>.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + ONET_NET + '''
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Carriers' own pages: <a href="https://www.gulfcoast.edu/catalog/current/courses/cts/index.html">Gulf Coast State's CTS course list</a>,
<a href="https://irsc.simplesyllabus.com/doc/612mi7u8t">an Indian River State syllabus</a> (with outcomes),
<a href="https://mdc.simplesyllabus.com/doc/jlyyxkn7n">a Miami Dade syllabus</a>, <a href="https://chipola.simplesyllabus.com/doc/1hkb2r0z4">a
Chipola syllabus</a> and <a href="https://pbsc.simplesyllabus.com/doc/56nqyvbe2">a Palm Beach State syllabus</a>.</li>
<li>The same subject under other Florida numbers: <a href="/courses/CET1600C">CET1600C</a> and <a href="/courses/CET1600">CET1600</a>
(network fundamentals, often the Cisco first course), <a href="/courses/CTS1661C">CTS1661C</a> (Broward's Cisco CCNA1) and
<a href="/courses/CTS1134">CTS1134</a> (the Network+ course).</li>
<li>What it leads to: at Gulf Coast, <a href="/courses/CTS1651">CTS1651 Router Technology</a> (the second Cisco course) and
<a href="/courses/CTS1120">CTS1120 Security+</a> both require CTS1650.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Chipola College', 'Introduction to Networking and Communications', '3', 'not published; lecture with structured labs'),
    ('Gulf Coast State College', 'Network Fundamentals', '3', '3 lecture hours a week'),
    ('Indian River State College', 'CCNA1: Introduction to Networks', '3', 'not published'),
    ('Miami Dade College', 'Networking Fundamentals (syllabi: <em>CCNA 1: Cisco Fundamentals</em>)', '<strong>4</strong>',
     '3 lecture + 2 lab hours a week'),
    ('Palm Beach State College', 'Network Essentials', '3', 'not published'),
]) + '''
<p>The guide's 45 hours is 3 credits at 15 contact hours a credit (Gulf Coast's 3 lecture hours a week). Miami Dade's 4-credit version, with
its weekly laboratory, is the exception. Prerequisites: none at Gulf Coast (offered fall and spring); Palm Beach State requires CNT2000 with a
grade of B or higher, or permission of the associate dean. The most recent Palm Beach State syllabus in its public library is from Spring 2024,
so ask whether the course is still scheduled there.</p>
<p>Chipola's description also names Microsoft's Networking Fundamentals (MTA) exam, which Microsoft has since retired; ask what the section now
prepares for.</p>
<h3>Transfer</h3>
<p>CTS1650 is a workforce (A.S.-side) course. A student moving between colleges should check the credit (4 at Miami Dade, 3 elsewhere) and
which sequence the course started: a Cisco student continues into routing and switching, a Network+ student usually into security.</p>
''' + AI_NET

# ================================================================ CTS1134
H1134 = '''<h2>Course Description</h2>
<p><strong>CTS1134</strong> carries the statewide title <em>Network+</em>: a first networking course built around the CompTIA Network+
certification. Four public colleges carry it: Florida Gateway, Miami Dade, Northwest Florida State and Santa Fe. Three list it at 3 credits;
<strong>Miami Dade lists it at 4</strong>, with 3 lecture and 2 laboratory hours a week.</p>
<p>Florida Gateway and Santa Fe use nearly the same description. Santa Fe's: <em>"The goal of this course is to introduce networking
technologies. Students will also be introduced to the objectives of both CompTIA's Network+ exams. This course covers a wide range of material
about networking, from careers in networking to local area networks, wide area networks, protocols, topologies, transmission media, and
security."</em> Florida Gateway's adds virtualization, IP addressing, subnetting and TestOut Network Pro. Northwest Florida State's:
<em>"This course is designed to introduce students to the terminology and concepts of the networking industry, including data communications
and networking services, OSI and TCP/IP models, topology, network media, connectivity, intermediate devices and security. This is preparation
for the CompTIA Network+ certification exam."</em></p>
<p>Miami Dade's is titled <em>Networking Technologies</em>, with a laboratory fee, and its competencies follow the Network+ outline: ports and
protocols, the OSI layers, routing and switching, IP addressing, wireless, cloud concepts, network services, cabling and the placement of
network devices.</p>
''' + lo([
    'Explain the OSI and TCP/IP models and place devices, protocols and services at their layers.',
    'Configure IP addressing for a given scenario, including subnetting.',
    'Compare network topologies, types (LAN, WAN, WLAN) and transmission media, and choose cabling for a scenario.',
    'Explain the purpose of common ports, protocols and network services such as DHCP and DNS.',
    'Describe the function and placement of switches, routers, firewalls and wireless access points.',
    'Describe basic network security and troubleshooting methods.',
    'Prepare for the CompTIA Network+ certification exam.',
], [
    'Commonly covered (Miami Dade): explain virtualisation, network storage and cloud concepts.',
    'Commonly covered: use a troubleshooting method and common tools to resolve network problems.',
    'Commonly covered: describe careers in networking and professional practice.',
], [
    'Network models: OSI and TCP/IP.',
    'IP addressing and subnetting.',
    'Topologies, media and cabling.',
    'Switching, routing and network devices.',
    'Wireless networking.',
    'Network services and protocols.',
    'Network security basics.',
], [
    'WAN technologies.',
    'Virtualisation and cloud.',
    'Network monitoring and documentation.',
    'Troubleshooting methodology.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://www.comptia.org/en-us/certifications/network/">CompTIA Network+</a>: the certification the course prepares for. The current
exam is V9 (N10-009, launched June 20, 2024); CompTIA estimates its retirement in 2027, so check which version the section follows.</li>
<li>Free practice: Professor Messer's <a href="https://www.professormesser.com/">videos and notes for Network+</a>.</li>
<li>A simulator or lab platform (Florida Gateway's description names TestOut Network Pro).</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + ONET_NET + '''
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Carriers' own pages: <a href="https://sfcollege.simplesyllabus.com/doc/vevgy2fnc">a Santa Fe syllabus</a>,
<a href="https://mdc.simplesyllabus.com/doc/fhu0wefzh">a Miami Dade syllabus</a> (with the competencies),
<a href="https://nwfsc.simplesyllabus.com/doc/6bmz5kri5">a Northwest Florida State syllabus</a> and
<a href="https://catalog.fgc.edu/mime/media/view/27/2938/2026-2027+Final+Published.pdf">Florida Gateway's 2026-27 catalogue</a> (PDF).</li>
<li>The same subject under other Florida numbers: <a href="/courses/CTS1134C">CTS1134C</a>, the lecture-and-laboratory form, at Broward
(<em>Network+</em>, 4 credits, 64 hours), Eastern Florida and Valencia; and <a href="/courses/CTS1650">CTS1650</a>, the other first networking
course, which at most of its colleges starts the Cisco sequence instead.</li>
<li>What it leads to: <a href="/courses/CTS2314">CTS2314 Network Defense and Countermeasures</a> (Florida Gateway and Miami Dade),
<a href="/courses/CET2660">CET2660</a> at Northwest Florida State, and at Florida Gateway <a href="/courses/CIS2350">CIS2350 Cybersecurity
Analysis</a> and CTS2321 Linux Admin I.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Florida Gateway College', 'Introduction to Networking', '3', 'not published'),
    ('Miami Dade College', 'Networking Technologies', '<strong>4</strong>', '3 lecture + 2 lab hours a week'),
    ('Northwest Florida State College', 'Networking Foundations', '3', '3 (lecture); spring'),
    ('Santa Fe College', 'Introduction to Networking', '3', 'not published'),
]) + '''
<p>The guide's 45 hours is 3 credits at 15 contact hours a credit, matching Northwest Florida State's 3 lecture hours. Miami Dade's 4-credit
version, with its weekly laboratory, is the exception. Prerequisites: Santa Fe, CTS1131 with a grade of C; none found at the others. At
Florida Gateway it is a first-year course in the Cybersecurity and Computer Information Technology A.S. degrees and satisfies the AATR
requirement there.</p>
<h3>Transfer</h3>
<p>CTS1134 is a workforce (A.S.-side) course. A student moving between colleges should check the credit (4 at Miami Dade, 3 elsewhere), and a
student with <code>CTS1134C</code> or CTS1650 should ask whether the receiving college counts it in place of CTS1134.</p>
''' + AI_NET

# ================================================================ CTS2120
H2120 = '''<h2>Course Description</h2>
<p><strong>CTS2120</strong> carries the statewide title <em>Security+</em>, but none of its four carriers uses that title alone: College of
Central Florida (<em>Security Fundamentals</em>), Florida Southwestern State (<em>Computer and Network Security (Security+)</em>), Indian River
State (<em>Security Fundamentals (Security+)</em>) and Palm Beach State (<em>Security Essentials</em>). All four carry it at 3 credits.</p>
<p>Two teach it as preparation for CompTIA Security+. Indian River State: <em>"students apply broad-based knowledge to assess the security
posture of an enterprise environment and recommend and implement appropriate security solutions; monitor and secure hybrid environments,
including cloud, mobile, and IoT; operate with an awareness of applicable laws and policies, including principles of governance, risk, and
compliance; identify, analyze, and respond to security events and incidents."</em> Florida Southwestern: <em>"a broad-based knowledge of
network security"</em> that prepares students for further study and industry certification, with objectives in system security, network
infrastructure, access control, assessments and audits, cryptography and organisational security.</p>
<p>The other two describe a principles course without naming the exam. Palm Beach State: <em>"the principles and fundamentals of information
and network security ... a comprehensive overview of the need for security, planning for security, risk management, security technologies, and
security and personnel."</em> Central Florida's is the most general: common security issues and their effect on personal information, personal
and business security, cryptography and common attackers.</p>
''' + lo([
    'Identify threats, attacks and vulnerabilities to computers and networks.',
    'Explain the goals of security (confidentiality, integrity, availability) and the controls that serve them.',
    'Apply access controls and secure configurations to hosts and network devices.',
    'Explain the uses of cryptography, including encryption, hashing, PKI and authentication.',
    'Explain risk management, security policy and the legal and ethical issues of security work.',
    'Describe how security incidents are detected and responded to.',
], [
    'Commonly covered (Indian River State, Florida Southwestern): prepare for the CompTIA Security+ certification exam.',
    'Commonly covered (Indian River State): secure cloud, virtualised, mobile and IoT environments.',
    'Commonly covered: conduct security assessments and audits; vulnerability scanning.',
    'Commonly covered (Central Florida): protect personal information and business communications.',
], [
    'Threats, attacks and vulnerabilities.',
    'Network security architecture: firewalls, VPNs and secure communication.',
    'Identity and access management.',
    'Cryptography and PKI.',
    'Risk management, governance and compliance; security policy.',
    'Incident response.',
], [
    'Cloud, virtualisation and IoT security.',
    'Security assessments and audits.',
    'Physical and personnel security.',
    'Secure software development.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://www.comptia.org/en-us/certifications/security/">CompTIA Security+</a>: the certification the statewide title names. CompTIA
now recommends Security+ V8; the English V7 exam retires June 11, 2027, so check which version your section's materials follow.</li>
<li><a href="https://www.professormesser.com/">Professor Messer</a>: free video courses, notes and practice questions for Security+.</li>
<li><a href="https://www.nist.gov/cyberframework">NIST Cybersecurity Framework (CSF 2.0)</a>: the federal framework for managing cybersecurity
risk.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + ONET_NET + '\n' + ONET_SEC + '''
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Carriers' own pages: <a href="https://irsc.simplesyllabus.com/doc/50o0htbct">an Indian River State syllabus</a> (with outcomes),
<a href="https://fsw.simplesyllabus.com/doc/1flkpc3qe">a Florida Southwestern syllabus</a>, <a href="https://pbsc.simplesyllabus.com/doc/wh82hrdh5">a
Palm Beach State syllabus</a> and <a href="https://cf.simplesyllabus.com/doc/lih5asi27">a College of Central Florida syllabus</a>.</li>
<li>The same subject under other Florida numbers: the state titles three more numbers <em>Security+</em>,
<a href="/courses/CTS1120">CTS1120</a> (lecture, seven colleges and universities), <a href="/courses/CTS1120C">CTS1120C</a> (lecture and laboratory)
and <a href="/courses/CTS2120C">CTS2120C</a> (2000-level lecture and laboratory at Broward, Eastern Florida and Pensacola State). Northwest Florida
State and Lake-Sumter teach Security+ preparation as <a href="/courses/CET2660">CET2660</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('College of Central Florida', 'Security Fundamentals', '3', 'not published'),
    ('Florida Southwestern State College', 'Computer and Network Security (Security+)', '3', 'not published'),
    ('Indian River State College', 'Security Fundamentals (Security+)', '3', 'not published'),
    ('Palm Beach State College', 'Security Essentials', '3', 'not published'),
]) + '''
<p>All four carry it at 3 credits. The guide's 45 hours is derived from Florida's convention of 15 contact hours a credit for a lecture course;
none of the four publishes a figure. Prerequisites: Florida Southwestern, CTS1131 or CTS1133 with a grade of C or better; Palm Beach State
lists CGS1100 (grade C or higher) as a corequisite; the others were not found.</p>
<h3>Which version you are in</h3>
<p>The four descriptions run from certification preparation (Indian River State, Florida Southwestern) to a general principles course
(Central Florida). A student who wants to sit Security+ should ask whether the section follows the exam's objectives, and which exam version.</p>
<h3>Transfer</h3>
<p>CTS2120 is a workforce (A.S.-side) course. Its subject overlaps CTS1120, CTS1120C, CTS2120C and CET2660, so a student with one of those
should ask before taking it as well, and a student moving between colleges should ask how it will count toward the receiving programme.</p>
''' + AI_SEC

# ================================================================ CET2660
H2660 = '''<h2>Course Description</h2>
<p><strong>CET2660</strong> carries the statewide title <em>Fundamentals of Computer Network Security</em>. Three public colleges carry it,
each at 3 credits: Daytona State, Lake-Sumter State and Northwest Florida State. <strong>They do not all prepare for the same
certification.</strong></p>
<h3>Security+ preparation (Lake-Sumter, Northwest Florida State)</h3>
<p>Northwest Florida State (<em>Network Security</em>): <em>"This course provides an in-depth study of network security concepts and techniques.
Students examine theoretical concepts that make computer network security unique. This course provides a practical, hands-on approach when
examining networking security techniques. Students examine different network strategies, explore the advancement of network implementation, and
study timeless problem solving strategies. The course is also intended to assist with preparation for the CompTIA security+ certification."</em>
Lake-Sumter (<em>Network Security Fundamentals</em>) describes an introduction to the language and theory of computer security: general security
concepts, communications security, infrastructure security, the basics of cryptography and operational and organisational security, using the
CompTIA Security+ objectives.</p>
<h3>CySA+ preparation (Daytona State)</h3>
<p>Daytona State (<em>Fundamentals of Cybersecurity Analysis</em>): <em>"The course explains how to detect these threats, respond to them, secure
a computer network, assess impact and damage from incidents, and select the best course of action in a cybersecurity threat scenario. Students will
also learn about state-of-the-art security frameworks, identity, and access management, and ways to compensate if all the possible controls are not
in place for security. The course prepares the student for the CompTIA CySA+ certification."</em> CySA+ is CompTIA's analyst-level exam, usually
taken after Security+.</p>
''' + lo([
    'Explain network security concepts: threats, vulnerabilities and the controls that address them.',
    'Describe the security of network infrastructure and communications, including firewalls, VPNs and wireless security.',
    'Explain the basics of cryptography and identity and access management.',
    'Describe operational and organisational security, including policy and incident response.',
], [
    'Lake-Sumter and Northwest Florida State: prepare for the CompTIA Security+ certification exam.',
    'Daytona State: detect and analyse threats, respond to incidents and assess their impact; prepare for the CompTIA CySA+ certification exam.',
    'Daytona State: apply security frameworks and compensating controls.',
    'Commonly covered: configure network security techniques in a hands-on lab.',
], [
    'Security concepts and threat landscape.',
    'Network infrastructure and communications security.',
    'Cryptography basics.',
    'Identity and access management.',
    'Operational and organisational security.',
], [
    'Threat detection, security monitoring and incident response (Daytona State).',
    'Vulnerability management (Daytona State).',
    'Security frameworks.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://www.comptia.org/en-us/certifications/security/">CompTIA Security+</a> (Lake-Sumter, Northwest Florida State). CompTIA now
recommends Security+ V8; the English V7 exam retires June 11, 2027.</li>
<li><a href="https://www.comptia.org/en-us/certifications/cybersecurity-analyst/">CompTIA Cybersecurity Analyst (CySA+)</a> (Daytona State).
CySA+ V4 is new and the English V3 exam retires December 22, 2026, so a Spring 2027 student should prepare for V4.</li>
<li><a href="https://www.nist.gov/cyberframework">NIST Cybersecurity Framework (CSF 2.0)</a> and <a href="https://attack.mitre.org/">MITRE
ATT&amp;CK</a>: the frameworks an analyst course works from.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + ONET_NET + '\n' + ONET_SEC + '''
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Carriers' own pages: <a href="https://daytonastate.smartcatalogiq.com/en/2026-2027/college-catalog/course-descriptions/cet-computer-electronic-tech/2000/cet2660">Daytona
State's catalogue entry</a> (2026-27), <a href="https://daytonastate.simplesyllabus.com/doc/st5vfcnjs">a Daytona State syllabus</a> and
<a href="https://nwfsc.simplesyllabus.com/doc/tmw42wv3q">a Northwest Florida State syllabus</a>.</li>
<li>The same subject under other Florida numbers: <a href="/courses/CET2660C">CET2660C</a>, the lecture-and-laboratory form, at St. Johns River
State (<em>Network Security Essentials</em>) and Valencia (<em>Linux Networking and Security</em>, a different emphasis); the Security+ numbers
<a href="/courses/CTS1120">CTS1120</a>, <a href="/courses/CTS1120C">CTS1120C</a>, <a href="/courses/CTS2120">CTS2120</a> and
<a href="/courses/CTS2120C">CTS2120C</a>; and for CySA+, <a href="/courses/CTS2126C">CTS2126C</a> (Polk State) and
<a href="/courses/CIS2350">CIS2350</a>.</li>
<li>What it leads to at Northwest Florida State: <a href="/courses/CTS2314C">CTS2314C Network Defense and Countermeasures</a> requires CET2660.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Daytona State College', 'Fundamentals of Cybersecurity Analysis', '3', 'not published; fall and spring'),
    ('Lake-Sumter State College', 'Network Security Fundamentals', '3', '3 a week'),
    ('Northwest Florida State College', 'Network Security', '3', '3 lecture hours a week; fall'),
]) + '''
<p>All three carry it at 3 credits. The guide's 45 hours is 3 credits at 15 contact hours a credit, matching the 3 weekly hours Lake-Sumter and
Northwest Florida State give. Prerequisites: Northwest Florida State, CTS1134 and CET2179C with a grade of C; Daytona State, CET1600 as a
corequisite, and the catalogue says students should understand basic network concepts first. Lake-Sumter's was not found. At Lake-Sumter it is
part of the Computer Information Technology and Cybersecurity A.S. degrees and the Cybersecurity Analyst certificate.</p>
<h3>Transfer</h3>
<p>CET2660 is a workforce (A.S.-side) course. Because Daytona State teaches CySA+ under the number and the other two teach Security+, a student
moving between these colleges may arrive having covered a different exam. Bring the syllabus, and ask the receiving department whether the
course counts toward its Security+ or its analyst requirement.</p>
''' + AI_SEC

PRE = {
    'CTS2314': ('Varies by college: Gulf Coast, CTS1120 or instructor permission; Florida Gateway, CNT2414 and CTS1134; Miami Dade, CTS1120 and '
                'CTS1134; Palm Beach State, CNT2000 (grade C or higher). Santa Fe: not found. Assumes networking and introductory security.'),
    'CTS1650': ('None at Gulf Coast. Palm Beach State: CNT2000 (grade B or higher) or associate dean permission. Not found at Chipola, Indian '
                'River State or Miami Dade. A first networking course.'),
    'CTS1134': 'Santa Fe: CTS1131 (grade C). None found at Florida Gateway, Miami Dade or Northwest Florida State. A first networking course.',
    'CTS2120': ('Florida Southwestern: CTS1131 or CTS1133 (grade C or better). Palm Beach State: CGS1100 (grade C or higher) as a corequisite. '
                'College of Central Florida and Indian River State: not found.'),
    'CET2660': ('Northwest Florida State: CTS1134 and CET2179C (grade C). Daytona State: CET1600 as a corequisite; basic network concepts '
                'expected. Lake-Sumter: not found. Daytona State teaches CySA+, the others Security+.'),
}

NOTES = {
    'CTS2314': dict(
        summary='Five public carriers: four at 3 credits, Miami Dade at 4 (3 lecture + 2 lab hours a week). Gulf Coast publishes 3 lecture hours.',
        hours_source='derived', derived_contact_hours=45, derivation=CONV_L,
        offerings=[off('FGC', 'Florida Gateway College', 'Network Defense & Countermeasures', 3, None, 'Prereq CNT2414 and CTS1134; A.S. elective.'),
                   off('GCSC', 'Gulf Coast State College', 'Network Defense and Countermeasures', 3, None, '3 lecture hours a week; prereq CTS1120.'),
                   off('MDC', 'Miami Dade College', 'Network Defense and Countermeasures', 4, None,
                       '3 lecture + 2 lab hours a week; prereq CTS1120 and CTS1134. State record title: Network Penetration Testing and Forensics.'),
                   off('PBSC', 'Palm Beach State College', 'Attack Prevention and Detection', 3, None, 'Prereq CNT2000 (C).'),
                   off('SFC', 'Santa Fe College', 'Network Defense and Countermeasures', 3, None, 'Description matches Gulf Coast and Florida Gateway.')]),
    'CTS1650': dict(
        summary='Five public carriers: four at 3 credits, Miami Dade at 4 (3 lecture + 2 lab). Cisco CCNA1 at Indian River, Miami Dade and Gulf Coast; Network+ at Chipola.',
        hours_source='derived', derived_contact_hours=45, derivation=CONV_L,
        offerings=[off('CC', 'Chipola College', 'Introduction to Networking and Communications', 3, None, 'Lecture with structured labs; Network+.'),
                   off('GCSC', 'Gulf Coast State College', 'Network Fundamentals', 3, None, '3 lecture hours a week; fall and spring; first Cisco course.'),
                   off('IRSC', 'Indian River State College', 'CCNA1: Introduction to Networks', 3, None, 'Cisco CCNA first course.'),
                   off('MDC', 'Miami Dade College', 'Networking Fundamentals', 4, None, '3 lecture + 2 lab hours a week; syllabi title CCNA 1: Cisco Fundamentals.'),
                   off('PBSC', 'Palm Beach State College', 'Network Essentials', 3, None, 'Prereq CNT2000 (B); latest public syllabus Spring 2024.')]),
    'CTS1134': dict(
        summary='Four public carriers: three at 3 credits, Miami Dade at 4 (3 lecture + 2 lab). Northwest Florida State publishes 3 contact hours a week.',
        hours_source='derived', derived_contact_hours=45, derivation=CONV_L,
        offerings=[off('FGC', 'Florida Gateway College', 'Introduction to Networking', 3, None, 'AATR; Network+ and TestOut Network Pro.'),
                   off('MDC', 'Miami Dade College', 'Networking Technologies', 4, None, '3 lecture + 2 lab hours a week; lab fee.'),
                   off('NWFSC', 'Northwest Florida State College', 'Network Foundations', 3, None, '3 lecture hours a week; spring.'),
                   off('SFC', 'Santa Fe College', 'Introduction to Networking', 3, None, 'Prereq CTS1131 (C).')]),
    'CTS2120': dict(
        summary='Four public carriers, all at 3 credits. None publishes contact hours.',
        hours_source='derived', derived_contact_hours=45, derivation=CONV_L,
        offerings=[off('CF', 'College of Central Florida', 'Security Fundamentals', 3, None, 'General security principles course.'),
                   off('FSWSC', 'Florida Southwestern State College', 'Computer and Network Security (Security+)', 3, None, 'Prereq CTS1131 or CTS1133 (C).'),
                   off('IRSC', 'Indian River State College', 'Security Fundamentals (Security+)', 3, None, 'Security+ preparation.'),
                   off('PBSC', 'Palm Beach State College', 'Security Essentials', 3, None, 'Coreq CGS1100 (C).')]),
    'CET2660': dict(
        summary='Three public carriers, all at 3 credits. Lake-Sumter and Northwest Florida State give 3 hours a week. Daytona State teaches CySA+, the others Security+.',
        hours_source='derived', derived_contact_hours=45, derivation=CONV_L,
        offerings=[off('DSC', 'Daytona State College', 'Fundamentals of Cybersecurity Analysis', 3, None, 'CySA+; coreq CET1600; fall and spring.'),
                   off('LSSC', 'Lake-Sumter State College', 'Network Security Fundamentals', 3, None, '3 hours a week; Security+ objectives.'),
                   off('NWFSC', 'Northwest Florida State College', 'Network Security', 3, None, '3 lecture hours a week; fall; prereq CTS1134 and CET2179C (C).')]),
}

GUIDES = {
    'CTS2314': ('Network Defense and Countermeasures (CTS2314)', H2314),
    'CTS1650': ('Networking Essentials (CTS1650)', H1650),
    'CTS1134': ('Network+ (CTS1134)', H1134),
    'CTS2120': ('Security+ / Security Fundamentals (CTS2120)', H2120),
    'CET2660': ('Fundamentals of Computer Network Security (CET2660)', H2660),
}

SS = re.compile(r'<a href="https://[a-z]+\.simplesyllabus\.com/doc/[a-z0-9]+">([^<]+)</a>')

for cid, (title, html) in GUIDES.items():
    html = SS.sub(r'', html).replace("Carriers' own pages:", "Carriers' own pages and syllabi (the syllabi are in each college's "
                                                               "public Simple Syllabus library):")
    d = {'title': title, 'html_content': html.strip(), 'credits': 3, 'contact_hours': 45, 'prerequisites': PRE[cid], 'version': '1.0',
         'offering_notes': NOTES[cid]}
    json.dump(d, open('drafts/%s_guide.json' % cid, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(cid, len(d['html_content']), len(d['prerequisites']))
