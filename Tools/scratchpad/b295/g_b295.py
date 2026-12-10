# -*- coding: utf-8 -*-
"""Batch 295: write drafts for CTS1111, CTS1134C, CTS2106, CTS2314C, CTS2317 (Linux and network security).
    python scratchpad/b295/g_b295.py   (from Tools/)"""
import json

CONV_L = "Florida's convention of 15 contact hours per credit for a lecture course."
CONV_C = "Florida's convention of 60 contact hours for a 3-credit combined lecture-and-laboratory (C) course."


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


ONET_ADMIN = ('<li>Network and computer systems administration (O*NET <a href="https://www.onetonline.org/link/summary/15-1244.00">15-1244.00 '
              'Network and Computer Systems Administrators</a>).</li>\n'
              '<li>Network support and help-desk work, a common first job (O*NET <a href="https://www.onetonline.org/link/summary/15-1231.00">'
              '15-1231.00 Computer Network Support Specialists</a>).</li>')
ONET_SEC = ('<li>Security analysis and security operations, usually after experience in support or administration (O*NET '
            '<a href="https://www.onetonline.org/link/summary/15-1212.00">15-1212.00 Information Security Analysts</a>).</li>\n'
            '<li><a href="https://niccs.cisa.gov/tools/nice-framework">NICE Workforce Framework for Cybersecurity</a> (CISA): the work roles in '
            'cybersecurity and the knowledge and skills each needs.</li>')
ONET_PEN = ('<li>Penetration testing (O*NET <a href="https://www.onetonline.org/link/summary/15-1299.04">15-1299.04 Penetration Testers</a>). '
            'O*NET reports this specialism\'s wage and employment figures under the aggregate <em>Computer Occupations, All Other</em>, so '
            'they are not figures for penetration testers alone.</li>')

AI_LINUX = '''<h2>AI Integration (Optional)</h2>
<p>AI assistants are useful at the Linux command line: they explain what an unfamiliar command or option does, draft a shell script and
suggest why a service will not start. They are also confidently wrong about options that differ between distributions and versions, and a
generated command can delete files or open a system to the network. Read every command before running it, check it against the
<code>man</code> page, try it in a virtual machine first, never paste real passwords, keys or an employer's configuration files into an AI
tool, and follow your instructor's policy on AI-assisted work. Certification exams are taken without AI help.</p>'''

AI_NET = '''<h2>AI Integration (Optional)</h2>
<p>AI assistants are good at explaining a protocol, checking a subnetting answer step by step and suggesting why a ping fails, and they
are often confidently wrong about the exact command syntax of a particular device or software version. Check every command against the
device's own help or documentation before running it, never paste real configurations, passwords or addresses from an employer's network
into an AI tool, and follow your instructor's policy on AI-assisted work. Certification exams are taken without AI help, so make sure you
can subnet and troubleshoot on your own.</p>'''

AI_SEC = '''<h2>AI Integration (Optional)</h2>
<p>AI tools now sit on both sides of network security: defenders use them to summarise alerts and logs and draft firewall rules or
policies, and attackers use them to write convincing phishing and automate reconnaissance. A generated rule, policy or exploit can look right
and still be wrong, so test it in the lab before trusting it. Do not paste real passwords, keys, logs or company data into an AI tool, test
only systems you are authorised to test (unauthorised access is a crime under federal law and Chapter 815 of the Florida Statutes), and follow
your instructor's policy on AI-assisted work.</p>'''

