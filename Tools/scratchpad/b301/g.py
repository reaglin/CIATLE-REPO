# -*- coding: utf-8 -*-
"""Batch 301: drafts for CTS3165, CTS3326C, CTS4121, CTS4337, CTS4348C, CTS4935, CTS5129.
    python scratchpad/b301/g.py   (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import (AI_LINUX, AI_SEC, CSF, LINUXPLUS, NICE, O_ADMIN, O_MGR, O_SEC, O_SUPPORT, SECPLUS, TLCL, lo, off,  # noqa: E402
                    table, write)

CONV = "Florida's convention of 15 contact hours per credit."
LE = ('<li><a href="https://www.lpi.org/our-certifications/linux-essentials-overview/">LPI Linux Essentials</a>: version 2.0 (exam 010-200) '
      'is current; version 1.6 (exam 010-160) is available until April 2027. 40 questions in 60 minutes, no prerequisites, valid for '
      'life.</li>\n')
RHCSA = ('<li><a href="https://www.redhat.com/en/services/certification/rhcsa">Red Hat Certified System Administrator (RHCSA)</a>, exam '
         'EX200: a hands-on exam whose tasks include shell scripts, booting and services, storage, partitions and logical volumes, network '
         'file systems, users and groups, basic firewall and SELinux configuration, and basic container management. Red Hat names its '
         'System Administration I (RH124) and II (RH134) courses as the path to it.</li>\n')
RH134 = ('<li>Red Hat\'s own <a href="https://www.redhat.com/en/services/training/rh134-red-hat-system-administration-ii">Red Hat System '
         'Administration II (RH134)</a> outline: storage, logical volumes and file systems, security and system access, the boot process '
         'and services, shell scripting, and containers.</li>\n')
REDHAT_CERTS = ('<li><a href="https://www.redhat.com/en/services/certifications">Red Hat certifications</a>: Red Hat now lists the Ansible '
                'engineer credential as EX200 (RHCSA) plus EX294, <em>Red Hat Certified Advanced System Administrator in Ansible</em>.</li>\n')
AU294 = ('<li>Red Hat\'s course <a href="https://www.redhat.com/en/services/training/au294-red-hat-linux-automation-with-ansible">Red Hat '
         'Enterprise Linux Automation with Ansible</a> (now numbered AU294; Red Hat redirects the old RH294 address to it).</li>\n')
ANSIBLE = ('<li><a href="https://docs.ansible.com/">Ansible community documentation</a>: modules, playbooks, inventories and roles.</li>\n')
SECPLUS8 = ('<li><a href="https://www.comptia.org/en-us/certifications/security/">CompTIA Security+</a>. CompTIA recommends V8, the new '
            'version; V7 stays available until it retires (the English exam on June 11, 2027).</li>\n')
CISSP = ('<li><a href="https://www.isc2.org/certifications/cissp">ISC2 CISSP</a>: eight domains; full certification needs five years of '
         'paid work in two or more of them (a degree or one of ISC2\'s listed credentials can count for one year). Someone who passes without '
         'the experience becomes an Associate of ISC2 and has six years to earn it.</li>\n')
USF_BOX = ('<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>the University of South Florida</em> carries '
           '%s in Florida\'s public colleges and universities, and its catalogue could not be read for this guide: the state record gives '
           'only the title and 3 credits. This guide sets out what the record shows and what a course of this kind commonly covers. Check '
           'USF\'s syllabus before relying on it.</div>\n')
USF_END = ('<p>The state course-numbering record lists USF\'s offering of %s with an end date of <strong>August 1, 2027</strong>, the same '
           'date it gives for USF\'s <a href="/courses/CTS4348">CTS4348</a> Linux Administration. Ask the department whether the course '
           'still runs, or what replaces it, before planning around it.</p>\n')


def tab(inst, title, cr, hrs):
    return table([(inst, title, cr, hrs)])


# ================================================================ CTS3165
H = '<h2>Course Description</h2>\n' + USF_BOX % 'CTS3165' + '''<p><strong>CTS3165 Linux Essentials</strong> is a 3-credit upper-division
course at the <strong>University of South Florida</strong>. The statewide title and USF's title are the same. "Linux Essentials" is also the
name of the Linux Professional Institute's entry-level certificate, and a course of this title commonly follows its topics: what Linux and
open source are, finding your way at the command line, working with files and text, simple scripts, and users, groups and permissions. USF
publishes no description that could be read for this guide, so whether the course prepares for that certificate is not known.</p>
''' + USF_END % 'CTS3165' + lo([
    'Use the Linux command line to move around the file system and manage files and directories.',
    'Explain what Linux is and where it is used.',
], [
    'Commonly covers: explain open-source software and its licences.',
    'Commonly covers: search and edit text files and use pipes and redirection.',
    'Commonly covers: write a simple shell script.',
    'Commonly covers: manage users, groups and file permissions.',
    'Commonly covers: preparation for the LPI Linux Essentials certificate.',
], [
    'The Linux operating system and its distributions.',
    'The command line and the file system.',
], [
    'Open source and licensing.',
    'Files, text, pipes and redirection.',
    'Archives and compression.',
    'Basic shell scripting.',
    'Users, groups, permissions and ownership.',
    'Basic networking from the command line.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + LE + TLCL + LINUXPLUS + '''</ul>
<h2>Career Pathways</h2>
<p>An introductory Linux course is a building block rather than a qualification on its own; it leads on to system administration and
security work.</p>
<ul>
''' + O_SUPPORT + O_ADMIN + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The same subject at Florida's state colleges: <a href="/courses/CTS1106">CTS1106</a> and <a href="/courses/CTS2106">CTS2106</a>
Introduction to UNIX/Linux, and <a href="/courses/CTS1111">CTS1111</a> Linux+.</li>
<li>USF's other Linux courses: <a href="/courses/CTS4337">CTS4337</a> Linux Workstations System Administration for IT and
<a href="/courses/CTS4348">CTS4348</a> Linux Administration.</li>
<li>The free book <a href="https://linuxcommand.org/tlcl.php"><em>The Linux Command Line</em></a> covers the whole command-line part of the
subject.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('University of South Florida', 'Linux Essentials', '3', '45 (estimated)') + '''
<p>USF carries it at 3 credits and does not publish weekly hours; 45 contact hours follows ''' + CONV + ''' It is an elective under the
statewide numbering system, so whether it counts toward a degree depends on the programme.</p>
''' + AI_LINUX
write('CTS3165', 'Linux Essentials', H, 3, 45,
      'Not published in a form this guide could read. Check USF\'s catalogue; the state record lists an end date of August 1, 2027 for '
      'USF\'s offering.',
      dict(summary='One carrier, the University of South Florida, 3 credits; no published hours or description.', hours_source='derived',
           derived_contact_hours=45, derivation=CONV,
           offerings=[off('USF', 'University of South Florida', 'Linux Essentials', 3, None,
                          'State record end date August 1, 2027.')]))

# ================================================================ CTS4337
H = '<h2>Course Description</h2>\n' + USF_BOX % 'CTS4337' + '''<p><strong>CTS4337 Linux Workstations System Administration for IT</strong>
is a 3-credit upper-division course at the <strong>University of South Florida</strong>, in the state record since 2017. The title says what
the course is for: running Linux desktop and workstation machines in an information technology department. A course of this kind commonly
covers installing and updating Linux, managing users and permissions, software packages, services, storage, networking and keeping the
machines secure. USF publishes no description that could be read for this guide.</p>
''' + USF_END % 'CTS4337' + lo([
    'Install and configure Linux on a workstation.',
    'Carry out routine administration of Linux workstations for an IT department.',
], [
    'Commonly covers: manage user accounts, groups and file permissions.',
    'Commonly covers: install, update and remove software with a package manager.',
    'Commonly covers: start, stop and troubleshoot system services.',
    'Commonly covers: manage disks and file systems and take backups.',
    'Commonly covers: configure networking and remote access (SSH).',
    'Commonly covers: harden a workstation and read its logs.',
], [
    'Linux installation and configuration.',
    'Workstation administration.',
], [
    'Users, groups and permissions.',
    'Package management and updates.',
    'Services and the boot process (systemd).',
    'Storage, file systems and backup.',
    'Networking and SSH.',
    'Security hardening and logs.',
    'Shell scripting to automate routine tasks.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + LINUXPLUS + RHCSA + TLCL + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SUPPORT + O_ADMIN + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>USF's other Linux courses: <a href="/courses/CTS3165">CTS3165</a> Linux Essentials and <a href="/courses/CTS4348">CTS4348</a> Linux
Administration.</li>
<li>Linux administration at Florida's state colleges: <a href="/courses/CTS1111">CTS1111</a> Linux+, <a href="/courses/CTS1321">CTS1321</a>
Linux Networking and System Administration, and <a href="/courses/CTS2322C">CTS2322C</a> Red Hat Enterprise Linux.</li>
<li>Red Hat's <a href="https://www.redhat.com/en/services/certification/rhcsa">RHCSA</a> task list is a public, detailed list of what a
working Linux administrator is expected to do.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('University of South Florida', 'Linux Workstations System Administration for IT', '3', '45 (estimated)') + '''
<p>USF carries it at 3 credits and does not publish weekly hours; 45 contact hours follows ''' + CONV + '''</p>
''' + AI_LINUX
write('CTS4337', 'Linux Workstations System Administration for IT', H, 3, 45,
      'Not published in a form this guide could read. Check USF\'s catalogue; an introductory Linux course is the usual preparation. The '
      'state record lists an end date of August 1, 2027 for USF\'s offering.',
      dict(summary='One carrier, the University of South Florida, 3 credits; no published hours or description.', hours_source='derived',
           derived_contact_hours=45, derivation=CONV,
           offerings=[off('USF', 'University of South Florida', 'Linux Workstations System Administration for IT', 3, None,
                          'State record end date August 1, 2027.')]))

# ================================================================ CTS3326C
H = '''<h2>Course Description</h2>
<p>Only <strong>Broward College</strong> carries <strong>CTS3326C Red Hat System Administration 2</strong> among Florida's public colleges
and universities, at 3 credits. Its description: <em>"This course focuses on the key tasks needed to become a full time Linux Administrator
and to validate those skills via the Red Hat Certified System Administrator exam. This course goes deeper into Enterprise Linux
administration including filesystems and partitioning, logical volumes, SELinux, firewalling, and troubleshooting."</em> Broward lists 48
contact hours (32 lecture and 16 laboratory) and the prerequisite CTS 1111C (Linux+) with a grade of C or better.</p>
<p>The title and topics match Red Hat's own second administration course (RH134), which with RH124 is Red Hat's stated path to the RHCSA
exam. It is a 3000-level course, part of Broward's upper-division IT work, and is followed by <a href="/courses/CTS4348C">CTS4348C</a> Red
Hat System Administration 3 (Ansible automation).</p>
''' + lo([
    'Create and manage partitions and file systems.',
    'Create and manage logical volumes.',
    'Configure and troubleshoot SELinux.',
    'Configure a host firewall.',
    'Troubleshoot a Red Hat Enterprise Linux system.',
    'Carry out the tasks the Red Hat Certified System Administrator (RHCSA) exam tests.',
], [
    'Commonly covers: control the boot process and system services, and recover a system that will not boot.',
    'Commonly covers: schedule jobs and write shell scripts to automate administration.',
    'Commonly covers: mount network file systems.',
    'Commonly covers: run containers with Podman.',
], [
    'File systems and partitioning.',
    'Logical volume management (LVM).',
    'SELinux.',
    'Firewalling (firewalld).',
    'Troubleshooting.',
], [
    'Boot process and systemd services.',
    'Scheduled tasks and shell scripting.',
    'Network file systems (NFS, automount).',
    'Containers.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + RHCSA + RH134 + TLCL + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_ADMIN + O_SUPPORT + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Broward College's <a href="https://catalog.broward.edu/course-descriptions/cts/">CTS course descriptions</a> (CTS 3326C, its
prerequisite CTS 1111C and the next course CTS 4348C).</li>
<li>The prerequisite, <a href="/courses/CTS1111C">CTS1111C</a> Linux+ with Laboratory.</li>
<li>Red Hat administration at another Florida college: <a href="/courses/CTS2322C">CTS2322C</a> Red Hat Enterprise Linux (Valencia).</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('Broward College', 'Red Hat System Administration 2', '3', '48 (32 lecture + 16 lab)') + '''
<p>Broward publishes 48 contact hours: fewer than the 60 often seen on a 3-credit C course, because only a third of the time is lab. The
RHCSA is a performance exam taken on a live system, so practice on your own virtual machine between classes matters. Red Hat certifications
are taken and paid for separately from the course.</p>
''' + AI_LINUX
write('CTS3326C', 'Red Hat System Administration 2', H, 3, 48,
      'CTS 1111C (Linux+) with a grade of C or better, as Broward College, the only carrier, lists it.',
      dict(summary='One carrier, Broward College, 3 credits, 48 contact hours (32 lecture + 16 lab).', hours_source='published',
           offerings=[off('BC', 'Broward College', 'Red Hat System Administration 2', 3, 48,
                          '32 lecture + 16 lab hours; prerequisite CTS 1111C (C). Prepares for RHCSA (EX200).')]))

# ================================================================ CTS4348C
H = '''<h2>Course Description</h2>
<p>Only <strong>Broward College</strong> carries <strong>CTS4348C</strong> among Florida's public colleges and universities. The statewide
title is <em>UNIX System Administration - Upper</em>, and the state record carries Broward's title as <em>Linux System Administrator</em> at
3 credits. <strong>Broward's current catalogue titles it Red Hat System Administration 3, at 4 credits and 64 contact hours</strong> (32
lecture and 32 laboratory), with a $36 laboratory fee. Its description: <em>"This course is designed to give students working knowledge to
install and configure Ansible on a management workstation and prepare managed hosts for automation. Students will write Ansible Playbooks to
automate tasks, and run them to ensure servers are correctly deployed and configured. Examples of approaches to automate common Linux system
administration tasks will be explored. This course is aligned with the Red Hat System Administration III: Linux Automation(RH294)
certification."</em> The prerequisite Broward lists is CTS 1111C (Linux+) with a grade of C or better.</p>
<p>So this is an <strong>automation</strong> course: instead of configuring servers one command at a time, students describe the wanted
state of many servers in Ansible playbooks and let the tool apply it. It follows <a href="/courses/CTS3326C">CTS3326C</a> Red Hat System
Administration 2 in Broward's sequence. The bare number <a href="/courses/CTS4348">CTS4348</a> is a different course at FIU, USF and UWF:
general UNIX/Linux system administration, not Ansible.</p>
''' + lo([
    'Install and configure Ansible on a control node and prepare managed hosts.',
    'Write Ansible playbooks to automate Linux administration tasks.',
    'Run playbooks to deploy and configure servers correctly, and check the result.',
    'Automate common Linux system administration tasks.',
], [
    'Commonly covers: build inventories and use variables, facts and templates.',
    'Commonly covers: organise work into roles and reuse content from collections.',
    'Commonly covers: protect secrets with Ansible Vault.',
    'Commonly covers: troubleshoot a failing playbook.',
    'Commonly covers: preparation for Red Hat\'s Ansible exam (EX294).',
], [
    'Ansible installation and configuration.',
    'Inventories and managed hosts.',
    'Playbooks, tasks and modules.',
    'Automating common administration tasks (users, packages, services, storage).',
], [
    'Variables, facts and Jinja2 templates.',
    'Roles and collections.',
    'Ansible Vault.',
    'Troubleshooting playbooks.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + ANSIBLE + AU294 + REDHAT_CERTS + RHCSA + '''</ul>
<h2>Career Pathways</h2>
<p>Automation is what moves a Linux administrator toward DevOps, platform and cloud engineering work, where servers are managed in large
numbers as code.</p>
<ul>
''' + O_ADMIN + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Broward College's <a href="https://catalog.broward.edu/course-descriptions/cts/">CTS course descriptions</a> (CTS 4348C and CTS 3326C).</li>
<li>The course before it at Broward: <a href="/courses/CTS3326C">CTS3326C</a> Red Hat System Administration 2.</li>
<li>The bare number at three universities: <a href="/courses/CTS4348">CTS4348</a> UNIX/Linux System Administration.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('Broward College', 'Red Hat System Administration 3 (state record: Linux System Administrator)',
          '4 in the catalogue (3 in the state record)', '64 (32 lecture + 32 lab)') + '''
<p>The catalogue and the state record disagree on the credits: Broward's catalogue says 4, the state course-numbering record says 3.
This guide follows the catalogue. Check your degree audit for the value Broward actually records, especially if you are counting credits
toward a bachelor's degree or transferring.</p>
<h3>Same number, different course</h3>
<p>Because SCNS treats CTS4348C and CTS4348 as the same subject, a transcript can show "CTS4348" for general Linux administration at a
university and "CTS4348C" for Ansible automation at Broward. If you move between them, send a syllabus: one does not cover the other.</p>
''' + AI_LINUX
write('CTS4348C', 'Red Hat System Administration 3: Linux Automation with Ansible', H, 4, 64,
      'CTS 1111C (Linux+) with a grade of C or better, as Broward College lists it; it follows CTS 3326C (Red Hat System Administration 2) '
      'in Broward\'s sequence, and Red Hat skills at RHCSA level are assumed.',
      dict(summary='One carrier, Broward College: 4 credits and 64 hours in its catalogue; the state record says 3 credits.',
           hours_source='published',
           offerings=[off('BC', 'Broward College', 'Red Hat System Administration 3', 4, 64,
                          'Catalogue: 4 credits, 32 lecture + 32 lab, $36 lab fee; state record: 3 credits, title Linux System '
                          'Administrator. Aligned to Red Hat RH294 (Ansible).')]))

# ================================================================ CTS4121
H = '''<h2>Course Description</h2>
<p>Only the <strong>University of West Florida</strong> carries <strong>CTS4121 Information Technology Applications in CompTIA
Security+</strong> among Florida's public colleges and universities, at 3 semester hours (not repeatable), in its Department of
Cybersecurity &amp; Information Technology. Its description: <em>"Security+ includes important foundational principles for securing a
network and managing risk. Access control, identity management and cryptography are important components of the course. Mitigation and
deterrent techniques are provided to prevent network attacks and expose potential vulnerabilities. Successful completion of the CompTIA
Security+ exam meets the "Information Assurance (I.A.) technical and management certification requirement" outlined by the U.S. Department
of Defense. Non-degree seeking students will be required to pass an online pre-test with a minimum score of 80% prior to enrollment."</em></p>
<p>The prerequisite is <strong>one</strong> of three routes, each with a grade of C or better: COP 4635; <strong>or</strong>
<a href="/courses/CIS4361">CIS 4361</a> and <a href="/courses/CNT3112">CNT 3112</a> together; <strong>or</strong> CNT 4007 and CNT 4403
together. The Spring 2027 syllabus limits the section to BS and BSEE degree students and requires special approval for non-degree
students. It is the university-level counterpart of the Security+ courses Florida's state colleges teach in their first or second
year.</p>
''' + lo([
    'Explain foundational principles for securing a network and managing risk.',
    'Apply access control, identity management and authentication models.',
    'Explain and apply basic cryptography.',
    'Apply mitigation and deterrent techniques against network attacks.',
    'Find and explain potential vulnerabilities.',
    'Prepare for the CompTIA Security+ exam.',
], [
    'Commonly covers: practice exams and lab exercises matched to the current Security+ objectives.',
], [
    'Computer systems security.',
    'OS hardening and virtualization.',
    'Application security.',
    'Network design elements.',
    'Networking protocols and threats.',
    'Network perimeter security.',
    'Securing network media and devices.',
    'Physical security and authentication models.',
    'Access control methods and models.',
], [
    'Risk management and incident response.',
    'Cryptography and public key infrastructure.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + SECPLUS8 + CSF + NICE + '''</ul>
<h2>Career Pathways</h2>
<p>Security+ is often listed as the minimum certification for security and IT jobs in the U.S. Department of Defense and with its contractors,
which matters in Northwest Florida (Eglin, Hurlburt Field, NAS Pensacola).</p>
<ul>
''' + O_SEC + O_ADMIN + O_SUPPORT + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>UWF's <a href="https://catalog.uwf.edu/courseinformation/courses/cts/">CTS course list</a> (CTS 4121, and CTS 4139 for Network+).</li>
<li>Security+ at Florida's state colleges: <a href="/courses/CTS1120">CTS1120</a> Security+ and <a href="/courses/CET2660">CET2660</a>
Fundamentals of Computer Network Security.</li>
<li>One of the prerequisite routes: <a href="/courses/CIS4361">CIS4361</a> and <a href="/courses/CNT3112">CNT3112</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('University of West Florida', 'Information Technology Applications in CompTIA Security+', '3', '45 (estimated)') + '''
<p>UWF carries it at 3 semester hours and does not publish contact hours; 45 follows ''' + CONV + ''' The exam is booked and paid for
separately from the course. CompTIA now recommends Security+ V8; check which version your section prepares for, because V7 retires in
2027. UWF's description quotes the Department of Defense requirement in its older wording; check the current DoD 8140 requirements for the
job you want.</p>
<h3>If you already took Security+ at a state college</h3>
<p>The content overlaps heavily with CTS1120 and similar lower-division courses. Ask UWF before taking both; the lower-division course does
not supply upper-division hours.</p>
''' + AI_SEC
write('CTS4121', 'Information Technology Applications in CompTIA Security+', H, 3, 45,
      'One of: COP 4635; or CIS 4361 and CNT 3112; or CNT 4007 and CNT 4403; each with a grade of C or better (UWF). Spring 2027 section '
      'limited to BS and BSEE students; non-degree students need approval and an online pre-test score of 80%.',
      dict(summary='One carrier, the University of West Florida, 3 semester hours; no published contact hours.', hours_source='derived',
           derived_contact_hours=45, derivation=CONV,
           offerings=[off('UWF', 'University of West Florida', 'Information Technology Applications in CompTIA Security+', 3, None,
                          'Not repeatable. Three prerequisite routes (grade C). Non-degree students: online pre-test, 80%.')]))

# ================================================================ CTS5129
H = '''<h2>Course Description</h2>
<p>Only the <strong>University of West Florida</strong> carries <strong>CTS5129 Certified Information Systems Security Professional
(CISSP)</strong> among Florida's public colleges and universities. It is a <strong>graduate</strong> course (5000 level) of 3 semester hours,
not repeatable, in the Department of Cybersecurity &amp; Information Technology, first effective in the state record from August 2026. Its
description: <em>"This course provides a comprehensive overview of the principles and practices of information security management,
structured around the eight domains of the ISC2 Certified Information Systems Security Professional (CISSP) Common Body of Knowledge (CBK).
Designed to support preparation for the CISSP certification, an internationally recognized, ANSI-accredited credential, this course
emphasizes security from a strategic and managerial perspective."</em> UWF lists no prerequisite in the catalogue; graduate standing is
expected.</p>
''' + lo([
    'Explain security and risk management principles, including governance, compliance and policy.',
    'Classify and protect information assets.',
    'Explain security architecture and engineering principles.',
    'Explain how to secure communications and networks.',
    'Explain identity and access management.',
    'Plan security assessment and testing.',
    'Explain security operations, including incident response and recovery.',
    'Explain security in the software development life cycle.',
], [
    'Commonly covers: practice questions in the CISSP style, which asks for the best managerial answer rather than a technical fix.',
], [
    'Domain 1: Security and Risk Management.',
    'Domain 2: Asset Security.',
    'Domain 3: Security Architecture and Engineering.',
    'Domain 4: Communication and Network Security.',
    'Domain 5: Identity and Access Management.',
    'Domain 6: Security Assessment and Testing.',
    'Domain 7: Security Operations.',
    'Domain 8: Software Development Security.',
], [
    'Security frameworks and standards (for example the NIST Cybersecurity Framework).',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + CISSP + CSF + NICE + '''</ul>
<h2>Career Pathways</h2>
<p>CISSP is a mid-career credential aimed at security managers and architects. Passing the exam does not make a student a CISSP until the
work-experience requirement is met.</p>
<ul>
''' + O_SEC + O_MGR + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>UWF's <a href="https://catalog.uwf.edu/courseinformation/courses/cts/">CTS course list</a> (CTS 5129).</li>
<li>The same CISSP subject at the undergraduate level: <a href="/courses/CTS2127">CTS2127</a> CISSP (state colleges) and
<a href="/courses/CTS2317">CTS2317</a> Advanced Security.</li>
<li>Information security management at a state college: <a href="/courses/CTS2318">CTS2318</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + tab('University of West Florida', 'Certified Information Systems Security Professional (CISSP)', '3', '45 (estimated)') + '''
<p>UWF carries it at 3 semester hours and does not publish contact hours; 45 follows ''' + CONV + ''' The ISC2 exam is booked and paid
for separately. Ask the department which UWF graduate programmes count the course; a graduate course generally cannot be used toward an
undergraduate degree.</p>
''' + AI_SEC
write('CTS5129', 'Certified Information Systems Security Professional (CISSP)', H, 3, 45,
      'None listed in UWF\'s catalogue; graduate standing (or the university\'s approval) is expected for a 5000-level course.',
      dict(summary='One carrier, the University of West Florida, 3 semester hours, graduate level.', hours_source='derived',
           derived_contact_hours=45, derivation=CONV,
           offerings=[off('UWF', 'University of West Florida', 'Certified Information Systems Security Professional (CISSP)', 3, None,
                          'Graduate (5000 level). Not repeatable. Spring 2027 section 12924.')]))

# ================================================================ CTS4935
H = '''<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Capstone course.</strong> CTS4935 is a project course: what you do in it depends on the project
you and your instructor agree. This guide explains how the course works and what is graded, not a fixed syllabus.</div>
<p>Only <strong>Santa Fe College</strong> carries <strong>CTS4935 Networking and Security Capstone Project</strong> among Florida's public
colleges and universities, at 3 credits. The statewide title is <em>Networking Capstone</em>. It is a course in Santa Fe's
<strong>Information Systems Technology B.A.S.</strong>, and its description is: <em>"This course is intended as a culminating experience for
students in this discipline as students engage with theory and practice focused on an applied project. Students will demonstrate their
engagements with the topic by preparing, revising and presenting the applied project that demonstrates the integration of key concepts
encountered in prior coursework."</em> The prerequisites are CGS 4097, CNT 4502, CNT 4524 and ISM 3361. The Spring 2027 section runs online
and asynchronously, January 6 to May 1, 2027.</p>
''' + lo([
    'Prepare an applied networking or security project that brings together concepts from earlier coursework.',
    'Revise the project in response to feedback.',
    'Present the project.',
], [
    'Commonly covers: write a project proposal with scope, requirements and a schedule.',
    'Commonly covers: design, build and test a network or security solution in a lab or virtual environment.',
    'Commonly covers: write technical documentation and a final report.',
], [
    'Project proposal and planning.',
    'Applied project work.',
    'Revision.',
    'Final presentation.',
], [
    'Network design and documentation.',
    'Security assessment of the finished design.',
    'Project management.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + CSF + NICE + SECPLUS8 + '''</ul>
<h2>Career Pathways</h2>
<p>A finished, documented project is something concrete to show an employer. Keep the report and slides, without any employer's
confidential details, for a portfolio.</p>
<ul>
''' + O_ADMIN + O_SEC + O_MGR + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Capstones in other Florida networking and security programmes: <a href="/courses/CTS2940">CTS2940</a> Cybersecurity Capstone and
<a href="/courses/CET2894">CET2894</a> Capstone in Cybersecurity (associate level).</li>
</ul>
<h2>Special Information</h2>
<h3>How the course works</h3>
<p>A capstone is taken at the end of the programme, once the prerequisites are done. Plan the project early: agree the topic with the
instructor, keep the scope small enough to finish in one term, and budget time for revision, which the description names as part of the
grade. An online asynchronous section needs steady weekly progress because there are no class meetings to keep the pace.</p>
<h3>Offering Notes</h3>
''' + tab('Santa Fe College', 'Networking &amp; Security Capstone Project', '3', '45 (estimated)') + '''
<p>Santa Fe carries it at 3 credits; 45 contact hours follows ''' + CONV + ''' A capstone in a B.A.S. is a programme requirement, so
it rarely transfers as an equivalent; it is the last course you take where you will graduate.</p>
<h3>Authorisation</h3>
<p>Scanning and attack tools are used only on systems the project is authorised to test. Unauthorised access is a crime under federal law
and Chapter 815 of the Florida Statutes.</p>
''' + AI_SEC
write('CTS4935', 'Networking and Security Capstone Project', H, 3, 45,
      'CGS 4097, CNT 4502, CNT 4524 and ISM 3361, as Santa Fe College lists them; taken at the end of the Information Systems Technology '
      'B.A.S.',
      dict(summary='One carrier, Santa Fe College, 3 credits; capstone in the Information Systems Technology B.A.S.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('SFC', 'Santa Fe College', 'Networking & Security Capstone Project', 3, None,
                          'Prerequisites CGS 4097, CNT 4502, CNT 4524, ISM 3361. Spring 2027 online, asynchronous.')]))
