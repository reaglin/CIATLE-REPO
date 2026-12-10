# -*- coding: utf-8 -*-
"""Batch 292: CET1270, CET1271, CET1660 (no public carrier), CET1660C (South Florida State), CET2615C (six colleges)."""

A_PLUS_PUBLIC = """<li>The same subject at Florida's public colleges: <a href="/courses/CTS1131">CTS1131 A+ Hardware</a> (eight state colleges),
<a href="/courses/CTS1133">CTS1133 A+ Software</a> (Florida SouthWestern, Gulf Coast, Lake-Sumter), <a href="/courses/CET1178C">CET1178C PC Support A+
Core Hardware</a> (Florida Gateway, Miami Dade, South Florida State, St. Johns River, Seminole State), <a href="/courses/CET1179C">CET1179C PC Support
A+ OS Technologies</a> (Indian River, South Florida State), <a href="/courses/CET1178">CET1178 A+ Certification Hardware</a> (College of Central Florida,
Indian River) and <a href="/courses/CTS1131C">CTS1131C Hardware Configuration</a> (FSCJ, Polk, Valencia).</li>"""


def no_public_box(cid, what):
    return ('<div class="alert alert-warning"><strong>No public carrier.</strong> Only <em>CBT Technology Institute</em>, a private '
            'institution, carries %s in Florida\'s statewide course numbering system; no public college or university does. The '
            'statewide record gives only the title and credits. This guide says what the record shows and %s, and points to the '
            'public courses that teach the subject.</div>' % (cid, what))


def cbt_table(cid, title, cr):
    return ('<h3>Offering Notes</h3>\n<table class="table table-sm">\n<thead><tr><th>Institution</th><th>Its title</th><th>Credits</th>'
            '<th>Contact hours</th></tr></thead>\n<tbody>\n<tr><td>CBT Technology Institute (private; from 2016)</td><td>%s</td><td>%d</td>'
            '<td>not published</td></tr>\n</tbody></table>\n<p>No public institution carries %s. The guide\'s contact hours are the Florida '
            'convention of 15 an hour of credit, not a published figure.</p>\n' % (title, cr, cid))


TRANSFER = ("<h3>Transfer</h3>\n<p>Because no Florida public college carries {cid}, there is no same-numbered public course for it to "
            "transfer into. A receiving college decides, course by course, whether to accept it as an equivalent of its own A+ or "
            "Security+ course or as elective credit, and a career or technical course may not count toward an A.A. degree at all. Keep "
            "the syllabus, and any certification you earn: the CompTIA certificate is evidence in its own right.</p>\n")