# ================================================================ CTS1111
H1111 = '''<h2>Course Description</h2>
<p><strong>CTS1111</strong> carries the statewide title <em>Linux+</em>, after CompTIA's Linux+ certification. Three public colleges carry it:
Chipola, Gulf Coast State and Miami Dade, and <strong>each carries it at a different credit value</strong>: Chipola 2, Gulf Coast 3 and Miami
Dade 4.</p>
<p>Gulf Coast and Miami Dade teach it as Linux+ preparation. Gulf Coast's description: <em>"This course instructs students on the effective
installation, configuration, maintenance, and securing workstations and servers that use the Linux operating system. Course objectives align
with the CompTIA Linux+ certification."</em> Miami Dade's: <em>"This course is designed to help students prepare for the CompTIA Linux+
Certification Exam and to teach the skills needed to administer GNU/Linux-based work-stations and servers. Students learn how to plan, install,
maintain, document, and troubleshoot GNU/Linux operating system services."</em> Its competencies begin with the startup environment (hardware
settings, the boot sequence, boot files, run levels) and installation and software management (disk layout, LVM, the GRUB2 boot manager,
shared libraries, and the Debian, RPM and YUM package tools).</p>
<p>Chipola's is an introduction, titled <em>Introduction to Linux</em>: <em>"an introduction to the Linux network operating system. Topics
include installation and configuration of client, GUI and command line interface, file management, system utilities, remote connectivity, and
scripting. Hands-on laboratory exercises are included."</em> It combines lecture with structured laboratory work.</p>
''' + lo([
    'Install a Linux distribution and describe the boot process, boot loader and system startup.',
    'Work at the command line: navigate the file system, manage files and directories, and use common utilities.',
    'Install, update and remove software with the distribution\'s package management tools.',
    'Manage users, groups, file ownership and permissions.',
    'Configure storage, file systems and basic networking on a Linux system.',
    'Write simple shell scripts to automate routine tasks.',
], [
    'Gulf Coast and Miami Dade: prepare for the CompTIA Linux+ certification exam.',
    'Commonly covered (Miami Dade): configure the GRUB2 boot loader and logical volume management (LVM); manage shared libraries.',
    'Commonly covered (Gulf Coast): secure Linux workstations and servers.',
    'Commonly covered: troubleshoot system services and document the work.',
    'Commonly covered (Chipola): use the graphical desktop and connect to remote systems.',
], [
    'Linux distributions, installation and the boot process.',
    'The shell and command-line utilities.',
    'Files, directories and the file system hierarchy.',
    'Package management.',
    'Users, groups and permissions.',
    'Storage and file systems.',
    'Basic networking and remote access.',
    'Shell scripting.',
], [
    'Logical volume management and boot loader configuration.',
    'System services, logging and troubleshooting.',
    'Linux security: firewalls, SSH keys, SELinux or AppArmor.',
    'Configuration management tools.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://www.comptia.org/en-us/certifications/linux/">CompTIA Linux+</a>: the certification the statewide title names. The current
exam is V8 (XK0-006, launched July 15, 2025); CompTIA estimates its retirement in 2028.</li>
<li>William Shotts, <a href="https://linuxcommand.org/tlcl.php"><em>The Linux Command Line</em></a>: a free book (Creative Commons BY-NC-ND) for
the new command-line user, covering the shell and shell scripting.</li>
<li>A Linux virtual machine (VirtualBox, Hyper-V or a cloud instance) on which to install, break and repair a system safely.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + ONET_ADMIN + '''
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Carriers' own pages: <a href="https://www.gulfcoast.edu/catalog/current/courses/cts/index.html">Gulf Coast State's CTS course list</a>.
Chipola's and Miami Dade's Spring 2027 syllabi are in each college's public Simple Syllabus library.</li>
<li>The same subject under other Florida numbers: <a href="/courses/CTS1111C">CTS1111C</a>, the lecture-and-laboratory form, at Broward
(<em>Linux +</em>, 4 credits, 64 contact hours) and Tallahassee State (4 credits); <a href="/courses/CTS2106">CTS2106</a> (Linux fundamentals,
Indian River State, State College of Florida and St. Petersburg); <a href="/courses/CTS2106C">CTS2106C</a> (<em>Linux+</em> at Pensacola State);
and <a href="/courses/CTS2321">CTS2321</a> (Linux system administration, at eight colleges).</li>
<li>What it leads to at Gulf Coast: CTS2370 <em>Virtual Infrastructure: Installation and Configuration</em> requires CTS1111 and CTS1390.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Chipola College', 'Introduction to Linux', '<strong>2</strong>', 'not published; lecture with structured labs'),
    ('Gulf Coast State College', 'Linux+', '3', '3 lecture hours a week; fall and spring'),
    ('Miami Dade College', 'Linux+', '<strong>4</strong>', '3 lecture + 2 lab hours a week'),
]) + '''
<p>The three carriers use three different credit values, so a student moving between them should check the credit before anything else. The
guide's 45 hours is Gulf Coast's 3 credits at 15 contact hours a credit (its 3 lecture hours a week). Miami Dade's 4-credit version adds a
weekly 2-hour laboratory and a special fee, as its other networking courses do; Chipola's 2-credit course is a shorter introduction.
Prerequisites: Miami Dade, CGS1060 or computer experience; Chipola's Spring 2027 syllabus lists CTS1650 and CTS1390; none at Gulf Coast.</p>
<h3>Which version you are in</h3>
<p>Gulf Coast and Miami Dade prepare for the Linux+ exam; Chipola's is an introduction that does not name it. A student who wants to sit Linux+
should ask whether the section follows the current exam's objectives (XK0-006).</p>
<h3>Transfer</h3>
<p>CTS1111 is a workforce (A.S.-side) course. Ask the receiving college how it counts a 2-, 3- or 4-credit CTS1111, and whether it treats
CTS1111C, CTS2106 or CTS2106C as the same course.</p>
''' + AI_LINUX

# ================================================================ CTS1134C
H1134C = '''<h2>Course Description</h2>
<p><strong>CTS1134C</strong> carries the statewide title <em>Network+</em>: a first networking course, with laboratory, built around the
CompTIA Network+ certification. Three public colleges carry it: Broward, Eastern Florida State and Valencia. Eastern Florida and Valencia list
it at 3 credits; <strong>Broward lists it at 4</strong>, with 32 lecture and 32 laboratory hours (64 in all).</p>
<p>Broward's description: <em>"This course provides students with important knowledge and skills required to implement a defined network
architecture with basic network security to configure, maintain, and troubleshoot network devices using appropriate network tools, to
understand the features and purpose of network technologies, and to make basic solution recommendations, analyze network traffic, and be
familiar with common protocols and media types."</em></p>
<p>Valencia titles it <em>Network Essentials</em>: <em>"This course introduces networking concepts and terminology, including Data
Communications and Network Services, OSI Model, Network Topologies, Network Media, Connectivity Devices and Security. At the end of this course
students are prepared to take the CompTIA Network+ certification examination."</em> Eastern Florida titles it <em>Network+</em>; its
description was not found in a public source.</p>
''' + lo([
    'Explain the OSI and TCP/IP models and place devices, protocols and services at their layers.',
    'Configure IP addressing for a given scenario, including subnetting.',
    'Compare network topologies and transmission media, and choose cabling for a scenario.',
    'Explain the purpose of common ports, protocols and network services such as DHCP and DNS.',
    'Configure, maintain and troubleshoot network devices with appropriate tools in the laboratory.',
    'Describe basic network security.',
    'Prepare for the CompTIA Network+ certification exam.',
], [
    'Commonly covered (Broward): analyse network traffic and make basic solution recommendations.',
    'Commonly covered (Valencia): analyse requirements for media and topology against international standards; apply network management and '
    'defensive security techniques.',
    'Commonly covered: wireless networking, virtualisation and cloud concepts.',
], [
    'Network models: OSI and TCP/IP.',
    'IP addressing and subnetting.',
    'Topologies, media and cabling.',
    'Network devices and their configuration.',
    'Network services and protocols.',
    'Troubleshooting with network tools.',
    'Network security basics.',
], [
    'Wireless networking.',
    'WAN technologies.',
    'Virtualisation and cloud.',
    'Network monitoring and traffic analysis.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://www.comptia.org/en-us/certifications/network/">CompTIA Network+</a>: the certification the course prepares for. The current
exam is V9 (N10-009, launched June 20, 2024); CompTIA estimates its retirement in 2027, so check which version the section follows.</li>
<li>Free practice: Professor Messer's <a href="https://www.professormesser.com/">videos and notes for Network+</a>.</li>
<li>A laboratory of switches, routers and cabling, or a simulator, for the hands-on half of the course.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + ONET_ADMIN + '''
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Carriers' own pages: <a href="https://catalog.broward.edu/course-descriptions/cts/">Broward's CTS course descriptions</a> (with hours and
fees) and <a href="https://catalog.valenciacollege.edu/coursedescriptions/coursesoffered/cts/">Valencia's CTS course list</a>. Valencia's
syllabi, with its outcomes, are in its public Simple Syllabus library.</li>
<li>The same subject under other Florida numbers: <a href="/courses/CTS1134">CTS1134</a>, the lecture form, at Florida Gateway, Miami Dade,
Northwest Florida State and Santa Fe; and <a href="/courses/CTS1650">CTS1650</a>, the other first networking course, which at most of its
colleges starts the Cisco sequence instead.</li>
<li>What it leads to at Broward: CTS1134C (or the Cisco course CTS1661C) is the prerequisite for CTS2120C Security+, and it is required for
CTS2126C PenTest+ and the cloud courses.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Broward College', 'Network+', '<strong>4</strong>', '<strong>64</strong> (32 lecture + 32 laboratory)'),
    ('Eastern Florida State College', 'Network+', '3', 'not published'),
    ('Valencia College', 'Network Essentials', '3', 'not published as a total; its catalogue lists 3 credits with 2 and 1 in its class- and '
     'laboratory-hour columns'),
]) + '''
<p>The guide's 60 hours is the Florida convention for a 3-credit combined lecture-and-laboratory course. Broward's 4-credit version publishes
64 hours and a $57 laboratory fee; Valencia charges a $66 special fee. No prerequisite was found at Broward or Valencia; Eastern Florida's was
not found.</p>
<h3>Transfer</h3>
<p>CTS1134C is a workforce (A.S.-side) course. A student moving between colleges should check the credit (4 at Broward, 3 elsewhere), and a
student with CTS1134 or CTS1650 should ask whether the receiving college counts it in place of CTS1134C.</p>
''' + AI_NET

