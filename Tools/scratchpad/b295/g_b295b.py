# -*- coding: utf-8 -*-
"""Batch 295, second half (requests that arrived during the run): CTS2318, CTS4348, CTS1106, CTS1111C, CET2880.
    python scratchpad/b295/g_b295b.py   (from Tools/)"""
import json

# reuse the helpers and shared blocks without re-running the first half's writer
src = open('scratchpad/b295/g_b295.py', encoding='utf-8').read().split('# ================================================================ CTS1111')[0]
G = {}
exec(compile(src, 'g_b295_helpers', 'exec'), G)
off, ul, table, lo = G['off'], G['ul'], G['table'], G['lo']
ONET_ADMIN, ONET_SEC, AI_LINUX, AI_SEC, CONV_L, CONV_C = (G[k] for k in ('ONET_ADMIN', 'ONET_SEC', 'AI_LINUX', 'AI_SEC', 'CONV_L', 'CONV_C'))

ONET_FOR = ('<li>Digital forensics (O*NET <a href="https://www.onetonline.org/link/summary/15-1299.06">15-1299.06 Digital Forensics Analysts</a>). '
            'O*NET reports this specialism\'s wage and employment figures under the aggregate <em>Computer Occupations, All Other</em>, so they '
            'are not figures for forensics analysts alone.</li>')