CET1270 = {
    'title': 'A+ Certification Preparation Part I',
    'credits': 3, 'contact_hours': 45,
    'prerequisites': ("None on the statewide record. Carried only by CBT Technology Institute (private), at 3 credits; no Florida public "
                      "college carries this number. The public courses on the same subject are CTS1131, CET1178C and CET1178."),
    'html': """<h2>Course Description</h2>
""" + no_public_box('CET1270', 'what a course preparing for CompTIA A+ commonly covers') + """
<p><strong>CET1270 A+ Certification Preparation Part I</strong> is a 3-credit course on Florida's statewide course numbering record,
carried since 2016 by CBT Technology Institute alone. It is the first of a pair; <a href="/courses/CET1271">CET1271 A+ Certification
Preparation Part II</a> is the second. The record gives no description.</p>
<p><strong>CompTIA A+</strong> is the entry certification for computer support work. CompTIA says it takes <em>two exams: Core 1
(hardware and networking) and Core 2 (operating systems and security), which you can take in any order</em>. A two-part preparation
course commonly follows that split, with Part I on Core 1; the course's own syllabus will say whether it does. Everything below the
title and credits is what such a course commonly covers.</p>
<h2>Learning Outcomes</h2>
<h3>Required Outcomes</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Prepare for the CompTIA A+ certification (from the title).</li>
</ul>
<h3>Optional Outcomes</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Commonly covered: identify, install and configure PC, laptop and mobile-device hardware and peripherals.</li>
<li class="list-group-item">Commonly covered: explain basic networking (cabling, wireless, TCP/IP addressing, small-office network devices).</li>
<li class="list-group-item">Commonly covered: troubleshoot hardware and network problems with a structured method.</li>
<li class="list-group-item">Commonly covered: describe virtualization and cloud computing basics.</li>
</ul>
<h2>Major Topics</h2>
<h3>Required Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">CompTIA A+ exam objectives (the first part of the preparation).</li>
</ul>
<h3>Optional Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Commonly covered: motherboards, processors, memory, storage, power supplies and printers.</li>
<li class="list-group-item">Commonly covered: mobile devices; networking hardware and protocols.</li>
<li class="list-group-item">Commonly covered: hardware and network troubleshooting.</li>
</ul>
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://www.comptia.org/en-us/certifications/a/">CompTIA A+</a>: the certification's page, with its two exams.</li>
<li><a href="https://www.professormesser.com/">Professor Messer</a>: free training videos and course notes for the A+ Core 1 (220-1201) and Core 2 (220-1202) exams.</li>
<li>A hardware lab or practice PCs; virtual machines for the operating-system work.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
<li>Help desk and desktop support technician (O*NET <a href="https://www.onetonline.org/link/summary/15-1232.00">15-1232.00 Computer User Support Specialists</a>).</li>
</ul>
<h2>Where to Learn More</h2>
<ul>
""" + A_PLUS_PUBLIC + """
<li>The second part: <a href="/courses/CET1271">CET1271 A+ Certification Preparation Part II</a>.</li>
<li><a href="https://www.comptia.org/en-us/certifications/a/">CompTIA A+</a> and <a href="https://www.professormesser.com/">Professor Messer</a>'s free A+ training.</li>
</ul>
<h2>Special Information</h2>
""" + cbt_table('CET1270', 'A+ Certification Preparation Part I', 3) + TRANSFER.format(cid='CET1270') + """<h3>Which exam version?</h3>
<p>CompTIA revises A+ every few years. Check which exam codes the course prepares for, and that they are still offered on the date you
plan to sit them.</p>""",
}

CET1271 = {
    'title': 'A+ Certification Preparation Part II',
    'credits': 3, 'contact_hours': 45,
    'prerequisites': ("None on the statewide record (Part I, CET1270, is the usual predecessor). Carried only by CBT Technology Institute "
                      "(private), at 3 credits; no Florida public college carries this number. The public courses on the same subject are "
                      "CTS1133 and CET1179C."),
    'html': """<h2>Course Description</h2>
""" + no_public_box('CET1271', 'what a course preparing for CompTIA A+ commonly covers') + """
<p><strong>CET1271 A+ Certification Preparation Part II</strong> is a 3-credit course on Florida's statewide course numbering record,
carried since 2016 by CBT Technology Institute alone. It is the second of a pair after <a href="/courses/CET1270">CET1270 A+
Certification Preparation Part I</a>. The record gives no description.</p>
<p>CompTIA A+ takes <em>two exams: Core 1 (hardware and networking) and Core 2 (operating systems and security)</em>, in either order.
A second part commonly prepares for Core 2; the course's own syllabus will say whether it does. Everything below the title and credits
is what such a course commonly covers.</p>
<h2>Learning Outcomes</h2>
<h3>Required Outcomes</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Prepare for the CompTIA A+ certification (from the title).</li>
</ul>
<h3>Optional Outcomes</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Commonly covered: install, configure and maintain Windows and other desktop and mobile operating systems.</li>
<li class="list-group-item">Commonly covered: apply basic security to workstations and small networks (accounts, malware removal, data destruction).</li>
<li class="list-group-item">Commonly covered: troubleshoot operating-system and application problems.</li>
<li class="list-group-item">Commonly covered: follow operational procedures: documentation, change management, safety and professional communication.</li>
</ul>
<h2>Major Topics</h2>
<h3>Required Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">CompTIA A+ exam objectives (the second part of the preparation).</li>
</ul>
<h3>Optional Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Commonly covered: operating systems and their tools; command line.</li>
<li class="list-group-item">Commonly covered: security for end-user devices; malware.</li>
<li class="list-group-item">Commonly covered: software troubleshooting; operational procedures.</li>
</ul>
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://www.comptia.org/en-us/certifications/a/">CompTIA A+</a>: the certification's page.</li>
<li><a href="https://www.professormesser.com/">Professor Messer</a>: free training videos and notes for A+ Core 2 (220-1202).</li>
<li>Virtual machines for practising operating-system installation and repair.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
<li>Help desk and desktop support technician (O*NET <a href="https://www.onetonline.org/link/summary/15-1232.00">15-1232.00 Computer User Support Specialists</a>).</li>
</ul>
<h2>Where to Learn More</h2>
<ul>
""" + A_PLUS_PUBLIC + """
<li>The first part: <a href="/courses/CET1270">CET1270 A+ Certification Preparation Part I</a>.</li>
<li><a href="https://www.comptia.org/en-us/certifications/a/">CompTIA A+</a> and <a href="https://www.professormesser.com/">Professor Messer</a>'s free A+ training.</li>
</ul>
<h2>Special Information</h2>
""" + cbt_table('CET1271', 'A+ Certification Preparation Part II', 3) + TRANSFER.format(cid='CET1271'),
}