# ================================================================ CTS2106
H2106 = '''<h2>Course Description</h2>
<p><strong>CTS2106</strong> carries the statewide title <em>Introduction to UNIX</em>; all three public carriers now teach it as an
introduction to Linux. They are Indian River State (<em>Linux Fundamentals</em>), State College of Florida (<em>UNIX/Linux Fundamentals</em>)
and St. Petersburg (<em>Fundamentals of the Linux Operating System</em>), each at 3 credits.</p>
<p>St. Petersburg's description: <em>"This course is designed to provide students with the basic concepts and components of the Linux
operating system. No prior experience with Linux is required. The course focuses on the Linux command line, system navigation, working with
files, text editors, searching for files and text, creating and restoring backups and archives, basic system security, users/groups and file
permissions, and how to create and run simple scripts. The course also provides the skills and knowledge necessary to sit for Linux
Professional Institute LPI Linux Essentials exam."</em></p>
<p>Indian River State's: <em>"In this course, students explore how to install and use fundamental commands and utilities of UNIX/Linux based
operating systems. Students focus on system administration, hardware configuration, user management, and TCP/IP networking protocols."</em>
Its syllabus lists nine outcomes, from distributions and shells through users and groups, file systems, scripts and networking to security
settings using encryption. State College of Florida's description was not found in a public source.</p>
''' + lo([
    'Describe Linux distributions and shells and the parts of a UNIX/Linux operating system.',
    'Navigate the file system and manage files and directories from the command line.',
    'Use a text editor and search for files and text.',
    'Manage users and groups, file ownership and permissions.',
    'Create and run simple shell scripts.',
    'Describe basic Linux networking and security.',
], [
    'St. Petersburg: prepare for the LPI Linux Essentials exam.',
    'Commonly covered (Indian River State): install Linux and configure the boot process, file systems, quotas and hardware.',
    'Commonly covered (Indian River State): configure security settings using encryption; discuss the graphical environment.',
    'Commonly covered (St. Petersburg): create and restore backups and archives.',
], [
    'The Linux command line and system navigation.',
    'Files, directories, editors and searching.',
    'Users, groups and permissions.',
    'Shell scripting basics.',
    'Networking fundamentals.',
    'Basic system security.',
], [
    'Installation and the boot process.',
    'File systems, quotas and hardware configuration.',
    'Backups and archives.',
    'The graphical environment.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://www.lpi.org/our-certifications/linux-essentials-overview/">LPI Linux Essentials</a>: the entry certificate St. Petersburg
names. The current version is 2.0 (exam 010-200); the previous 010-160 exam is available until April 2027.</li>
<li>William Shotts, <a href="https://linuxcommand.org/tlcl.php"><em>The Linux Command Line</em></a>: a free book (Creative Commons BY-NC-ND) for
the new command-line user.</li>
<li>A Linux virtual machine to practise on.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + ONET_ADMIN + '''
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Carriers' own pages: <a href="https://courses.spcollege.edu/description/CTS-2106/expopup">St. Petersburg's course description</a> and
<a href="https://irsc.smartcatalogiq.com/en/current/catalog/courses/cts-computer-science/2000/cts-2106">Indian River State's catalogue entry</a>
(2026-27). Indian River's syllabi, with its outcomes, are in its public Simple Syllabus library.</li>
<li>The same subject under other Florida numbers: <a href="/courses/CTS2106C">CTS2106C</a> (<em>Linux+</em> at Pensacola State, 3 credits),
<a href="/courses/CTS1111">CTS1111</a> and <a href="/courses/CTS1111C">CTS1111C</a> (Linux+), and <a href="/courses/CTS2321">CTS2321</a>
(Linux system administration).</li>
<li>What it leads to: at St. Petersburg, CTS2106 is the prerequisite for <a href="/courses/CTS2321">CTS2321</a>, its Linux+ course.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Indian River State College', 'Linux Fundamentals', '3', 'not published; $20 laboratory fee'),
    ('State College of Florida, Manatee-Sarasota', 'UNIX/Linux Fundamentals', '3', 'not published'),
    ('St. Petersburg College', 'Fundamentals of the Linux Operating System', '3', 'not published'),
]) + '''
<p>All three carry it at 3 credits. The guide's 45 hours is derived from Florida's convention of 15 contact hours a credit for a lecture course;
none of the three publishes a figure. Prerequisites: St. Petersburg lists COP 1000, CNT 1000, CET 1600 and CET 1172C on its course page;
Indian River's current catalogue lists none (its 2020-21 catalogue listed CTS 1104).</p>
<h3>UNIX in the title, Linux in the course</h3>
<p>The statewide title is <em>Introduction to UNIX</em>, from the years when commercial UNIX systems were what colleges taught. All three
carriers now teach Linux, which uses the same commands and ideas, so the skills carry over to UNIX systems and to macOS's command line.</p>
<h3>Transfer</h3>
<p>CTS2106 is a workforce (A.S.-side) course. A student moving between colleges should ask whether the receiving programme counts it in place
of its own introductory Linux course, which may be numbered CTS1111, CTS2106C or CTS2321.</p>
''' + AI_LINUX

# ================================================================ CTS2314C
H2314C = '''<h2>Course Description</h2>
<div class="alert alert-warning"><strong>One number, two subjects.</strong> CTS2314C carries the statewide title <em>Network Defense and
Countermeasures</em>, and Eastern Florida State and Northwest Florida State teach that subject. <strong>Florida State College at Jacksonville
uses the number for <em>Offensive Security (Advanced Penetration Testing)</em></strong>, an attack-side course, at 4 credits. Check which one
your college teaches before you register or transfer.</div>
<p>Three public colleges carry it: Eastern Florida State and Northwest Florida State at 3 credits, Florida State College at Jacksonville at
4.</p>
<h3>Network defence (Eastern Florida State, Northwest Florida State)</h3>
<p>Northwest Florida State's description: <em>"This course will explore concepts of network defense and countermeasures as well as hardware and
software required to design, configure and implement secure networks. Security topics covered in this course include firewalls, Intrusion
Detection Systems (IDS), Virtual Private Networks (VPN) and policy creation using the Windows Operating System (OS), Transmission Control
Protocol/Internet Protocol (TCP/IP) packet and signature analysis. The student will get hands-on instruction installing the network defense
mechanisms and countermeasure applications. Software will be used for collecting, monitoring and auditing various activities; students will
analyze threats and intrusions."</em> Eastern Florida titles it <em>Network Defense and Countermeasures: Hardening the Infrastructure</em>; its
description was not found in a public source.</p>
<h3>Offensive security (Florida State College at Jacksonville)</h3>
<p>FSCJ's course <em>"will build on and utilize the knowledge and skills the student acquired in the course Scripting for Cyber Security
Professionals. The student will become proficient in not only the use of Penetration testing tools such as Metasploit, NMap, Nessus, Backtrack,
and Armitage, but will possess the knowledge necessary to modify and augment the tools to meet a specific need."</em> Its course outline
follows the phases of a penetration test, with hours for each: pre-engagement interactions (8), intelligence gathering (8), threat modelling (8),
vulnerability analysis (12), exploitation (8), post-exploitation (8) and reporting (8).</p>
''' + lo([
    'Explain how attackers find and exploit weaknesses in networks, systems and services.',
    'Use security tools in a laboratory to analyse network traffic and identify threats and vulnerabilities.',
    'Document security findings and recommendations for an organisation.',
    'Work within legal and ethical limits, testing only systems one is authorised to test.',
], [
    'Network defence (Eastern Florida, Northwest Florida State): install and configure firewalls, intrusion detection systems and VPNs; write '
    'security policy; analyse TCP/IP packets and signatures; monitor and audit activity.',
    'Offensive security (FSCJ): plan and scope a penetration test; gather intelligence; model threats; run vulnerability scans against networks '
    'and web applications.',
    'Offensive security (FSCJ): exploit systems (encoding, packing, fuzzing, buffer overflows, wireless attacks, bypassing data execution '
    'prevention) and carry out post-exploitation such as privilege escalation.',
    'Offensive security (FSCJ): write a formal penetration-test report for a client.',
], [
    'Threats, attacks and vulnerabilities.',
    'Security tools in a hands-on laboratory.',
    'TCP/IP traffic analysis.',
    'Security documentation and reporting.',
], [
    'Network defence: firewalls, IDS, VPNs and security policy (Eastern Florida, Northwest Florida State).',
    'Network defence: hardening operating systems and network devices.',
    'Offensive security: the penetration-testing process from pre-engagement to reporting (FSCJ).',
    'Offensive security: Metasploit, Nmap, Nessus and modifying tools for a particular engagement (FSCJ).',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://csrc.nist.gov/pubs/sp/800/115/final">NIST SP 800-115, <em>Technical Guide to Information Security Testing and
Assessment</em></a>: the federal guide to planning and carrying out security tests, relevant to both versions.</li>
<li><a href="https://attack.mitre.org/">MITRE ATT&amp;CK</a>: a public knowledge base of attacker tactics and techniques, used by defenders
and testers alike.</li>
<li><a href="https://www.nist.gov/cyberframework">NIST Cybersecurity Framework (CSF 2.0)</a>: the framework for managing cybersecurity risk,
useful when writing security policy in the defence version.</li>
<li><a href="https://www.kali.org/docs/">Kali Linux documentation</a>: the testing distribution most offensive-security laboratories use.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + ONET_SEC + '\n' + ONET_PEN + '''
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Carriers' own pages: Northwest Florida State's Spring 2027 syllabus is in its public Simple Syllabus library; FSCJ's course outline is in
its course catalogue (search for CTS 2314C).</li>
<li>The same subject under other Florida numbers: <a href="/courses/CTS2314">CTS2314</a>, the lecture form of network defence, at five
colleges; <a href="/courses/CTS2317">CTS2317</a> and <a href="/courses/CTS2317C">CTS2317C</a> (advanced security, which at Florida
Southwestern is <em>Network Defense and Countermeasures II</em>); and for penetration testing, <a href="/courses/CIS2222C">CIS2222C</a> and
<a href="/courses/CTS2126C">CTS2126C</a> (Broward's PenTest+).</li>
<li>Courses before it: at Northwest Florida State, <a href="/courses/CET2660">CET2660</a> Network Security; at FSCJ, CET 2662C, CNT 2404C,
CNT 1015C, CAP 2140C and CAP 2141C.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Eastern Florida State College', 'Network Defense and Countermeasures: Hardening the Infrastructure', '3', 'not published'),
    ('Florida State College at Jacksonville', '<strong>Offensive Security (Advanced Penetration Testing)</strong>', '<strong>4</strong>',
     '<strong>60</strong> (1 lecture + 3 laboratory hours a week)'),
    ('Northwest Florida State College', 'Network Defense and Countermeasures', '3', '2 lecture + 2 laboratory hours a week; spring'),
]) + '''
<p>The guide's 60 hours matches Northwest Florida State's 4 weekly hours over a 15-week term and the Florida convention for a 3-credit combined
course; FSCJ publishes 60 hours for its 4-credit course. Prerequisites: Northwest Florida State, CET2660 (grade C); FSCJ, CET 2662C, CNT 2404C,
CNT 1015C, CAP 2140C and CAP 2141C (grade C or higher); Eastern Florida's was not found.</p>
<h3>Two subjects on one number</h3>
<p>FSCJ's offensive-security course took effect in August 2025. A transfer evaluator matching on the number alone sees the same course; the
content is not the same. A defence student and a penetration-testing student have each covered roughly half of what the other has.</p>
<table class="table table-sm">
<thead><tr><th>Network defence version</th><th>Offensive security version</th></tr></thead>
<tbody>
<tr><td>firewalls, IDS and VPNs configured in the laboratory</td><td>Metasploit, Nmap and Nessus used against laboratory targets</td></tr>
<tr><td>a security policy and an audit</td><td>a scoped engagement and a client report</td></tr>
<tr><td>traffic and signature analysis</td><td>exploitation and post-exploitation</td></tr>
</tbody></table>
<h3>Transfer</h3>
<p>CTS2314C is a workforce (A.S.-side) course. Bring the syllabus when moving between colleges, and ask whether the receiving department
counts it toward its defence or its penetration-testing requirement.</p>
''' + AI_SEC

# ================================================================ CTS2317
H2317 = '''<h2>Course Description</h2>
<p><strong>CTS2317</strong> carries the statewide title <em>Advanced Security</em>, a second-year security course after an introductory one.
Three public colleges carry it, each at 3 credits, and <strong>each teaches a different subject under it</strong>.</p>
<h3>Florida Southwestern State: <em>Network Defense and Countermeasures II</em></h3>
<p><em>"Introduction to various methods used to ensure security across cloud platforms. Emphasis is placed on the strategic domain with special
attention to adaptive and defense security, framing network policies, and achieving compliance. Examination of the operational domain to apply
strategic decision-making processes to ensure secure networks."</em> Its syllabus lists enterprise virtual, cloud and wireless network security;
monitoring and analysis of traffic and logs; incident response and forensic investigation; threat assessments; business continuity and disaster
recovery; and risk management. It follows CTS1314.</p>
<h3>Seminole State: <em>Advanced Security Certified Ethical Hacker</em></h3>
<p><em>"This course examines in great depth the principles, mechanisms and implementation of network security and data protection. Students
learn to understand the topics Cipher Block Mode, Key Distribution methodology, Public Key Infrastructure, Kerberos, X.509 Directory Security,
IP/Web/Email Security, SLS (Secured Sockets Layer), PGP (Pretty Good Privacy) and Network Security Management from both an internal and
external security reference."</em> The Spring 2027 section's required text is a Certified Ethical Hacker (CEH v13) study guide, so the course
works toward EC-Council's CEH. It follows CTS1120 Security+.</p>
<h3>Santa Fe: <em>Advanced Information Security</em></h3>
<p>Santa Fe carries it under this title; its description was not found in a public source, so what Santa Fe's version emphasises cannot be
stated here. Ask the department for the syllabus.</p>
''' + lo([
    'Build on an introductory security course to analyse threats to an organisation\'s networks and data.',
    'Apply cryptography, authentication and access controls to protect systems and communications.',
    'Use security tools to monitor, test or defend a network in a laboratory.',
    'Explain the risk-management, policy and compliance decisions behind a security programme.',
], [
    'Florida Southwestern: secure cloud, virtual and wireless networks; monitor traffic and logs; carry out incident response and forensic '
    'investigation; plan business continuity and disaster recovery.',
    'Seminole State: explain block-cipher modes, key distribution, PKI, Kerberos and X.509; secure IP, web and email traffic.',
    'Seminole State: prepare for the EC-Council Certified Ethical Hacker (CEH) exam.',
    'Commonly covered: conduct a threat or attack assessment and recommend countermeasures.',
], [
    'Threats and attack assessment.',
    'Cryptography and authentication.',
    'Network security tools and monitoring.',
    'Risk management, policy and compliance.',
], [
    'Cloud, virtual and wireless security (Florida Southwestern).',
    'Incident response, forensics, business continuity (Florida Southwestern).',
    'PKI, Kerberos, X.509, PGP, SSL/TLS (Seminole State).',
    'Ethical hacking methodology (Seminole State).',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://www.nist.gov/cyberframework">NIST Cybersecurity Framework (CSF 2.0)</a>: the framework for managing cybersecurity risk,
central to Florida Southwestern's policy-and-compliance emphasis.</li>
<li><a href="https://csrc.nist.gov/pubs/sp/800/61/r3/final">NIST SP 800-61 Rev. 3</a>: incident response recommendations.</li>
<li><a href="https://csrc.nist.gov/pubs/sp/800/115/final">NIST SP 800-115</a>: the federal guide to security testing and assessment, the
methodology behind an ethical-hacking course.</li>
<li><a href="https://attack.mitre.org/">MITRE ATT&amp;CK</a>: attacker tactics and techniques.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + ONET_SEC + '\n' + ONET_PEN + '''
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Carriers' own pages: <a href="https://www.seminolestate.edu/catalog/courses/cts2317">Seminole State's catalogue entry</a>. Florida
Southwestern's syllabi are in its public Simple Syllabus library.</li>
<li>The same subject under other Florida numbers: <a href="/courses/CTS2317C">CTS2317C</a> at Valencia (<em>Advanced Network Security</em>:
network defence with firewalls, VPNs and IDS, after CIS 1354 or CTS 1120C); <a href="/courses/CTS2314">CTS2314</a> and
<a href="/courses/CTS2314C">CTS2314C</a> (network defence); and <a href="/courses/CTS1314">CTS1314</a>, Florida Southwestern's first course.</li>
<li>Courses before it: <a href="/courses/CTS1120">CTS1120 Security+</a> at Seminole State; <a href="/courses/CTS1314">CTS1314</a> (grade C or
better) at Florida Southwestern.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Florida Southwestern State College', 'Network Defense and Countermeasures II', '3', 'not published'),
    ('Santa Fe College', 'Advanced Information Security', '3', 'not published'),
    ('Seminole State College of Florida', 'Advanced Security Certified Ethical Hacker', '3', 'not published; spring; lab fee'),
]) + '''
<p>All three carry it at 3 credits. The guide's 45 hours is derived from Florida's convention of 15 contact hours a credit for a lecture course;
none of the three publishes a figure.</p>
<h3>Three subjects on one number</h3>
<p>The statewide title is generic, and the colleges have filled it differently: cloud and network defence at Florida Southwestern, cryptography
and ethical hacking at Seminole State. It has carried other subjects before: Miami Dade (4 credits, until August 2025) and FSCJ (until 2020)
used CTS2317 for courses built on the CISSP domains. A transfer evaluator matching on the number alone cannot tell these apart, so bring the
syllabus.</p>
<h3>Transfer</h3>
<p>CTS2317 is a workforce (A.S.-side) course. Ask the receiving department which of its requirements the course meets, and check that the
introductory course it builds on (CTS1120, CTS1314 or another) is one the receiving programme also requires.</p>
''' + AI_SEC

PRE = {
    'CTS1111': ('Miami Dade: CGS1060 or computer experience. Chipola (Spring 2027 syllabus): CTS1650 and CTS1390. Gulf Coast: none. '
                'Credits differ: Chipola 2, Gulf Coast 3, Miami Dade 4.'),
    'CTS1134C': ('None found at Broward or Valencia; Eastern Florida: not found. A first networking course with laboratory. Broward carries it at '
                 '4 credits (64 hours), the others at 3.'),
    'CTS2106': ('St. Petersburg: COP 1000, CNT 1000, CET 1600, CET 1172C. Indian River State: none listed. State College of Florida: not found. '
                'No prior Linux experience assumed.'),
    'CTS2314C': ('Northwest Florida State: CET2660 (grade C). FSCJ: CET 2662C, CNT 2404C, CNT 1015C, CAP 2140C, CAP 2141C (grade C or higher). '
                 'Eastern Florida: not found. Two subjects: network defence at EFSC and NWFSC, offensive security (penetration testing, 4 cr) at FSCJ.'),
    'CTS2317': ('Seminole State: CTS1120. Florida Southwestern: CTS1314 (grade C or better). Santa Fe: not found. Three subjects on one number: '
                'cloud and network defence (FSW), cryptography and ethical hacking/CEH (Seminole State), Santa Fe not described.'),
}

NOTES = {
    'CTS1111': dict(
        summary='Three public carriers at three credit values: Chipola 2, Gulf Coast 3 (3 lecture hours), Miami Dade 4 (3 lecture + 2 lab).',
        hours_source='derived', derived_contact_hours=45, derivation=CONV_L,
        offerings=[off('CC', 'Chipola College', 'Introduction to Linux', 2, None, 'Lecture with structured labs; prereq CTS1650, CTS1390.'),
                   off('GCSC', 'Gulf Coast State College', 'Linux+', 3, None, '3 lecture hours a week; fall and spring; Linux+.'),
                   off('MDC', 'Miami Dade College', 'Linux+', 4, None, '3 lecture + 2 lab hours a week; prereq CGS1060 or experience.')]),
    'CTS1134C': dict(
        summary='Three public carriers: Eastern Florida and Valencia at 3 credits, Broward at 4 with 64 published hours (32 lecture + 32 lab).',
        hours_source='mixed', derived_contact_hours=60, derivation=CONV_C,
        offerings=[off('BC', 'Broward College', 'Network+', 4, 64, '32 lecture + 32 lab; $57 lab fee.'),
                   off('EFSC', 'Eastern Florida State College', 'Network+', 3, None, 'Description not found.'),
                   off('VC', 'Valencia College', 'Network Essentials', 3, None, 'Catalogue hour columns 2 and 1; $66 special fee; Network+.')]),
    'CTS2106': dict(
        summary='Three public carriers, all at 3 credits. None publishes contact hours.',
        hours_source='derived', derived_contact_hours=45, derivation=CONV_L,
        offerings=[off('IRSC', 'Indian River State College', 'Linux Fundamentals', 3, None, '$20 lab fee.'),
                   off('SCFMS', 'State College of Florida, Manatee-Sarasota', 'UNIX/Linux Fundamentals', 3, None, 'Description not found.'),
                   off('SPC', 'St. Petersburg College', 'Fundamentals of the Linux Operating System', 3, None, 'LPI Linux Essentials; prereq '
                       'COP 1000, CNT 1000, CET 1600, CET 1172C.')]),
    'CTS2314C': dict(
        summary='Three public carriers: EFSC and NWFSC network defence at 3 credits; FSCJ Offensive Security (penetration testing) at 4 credits, 60 hours.',
        hours_source='mixed', derived_contact_hours=60, derivation=CONV_C,
        offerings=[off('EFSC', 'Eastern Florida State College', 'Network Defense and Countermeasures: Hardening the Infrastructure', 3, None,
                       'Description not found.'),
                   off('FSCJ', 'Florida State College at Jacksonville', 'Offensive Security (Advanced Penetration Testing)', 4, 60,
                       '1 lecture + 3 lab hours a week; a different subject from the statewide title; effective August 2025.'),
                   off('NWFSC', 'Northwest Florida State College', 'Network Defense and Countermeasures', 3, None,
                       '2 lecture + 2 lab hours a week; spring; prereq CET2660 (C).')]),
    'CTS2317': dict(
        summary='Three public carriers, all at 3 credits, three different subjects. None publishes contact hours.',
        hours_source='derived', derived_contact_hours=45, derivation=CONV_L,
        offerings=[off('FSWSC', 'Florida Southwestern State College', 'Network Defense and Countermeasures II', 3, None,
                       'Cloud and network defence; prereq CTS1314 (C).'),
                   off('SFC', 'Santa Fe College', 'Advanced Information Security', 3, None, 'Description not found.'),
                   off('SSCF', 'Seminole State College of Florida', 'Advanced Security Certified Ethical Hacker', 3, None,
                       'Cryptography and CEH; prereq CTS1120; spring; lab fee.')]),
}

GUIDES = {
    'CTS1111': ('Linux+ (CTS1111)', H1111, 3, 45),
    'CTS1134C': ('Network+ with Laboratory (CTS1134C)', H1134C, 3, 60),
    'CTS2106': ('Introduction to UNIX / Linux Fundamentals (CTS2106)', H2106, 3, 45),
    'CTS2314C': ('Network Defense and Countermeasures / Offensive Security (CTS2314C)', H2314C, 3, 60),
    'CTS2317': ('Advanced Security (CTS2317)', H2317, 3, 45),
}

for cid, (title, html, cr, hrs) in GUIDES.items():
    d = {'title': title, 'html_content': html.strip(), 'credits': cr, 'contact_hours': hrs, 'prerequisites': PRE[cid], 'version': '1.0',
         'offering_notes': NOTES[cid]}
    json.dump(d, open('drafts/%s_guide.json' % cid, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(cid, len(d['html_content']), len(d['prerequisites']))