# ================================================================ CTS2318
H2318 = '''<h2>Course Description</h2>
<p><strong>CTS2318</strong> carries the statewide title <em>Information Security Management</em>. Three public colleges carry it, each at 3
credits and each under a different title: Florida Gateway (<em>Risk Management</em>), Pensacola State (<em>Information Security
Management</em>) and Santa Fe (<em>Information Security Risk Management</em>). <strong>All three use essentially the same description</strong>,
so it is one course under three names.</p>
<p>Pensacola State's version: <em>"Covers processes and technical solutions that implement the information security governance framework,
focuses on the tasks necessary for the information security manager to effectively manage information security within an organization, and
provides a description of various techniques the information security manager can use. Covers steps and solutions for responding to an
incident and loosely follows the ISACA CISM certification."</em> Florida Gateway's and Santa Fe's say the same, without naming CISM; Santa
Fe's speaks of responding to <em>"risk incidents"</em>.</p>
<p>It is a management course rather than a technical one: the student learns how an organisation decides what to protect, how much risk to
accept, who is responsible, and what happens when something goes wrong.</p>
''' + lo([
    'Explain information security governance: strategy, roles and responsibilities, policies and the frameworks that organise them.',
    'Identify, assess and prioritise information security risks, and choose how to treat them (mitigate, transfer, avoid or accept).',
    'Describe how an information security programme is built and managed, including the technical controls it relies on.',
    'Plan the response to a security incident, from preparation and detection to recovery and lessons learned.',
], [
    'Pensacola State: prepare for the ISACA Certified Information Security Manager (CISM) certification, which the course loosely follows.',
    'Commonly covered: business continuity and disaster recovery planning.',
    'Commonly covered: laws, regulations and compliance obligations that drive a security programme.',
    'Commonly covered: security metrics and reporting to management.',
], [
    'Information security governance.',
    'Risk assessment and risk management.',
    'Security programme development and management.',
    'Incident management and response.',
], [
    'Security frameworks (NIST CSF, ISO/IEC 27001).',
    'Business continuity and disaster recovery.',
    'Compliance and regulation.',
    'Security awareness and training programmes.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://www.isaca.org/credentialing/cism">ISACA CISM (Certified Information Security Manager)</a>: the certification
Pensacola State's course loosely follows. It requires work experience in information security management, so students usually take the exam
years after the course.</li>
<li><a href="https://csrc.nist.gov/pubs/sp/800/30/r1/final">NIST SP 800-30 Rev. 1, <em>Guide for Conducting Risk Assessments</em></a>: the
federal method for assessing information security risk.</li>
<li><a href="https://www.nist.gov/cyberframework">NIST Cybersecurity Framework (CSF 2.0)</a>, whose new Govern function covers the
governance half of the course, and <a href="https://csrc.nist.gov/pubs/sp/800/61/r3/final">NIST SP 800-61 Rev. 3</a> on incident
response.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + ONET_SEC + '''
<li>Over time, security management and governance, risk and compliance (GRC) roles; these are usually reached after years of technical or
audit experience rather than straight from an associate degree.</li>
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Carriers' own pages: <a href="https://pensacolastate.smartcatalogiq.com/en/2025-2026/catalog/courses/cts-computer-technology-and-skills/2000/cts-2318">Pensacola
State's catalogue entry</a> (2025-26) and <a href="https://catalog.fgc.edu/mime/media/view/27/2938/2026-2027+Final+Published.pdf">Florida
Gateway's 2026-27 catalogue</a> (PDF). Santa Fe's Spring 2027 syllabus is in its public Simple Syllabus library.</li>
<li>Courses before it: <a href="/courses/CTS1170">CTS1170</a> Foundations of Information Security at Florida Gateway;
<a href="/courses/CTS2120C">CTS2120C</a> Security+ at Pensacola State.</li>
<li>Related courses: <a href="/courses/CTS2314">CTS2314</a> Network Defense and Countermeasures (Florida Gateway advises students heading for
risk management to take it with CTS2318) and <a href="/courses/CTS2317">CTS2317</a> Advanced Security.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Florida Gateway College', 'Risk Management', '3', 'not published'),
    ('Pensacola State College', 'Information Security Management', '3', 'not published; spring and summer; A.S. only'),
    ('Santa Fe College', 'Information Security Risk Management', '3', 'not published'),
]) + '''
<p>All three carry it at 3 credits. The guide's 45 hours is derived from Florida's convention of 15 contact hours a credit for a lecture course;
none of the three publishes a figure. Prerequisites: Florida Gateway, CTS1170; Pensacola State, CTS2120C; Santa Fe's was not found. At Florida
Gateway it is one of the electives in the Cybersecurity A.S., and the catalogue advises students entering risk management to take it with
CTS2314.</p>
<h3>Transfer</h3>
<p>CTS2318 is a workforce (A.S.-side) course. Because the three titles differ, a student moving between these colleges should tell the
receiving department that the course is CTS2318 and show the description, which is the same at all three.</p>
''' + AI_SEC

# ================================================================ CTS4348
H4348 = '''<h2>Course Description</h2>
<p><strong>CTS4348</strong> carries the statewide title <em>UNIX System Administration</em> and is an upper-division course. Three state
universities carry it, each at 3 credits: Florida International (<em>Unix System Administration</em>), South Florida (<em>Linux
Administration</em>) and West Florida (<em>Linux System Administration</em>).</p>
<p>West Florida's description: <em>"This course focuses on essential Linux administration tasks, including installation, establishing network
connectivity, managing physical storage and basic security administration."</em> Florida International's: <em>"Techniques of Unix system
administration: system configuration and management; user setup, management and accounting; software installation and configuration; network
setup, configuration and management."</em> South Florida's description was not found in a public source.</p>
<p>The course follows a computer-systems or operating-systems course at both universities that publish a prerequisite, so it assumes the
student already understands how an operating system works and is comfortable at the command line.</p>
''' + lo([
    'Install and configure a Linux or UNIX system.',
    'Create and manage user accounts, groups and permissions.',
    'Install, configure and update software.',
    'Configure network connectivity and network services.',
    'Manage storage and file systems.',
    'Apply basic security administration to a server.',
], [
    'Commonly covered (Florida International): user accounting; configure client and server network services.',
    'Commonly covered (West Florida): manage physical storage.',
    'Commonly covered: automate administration with shell scripts.',
    'Commonly covered: monitor, log and troubleshoot a running system.',
], [
    'Installation and system configuration.',
    'Users, groups and accounting.',
    'Software installation and package management.',
    'Networking and network services.',
    'Storage management.',
    'Security administration.',
], [
    'Shell scripting for administration.',
    'Logging, monitoring and troubleshooting.',
    'Virtualisation and cloud-hosted servers.',
    'Backup and recovery.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://www.comptia.org/en-us/certifications/linux/">CompTIA Linux+</a> (V8, exam XK0-006, launched July 15, 2025): a vendor-neutral
certification covering much of the same ground. None of the three universities names a certification for the course.</li>
<li>William Shotts, <a href="https://linuxcommand.org/tlcl.php"><em>The Linux Command Line</em></a>: a free book for the shell and scripting
skills the course assumes.</li>
<li>A Linux server in a virtual machine or a cloud account, to install and administer.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + ONET_ADMIN + '''
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Carriers' own pages: <a href="https://catalog.uwf.edu/courseinformation/courses/cts/">West Florida's CTS course list</a>.</li>
<li>The same subject under other Florida numbers: <a href="/courses/CTS4348C">CTS4348C</a> at Broward (<em>Linux System Administrator</em>,
3 credits), and the lower-division Linux administration courses
<a href="/courses/CTS2321">CTS2321</a> and <a href="/courses/CTS2322">CTS2322</a>.</li>
<li>Courses before it: at West Florida, COP4634 or COP4610 or <a href="/courses/CGS3763">CGS3763</a>; at Florida International, CGS3767.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Florida International University', 'Unix System Administration', '3', 'not published'),
    ('University of South Florida', 'Linux Administration', '3', 'not published'),
    ('University of West Florida', 'Linux System Administration', '3', 'not published'),
]) + '''
<p>All three carry it at 3 credits. The guide's 45 hours is derived from Florida's convention of 15 contact hours a credit for a lecture course;
none publishes a figure. Prerequisites: West Florida, COP 4634 or COP 4610 or CGS 3763; Florida International, CGS 3767; South Florida's was not
found. West Florida's information technology capstone lists CTS4348 among its prerequisites.</p>
<p>The state course file gives South Florida's CTS4348 an end date of August 1, 2027, so ask whether it will still be offered after that.</p>
<h3>Transfer</h3>
<p>A state-college student who has taken CTS2321 or a Linux+ course has covered some of this ground at lower-division level. That can make the
course easier, but it does not supply the upper-division credit a Florida bachelor's degree requires. Ask the university department how it
treats the earlier course.</p>
''' + AI_LINUX