CET1660 = {
    'title': '(Security+) Systems Security',
    'credits': 4, 'contact_hours': 60,
    'prerequisites': ("None on the statewide record. Carried only by CBT Technology Institute (private), at 4 credits; no Florida public "
                      "college carries this number now (Gulf Coast State carried it to 2009 and Northwest Florida State to 2018). The public "
                      "courses on the subject are CET1660C (South Florida State), CTS2120C Security+ and CET2660C."),
    'html': """<h2>Course Description</h2>
""" + no_public_box('CET1660', 'what a course preparing for CompTIA Security+ commonly covers') + """
<p><strong>CET1660 (Security+) Systems Security</strong> is a 4-credit course on Florida's statewide course numbering record, carried
since 2016 by CBT Technology Institute alone. The record gives no description. The statewide title for the number is <em>Fundamentals of
Computer Network Security</em>, and two public colleges once used it: Gulf Coast State College as <em>Computer and Network Security
Essentials</em> (2006–2009) and Northwest Florida State College as <em>Introduction to Network Security</em> (2005–2018). The
laboratory form, <a href="/courses/CET1660C">CET1660C Computer Network Security</a>, is taught today at South Florida State College.</p>
<p><strong>CompTIA Security+</strong> is the most common entry-level security certification. CompTIA describes it as validating
<em>"the practical cybersecurity skills needed to perform core security functions"</em>, and names Security+ V8 as the recommended
version, with V7's English exam retiring June 11, 2027. Everything below the title and credits is what a Security+ preparation course
commonly covers.</p>
<h2>Learning Outcomes</h2>
<h3>Required Outcomes</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Prepare for the CompTIA Security+ certification (from the title).</li>
</ul>
<h3>Optional Outcomes</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Commonly covered: explain core security concepts (confidentiality, integrity, availability; authentication and access control; cryptography and PKI).</li>
<li class="list-group-item">Commonly covered: recognise threats, vulnerabilities and attacks, and choose mitigations.</li>
<li class="list-group-item">Commonly covered: secure networks, hosts and applications (firewalls, hardening, secure protocols).</li>
<li class="list-group-item">Commonly covered: take part in security operations and incident response, and explain governance, risk and compliance.</li>
</ul>
<h2>Major Topics</h2>
<h3>Required Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">CompTIA Security+ exam objectives.</li>
</ul>
<h3>Optional Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Commonly covered: threats and attacks; social engineering; malware.</li>
<li class="list-group-item">Commonly covered: identity and access management; cryptography and PKI.</li>
<li class="list-group-item">Commonly covered: network and host security; monitoring and incident response.</li>
<li class="list-group-item">Commonly covered: risk management, policies and compliance.</li>
</ul>
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://www.comptia.org/en-us/certifications/security/">CompTIA Security+</a>: the certification's page (V8 recommended; V7 retiring).</li>
<li><a href="https://www.professormesser.com/">Professor Messer</a>: free Security+ training videos (V7 and V8).</li>
<li><a href="https://www.nist.gov/cyberframework">NIST Cybersecurity Framework 2.0</a>: the reference most organizations use to describe their security programmes.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
<li>Security-aware support and administration roles (O*NET <a href="https://www.onetonline.org/link/summary/15-1244.00">15-1244.00 Network and Computer Systems Administrators</a>).</li>
<li>With experience, security analyst roles (O*NET <a href="https://www.onetonline.org/link/summary/15-1212.00">15-1212.00 Information Security Analysts</a>).</li>
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The same subject at Florida's public colleges: <a href="/courses/CET1660C">CET1660C Computer Network Security</a> (South Florida State College),
<a href="/courses/CTS2120C">CTS2120C Security+</a> (Broward, Eastern Florida State, Pensacola State), <a href="/courses/CET2660C">CET2660C Network Security
Essentials</a> (St. Johns River State, Valencia) and <a href="/courses/CTS1120">CTS1120 Fundamentals of Cybersecurity</a> (seven institutions).</li>
<li><a href="https://www.comptia.org/en-us/certifications/security/">CompTIA Security+</a> and <a href="https://niccs.cisa.gov/tools/nice-framework">the NICE Workforce Framework for Cybersecurity</a> (CISA), which maps security work roles to the knowledge and skills they need.</li>
</ul>
<h2>Special Information</h2>
""" + cbt_table('CET1660', '(Security+) Systems Security', 4) + TRANSFER.format(cid='CET1660') + """<h3>Which exam version?</h3>
<p>Security+ is mid-change: CompTIA recommends V8, and V7's English exam retires June 11, 2027. Check which version a course prepares
for before buying materials or an exam voucher.</p>""",
}

