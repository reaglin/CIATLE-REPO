# -*- coding: utf-8 -*-
"""Batch 300: drafts for CTS2312, CTS2312C, CTS2315, CTS2317C, CTS2322C, CTS2333, CTS2371C, CTS2376C, CTS2381, CTS2858.
    python scratchpad/b300/g.py   (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import (AI_LINUX, AI_SEC, ATTACK, CSF, IR, LINUXPLUS, NICE, O_ADMIN, O_SEC, O_SUPPORT, SECPLUS, TLCL, lo, off,  # noqa: E402
                    table, write)

CONV = "Florida's convention of 15 contact hours per credit."
FW = ('<li><a href="https://csrc.nist.gov/pubs/sp/800/41/r1/final">NIST SP 800-41 Rev. 1</a>, <em>Guidelines on Firewalls and Firewall '
      'Policy</em> (September 2009).</li>\n')
IDPS = ('<li><a href="https://csrc.nist.gov/pubs/sp/800/94/final">NIST SP 800-94</a>, <em>Guide to Intrusion Detection and Prevention '
        'Systems (IDPS)</em> (February 2007). NIST notes that its 2012 revision draft was retired and no replacement has been issued yet, so this '
        'is still the federal reference.</li>\n')
SP86 = ('<li><a href="https://csrc.nist.gov/pubs/sp/800/86/final">NIST SP 800-86</a>, <em>Guide to Integrating Forensic Techniques into '
        'Incident Response</em> (August 2006): old, but still the federal starting point for the forensic process.</li>\n')
SP145 = ('<li><a href="https://csrc.nist.gov/pubs/sp/800/145/final">NIST SP 800-145</a>, <em>The NIST Definition of Cloud Computing</em> '
         '(September 2011): the five essential characteristics, three service models and four deployment models.</li>\n')
SP144 = ('<li><a href="https://csrc.nist.gov/pubs/sp/800/144/final">NIST SP 800-144</a>, <em>Guidelines on Security and Privacy in Public '
         'Cloud Computing</em> (December 2011).</li>\n')
CCM = ('<li><a href="https://cloudsecurityalliance.org/research/cloud-controls-matrix">Cloud Controls Matrix (CCM)</a> from the Cloud Security '
       'Alliance: a framework of security controls for cloud computing.</li>\n')
CCSP = ('<li><a href="https://www.isc2.org/certifications/ccsp">ISC2 CCSP</a> (Certified Cloud Security Professional): six exam domains '
        '(cloud concepts, architecture and design; cloud data security; cloud platform and infrastructure security; cloud application '
        'security; cloud security operations; legal, risk and compliance) and five years of required work experience, so it is a goal for '
        'later in a career, not at the end of an associate degree.</li>\n')
CLOUDPLUS = ('<li><a href="https://www.comptia.org/en-us/certifications/cloud/">CompTIA Cloud+</a> (V4, exam CV0-004, launched September 24, '
             '2024; CompTIA estimates retirement in 2027).</li>\n')
SP125 = ('<li><a href="https://csrc.nist.gov/pubs/sp/800/125/final">NIST SP 800-125</a>, <em>Guide to Security for Full Virtualization '
         'Technologies</em> (January 2011).</li>\n')
VSPHERE = ('<li><a href="https://techdocs.broadcom.com/">Broadcom TechDocs</a>, which now publishes the VMware vSphere documentation '
           '(vSphere 9.1 at the time of writing).</li>\n')
RHCSA = ('<li><a href="https://www.redhat.com/en/services/certification/rhcsa">Red Hat Certified System Administrator (RHCSA)</a>, exam '
         'EX200: a hands-on exam whose tasks include partitions and logical volumes, file systems, scheduled jobs, network file systems, users '
         'and groups, and basic firewall and SELinux configuration.</li>\n')
SAMBA = ('<li><a href="https://www.samba.org/">Samba</a>, the open-source SMB and Active Directory implementation for Linux and UNIX that '
         'lets a Linux server share files with Windows clients.</li>\n')
OWASP = ('<li><a href="https://owasp.org/www-project-top-ten/">OWASP Top 10</a>: the most critical web application security risks (the 2025 '
         'list is current).</li>\n')
RFC8446 = ('<li><a href="https://www.rfc-editor.org/rfc/rfc8446">RFC 8446</a>, TLS 1.3: the protocol behind HTTPS and most other secure '
           'internet traffic.</li>\n')
O_FOR = ('<li>Digital forensics (O*NET <a href="https://www.onetonline.org/link/summary/15-1299.06">15-1299.06 Digital Forensics '
         'Analysts</a>). O*NET reports this specialism\'s wage and employment figures under the aggregate <em>Computer Occupations, All '
         'Other</em>, so they are not figures for forensics analysts alone.</li>\n')
AUTH = '''<h3>Authorisation</h3>
<p>Attack, scanning and forensic tools are used only on the systems the course provides, inside its rules. Unauthorised access is a crime
under federal law and Chapter 815 of the Florida Statutes.</p>
'''


def tab(inst, title, cr, hrs):
    return table([(inst, title, cr, hrs)])


# ================================================================ CTS2312
H = '''<h2>Course Description</h2>
<p>Only <strong>St. Petersburg College</strong> carries <strong>CTS2312 Cloud Security</strong> among Florida's public colleges and
universities, at 3 credits. Its description: <em>"This course covers topics in areas including key cloud concepts, architecture and design
with a focus on expertise in security for cloud-data, cloud platform and infrastructure, cloud applications and cloud security operations.
The curriculum covers the technical skills and abilities necessary to design, manage and secure data, applications and infrastructure in the
cloud. In addition, legal and compliance aspects of cloud usage will be discussed."</em> The prerequisite is CIS 2642C with a grade of C or
better.</p>
<p>The topic list follows the six domains of the ISC2 <strong>CCSP</strong> (Certified Cloud Security Professional) almost word for word,
so the course is a survey of cloud security as that body of knowledge frames it: identity and access, data protection, the shared
responsibility model, monitoring and incident response, continuity, and the legal and contractual side. SPC's Spring 2027 section is online
and runs eight weeks (March 22 to May 14, 2027).</p>
''' + lo([
    'Describe the security features and benefits of cloud computing.',
    'Use identity and access management (IAM) users, groups and roles, and recognise the different kinds of security credentials.',
    'Distinguish identity-based from resource-based policies for controlling access to cloud resources.',
    'Explain the methods for encrypting data at rest, in transit and in use, and how to secure network access to the cloud.',
    'Explain the shared responsibility model between cloud provider and customer.',
    'Describe how cloud computing changes risk management: logging and monitoring, incident response, and business continuity and disaster '
    'recovery in the cloud.',
    'Explain legal, compliance and privacy risks in the cloud: jurisdiction, audits, United States and international privacy and security '
    'laws, contracts and service level agreements (SLAs), and government cloud standards.',
], [
    'Commonly covers: hands-on labs in one public cloud provider\'s console (which provider depends on the section).',
    'Commonly covers: preparation toward a cloud security certification.',
], [
    'Cloud concepts, architecture and design.',
    'Identity and access management.',
    'Data security and encryption.',
    'Cloud platform, network and infrastructure security.',
    'Cloud application security.',
    'Security operations: logging, monitoring, incident response.',
    'Business continuity and disaster recovery.',
    'Legal, risk and compliance; contracts and SLAs.',
], [
    'Government cloud standards.',
    'Cloud security frameworks (CSA Cloud Controls Matrix).',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + SP145 + SP144 + CCM + CCSP + CLOUDPLUS + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SEC + O_ADMIN + NICE + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>St. Petersburg College's <a href="https://courses.spcollege.edu/description/CTS-2312/expopup">course description for CTS 2312</a>.</li>
<li>The prerequisite, <a href="/courses/CIS2642C">CIS2642C</a> Cloud Infrastructure and Services.</li>
<li>The same statewide subject with a lab suffix: <a href="/courses/CTS2312C">CTS2312C</a> Cloud Security (Polk State).</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('St. Petersburg College', 'Cloud Security', '3', '45 (estimated)') + '''
<p>St. Petersburg College carries it at 3 credits and does not publish weekly hours; 45 contact hours follows ''' + CONV + '''
Polk State teaches the same statewide subject as <a href="/courses/CTS2312C">CTS2312C</a> with a weekly lab (3 lecture + 1 lab hours).
The two share a statewide title and much of the CCSP wording but have different prerequisites, so check how credit moves between
them.</p>
''' + AI_SEC
write('CTS2312', 'Cloud Security', H, 3, 45,
      'CIS 2642C (Cloud Infrastructure and Services) with a grade of C or better, as St. Petersburg College, the only carrier, lists it.',
      dict(summary='One carrier, St. Petersburg College, 3 credits; no published hours.', hours_source='derived', derived_contact_hours=45,
           derivation=CONV, offerings=[off('SPC', 'St. Petersburg College', 'Cloud Security', 3, None,
                                           'Prerequisite CIS 2642C (C). Spring 2027 online, eight weeks.')]))

# ================================================================ CTS2312C
H = '''<h2>Course Description</h2>
<p>Only <strong>Polk State College</strong> carries <strong>CTS2312C Cloud Security</strong> among Florida's public colleges and
universities, at 3 credits with 3 lecture hours and 1 laboratory hour a week. Its description is one sentence: <em>"The curriculum covers the
technical skills and abilities necessary to design, manage, and secure data, applications, and infrastructure in the Cloud."</em> The
prerequisites are CTS 2192C and CTS 2320C. It sits in Polk State's Network Systems Engineering Technology A.S. (Infrastructure
Specialization) and its Network Infrastructure certificate.</p>
<p>That sentence is the ISC2 description of the CCSP (Certified Cloud Security Professional), so the course is framed by the same six
domains: cloud concepts and architecture, data security, platform and infrastructure security, application security, security operations,
and legal, risk and compliance. Polk publishes no outcomes for it; the outcomes below are what the description and that framework make
certain, and the optional ones are what a course of this kind commonly adds.</p>
''' + lo([
    'Design security for data, applications and infrastructure in the cloud.',
    'Manage and secure cloud data, applications and infrastructure.',
    'Explain the shared responsibility model between cloud provider and customer.',
], [
    'Commonly covers: identity and access management, encryption of data at rest and in transit, and cloud network security.',
    'Commonly covers: logging, monitoring and incident response in a cloud environment.',
    'Commonly covers: legal, compliance and privacy questions in the cloud.',
    'Commonly covers: lab work in a public cloud provider\'s console.',
], [
    'Cloud concepts and architecture.',
    'Cloud data security.',
    'Cloud platform and infrastructure security.',
    'Cloud application security.',
], [
    'Cloud security operations.',
    'Legal, risk and compliance.',
    'Cloud security frameworks (CSA Cloud Controls Matrix).',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + SP145 + SP144 + CCM + CCSP + CLOUDPLUS + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_ADMIN + O_SEC + NICE + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Polk State's catalogue entry for <a href="https://catalog.polk.edu/preview_course_nopop.php?catoid=54&amp;coid=88189">CTS 2312C</a>
(2025-26 catalogue).</li>
<li>The same statewide subject without the lab suffix: <a href="/courses/CTS2312">CTS2312</a> Cloud Security (St. Petersburg College),
whose published outcomes are a fuller list of what this subject covers.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('Polk State College', 'Cloud Security', '3', '60 (3 lecture + 1 lab hours a week)') + '''
<p>Polk State carries it at 3 credits with 3 lecture hours and 1 lab hour a week, 60 contact hours over a 15-week term. St. Petersburg
College teaches the same statewide subject as <a href="/courses/CTS2312">CTS2312</a> (no suffix) with a different prerequisite.</p>
''' + AI_SEC
write('CTS2312C', 'Cloud Security', H, 3, 60,
      'CTS 2192C and CTS 2320C, as Polk State College, the only carrier, lists them.',
      dict(summary='One carrier, Polk State College, 3 credits, 3 lecture + 1 lab hours a week.', hours_source='published', offerings=[
          off('PSC', 'Polk State College', 'Cloud Security', 3, 60, '3 lecture + 1 lab hours a week; prerequisites CTS 2192C and CTS 2320C.')]))

# ================================================================ CTS2315
H = '''<h2>Course Description</h2>
<p>Only <strong>Gulf Coast State College</strong> carries <strong>CTS2315 Intrusion Detection and Firewalls</strong> among Florida's public
colleges and universities, at 3 credits and 3 lecture hours a week, offered in spring. Its description: <em>"In this course, students take an
in-depth look at intrusion detection standards and techniques. This course is designed for the student and network administrator who need
to learn the basics of network firewall security. It covers installation techniques, discusses how to make an intelligent choice of firewall
technology, and presents firewall troubleshooting. It features hands-on experience and case projects that allow the student to practice
skills as they are learned."</em> The prerequisite is CTS 1120.</p>
<p>It is one of the courses Gulf Coast requires before its <a href="/courses/CTS2940">CTS2940</a> Cybersecurity Capstone. The Spring 2027
section is hybrid, part lecture and part online.</p>
''' + lo([
    'Explain intrusion detection standards and techniques.',
    'Choose a firewall technology to fit a network\'s needs and justify the choice.',
    'Install and configure a firewall.',
    'Troubleshoot a firewall.',
    'Apply these skills in hands-on exercises and case projects.',
], [
    'Commonly covers: writing and testing firewall rule sets and default-deny policies.',
    'Commonly covers: network- and host-based intrusion detection and prevention, signatures and anomaly detection.',
    'Commonly covers: reading IDS alerts and logs and separating true from false positives.',
    'Commonly covers: virtual private networks and proxy servers alongside firewalls.',
], [
    'Intrusion detection standards and techniques.',
    'Firewall types and technologies.',
    'Firewall installation and configuration.',
    'Firewall troubleshooting.',
], [
    'Intrusion prevention.',
    'Log analysis and alert handling.',
    'Attacker techniques (MITRE ATT&amp;CK).',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + FW + IDPS + ATTACK + SECPLUS + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SEC + O_ADMIN + O_SUPPORT + NICE + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Gulf Coast State College's <a href="https://www.gulfcoast.edu/catalog/current/courses/cts/index.html">CTS course list</a>.</li>
<li>The prerequisite subject: <a href="/courses/CTS1120">CTS1120</a> Fundamentals of Cybersecurity.</li>
<li>A related course on defending networks: <a href="/courses/CTS2314">CTS2314</a> Network Defense and Countermeasures.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('Gulf Coast State College', 'Intrusion Detection and Firewalls', '3', '45 (3 lecture hours a week)') + '''
<p>Gulf Coast carries it at 3 credits and 3 lecture hours a week, 45 contact hours, in spring only. The statewide title carries an
"(L)", but Gulf Coast lists no separate lab hours; the hands-on work happens within the lecture hours.</p>
''' + AUTH + AI_SEC
write('CTS2315', 'Intrusion Detection and Firewalls', H, 3, 45,
      'CTS 1120, as Gulf Coast State College, the only carrier, lists it. Offered in spring.',
      dict(summary='One carrier, Gulf Coast State College, 3 credits, 3 lecture hours.', hours_source='published', offerings=[
          off('GCSC', 'Gulf Coast State College', 'Intrusion Detection and Firewalls', 3, 45, 'Spring; prerequisite CTS 1120.')]))

# ================================================================ CTS2317C
H = '''<h2>Course Description</h2>
<p>Only <strong>Valencia College</strong> carries <strong>CTS2317C Advanced Network Security</strong> among Florida's public colleges and
universities, at 3 credits (2 lecture and 1 laboratory hour a week). Valencia's description: <em>"This course covers Network Defense and
Countermeasures and the fundamentals of defending networks, such as the layered defense and defense in depth strategies. The course
demonstrates the use of firewalls, ISA servers, VPNs, and IDS. The course also develops and examines risk analysis and security policies to
help build a secure network. The course deals with both Windows and Linux Operating Systems. The objective of this course is mapped to the
Security Certified Network Professional, Network and Defense Countermeasures exam."</em> The prerequisite is CIS 1354 or CTS 1120C; special
fee $66.</p>
<p>⚠ Two names in that description have aged. <strong>ISA Server</strong> is an older Microsoft firewall and proxy product that is no
longer sold, so expect current firewalls in its place; and the <strong>Security Certified Network Professional (SCNP)</strong> exam it maps
to is rarely seen today. Ask the instructor which certification, if any, the course now prepares for; CompTIA Security+ covers much of the
same ground. The statewide title for the number is <em>Advanced Security</em>.</p>
''' + lo([
    'Identify and handle security incidents.',
    'Prepare for and support business continuity.',
    'Establish, publish and enforce security policies, standards and procedures.',
    'Implement and monitor security for network perimeters.',
    'Identify threats to network devices and secure them.',
    'Apply security techniques for directory services and DNS.',
    'Use the tools and techniques available to identify security attacks and defences.',
    'Use a public key infrastructure (PKI).',
    'Explain access control technologies and mechanisms.',
], [
    'Commonly covers: risk analysis as the basis for security policy.',
    'Commonly covers: hardening both Windows and Linux hosts.',
], [
    'Layered defence and defence in depth.',
    'Firewalls, VPNs and intrusion detection systems.',
    'Risk analysis and security policy.',
    'Incident handling and business continuity.',
    'Directory services and DNS security.',
    'Public key infrastructure.',
    'Access control.',
], [
    'Windows and Linux security configuration.',
    'Attacker techniques (MITRE ATT&amp;CK).',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + FW + IDPS + IR + CSF + SECPLUS + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SEC + O_ADMIN + O_SUPPORT + NICE + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Valencia's catalogue page for its <a href="https://catalog.valenciacollege.edu/coursedescriptions/coursesoffered/cts/">CTS courses</a>.</li>
<li>The same statewide number without the lab suffix: <a href="/courses/CTS2317">CTS2317</a>, which other colleges use for different
security courses.</li>
<li>The prerequisite subject: <a href="/courses/CTS1120C">CTS1120C</a> Fundamentals of Information Security.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('Valencia College', 'Advanced Network Security', '3', '45 (2 lecture + 1 lab hours a week)') + '''
<p>Valencia carries it at 3 credits with 2 lecture hours and 1 lab hour a week, 45 contact hours over a 15-week term; special fee $66. The
state record spells the title <em>Advanced Networking Security</em>; the catalogue and syllabus say <em>Advanced Network Security</em>.
<a href="/courses/CTS2317">CTS2317</a> without the suffix is taught elsewhere under other titles, so do not assume the two are
interchangeable.</p>
''' + AUTH + AI_SEC
write('CTS2317C', 'Advanced Network Security', H, 3, 45,
      'CIS 1354 or CTS 1120C, as Valencia College, the only carrier, lists them. Special fee $66.',
      dict(summary='One carrier, Valencia College, 3 credits, 2 lecture + 1 lab hours a week.', hours_source='published', offerings=[
          off('VC', 'Valencia College', 'Advanced Network Security', 3, 45, '2 lecture + 1 lab hours a week; prerequisite CIS 1354 or CTS 1120C; '
              'special fee $66.')]))

# ================================================================ CTS2322C
H = '''<h2>Course Description</h2>
<p>Only <strong>Valencia College</strong> carries <strong>CTS2322C Red Hat Enterprise Linux</strong> among Florida's public colleges and
universities, at <strong>2 credits</strong> (2 lecture and 1 laboratory hour a week). Valencia's description: <em>"The course focuses on the
key tasks needed to become a full time Linux administrator. The curriculum examines Enterprise Linux functions including working with file
systems and disk partitioning, logical volume creation, SELinux (security enhanced Linux), various firewall implementations, and Red Hat
Linux Enterprise troubleshooting. The course labs are delivered using comprehensive, hands-on training that examines and solves real world
problems."</em> The prerequisite is CET 2660C; special fee $53. The Spring 2027 sections are online.</p>
<p>The task list matches the skills of Red Hat's <strong>RHCSA</strong> exam (EX200), a performance-based exam taken on a live system. The
statewide title for the number is <em>Linux System Administration II</em>.</p>
''' + lo([
    'Manage scheduled jobs on a Red Hat Enterprise Linux system.',
    'Access network file systems.',
    'Manage SELinux.',
    'Control the system firewall.',
    'Add disks, partitions and file systems.',
    'Create and manage logical volumes.',
    'Troubleshoot a Red Hat Enterprise Linux system.',
], [
    'Commonly covers: managing services with systemd and reading the system journal.',
    'Commonly covers: user, group and permission management at administrator level.',
    'Commonly covers: practice for the RHCSA exam.',
], [
    'File systems and disk partitioning.',
    'Logical volume management.',
    'SELinux.',
    'Firewall configuration.',
    'Scheduled jobs.',
    'Network file systems.',
    'Troubleshooting.',
], [
    'Services and the boot process.',
    'Containers on Red Hat Enterprise Linux.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + RHCSA + LINUXPLUS + TLCL + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_ADMIN + O_SEC + O_SUPPORT + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Valencia's catalogue page for its <a href="https://catalog.valenciacollege.edu/coursedescriptions/coursesoffered/cts/">CTS courses</a>.</li>
<li>The same statewide subject without the lab suffix: <a href="/courses/CTS2322">CTS2322</a> Linux Administration 2.</li>
<li>Valencia's Linux+ course: <a href="/courses/CTS2321C">CTS2321C</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('Valencia College', 'Red Hat Enterprise Linux', '2', '45 (2 lecture + 1 lab hours a week)') + '''
<p>Valencia carries it at 2 credits with 2 lecture hours and 1 lab hour a week, 45 contact hours over a 15-week term; special fee $53.
The 2-credit value is unusual for a CTS course: a student moving to a college that teaches <a href="/courses/CTS2322">CTS2322</a> at 3
credits may be asked to make up the difference.</p>
''' + AI_LINUX
write('CTS2322C', 'Red Hat Enterprise Linux', H, 2, 45,
      'CET 2660C, as Valencia College, the only public carrier, lists it. Special fee $53.',
      dict(summary='One public carrier, Valencia College, 2 credits, 2 lecture + 1 lab hours a week.', hours_source='published', offerings=[
          off('VC', 'Valencia College', 'Red Hat Enterprise Linux', 2, 45, '2 lecture + 1 lab hours a week; prerequisite CET 2660C; special fee $53.')]))

# ================================================================ CTS2333
H = '''<h2>Course Description</h2>
<p>Only <strong>Hillsborough College</strong> carries <strong>CTS2333 Linux Networking</strong> among Florida's public colleges and
universities, at 3 credits. Its 2026-27 catalogue description: <em>"This course covers the concepts and administration of networking services
on Linux systems. Topics include Windows network integration with SMB (Samba), DNS, email services and other common network services such as
DHCP, FTP, LDAP and NTP (network time protocol). Students will review basic network concepts such as network models and LANs, IPv4, IPv6 and
PPP. Students will also gain hands-on experience with basic network security, and network configuration and troubleshooting using common
network management tools."</em> The prerequisites are CTS 1305 and CTS 2322, with college-level reading and writing skills.</p>
<p>It appears in Hillsborough's network systems programme sheets, after the Linux administration courses. The statewide title for the
number is <em>Linux Networking Administration</em>.</p>
''' + lo([
    'Configure and administer network services on Linux: DNS, DHCP, email, FTP, LDAP and NTP.',
    'Integrate Linux with Windows networks using SMB (Samba).',
    'Explain network models, LANs, IPv4, IPv6 and PPP.',
    'Apply basic network security to Linux services.',
    'Configure and troubleshoot Linux networking with common network management tools.',
], [
    'Commonly covers: a web server alongside the services listed.',
    'Commonly covers: firewall rules on the Linux host.',
], [
    'Network models and LANs; IPv4 and IPv6.',
    'Samba and Windows integration.',
    'DNS and DHCP.',
    'Email services.',
    'FTP, LDAP and NTP.',
    'Network security basics.',
    'Network configuration and troubleshooting tools.',
], [
    'Web services.',
    'Host firewalls.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + SAMBA + LINUXPLUS + TLCL + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_ADMIN + O_SUPPORT + O_SEC + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The prerequisites: <a href="/courses/CTS1305">CTS1305</a> Introduction to Networking and <a href="/courses/CTS2322">CTS2322</a> Linux
Administration 2.</li>
<li>Hillsborough's first Linux administration course: <a href="/courses/CTS2301C">CTS2301C</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('Hillsborough College', 'Linux Networking', '3', '45 (estimated)') + '''
<p>Hillsborough carries it at 3 credits and does not publish weekly hours in its catalogue; 45 contact hours follows ''' + CONV + '''</p>
''' + AI_LINUX
write('CTS2333', 'Linux Networking', H, 3, 45,
      'CTS 1305 and CTS 2322, plus college-level reading and writing skills, as Hillsborough College, the only carrier, lists them.',
      dict(summary='One carrier, Hillsborough College, 3 credits; no published hours.', hours_source='derived', derived_contact_hours=45,
           derivation=CONV, offerings=[off('HC', 'Hillsborough College', 'Linux Networking', 3, None, 'Prerequisites CTS 1305 and CTS 2322.')]))

# ================================================================ CTS2371C
H = '''<h2>Course Description</h2>
<p>Only <strong>Seminole State College of Florida</strong> carries <strong>CTS2371C Virtual Infrastructure: Deployment, Security and
Analysis</strong> among Florida's public colleges and universities, at <strong>4 credits</strong>, offered fall, spring and summer. Its
description: <em>"This course focuses on the deployment, security and analysis of the VMware virtual infrastructure, including scripted
installations, advanced virtual switching for security, server monitoring for health and resource management, high availability
management, system backups and fault analysis."</em> The prerequisite is CTS 2370C or equivalent.</p>
<p>It is the second course of a VMware pair: <a href="/courses/CTS2370C">CTS2370C</a> installs and configures the virtual infrastructure,
and this course deploys, secures and analyses it. VMware is now owned by Broadcom, and its vSphere documentation is published on Broadcom's
site.</p>
''' + lo([
    'Deploy a virtual infrastructure using scripted installations.',
    'Configure advanced virtual switching to secure virtual networks.',
    'Monitor servers for health and resource management.',
    'Manage high availability.',
    'Back up virtual systems.',
    'Analyse and resolve faults.',
], [
    'Commonly covers: hardening the hypervisor and its management interface.',
    'Commonly covers: role-based access to the management platform.',
    'Commonly covers: performance charts and alarms.',
], [
    'Scripted installation.',
    'Advanced virtual switching and network security.',
    'Health and resource monitoring.',
    'High availability.',
    'Backup.',
    'Fault analysis.',
], [
    'Hypervisor hardening.',
    'Virtualisation security guidance (NIST SP 800-125).',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + VSPHERE + SP125 + CLOUDPLUS + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_ADMIN + O_SUPPORT + O_SEC + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Seminole State's catalogue entry for <a href="https://www.seminolestate.edu/catalog/courses/cts2371c">CTS2371C</a>.</li>
<li>The prerequisite: <a href="/courses/CTS2370C">CTS2370C</a> Virtual Infrastructure: Installation and Configuration.</li>
<li>The same statewide subject without the lab suffix: <a href="/courses/CTS2371">CTS2371</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('Seminole State College of Florida', 'Virtual Infrastructure: Deployment, Security and Analysis', '4', '60 (estimated)') + '''
<p>Seminole State carries it at 4 credits and does not publish weekly hours; 60 contact hours follows ''' + CONV + ''' The course
is taught on VMware specifically; the skills carry over to other hypervisors, but the product names and tools do not.</p>
''' + AI_LINUX.replace('at the Linux command line', 'in virtualisation work').replace(
    'a shell script and suggest why a service\nwill not start', 'a PowerCLI script and suggest why a host\nwill not join a cluster').replace(
    'options that differ between distributions and versions', 'settings that differ between product versions').replace(
    'check it against the <code>man</code> page, try it in a\nvirtual machine first', 'check it against the vendor documentation, try it in '
    'the lab first')
write('CTS2371C', 'Virtual Infrastructure: Deployment, Security and Analysis', H, 4, 60,
      'CTS 2370C or equivalent, as Seminole State College of Florida, the only carrier, lists it.',
      dict(summary='One carrier, Seminole State College of Florida, 4 credits; no published hours.', hours_source='derived',
           derived_contact_hours=60, derivation=CONV, offerings=[
               off('SSCF', 'Seminole State College of Florida', 'Virtual Infrastructure: Deployment, Security and Analysis', 4, None,
                   'Prerequisite CTS 2370C or equivalent; fall, spring, summer.')]))

# ================================================================ CTS2376C
H = '''<h2>Course Description</h2>
<p>Only <strong>Polk State College</strong> carries <strong>CTS2376C Firewall Services and Cybersecurity Essentials</strong> among
Florida's public colleges and universities, at 3 credits with 3 lecture hours and 1 laboratory hour a week. Its description: <em>"The student
deploys a variety of security methodologies and applies technologies and concepts used for implementing a secure network environment. This
course also provides general information related to installing, configuring, and managing firewalls for defense of enterprise network
architecture, and also incorporates theory and configuration steps for deploying the security, networking, threat-prevention, logging, and
reporting features of next generation firewall technologies."</em> The prerequisites are CET 1600C and CTS 1131C.</p>
<p>⚠ <strong>The statewide title names a different subject.</strong> The state record calls the number <em>Cloud Essentials and Network
Security</em>; Polk State, the only carrier, teaches next-generation firewalls and has no cloud content in its description. This guide
follows Polk's course. It sits in Polk State's Network Systems Engineering Technology A.S. (Infrastructure and Security specializations) and
its Network Security certificate.</p>
''' + lo([
    'Apply security methodologies and technologies to implement a secure network environment.',
    'Install, configure and manage firewalls to defend an enterprise network.',
    'Deploy the security, networking, threat-prevention, logging and reporting features of a next-generation firewall.',
], [
    'Commonly covers: application-aware rules, user identification and URL filtering on a next-generation firewall.',
    'Commonly covers: site-to-site and remote-access VPNs on the firewall.',
    'Commonly covers: one vendor\'s firewall platform and its training material.',
], [
    'Secure network design and security methodologies.',
    'Firewall installation, configuration and management.',
    'Next-generation firewall features: security policy, networking, threat prevention.',
    'Logging and reporting.',
], [
    'VPNs.',
    'Intrusion prevention on the firewall.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + FW + IDPS + SECPLUS + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_ADMIN + O_SEC + O_SUPPORT + NICE + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Polk State's catalogue entry for <a href="https://catalog.polk.edu/preview_course_nopop.php?catoid=54&amp;coid=88113">CTS 2376C</a>
(2025-26 catalogue).</li>
<li>Other firewall and network-defence courses in Florida: <a href="/courses/CTS2315">CTS2315</a> Intrusion Detection and Firewalls (Gulf
Coast) and <a href="/courses/CTS2314">CTS2314</a> Network Defense and Countermeasures.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('Polk State College', 'Firewall Services and Cybersecurity Essentials', '3', '60 (3 lecture + 1 lab hours a week)') + '''
<p>Polk State carries it at 3 credits with 3 lecture hours and 1 lab hour a week, 60 contact hours over a 15-week term. Because the
statewide title says <em>Cloud Essentials and Network Security</em>, a receiving institution reading only the state record may expect cloud
content; keep Polk's description to show what was taught.</p>
''' + AI_SEC
write('CTS2376C', 'Firewall Services and Cybersecurity Essentials', H, 3, 60,
      'CET 1600C and CTS 1131C, as Polk State College, the only carrier, lists them.',
      dict(summary='One carrier, Polk State College, 3 credits, 3 lecture + 1 lab hours a week; the statewide title names a cloud subject.',
           hours_source='published', offerings=[
               off('PSC', 'Polk State College', 'Firewall Services and Cybersecurity Essentials', 3, 60,
                   '3 lecture + 1 lab hours a week; prerequisites CET 1600C and CTS 1131C.')]))

# ================================================================ CTS2381
H = '''<h2>Course Description</h2>
<p>Only <strong>Tallahassee State College</strong> carries <strong>CTS2381 Computer Hacker Forensic Investigator</strong> among Florida's
public colleges and universities, at 3 credits and 3 contact hours a week, with an additional fee. Its description: <em>"This course is
designed to provide students with an advanced understanding of computer forensic investigation. Students will learn the process of
detecting hacking attacks and the process of extracting evidence that may be used to report the crime to legal authorities. Students will
also learn methods to conduct audits for preventing future attacks."</em> The prerequisite is CNT 2401.</p>
<p>The title is the name of EC-Council's <strong>Computer Hacking Forensic Investigator (CHFI)</strong> certification, which the course
appears to prepare for. It sits in Tallahassee State's Cybersecurity A.S., Cybersecurity Operations A.S. and Network Systems Technology
A.S., and its Network Security: Cyber Forensics certificate.</p>
<p>⚠ <strong>The statewide title names a different subject.</strong> The state record calls the number <em>Microsoft Windows
Workstations</em>; Tallahassee State teaches forensics. This guide follows Tallahassee State's course.</p>
''' + lo([
    'Explain the computer forensic investigation process.',
    'Detect the signs of a hacking attack.',
    'Extract evidence in a way that can support a report to legal authorities.',
    'Conduct audits that help prevent future attacks.',
], [
    'Commonly covers: chain of custody and documentation.',
    'Commonly covers: forensic imaging and hash verification.',
    'Commonly covers: Windows, Linux, network, email and mobile evidence.',
    'Commonly covers: preparation for the CHFI exam.',
], [
    'The forensic investigation process.',
    'Detecting hacking attacks.',
    'Evidence acquisition and handling.',
    'Reporting to legal authorities.',
    'Security audits.',
], [
    'Operating system and file system artifacts.',
    'Network and log forensics.',
    'Forensic tools.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + SP86 + IR + ATTACK + '''<li>EC-Council's Computer Hacking Forensic Investigator (CHFI) certification is described on eccouncil.org (its page
did not load for this guide, so no link is given).</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_FOR + O_SEC + NICE + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Tallahassee State's catalogue entry for <a href="https://catalog.tsc.fl.edu/preview_course_nopop.php?catoid=23&amp;coid=26964">CTS2381</a>.</li>
<li>The prerequisite: <a href="/courses/CNT2401">CNT2401</a> Introduction to Network Security.</li>
<li>Another associate-level forensics course in Florida: <a href="/courses/CIS2381C">CIS2381C</a> Computer Forensics and Incident
Response.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('Tallahassee State College', 'Computer Hacker Forensic Investigator', '3', '45 (3 contact hours a week)') + '''
<p>Tallahassee State carries it at 3 credits and 3 contact hours a week, 45 contact hours, with an additional fee. Because the statewide
title says <em>Microsoft Windows Workstations</em>, a receiving institution reading only the state record may expect a Windows course; keep
the catalogue description.</p>
''' + AUTH + AI_SEC
write('CTS2381', 'Computer Hacker Forensic Investigator', H, 3, 45,
      'CNT 2401, as Tallahassee State College, the only carrier, lists it. Additional fee.',
      dict(summary='One carrier, Tallahassee State College, 3 credits, 3 contact hours; the statewide title names a Windows subject.',
           hours_source='published', offerings=[
               off('TSC', 'Tallahassee State College', 'Computer Hacker Forensic Investigator', 3, 45, 'Prerequisite CNT 2401; additional fee.')]))

# ================================================================ CTS2858
H = '''<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>Santa Fe College</em> carries CTS2858 in Florida's public
colleges and universities, and the state record gives only its title, <em>Internet Security</em>, and 3 credits. No current Santa Fe
catalogue description or syllabus for it could be found, so the course may no longer be taught. This guide sets out what the record shows and
what a course of this kind commonly covers. Check with the college before relying on it.</div>
<p>The statewide course record (SCNS) lists <strong>CTS2858 Internet Security</strong> at Santa Fe College at 3 credits, lower division,
effective August 2014; the statewide title is the same. Santa Fe's current network security courses include
<a href="/courses/CTS2314">CTS2314</a> Network Defense and Countermeasures and <a href="/courses/CTS2318">CTS2318</a> Information Security
Risk Management; a student looking for security courses at Santa Fe should start there.</p>
''' + lo([
    'Explain the main threats to systems and data connected to the internet.',
    'Explain the controls used to protect internet-facing systems and traffic.',
], [
    'Commonly covers: encryption and TLS for web and email traffic.',
    'Commonly covers: web application risks such as those in the OWASP Top 10.',
    'Commonly covers: firewalls, proxies and VPNs at the network edge.',
    'Commonly covers: malware, phishing and social engineering.',
    'Commonly covers: authentication and access control for internet services.',
], [
    'Internet threats.',
    'Protective controls for internet-facing systems.',
], [
    'Encryption and TLS.',
    'Web application security.',
    'Firewalls, proxies and VPNs.',
    'Malware and phishing.',
    'Authentication.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + OWASP + RFC8446 + FW + SECPLUS + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SEC + O_SUPPORT + NICE + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Santa Fe's network security courses: <a href="/courses/CTS2314">CTS2314</a> and <a href="/courses/CTS2318">CTS2318</a>.</li>
<li>The usual first security course in Florida's colleges: <a href="/courses/CTS2120">CTS2120</a> Security Essentials.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('Santa Fe College', 'Internet Security', '3', '45 (estimated)') + '''
<p>The state record lists it at 3 credits; 45 contact hours follows ''' + CONV + ''' Santa Fe publishes no description, prerequisites or
hours for it, and none is given here.</p>
''' + AI_SEC
write('CTS2858', 'Internet Security', H, 3, 45,
      None,
      dict(summary='One carrier on the state record, Santa Fe College, 3 credits; no current description or syllabus found.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV, offerings=[
               off('SFC', 'Santa Fe College', 'Internet Security', 3, None, 'State record effective 2014-08; not found in the current catalogue.')]))