# ================================================================ CTS1106
H1106 = '''<h2>Course Description</h2>
<p><strong>CTS1106</strong> carries the statewide title <em>Introduction to UNIX</em>; both public carriers now teach it as an introduction to
Linux. Hillsborough titles it <em>Introduction to Linux</em> and Northwest Florida State <em>Fundamentals of UNIX</em> (its current syllabus
says <em>Fundamentals of Linux</em>). Both carry it at 3 credits.</p>
<p>Hillsborough's description: <em>"This course is designed to introduce Linux operating system through lecture, demonstration, and practical
hands-on training, is designed for students who are new to Linux and who want to develop a good working knowledge of the operating system using
the command line. ... This course covers Linux software and hardware, the boot process, file and file system management, disk management, and
working with text files."</em></p>
<p>Northwest Florida State's: <em>"This course is designed to introduce the Linux operating system to new users. The student will learn
fundamental features of the operating system, including file system navigation, file permissions, editors, command shells, and basic network
use. This course also provides a foundation for more advanced courses in administration and certification."</em></p>
''' + lo([
    'Work at the Linux command line: navigate the file system and manage files and directories.',
    'Set and interpret file permissions.',
    'Use a text editor and work with text files.',
    'Explain what a shell is and use basic shell features.',
    'Describe the parts of a Linux system: hardware, software and the boot process.',
], [
    'Commonly covered (Hillsborough): manage disks and file systems.',
    'Commonly covered (Northwest Florida State): basic network use from Linux.',
    'Commonly covered: prepare for an entry certificate such as LPI Linux Essentials.',
], [
    'The command line and file system navigation.',
    'Files, directories and permissions.',
    'Text editors and text processing.',
    'Command shells.',
    'The boot process and system components.',
], [
    'Disk and file system management.',
    'Basic networking.',
    'Introductory shell scripting.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://www.lpi.org/our-certifications/linux-essentials-overview/">LPI Linux Essentials</a>: an entry certificate at this level
(current version 2.0, exam 010-200; the 010-160 exam is available until April 2027). Neither college names it for this course.</li>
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
<li>Carriers' own pages: Northwest Florida State's Spring 2027 syllabus is in its public Simple Syllabus library; Hillsborough's description
is in its 2026-27 printed catalogue.</li>
<li>The same subject under other Florida numbers: <a href="/courses/CTS1106C">CTS1106C</a> (<em>Introduction to UNIX</em> at North Florida
College), <a href="/courses/CTS2106">CTS2106</a> (the same statewide title at 2000 level, at Indian River State, State College of Florida and
St. Petersburg) and <a href="/courses/CTS1111">CTS1111</a> (Linux+).</li>
<li>What it leads to at Hillsborough: CTS 2301C Linux Administration I and a shell-scripting course that requires CTS 1106 with a grade of C;
CTS 1106 appears in its networking, cybersecurity, cloud and programming A.S. degrees.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Hillsborough College', 'Introduction to Linux', '3', 'not published'),
    ('Northwest Florida State College', 'Fundamentals of UNIX (syllabus: <em>Fundamentals of Linux</em>)', '3', 'not published'),
]) + '''
<p>Both carry it at 3 credits. The guide's 45 hours is derived from Florida's convention of 15 contact hours a credit for a lecture course.
Prerequisites: Hillsborough, CGS 1000 as a prerequisite or corequisite; none found at Northwest Florida State.</p>
<h3>UNIX in the title, Linux in the course</h3>
<p>The statewide title dates from when colleges taught commercial UNIX. Both carriers now teach Linux, which shares UNIX's commands and ideas,
so the skills carry over to UNIX systems and to macOS's command line.</p>
<h3>Transfer</h3>
<p>CTS1106 is a workforce (A.S.-side) course. CTS1106 and CTS2106 share a statewide title at different levels; a student moving between
colleges should ask whether the receiving programme counts one for the other.</p>
''' + AI_LINUX

