# -*- coding: utf-8 -*-
"""Batch 296: drafts for CTS1314, CTS2127, CTS2301, CTS2311, CTS2371.   python scratchpad/b296/g_a.py (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import (AI_LINUX, AI_SEC, ATTACK, CSF, LINUXPLUS, NICE, O_ADMIN, O_MGR, O_SEC, O_SUPPORT, SECPLUS, TLCL, lo, off,  # noqa: E402
                    table, write)

CONV = "Florida's convention of 15 contact hours per credit for a lecture course."

# ================================================================ CTS1314
H = '''<h2>Course Description</h2>
<p><strong>CTS1314 Network Defense and Countermeasures</strong> is a first course in defending a network: firewalls, intrusion detection,
VPNs, system hardening and the security policy that ties them together. Two public colleges carry it, both at 3 credits:
<strong>St. Petersburg College</strong> and <strong>Florida SouthWestern State College</strong> (which titles it <em>Network Defense and
Countermeasures I</em>; its state record dates from August 2026). Both take it after a Security+-level course.</p>
<p>St. Petersburg's description: <em>"This course will explore concepts of network defense and countermeasures as well as hardware and
software required to design, configure and implement secure networks. Security topics covered in this course include firewalls, Intrusion
Detection Systems (IDS), Virtual Private Networks (VPN) and policy creation using applicable operating system software, Transmission Control
Protocol/Internet Protocol (TCP/IP) packet/signature analysis, and overall system hardening against exploits. Hands-on instruction will
include installing the network defense mechanisms and countermeasure applications."</em> Students use software to collect, monitor and audit
activity, analyse threats and intrusions, and weigh which security policy gives the most protection at an acceptable level of business
risk.</p>
<p>Florida SouthWestern's syllabus describes the course as <em>"the methods needed to provide protection of digital business assets along with
detection and response to cyber threats,"</em> using threat intelligence, with the focus on building <em>"a comprehensive network defense
system."</em> Its objectives add the cyber kill chain, recent and historic attacks, database security and endpoint security for Windows,
Linux, mobile and Internet of Things devices.</p>
''' + lo([
    'Explain common network attacks and the stages of an attack.',
    'Design, configure and implement firewalls, intrusion detection and VPNs to protect a network.',
    'Harden operating systems and network devices against known exploits.',
    'Collect, monitor and analyse network traffic and logs to detect threats and intrusions.',
    'Write or evaluate a security policy that balances protection against business risk.',
], [
    'Florida SouthWestern: use the cyber kill chain to trace the stages of an attack, and study recent and historic attacks.',
    'Florida SouthWestern: use threat intelligence to anticipate threats; secure databases and endpoints (Windows, Linux, mobile, IoT).',
    'St. Petersburg: analyse TCP/IP packets and intrusion signatures.',
], [
    'Network attacks and defence strategies.',
    'Firewalls and packet filtering.',
    'Intrusion detection and prevention systems.',
    'Virtual private networks.',
    'System and device hardening.',
    'Monitoring, logging and auditing.',
    'Security policy and acceptable risk.',
], [
    'The cyber kill chain and threat intelligence.',
    'Endpoint security, including mobile and IoT devices.',
    'Database and application security.',
    'Packet and signature analysis.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + CSF + ATTACK + '''<li>Lockheed Martin's <a href="https://www.lockheedmartin.com/en-us/capabilities/cyber/cyber-kill-chain.html">Cyber Kill Chain</a>,
the attack model Florida SouthWestern's objectives name.</li>
''' + SECPLUS + '''<li>A lab of virtual machines with a firewall, an intrusion detection system and a packet analyser.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SEC + O_ADMIN + NICE + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The same subject under other Florida numbers: <a href="/courses/CTS2314">CTS2314</a> carries the same statewide title at five colleges,
<a href="/courses/CTS2314C">CTS2314C</a> is its laboratory form, and <a href="/courses/CTS2123">CTS2123</a> is Tallahassee State's <em>Network
Defense and Countermeasures</em>.</li>
<li>Carriers' own pages: <a href="https://courses.spcollege.edu/description/CTS-1314/expopup">St. Petersburg College's description of CTS 1314</a>.
Florida SouthWestern's syllabi are in its public Simple Syllabus library.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Florida SouthWestern State College', 'Network Defense and Countermeasures I', '3', 'not published'),
    ('St. Petersburg College', 'Network Defense and Countermeasures', '3', 'not published'),
]) + '''
<p>Both carry it at 3 credits. Neither publishes contact hours; the guide's 45 is derived from ''' + CONV + ''' Prerequisites: St. Petersburg,
CTS 1120 (Security+ / cybersecurity fundamentals); Florida SouthWestern, CTS 2120 with a grade of C or better.</p>
<h3>Transfer</h3>
<p>CTS1314 is a workforce (A.S.) course. The same subject runs at the 2000 level as CTS2314 elsewhere; a student moving between colleges
should ask whether the receiving college counts CTS1314 in place of its own CTS2314 or CTS2314C.</p>
''' + AI_SEC
write('CTS1314', 'Network Defense and Countermeasures', H, 3, 45,
      'St. Petersburg College: CTS 1120 (cybersecurity fundamentals / Security+). Florida SouthWestern State College: CTS 2120 with a grade of '
      'C or better. Both expect networking and Security+-level knowledge first.',
      dict(summary='Two carriers, both 3 credits; no published contact hours.', hours_source='derived', derived_contact_hours=45,
           derivation=CONV, offerings=[
               off('FSWSC', 'Florida SouthWestern State College', 'Network Defense and Countermeasures I', 3, None,
                   'Prerequisite CTS 2120 (C). State record effective August 2026.'),
               off('SPC', 'St. Petersburg College', 'Network Defense and Countermeasures', 3, None, 'Prerequisite CTS 1120.')]))

# ================================================================ CTS2127
H = '''<h2>Course Description</h2>
<p><strong>CTS2127</strong> carries the statewide title <em>Certified Information Systems Security Professional (CISSP)</em>, after
ISC2's management-level security certification. Two public colleges carry it, both at 3 credits: <strong>Northwest Florida State College</strong>,
under the statewide title, and <strong>Chipola College</strong>, as <em>Advanced Network Security</em>.</p>
<p>Northwest Florida State's description: <em>"This course covers security topics from a management perspective to include, security and
risk management, asset security, security architecture and engineering, communication and network security, identity and access
management, security assessment and testing, security operations, and software development security. This course will prepare students for
management level security responsibilities."</em> Those are the eight domains of the CISSP exam outline, and the college says the course
prepares students for the CISSP exam. It runs in spring, 3 lecture hours a week, after CET 2660.</p>
<p>Chipola's description: <em>"a study of advanced information system security concepts, including those of the ten network security
domains. By the completion of this course, you will be able to design access controls, assess and manage risks, and manage operational and
physical security to support organizational missions."</em> It adds hardware and software reliability, physical threats, virus protection,
systems recovery and encryption. (The current CISSP outline has eight domains, not ten.)</p>
<div class="alert alert-info"><strong>You will not be a CISSP when you finish this course.</strong> ISC2 requires at least <strong>five
years</strong> of cumulative, full-time paid work in two or more of the eight domains. A bachelor's or master's degree in a related field, or
one credential from ISC2's approved list (which includes CompTIA Security+ and CySA+ and Cisco CCNA), can count for one of those years.
Someone who passes the exam without the experience becomes an <strong>Associate of ISC2</strong> and has six years to earn it.</div>
''' + lo([
    'Explain security and risk management: governance, policy, risk assessment, legal and ethical issues.',
    'Classify and protect information assets.',
    'Describe secure architecture and engineering, including cryptography and physical security.',
    'Explain communication and network security.',
    'Design identity and access management and access controls.',
    'Describe security assessment and testing, security operations (including incident response and recovery) and secure software development.',
], [
    'Northwest Florida State: prepare for the CISSP exam.',
    'Chipola: assess system reliability, physical threats, virus protection and systems recovery.',
    'Commonly covered: plan a career path toward the CISSP experience requirement.',
], [
    'Security and risk management.',
    'Asset security.',
    'Security architecture and engineering; cryptography.',
    'Communication and network security.',
    'Identity and access management.',
    'Security assessment and testing.',
    'Security operations; business continuity and disaster recovery.',
    'Software development security.',
], [
    'Physical and environmental security.',
    'Malware protection.',
    'Security management frameworks and laws.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://www.isc2.org/certifications/cissp">ISC2 CISSP</a> and its <a href="https://www.isc2.org/certifications/cissp/cissp-experience-requirements">experience
requirements</a> (five years; the eight domains; the Associate of ISC2 route).</li>
''' + CSF + NICE + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SEC + O_MGR + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The same subject under other Florida numbers: <a href="/courses/CTS3128C">CTS3128C</a> <em>CISSP</em> at Broward (4 credits) and
<a href="/courses/CTS2317">CTS2317</a> (Miami Dade and FSCJ once taught CISSP under it).</li>
<li>What comes first at Northwest Florida State: <a href="/courses/CET2660">CET2660</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Chipola College', 'Advanced Network Security', '3', 'not published (two 75-minute meetings a week in Spring 2027)'),
    ('Northwest Florida State College', 'Certified Information Systems Security Professional (CISSP)', '3', '3 lecture hours a week; spring'),
]) + '''
<p>Both carry it at 3 credits; 45 contact hours is Northwest Florida State's 3 lecture hours a week over a term. Chipola's description is
older in shape (ten domains) and does not name the exam; ask whether a section follows the current CISSP outline.</p>
<h3>Transfer</h3>
<p>A workforce (A.S.) course; it may count as an elective in a cybersecurity B.A.S. Ask the receiving college before relying on it.</p>
''' + AI_SEC
write('CTS2127', 'Certified Information Systems Security Professional (CISSP)', H, 3, 45,
      'Northwest Florida State College: CET 2660 (network security fundamentals); basic computer and keyboarding skills strongly recommended. '
      'Chipola College: not published. The CISSP certification itself needs five years of work experience (ISC2); the course does not.',
      dict(summary='Two carriers, both 3 credits.', hours_source='mixed', derived_contact_hours=45,
           derivation="Northwest Florida State lists 3 lecture hours a week; 15 a credit.", offerings=[
               off('CC', 'Chipola College', 'Advanced Network Security', 3, None, 'Description names ten security domains.'),
               off('NWFSC', 'Northwest Florida State College', 'Certified Information Systems Security Professional (CISSP)', 3, 45,
                   'Spring; prerequisite CET 2660; CISSP exam preparation.')]))

# ================================================================ CTS2301
H = '''<h2>Course Description</h2>
<p><strong>CTS2301</strong> carries the statewide title <em>Linux Network File System and Automounter</em>, but <strong>neither college that
carries it teaches that narrow subject</strong>: both teach general Linux system administration. The two carriers, both at 3 credits, are
<strong>Palm Beach State College</strong> (<em>Linux Fundamentals</em>) and <strong>Tallahassee State College</strong> (<em>Linux
Administration</em>).</p>
<p>Palm Beach State's description: <em>"This course will provide students with the skills to install Linux, utilize the shell, configure
hardware, manage users, utilize the file system, configure network services, setup remote access, manage system resources, write shell
scripts, configure printing, back up and restore files, and troubleshoot Linux."</em> Its syllabus objectives include scheduling jobs with
<code>cron</code> and <code>at</code>, SSH remote access, compressing and backing up with <code>tar</code> and <code>gzip</code>, regular
expressions, process priority and the desktop environment. It is a first Linux course (corequisite CGS 1100).</p>
<p>Tallahassee State's description: <em>"Topics include system administration concepts, system installation and configuration. Additional topics
include understanding the Linux file system, configuring basic system hardware and services, managing user accounts, basic system security and
backups. Major Linux variants will also be covered."</em> It is a second course, after CTS 2321, in the Cybersecurity Operations A.S.</p>
''' + lo([
    'Install a Linux distribution and configure hardware and basic services.',
    'Work in the shell: navigate and manage the file system, files and permissions.',
    'Create and manage users and groups.',
    'Configure networking and remote access.',
    'Back up and restore files.',
    'Apply basic system security.',
], [
    'Palm Beach State: write shell scripts, schedule jobs with cron and at, use regular expressions, manage processes, configure printing.',
    'Tallahassee State: compare major Linux distributions.',
    'Commonly covered: share file systems over a network with NFS and mount them on demand (the subject the statewide title names).',
], [
    'Installation and the boot process.',
    'The shell and command-line tools.',
    'The Linux file system and permissions.',
    'Users and groups.',
    'Networking and remote access (SSH).',
    'Backup and restore.',
    'Basic security.',
], [
    'Shell scripting and scheduling.',
    'Processes and system resources.',
    'Network services: printing, web, FTP, email.',
    'NFS and the automounter.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + LINUXPLUS + TLCL + '''<li>A Linux virtual machine on which to install, break and repair a system safely.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_ADMIN + O_SUPPORT + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The same subject under other Florida numbers: <a href="/courses/CTS2301C">CTS2301C</a> <em>Linux Administration I</em> at Hillsborough,
whose description Tallahassee State's repeats; <a href="/courses/CTS2321">CTS2321</a> (Linux system administration, eight colleges);
<a href="/courses/CTS1106">CTS1106</a> and <a href="/courses/CTS2106">CTS2106</a> (introductions to UNIX/Linux).</li>
<li>What follows at Hillsborough: <a href="/courses/CTS2322">CTS2322</a> and <a href="/courses/CTS2333">CTS2333</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Palm Beach State College', 'Linux Fundamentals', '3', 'not published; a first course (corequisite CGS 1100)'),
    ('Tallahassee State College', 'Linux Administration', '3', '3 contact hours a week; after CTS 2321'),
]) + '''
<p>Both carry it at 3 credits; 45 contact hours is Tallahassee State's 3 hours a week over a term.</p>
<h3>Which course you are in</h3>
<p>At Palm Beach State this is where Linux starts; at Tallahassee State it follows an introductory course. Neither teaches only NFS and the
automounter, whatever the statewide title says, so a transfer evaluator reading the title may misjudge the course: carry the syllabus.</p>
''' + AI_LINUX
write('CTS2301', 'Linux Fundamentals / Linux Administration', H, 3, 45,
      'Palm Beach State College: corequisite CGS 1100 (a first Linux course). Tallahassee State College: CTS 2321 first (its introduction to '
      'Linux). The statewide title, Linux Network File System and Automounter, does not describe either college\'s course.',
      dict(summary='Two carriers, both 3 credits; the statewide title names a narrower subject than either teaches.', hours_source='mixed',
           derived_contact_hours=45, derivation='Tallahassee State lists 3 contact hours a week; 15 a credit.', offerings=[
               off('PBSC', 'Palm Beach State College', 'Linux Fundamentals', 3, None, 'Corequisite CGS 1100.'),
               off('TSC', 'Tallahassee State College', 'Linux Administration', 3, 45, 'Prerequisite CTS 2321; Cybersecurity Operations A.S.')]))

# ================================================================ CTS2311
H = '''<h2>Course Description</h2>
<p><strong>CTS2311</strong> carries the statewide title <em>Linux System Security</em>: securing Linux servers. Two colleges hold it on the
state record: <strong>Hillsborough College</strong> (<em>Linux Security</em>, 3 credits) and <strong>Daytona State College</strong>
(<em>Linux Networking and Security</em>, 4 credits, on the record since 2003). <strong>Daytona State's 2026-27 catalogue does not list
CTS2311</strong>, so in practice Hillsborough is where it is taught; check with Daytona State before planning on it there.</p>
<p>Hillsborough's description: <em>"This course covers the concepts and administration of system and network security on Linux systems.
Students will gain the skills needed to protect Linux servers from various types of threats. Students will understand, plan and implement
security on Linux servers including developing security policies, local system security, network security, monitoring systems and networks,
basic firewall setup and the use of various security related tools (e.g., PAM, sudo)."</em> College-level reading and writing are required.</p>
''' + lo([
    'Develop a security policy for a Linux server.',
    'Secure the local system: accounts, authentication (PAM), privilege (sudo), file permissions.',
    'Secure network services and set up a basic host firewall.',
    'Monitor systems and networks and read the logs.',
    'Use security tools to assess and protect a Linux server.',
], [
    'Commonly covered: apply a published hardening baseline such as a CIS Benchmark.',
    'Commonly covered: mandatory access control (SELinux or AppArmor) and SSH key management.',
    'Daytona State (as recorded): Linux networking alongside security, at 4 credits.',
], [
    'Security policy.',
    'Accounts, authentication and PAM.',
    'sudo and privilege management.',
    'File system permissions.',
    'Network security and host firewalls.',
    'Monitoring and logging.',
    'Security tools.',
], [
    'Hardening benchmarks.',
    'SELinux and AppArmor.',
    'Intrusion detection on the host.',
    'Linux network services.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://www.cisecurity.org/cis-benchmarks">CIS Benchmarks</a>: vendor-neutral secure-configuration guides, including for Linux
distributions.</li>
''' + LINUXPLUS + TLCL + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_ADMIN + O_SEC + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Hillsborough's Linux sequence: <a href="/courses/CTS1106">CTS1106</a>, <a href="/courses/CTS2301C">CTS2301C</a>,
<a href="/courses/CTS2322">CTS2322</a> and <a href="/courses/CTS2333">CTS2333</a> <em>Linux Networking</em>.</li>
<li>Linux administration elsewhere: <a href="/courses/CTS2321">CTS2321</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Daytona State College', 'Linux Networking and Security', '<strong>4</strong> (state record)', 'not published; not in the 2026-27 catalogue'),
    ('Hillsborough College', 'Linux Security', '3', 'not published'),
]) + '''
<p>The guide uses Hillsborough's 3 credits; its 45 contact hours are derived from ''' + CONV + '''</p>
''' + AI_LINUX
write('CTS2311', 'Linux Security', H, 3, 45,
      'Hillsborough College: college-level reading and writing; in practice taken after its Linux administration courses. Daytona State College '
      'lists CTS2311 on the state record (4 credits) but not in its 2026-27 catalogue: check before planning on it there.',
      dict(summary='Hillsborough 3 credits; Daytona State 4 on the state record but absent from its 2026-27 catalogue.', hours_source='derived',
           derived_contact_hours=45, derivation=CONV, offerings=[
               off('DSC', 'Daytona State College', 'Linux Networking and Security', 4, None, 'Not in the 2026-27 catalogue.'),
               off('HC', 'Hillsborough College', 'Linux Security', 3, None, '')]))

# ================================================================ CTS2371
H = '''<h2>Course Description</h2>
<p><strong>CTS2371 Virtual Infrastructure: Deployment, Security, and Analysis</strong> is a second course in virtualisation and cloud
infrastructure. Two colleges carry it on the state record: <strong>Florida State College at Jacksonville</strong> (4 credits, 60 contact
hours) and <strong>Eastern Florida State College</strong> (<em>Virtual Computing – Deployment, Security, and Analysis (VMware)</em>,
3 credits). ⚠ FSCJ's own catalogue system marks the course <strong>inactive</strong>, and no Eastern Florida description was found, so ask
either college whether it still runs.</p>
<p>FSCJ's description: <em>"In this course, students learn about the deployment, security, and analysis of a virtual infrastructure. This
course will show students the required technology essentials across all domains-including server, storage, networking, applications, and
databases-to help develop a strong understanding of virtualization and cloud computing technologies."</em> It follows CTS 2370C <em>Virtual
Infrastructure: Installation and Configuration</em> (grade C or higher). Its outline gives most time to the virtualised data centre, cloud
infrastructure and management, and virtual switching, with units on cloud security, high availability and fault analysis.</p>
''' + lo([
    'Describe the classic and the virtualised data centre and the move to cloud computing.',
    'Configure a virtual infrastructure: hosts, scripts, server commands and security.',
    'Configure virtual switches and networking in the virtual data centre.',
    'Monitor a virtual infrastructure.',
    'Configure high availability, resource scheduling, backup and update management.',
    'Analyse faults in virtual infrastructure components.',
], [
    'Eastern Florida (by its title): work in VMware vSphere.',
    'Commonly covered: secure hypervisors and guests against virtualisation-specific threats.',
], [
    'Introduction to the cloud (FSCJ outline, 2 hours).',
    'Classic data centre (4).',
    'Virtualised data centre (16).',
    'Cloud security (4).',
    'Cloud infrastructure and management (10).',
    'vSwitches and virtual networking (10).',
    'High availability (6).',
    'Fault analysis (8).',
], [
    'Distributed resource scheduling and consolidated backup.',
    'Update management and patching.',
    'Cloud service models and providers.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>FSCJ's listed text: Kris Jamsa, <em>Cloud Computing</em> (Jones &amp; Bartlett Learning), with current VMware academic material.</li>
<li><a href="https://csrc.nist.gov/pubs/sp/800/125/final">NIST SP 800-125</a>, <em>Guide to Security for Full Virtualization Technologies</em>
(January 2011): old but still the federal reference on hypervisor security.</li>
<li><a href="https://www.comptia.org/en-us/certifications/cloud/">CompTIA Cloud+</a> (V4, exam CV0-004, launched September 24, 2024; CompTIA
recommends 2–3 years' experience as a systems administrator or cloud engineer).</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_ADMIN + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The course before it: <a href="/courses/CTS2370C">CTS2370C</a> (FSCJ, Seminole State) and <a href="/courses/CTS2370">CTS2370</a> (Gulf
Coast, St. Petersburg, Eastern Florida, Florida SouthWestern).</li>
<li>Cloud services: <a href="/courses/CTS2375">CTS2375</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Eastern Florida State College', 'Virtual Computing – Deployment, Security, and Analysis (VMware)', '3', 'not published'),
    ('Florida State College at Jacksonville', 'Virtual Infrastructure: Deployment, Security, and Analysis (Cloud)', '<strong>4</strong>',
     '60 (marked inactive in FSCJ\'s catalogue system)'),
]) + '''
<p>The guide uses FSCJ's published 4 credits and 60 contact hours, the only published figures. Eastern Florida carries it at 3 credits.</p>
''' + AI_SEC
write('CTS2371', 'Virtual Infrastructure: Deployment, Security, and Analysis (Cloud)', H, 4, 60,
      'FSCJ: CTS 2370C Virtual Infrastructure: Installation and Configuration, grade C or higher. Eastern Florida State College: not published. '
      'FSCJ marks the course inactive in its catalogue system; ask whether it still runs.',
      dict(summary='FSCJ 4 credits / 60 hours (inactive in its catalogue); Eastern Florida 3 credits.', hours_source='published', offerings=[
          off('EFSC', 'Eastern Florida State College', 'Virtual Computing – Deployment, Security, and Analysis (VMware)', 3, None, ''),
          off('FSCJ', 'Florida State College at Jacksonville', 'Virtual Infrastructure: Deployment, Security, and Analysis (Cloud)', 4, 60,
              'Prerequisite CTS 2370C (C). Inactive in FSCJ\'s catalogue system.')]))
