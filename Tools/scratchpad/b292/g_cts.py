# -*- coding: utf-8 -*-
"""Batch 292: CTS0018 Cybersecurity Associate (600 h) and CTS0068 Cybersecurity Essentials (150 h), PSAV."""

CTS0018_SCHOOLS = [('ECTC', 'Emerald Coast Technical College'), ('GSTC', 'George Stone Technical College'),
                   ('ITECH', 'Immokalee Technical College'), ('LMLTC', 'Lively Technical College'),
                   ('LTC', 'Lake Technical College'), ('MTC', 'Marion Technical College'),
                   ('MTI', 'Manatee Technical College'), ('OTCSC', 'Orange Technical College – South Campus'),
                   ('RLTC', 'Locklin Technical College'), ('SCTI', 'Suncoast Technical College'),
                   ('WHTC', 'Florida Panhandle Technical College'), ('WMTC', 'McFatter Technical College'),
                   ('WTI', 'Withlacoochee Technical College')]
CTS0068_SCHOOLS = [('ATC', 'Atlantic Technical College'), ('LMLTC', 'Lively Technical College'),
                   ('SDTC', 'South Dade Technical College'), ('WHTC', 'Florida Panhandle Technical College')]


def table(rows, hours):
    body = '\n'.join('<tr><td>%s</td><td>%d clock hours</td></tr>' % (n, hours) for _, n in rows)
    return ('<table class="table table-sm">\n<thead><tr><th>Technical college</th><th>Hours</th></tr></thead>\n<tbody>\n%s\n'
            '</tbody></table>\n' % body)


