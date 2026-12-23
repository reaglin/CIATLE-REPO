# -*- coding: utf-8 -*-
"""Batch 313: drafts for CIS2352, CIS2381, CIS1531, CIS2350, CIS2772.  python scratchpad/b313/g2.py  (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b313')
from h313 import CONV, a, ai, bullets, guide, lo, rows, table  # noqa: E402

GC, SPC, MDC = 'Gulf Coast State College', 'St. Petersburg College', 'Miami Dade College'
CF, FGC, NWF, TSC = 'College of Central Florida', 'Florida Gateway College', 'Northwest Florida State College', 'Tallahassee State College'
LOWER = ('<p>⚠ A 2000-level course cannot supply upper-division hours toward a Florida bachelor\'s degree, and state equivalency does not cross numbers. '
         'If you plan to continue, ask the university department in writing how this course will count.</p>')

# ---------------------------------------------------------------------------------------------------------------- CIS2352
L = [
    ('CF', CF, 'Ethical Hacking', 3, 'CTS 2134 (networking)'),
    ('FGC', FGC, 'Ethical Hacking', 3, 'CNT 2414 and CTS 1134 in the current listing; the state record names CET 2663 with CTS 1134, grade C'),
    ('GCSC', GC, 'Ethical Hacking I', 3, 'CTS 1111, CTS 1120 and CTS 1650; offered in fall'),
    ('NWFSC', NWF, 'Ethical Hacking Fundamentals', 3, 'CNT 1000C or CET 1134, grade C; offered in fall'),
    ('PHSC', 'Pasco-Hernando State College', 'Ethical Hacking', 3, 'CNT 1401 (network security)'),
    ('SCFMS', 'State College of Florida', 'Ethical Hacking', 3, 'CIS 1355, with CTS 2390 or CTS 2143'),
    ('SFC', 'Santa Fe College', 'Ethical Hacking', 3, 'CET 2883C and CTS 1134 in the current listing; the state record names CTS 1120, grade C'),
    ('SPC', SPC, 'Ethical Hacking', 3, 'CIS 1358 (operating system security), grade C in the state record'),
    ('TSC', TSC, 'Ethical Hacking', 3, 'CNT 2401 (network security); additional fee'),
]
guide('CIS2352', 'Ethical Hacking', L, '''<h2>Course Description</h2>
<p><strong>CIS2352 Ethical Hacking</strong> teaches how attackers break into computers and networks, so that students can test systems lawfully and
defend them. It is a hands-on course, usually taken near the end of an associate in science (A.S.) degree or certificate in cybersecurity or network
security. The statewide title is <em>Ethical Hacking I</em>. <strong>Nine Florida public colleges</strong> carry it, all at <strong>3
credits</strong>: Central Florida, Florida Gateway, Gulf Coast, Northwest Florida, Pasco-Hernando, Santa Fe, State College of Florida, St. Petersburg
and Tallahassee State.</p>
<p>Several colleges share one description: students use <em>"the various tools and methods that security professionals use to analyze an information
system in order to discover vulnerabilities and protect against information loss, cyberterrorism, and corporate espionage"</em>, learn <em>"how to
properly document a security test"</em>, and study <em>"the legal and ethical ramifications of penetration testing."</em></p>
<p>Santa Fe adds the history of hacking and prepares students for zero-day attacks, which security software does not yet recognise. St. Petersburg and
Northwest Florida include some computer programming.</p>
''' + lo(
    ['Explain what an ethical hacker may and may not do under the law, and why written permission is required.',
     'Describe the stages of a penetration test.',
     'Explain how TCP/IP works well enough to recognise its weaknesses.',
     'Gather information about a target through footprinting and social engineering techniques.',
     'Scan ports and enumerate systems with standard tools.',
     'Identify vulnerabilities in common operating systems and network services.',
     'Recommend countermeasures and document a security test.'],
    ['Explain web server and wireless network vulnerabilities (St. Petersburg).',
     'Explain buffer overflows and how attackers use them (Central Florida, Florida Gateway).',
     'Intercept and interrupt network communications in a lab, and defend against it (Gulf Coast).',
     'Prepare penetration testing deliverables for a client (Central Florida, Pasco-Hernando).',
     'Write or read simple programs used in testing (St. Petersburg, Northwest Florida).',
     'Respond to hacking incidents, including zero-day exploits (Santa Fe).'],
    ['Ethics, law and rules of engagement.', 'TCP/IP review.', 'Footprinting and social engineering.', 'Port scanning and enumeration.',
     'Operating system vulnerabilities.', 'Malware, password and network attacks.', 'Countermeasures.', 'Documenting a security test.'],
    ['Web application and web server attacks.', 'Wireless attacks.', 'Buffer overflows.', 'Cryptography.', 'Basic programming for security testers.', 'History of hacking (Santa Fe).',
     'Firewalls, intrusion detection and honeypots.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Texts named in state records: <em>Hands-On Ethical Hacking and Network Defense</em>, Cengage (4th edition, Central Florida; an earlier edition at
Northwest Florida); Solomon and Oriyano, <em>Ethical Hacking: Techniques, Tools, and Countermeasures</em>, 4th edition (Florida Gateway). Central
Florida also uses NDG online labs. Check your college's list.</li>
{{KALI}}{{OTW}}{{S115}}{{WSTG}}{{ATTACK}}</ul>
<h2>Career Pathways</h2>
<p>With an A.S. degree, the first job is more often in network support or a security operations centre than in penetration testing. The course helps in
both, because defenders need to know how attacks work.</p>
<ul>
{{SEC}}{{ADMIN}}{{PEN}}{{NICE}}</ul>
<h2>Special Information</h2>
<h3>⚠ Permission comes first</h3>
{{LEGAL}}
<p>College networks are included. Follow your college's acceptable-use policy and keep every exercise inside the lab.</p>
<h3>Credits and prerequisites by institution</h3>
''' + rows(L) + '''
<p>All nine carry it at <strong>3 credits</strong>. Gulf Coast, Northwest Florida, State College of Florida and Tallahassee State list three hours a week,
which matches the guide's 45, derived from ''' + CONV + '''</p>
<p>The prerequisites differ in number but not in purpose: every college wants networking, security or both first. Be comfortable with IP addressing,
ports and the command line before you start.</p>
<h3>Integrated versions</h3>
<p>[[CIS2352C]] is the same subject filed as a combined lecture and laboratory course at Hillsborough, Polk State and South Florida State. Hillsborough and
South Florida State follow it with [[CIS2359C]] Ethical Hacking II.</p>
<h3>⚠ Moving to a bachelor's degree</h3>
<ul>
<li><strong>St. Petersburg</strong> builds on this course: CIS2352 is the prerequisite for its upper-division [[CIS4200]].</li>
<li><strong>Universities</strong> teach the subject as [[CIS4204]] (FAMU, Florida Polytechnic, Miami Dade, UF, USF), [[CIS4200]], [[CIS4221]] (UWF) or [[EEL4806]] (FIU), and
may ask you to take it again.</li>
<li>⚠ At St. Petersburg, credit is given for CIS 2352 or CJE 1660, not both.</li>
</ul>
''' + LOWER + '''
<h3>Certification</h3>
<p>St. Petersburg, State College of Florida and Tallahassee State point the course toward EC-Council's Certified Ethical Hacker (CEH). Completing a course
does not by itself make you eligible for the exam, and exam fees are substantial, so read EC-Council's current rules before you pay. {{PENT}} covers
similar ground.</p>
<ul>
{{SECPLUS}}</ul>
''' + ai('AI assistants can explain a command or a scan result to a beginner. They also invent options and vulnerability numbers, so confirm each one.'),
      'Every college requires networking, security or both first. Central Florida: CTS 2134. Florida Gateway: CNT 2414 and CTS 1134. Gulf Coast: CTS 1111, '
      'CTS 1120, CTS 1650. Northwest Florida: CNT 1000C or CET 1134. Pasco-Hernando: CNT 1401. State College of Florida: CIS 1355 with CTS 2390 or CTS 2143. '
      'Santa Fe: CET 2883C and CTS 1134. St. Petersburg: CIS 1358. Tallahassee State: CNT 2401. Several require grade C. ⚠ Test only systems you have '
      'written permission to test: unauthorised access is a crime under Chapter 815, Florida Statutes. ⚠ A 2000-level course cannot supply '
      'upper-division hours; universities teach the subject as CIS 4204, CIS 4200 or CIS 4221.',
      'Nine Florida public colleges carry CIS2352, all at 3 credits. Four list three hours a week.')

# ---------------------------------------------------------------------------------------------------------------- CIS2381
L = [
    ('CC', 'Chipola College', 'Introduction to Digital Forensics', 3, 'CIS 1352 or consent of the department (2023–24 syllabus)'),
    ('CF', CF, 'Foundations of Digital Forensics', 3, 'CET 2180 (Practical PC Technician)'),
    ('EFSC', 'Eastern Florida State College', 'Foundations of Digital Forensics', 3, 'none'),
    ('GCSC', GC, 'Computer Forensics and Incident Response', 3, 'CTS 1120; offered in spring; three lecture hours a week'),
]
guide('CIS2381', 'Foundations of Digital Forensics', L, '''<h2>Course Description</h2>
<p><strong>CIS2381 Foundations of Digital Forensics</strong> introduces the recovery and examination of digital evidence. Students learn how computers
store data, how to copy it without changing it, how to find what a user did or tried to hide, and how to report the results for a civil, criminal or
workplace case. The statewide title is <em>Computer Forensics and Incident Response</em>. <strong>Four Florida public colleges</strong> carry it, all at
<strong>3 credits</strong>: Central Florida, Chipola, Eastern Florida State and Gulf Coast.</p>
<p>Eastern Florida describes digital forensics as <em>"the application of traditional forensic science principles and practices to obtain electronically
stored evidence."</em></p>
<h3>⚠ Evidence, or incident response?</h3>
''' + table([
    ('Central Florida, Chipola, Eastern Florida', 'Evidence and investigation', 'Imaging, file systems, forensic tools, laboratory practice, reports and testimony'),
    ('Gulf Coast', 'Incident response', 'Inspecting servers, networks and workstations as part of a response team: detecting intrusions, reading logs, tracing the intruder'),
], head=('Institution', 'Centre of the course', 'What you will do')) + lo(
    ['Explain what digital forensics is and how an investigation proceeds.',
     'Describe how to secure a scene and handle digital evidence.',
     'Make a forensic copy of a storage device and verify it with a hash.',
     'Explain how disks and file systems store and delete data.',
     'Use forensic tools to recover and examine files.',
     'Examine evidence left by an operating system, such as logs.',
     'Write an investigation report.'],
    ['Compare investigations by police and by private employers (Eastern Florida).',
     'Extract metadata from documents and images (Eastern Florida).',
     'Collect volatile information from a running Windows or Linux system (Eastern Florida).',
     'Describe evidence collection from phones and mobile devices (Eastern Florida).',
     'Detect an intrusion and trace it through log files (Gulf Coast).',
     'Explain what qualifies a person to testify as an expert witness (Central Florida).'],
    ['The forensic process and professional conduct.', 'Scenes, seizure and storage of evidence.', 'Acquisition, imaging and hashing.', 'Storage devices and file systems.',
     'Forensic hardware and software.', 'Windows evidence.', 'Reports.'],
    ['Linux and macOS evidence and the boot process.', 'Email investigations.', 'Mobile devices.', 'Network forensics and virtual machines.', 'Log analysis and intrusion detection (Gulf Coast).',
     'Setting up a forensics laboratory.', 'Computer forensics law.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Nelson, Phillips and Steuart, <em>Guide to Computer Forensics and Investigations</em>, Cengage (6th edition at Central Florida; Chipola's state record
lists the 5th). Chipola's 2023–24 syllabus asks for a Cengage Unlimited subscription.</li>
{{AUTOPSY}}<li>FTK Imager, used at Eastern Florida to make and check images.</li>
{{CFREDS}}{{S86}}{{S101}}{{IR}}</ul>
<h2>Career Pathways</h2>
<ul>
{{DFA}}{{SEC}}</ul>
<p>Dedicated forensics jobs often ask for a bachelor's degree, experience or a police background, so many graduates start in IT support or security. Some
posts require a background investigation. Examiners may have to view disturbing material, including evidence of violence and of crimes against children;
ask employers what support they provide, and use it.</p>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + rows(L) + '''
<p>All four carry it at <strong>3 credits</strong>. Gulf Coast lists three lecture hours a week, which matches the guide's 45, derived from ''' + CONV + '''</p>
<p>Eastern Florida lists no prerequisite, but its outline goes deep into Windows and Linux. If you are new to either, practise file systems and the
command line first.</p>
<h3>Evidence in Florida courts</h3>
<p>{{CH90}}, the Florida Evidence Code, requires evidence to be authenticated (section 90.901) and sets the test for expert testimony (section 90.702).
Careful notes, hashes and a chain of custody are how an examiner meets the first.</p>
<h3>⚠ Examine only what you are authorised to examine</h3>
{{LEGAL}}
<p>That includes a friend's phone or an employer's laptop. Use practice images.</p>
<h3>⚠ One subject, many numbers</h3>
''' + bullets(['<strong>Same number, combined lecture and laboratory:</strong> [[CIS2381C]] (Hillsborough).',
               '<strong>Other state college numbers:</strong> [[CET2880C]] (Miami Dade, Northwest Florida, Tallahassee State, Valencia), [[CET2880]] (Lake-Sumter, Pasco-Hernando), [[CGS2135]] (Florida SouthWestern), '
               '[[CGS2135C]] (Polk State), [[CGS1135C]] (South Florida State) and [[CAP2140]] (Palm Beach State).',
               '<strong>Upper division:</strong> [[CIS4203]] (FIU, Florida Polytechnic, USF), [[CIS4366]] (Miami Dade, UNF), [[CIS4385]] (FSU, Pensacola State) and [[CIS3385]] (UWF).']) + LOWER + '''
<h3>Certification</h3>
<p>None of the four descriptions promises exam preparation, though Chipola's outcomes include learning which industry certifications exist. The {{GCFE}} is a
later goal for working examiners.</p>
<h2>AI Integration (Optional)</h2>
<p>AI tools can sort images, transcribe audio and summarise long message threads. An examiner, though, must be able to explain how a conclusion was reached
and repeat it, which "the AI said so" does not satisfy. Treat AI output as a lead, confirm it in the original evidence, and record the tool used. Never
upload case material to a public AI service, and follow your instructor's policy on AI-assisted work.</p>''',
      'Varies. Eastern Florida: none. Gulf Coast: CTS 1120. Central Florida: CET 2180. Chipola: CIS 1352 or consent of the department. All four carry it at 3 '
      'credits. Basic skill with Windows, Linux and file systems helps everywhere. ⚠ Gulf Coast\'s version centres on incident response; the other three '
      'centre on evidence and investigation. ⚠ Digital forensics runs under many numbers in Florida (among them CET 2880C, CGS 2135 and CAP 2140), and a '
      '2000-level course cannot supply upper-division hours. ⚠ Examine only devices and data you are authorised to examine.',
      'Four Florida public colleges carry CIS2381, all at 3 credits. Gulf Coast lists three lecture hours a week.')

# ---------------------------------------------------------------------------------------------------------------- CIS1531
L = [
    ('MDC', MDC, 'Introduction to Secure Scripting', 4, 'none (competency document, Fall 2025)'),
    ('NWFSC', NWF, 'Scripting for Cybersecurity Professionals', 3, 'CET 2179C, grade C; offered in spring; three hours a week'),
    ('PBSC', 'Palm Beach State College', 'Introduction to Secure Scripting', 3, 'COP 1000, grade C or higher; an A.S. course'),
]
guide('CIS1531', 'Introduction to Secure Scripting', L, '''<h2>Course Description</h2>
<p><strong>CIS1531 Introduction to Secure Scripting</strong> teaches students to write short programs that automate the work of a system administrator or
security analyst, and to write them safely. Students use the command shells of Windows and Linux and then a scripting language, usually Python. The
statewide title is <em>Scripting for Cyber Security Professionals</em>. <strong>Three Florida public colleges</strong> carry it: <strong>Miami Dade at 4
credits, Palm Beach State and Northwest Florida State at 3</strong>.</p>
<p>Miami Dade and Palm Beach State share a description: students <em>"create secure scripts and programs using system shells and programming
languages; implement and debug algorithms to solve problems; automate and perform administrative tasks; manage data handling, and backup and
storage."</em></p>
<h3>⚠ Two versions</h3>
''' + table([
    ('Miami Dade, Palm Beach State', 'Secure scripting for administrators', 'PowerShell, Bash and Python; input validation, permissions and encryption'),
    ('Northwest Florida State', 'Scripting for penetration testers', 'Flowcharts, Windows batch files, Linux shell, HTML and JavaScript for web attacks, Ruby and Python, then a short look at assembly, '
     'debugging and disassembly'),
], head=('Institution', 'Purpose', 'Languages and topics')) + lo(
    ['Compare common scripting languages and the systems they run on.',
     'Write, run and debug simple shell scripts in Windows and Linux.',
     'Plan a script with pseudocode or a flowchart before writing it.',
     'Use variables, conditions, loops, functions and text processing.',
     'Write Python scripts that solve practical problems.',
     'Automate a common system administration task.',
     'Read an unfamiliar script and explain what it does.'],
    ['Write scripts that validate input, check types and bounds, and set permissions safely (Miami Dade, Palm Beach State).',
     'Encrypt and decrypt messages and files in a script (Miami Dade, Palm Beach State).',
     'Use regular expressions to search logs and text (Miami Dade, Palm Beach State).',
     'Design scripts with classes and objects (Palm Beach State).',
     'Explain how HTML and JavaScript are involved in web attacks (Northwest Florida).',
     'Write simple Ruby scripts and follow basic assembly code (Northwest Florida).'],
    ['Command shells and scripting environments.', 'Problem solving, pseudocode and flowcharts.', 'Variables, control structures and functions.', 'Linux shell scripting.',
     'Python basics.', 'Testing and debugging.', 'Automating administrative tasks.'],
    ['PowerShell.', 'Windows batch files (Northwest Florida).', 'Input validation and other secure coding habits.', 'Regular expressions.', 'Encryption in scripts.', 'Object-oriented Python.',
     'HTML, JavaScript and Ruby (Northwest Florida).', 'Assembly and disassembly (Northwest Florida).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>The records we read name no text. These free sources cover most of the course.</li>
<li>Al Sweigart, ''' + a('https://automatetheboringstuff.com/', '<em>Automate the Boring Stuff with Python</em>') + ''': free to read online under a Creative Commons
licence, and written for beginners.</li>
<li>''' + a('https://docs.python.org/3/tutorial/', 'The Python Tutorial') + ''' (Python documentation).</li>
<li>''' + a('https://learn.microsoft.com/en-us/powershell/scripting/overview', 'What is PowerShell?') + ''' (Microsoft Learn) and the ''' + a('https://www.gnu.org/software/bash/manual/', 'GNU Bash manual') + '''.</li>
<li>''' + a('https://www.shellcheck.net/', 'ShellCheck') + ''': finds mistakes in shell scripts and explains them.</li>
<li>''' + a('https://owasp.org/projects/secure-coding-practices-quick-reference-guide', 'OWASP Secure Coding Practices') + ''': a checklist on input validation and other habits. The project is
archived and its content has moved to the OWASP Developer Guide, but the list is still available.</li>
</ul>
<p>You need a computer that can run a Linux virtual machine or the Windows Subsystem for Linux. A Chromebook or tablet is unlikely to be enough.</p>
<h2>Career Pathways</h2>
<p>Scripting is a skill that raises the value of every other IT course. Analysts use it to search logs, administrators to configure many machines at
once, and testers to adapt tools.</p>
<ul>
{{ADMIN}}{{SEC}}{{PEN}}{{DEV}}</ul>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + rows(L) + '''
<p>No carrier publishes a term total of contact hours. Northwest Florida lists three hours a week, which matches the guide's 45, derived from ''' + CONV + ''' Miami
Dade's 4 credits would be 60 by the same rule. ⚠ A student moving to Miami Dade's programme from a 3-credit version may be a credit short.</p>
<h3>Is it a first programming course?</h3>
<p>At Miami Dade it can be, since nothing is required first. Palm Beach State requires [[COP1000]], and Northwest Florida requires an earlier technical
course. If you have never programmed, allow several extra hours a week in the first month, and type the examples yourself.</p>
<h3>Related courses</h3>
''' + bullets(['[[CIS2533]] Basic Network and Security Scripting (Santa Fe): the closest match under another number.',
               '[[COP2341C]] Linux Shell Scripting (Valencia).',
               '[[CIS3534C]] Scripting for Network Professionals (FSCJ): upper division.']) + '''
<p>⚠ Computing degrees at the universities usually require a specific programming course. CIS1531 is unlikely to replace it, and state equivalency does not
cross numbers, so ask before you rely on it.</p>
<h3>Stay inside the law</h3>
{{LEGAL}}
<p>A script can do harm faster than a person can. Test on a copy or a virtual machine, and never run one you have not read.</p>
<h2>AI Integration (Optional)</h2>
<p>AI assistants write scripts well enough to be useful and badly enough to be dangerous. Common faults are the ones this course teaches you to
catch: unchecked input, passwords written into the code, commands that delete more than intended, and modules that do not exist. Write your first
scripts without help, since you cannot check what you cannot read. After that, ask the tool to explain or review your code, read every line it gives you, run
it in a virtual machine first, and never paste real passwords or keys into it. Follow your instructor's policy on AI-assisted work.</p>''',
      'Miami Dade: none. Palm Beach State: COP 1000, grade C or higher. Northwest Florida State: CET 2179C, grade C. ⚠ 4 credits at Miami Dade, 3 at the other '
      'two. ⚠ Northwest Florida\'s version is aimed at penetration testing (batch files, JavaScript, Ruby, Python, a little assembly); the other two teach '
      'PowerShell, Bash and Python with secure coding. The course is unlikely to replace a university\'s required programming course, so ask first. You need a '
      'computer that can run Linux in a virtual machine.',
      'Three Florida public colleges carry CIS1531: Miami Dade at 4 credits, Northwest Florida State and Palm Beach State at 3. Northwest Florida lists three hours a week.')

# ---------------------------------------------------------------------------------------------------------------- CIS2350
L = [
    ('DSC', 'Daytona State College', 'Principles of Information Assurance', 3, 'CET 1600; offered fall and spring. ⚠ An introductory security course, not CySA+'),
    ('FGC', FGC, 'Cybersecurity Analysis', 3, 'CTS 1134, grade C in the state record'),
    ('MDC', MDC, 'Cybersecurity Analysis', 4, 'CTS 1120 and CTS 1134 (competency document, Fall 2025)'),
]
guide('CIS2350', 'Cybersecurity Analysis (CySA+)', L, '''<h2>Course Description</h2>
<p><strong>CIS2350 Cybersecurity Analysis</strong> trains students to think like a security analyst: watch systems, recognise an attack, work out what the
attacker wants, and respond. It is an intermediate course, taken after networking and basic security. <strong>Three Florida public colleges</strong> carry
the number: <strong>Miami Dade at 4 credits, Florida Gateway and Daytona State at 3</strong>.</p>
<h3>⚠ Two different courses share this number</h3>
''' + table([
    ('Miami Dade, Florida Gateway', '<strong>Cybersecurity analysis</strong> at intermediate level', 'Phases of an attack, detection and response, analytics; related to CompTIA CySA+'),
    ('Daytona State', '<strong>Principles of Information Assurance</strong>, an introduction to security', 'Basic principles, threats, physical security, the Common Criteria, hardening Windows and Linux'),
], head=('Institution', 'What it teaches', 'How to recognise it')) + '''
<p><strong>This guide describes the analysis course.</strong> The statewide title, <em>Computer Security</em>, is broad enough to cover both. Daytona State
students will find the guide to [[CTS1120]] closer to their course. An evaluator who matches on the number alone cannot tell the two apart, so send the
syllabus when you transfer.</p>
<p>Miami Dade and Florida Gateway say students learn <em>"to identify the phases of an attack, the motivations of the adversary, the resources and techniques
they use, the intended effect, or end-game, and how to mitigate threats. Topics include intrusion detection and response, analytics and advanced threat
visibility."</em></p>
''' + lo(
    ['Describe the phases of an attack and the motives and methods of attackers.',
     'Identify threats and vulnerabilities in networks, hosts and applications.',
     'Scan a network and interpret the results.',
     'Capture and analyse traffic and logs for signs of intrusion.',
     'Explain intrusion detection methods and monitoring.',
     'Explain the steps of incident response.',
     'Recommend measures that reduce a threat, using defence in depth.'],
    ['Design a vulnerability assessment and management programme (Miami Dade).',
     'Use threat modelling, and explain the root causes of vulnerabilities (Miami Dade).',
     'Conduct a basic forensic analysis (Miami Dade).',
     'Apply secure coding and code review practices (Miami Dade).',
     'Explain privacy, acceptable use and codes of ethics (Miami Dade).',
     '<strong>Daytona State\'s course:</strong> explain core security principles and harden Windows and Linux computers.'],
    ['Attackers, attack phases and threat types.', 'Network and host monitoring.', 'Vulnerability scanning and analysis.', 'Intrusion detection.', 'Access control and identity.',
     'Incident response.', 'Security controls and frameworks.'],
    ['Threat modelling.', 'Forensic analysis.', 'Secure software development.', 'Reverse engineering and penetration testing (Miami Dade).', 'Workplace and communication skills (Miami Dade).',
     '<strong>Daytona State:</strong> physical security, the Common Criteria, Windows and Linux hardening.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>The records we read name no text. If your section follows CySA+, make sure any study guide matches the current version (see below).</li>
{{WIRE}}{{IDS}}{{MTA}}{{ATTACK}}{{IR}}{{CSF}}</ul>
<h2>Career Pathways</h2>
<p>The course aims at the junior analyst post in a security operations centre. Many of these run shifts around the clock, so ask about hours.</p>
<ul>
{{SEC}}{{ADMIN}}{{NICE}}</ul>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + rows(L) + '''
<p>No carrier publishes a term total of contact hours. The guide's 45 are derived from ''' + CONV + ''' Miami Dade's 4 credits would be 60 by the same rule. ⚠ A
student moving to Miami Dade's programme from a 3-credit version may be a credit short.</p>
<h3>⚠ Certification: CySA+ has just changed</h3>
<p>Florida Gateway says its course prepares students for {{CYSA}}. <strong>The English V3 exam retired on December 22, 2026, and V4 is the current
version.</strong> Before you buy a book or a practice test, check that it covers V4, and ask your instructor which version the course follows. Miami Dade's
Fall 2025 document no longer carries CySA+ in the title and does not promise exam preparation.</p>
<ul>
{{SECPLUS}}</ul>
<h3>The same subject under other numbers</h3>
''' + bullets(['[[CIS2121]] Cybersecurity Analysis (Daytona State; at State College of Florida, <em>Security Operations Management</em>). ⚠ At Daytona State this number, not CIS2350, is the analysis course.',
               '[[CTS2126C]] Cybersecurity Analyst (Polk State; at Broward the same number is a PenTest+ course).',
               '[[CIS2772]] Cybersecurity Operations Fundamentals: similar work, usually with Cisco material.',
               '[[CIS3122]] (Gulf Coast), [[CIS3122C]] (Pensacola State), [[CTS4124]] and [[CIS4364]]: upper division.']) + LOWER + '''
<h3>Stay inside the law</h3>
{{LEGAL}}
<p>Capturing other people's traffic without authority can also be unlawful. Use lab networks and published capture files.</p>
''' + ai('AI summaries of alerts are now common in analyst tools. They save time and sometimes miss the one log line that matters, so go back to the raw '
         'evidence before you act.'),
      'Miami Dade: CTS 1120 and CTS 1134. Florida Gateway: CTS 1134, grade C. Daytona State: CET 1600. ⚠ Two different courses share this number: intermediate '
      'cybersecurity analysis (Miami Dade, Florida Gateway) and Principles of Information Assurance, an introductory security course (Daytona State). Send the '
      'syllabus, not just the number, when you transfer. ⚠ 4 credits at Miami Dade, 3 elsewhere. ⚠ The English CySA+ V3 exam retired on December 22, 2026; '
      'check that study materials cover V4.',
      'Three Florida public colleges carry CIS2350: Miami Dade at 4 credits, Daytona State and Florida Gateway at 3. Daytona State teaches a different, introductory course.')

# ---------------------------------------------------------------------------------------------------------------- CIS2772
L = [
    ('FSWSC', 'Florida SouthWestern State College', 'Security Operations Center', 3, 'CTS 1314 in the current listing; the state record names CTS 1120, grade C. Confirm in the catalogue'),
    ('HC', 'Hillsborough College', 'Cybersecurity Operations Fundamentals', 3, 'CET 1600 and CNT 1401, or permission of the instructor; college-level reading, writing and mathematics'),
    ('TSC', TSC, 'Cybersecurity Operations Fundamentals', 3, 'CET 1600 or CNT 2401 (state record); three hours a week'),
]
guide('CIS2772', 'Cybersecurity Operations Fundamentals', L, '''<h2>Course Description</h2>
<p><strong>CIS2772 Cybersecurity Operations Fundamentals</strong> prepares students to work in a security operations centre (SOC), the team that watches an
organisation's networks and responds when something goes wrong. <strong>Three Florida public colleges</strong> carry it, all at <strong>3
credits</strong>: Florida SouthWestern State, Hillsborough and Tallahassee State.</p>
<p>Hillsborough's 2026–27 catalogue says students learn <em>"core network security concepts and techniques that are needed in today's Security Operations Center
(SOC) to monitor, detect, analyze, and respond to threats on a network using a variety of security tools."</em></p>
<h3>Two routes through the same work</h3>
''' + table([
    ('Hillsborough, Tallahassee State', 'First of two courses, tied to Cisco\'s cybersecurity operations certification', 'Network protocols, intrusion data, endpoint security, cryptography. The second course is [[CIS2621]]'),
    ('Florida SouthWestern, <em>Security Operations Center</em>', 'How a SOC runs', 'SOC processes, log management and correlation, SIEM deployment, threat intelligence, incident response'),
], head=('Institution', 'Approach', 'What stands out')) + lo(
    ['Explain what a security operations centre does, and the roles and workflow within it.',
     'Describe the normal operation of a network, its protocols and its security devices.',
     'Identify and classify common network attacks.',
     'Use monitoring tools to detect an attack.',
     'Analyse logs, alerts and intrusion data, and separate real incidents from false alarms.',
     'Explain defence in depth.',
     'Follow the steps of incident response.'],
    ['Evaluate vulnerabilities on endpoints and ways to reduce them (Hillsborough).',
     'Explain how cryptography helps and hinders monitoring (Hillsborough).',
     'Explain how a SIEM collects and correlates events, and how it is deployed (Florida SouthWestern).',
     'Use threat intelligence and indicators of compromise to improve detection (Florida SouthWestern).',
     'Prepare for Cisco\'s associate-level cybersecurity exam (Hillsborough, Tallahassee State).'],
    ['The SOC: people, processes and technology.', 'Network protocols and services.', 'Threats, attacks and indicators of compromise.', 'Network monitoring tools.', 'Logs, events and alerts.',
     'Intrusion analysis.', 'Incident response.'],
    ['SIEM platforms.', 'Threat intelligence.', 'Endpoint security.', 'Windows and Linux basics for analysts.', 'Cryptography.', 'SOC procedures and metrics.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>The records we read name no text. Colleges that teach Cisco courses commonly use Cisco Networking Academy material; ask whether access is included in your
fees.</li>
{{WIRE}}{{IDS}}{{MTA}}{{ATTACK}}{{S92}}{{IR}}</ul>
<h2>Career Pathways</h2>
<p>The target is a first post as a SOC analyst. Many SOCs run around the clock, so new analysts often work nights and weekends. It is demanding work and a
good place to learn. Help desk or network support experience makes an applicant stronger.</p>
<ul>
{{SEC}}{{ADMIN}}{{NICE}}</ul>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + rows(L) + '''
<p>All three carry it at <strong>3 credits</strong>. Tallahassee State lists three hours a week, which matches the guide's 45, derived from ''' + CONV + '''</p>
<p>Do not skip the networking. Most of the course consists of deciding whether traffic is normal, and that depends on knowing TCP/IP, DNS, HTTP and common
ports.</p>
<h3>⚠ Certification: the exam has a new name</h3>
<p>Hillsborough and Tallahassee State name the "CCNA Cybersecurity Operations" certification. Cisco has renamed it more than once: after CCNA Cyber Ops it was
CyberOps Associate, and it is now listed as <strong>CCNA Cybersecurity</strong>, still with exam number <strong>200-201</strong>. Match any study material to
the current exam topics on Cisco's own site before you buy. {{CYSA}} is a vendor-neutral alternative.</p>
<ul>
{{SECPLUS}}</ul>
<h3>The same subject under other numbers</h3>
''' + bullets(['[[CIS2772C]] CCNA Cybersecurity Operations (Polk State): the same number as a combined lecture and laboratory course.',
               '⚠ [[CIS2722C]] Cybersecurity Operations Fundamentals (Pensacola State): the same title, with one digit different. Check which number is on your transcript.',
               '[[CIS2350]] and [[CIS2121]]: cybersecurity analysis courses at other state colleges.',
               '[[CNT3411]] Security Operations (Pensacola State) and [[CIS4364]] Intrusion Detection: upper division.']) + LOWER + '''
<h3>Stay inside the law</h3>
{{LEGAL}}
<p>Capturing other people's traffic without authority can also be unlawful. Use lab networks and published capture files.</p>
''' + ai('SOC tools increasingly sort and summarise alerts with AI, which changes the junior analyst\'s job from reading every alert to checking the '
         'machine\'s judgement. That takes more understanding, not less.'),
      'Hillsborough: CET 1600 and CNT 1401, or permission of the instructor. Tallahassee State: CET 1600 or CNT 2401 (state record). Florida SouthWestern: CTS 1314 in '
      'the current listing, CTS 1120 in the state record; confirm in the catalogue. All three carry it at 3 credits. Know TCP/IP, DNS, HTTP and common ports before '
      'starting. ⚠ At Hillsborough and Tallahassee State this is the first of two courses (CIS 2621 follows). ⚠ Pensacola State\'s course of the same title is CIS '
      '2722C, a different number. A 2000-level course cannot supply upper-division hours.',
      'Three Florida public colleges carry CIS2772, all at 3 credits. Tallahassee State lists three hours a week.')