# ================================================================ CTS1111C
H1111C = '''<h2>Course Description</h2>
<p><strong>CTS1111C</strong> carries the statewide title <em>Linux+</em>: a lecture-and-laboratory course built around CompTIA's Linux+
certification. Two public colleges carry it, both at 4 credits: Broward and Tallahassee State.</p>
<p>Broward's description: <em>"This course provides students with the knowledge and skills necessary to effectively administer Linux
workstations and servers. Students will plan, install, maintain, and troubleshoot Linux operating system services. The skills developed by
students completing this course will help prepare them for the CompTIA Linux+ certification exam."</em> Broward publishes 64 contact hours,
32 of lecture and 32 of laboratory. Tallahassee State's description was not found in its own catalogue.</p>
''' + lo([
    'Install and configure Linux on workstations and servers.',
    'Manage files, storage, users, groups and permissions from the command line.',
    'Install and maintain software with package management tools.',
    'Configure and troubleshoot Linux system services and networking.',
    'Secure a Linux system.',
    'Prepare for the CompTIA Linux+ certification exam.',
], [
    'Commonly covered: automate tasks with shell scripts.',
    'Commonly covered: manage the boot process, kernel modules and logical volumes.',
    'Commonly covered: containers and configuration management, which the current Linux+ exam includes.',
], [
    'Installation and the boot process.',
    'The shell and command-line utilities.',
    'Users, groups and permissions.',
    'Package management.',
    'Storage and file systems.',
    'System services and networking.',
    'Linux security.',
    'Troubleshooting.',
], [
    'Shell scripting and automation.',
    'Containers and virtualisation.',
    'Logging and monitoring.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://www.comptia.org/en-us/certifications/linux/">CompTIA Linux+</a>: the certification the course prepares for. The current
exam is V8 (XK0-006, launched July 15, 2025); CompTIA estimates its retirement in 2028.</li>
<li>William Shotts, <a href="https://linuxcommand.org/tlcl.php"><em>The Linux Command Line</em></a>: a free book for the command-line half of
the course.</li>
<li>A Linux virtual machine or laboratory server to install, break and repair.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + ONET_ADMIN + '''
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Carriers' own pages: <a href="https://catalog.broward.edu/course-descriptions/cts/">Broward's CTS course descriptions</a> (with hours and
fees).</li>
<li>The same subject under other Florida numbers: <a href="/courses/CTS1111">CTS1111</a>, the lecture form (Chipola 2 credits, Gulf Coast 3,
Miami Dade 4); <a href="/courses/CTS2106C">CTS2106C</a> (<em>Linux+</em> at Pensacola State); and <a href="/courses/CTS2321">CTS2321</a>, which
St. Petersburg teaches as Linux+.</li>
<li>What it leads to at Broward: its catalogue lists CTS1111C as a prerequisite for several later CTS courses.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Broward College', 'Linux +', '4', '<strong>64</strong> (32 lecture + 32 laboratory); $38 laboratory fee'),
    ('Tallahassee State College', 'Linux+', '4', 'not published'),
]) + '''
<p>Both carry it at 4 credits. The guide's 64 hours is Broward's published figure. No prerequisite is listed in Broward's catalogue;
Tallahassee State's was not found.</p>
<h3>Transfer</h3>
<p>CTS1111C is a workforce (A.S.-side) course. A student moving between colleges should check how the receiving college counts a 4-credit
Linux+ course against its own Linux course, which may be CTS1111 (2 to 4 credits), CTS2106C or CTS2321.</p>
''' + AI_LINUX

# ================================================================ CET2880
H2880 = '''<h2>Course Description</h2>
<p><strong>CET2880</strong> carries the statewide title <em>Data Forensics</em>: an introduction to investigating computers and digital
evidence. Two public colleges carry it, each at 3 credits: Lake-Sumter State (<em>Digital Forensics</em>) and Pasco-Hernando State
(<em>Introduction to Computer Forensics</em>).</p>
<p>Pasco-Hernando's description: <em>"Introduction to computer forensics reflects the need for conducting professional computing investigations.
Students will explore general computer investigations, security issues with operating systems, setup and maintenance of a computer forensics
lab, use of computer forensics tools, digital evidence controls, data acquisition and analysis, email investigations and the preparation of
investigation reports. Lab fee required."</em></p>
<p>Lake-Sumter's course, part of its Cybersecurity A.S., applies <em>"IT system forensics, investigation, and response skills"</em>: the tools,
techniques and methods of computer forensics, incident and intrusion response, and hands-on work with standard forensic tools <em>"necessary to
successfully carry out a computer forensic investigation leading to prosecution of perpetrators."</em></p>
''' + lo([
    'Explain the stages of a digital forensic investigation and the legal and ethical limits on it.',
    'Preserve and document digital evidence, keeping a chain of custody.',
    'Acquire data from storage media and verify the copy with hash values.',
    'Analyse file systems, operating-system artefacts and email with standard forensic tools.',
    'Write an investigation report that another examiner, a manager or a court can follow.',
], [
    'Commonly covered (Pasco-Hernando): set up and maintain a forensics laboratory.',
    'Commonly covered (Lake-Sumter): respond to incidents and intrusions.',
    'Commonly covered: mobile-device, network and cloud evidence.',
], [
    'Computer investigations and the role of the examiner.',
    'Evidence handling and chain of custody.',
    'Data acquisition and imaging.',
    'File-system and operating-system analysis.',
    'Email investigations.',
    'Reporting.',
], [
    'The forensics laboratory.',
    'Incident and intrusion response.',
    'Mobile, network and cloud forensics.',
    'Emerging technologies.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://csrc.nist.gov/pubs/sp/800/86/final">NIST SP 800-86, <em>Guide to Integrating Forensic Techniques into Incident
Response</em></a>: the federal guide to the forensic process of collection, examination, analysis and reporting.</li>
<li><a href="https://csrc.nist.gov/pubs/sp/800/61/r3/final">NIST SP 800-61 Rev. 3</a>: incident response recommendations, for the
response half of Lake-Sumter's course.</li>
<li>A forensic workstation or virtual machines with imaging and analysis tools (Pasco-Hernando charges a laboratory fee).</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + ONET_FOR + '\n' + ONET_SEC + '''
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Carriers' own pages: <a href="https://phsc.smartcatalogiq.com/en/2026-2027/catalog-and-student-handbook/courses/cet-computer-engineering-technology/2000/cet-2880">Pasco-Hernando's
catalogue entry</a> (2026-27).</li>
<li>The same subject under other Florida numbers: <a href="/courses/CET2880C">CET2880C</a>, the lecture-and-laboratory form, at five colleges
(South Florida State, Northwest Florida State and Valencia at 3 credits; Miami Dade and Tallahassee State at 4).</li>
<li>Courses before it: at Pasco-Hernando, CTS1110 (or A+ certification) and CNT1000.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Lake-Sumter State College', 'Digital Forensics', '3', '3 hours a week'),
    ('Pasco-Hernando State College', 'Introduction to Computer Forensics', '3', 'not published; laboratory fee'),
]) + '''
<p>Both carry it at 3 credits. The guide's 45 hours is 3 credits at 15 contact hours a credit, matching the 3 weekly hours Lake-Sumter gives.
Prerequisites: Pasco-Hernando, CTS 1110 (or A+ certification) and CNT 1000; Lake-Sumter's was not found.</p>
<h3>Evidence and the law</h3>
<p>Forensic work is only useful if the evidence survives scrutiny, so the course stresses documentation and chain of custody. Examining a
device without the owner's consent or legal authority can itself be a crime (Chapter 815 of the Florida Statutes covers computer offences), so
practise only on laboratory images and devices you are authorised to examine.</p>
<h3>Transfer</h3>
<p>CET2880 is a workforce (A.S.-side) course. A student moving to a college that uses CET2880C should check the credit (3 or 4) and ask whether
the laboratory form is required in its place.</p>
''' + AI_SEC.replace('A generated rule, policy or exploit', 'A generated finding or timeline')