CTS0018 = {
    'title': 'Cybersecurity Associate (Applied Cybersecurity, OCP A)',
    'credits': 0, 'contact_hours': 600,
    'prerequisites': ("None by course. It is OCP A, the first course, of the Applied Cybersecurity clock-hour career certificate. Because the "
                      "programme runs 450 hours or more, Rule 6A-10.040 F.A.C. requires students to reach the state's basic-skills levels in "
                      "mathematics and reading/language before completing it (students with disabilities may be exempted). Technical colleges set "
                      "their own admission steps."),
    'html': """<h2>Course Description</h2>
<p><strong>CTS0018 Cybersecurity Associate</strong> is a <strong>600-clock-hour</strong> postsecondary career course taught at thirteen
Florida technical colleges. It is <strong>Occupational Completion Point (OCP) A</strong> of Florida's <strong>Applied Cybersecurity</strong>
career certificate (programme 0511100302, federal CIP 11.1003), and every student in the programme takes it first. To finish the
certificate a student completes CTS0018 and then <strong>one</strong> 150-hour OCP B specialist course: CTS0019 Information Security Manager,
CTS0021 Data Security Specialist, CTS0060 Software Security Specialist, CTS0085 Web Security Specialist or CTS0089 Information Security
Administrator, for <strong>750 hours</strong> in all.</p>
<p>The state framework describes the programme's content as <em>"foundational knowledge and skills in computer and network security,
security vulnerabilities, attack mechanisms and techniques, intrusion detection and prevention, cryptographic systems, system hardening,
risk identification, incidence response, penetration testing, key management, access control, and recovery."</em> CTS0018 carries most of
that foundation: computer hardware and operating systems, networking (the OSI and TCP/IP models), security concepts, attacks, cryptography
and PKI, intrusion detection, hardening, risk and vulnerability assessment, penetration-testing concepts and incident response.</p>
<p>Clock-hour courses earn no college credit; the measure is hours of instruction, and the course's standards are the same at every
technical college. The framework's course standards were updated for 2026-27, and the 2026-27 listing also adds a new 300-hour course,
CTS0010 Cybersecurity Foundations, whose place in the programme structure was not shown when this guide was written.</p>
<h2>Learning Outcomes</h2>
<h3>Required Outcomes</h3>
<p>From the framework's standards for CTS0018:</p>
<ul class="list-group list-group-flush">
<li class="list-group-item">Identify computer components and their functions, and use common operating systems and software.</li>
<li class="list-group-item">Explain the OSI and TCP/IP models and the services and protocols at each layer; use computer networks and describe WAN connection types.</li>
<li class="list-group-item">Explain cybersecurity's terminology, origins, trends, culture and legal and ethical issues, and the national agencies and initiatives involved.</li>
<li class="list-group-item">Describe common vulnerabilities, attack mechanisms, intruders and their motives, including social engineering.</li>
<li class="list-group-item">Explain cryptographic algorithms, digital signatures, certificates, steganography and Public Key Infrastructure management.</li>
<li class="list-group-item">Apply authentication methods and access-control models, and secure remote access, media and physical spaces.</li>
<li class="list-group-item">Configure hosts and network devices securely and harden systems against intrusion; secure key network services.</li>
<li class="list-group-item">Describe host- and network-based intrusion detection, port scanning and traffic monitoring, firewalls and intrusion prevention.</li>
<li class="list-group-item">Explain virtualization and its particular vulnerabilities.</li>
<li class="list-group-item">Assess vulnerabilities and risk, explain penetration testing methods and reporting, and describe the incident-response life cycle.</li>
</ul>
<h3>Optional Outcomes</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Prepare for an entry-level industry certification (commonly CompTIA Security+; check which certifications your college offers).</li>
<li class="list-group-item">Describe the security challenges of emerging technologies, and the basics of programming languages and microprocessors.</li>
</ul>
<h2>Major Topics</h2>
<h3>Required Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Computer hardware, operating systems and productivity software.</li>
<li class="list-group-item">Networking: OSI and TCP/IP models, protocols, WAN connections.</li>
<li class="list-group-item">Security concepts, design principles, threats, attacks and social engineering.</li>
<li class="list-group-item">Cryptography, digital signatures, certificates, PKI and key life cycles.</li>
<li class="list-group-item">Authentication and access control; remote access; physical and media security.</li>
<li class="list-group-item">System and network hardening; intrusion detection and prevention; firewalls.</li>
<li class="list-group-item">Virtualization security.</li>
<li class="list-group-item">Vulnerability and risk assessment; penetration testing; incident response.</li>
<li class="list-group-item">Legal and ethical issues; workplace roles and employability.</li>
</ul>
<h3>Optional Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Emerging technologies; programming awareness.</li>
</ul>
<h2>Resources &amp; Tools</h2>
<ul>
<li>A lab of virtual machines and network equipment for hardening, scanning and intrusion-detection exercises.</li>
<li><a href="https://niccs.cisa.gov/tools/nice-framework">NICE Workforce Framework for Cybersecurity</a> (CISA): the national map of cybersecurity work roles and their skills.</li>
<li><a href="https://www.nist.gov/cyberframework">NIST Cybersecurity Framework 2.0</a> and <a href="https://csrc.nist.gov/pubs/sp/800/61/r3/final">NIST SP 800-61 Rev. 3</a> (incident response).</li>
<li><a href="https://www.comptia.org/en-us/certifications/security/">CompTIA Security+</a> and <a href="https://www.professormesser.com/">Professor Messer</a>'s free Security+ videos.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
<li>The framework ties the course to <strong>Computer Network Support Specialists</strong> (O*NET <a href="https://www.onetonline.org/link/summary/15-1231.00">15-1231.00</a>).</li>
<li>With the OCP B specialist course, experience and certification: security analyst work (O*NET <a href="https://www.onetonline.org/link/summary/15-1212.00">15-1212.00 Information Security Analysts</a>).</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
""" + table(CTS0018_SCHOOLS, 600) + """<p>All thirteen carry it at 600 clock hours, the framework's figure. It is taught at technical colleges only; no state
college or university carries the number.</p>
<h3>Programme structure</h3>
<table class="table table-sm">
<thead><tr><th>OCP</th><th>Course</th><th>Hours</th></tr></thead>
<tbody>
<tr><td>A</td><td>CTS0018 Cybersecurity Associate</td><td>600</td></tr>
<tr><td>B (one of)</td><td>CTS0019 Information Security Manager · CTS0021 Data Security Specialist · CTS0060 Software Security Specialist · CTS0085 Web Security Specialist · CTS0089 Information Security Administrator</td><td>150</td></tr>
</tbody></table>
<h3>Credit toward a degree</h3>
<p>Clock hours are not college credit. Some state colleges award credit toward an A.S. in a networking or cybersecurity field for a
completed career certificate or for industry certifications under statewide articulation agreements; ask the receiving college what it
accepts before you enrol.</p>
<h2>AI Integration (Optional)</h2>
<p>Security tools increasingly use AI to flag unusual traffic and summarise alerts, and attackers use it to write phishing and malware.
Learn to check what an AI tool reports against the logs and packet captures, never put real credentials or an employer's data into a
public AI tool, and follow your instructor's policy on AI-assisted work.</p>""",
}