CET1660C = {
    'title': 'Computer Network Security',
    'credits': 3, 'contact_hours': 60,
    'prerequisites': ("South Florida State College: CET1600C (Network Fundamentals) and CGS1061C (Fundamentals of Computers), per its Spring "
                      "2027 syllabus. Offered only at South Florida State, in its Network Security college credit certificate."),
    'html': """<h2>Course Description</h2>
<div class="alert alert-info"><strong>One institution.</strong> Only South Florida State College offers CET1660C in Florida's public
colleges and universities. This guide follows its published syllabus (Spring 2027); check the current syllabus before relying on it.</div>
<p><strong>CET1660C Computer Network Security</strong> is a 3-credit combined lecture-and-laboratory course at South Florida State
College (statewide title <em>Fundamentals of Computer Network Security</em>). South Florida State's description: <em>"This course is
designed to prepare students to apply and understand the basics of computer network security. The course covers aspects of computer
crime, cybercrime culture, basic networking topics, disaster planning, viruses, and denial of service attacks, firewalls, network address
translation fundamentals, intrusion detection fundamentals, remote access, and Windows security. Students will examine modern-day attacks
against networks and endpoints and what is needed to defend against these attacks. Students will utilize virtualization to perform many
of these tasks hands-on."</em></p>
<p>It belongs to South Florida State's <strong>Network Security</strong> college credit certificate (30 credits, available completely
online), whose credits apply to the A.S. in Network Systems Technology (Security Concentration). The college says the programme prepares
students for the CompTIA IT Fundamentals, A+, Network+ and Security+ certifications.</p>
<h2>Learning Outcomes</h2>
<h3>Required Outcomes</h3>
<p>South Florida State's major learning outcomes:</p>
<ul class="list-group list-group-flush">
<li class="list-group-item">Define basic and advanced security concepts.</li>
<li class="list-group-item">Explain cybersecurity, including origins, trends, culture and legal implications.</li>
<li class="list-group-item">Demonstrate proficiency in responding to cybersecurity incidents.</li>
<li class="list-group-item">Explain contingency planning and its components.</li>
<li class="list-group-item">Explain containment, eradication, recovery and system restoration.</li>
</ul>
<h3>Optional Outcomes</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Configure firewalls, network address translation and intrusion detection in a virtual lab (from the description).</li>
<li class="list-group-item">Secure Windows systems and remote access (from the description).</li>
<li class="list-group-item">Commonly covered: prepare for CompTIA Security+.</li>
</ul>
<h2>Major Topics</h2>
<h3>Required Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Computer crime and cybercrime culture; legal implications.</li>
<li class="list-group-item">Viruses and other malware; denial-of-service attacks; modern attacks on networks and endpoints.</li>
<li class="list-group-item">Firewalls and network address translation.</li>
<li class="list-group-item">Intrusion detection fundamentals.</li>
<li class="list-group-item">Remote access and Windows security.</li>
<li class="list-group-item">Disaster and contingency planning; incident response: containment, eradication, recovery, restoration.</li>
</ul>
<h3>Optional Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Commonly covered: cryptography basics and authentication.</li>
</ul>
<h2>Resources &amp; Tools</h2>
<ul>
<li>Virtualization software for the hands-on labs (named in the description).</li>
<li><a href="https://csrc.nist.gov/pubs/sp/800/61/r3/final">NIST SP 800-61 Rev. 3</a>: the federal incident-response recommendations, matching the course's incident-response outcomes.</li>
<li><a href="https://www.nist.gov/cyberframework">NIST Cybersecurity Framework 2.0</a>.</li>
<li><a href="https://www.professormesser.com/">Professor Messer</a>: free Security+ and Network+ training videos.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
<li>Network and security support (O*NET <a href="https://www.onetonline.org/link/summary/15-1231.00">15-1231.00 Computer Network Support Specialists</a>).</li>
<li>With experience and further study, security analyst roles (O*NET <a href="https://www.onetonline.org/link/summary/15-1212.00">15-1212.00 Information Security Analysts</a>).</li>
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>South Florida State College: <a href="https://www.southflorida.edu/current-students/degrees-programs/academics/computer-technology/network-security-ccc">Network Security – CCC</a> and <a href="https://www.southflorida.edu/current-students/syllabi">its course syllabi</a> (published in its syllabus library about 45 days before each term).</li>
<li>Prerequisites: <a href="/courses/CET1600C">CET1600C Network Fundamentals</a> and <a href="/courses/CGS1061C">CGS1061C Fundamentals of Computers</a>.</li>
<li>Related public courses: <a href="/courses/CET2660C">CET2660C Network Security Essentials</a>, <a href="/courses/CTS2120C">CTS2120C Security+</a>, <a href="/courses/CTS1120">CTS1120 Fundamentals of Cybersecurity</a>. The lecture-only number <a href="/courses/CET1660">CET1660</a> is now carried only by a private institution.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
<table class="table table-sm">
<thead><tr><th>Institution</th><th>Its title</th><th>Credits</th><th>Contact hours</th></tr></thead>
<tbody>
<tr><td>South Florida State College (from Aug. 2024)</td><td>Computer Network Security</td><td>3</td><td>not published</td></tr>
</tbody></table>
<p>South Florida State does not publish contact hours; the guide's 60 is the Florida convention for a 3-credit combined lecture-and-laboratory
course. Its Spring 2027 schedule has an on-campus section and a second section.</p>
<h3>Transfer</h3>
<p>CET1660C is a career-and-technical course in an A.S. and certificate programme; it is not designed to count toward an A.A. degree,
and a university will evaluate it course by course.</p>
<h2>AI Integration (Optional)</h2>
<p>Security teams now use AI to sort alerts and summarise logs, and attackers use it to write convincing phishing. Treat an AI
explanation of an alert as a starting point to verify in the logs, never paste real credentials or internal data into a public AI tool,
and follow your instructor's policy on AI-assisted work.</p>""",
}

