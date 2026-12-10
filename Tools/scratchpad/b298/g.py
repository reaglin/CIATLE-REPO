# -*- coding: utf-8 -*-
"""Batch 298: drafts for CET2685, CET2685C, CET2830C, CET2890, CET2894.   python scratchpad/b298/g.py (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import (AI_SEC, ATTACK, CSF, IR, NICE, O_ADMIN, O_SEC, O_SUPPORT, SECPLUS, lo, off, table, write)  # noqa: E402

CONV = "Florida's convention of 15 contact hours per credit for a lecture course."
CONVC = "Florida's convention of 60 contact hours for a 3-credit integrated lecture-and-laboratory (C) course."
FW = ('<li><a href="https://csrc.nist.gov/pubs/sp/800/41/r1/final">NIST SP 800-41 Rev. 1</a>, <em>Guidelines on Firewalls and Firewall '
      'Policy</em> (September 2009).</li>\n')
IDPS = ('<li><a href="https://csrc.nist.gov/pubs/sp/800/94/final">NIST SP 800-94</a>, <em>Guide to Intrusion Detection and Prevention Systems '
        '(IDPS)</em> (February 2007). It is old, and NIST says so: its 2012 revision draft was retired and no replacement has been issued, '
        'so read it for the concepts, not the products.</li>\n')
CCDC = ('<li><a href="https://ccdc.io/">National Collegiate Cyber Defense Competition (NCCDC)</a>: the national team competition in which '
        'students defend a working network against a live red team.</li>\n')
CISCO_NOTE = ('<p>⚠ <strong>Which Cisco certification?</strong> Cisco retired the CCNA Security exam (210-260) in February 2020 and folded '
              'security fundamentals into the single CCNA exam (200-301). Today a "Cisco Certified Specialist" title is earned by passing one '
              'professional-level exam, such as the security core exam of CCNP Security. Course text written before 2020 may still point at '
              'CCNA Security. Ask the college which exam, if any, the course now prepares for.</p>\n')


def tab(inst, title, cr, hrs):
    return table([(inst, title, cr, hrs)])


# ================================================================ CET2685
H = '''<h2>Course Description</h2>
<p>Only <strong>St. Petersburg College</strong> carries <strong>CET2685 Implementing Cisco Network Security</strong> among Florida's public
colleges and universities, at 3 credits. The college's description: <em>"This course is designed to provide students with classroom and
laboratory experience to achieve professional certification as a Cisco Certified Specialist. Instruction includes identifying hacking methods
and network security threats, device hardening, event logging, authentication, authorization, and accounting (AAA), Intrusion Prevention
Systems (IPS), cryptography, Virtual Private Networks (VPNs), Internet Protocol Security (IPSec), and integration of hardware firewalls."</em>
The statewide title is <em>Managing Cisco Network Security</em>: the same subject.</p>
<p>It follows the CCNA sequence. The prerequisite is <a href="/courses/CET2615">CET2615</a> (Enterprise Networking, Security, and
Automation, the third CCNA course) with a grade of C or better, or a CCNA certification. St. Petersburg's Fall 2026 section ran online in an
eight-week session.</p>
''' + CISCO_NOTE + lo([
    'Explain the steps attackers use to footprint a network and compromise devices, and describe the major types of network attack.',
    'Identify the methods and technologies that mitigate each type of attack.',
    'Harden network devices and configure Secure Shell (SSH) for administrative access.',
    'Use event logging and identify Cisco log severity levels.',
    'Configure authentication, authorization and accounting (AAA) with an authentication server to control login and command authorization.',
    'Configure, test and verify an intrusion prevention system (IPS) in an integrated network security design.',
    'Configure, test and verify a VPN, including IPsec between Cisco routers.',
    'Configure, test and verify a hardware firewall in an integrated network security design.',
], [
    'Commonly covers: zone-based policy firewalls and access control lists.',
    'Commonly covers: Layer 2 security on switches (port security, DHCP snooping).',
    'Commonly covers: preparation for a current Cisco security exam, where the college names one.',
], [
    'Network threats and attack methods.',
    'Device hardening and secure administrative access (SSH).',
    'Event logging and syslog severity levels.',
    'AAA and authentication servers.',
    'Intrusion prevention systems.',
    'Cryptography, VPNs and IPsec.',
    'Hardware firewalls.',
], [
    'Access control lists.',
    'Switch (Layer 2) security.',
    'Security design for a whole network topology.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Cisco networking equipment or a simulator (Cisco Packet Tracer or a virtual lab) for the configuration labs.</li>
''' + FW + IDPS + SECPLUS + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_ADMIN + O_SEC + O_SUPPORT + NICE + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The same subject under other Florida numbers: <a href="/courses/CET2685C">CET2685C</a> (Northwest Florida State),
<a href="/courses/CET2614C">CET2614C</a> Cisco CCNA Security (Pensacola State) and <a href="/courses/CTS2664">CTS2664</a> Router and Switch
Security.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('St. Petersburg College', 'Implementing Cisco Network Security', '3', 'not published') + '''
<p>St. Petersburg College does not publish contact hours for it; the guide's 45 hours is derived from ''' + CONV + ''' The description promises
laboratory experience, but the number has no C or L suffix and St. Petersburg runs it online, so expect the labs to be virtual or simulated.
Ask before you register if you need hands-on time with physical equipment.</p>
<h3>Transfer</h3>
<p>It is a lower-division technical course for an A.S. or a certificate. It may count as an elective toward a related bachelor's degree, but do
not expect it to replace a university's network security course without review.</p>
''' + AI_SEC
write('CET2685', 'Implementing Cisco Network Security', H, 3, 45,
      'CET 2615 (Enterprise Networking, Security, and Automation, the third CCNA course) with a grade of C or better, or a CCNA '
      'certification. St. Petersburg College is the only carrier.',
      dict(summary='One carrier, St. Petersburg College, 3 credits; no published contact hours.', hours_source='derived',
           derived_contact_hours=45, derivation=CONV, offerings=[
               off('SPC', 'St. Petersburg College', 'Implementing Cisco Network Security', 3, None,
                   'Fall 2026 section online, 8 weeks. Prerequisite CET 2615 (grade C) or CCNA certification.')]))

# ================================================================ CET2685C
H = '''<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>Northwest Florida State College</em> carries CET2685C in
Florida's public colleges and universities, and the state record gives only its title, <em>Fundamentals of Network Security</em>, and 3
credits. The college's current online catalogue has no entry for it. This guide sets out what the record shows and what a course of this
kind commonly covers. Check with the college before relying on it.</div>
<p>The statewide course record (SCNS) lists <strong>CET2685C Fundamentals of Network Security</strong> at Northwest Florida State College
from August 2011, at 3 credits, with no end date. The statewide title of the number is <em>Managing Cisco Network Security</em>, the
subject <a href="/courses/CET2685">CET2685</a> teaches at St. Petersburg College.</p>
<p>⚠ <strong>The college's own catalogue points elsewhere.</strong> Northwest Florida State's 2026-27 catalogue does not list CET2685C. It
teaches the subject the title names under <a href="/courses/CET2660">CET2660</a> <em>Network Security</em> (3 credits, fall; prerequisites
CTS 1134 and CET 2179C, grade C), which also prepares for CompTIA Security+, and follows it with <a href="/courses/CET2892C">CET2892C</a>
<em>Advanced Network Security</em>. A student looking for network security at Northwest Florida State should start there and ask the
college whether CET2685C is still offered.</p>
''' + lo([
    'Explain the basic goals of network security: confidentiality, integrity and availability.',
    'Identify common threats and attacks against a network.',
    'Describe the main defences: firewalls, access control, VPNs and intrusion detection.',
], [
    'Commonly covers: securing routers and switches, in the Cisco style the statewide title names.',
    'Commonly covers: CompTIA Security+ objectives.',
    'Commonly covers: security policy and risk management.',
], [
    'Network security principles.',
    'Threats, vulnerabilities and attacks.',
    'Firewalls, access control, VPNs and intrusion detection.',
], [
    'Device hardening.',
    'Authentication and AAA.',
    'Cryptography basics.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + SECPLUS + FW + CSF + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SUPPORT + O_SEC + O_ADMIN + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Northwest Florida State's catalogue entry for <a href="https://catalog.nwfsc.edu/courses/CET2660">CET2660 Network Security</a>, the
course it teaches now.</li>
<li>The same subject under other Florida numbers: <a href="/courses/CET2660">CET2660</a> (Lake-Sumter, Daytona State, Northwest Florida
State), <a href="/courses/CET2685">CET2685</a> (St. Petersburg, the Cisco version) and <a href="/courses/CTS2120C">CTS2120C</a> Security+.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('Northwest Florida State College', 'Fundamentals of Network Security', '3', 'not published') + '''
<p>No contact hours are published; the guide's 60 hours is derived from ''' + CONVC + ''' Older transcripts from Northwest Florida State may
carry CET2685C for network security work the college now records as CET2660.</p>
''' + AI_SEC
write('CET2685C', 'Fundamentals of Network Security', H, 3, 60,
      'Not published. Northwest Florida State College is the only carrier, and its current catalogue does not list this course; its network '
      'security course now is CET 2660 (prerequisites CTS 1134 and CET 2179C, grade C). Ask the college before registering.',
      dict(summary='One carrier, Northwest Florida State College, 3 credits; not in its current catalogue.', hours_source='derived',
           derived_contact_hours=60, derivation=CONVC, offerings=[
               off('NWFSC', 'Northwest Florida State College', 'Fundamentals of Network Security', 3, None,
                   'On the state record since August 2011; not in the 2026-27 catalogue.')]))

# ================================================================ CET2830C
H = '''<h2>Course Description</h2>
<p>Only <strong>Valencia College</strong> carries <strong>CET2830C Information Security</strong> among Florida's public colleges and
universities, at 3 credits (2 lecture and 2 laboratory hours a week). Valencia's description: <em>"This course provides an overview of
information security. This is a hands-on course designed to prepare students for the challenges facing network security. Students will
learn information security terminology, principles of security, and basic types of intrusions. Students are also introduced to various ways
to secure systems that store, process, and transport information."</em> Special fee $53. The statewide title is <em>Information
Assurance</em>: the same subject.</p>
<p>It comes after <a href="/courses/CET2660C">CET2660C</a> (Valencia's <em>Linux Networking and Security</em>) and
<a href="/courses/CET2792C">CET2792C</a> <em>Installing and Configuring Windows Server</em>, and it opens Valencia's security sequence:
<a href="/courses/CET2892C">CET2892C</a> Ethical Hacking requires it, and so does Valencia's networking internship.</p>
''' + lo([
    'Assess the need for security penetration testing.',
    'Perform network enumeration and inventory network devices.',
    'Protect a network by disabling nonessential services and patching operating systems.',
    'Launch exploits against discovered vulnerabilities in a lab.',
    'Assess the inherent risk in systems connected to the World Wide Web.',
    'Deploy cryptographic tools and technologies.',
    'Establish policies for security management and physical security.',
], [
    'Commonly covers: CompTIA Security+ objectives.',
    'Commonly covers: open-source security utilities in a Linux lab.',
], [
    'Information security terminology and principles.',
    'Types of intrusion and attack.',
    'Enumeration and network inventory.',
    'Patching and hardening.',
    'Exploitation in a lab.',
    'Web-connected risk.',
    'Cryptography tools.',
    'Security management and physical security policy.',
], [
    'Security frameworks (NIST CSF).',
    'Attacker techniques (MITRE ATT&amp;CK).',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + SECPLUS + CSF + ATTACK + '''<li>A lab of virtual machines (Windows Server and Linux) to scan, attack and harden.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SEC + O_SUPPORT + O_ADMIN + NICE + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The same kind of course under other Florida numbers: <a href="/courses/CET2660">CET2660</a> Network Security Fundamentals,
<a href="/courses/CTS2120C">CTS2120C</a> Security+ and <a href="/courses/CET2661C">CET2661C</a> Computer and Network Security.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('Valencia College', 'Information Security', '3', '60 (2 lecture + 2 lab hours a week)') + '''
<p>Valencia carries it at 3 credits with 2 lecture and 2 laboratory hours a week, 60 contact hours over a 15-week term. Spring 2027 sections
run online.</p>
<h3>Authorisation</h3>
<p>The course has students run exploits. Do that only against the lab systems the course provides: unauthorised access is a crime under
federal law and Chapter 815 of the Florida Statutes, whatever the intent.</p>
''' + AI_SEC
write('CET2830C', 'Information Security', H, 3, 60,
      'CET 2660C (Linux Networking and Security) and CET 2792C (Installing and Configuring Windows Server), as Valencia College, the only '
      'carrier, lists them. Special fee $53.',
      dict(summary='One carrier, Valencia College, 3 credits, 2 lecture + 2 lab hours a week.', hours_source='published', offerings=[
          off('VC', 'Valencia College', 'Information Security', 3, 60, '2 lecture + 2 lab hours a week; special fee $53.')]))

# ================================================================ CET2890
H = '''<h2>Course Description</h2>
<p>Only <strong>State College of Florida, Manatee-Sarasota</strong> carries <strong>CET2890 Network Infrastructure Security</strong>
(no suffix) among Florida's public colleges and universities, at 3 credits, in its A.S. programmes. The 2026-27 catalogue: <em>"This course
provides a comprehensive analysis of a wide breadth of network security technologies that could be deployed to harden a network
infrastructure against various attacks. The course covers the installation, and security configurations of various network devices
including switches, access points, routers, proxy servers, firewalls, intrusion detection systems, intrusion prevention systems and other
security and network appliances at different layers of the OSI model."</em> The statewide title is <em>Network Security</em>.</p>
<p>Prerequisites are <a href="/courses/CET1600">CET1600</a> Networking Fundamentals and <a href="/courses/CIS1355">CIS1355</a>, with
<a href="/courses/CET1610">CET1610</a> (Switching, Routing, and Wireless Essentials) strongly recommended.</p>
<p>⚠ <strong>Do not confuse it with <a href="/courses/CET2890C">CET2890C</a></strong>, the lab form of the same statewide number, which
three other colleges use for different courses: Valencia's <em>Advanced Cybersecurity Operations</em>, Eastern Florida's
<em>Cybersecurity</em> and Pensacola State's <em>Network Defense and Countermeasures</em>.</p>
''' + lo([
    'Explain how each layer of the OSI model can be attacked and defended.',
    'Install and securely configure switches and wireless access points.',
    'Install and securely configure routers.',
    'Configure proxy servers and firewalls to control traffic.',
    'Deploy and tune intrusion detection and intrusion prevention systems.',
    'Select security technologies to harden a network infrastructure against a given attack.',
], [
    'Commonly covers: VPNs and secure remote access.',
    'Commonly covers: network segmentation (VLANs) and access control lists.',
    'Commonly covers: logging and monitoring of network devices.',
], [
    'Threats at each OSI layer.',
    'Switch and access point security.',
    'Router security.',
    'Proxy servers.',
    'Firewalls.',
    'Intrusion detection and prevention.',
    'Other security appliances.',
], [
    'VPNs.',
    'Segmentation and access control lists.',
    'Network monitoring.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + FW + IDPS + SECPLUS + '''<li>Network equipment or a virtual lab (routers, switches, a firewall and an IDS/IPS such as Snort or Suricata).</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_ADMIN + O_SEC + O_SUPPORT + NICE + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>State College of Florida's catalogue entry: <a href="https://catalog.scf.edu/preview_course_nopop.php?catoid=20&amp;coid=32189">CET 2890
Network Infrastructure Security</a> (2026-27).</li>
<li>The same subject under other Florida numbers: <a href="/courses/CET2890C">CET2890C</a>, <a href="/courses/CTS2314C">CTS2314C</a> Network
Defense and Countermeasures and <a href="/courses/CET2892C">CET2892C</a> Advanced Network Security.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('State College of Florida, Manatee-Sarasota', 'Network Infrastructure Security', '3', 'not published') + '''
<p>State College of Florida carries it at 3 credits in its A.S. programmes. Its catalogue does not publish contact hours; the guide's 45 hours
is derived from ''' + CONV + '''</p>
<h3>Transfer</h3>
<p>It is an A.S. course. A college using CET2890C will see a different suffix, and its course may be a different subject, so send the
description and syllabus if you transfer.</p>
''' + AI_SEC
write('CET2890', 'Network Infrastructure Security', H, 3, 45,
      'CET 1600 (Networking Fundamentals) and CIS 1355; CET 1610 strongly recommended, as State College of Florida, the only carrier, lists '
      'them. Not the same course as CET 2890C at other colleges.',
      dict(summary='One carrier, State College of Florida, 3 credits; no published contact hours.', hours_source='derived',
           derived_contact_hours=45, derivation=CONV, offerings=[
               off('SCFMS', 'State College of Florida, Manatee-Sarasota', 'Network Infrastructure Security', 3, None, 'A.S. course.')]))

# ================================================================ CET2894
H = '''<h2>Course Description</h2>
<p>Only <strong>Eastern Florida State College</strong> carries <strong>CET2894 Capstone in Cybersecurity</strong> (no suffix) among
Florida's public colleges and universities, at 3 credits. The 2026-27 catalogue: <em>"The objective of this course is to sharpen the
student's cyber defense skills by preparing for and participating in cyber defense competitions. This capstone course builds on the
background from other foundation courses in cybersecurity and utilizes team-based consulting projects to provide students with
methodologies and hands-on experiments for diagnosing and solving real-world cybersecurity and information assurance problems. Students will
inventory a live network, conduct assessments and needs analysis, harden information systems, monitor the network infrastructure, detect and
thwart attacks, respond to incidents, and prepare reports."</em> The statewide title is <em>Projects in Cyber Security: Capstone Course</em>:
the same subject.</p>
<p>The prerequisite is Eastern Florida's <a href="/courses/CET2890C">CET2890C</a> <em>Cybersecurity</em> with a grade of C or better (the
catalogue prints it as "CETC 2890", Eastern Florida's way of writing a C-suffix course). That course in turn requires CTS 1321, CTS 1383
and CTS 2120C, so the capstone comes at the end of the programme.</p>
<p>It is a capstone, not a lecture course: much of the grade comes from team work on a live network and from written reports, and the
competition preparation follows the format of the collegiate cyber defense competitions, where a student team keeps a business network
running while a red team attacks it.</p>
''' + lo([
    'Inventory a live network and document its systems and services.',
    'Conduct a security assessment and needs analysis.',
    'Harden information systems.',
    'Monitor the network infrastructure.',
    'Detect and stop attacks.',
    'Respond to security incidents.',
    'Prepare professional reports of findings and actions.',
    'Work as part of a team on a consulting-style project.',
], [
    'Commonly covers: competing in a regional cyber defense competition (participation depends on the college and the year).',
    'Commonly covers: business tasks ("injects") completed under time pressure during a defence exercise.',
], [
    'Network inventory and documentation.',
    'Assessment and needs analysis.',
    'System hardening.',
    'Monitoring and detection.',
    'Incident response.',
    'Reporting.',
    'Teamwork and project methods.',
], [
    'Competition rules and preparation.',
    'Attacker techniques (MITRE ATT&amp;CK).',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + CCDC + IR + CSF + ATTACK + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SEC + O_ADMIN + O_SUPPORT + NICE + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Eastern Florida State's catalogue page for its <a href="https://catalog.easternflorida.edu/course-descriptions-information/cet/">CET
courses</a> (2026-27).</li>
<li>Other Florida capstones in the subject: <a href="/courses/CET2894C">CET2894C</a> (Valencia, the lab form of the same statewide
number) and <a href="/courses/CTS2940">CTS2940</a> Cybersecurity Capstone.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('Eastern Florida State College', 'Capstone in Cybersecurity', '3', 'not published') + '''
<p>Eastern Florida does not publish contact hours for it; the guide's 45 hours is derived from ''' + CONV + ''' Valencia carries the same
statewide subject as <a href="/courses/CET2894C">CET2894C</a> (3 credits, 2 lecture and 2 laboratory hours a week): one subject filed
two ways.</p>
<h3>Authorisation</h3>
<p>Defensive and offensive work happens only on the networks the course or the competition provides, inside its rules. Unauthorised access is
a crime under federal law and Chapter 815 of the Florida Statutes.</p>
''' + AI_SEC
write('CET2894', 'Capstone in Cybersecurity', H, 3, 45,
      'CET 2890C (Cybersecurity) with a grade of C or better, as Eastern Florida State College, the only carrier, lists it; CET 2890C itself '
      'requires CTS 1321, CTS 1383 and CTS 2120C. Taken at the end of the programme.',
      dict(summary='One carrier, Eastern Florida State College, 3 credits; no published contact hours.', hours_source='derived',
           derived_contact_hours=45, derivation=CONV, offerings=[
               off('EFSC', 'Eastern Florida State College', 'Capstone in Cybersecurity', 3, None,
                   'Prerequisite CET 2890C, grade C.')]))
