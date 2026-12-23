# -*- coding: utf-8 -*-
"""Batch 314: drafts for CIS4367, CTS1110.  python scratchpad/b314/g2.py  (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b313')
from h313 import B, CONV, N, a, bullets, guide, lo, onet, rows, table  # noqa: E402

B['USER'] = onet('15-1232.00', 'Computer User Support Specialists', 'Help desk and desktop support, the usual first job')
B['NETS'] = onet('15-1231.00', 'Computer Network Support Specialists', 'Network support')
MS = 'https://learn.microsoft.com/en-us/'

# ---------------------------------------------------------------------------------------------------------------- CIS4367
L = [
    ('FAU', 'Florida Atlantic University', 'Operating Systems Security', 3, 'COP 4610 (operating systems), grade C, or permission of the instructor; three lecture hours a week'),
    ('FLPOLY', 'Florida Polytechnic University', 'Computer Security', 3, 'COP 3337 or COP 2080, with CNT 3004 as a corequisite, in the state record'),
]
guide('CIS4367', 'Operating Systems Security', L, '''<h2>Course Description</h2>
<p><strong>CIS4367 Operating Systems Security</strong> is an upper-division computer science course about how an operating system protects itself, its users
and their programs, and how that protection fails. The statewide title is <em>Architecting Operating System Security</em>. <strong>Two Florida public
universities</strong> carry it, both at <strong>3 credits</strong>: Florida Atlantic (FAU) and Florida Polytechnic. ⚠ They do not teach quite the same
course.</p>
<h3>⚠ Two courses on one number</h3>
''' + table([
    ('FAU, <em>Operating Systems Security</em>', 'After a full operating systems course',
     '<em>"the secure design of operating systems"</em>: through hands-on experiments, how <em>"hardware and software constructs protect modern operating systems"</em>'),
    ('Florida Polytechnic, <em>Computer Security</em>', 'After programming, alongside networking',
     'A broader first course in computer security: access control, authentication, vulnerability detection, operating system and database security, malware and policy'),
], head=('Institution and title', 'Where it sits', 'What it covers')) + '''
<p><strong>How to tell which you are in:</strong> if the course requires an operating systems course first and spends its time inside the kernel, it is the FAU
version. If it also covers databases and security policy, it is the Florida Polytechnic version. This guide's required outcomes are what both share.</p>
''' + lo(
    ['Explain how an operating system controls access to files, memory and devices.',
     'Compare authentication methods and their weaknesses.',
     'Describe attacks on operating systems and how each is reduced.',
     'Explain how viruses, Trojan horses and other malicious software work and how a system resists them.',
     'Explain the role of a security kernel or trusted base.',
     'Use tools that strengthen the security of an operating system.'],
    ['Enforce mandatory access control (FAU).',
     'Explain how hardware features support isolation and protection (FAU).',
     'Experiment with protection mechanisms and report the results (FAU).',
     'Explain database security issues (Florida Polytechnic).',
     'Form a security policy and explain how it is enforced (Florida Polytechnic).',
     'Detect vulnerabilities and select a mitigation (Florida Polytechnic).'],
    ['Security goals and threat models.', 'Access control models.', 'Authentication.', 'Protection of memory and processes.', 'Malicious software.', 'Operating system attacks and mitigation.', 'Security kernels.'],
    ['Mandatory access control in practice.', 'Hardware support for security.', 'Mobile code.', 'Database security (Florida Polytechnic).', 'Security policy (Florida Polytechnic).', 'Virtual machines and containers.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>FAU's state record lists four books, among them Trent Jaeger, <em>Operating System Security</em>, and Anderson and Dahlin, <em>Operating Systems: Principles
and Practice</em>. Florida Polytechnic's lists none. Check your syllabus before buying.</li>
<li>''' + a('https://pages.cs.wisc.edu/~remzi/OSTEP/', '<em>Operating Systems: Three Easy Pieces</em>') + ''': a free textbook, ideal for reviewing processes, memory
and file systems before the course.</li>
<li>''' + a('https://seedsecuritylabs.org/', 'SEED Labs') + ''': free labs that include software and operating system security.</li>
<li>''' + a('https://ocw.mit.edu/courses/6-858-computer-systems-security-fall-2014/', 'MIT OpenCourseWare 6.858') + ''', <em>Computer Systems Security</em> (Fall 2014): a
graduate course with lecture videos and labs, for students who want more depth.</li>
<li>''' + a('https://docs.kernel.org/admin-guide/LSM/index.html', 'Linux Security Module usage') + ''' (Linux kernel documentation) and ''' + a(
    MS + 'windows/security/', 'Windows security documentation') + ''' (Microsoft): how two real systems do it.</li>
<li>''' + a('https://www.cisecurity.org/cis-benchmarks', 'CIS Benchmarks') + ''': consensus recommendations for configuring systems securely.</li>
<li>''' + a(N + 'sp/800/123/final', 'NIST SP 800-123') + ''', <em>Guide to General Server Security</em> (July 2008): old, but clear on the steps of securing a server.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
{{ENG}}{{DEV}}{{SEC}}{{ADMIN}}</ul>
<p>The FAU version points most directly to systems programming and security engineering, in fields such as cloud platforms, embedded devices and defence
work. It is also good preparation for graduate study in computer security.</p>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + rows(L) + '''
<p>Both carry it at <strong>3 credits</strong>. FAU lists three contact hours a week, all lecture, which is about 45 in a 15-week term; the guide uses that
figure.</p>
<p>⚠ FAU opens the number to graduate as well as undergraduate students. If you may continue to a master's degree there, ask how taking it now affects your
later choices.</p>
<h3>Prepare the systems side</h3>
<p>Many students find the C programming and the operating system internals harder than the security. Review processes, virtual memory, system calls and file
permissions, and be ready to read C and work at a Linux command line. Plan for steady lab time.</p>
<h3>Keep experiments in a virtual machine</h3>
<p>Work with exploits and malware belongs in an isolated virtual machine with no connection to other computers. A mistake there costs a restart; on your own
laptop it can cost your files.</p>
{{LEGAL}}
<h3>Related courses under other numbers</h3>
''' + bullets(['<strong>[[CIS3367]]</strong> (FAMU, USF) and <strong>[[CIS3367C]]</strong> (Pensacola State): operating systems security one level lower in the numbering. The digits differ by one, '
               'so check which your degree names.',
               '<strong>[[CIS4361]]</strong> (UCF): Secure Operating Systems and Administration.',
               '<strong>[[CIS4360]]</strong> (Daytona State, FAMU, FSU, UF, UNF): a general computer security course, and the nearest match for Florida Polytechnic\'s version.',
               '<strong>[[CIS1358]]</strong> (St. Petersburg) and <strong>[[CIS2358C]]</strong> (South Florida State): lower division. They cannot supply upper-division hours toward a Florida '
               'bachelor\'s degree.',
               '<strong>[[COP4610]]</strong> Operating Systems: the prerequisite at FAU.']) + '''
<p>⚠ Because the two universities use this number for different courses, a match on the number alone can mislead a transfer evaluator. Send the syllabus and a
topic list. State equivalency does not cross numbers.</p>
<h2>AI Integration (Optional)</h2>
<p>AI assistants explain kernel code and system calls well enough to be a useful tutor. They also write C that compiles and still contains the memory errors
this course is about, and they suggest turning protections off to make something work: disabling mandatory access control is a common piece of bad advice.
Treat generated code as code to be reviewed, and ask what each change does to the system's protection. Follow your instructor's policy on AI-assisted
work.</p>''',
      'FAU: COP 4610 (operating systems), grade C, or permission of the instructor. Florida Polytechnic (titled Computer Security): COP 3337 or COP 2080, with CNT 3004 as a '
      'corequisite, in the state record. Both carry it at 3 credits. ⚠ These are two different courses on one number: FAU goes deep into operating system protection, while '
      'Florida Polytechnic teaches a broader first course in computer security. Send a syllabus when you transfer. Be ready to read C and to work at a Linux command '
      'line. ⚠ CIS 3367 is a similar course one digit away.',
      'Two Florida public universities carry CIS4367, both at 3 credits. FAU lists three contact hours a week; Florida Polytechnic publishes none.')

# ---------------------------------------------------------------------------------------------------------------- CTS1110
L = [
    ('CC', 'Chipola College', 'Microcomputer Operating Systems', 3, 'CTS 1131 as a corequisite, or consent of the department (2023–24 syllabus)'),
    ('PBSC', 'Palm Beach State College', 'Microcomputer Operating Systems', 3, 'CGS 1100 before or with it'),
    ('PHSC', 'Pasco-Hernando State College', 'Microcomputer Software Essentials', 3, 'none in the state record; lab fee'),
]
guide('CTS1110', 'Microcomputer Operating Systems', L, '''<h2>Course Description</h2>
<p><strong>CTS1110 Microcomputer Operating Systems</strong> teaches students to install, configure, secure and repair the operating system on a personal
computer, mainly Microsoft Windows. It is a first-year, hands-on course for associate in science (A.S.) degrees and certificates in networking,
cybersecurity and computer support. <strong>Three Florida public colleges</strong> carry it, all at <strong>3 credits</strong>: Chipola, Palm Beach State
and Pasco-Hernando.</p>
<p>The statewide title is <em>Operating Systems and Configuration for CompTIA's A+ Cert.</em>, and two of the three colleges build the course around that
certification.</p>
<h3>Two emphases</h3>
''' + table([
    ('Chipola and Pasco-Hernando', 'CompTIA A+ preparation', 'Install, maintain, optimise and troubleshoot Windows, with hardware, mobile devices, virtualisation and customer service'),
    ('Palm Beach State', 'Windows client administration', 'Users and groups, file permissions, profiles, local policies, auditing, protocols, remote access and printing on a network'),
], head=('Institution', 'Centre of the course', 'What stands out')) + '''
<p>Chipola's syllabus shows how wide the A+ version is: motherboards, processors, hard drives and printers appear beside Windows, and students take it with the
hardware course.</p>
''' + lo(
    ['Install and configure a current Windows operating system.',
     'Manage disks, files and folders.',
     'Create user accounts and assign suitable permissions.',
     'Connect a computer to a network and test the connection with basic tools.',
     'Apply security settings, updates and preventive maintenance.',
     'Diagnose and fix common operating system and startup problems.',
     'Back up and recover a system and its data.'],
    ['Set local policies, profiles and auditing (Palm Beach State).',
     'Monitor a system to find performance bottlenecks (Palm Beach State).',
     'Configure remote access and virtual private network connections (Palm Beach State).',
     'Run a second operating system in a virtual machine (Chipola, Pasco-Hernando).',
     'Follow professional operating procedures and work well with customers (Chipola, Pasco-Hernando).',
     'Prepare for the CompTIA A+ exams (Chipola, Pasco-Hernando).'],
    ['What an operating system does.', 'Installation, upgrades and updates.', 'File systems and storage.', 'Users, groups and permissions.', 'Networking a workstation.', 'Security basics.',
     'Maintenance, optimisation and troubleshooting.', 'Backup and recovery.'],
    ['Hardware review: motherboards, processors, memory and drives (Chipola).', 'Printers and laptops.', 'Mobile devices and client-side virtualisation.', 'Local policies and auditing (Palm Beach State).',
     'Encryption of files and network traffic (Palm Beach State).', 'Customer service.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Chipola's 2023–24 syllabus requires <em>TestOut PC Pro</em>, an online course with simulated labs. The other records name no current text. Buy the
version your college lists.</li>
<li>''' + a(MS + 'windows/client-management/', 'Manage Windows client') + ''' and ''' + a(MS + 'windows/security/', 'Windows security documentation') + ''': Microsoft's own
free references.</li>
<li>''' + a('https://www.virtualbox.org/', 'Oracle VirtualBox') + ''': open-source software for practising installations in a virtual machine, where nothing you break
matters.</li>
</ul>
<p>⚠ Microsoft ended support for ''' + a(MS + 'lifecycle/products/windows-10-home-and-pro', 'Windows 10 Home and Pro') + ''' on October 14, 2025. If a book or lab still uses
Windows 10, learn the ideas from it and check the steps on Windows 11. Some course descriptions also mention tools that are rarely used now, such as Telnet
and dial-up.</p>
<h2>Career Pathways</h2>
<ul>
{{USER}}{{NETS}}{{ADMIN}}</ul>
<p>Help desk and desktop support jobs exist in every Florida county, in schools, hospitals, local government and business. They reward patience and clear
explanation as much as technical skill, and they are a common first step toward networking and security work.</p>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + rows(L) + '''
<p>All three carry it at <strong>3 credits</strong>. None publishes a term total of contact hours; the guide's 45 are derived from ''' + CONV + ''' ⚠ Chipola
describes both lecture and structured lab work, so scheduled time may be higher. Check the class schedule.</p>
<h3>Certification: CompTIA A+</h3>
<p>''' + a('https://www.comptia.org/en-us/certifications/a/', 'CompTIA A+') + ''' takes two exams, in either order: Core 1 (hardware and networking) and Core 2 (operating
systems and security). The current version is V15. ⚠ This course lines up with <strong>Core 2</strong>. You need a hardware course, such as [[CTS1131]], and
further study for Core 1. Check the version printed on any study guide, and ask whether your college offers an exam voucher or awards credit for the
certification.</p>
<h3>Where it leads</h3>
''' + bullets(['<strong>[[CTS1120]]</strong>, cybersecurity fundamentals (Security+): the usual next step toward security.',
               '<strong>[[CTS1134]]</strong> or another first networking course.',
               'A Linux course. Security work uses both Windows and Linux, and this course covers mostly Windows.']) + '''
<h3>⚠ Not a computer science operating systems course</h3>
<p>This course teaches people to run and support an operating system. [[COP4610]] Operating Systems, in a computer science degree, teaches how one is designed
and programmed. CTS1110 does not replace it, and a 1000-level course cannot supply upper-division hours toward a Florida bachelor's degree. In an A.S. to
BAS pathway it normally counts within the A.S.; ask the receiving college.</p>
<h3>The same subject under other numbers</h3>
''' + bullets(['<strong>A+ software:</strong> [[CTS1133]] (Florida SouthWestern, Gulf Coast, Lake-Sumter), [[CTS1133C]] (Broward, FSCJ), [[CET1179C]] (Indian River State, South Florida State), '
               '[[CET2179C]] (Florida Gateway, Northwest Florida, St. Johns River State) and [[CGS1560]] (Miami Dade, St. Petersburg).',
               '<strong>Windows client:</strong> [[CTS1104]] (Indian River State), [[CTS1168C]] (Seminole State), [[CTS2161]] (Florida Gateway) and [[CTS2327]] (Santa Fe).']) + '''
<p>State equivalency does not cross numbers. If you change colleges partway through, a department can often match courses by syllabus, and an A+ certification
is recognised anywhere.</p>
<h2>AI Integration (Optional)</h2>
<p>AI assistants are good at explaining an error message and suggesting what to check next, and support staff use them daily. They also mix up Windows
versions, name menus that have moved, and offer registry edits or commands that can stop a computer from starting. Read a command before running it, try it
in a virtual machine, and back up first. Never paste a user's personal data or passwords into a public tool. Certification exams are taken without AI help,
so practise troubleshooting on your own, and follow your instructor's policy.</p>''',
      'Chipola: CTS 1131 (A+ hardware) as a corequisite, or consent of the department. Palm Beach State: CGS 1100 before or with it. Pasco-Hernando: none in the state record; a '
      'lab fee applies. All three carry it at 3 credits. No programming is needed. ⚠ For CompTIA A+ this course matches the Core 2 exam (operating systems and '
      'security); Core 1 (hardware and networking) needs a separate hardware course. ⚠ It is a support course, not a substitute for the computer science '
      'operating systems course (COP 4610).',
      'Three Florida public colleges carry CTS1110, all at 3 credits. None publishes a term total of contact hours.')
