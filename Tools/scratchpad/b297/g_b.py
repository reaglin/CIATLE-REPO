# -*- coding: utf-8 -*-
"""Batch 297: drafts for CET4505, CTS1102, CET1526C, CET2614C, CET2661C, CET2662, CET2664.   python scratchpad/b297/g_b.py (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import (AI_LINUX, AI_SEC, ATTACK, CSF, LINUXPLUS, NICE, O_ADMIN, O_SEC, O_SUPPORT, SECPLUS, TLCL, lo, off,  # noqa: E402
                    table, write)

CONV = "Florida's convention of 15 contact hours per credit for a lecture course."
CONVC = "Florida's convention of 60 contact hours for a 3-credit integrated lecture-and-laboratory (C) course."
MIRROR = ('<div class="alert alert-info"><strong>Where the description comes from.</strong> %s\'s own catalogue page could not be read, so '
          'the description below is quoted from a public copy of that catalogue. Check the college\'s current catalogue or syllabus before '
          'relying on it.</div>\n')
ONE = '<p>Only <strong>%s</strong> carries %s among Florida\'s public colleges and universities, at %s credits.</p>\n'
OSTEP = ('<li>Remzi and Andrea Arpaci-Dusseau, <a href="https://pages.cs.wisc.edu/~remzi/OSTEP/"><em>Operating Systems: Three Easy '
         'Pieces</em></a>: a free textbook on virtualisation, concurrency and persistence, with added security chapters.</li>\n')
SP115 = ('<li><a href="https://csrc.nist.gov/pubs/sp/800/115/final">NIST SP 800-115</a>, <em>Technical Guide to Information Security Testing '
         'and Assessment</em> (September 2008).</li>\n')
O_PEN = ('<li>Penetration testing, after experience (O*NET <a href="https://www.onetonline.org/link/summary/15-1299.04">15-1299.04 '
         'Penetration Testers</a>; a detailed occupation inside the 15-1299 group, so federal wage figures are the group\'s).</li>\n')
O_SWDEV = ('<li>Software and systems development (O*NET <a href="https://www.onetonline.org/link/summary/15-1252.00">15-1252.00 Software '
           'Developers</a>).</li>\n')
CCNA_NOTE = ('Cisco retired the CCNA Security exam (210-260 IINS) in February 2020 and folded security fundamentals into the single CCNA exam '
             '(200-301); Cisco\'s current security certifications sit at professional level (CCNP Security) or in CyberOps. Catalogue text that '
             'says a course "maps to the CCNA Security exam" is older than that change. Ask the college which certification, if any, the '
             'course now prepares for.')


def onetab(inst, title, cr, hrs):
    return table([(inst, title, cr, hrs)])


# ================================================================ CET4505
H = '''<h2>Course Description</h2>
''' + MIRROR % 'Florida SouthWestern State College' + ONE % ('Florida SouthWestern State College', 'CET4505', '3') + '''<p>It is an
upper-division course in Florida SouthWestern's <strong>Information Systems Technology B.A.S.</strong> The catalogue description: <em>"This
course is a study of the fundamental concepts, structures and organizations of operating systems. It includes the study of processes,
threads, multi-tasking, concurrency and deadlocks, memory management and file management along with virtualization."</em> The college's
published syllabus (Spring 2027) lists the units: operating system overview; process description and control; threads, SMP and
microkernels; concurrency, mutual exclusion and synchronisation; virtual memory; I/O management and disk scheduling; and file management.</p>
<p>⚠ <strong>The statewide title names a different subject.</strong> SCNS records CET4505 as <em>Microcomputer Systems in Real Time</em>;
Florida SouthWestern's course (state record from August 2026) is a general operating-systems course. Real-time scheduling may come up
under concurrency, but expect the course its description sets out.</p>
''' + lo([
    'Explain the components and functions of a modern operating system: process, memory, file and device management.',
    'Describe how a computer\'s architecture communicates with software, through system calls and interrupts.',
    'Analyse how an operating system manages CPU scheduling, I/O devices and storage.',
    'Evaluate CPU scheduling algorithms by throughput, turnaround time and response time.',
    'Apply process synchronisation and interprocess communication to prevent race conditions.',
    'Identify deadlock and explain how to prevent, avoid or recover from it.',
    'Explain paging, segmentation and virtual memory and their effect on performance.',
    'Compare operating systems and the way they communicate with the hardware.',
], [
    'Florida SouthWestern: virtualisation.',
    'Commonly covers: operating-system security (access control, isolation).',
    'Commonly covers: real-time scheduling, if the instructor follows the statewide title.',
], [
    'Operating system overview and structure.',
    'Processes and process control.',
    'Threads, symmetric multiprocessing and microkernels.',
    'Concurrency: mutual exclusion, synchronisation, deadlock.',
    'Memory management and virtual memory.',
    'I/O management and disk scheduling.',
    'File management.',
], [
    'Virtualisation.',
    'Operating-system security.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + OSTEP + '''<li>A Linux virtual machine for exercises with processes, threads and memory.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_ADMIN + O_SWDEV + O_SEC + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The same subject under other Florida numbers: <a href="/courses/CET3505">CET3505</a> Computer Operating Systems (Seminole State),
<a href="/courses/CGS3767">CGS3767</a>, and the computer-science versions <a href="/courses/COP4610">COP4610</a> and
<a href="/courses/COP4600">COP4600</a>, which usually expect more programming.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + onetab('Florida SouthWestern State College', 'Computer Operating Systems', '3', 'not published') + '''
<p>Florida SouthWestern does not publish contact hours or prerequisites for it in the sources read; the guide's 45 hours is derived from
''' + CONV + ''' It is offered in several Spring 2027 sessions, including express, compact and dual-enrollment sections.</p>
<h3>Transfer</h3>
<p>It is upper division (4000 level) and counts toward the upper-division hours a bachelor's degree requires. A computer-science department
may not accept it in place of COP4610 or COP4600, which usually need a programming sequence first; ask before relying on it.</p>
<h2>AI Integration (Optional)</h2>
<p>AI assistants explain scheduling and memory concepts clearly and will trace an algorithm step by step, but they make arithmetic slips in
scheduling tables and page-replacement exercises. Work the problems yourself and use the tool to check your reasoning, not to replace it, and
follow your instructor's policy on AI-assisted work.</p>'''
write('CET4505', 'Computer Operating Systems', H, 3, 45,
      'Not published in the sources read. It sits in Florida SouthWestern State College\'s Information Systems Technology B.A.S., so expect '
      'B.A.S. admission and earlier computer coursework. Note: the statewide title of CET4505 is Microcomputer Systems in Real Time, but this '
      'college teaches general operating systems.',
      dict(summary='One carrier, Florida SouthWestern, 3 credits; no published contact hours.', hours_source='derived',
           derived_contact_hours=45, derivation=CONV, offerings=[
               off('FSWSC', 'Florida SouthWestern State College', 'Computer Operating Systems', 3, None,
                   'Information Systems Technology B.A.S.; state record effective August 2026.')]))

# ================================================================ CTS1102
H = '''<h2>Course Description</h2>
''' + MIRROR % 'Polk State College' + ONE % ('Polk State College', 'CTS1102', '3') + '''<p>Polk lists it as 3 hours of lecture a week,
lower-division college credit. The description: <em>"This course surveys a selection of current and emerging operating systems that may
include industry standards such as DOS-, Windows-, and UNIX-based environments. The student practices file-management systems usage,
hardware and software installation processes, and various system-maintenance and utility operations. The course also surveys
troubleshooting and repair techniques for varied system faults, and introduces advanced topics in operating systems including, but not
limited to, network connections."</em> The statewide title is <em>Survey of Computer Operating Systems</em>: the same subject.</p>
<p>It is a practical, user-and-technician course (installing, maintaining and repairing systems), not the theory course that computer
science calls operating systems.</p>
''' + lo([
    'Compare current operating systems, including Windows and UNIX/Linux-based systems.',
    'Use file-management systems.',
    'Install hardware and software.',
    'Carry out system maintenance and use utilities.',
    'Troubleshoot and repair common system faults.',
    'Configure basic network connections.',
], [
    'Commonly covers: the command line in Windows and Linux.',
    'Commonly covers: mobile and macOS systems.',
    'Commonly covers: CompTIA A+ operating-system objectives.',
], [
    'Survey of operating systems.',
    'File systems and file management.',
    'Installation of hardware and software.',
    'Maintenance and utilities.',
    'Troubleshooting and repair.',
    'Network connections.',
], [
    'Command-line use.',
    'Virtual machines.',
    'User accounts and basic security.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + TLCL + '''<li>Virtual machines (for example VirtualBox) running Windows and a Linux distribution, for installation practice.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SUPPORT + O_ADMIN + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The same kind of course under other Florida numbers: <a href="/courses/CTS1110">CTS1110</a> Microcomputer Operating Systems,
<a href="/courses/CGS1560">CGS1560</a> A+ Computer Operating Systems and <a href="/courses/CET1179C">CET1179C</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + onetab('Polk State College', 'Survey of Operating Systems Technologies', '3', '45 (3 hours of lecture a week)') + '''
<p>Polk carries it at 3 credits, 3 lecture hours a week. No prerequisites were found in the sources read. The public copy of Polk's catalogue
marks it as usable as an A.A. elective; Polk's syllabus system also tags it as post-secondary vocational, so ask an adviser how it counts
toward your own programme.</p>
''' + AI_LINUX.replace('at the Linux command line', 'at the command line, Windows or Linux')
write('CTS1102', 'Survey of Operating Systems Technologies', H, 3, 45,
      'None found in the sources read (Polk State College is the only carrier). Basic computer skills are assumed.',
      dict(summary='One carrier, Polk State, 3 credits, 3 lecture hours a week.', hours_source='published', offerings=[
          off('PSC', 'Polk State College', 'Survey of Operating Systems Technologies', 3, 45, '3 hours lecture a week.')]))

# ================================================================ CET1526C
H = '''<h2>Course Description</h2>
''' + ONE % ('Seminole State College', 'CET1526C', '3') + '''<p>Seminole State's catalogue: <em>"This course introduces students to the UNIX
Operating System. The course includes an overview of UNIX, simple commands, the VI Editor, file system, shell, communication, program
development, shell programming and shell scripts."</em> Lab fee required; prerequisite CET 1179; typically offered in fall. Seminole titles
it <em>Introduction to UNIX (Linux+)</em>; the statewide title is <em>UNIX Shell Programming</em>, which is the second half of the same
description.</p>
<p>The "(Linux+)" in the title names CompTIA's Linux certification. Ask whether the section follows the current Linux+ exam: the course
description dates from before it.</p>
''' + lo([
    'Explain what UNIX and Linux are and how they are organised.',
    'Use simple commands at the shell to work with files and directories.',
    'Edit files with the vi editor.',
    'Navigate and manage the file system, including permissions.',
    'Use the shell: redirection, pipes and environment.',
    'Write and run shell scripts.',
], [
    'Commonly covers: users and groups, processes and package management.',
    'Seminole (by its title): prepare for CompTIA Linux+.',
    'Seminole: communication between users and systems, and program development tools.',
], [
    'Overview of UNIX and Linux.',
    'Basic commands.',
    'The vi editor.',
    'File system and permissions.',
    'The shell.',
    'Shell programming and scripts.',
], [
    'Communication and networking commands.',
    'Program development tools.',
    'System administration basics.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + TLCL + LINUXPLUS + '''<li>A Linux virtual machine or a college lab account.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_ADMIN + O_SUPPORT + O_SEC + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The same subject under other Florida numbers: <a href="/courses/CTS1106">CTS1106</a> Fundamentals of UNIX,
<a href="/courses/CTS2106">CTS2106</a> UNIX/Linux Fundamentals, and the next step, <a href="/courses/CTS2321">CTS2321</a> Linux System
Administration.</li>
<li>The prerequisite: <a href="/courses/CET1179">CET1179</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + onetab('Seminole State College', 'Introduction to UNIX (Linux+)', '3', 'not published') + '''
<p>Seminole carries it at 3 credits with a lab fee. It does not publish contact hours; the guide's 60 is derived from ''' + CONVC + '''</p>
''' + AI_LINUX
write('CET1526C', 'Introduction to UNIX (Linux+)', H, 3, 60, 'CET 1179 (Seminole State College, the only carrier). Lab fee. Usually offered in fall.',
      dict(summary='One carrier, Seminole State, 3 credits; no published contact hours.', hours_source='derived', derived_contact_hours=60,
           derivation=CONVC, offerings=[off('SSCF', 'Seminole State College', 'Introduction to UNIX (Linux+)', 3, None,
                                            'Prerequisite CET 1179; lab fee; fall.')]))

# ================================================================ CET2614C
H = '''<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>Pensacola State College</em> offers CET2614C in Florida's
public colleges and universities, and it publishes a two-sentence description. This guide sets out what the record shows and what a course
of this kind commonly covers. Check the college's syllabus before relying on it.</div>
<p>Pensacola State's 2025-26 catalogue: <em>"Focuses on the overall security process based on a security policy and its relation to the
router IOS firewall. Maps to the Cisco CCNA Security Exam."</em> 3 credits; offered fall and spring; A.S. only; lab fee. The statewide title
is <em>Routers &amp; Network Security</em>, the same subject.</p>
<p>⚠ ''' + CCNA_NOTE + '''</p>
''' + lo([
    'Explain the security process built on a security policy.',
    'Secure Cisco routers, including the IOS firewall features.',
    'Relate router configuration to an organisation\'s security policy.',
], [
    'Commonly covers: authentication, authorisation and accounting (AAA) and access control lists.',
    'Commonly covers: intrusion prevention, Layer 2 (switch) security and site-to-site VPNs.',
    'Commonly covers: securing management access to network devices.',
], [
    'Network security policy.',
    'Router hardening.',
    'IOS firewall features.',
], [
    'AAA and access control lists.',
    'Intrusion prevention.',
    'Switch security.',
    'VPNs.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Cisco routers and switches in the college lab, or Cisco Packet Tracer.</li>
''' + SECPLUS + CSF + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_ADMIN + O_SEC + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The same subject under other Florida numbers: <a href="/courses/CTS2664">CTS2664</a> (statewide <em>CCNA Security</em>),
<a href="/courses/CET2685">CET2685</a> Implementing Cisco Network Security, and <a href="/courses/CNT2210C">CNT2210C</a> Enterprise
Networking, Security, and Automation, the Cisco course Pensacola lists before it.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + onetab('Pensacola State College', 'Cisco CCNA Security', '3', 'not published') + '''
<p>Pensacola carries it at 3 credits with a lab fee, A.S. only, fall and spring. It does not publish contact hours; the guide's 60 is derived
from ''' + CONVC + ''' Its 2025-26 catalogue lists the prerequisites as CNT 2210C and CTS 2120C; a public copy of the catalogue lists only
CTS 2120C, so check the current catalogue.</p>
<h3>Transfer</h3>
<p>"A.S. only" means it counts toward an Associate in Science, not toward the A.A. It is a workforce course and does not normally transfer as
a university course.</p>
''' + AI_SEC
write('CET2614C', 'Cisco CCNA Security (Routers and Network Security)', H, 3, 60,
      'Pensacola State College (the only carrier): CNT 2210C and CTS 2120C (Security+) in its 2025-26 catalogue. A.S. only; lab fee. Note: '
      'Cisco retired the CCNA Security exam in February 2020.',
      dict(summary='One carrier, Pensacola State, 3 credits; no published contact hours.', hours_source='derived', derived_contact_hours=60,
           derivation=CONVC, offerings=[off('PESC', 'Pensacola State College', 'Cisco CCNA Security', 3, None,
                                            'Prerequisites CNT 2210C, CTS 2120C; A.S. only; lab fee; fall and spring.')]))

# ================================================================ CET2661C
H = '''<h2>Course Description</h2>
''' + ONE % ('Santa Fe College', 'CET2661C', '3') + '''<p>Santa Fe's syllabus: <em>"This course will cover some of the Security+ objectives in
depth including: network security such as configuring firewalls, access control lists, VPN's, and configuring authentication protocol
services such as RADIUS. Topics from secure network design, configuration and administration of wired and wireless networks will be
discussed. Mobile device security and mitigation techniques are also highlighted. This course is one of two courses to assist students in
preparing for the intermediate security industry certification of CompTIA Security+."</em> Prerequisites: CTS 1120 and CTS 1134, each with a
grade of C. Santa Fe titles it <em>Computer and Network Security</em>; its state record dates from July 2026.</p>
<p>The statewide title is <em>Secure Virtual Private Networks (VPNs)</em>. Santa Fe's course covers VPNs as one topic of several, so expect a
broader network-security course than that title suggests.</p>
''' + lo([
    'Configure firewalls and access control lists.',
    'Configure VPNs.',
    'Configure authentication services such as RADIUS.',
    'Apply secure network design to wired and wireless networks.',
    'Secure mobile devices and apply mitigation techniques.',
    'Prepare for the network-security objectives of CompTIA Security+.',
], [
    'Commonly covers: IPsec and TLS VPN protocols in depth, as the statewide title suggests.',
    'Commonly covers: network monitoring and logging.',
], [
    'Firewalls and access control lists.',
    'VPNs.',
    'Authentication protocols and RADIUS.',
    'Secure network design and administration.',
    'Wireless security.',
    'Mobile device security.',
], [
    'VPN protocols (IPsec, TLS).',
    'Network monitoring.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + SECPLUS + CSF + '''<li>A lab with a firewall, a wireless access point and virtual machines.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SEC + O_ADMIN + NICE + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Santa Fe's prerequisites: <a href="/courses/CTS1120">CTS1120</a> and <a href="/courses/CTS1134">CTS1134</a>. It is itself a prerequisite
for Santa Fe's <a href="/courses/CTS4124">CTS4124</a> Incident Response.</li>
<li>Security+ under other Florida numbers: <a href="/courses/CTS2120C">CTS2120C</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + onetab('Santa Fe College', 'Computer and Network Security', '3', 'not published') + '''
<p>Santa Fe carries it at 3 credits and runs sections in fall and spring. It does not publish contact hours; the guide's 60 is derived from
''' + CONVC + '''</p>
''' + AI_SEC
write('CET2661C', 'Computer and Network Security', H, 3, 60,
      'Santa Fe College (the only carrier): CTS 1120 and CTS 1134, each with a grade of C or better. One of two courses Santa Fe uses to '
      'prepare for CompTIA Security+.',
      dict(summary='One carrier, Santa Fe, 3 credits; no published contact hours.', hours_source='derived', derived_contact_hours=60,
           derivation=CONVC, offerings=[off('SFC', 'Santa Fe College', 'Computer and Network Security', 3, None,
                                            'Prerequisites CTS 1120 (C) and CTS 1134 (C). State record effective July 2026.')]))

# ================================================================ CET2662
H = '''<h2>Course Description</h2>
''' + ONE % ('Seminole State College', 'CET2662', '3') + '''<p>Seminole State's catalogue: <em>"In today's world, organizations must be prepared
to defend against threats in cyberspace. Students must be familiar with the basic principles and best practices of cybersecurity to best
protect their enterprises. In this course, examples from industry will be explored to give students the principles, the state of the practice
and strategies for the future. Students will develop advanced skills by using software to simulate real-world cyber attacks."</em>
Prerequisite: CET 1179. Offered fall, spring and summer; recent sections are online. Its state record dates from January 2026.</p>
<p>The statewide title is <em>Security Testing and Auditing</em>, the same title as <a href="/courses/CET2662C">CET2662C</a> at South Florida
State and Florida State College at Jacksonville. Seminole titles it <em>Advances in Cybersecurity</em>, and its description is broader:
principles and practice, with simulated attacks as the hands-on part.</p>
''' + lo([
    'Explain the basic principles and best practices of cybersecurity for an organisation.',
    'Analyse industry examples of cyber threats and defences.',
    'Use software to simulate real-world cyber attacks in a lab.',
    'Describe current practice and strategies for the future.',
], [
    'Commonly covers: vulnerability assessment and security testing methods.',
    'Commonly covers: audit of controls against a framework.',
    'Commonly covers: writing up findings and recommendations.',
], [
    'Cybersecurity principles and best practices.',
    'Threats in cyberspace.',
    'Industry case studies.',
    'Simulated attacks.',
], [
    'Security testing and auditing methods.',
    'Adversary techniques.',
    'Reporting.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + SP115 + ATTACK + CSF + SECPLUS + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SEC + O_PEN + NICE + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The same statewide subject under a sister number: <a href="/courses/CET2662C">CET2662C</a> Security Testing and Auditing. Ethical hacking:
<a href="/courses/CIS2352">CIS2352</a>.</li>
<li>The prerequisite: <a href="/courses/CET1179">CET1179</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + onetab('Seminole State College', 'Advances in Cybersecurity', '3', 'not published') + '''
<p>Seminole carries it at 3 credits. It does not publish contact hours; the guide's 45 is derived from ''' + CONV + '''</p>
<h3>Authorisation</h3>
<p>Simulated attacks belong in the lab. Testing systems without written permission is a crime under federal law and Chapter 815 of the
Florida Statutes.</p>
''' + AI_SEC
write('CET2662', 'Advances in Cybersecurity (Security Testing and Auditing)', H, 3, 45,
      'CET 1179 (Seminole State College, the only carrier). Offered fall, spring and summer.',
      dict(summary='One carrier, Seminole State, 3 credits; no published contact hours.', hours_source='derived', derived_contact_hours=45,
           derivation=CONV, offerings=[off('SSCF', 'Seminole State College', 'Advances in Cybersecurity', 3, None,
                                            'Prerequisite CET 1179; fall, spring, summer. State record effective January 2026.')]))

# ================================================================ CET2664
H = '''<h2>Course Description</h2>
''' + MIRROR % 'Lake-Sumter State College' + ONE % ('Lake-Sumter State College', 'CET2664', '3') + '''<p>It is part of Lake-Sumter's
<strong>Cybersecurity A.S.</strong>, 3 hours a week; its state record dates from August 2025. The description: <em>"This course covers the
core cryptographic principles essential for modern cybersecurity. Learners explore the contrast between symmetric and asymmetric
encryption, understand the role of hash functions in data integrity, and learn how cryptography secures authentication. The course further
covers digital certificates, digital signatures, and common cryptographic standards, providing a solid foundation for understanding and
implementing robust security measures."</em> The statewide title, <em>Encryption and Cryptography</em>, is the same.</p>
<p>It is an applied course for security technicians, not the mathematics of cryptography; the university courses below go further into the
mathematics.</p>
''' + lo([
    'Contrast symmetric and asymmetric encryption.',
    'Explain how hash functions protect data integrity.',
    'Explain how cryptography secures authentication.',
    'Explain digital certificates and digital signatures.',
    'Identify common cryptographic standards and where they are used.',
], [
    'Commonly covers: public key infrastructure and certificate management.',
    'Commonly covers: TLS, VPN and disk encryption in practice.',
    'Commonly covers: post-quantum cryptography and why standards change.',
], [
    'Symmetric encryption (for example AES).',
    'Asymmetric encryption (for example RSA and elliptic-curve cryptography).',
    'Hash functions and integrity.',
    'Authentication.',
    'Digital certificates and signatures.',
    'Cryptographic standards.',
], [
    'Public key infrastructure.',
    'Key management.',
    'Post-quantum standards.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://csrc.nist.gov/pubs/fips/197/final">FIPS 197</a>, the Advanced Encryption Standard (NIST, 2001, updated May 2023).</li>
<li><a href="https://csrc.nist.gov/pubs/fips/203/final">FIPS 203</a> (August 2024), NIST's first post-quantum standard, ML-KEM: a key
encapsulation mechanism believed to resist attack by a quantum computer.</li>
<li><a href="https://www.rfc-editor.org/rfc/rfc8446">RFC 8446</a>, TLS 1.3: where most people meet cryptography every day.</li>
''' + SECPLUS + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SEC + O_ADMIN + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The subject under other Florida numbers: <a href="/courses/CET2664C">CET2664C</a> and <a href="/courses/CET4663C">CET4663C</a> Electronic
Security (Miami Dade), and the university courses <a href="/courses/CIS3362">CIS3362</a> Cryptography and Information Security and
<a href="/courses/CIS4362">CIS4362</a> Introduction to Cryptology.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + onetab('Lake-Sumter State College', 'Encryption and Cryptography', '3', '45 (3 hours a week)') + '''
<p>Lake-Sumter carries it at 3 credits, 3 hours a week. No prerequisites were found in the sources read; expect it after an introductory
security or networking course in the Cybersecurity A.S.</p>
<h2>AI Integration (Optional)</h2>
<p>AI assistants explain cryptographic ideas well, and they also suggest broken choices: outdated algorithms (MD5, SHA-1, DES), home-made
schemes, or keys written into code. Use standard, current algorithms from a vetted library, never paste real keys into an AI tool, and
follow your instructor's policy on AI-assisted work.</p>'''
write('CET2664', 'Encryption and Cryptography', H, 3, 45,
      'None found in the sources read (Lake-Sumter State College is the only carrier). Part of its Cybersecurity A.S.; expect introductory '
      'security or networking coursework first.',
      dict(summary='One carrier, Lake-Sumter State, 3 credits, 3 hours a week.', hours_source='published', offerings=[
          off('LSSC', 'Lake-Sumter State College', 'Encryption and Cryptography', 3, 45, 'Cybersecurity A.S.; state record effective August 2025.')]))
