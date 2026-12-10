# -*- coding: utf-8 -*-
"""Batch 299: drafts for CET2894C, CET4885, CET6882, CTS1106C, CTS1132C, CTS1321, CTS1387, CTS1387C, CTS2106C, CTS2301C.
    python scratchpad/b299/g.py   (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import (AI_LINUX, AI_SEC, ATTACK, CSF, IR, LINUXPLUS, NICE, O_ADMIN, O_SEC, O_SUPPORT, SECPLUS, TLCL, lo, off,  # noqa: E402
                    table, write)

CONV = "Florida's convention of 15 contact hours per credit for a lecture course."
CONVC = "Florida's convention of 60 contact hours for a 3-credit integrated lecture-and-laboratory (C) course."
CONVG = "the usual 15 contact hours per credit for a graduate lecture course."
CCDC = ('<li><a href="https://ccdc.io/">National Collegiate Cyber Defense Competition (NCCDC)</a>: the national team competition in which '
        'students defend a working network against a live red team.</li>\n')
FW = ('<li><a href="https://csrc.nist.gov/pubs/sp/800/41/r1/final">NIST SP 800-41 Rev. 1</a>, <em>Guidelines on Firewalls and Firewall '
      'Policy</em> (September 2009).</li>\n')
SP86 = ('<li><a href="https://csrc.nist.gov/pubs/sp/800/86/final">NIST SP 800-86</a>, <em>Guide to Integrating Forensic Techniques into '
        'Incident Response</em> (August 2006): old, but still the federal starting point for the forensic process.</li>\n')
O_FOR = ('<li>Digital forensics (O*NET <a href="https://www.onetonline.org/link/summary/15-1299.06">15-1299.06 Digital Forensics '
         'Analysts</a>). O*NET reports this specialism\'s wage and employment figures under the aggregate <em>Computer Occupations, All '
         'Other</em>, so they are not figures for forensics analysts alone.</li>\n')
LPIC1 = ('<li><a href="https://www.lpi.org/our-certifications/lpic-1-overview/">LPIC-1</a> (Linux Professional Institute): current version '
         '5.0, two exams, 101-500 and 102-500, valid for five years.</li>\n')
LE = ('<li><a href="https://www.lpi.org/our-certifications/linux-essentials-overview/">LPI Linux Essentials</a>, the entry-level Linux '
      'certificate.</li>\n')
APLUS = ('<li><a href="https://www.comptia.org/en-us/certifications/a/">CompTIA A+</a>: two exams, Core 1 (hardware and networking) and '
         'Core 2 (operating systems and security), taken in either order.</li>\n')
NFC_BOX = ('<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>North Florida College</em> carries %s in '
           'Florida\'s public colleges and universities, and the state record gives only its title, <em>%s</em>, and 3 credits. North '
           'Florida College\'s 2026-27 catalogue lists no CTS courses at all, so the course may no longer be taught. This guide sets out what '
           'the record shows and what a course of this kind commonly covers. Check with the college before relying on it.</div>\n')


def tab(inst, title, cr, hrs):
    return table([(inst, title, cr, hrs)])


# ================================================================ CET2894C
H = '''<h2>Course Description</h2>
<p>Only <strong>Valencia College</strong> carries <strong>CET2894C Projects in Cyber Security: Capstone Course</strong> among Florida's
public colleges and universities, at 3 credits (2 lecture and 2 laboratory hours a week). Valencia's description: <em>"The overarching
objective of this course is to sharpen the student's Cyber Defense skills by preparing for and participating in Cyber Defense competitions at
both the regional and national level. Specifically, students will be able to apply the skills, methodologies, tools, and practices they
learned in previous Cyber Security-related courses to inventory a live network; conduct assessments and needs analysis; harden information
systems, monitor the network infrastructure, detect and thwart attacks, respond to incidents, and prepare adequate reports."</em> Special fee
$50.</p>
<p>It comes at the end of Valencia's security sequence: the prerequisites are <a href="/courses/CET2890C">CET2890C</a> and
<a href="/courses/CET2892C">CET2892C</a>. It is a capstone, not a lecture course: much of the grade comes from team work on a live network
and from written findings, and the competition preparation follows the collegiate cyber defense format, where a student team keeps a
business network running while a red team attacks it.</p>
''' + lo([
    'Design a network.',
    'Implement security controls aligned with Blue Team (defensive) methods.',
    'Critique a network design from the Red Team (attacker) point of view.',
    'Document findings together with their remediation.',
    'Inventory a live network, assess it, harden it, monitor it, and detect and respond to attacks, as the description lists.',
], [
    'Commonly covers: competing in a regional cyber defense competition (participation depends on the college and the year).',
    'Commonly covers: business tasks ("injects") completed under time pressure during a defence exercise.',
], [
    'Network design.',
    'Blue Team controls: hardening, monitoring, detection.',
    'Red Team critique of a design.',
    'Incident response.',
    'Reporting findings and remediation.',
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
<li>Valencia's catalogue page for its <a href="https://catalog.valenciacollege.edu/coursedescriptions/coursesoffered/cet/">CET courses</a>.</li>
<li>The same statewide subject without the lab suffix: <a href="/courses/CET2894">CET2894</a> Capstone in Cybersecurity (Eastern Florida
State).</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('Valencia College', 'Projects in Cyber Security: Capstone Course', '3', '60 (2 lecture + 2 lab hours a week)') + '''
<p>Valencia carries it at 3 credits with 2 lecture and 2 laboratory hours a week, 60 contact hours over a 15-week term. Eastern Florida
State teaches the same statewide subject as <a href="/courses/CET2894">CET2894</a> (no suffix): one capstone filed two ways.</p>
<h3>Authorisation</h3>
<p>Defensive and offensive work happens only on the networks the course or the competition provides, inside its rules. Unauthorised access is
a crime under federal law and Chapter 815 of the Florida Statutes.</p>
''' + AI_SEC
write('CET2894C', 'Projects in Cyber Security: Capstone Course', H, 3, 60,
      'CET 2890C and CET 2892C, as Valencia College, the only carrier, lists them. Special fee $50. Taken at the end of the security '
      'sequence.',
      dict(summary='One carrier, Valencia College, 3 credits, 2 lecture + 2 lab hours a week.', hours_source='published', offerings=[
          off('VC', 'Valencia College', 'Projects in Cyber Security: Capstone Course', 3, 60,
              '2 lecture + 2 lab hours a week; special fee $50; prerequisites CET 2890C and CET 2892C.')]))

# ================================================================ CET4885
H = '''<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>Daytona State College</em> carries CET4885 in Florida's
public colleges and universities, and it publishes one sentence about it. The course was in Daytona State's 2019-20 and 2021-22 catalogues
but is not in the catalogues from 2022-23 to 2026-27, although the state record still lists it. This guide sets out what the record shows and
what a course of this kind commonly covers. Check with the college before relying on it.</div>
<p>The statewide course record (SCNS) lists <strong>CET4885 Digital Forensics for Information Security</strong> at Daytona State College
at 3 credits, upper division, effective June 2015. Its statewide title is <em>Investigative Digital Technology</em>. Daytona State's
2021-22 catalogue described it in one sentence: <em>"This course will provide students with the fundamental principles of digital forensics
with an emphasis on the skills needed by information security professionals."</em> The prerequisites were CET 4884 (Security Methods and
Practice) and CIS 4360 (Applied Cybersecurity).</p>
<p>⚠ <strong>Where the subject is now.</strong> Daytona State's 2026-27 catalogue teaches digital forensics in its bachelor's programme as
<a href="/courses/CET4860">CET4860</a> <em>Introduction to Digital Forensics</em> (3 credits, prerequisite CIS 4360; forensic process,
duplication, authentication, file recovery, file systems, artifacts and tools), followed by <a href="/courses/CET4861">CET4861</a> and
<a href="/courses/CET4862">CET4862</a>. A student looking for digital forensics at Daytona State should start with CET4860.</p>
''' + lo([
    'Explain the fundamental principles of digital forensics.',
    'Apply forensic skills in an information security setting.',
], [
    'Commonly covers: preserving evidence and keeping a chain of custody.',
    'Commonly covers: making and verifying a forensic image with hash values.',
    'Commonly covers: recovering deleted files and reading file-system artifacts.',
    'Commonly covers: writing a forensic report.',
], [
    'Principles of digital forensics.',
    'Forensics in information security and incident response.',
], [
    'Evidence handling and chain of custody.',
    'Forensic imaging and hashing.',
    'File systems and file recovery.',
    'Forensic tools.',
    'Reporting.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + SP86 + IR + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_FOR + O_SEC + NICE + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Daytona State's catalogue entry for <a href="https://daytonastate.smartcatalogiq.com/en/2026-2027/college-catalog/course-descriptions/cet-computer-electronic-tech/4000/cet4860">CET4860
Introduction to Digital Forensics</a> (2026-27), the course it teaches now.</li>
<li>The same subject under other Florida numbers: <a href="/courses/CET4860">CET4860</a>, <a href="/courses/CET4861">CET4861</a>,
<a href="/courses/CET4862">CET4862</a>, and at lower division <a href="/courses/CET2880">CET2880</a> and
<a href="/courses/CET2880C">CET2880C</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('Daytona State College', 'Digital Forensics for Information Security', '3', 'not published') + '''
<p>No contact hours are published; the guide's 45 hours is derived from ''' + CONV + ''' Older Daytona State transcripts may carry CET4885
for forensics work the college now records under CET4860.</p>
''' + AI_SEC
write('CET4885', 'Digital Forensics for Information Security', H, 3, 45,
      'CET 4884 and CIS 4360, as Daytona State College, the only carrier, last listed them (2021-22). The course is not in its catalogues '
      'since 2022-23; its forensics course now is CET 4860 (prerequisite CIS 4360). Ask the college before registering.',
      dict(summary='One carrier, Daytona State College, 3 credits; not in its catalogues since 2022-23.', hours_source='derived',
           derived_contact_hours=45, derivation=CONV, offerings=[
               off('DSC', 'Daytona State College', 'Digital Forensics for Information Security', 3, None,
                   'Last catalogued 2021-22; prerequisites CET 4884 and CIS 4360.')]))

# ================================================================ CET6882
H = '''<h2>Course Description</h2>
<p>Only the <strong>University of West Florida</strong> carries <strong>CET6882 Network Performance Monitoring and Security</strong>, a
graduate course of 3 semester hours in the Department of Cybersecurity and Information Technology. UWF's description: <em>"Students enrolled
in the MSIT program take a sequence of courses related to Information processing, analytics and security. This course examines network
performance, strategies to optimize network performance and protocols related to network security. Students should have a basic
understanding of computer networks."</em> It may not be repeated for credit.</p>
<p>It is one of the required core courses of UWF's <strong>M.S. in Information Technology</strong>, alongside data analytics, cloud computing
architecture and security, and trends in IT. Students without the background are admitted subject to two undergraduate proficiency courses,
CGS 3763 Operating Systems Concepts and CNT 3004 Introduction to Networks.</p>
''' + lo([
    'Analyze data collected on network performance and implement strategies to improve it.',
    'Implement and monitor network authentication, authorization and accounting (AAA) protocols.',
    'Examine types of network security attack and strategies to mitigate them.',
    'Analyze and use network backup and recovery tools and strategies.',
], [
    'Commonly covers: comparing penetration testing with vulnerability scanning.',
    'Commonly covers: connecting a cloud virtual private cloud (VPC) to a local network over a VPN.',
], [
    'Network performance monitoring with industry-standard tools.',
    'Network performance management strategies.',
    'Network authentication and accounting.',
    'Network security protocols and standards; security analyzers.',
    'Wireless security attacks and defences.',
    'Host and application security; malware detection, analysis and prevention.',
    'Social engineering.',
    'Risk mitigation and disaster recovery.',
    'Symmetric and asymmetric cryptography.',
], [
    'Penetration testing versus vulnerability scanning.',
    'Cloud VPC and VPN connections through a gateway.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Network monitoring and analysis tools (packet capture, flow and performance monitors) in a lab or cloud environment.</li>
''' + FW + CSF + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_ADMIN + O_SEC + NICE + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>UWF's <a href="https://catalog.uwf.edu/graduate/informationtechnology/">Information Technology, M.S.</a> (2026-27 catalogue) and its
<a href="https://catalog.uwf.edu/courseinformation/courses/cet/">CET course list</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('University of West Florida', 'Network Performance Monitoring and Security', '3', 'not published') + '''
<p>UWF publishes no contact hours; the guide's 45 hours is derived from ''' + CONVG + ''' The Fall 2026 section was taught as section 80738.
</p>
<h3>Graduate course</h3>
<p>It is a graduate course for students admitted to UWF's MSIT programme; it does not count toward an undergraduate degree. A graduate
programme elsewhere may accept it as transfer credit only within its own limit (UWF itself takes at most six transferred hours into the
MSIT).</p>
''' + AI_SEC
write('CET6882', 'Network Performance Monitoring and Security', H, 3, 45,
      'Admission to UWF\'s M.S. in Information Technology; a basic understanding of computer networks. Students admitted without the background '
      'take CGS 3763 and CNT 3004 first. Graduate course; UWF is the only carrier.',
      dict(summary='One carrier, University of West Florida, 3 semester hours (graduate); no published contact hours.',
           hours_source='derived', derived_contact_hours=45, derivation=CONVG, offerings=[
               off('UWF', 'University of West Florida', 'Network Performance Monitoring and Security', 3, None,
                   'Required core course of the M.S. in Information Technology.')]))

# ================================================================ CTS1106C
H = '''<h2>Course Description</h2>
''' + NFC_BOX % ('CTS1106C', 'Introduction to UNIX') + '''<p>The statewide course record (SCNS) lists <strong>CTS1106C Introduction to
UNIX</strong> at North Florida College from August 2009, at 3 credits, with no end date. The statewide title is the same. The C suffix means
integrated lecture and laboratory.</p>
<p>Other Florida colleges now teach the subject as Linux, under the lecture number <a href="/courses/CTS1106">CTS1106</a> (Hillsborough,
Northwest Florida State) and under <a href="/courses/CTS2106">CTS2106</a>. The skills carry over: Linux is a UNIX-like system and uses the
same shells, commands and file permissions.</p>
''' + lo([
    'Use a UNIX or Linux command line to move around the file system and manage files and directories.',
    'Set file permissions and ownership.',
    'Use a text editor and basic shell commands.',
], [
    'Commonly covers: pipes, redirection and filters such as grep.',
    'Commonly covers: simple shell scripts.',
    'Commonly covers: processes, users and basic system administration.',
], [
    'The UNIX/Linux command line and shell.',
    'The file system, files and directories.',
    'Permissions and ownership.',
], [
    'Pipes, redirection and filters.',
    'Text editors (vi, nano).',
    'Shell scripting.',
    'Processes and users.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + TLCL + LE + LINUXPLUS + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SUPPORT + O_ADMIN + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The same subject under other Florida numbers: <a href="/courses/CTS1106">CTS1106</a>, <a href="/courses/CTS2106">CTS2106</a>,
<a href="/courses/CTS1387">CTS1387</a> and <a href="/courses/CTS1387C">CTS1387C</a> (also North Florida College).</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('North Florida College', 'Introduction to UNIX', '3', 'not published') + '''
<p>No contact hours are published; the guide's 60 hours is derived from ''' + CONVC + '''</p>
''' + AI_LINUX
write('CTS1106C', 'Introduction to UNIX', H, 3, 60,
      'Not published. North Florida College is the only carrier, and its 2026-27 catalogue lists no CTS courses. Ask the college whether the '
      'course is still offered before registering.',
      dict(summary='One carrier, North Florida College, 3 credits; not in its 2026-27 catalogue.', hours_source='derived',
           derived_contact_hours=60, derivation=CONVC, offerings=[
               off('NFC', 'North Florida College', 'Introduction to UNIX', 3, None,
                   'On the state record since August 2009; not in the 2026-27 catalogue.')]))

# ================================================================ CTS1132C
H = '''<h2>Course Description</h2>
<p>Only <strong>Polk State College</strong> carries <strong>CTS1132C Operating Systems and Security</strong> among Florida's public
colleges and universities, at 3 credits (3 lecture hours and 1 laboratory hour a week). Polk State's description: <em>"This course prepares
professionals to support desktops, laptop computers, and mobile devices by providing the information and skills needed to obtain CompTIA A+
Core 2 Certification and work effectively in this fast-paced field. The curriculum covers IT technical support fundamentals using the CompTIA
A+ Core 2 Exam objectives and provides a thorough study of current technologies, techniques, and industry standards in this dynamic area of
support services. The student reviews updated software and security protocols, Linux and Mac operating systems, troubleshooting, and mobile
devices."</em></p>
<p>It is part of Polk State's A.S. in Network Systems Engineering Technology (Infrastructure and Security specializations) and is not an
A.A. elective.</p>
<p>⚠ <strong>The statewide title names the other half of A+.</strong> SCNS titles the number <em>A+ Hardware II</em>, but CompTIA's A+ is
two exams: Core 1 is hardware and networking, and Core 2 is operating systems and security. Polk State's course prepares for Core 2. A
student who needs the hardware half should look at <a href="/courses/CET1178">CET1178</a>; the closest match elsewhere in Florida is
<a href="/courses/CET1179C">CET1179C</a>.</p>
''' + lo([
    'Install, configure and support Windows, Linux and macOS on desktops and laptops.',
    'Support mobile devices and their operating systems.',
    'Apply security measures to workstations and mobile devices.',
    'Troubleshoot operating system, software and security problems.',
    'Prepare for the CompTIA A+ Core 2 exam.',
], [
    'Commonly covers: operational procedures (documentation, change management, safety, professional communication).',
    'Commonly covers: malware removal and recovery.',
], [
    'Operating systems: Windows, Linux and macOS.',
    'Mobile devices.',
    'Software and security protocols.',
    'Troubleshooting.',
    'A+ Core 2 exam objectives.',
], [
    'Operational procedures.',
    'Malware removal.',
    'Scripting and remote access basics.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + APLUS + SECPLUS + '''<li>A lab of Windows, Linux and macOS machines or virtual machines, and mobile devices, for the troubleshooting
work.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SUPPORT + O_ADMIN + O_SEC + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Polk State's catalogue entry for <a href="https://catalog.polk.edu/preview_course_nopop.php?catoid=54&amp;coid=88173">CTS 1132C</a>
(2025-26).</li>
<li>Other Florida A+ courses: <a href="/courses/CET1179C">CET1179C</a> (Core 2), <a href="/courses/CET1178">CET1178</a> (Core 1),
<a href="/courses/CET1270">CET1270</a> and <a href="/courses/CET1271">CET1271</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('Polk State College', 'Operating Systems and Security', '3', '60 (3 lecture + 1 lab hours a week)') + '''
<p>Polk State lists 3 lecture hours and 1 laboratory hour a week for 3 credits, which is 60 contact hours over a 15-week term.</p>
<h3>Certification</h3>
<p>The course prepares for the Core 2 exam; the A+ certification needs both Core 1 and Core 2. The exam fee is separate from tuition
unless the college says otherwise.</p>
''' + AI_SEC
write('CTS1132C', 'Operating Systems and Security (CompTIA A+ Core 2)', H, 3, 60,
      'None listed by Polk State College, the only carrier. Part of its A.S. in Network Systems Engineering Technology. The statewide title '
      '"A+ Hardware II" is misleading: the course prepares for A+ Core 2 (operating systems and security).',
      dict(summary='One carrier, Polk State College, 3 credits, 3 lecture + 1 lab hours a week.', hours_source='published', offerings=[
          off('PSC', 'Polk State College', 'Operating Systems and Security', 3, 60,
              '3 lecture + 1 lab hours a week; A+ Core 2 preparation; not an A.A. elective.')]))

# ================================================================ CTS1321
H = '''<h2>Course Description</h2>
<p>Only <strong>Eastern Florida State College</strong> carries <strong>CTS1321 Linux Networking and System Administration</strong> among
Florida's public colleges and universities, at 3 credits, under that title since August 2026. Eastern Florida's description: <em>"This
foundational hands-on course introduces students to core concepts in Linux networking and system administration. Key topics include Linux
installation methods and setup procedures; Command-line proficiency using Bourne and Bash shells; configuration of network servers and client
systems; design and management of local area networks (LANs); basics of Linux shell scripting; implementation of Linux-based network security
tools; and the use of essential system administration and networking commands and utilities."</em> It carries a lab fee. The statewide title
is <em>Linux System Administration</em>: the same subject.</p>
<p>No prerequisite is listed. It is a foundation course: Eastern Florida's <a href="/courses/CET2890C">CET2890C</a> <em>Cybersecurity</em>
requires it, together with CTS 1383 and CTS 2120C.</p>
''' + lo([
    'Install Linux and set it up.',
    'Work at the command line in the Bourne and Bash shells.',
    'Configure network servers and client systems on Linux.',
    'Design and manage a local area network.',
    'Write basic shell scripts.',
    'Implement Linux-based network security tools.',
    'Use the essential system administration and networking commands and utilities.',
], [
    'Commonly covers: users, groups and permissions.',
    'Commonly covers: services such as SSH, DNS and DHCP.',
    'Commonly covers: CompTIA Linux+ objectives.',
], [
    'Linux installation methods.',
    'Bourne and Bash shells.',
    'Network servers and clients.',
    'LAN design and management.',
    'Shell scripting basics.',
    'Linux network security tools.',
    'Administration and networking commands.',
], [
    'Users, groups and permissions.',
    'Network services.',
    'Firewalls on Linux.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + TLCL + LINUXPLUS + LPIC1 + '''<li>Linux virtual machines on a lab network.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_ADMIN + O_SUPPORT + O_SEC + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Eastern Florida State's catalogue page for its <a href="https://catalog.easternflorida.edu/course-descriptions-information/cts/">CTS
courses</a> (2026-27).</li>
<li>The same subject under other Florida numbers: <a href="/courses/CTS2321">CTS2321</a> Linux System Administration,
<a href="/courses/CET2660C">CET2660C</a> Linux Networking and Security and <a href="/courses/CTS2301C">CTS2301C</a> Linux Administration
I.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('Eastern Florida State College', 'Linux Networking and System Administration', '3', 'not published') + '''
<p>Eastern Florida does not publish contact hours; the guide's 45 hours is derived from ''' + CONV + ''' The number has no C suffix, but the
course is described as hands-on and carries a lab fee, so expect lab work. Spring 2027 sections include a hybrid section.</p>
''' + AI_LINUX
write('CTS1321', 'Linux Networking and System Administration', H, 3, 45,
      'None listed by Eastern Florida State College, the only carrier. Lab fee. It is a prerequisite for EFSC\'s CET 2890C Cybersecurity.',
      dict(summary='One carrier, Eastern Florida State College, 3 credits; no published contact hours.', hours_source='derived',
           derived_contact_hours=45, derivation=CONV, offerings=[
               off('EFSC', 'Eastern Florida State College', 'Linux Networking and System Administration', 3, None,
                   'Title effective August 2026; lab fee.')]))

# ================================================================ CTS1387
H = '''<h2>Course Description</h2>
<p>Only <strong>St. Johns River State College</strong> carries <strong>CTS1387 Introduction to Linux</strong> among Florida's public colleges
and universities, at 3 credits and 3 contact hours a week. Its 2025-26 catalogue: <em>"The course entails a thorough coverage of the new
version of the leading Linux certification from Linux Professional Institute. The course covers the objectives and materials presented in the
LPIC-1 exams to include command line tools, managing software, configuring hardware, managing file and file systems, working with X window
system, basic administration of users, files permissions, and basic networking."</em> It is offered fall, spring and summer. The statewide
title is <em>Linux/UNIX Fundamentals - AS only</em>.</p>
<p>The prerequisite is CGS 1060 with a grade of C or better. It is part of St. Johns River's A.S. in Computer Programming and Analysis, its
A.S. in Network Systems Technology and its Network Server Administration certificate.</p>
''' + lo([
    'Use command-line tools to manage a Linux system.',
    'Install, update and remove software with package managers.',
    'Configure hardware.',
    'Manage files and file systems.',
    'Work with the X Window System.',
    'Administer users and file permissions.',
    'Configure basic networking.',
], [
    'Commonly covers: shell scripting.',
    'Commonly covers: boot process and system services.',
    'Commonly covers: preparation for the LPIC-1 exams.',
], [
    'Command-line tools.',
    'Software management.',
    'Hardware configuration.',
    'Files and file systems.',
    'The X Window System.',
    'Users and permissions.',
    'Basic networking.',
], [
    'Shell scripting.',
    'Boot and services.',
    'LPIC-1 exam objectives.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + LPIC1 + TLCL + LINUXPLUS + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SUPPORT + O_ADMIN + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>St. Johns River's catalogue entry for <a href="https://catalog.sjrstate.edu/preview_course_nopop.php?catoid=2&amp;coid=1251">CTS
1387</a> (2025-26).</li>
<li>The same subject under other Florida numbers: <a href="/courses/CTS1387C">CTS1387C</a> (North Florida College),
<a href="/courses/CTS1106">CTS1106</a>, <a href="/courses/CTS2106">CTS2106</a> and <a href="/courses/CTS1111">CTS1111</a> Linux+.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('St. Johns River State College', 'Introduction to Linux', '3', '45 (3 hours a week)') + '''
<p>St. Johns River lists 3 contact hours a week for 3 credits, 45 over a 15-week term.</p>
<h3>Transfer</h3>
<p>The statewide title marks it "AS only": it is built for an A.S. degree and is not designed to transfer as part of an A.A. It may count as an
elective toward a related bachelor's degree; ask the receiving institution.</p>
''' + AI_LINUX
write('CTS1387', 'Introduction to Linux', H, 3, 45,
      'CGS 1060 with a grade of C or better, as St. Johns River State College, the only carrier, lists it.',
      dict(summary='One carrier, St. Johns River State College, 3 credits, 3 contact hours a week.', hours_source='published', offerings=[
          off('SJRSC', 'St. Johns River State College', 'Introduction to Linux', 3, 45,
              'Fall, spring, summer; prerequisite CGS 1060 (grade C); LPIC-1 objectives.')]))

# ================================================================ CTS1387C
H = '''<h2>Course Description</h2>
''' + NFC_BOX % ('CTS1387C', 'Linux/UNIX Fundamentals') + '''<p>The statewide course record (SCNS) lists <strong>CTS1387C Linux/UNIX
Fundamentals</strong> at North Florida College from August 2014, at 3 credits, with no end date. The statewide title is <em>Linux/UNIX
Fundamentals - AS only</em>: a course built for an A.S. degree. The C suffix means integrated lecture and laboratory.</p>
<p>The lecture number <a href="/courses/CTS1387">CTS1387</a> carries the same statewide subject at St. Johns River State College, where
it covers the LPIC-1 objectives; that is the closest published description of what a course with this title teaches.</p>
''' + lo([
    'Use the Linux/UNIX command line to manage files and directories.',
    'Set file permissions and administer users.',
    'Install and manage software.',
], [
    'Commonly covers: file systems and storage.',
    'Commonly covers: basic networking.',
    'Commonly covers: shell scripting.',
    'Commonly covers: LPIC-1 or CompTIA Linux+ objectives.',
], [
    'The command line and shell.',
    'Files, directories and permissions.',
    'Users and software management.',
], [
    'File systems.',
    'Basic networking.',
    'Shell scripting.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + TLCL + LE + LPIC1 + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SUPPORT + O_ADMIN + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The same subject under other Florida numbers: <a href="/courses/CTS1387">CTS1387</a> (St. Johns River),
<a href="/courses/CTS1106C">CTS1106C</a> (also North Florida College), <a href="/courses/CTS1106">CTS1106</a> and
<a href="/courses/CTS2106">CTS2106</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('North Florida College', 'Linux/UNIX Fundamentals', '3', 'not published') + '''
<p>No contact hours are published; the guide's 60 hours is derived from ''' + CONVC + ''' North Florida College also carries
<a href="/courses/CTS1106C">CTS1106C</a> Introduction to UNIX on the state record; the two may overlap.</p>
''' + AI_LINUX
write('CTS1387C', 'Linux/UNIX Fundamentals', H, 3, 60,
      'Not published. North Florida College is the only carrier, and its 2026-27 catalogue lists no CTS courses. Ask the college whether the '
      'course is still offered before registering. A.S. only.',
      dict(summary='One carrier, North Florida College, 3 credits; not in its 2026-27 catalogue.', hours_source='derived',
           derived_contact_hours=60, derivation=CONVC, offerings=[
               off('NFC', 'North Florida College', 'Linux/UNIX Fundamentals', 3, None,
                   'On the state record since August 2014; not in the 2026-27 catalogue.')]))

# ================================================================ CTS2106C
H = '''<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>Pensacola State College</em> offers CTS2106C in Florida's
public colleges and universities, and it publishes a two-sentence description. This guide sets out what the record shows and what a course of
this kind commonly covers. Check the college's syllabus before relying on it.</div>
<p><strong>CTS2106C Linux+</strong> is a 3-credit course at Pensacola State College, offered fall and spring. Its 2025-26 catalogue:
<em>"Provides the conceptual knowledge and hands-on skills necessary to work with the Linux operating systems in a network administration
environment. Emphasis on updated information pertinent to the latest Linux distributions and new storage technologies such as LVM and
ext4."</em> It carries a lab fee. The prerequisite is CGS 1061C or CGS 1570C (the catalogue prints the first as "GGS 1061C"). Spring 2027
sections run on the Pensacola campus and online.</p>
<p>The statewide title is <em>Introduction to UNIX</em>; Pensacola teaches it as Linux, as every Florida carrier of the subject now does.
The title names CompTIA's Linux+ certification, but the college does not say which exam version the course follows.</p>
''' + lo([
    'Work with Linux systems in a network administration environment.',
    'Manage storage with LVM and the ext4 file system.',
], [
    'Commonly covers: installing Linux and managing software packages.',
    'Commonly covers: users, groups and permissions.',
    'Commonly covers: services, networking and security on Linux.',
    'Commonly covers: shell scripting.',
    'Commonly covers: CompTIA Linux+ exam objectives.',
], [
    'Linux in a network administration environment.',
    'Current Linux distributions.',
    'Storage: LVM and ext4.',
], [
    'Installation and package management.',
    'Users and permissions.',
    'Services and networking.',
    'Security.',
    'Shell scripting.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + LINUXPLUS + TLCL + '''<li>Linux virtual machines with spare virtual disks for the storage (LVM) exercises.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_ADMIN + O_SUPPORT + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Pensacola State's catalogue entry for <a href="https://pensacolastate.smartcatalogiq.com/en/2025-2026/catalog/courses/cts-computer-technology-and-skills/2000/cts-2106c">CTS
2106C Linux+</a> (2025-26).</li>
<li>The same subject under other Florida numbers: <a href="/courses/CTS2106">CTS2106</a> (no suffix), <a href="/courses/CTS1111">CTS1111</a>
and <a href="/courses/CTS1111C">CTS1111C</a> Linux+, and <a href="/courses/CTS1106">CTS1106</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('Pensacola State College', 'Linux +', '3', 'not published') + '''
<p>Pensacola State does not publish contact hours; the guide's 60 hours is derived from ''' + CONVC + ''' Three other colleges carry the
lecture number <a href="/courses/CTS2106">CTS2106</a>.</p>
''' + AI_LINUX
write('CTS2106C', 'Linux+', H, 3, 60,
      'CGS 1061C or CGS 1570C, as Pensacola State College, the only carrier, lists them (printed "GGS 1061C"). Lab fee. Offered fall and '
      'spring.',
      dict(summary='One carrier, Pensacola State College, 3 credits; no published contact hours.', hours_source='derived',
           derived_contact_hours=60, derivation=CONVC, offerings=[
               off('PESC', 'Pensacola State College', 'Linux +', 3, None, 'Fall and spring; lab fee; prerequisite CGS 1061C or CGS 1570C.')]))

# ================================================================ CTS2301C
H = '''<h2>Course Description</h2>
<p>Only <strong>Hillsborough College</strong> carries <strong>CTS2301C Linux Administration I</strong> among Florida's public colleges and
universities, at 3 credits. Its 2026-27 catalogue: <em>"This course is a continuation of CTS 1106 (Introduction to Linux). The focus is
hands-on Linux system administration. Topics include system administration concepts, system installation and configuration. Additional
topics include understanding the Linux file system, configuring basic system hardware and services, managing user accounts, basic system
security and backups. Major Linux variants will also be covered. This course continues with CTS 2322, Linux Administration II."</em></p>
<p>The prerequisite is <a href="/courses/CTS1106">CTS1106</a>, or permission of the instructor. It is followed by
<a href="/courses/CTS2322">CTS2322</a> Linux Administration II, and Hillsborough suggests it before several of its security courses
(CIS 2352, CIS 2353 and CIS 2381C). It appears in Hillsborough's A.S. programmes in cybersecurity, cloud computing and networking.</p>
<p>⚠ <strong>The statewide title names a different subject.</strong> SCNS titles the number <em>Linux Network File System and
Automounter</em>, a narrow topic; Hillsborough teaches a general first course in Linux administration.</p>
''' + lo([
    'Explain system administration concepts.',
    'Install and configure a Linux system.',
    'Work with the Linux file system.',
    'Configure basic system hardware and services.',
    'Manage user accounts.',
    'Apply basic system security and perform backups.',
], [
    'Commonly covers: differences between the major Linux distributions.',
    'Commonly covers: CompTIA Linux+ objectives.',
], [
    'System administration concepts.',
    'Installation and configuration.',
    'The Linux file system.',
    'Hardware and services.',
    'User accounts.',
    'Basic security and backups.',
    'Major Linux variants.',
], [
    'Network file sharing (NFS), the subject of the statewide title.',
    'Shell scripting for administration.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + LINUXPLUS + LPIC1 + TLCL + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_ADMIN + O_SUPPORT + O_SEC + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The Hillsborough sequence: <a href="/courses/CTS1106">CTS1106</a>, then this course, then <a href="/courses/CTS2322">CTS2322</a>; also
<a href="/courses/CTS2311">CTS2311</a> Linux Security.</li>
<li>The same subject under other Florida numbers: <a href="/courses/CTS2301">CTS2301</a> (no suffix), <a href="/courses/CTS2321">CTS2321</a>
Linux System Administration and <a href="/courses/CTS1321">CTS1321</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('Hillsborough College', 'Linux Administration I', '3', 'not published') + '''
<p>Hillsborough's catalogue does not publish contact hours; the guide's 60 hours is derived from ''' + CONVC + '''
<a href="/courses/CTS2301">CTS2301</a> (no suffix) is carried by Palm Beach State and Tallahassee State.</p>
''' + AI_LINUX
write('CTS2301C', 'Linux Administration I', H, 3, 60,
      'CTS 1106 (Introduction to Linux), or permission of the instructor, as Hillsborough College, the only carrier, lists it. Followed by '
      'CTS 2322.',
      dict(summary='One carrier, Hillsborough College, 3 credits; no published contact hours.', hours_source='derived',
           derived_contact_hours=60, derivation=CONVC, offerings=[
               off('HC', 'Hillsborough College', 'Linux Administration I', 3, None, 'Prerequisite CTS 1106; followed by CTS 2322.')]))