CET2615C = {
    'title': 'Advanced Routers / LAN Switching and Wireless (Cisco Networking, third course)',
    'credits': 3, 'contact_hours': 60,
    'prerequisites': ("Varies. Seminole State: CET1600C and CET1610C. Valencia: CET1610C. Broward's CET3620C (Cisco Networking IV) requires "
                      "CET2615C with a grade of C. Not checked at Florida Gateway, Northwest Florida State or St. Johns River State. In every "
                      "case expect the first two Cisco networking courses (network fundamentals, then routing and switching basics) before this one."),
    'html': """<h2>Course Description</h2>
<p><strong>CET2615C</strong> is a 3-credit combined lecture-and-laboratory networking course carried by six Florida state colleges. Its
statewide title is <em>Advanced Routers</em>; the colleges call it <em>LAN Switching and Wireless</em> (Northwest Florida State, St. Johns
River State), <em>Scaling Networks</em> (Florida Gateway), <em>Cisco Networking III</em> (Broward), <em>Enterprise Networking, Security, and
Automation</em> (Seminole State) and <em>Cisco Advanced Router Technology</em> (Valencia, whose catalogue says <em>Routing &amp; Switching in the Enterprise</em>).
At every college it is <strong>the third course of a Cisco Networking Academy sequence</strong> preparing for the Cisco Certified Network
Associate (CCNA) exam.</p>
<p>⚠ <strong>Which third course depends on the generation of Cisco's curriculum the college follows</strong>, and the titles show
several generations at once:</p>
<ul>
<li><strong>Seminole State</strong> teaches the current three-course series: <em>"This course is designed to prepare student to apply and
understand the architecture, components, operations, and security to scale for large, complex networks, including wide area network (WAN)
technologies. This course emphasizes network security concepts and introduces network virtualization and automation. … This is the third of
a three-part series designed to prepare students for the Cisco Certified Networking Associate (CCNA) exam."</em></li>
<li><strong>Valencia</strong> describes <em>"advanced router configurations, LAN switching, network management, and advanced network
design"</em> and calls it <em>"the third of a four-part series"</em>; its syllabus outcomes are single-area OSPF, EIGRP, switched Ethernet
LANs, spanning tree, VLANs and VLAN trunking protocol.</li>
<li><strong>"LAN Switching and Wireless"</strong> (two colleges) and <strong>"Scaling Networks"</strong> (Florida Gateway) are the names
of third courses in older series. Florida Gateway, Northwest Florida State and Valencia also carry <a href="/courses/CET2620C">CET2620C
Accessing the WAN</a>, a fourth course in the same older pattern.</li>
</ul>
<p>So a student who takes CET2615C at one college and the next course at another may meet a gap or an overlap. The guide lists what all
versions share as required and the version-specific content as optional.</p>
<h2>Learning Outcomes</h2>
<h3>Required Outcomes</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Configure, verify and troubleshoot switches and routers in a multi-device enterprise network from the command line.</li>
<li class="list-group-item">Design and troubleshoot switched LANs with VLANs and trunking, and explain how spanning tree prevents loops.</li>
<li class="list-group-item">Configure and troubleshoot a dynamic routing protocol (OSPF in current and recent versions).</li>
<li class="list-group-item">Apply basic security to network devices and the traffic they carry.</li>
<li class="list-group-item">Build and test networks in a simulator and on lab equipment, and document them.</li>
</ul>
<h3>Optional Outcomes</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Seminole State (current series): explain WAN technologies, access control lists, network virtualization, and how APIs and configuration-management tools enable network automation.</li>
<li class="list-group-item">Valencia: plan scalable TCP/IP networks; configure EIGRP and VLAN trunking protocol.</li>
<li class="list-group-item">Northwest Florida State and St. Johns River State ("LAN Switching and Wireless"): commonly covered, configure wireless LANs and inter-VLAN routing.</li>
<li class="list-group-item">Prepare for the CCNA exam, usually after the whole series.</li>
</ul>
<h2>Major Topics</h2>
<h3>Required Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Switched Ethernet LANs; VLANs and trunks; spanning tree.</li>
<li class="list-group-item">Routing protocols, especially OSPF.</li>
<li class="list-group-item">Device configuration, verification and troubleshooting.</li>
<li class="list-group-item">Securing network devices.</li>
</ul>
<h3>Optional Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">WAN concepts, VPNs, NAT and access control lists (Seminole State).</li>
<li class="list-group-item">Network virtualization, software-defined networking and automation (Seminole State).</li>
<li class="list-group-item">EIGRP, VLAN trunking protocol, scalable network design (Valencia).</li>
<li class="list-group-item">Wireless LANs (the "LAN Switching and Wireless" title).</li>
</ul>
<h2>Resources &amp; Tools</h2>
<ul>
<li>Cisco Networking Academy course materials and labs; the current series' second and third courses are <a href="https://www.netacad.com/courses/ccna-switching-routing-wireless-essentials">CCNA: Switching, Routing, and Wireless Essentials</a> and <a href="https://www.netacad.com/courses/ccna-enterprise-networking-security-automation">CCNA: Enterprise Networking, Security, and Automation</a>.</li>
<li><a href="https://www.netacad.com/cisco-packet-tracer">Cisco Packet Tracer</a>: Cisco's free network simulator, used for most of the course's labs.</li>
<li>A rack of routers and switches with console access (Seminole State charges a lab fee).</li>
</ul>
<h2>Career Pathways</h2>
<ul>
<li>Network technician and network support specialist (O*NET <a href="https://www.onetonline.org/link/summary/15-1231.00">15-1231.00 Computer Network Support Specialists</a>).</li>
<li>With the CCNA and experience, network administrator (O*NET <a href="https://www.onetonline.org/link/summary/15-1244.00">15-1244.00 Network and Computer Systems Administrators</a>).</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
<table class="table table-sm">
<thead><tr><th>Institution</th><th>Its title (statewide record)</th><th>Credits</th><th>Contact hours</th></tr></thead>
<tbody>
<tr><td>Broward College</td><td>Cisco Networking III</td><td>3</td><td>not published (not in the 2026-27 catalogue, though CET3620C still requires it)</td></tr>
<tr><td>Florida Gateway College</td><td>Scaling Networks</td><td>3</td><td>not checked (catalogue not reachable)</td></tr>
<tr><td>Northwest Florida State College</td><td>LAN Switching and Wireless</td><td>3</td><td>not found in its online catalogue</td></tr>
<tr><td>St. Johns River State College</td><td>LAN Switching and Wireless</td><td>3</td><td>not checked (catalogue not reachable)</td></tr>
<tr><td>Seminole State College</td><td>Enterprise Networking, Security, and Automation</td><td>3</td><td>not published; lab fee; fall, spring and summer</td></tr>
<tr><td>Valencia College</td><td>Cisco Advanced Router Technology (catalogue: Routing &amp; Switching in the Enterprise)</td><td>3</td><td>2 lecture + 2 laboratory a week</td></tr>
</tbody></table>
<p>All six carry it at 3 credits. The guide's 60 contact hours is Valencia's 4 weekly hours over a 15-week term, which is also the
Florida convention for a 3-credit combined course. The titles on the statewide record can lag a college's catalogue, as Valencia's does.</p>
<h3>Position in the sequence</h3>
<p>Seminole State: after <a href="/courses/CET1600C">CET1600C</a> and <a href="/courses/CET1610C">CET1610C Cisco Networking II</a>, ending
the three-course series. Valencia: after CET1610C, third of four. Broward: before CET3620C Cisco Networking IV. Find out which series your
college uses before moving between colleges mid-sequence.</p>
<h3>Certification</h3>
<p>The course prepares for the CCNA, which Cisco offers as a single exam; most students sit it after the final course of their series.</p>
<h2>AI Integration (Optional)</h2>
<p>AI assistants can draft router and switch configurations, and network automation (named in Seminole State's description) is where
AI-generated scripts are increasingly used. A plausible but wrong configuration line can take a network down: test every AI-written
configuration in Packet Tracer or the lab first, and follow your instructor's policy on AI-assisted work.</p>""",
}