CTS0068 = {
    'title': 'Cybersecurity Essentials (Applied Information Technology, OCP H)',
    'credits': 0, 'contact_hours': 150,
    'prerequisites': ("Within the Applied Information Technology career certificate it follows OCP A (OTA0040 Information Technology Assistant, "
                      "150 hours) and OCP B (CTS0072 IT & Web Systems, 300 hours). The programme runs 450 hours or more, so Rule 6A-10.040 "
                      "F.A.C. basic-skills levels apply to its completion."),
    'html': """<h2>Course Description</h2>
<p><strong>CTS0068 Cybersecurity Essentials</strong> is a <strong>150-clock-hour</strong> postsecondary career course taught at four Florida
technical colleges. It is <strong>OCP H</strong>, one of six final options, in Florida's <strong>Applied Information Technology</strong>
career certificate (programme 0511010302, federal CIP 11.0103). A student completes OCP A (OTA0040 Information Technology Assistant,
150 hours) and OCP B (CTS0072 IT &amp; Web Systems, 300 hours), then chooses one 150-hour final course: CTS0063 Database Essentials,
CTS0030 Programming Fundamentals, CTS0073 Web Development Fundamentals, CTS0075 Multimedia Systems, CTS0025 Computer Networking or this
one, for <strong>600 hours</strong> in all. The framework's 2027-and-beyond version of the programme keeps the same structure.</p>
<p>So CTS0068 is a student's first concentrated security course after general IT foundations: terminology and history, malicious code,
attacks, authentication and access control, the secure administration of email, internet, directory, file-transfer and wireless
services, cryptography, PKI and certificate life cycles, and intrusion detection. It is shorter and broader than
<a href="/courses/CTS0018">CTS0018 Cybersecurity Associate</a> (600 hours), the first course of the dedicated Applied Cybersecurity
certificate.</p>
<h2>Learning Outcomes</h2>
<h3>Required Outcomes</h3>
<p>From the framework's standards for CTS0068:</p>
<ul class="list-group list-group-flush">
<li class="list-group-item">Explain cybersecurity's terminology, history, culture and trends.</li>
<li class="list-group-item">Recognise types of malicious code and attacks, and specify actions that reduce vulnerability and risk.</li>
<li class="list-group-item">Differentiate access-control models and compare methods of authentication.</li>
<li class="list-group-item">Administer remote access, email, internet, directory, file-transfer and wireless services securely, and manage vulnerabilities.</li>
<li class="list-group-item">Identify kinds of cryptographic algorithms and explain how cryptography and digital signatures provide security services.</li>
<li class="list-group-item">Explain PKI, key management and certificate life cycles.</li>
<li class="list-group-item">Compare types of intrusion detection in terms of implementation and configuration.</li>
</ul>
<h3>Optional Outcomes</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Commonly covered: begin preparing for an entry-level security certification.</li>
</ul>
<h2>Major Topics</h2>
<h3>Required Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Security terminology, history and trends.</li>
<li class="list-group-item">Malicious code and attacks; mitigation.</li>
<li class="list-group-item">Access control and authentication.</li>
<li class="list-group-item">Securing remote access, email, web, directory, file transfer and wireless.</li>
<li class="list-group-item">Cryptography, digital signatures, PKI and certificates.</li>
<li class="list-group-item">Intrusion detection.</li>
</ul>
<h2>Resources &amp; Tools</h2>
<ul>
<li>Virtual machines for safe practice with security tools.</li>
<li><a href="https://niccs.cisa.gov/tools/nice-framework">NICE Workforce Framework for Cybersecurity</a> (CISA).</li>
<li><a href="https://www.professormesser.com/">Professor Messer</a>: free CompTIA A+, Network+ and Security+ training videos.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
<li>Entry-level IT support with security responsibilities (O*NET <a href="https://www.onetonline.org/link/summary/15-1232.00">15-1232.00 Computer User Support Specialists</a>).</li>
<li>Continuing into the Applied Cybersecurity certificate (<a href="/courses/CTS0018">CTS0018</a>) or a college A.S. leads toward network and security roles.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
""" + table(CTS0068_SCHOOLS, 150) + """<p>All four carry it at 150 clock hours, the framework's figure. It is taught at technical colleges only.</p>
<h3>Programme structure</h3>
<table class="table table-sm">
<thead><tr><th>OCP</th><th>Course</th><th>Hours</th></tr></thead>
<tbody>
<tr><td>A</td><td>OTA0040 Information Technology Assistant</td><td>150</td></tr>
<tr><td>B</td><td>CTS0072 IT &amp; Web Systems</td><td>300</td></tr>
<tr><td>C–H (one of)</td><td>CTS0063 Database Essentials · CTS0030 Programming Fundamentals · CTS0073 Web Development Fundamentals · CTS0075 Multimedia Systems · CTS0025 Computer Networking · <strong>CTS0068 Cybersecurity Essentials</strong></td><td>150</td></tr>
</tbody></table>
<h3>Credit toward a degree</h3>
<p>Clock hours are not college credit. Ask a state college whether it awards credit toward an A.S. for the completed certificate or for
an industry certification you earn.</p>
<h2>AI Integration (Optional)</h2>
<p>AI chat tools can explain a security concept or a log entry quickly, but they can also be wrong with confidence. Confirm what they
say against your course materials and the tool's own documentation, never paste passwords or real company data into them, and follow
your instructor's policy on AI-assisted work.</p>""",
}