PRE = {
    'CTS2318': 'Florida Gateway: CTS1170. Pensacola State: CTS2120C. Santa Fe: not found. A management course; assumes an introductory security course.',
    'CTS4348': ('Upper division. West Florida: COP 4634 or COP 4610 or CGS 3763. Florida International: CGS 3767. South Florida: not found '
                '(state record ends 1 Aug 2027).'),
    'CTS1106': 'Hillsborough: CGS 1000 as prerequisite or corequisite. Northwest Florida State: none found. For students new to Linux.',
    'CTS1111C': 'None listed at Broward; Tallahassee State: not found. Both carry it at 4 credits (Broward 64 hours: 32 lecture + 32 lab).',
    'CET2880': 'Pasco-Hernando: CTS 1110 (or A+ certification) and CNT 1000. Lake-Sumter: not found. Practise only on authorised evidence.',
}

NOTES = {
    'CTS2318': dict(
        summary='Three public carriers, all at 3 credits, three titles, one shared description.',
        hours_source='derived', derived_contact_hours=45, derivation=CONV_L,
        offerings=[off('FGC', 'Florida Gateway College', 'Risk Management', 3, None, 'Prereq CTS1170; Cybersecurity A.S. elective.'),
                   off('PESC', 'Pensacola State College', 'Information Security Management', 3, None, 'Prereq CTS2120C; loosely follows CISM; SP, SU.'),
                   off('SFC', 'Santa Fe College', 'Information Security Risk Management', 3, None, 'Same description.')]),
    'CTS4348': dict(
        summary='Three state universities, all at 3 credits. None publishes contact hours.',
        hours_source='derived', derived_contact_hours=45, derivation=CONV_L,
        offerings=[off('FIU', 'Florida International University', 'Unix System Administration', 3, None, 'Prereq CGS3767.'),
                   off('USF', 'University of South Florida', 'Linux Administration', 3, None, 'State record end date 2027-08-01.'),
                   off('UWF', 'University of West Florida', 'Linux System Administration', 3, None, 'Prereq COP4634 or COP4610 or CGS3763.')]),
    'CTS1106': dict(
        summary='Two public carriers, both at 3 credits. None publishes contact hours.',
        hours_source='derived', derived_contact_hours=45, derivation=CONV_L,
        offerings=[off('HC', 'Hillsborough College', 'Introduction to Linux', 3, None, 'Pre/coreq CGS 1000.'),
                   off('NWFSC', 'Northwest Florida State College', 'Fundamentals of UNIX', 3, None, 'Syllabus title Fundamentals of Linux.')]),
    'CTS1111C': dict(
        summary='Two public carriers, both at 4 credits. Broward publishes 64 hours (32 lecture + 32 lab).',
        hours_source='published', derived_contact_hours=None, derivation='',
        offerings=[off('BC', 'Broward College', 'Linux +', 4, 64, '32 lecture + 32 lab; $38 lab fee.'),
                   off('TSC', 'Tallahassee State College', 'Linux+', 4, None, 'Description not found.')]),
    'CET2880': dict(
        summary='Two public carriers, both at 3 credits. Lake-Sumter gives 3 hours a week.',
        hours_source='derived', derived_contact_hours=45, derivation=CONV_L,
        offerings=[off('LSSC', 'Lake-Sumter State College', 'Digital Forensics', 3, None, '3 hours a week; Cybersecurity A.S.'),
                   off('PHSC', 'Pasco-Hernando State College', 'Introduction to Computer Forensics', 3, None,
                       'Prereq CTS 1110 (or A+) and CNT 1000; lab fee.')]),
}

GUIDES = {
    'CTS2318': ('Information Security Management / Risk Management (CTS2318)', H2318, 3, 45),
    'CTS4348': ('UNIX / Linux System Administration (CTS4348)', H4348, 3, 45),
    'CTS1106': ('Introduction to UNIX / Linux (CTS1106)', H1106, 3, 45),
    'CTS1111C': ('Linux+ with Laboratory (CTS1111C)', H1111C, 4, 64),
    'CET2880': ('Data Forensics / Digital Forensics (CET2880)', H2880, 3, 45),
}

for cid, (title, html, cr, hrs) in GUIDES.items():
    d = {'title': title, 'html_content': html.strip(), 'credits': cr, 'contact_hours': hrs, 'prerequisites': PRE[cid], 'version': '1.0',
         'offering_notes': NOTES[cid]}
    json.dump(d, open('drafts/%s_guide.json' % cid, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(cid, len(d['html_content']), len(d['prerequisites']))
