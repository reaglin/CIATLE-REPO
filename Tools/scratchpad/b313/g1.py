# -*- coding: utf-8 -*-
"""Batch 313: drafts for CIS4200, CIS4253, CIS4365, CIS4364, CIS4203.  python scratchpad/b313/g1.py  (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b313')
from h313 import B, CONV, N, a, ai, bullets, guide, lo, rows, table  # noqa: E402

GC, IR_, SPC, USF = 'Gulf Coast State College', 'Indian River State College', 'St. Petersburg College', 'University of South Florida'
UNF, MDC = 'University of North Florida', 'Miami Dade College'
ALL3 = '<p>All four carry it at <strong>3 credits</strong>. %s The guide\'s 45 contact hours are derived from ' + CONV + '</p>'

# ---------------------------------------------------------------------------------------------------------------- CIS4200
L = [
    ('GCSC', GC, 'Penetration Testing and Vulnerability Analysis', 3, 'CTS 1120, CTS 1651 and CTS 2193; offered in fall; three lecture hours a week'),
    ('IRSC', IR_, 'Penetration Testing', 3, 'none listed in the 2026–27 catalogue'),
    ('SPC', SPC, 'Security Penetration Testing', 3, 'CIS 2352 (grade C in the state record) and admission to the BAS in Cybersecurity or in Technology Development and Management'),
    ('USF', USF, 'Penetration Testing', 3, 'COP 3515, grade C (program design)'),
]
guide('CIS4200', 'Penetration Testing', L, '''<h2>Course Description</h2>
<p><strong>CIS4200 Penetration Testing</strong> is an upper-division, hands-on course in testing the security of systems by attacking them with
permission. Students plan a test, gather information, find and exploit weaknesses in a lab, and report what they found and how to fix it. The
statewide title is <em>Penetration Testing for IT</em>. <strong>Four Florida public institutions</strong> carry it, all at <strong>3
credits</strong>: Gulf Coast State, Indian River State, St. Petersburg College and USF.</p>
<p>Indian River State's 2026–27 catalogue lists the stages a tester works through: <em>"reconnaissance, scanning and enumeration, vulnerability
analysis, exploitation, post-exploitation techniques, and reporting"</em>, practised <em>"in controlled lab environments ... ethically and
legally."</em></p>
<h3>What each college stresses</h3>
''' + table([
    ('St. Petersburg', 'The professional engagement: scoping, compliance-based assessment, scanning, attacks, tools, reporting',
     'Follows [[CIS2352]]; the outline tracks CompTIA PenTest+'),
    ('USF', 'Attacks and tools: denial of service, man-in-the-middle, password attacks; Bash scripting, buffer overflows, Metasploit',
     'Programming is required first. The state record also gives real time to ethical theory, hacktivism, cyberwar and privacy'),
    ('Indian River State', 'Finding and exploiting vulnerable machines in a gamified lab', 'Expects ease with networks and with Windows and Linux administration'),
    ('Gulf Coast', 'Security analysis of an organisation\'s infrastructure, with advanced testing techniques', 'Three earlier networking and security courses'),
], head=('Institution', 'Emphasis', 'How to recognise it')) + lo(
    ['Plan a penetration test: scope, rules of engagement, written authorisation and legal limits.',
     'Gather information about a target by passive and active methods.',
     'Scan and enumerate hosts and services, and interpret the output.',
     'Analyse vulnerabilities and decide which are worth exploiting.',
     'Exploit network, host and application weaknesses in an isolated lab.',
     'Explain post-exploitation, including privilege escalation.',
     'Write a report that ranks findings and recommends fixes.'],
    ['Write Bash scripts that automate testing tasks (USF).',
     'Analyse a buffer overflow and use it against a lab system (USF).',
     'Select and adapt a published exploit (USF).',
     'Assess wireless and specialised systems (St. Petersburg).',
     'Compare ethical theories and apply them to hacking, hacktivism and privacy (USF).',
     'Explain hashing and password cracking (Indian River State).'],
    ['Law, ethics, scoping and rules of engagement.', 'Reconnaissance and open-source information.', 'Scanning, enumeration and vulnerability analysis.',
     'Social engineering and password attacks.', 'Network, host and application attacks.', 'Privilege escalation and other post-exploitation steps.',
     'Reporting, remediation and communication with the client.'],
    ['Metasploit and Meterpreter.', 'Buffer overflows and fuzzing.', 'Netcat, Wireshark and Bash scripting.', 'Wireless and radio-frequency attacks.',
     'Compliance-based assessment.', 'Cyberwar, hacktivism and the philosophy of privacy (USF).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Texts: USF's state record names 2016 books on Kali Linux and Metasploit; tools have changed since, so buy what your instructor lists. The other
records name none.</li>
{{KALI}}{{S115}}{{WSTG}}{{ATTACK}}{{OTW}}</ul>
<h2>Career Pathways</h2>
<p>Penetration testing is seldom a first job. Most testers begin in systems administration, networking, software or a security operations centre,
and the same skills make better defenders.</p>
<ul>
{{PEN}}{{SEC}}{{ENG}}</ul>
<h2>Special Information</h2>
<h3>⚠ Permission comes first</h3>
{{LEGAL}}
<p>In paid work, the authority to test is a signed agreement naming the systems, dates and methods. If a tool reaches something outside the scope,
stop and report it.</p>
<h3>Credits and prerequisites by institution</h3>
''' + rows(L) + ALL3 % 'Gulf Coast lists three lecture hours a week.' + '''
<p>Even where no prerequisite is listed, know TCP/IP, common ports and the Linux command line before the term starts.</p>
<h3>⚠ One subject, several numbers</h3>
''' + bullets(['<strong>[[CIS4204]] Ethical Hacking</strong> (FAMU, Florida Polytechnic, Miami Dade, UF, USF): the nearest twin. ⚠ USF carries both '
               'numbers with different prerequisites, so check which one your degree names.',
               '<strong>[[CIS4221]]</strong> (UWF), <strong>[[EEL4806]]</strong> (FIU) and <strong>[[CIS3204C]]</strong> (Broward): the same subject at other institutions.',
               '<strong>[[CIS2352]]</strong> Ethical Hacking and <strong>[[CIS2222C]]</strong> Penetration Testing: lower-division courses at state colleges. A 2000-level '
               'course cannot supply upper-division hours toward a Florida bachelor\'s degree.',
               '<strong>[[CIS6220]]</strong>: USF\'s graduate course.']) + '''
<p>State equivalency does not cross numbers. Send a syllabus when you transfer, and get any substitution in writing.</p>
<h3>Certification</h3>
<p>St. Petersburg says its course gives <em>"foundational coverage"</em> for {{PENT}} and that students <em>"will need remediation to ensure success
on the exam"</em>, so plan extra study. CompTIA recommends three to four years in a penetration tester role. {{OSCP}} is earned through a hands-on
exam and is a longer-term goal.</p>
''' + ai('AI assistants can explain a tool\'s output and help draft a report. They also invent exploits, options and vulnerability numbers, so confirm '
         'every finding by hand and never paste a client\'s results into a public tool.'),
      'Varies. Gulf Coast: CTS 1120, CTS 1651 and CTS 2193. St. Petersburg: CIS 2352 and admission to the BAS in Cybersecurity or in Technology '
      'Development and Management. USF: COP 3515, grade C. Indian River State: none listed. Know TCP/IP, ports and the Linux command line before '
      'starting, even where they are not required. ⚠ Test only systems you have written permission to test: unauthorised access is a crime under '
      'Chapter 815, Florida Statutes. ⚠ CIS 4204 Ethical Hacking is a close twin under another number, and USF carries both.',
      'Four Florida public institutions carry CIS4200, all at 3 credits. Gulf Coast lists three lecture hours a week.')

# ---------------------------------------------------------------------------------------------------------------- CIS4253
L = [
    ('BC', 'Broward College', 'Social and Professional Issues in IT', 3, 'CEN 4722 in the state record. The 2026–27 catalogue names the course as a requirement but prints no entry for it'),
    ('PESC', 'Pensacola State College', 'Ethics in Information Technology', 3, 'admission to the BAS in Cybersecurity (state record); offered in spring'),
    ('SPC', SPC, 'Ethics for Information Technology', 3, 'admission to the BAS in Cybersecurity'),
    ('USF', USF, 'Ethics for Information Technology', 3, 'no course; junior or senior standing, majors only, permit required'),
]
guide('CIS4253', 'Ethics for Information Technology', L, '''<h2>Course Description</h2>
<p><strong>CIS4253 Ethics for Information Technology</strong> asks what people who build, run and secure computer systems owe to everyone else.
Students learn ethical theories and professional codes, then apply them to privacy, intellectual property, free speech, security, workplace
monitoring and new technology. It is a reading, discussion and writing course, not a technical one. The statewide title is <em>Ethical Issues for
Information Technology</em>. <strong>Four Florida public institutions</strong> carry it, all at <strong>3 credits</strong>: Broward, Pensacola
State, St. Petersburg College and USF.</p>
<p>USF describes <em>"the professional code of ethics and a survey of ethical issues in computing such as intellectual property, security, privacy,
and copyright."</em> St. Petersburg aims to <em>"promote the critical examination and responsible use of IT."</em></p>
<h3>Differences in emphasis</h3>
''' + bullets(['<strong>USF and St. Petersburg:</strong> ethical theory and a structured way of deciding. St. Petersburg students write their own IT code of ethics.',
               '<strong>Pensacola State:</strong> business settings, including employee monitoring, compliance, whistle-blowing, contingent and H-1B workers, and cloud computing.',
               '<strong>Broward:</strong> the wider social and professional context, with teamwork and professional speaking and writing.']) + lo(
    ['Recognise an ethical issue in an IT situation and name the people it affects.',
     'Explain major ethical theories, such as consequentialism, duty-based ethics and virtue ethics.',
     'Apply a step-by-step method to reach and defend a decision.',
     'Explain the duties set out in professional codes of ethics.',
     'Analyse privacy questions, including data collection and workplace monitoring.',
     'Explain copyright, patents and other intellectual property as they apply to software and data.',
     'Discuss computer crime and the responsibilities of people who secure systems.'],
    ['Write a personal or organisational IT code of ethics (St. Petersburg).',
     'Explain how the First Amendment applies to online speech (USF, Pensacola State).',
     'Discuss whistle-blowing and the use of contingent and H-1B workers (Pensacola State).',
     'Work in a team and present findings orally and in writing (Broward).',
     'Evaluate ethical questions raised by artificial intelligence and automated decisions.'],
    ['Ethical theories and methods of decision making.', 'Professional codes and responsibilities.', 'Privacy and surveillance.', 'Intellectual property.',
     'Computer crime and security.', 'Freedom of expression online.', 'Effects of IT on work and society.'],
    ['Social networking.', 'Reliability and trust in computer systems.', 'Computing in medicine and business.', 'History of computing (Broward).',
     'Outsourcing, compliance and corporate responsibility.', 'Artificial intelligence and bias.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Pensacola State's record names George Reynolds, <em>Ethics in Information Technology</em> (4th edition, 2012). USF's names a 1995 book. This field
changes quickly, so use the edition your instructor assigns.</li>
<li>''' + a('https://www.computer.org/education/code-of-ethics', 'Software Engineering Code of Ethics') + ''' (IEEE Computer Society). The ACM Code of
Ethics and Professional Conduct is the other code most courses use.</li>
<li><em>Stanford Encyclopedia of Philosophy</em>, free: ''' + a('https://plato.stanford.edu/entries/it-privacy/', 'Privacy and Information Technology')
      + ''' and the archived entry ''' + a('https://plato.stanford.edu/archives/sum2020/entries/ethics-computer/', 'Computer and Information Ethics') + ''' (2020).</li>
<li>''' + a('https://www.copyright.gov/dmca/', 'The Digital Millennium Copyright Act') + ''' (U.S. Copyright Office): notice-and-takedown, and the rule
against circumventing technical protections.</li>
<li>''' + a('https://ocw.mit.edu/courses/6-805-ethics-and-the-law-on-the-electronic-frontier-fall-2005/', 'MIT OpenCourseWare 6.805') + ''', <em>Ethics and the Law on
the Electronic Frontier</em> (Fall 2005): readings and cases, for historical depth.</li>
</ul>
<h2>Career Pathways</h2>
<p>The course supports every IT career more than it leads to one. It is most directly useful in work where policy and judgement are the job.</p>
<ul>
{{SEC}}{{CMP}}{{MGR}}</ul>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + rows(L) + ALL3 % 'None publishes a term total of contact hours.' + '''
<p>⚠ At Pensacola State and St. Petersburg the course is open only to students admitted to the bachelor's programme, and at USF only to majors with a
permit.</p>
<h3>USF: more than an elective</h3>
<p>USF lists two attributes: <strong>State Communication Requirement (6AC)</strong> and <strong>Community Engaged Learning</strong>. Expect substantial
graded writing and a community component. Ask how the 6AC attribute counts if you are transferring in or out.</p>
<h3>Florida law worth reading alongside it</h3>
''' + bullets(['{{S501}}: the duty to protect personal information and to report breaches.',
               a('https://www.flsenate.gov/Laws/Statutes/2026/Chapter815/All', 'Chapter 815, Florida Statutes') + ': computer crimes. What is legal and what is right are different questions, and '
               'the course asks both.']) + '''
<h3>The same subject under other numbers</h3>
''' + bullets(['<strong>Upper division:</strong> [[CIS3253]] (UNF), [[CIS3250]] (FSU), [[CIS4250]] (FAMU), [[CGS3092]] (Gulf Coast, Polk State) and [[CIS3215]] Ethics in Cybersecurity (Miami Dade).',
               '<strong>Lower division:</strong> [[CGS2091]] (Hillsborough, Miami Dade, Tallahassee State), [[CGS2091C]] (Seminole State, Valencia), [[CIS2223]] (Palm Beach State) and '
               '[[CIS2252]] (Lake-Sumter). A 2000-level course cannot supply upper-division hours.',
               '<strong>Philosophy departments:</strong> [[PHI3681]] Ethics, Data, and Technology, at seven public institutions.']) + '''
<p>State equivalency does not cross numbers, and computing programmes often require their own ethics course. Ask before you substitute.</p>
<h2>AI Integration (Optional)</h2>
<p>AI is now part of the subject: who is responsible when an automated decision harms someone, whose work trained the model, and what a worker should
disclose. It is also a poor substitute for the work. A chatbot will produce a balanced-sounding essay that never commits to a position, and may invent
cases, statutes and quotations. The skill being taught is making a judgement and defending it, so do that part yourself, check every source, and
follow your instructor's policy on AI-assisted writing.</p>''',
      'No course prerequisite is common to all four. Pensacola State and St. Petersburg: admission to the BAS in Cybersecurity. USF: junior or senior '
      'standing, majors only, permit required. Broward: CEN 4722 in the state record. All four carry it at 3 credits. ⚠ This is a reading, discussion and '
      'writing course; at USF it also carries the State Communication Requirement (6AC), so expect substantial graded writing. Lower-division IT '
      'ethics courses (CGS 2091, CIS 2223, CIS 2252) are different numbers and cannot supply upper-division hours.',
      'Four Florida public institutions carry CIS4253, all at 3 credits. None publishes contact hours.')

# ---------------------------------------------------------------------------------------------------------------- CIS4365
L = [
    ('FIU', 'Florida International University', 'Enterprise Cybersecurity Policies and Practices', 3, 'CNT 4403 or EEL 4806 (current catalogue, where the title is <em>Enterprise Security</em>)'),
    ('SJRSC', 'St. Johns River State College', 'Computer Security Policies and Disaster Preparedness', 3, 'none in the state record; check the college catalogue'),
    ('UNF', UNF, 'Computer Security Policies and Disaster Preparedness', 3, 'CIS 4360'),
    ('USF', USF, 'Computer Security Policies and Disaster Preparedness', 3, 'CIS 3360, grade C'),
]
guide('CIS4365', 'Computer Security Policies and Disaster Preparedness', L, '''<h2>Course Description</h2>
<p><strong>CIS4365 Computer Security Policies and Disaster Preparedness</strong> is an upper-division course in preparing an organisation for the day
its systems fail, whether the cause is an attack, an accident or a hurricane. Students assess risk, write security policy, and build, test and
rehearse plans for business continuity and disaster recovery. <strong>Four Florida public institutions</strong> carry it, all at <strong>3
credits</strong>: FIU, St. Johns River State, UNF and USF.</p>
<p>USF puts the idea simply: when a disaster interrupts an organisation, <em>"the impact on the organization is determined by how prepared it is for
dealing with these disruptions."</em></p>
<h3>Two emphases</h3>
''' + table([
    ('USF, St. Johns River State, UNF', 'Security policy and disaster recovery planning', 'Policies, procedures, roles, plan testing and rehearsal. At UNF students also use and develop '
     'software that creates and tracks policies and plans'),
    ('FIU', 'Enterprise security', 'Threat analysis, quantitative and qualitative risk measures, vulnerability assessment, security audits and cost, with disaster recovery as one part'),
], head=('Institution', 'Centre of the course', 'What to expect')) + lo(
    ['Assess the risks facing an organisation\'s information and operations.',
     'Write security policies and the procedures that carry them out.',
     'Conduct a business impact analysis and set recovery priorities.',
     'Develop a business continuity and disaster recovery plan.',
     'Define the roles of the people who carry out a plan.',
     'Plan how to test and rehearse a plan, and revise it from the results.',
     'Explain how an organisation should respond to a security breach.'],
    ['Justify a mitigation strategy by comparing its cost with the risk (FIU).',
     'Describe types of security audit and the standards behind them, such as ISO 27000 (FIU).',
     'Write an incident handling report (FIU).',
     'Use or develop software to create and track policies and plans (UNF).',
     'Plan for physical terrorism and cyberterrorism (USF).'],
    ['Risk assessment.', 'Security policy, standards and procedures.', 'Protecting physical assets, data and people.', 'Business impact analysis.',
     'Business continuity and disaster recovery planning.', 'Testing, training and exercises.', 'Incident response.'],
    ['Security audits and standards.', 'Cost and benefit of controls.', 'Malware containment.', 'Legal and ethical duties.', 'Vulnerability assessment and testing (FIU).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Texts in the state records: Wallace and Webber, <em>The Disaster Recovery Handbook</em> (USF); Robert Johnson, <em>Security Policies and
Implementation Issues</em>, 2nd edition (FIU). Confirm the edition with your instructor.</li>
<li>''' + a(N + 'sp/800/34/r1/upd1/final', 'NIST SP 800-34 Rev. 1') + ''', <em>Contingency Planning Guide for Federal Information Systems</em> (2010): the
clearest free outline of a contingency plan.</li>
<li>''' + a(N + 'sp/800/84/final', 'NIST SP 800-84') + ''' (September 2006): how to design tests, training and exercises for IT plans.</li>
<li>''' + a(N + 'sp/800/30/r1/final', 'NIST SP 800-30 Rev. 1') + ''' (September 2012): conducting risk assessments.</li>
{{IR}}{{CSF}}<li>''' + a('https://www.ready.gov/business', 'Ready Business') + ''' (Ready.gov): preparedness planning for businesses, useful for
class projects.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
{{BCP}}{{SEC}}{{CMP}}{{MGR}}</ul>
<p>Florida employers have a particular need for this work. Hospitals, utilities, banks, local governments and the hospitality industry all plan for
hurricanes as well as for ransomware.</p>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + rows(L) + ALL3 % 'None publishes a term total of contact hours.' + '''
<p>Three of the four expect an earlier security course ([[CIS3360]], [[CIS4360]] or [[CNT4403]]). FIU's state record names EEL 4789 where its current
catalogue names EEL 4806; follow the catalogue.</p>
<h3>Florida law you will meet</h3>
''' + bullets(['{{S501}}: businesses and government bodies must report a breach of personal information. One affecting 500 or more people in Florida goes to the Department of Legal '
               'Affairs within 30 days. A breach response plan has to meet that clock.',
               '{{S282}}: cybersecurity duties of state agencies, a useful model for a policy project.']) + '''
<h3>The same subject under other numbers</h3>
''' + bullets(['[[CGS3812]] Business Continuity and Disaster Recovery (Pensacola State) and [[ISM4572]] IT Continuity (FGCU): upper division.',
               '[[CGS2811]] (Florida Gateway, Florida SouthWestern, St. Petersburg): incident response and disaster recovery at lower division. It cannot supply upper-division hours.',
               '[[CIS3361]] Information Security Management: overlaps on policy and risk, with less on recovery.']) + '''
<p>State equivalency does not cross numbers. Send a syllabus when you transfer.</p>
<h3>What makes a good project</h3>
<p>Most of the grade in a course like this usually rests on a written plan. Choose an organisation you can ask questions of, keep the plan short
enough to be used in an emergency, name people's roles and not only their job titles, and show how it will be tested.</p>
<h2>AI Integration (Optional)</h2>
<p>AI assistants draft policies and recovery plans quickly, and the results look complete. They are also generic: they cannot know which system your
organisation must restore first, who has the keys, or which supplier will answer at night. Those answers come from the business impact analysis, which
is the part to do yourself. Check every legal or standards reference at its source, never put real network details or contact lists into a public tool,
and follow your instructor's policy on AI-assisted work. Rules for staff use of AI are now a normal policy topic, so expect to write some.</p>''',
      'USF: CIS 3360, grade C. UNF: CIS 4360. FIU: CNT 4403 or EEL 4806. St. Johns River State: none in the state record; check the college catalogue. All four '
      'carry it at 3 credits. Three of the four expect an earlier security course, so take one first. ⚠ FIU\'s version is a broader enterprise security '
      'course (threat analysis, audits, vulnerability testing) in which disaster recovery is one part; send a syllabus, not just the number, when you transfer.',
      'Four Florida public institutions carry CIS4365, all at 3 credits. None publishes contact hours.')

# ---------------------------------------------------------------------------------------------------------------- CIS4364
L = [
    ('MDC', MDC, 'Intrusion Detection and Incident Response', 4, 'CIS 3360'),
    ('UCF', 'University of Central Florida', 'Cyber Defense Analysis', 3, 'CIS 3360, grade C; offered in fall'),
    ('UNF', UNF, 'Intrusion Detection', 3, 'CNT 4504 and CIS 4360 (computer networks and computer security)'),
]
guide('CIS4364', 'Intrusion Detection', L, '''<h2>Course Description</h2>
<p><strong>CIS4364 Intrusion Detection</strong> is an upper-division course about noticing an attack and dealing with it. Students learn how detection
systems decide that something is wrong, how to read the alerts, logs and traffic they produce, and what an organisation should do next. The statewide
title is <em>Information Systems Intrusion Detection</em>. <strong>Three Florida public institutions</strong> carry it: <strong>Miami Dade at 4
credits, UCF and UNF at 3</strong>.</p>
<h3>⚠ Same subject, three centres of gravity</h3>
''' + table([
    ('UNF, <em>Intrusion Detection</em>', 'The detection systems themselves', 'Models and algorithms, anomaly and misuse detection on hosts and networks, deployment, policy and legal issues, current research'),
    ('Miami Dade, <em>Intrusion Detection and Incident Response</em>', 'Responding to incidents', 'SIEM, threat intelligence, triage, containment and recovery, with separate units on malware, email, web, '
     'cloud and insider incidents'),
    ('UCF, <em>Cyber Defense Analysis</em>', 'The analyst\'s work', 'Behavioural analytics, monitoring traffic, threat hunting, automation, compliance; its state record uses TestOut CyberDefense Pro labs'),
], head=('Institution and title', 'Centre', 'What stands out')) + '''
<p>A student who wants to study how detection works should look for the first. A student preparing for a security operations job will find the other two
closer to daily work.</p>
''' + lo(
    ['Describe the components of an intrusion detection system and compare host-based and network-based systems.',
     'Compare signature (misuse) detection with anomaly detection, including false positives and false negatives.',
     'Capture and interpret network traffic and logs to recognise an attack.',
     'Explain where detection fits in a layered defence, and what it cannot see.',
     'Describe common threats, attackers and attack methods.',
     'Explain the steps of incident response, from preparation to recovery and review.',
     'Discuss policy and legal questions raised by monitoring.'],
    ['Explain SIEM architecture and what a successful deployment needs (Miami Dade).',
     'Use threat intelligence to guide detection and response (Miami Dade, UCF).',
     'Handle malware, email, web, cloud and insider incidents (Miami Dade).',
     'Collect and preserve digital evidence as a first responder (Miami Dade).',
     'Hunt for threats and automate routine analysis (UCF).',
     'Evaluate detection models, algorithms and current research (UNF).'],
    ['Threats, vulnerabilities and attack stages.', 'Host and network intrusion detection.', 'Signature and anomaly detection.', 'Logging, monitoring and alert analysis.',
     'Placing, tuning and managing sensors.', 'Incident response.', 'Policy, privacy and law.'],
    ['SIEM platforms.', 'Cyber threat intelligence.', 'Forensic readiness and evidence.', 'Cloud and wireless incidents.', 'Insider threats.', 'Behavioural analytics and automation.',
     'History of intrusion detection and research topics (UNF).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
{{IDS}}{{WIRE}}{{MTA}}{{S94}}{{S92}}{{IR}}{{ATTACK}}</ul>
<h2>Career Pathways</h2>
<p>Security operations centres are the usual first employer for these skills, and many run shifts around the clock. Ask about hours when you
interview.</p>
<ul>
{{SEC}}{{ADMIN}}{{ENG}}{{DFA}}{{NICE}}</ul>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + rows(L) + '''
<p>No carrier publishes a term total of contact hours. The guide's 45 are derived from ''' + CONV + ''' Miami Dade's 4 credits would be 60 by the same
rule. ⚠ A student moving from UCF or UNF into Miami Dade's programme may be a credit short; ask how it is made up.</p>
<h3>Prepare the networking</h3>
<p>UNF requires a networks course; Miami Dade and UCF do not name one. Alerts make sense only if you know what normal traffic looks like, so be sure of
the TCP handshake, DNS, HTTP and common ports before you begin.</p>
<h3>Similar courses under other numbers</h3>
''' + bullets(['[[CNT2404]] (Daytona State) and [[CNT2404C]] (FSCJ): intrusion detection at lower division. [[CTS2315]] (Gulf Coast) joins it with firewalls.',
               '[[CIS2772]] Cybersecurity Operations Fundamentals and [[CTS2126C]] or [[CIS2350]] (CySA+): analyst courses at state colleges.',
               '[[CTS4124]] Threat Detection and Mitigation: upper division.',
               '[[CET4862]] (Daytona State), [[CIS2393]] (Pasco-Hernando) and [[CNT2413C]] (Valencia): network forensics and incident response.']) + '''
<p>State equivalency does not cross numbers, and a 2000-level course cannot supply upper-division hours toward a Florida bachelor's degree.</p>
<h3>Certification</h3>
<p>None of the three descriptions promises exam preparation. The content overlaps with {{CYSA}}, whose current version is V4; the English V3 exam retired
on December 22, 2026, so check the version of any study guide you buy.</p>
<h3>Stay inside the law</h3>
{{LEGAL}}
<p>Capturing other people's traffic without authority can also be unlawful. Use lab networks and published capture files.</p>
''' + ai('Machine learning has long been used for anomaly detection, and commercial tools now write a summary of each alert. A summary can miss the one '
         'log line that matters or state a guess as fact, so go back to the raw evidence before you act.'),
      'Miami Dade: CIS 3360. UCF: CIS 3360, grade C. UNF: CNT 4504 and CIS 4360. ⚠ 4 credits at Miami Dade, 3 at UCF and UNF. Know TCP/IP, DNS, HTTP and '
      'common ports before starting, even where no networks course is required. ⚠ The three versions differ in emphasis: detection systems and algorithms '
      '(UNF), incident response (Miami Dade), and the analyst\'s work (UCF). Send a syllabus when you transfer.',
      'Three Florida public institutions carry CIS4364: Miami Dade at 4 credits, UCF and UNF at 3. None publishes contact hours.')

# ---------------------------------------------------------------------------------------------------------------- CIS4203
L = [
    ('FIU', 'Florida International University', 'Principles and Practices of Digital Forensics Science', 3,
     'one college mathematics course and one basic programming course; a 2000-level programming course (or EEL 2880) before or with it'),
    ('FLPOLY', 'Florida Polytechnic University', 'Digital Forensics', 3, 'CIS 4367 (computer security) as a corequisite, in the state record'),
    ('USF', USF, 'Cyber Forensics and Investigations', 3, 'COP 2030 and MAD 2104 (programming and discrete mathematics)'),
]
guide('CIS4203', 'Principles and Practices of Digital Forensics Science', L, '''<h2>Course Description</h2>
<p><strong>CIS4203</strong> is an upper-division introduction to digital forensics: finding, preserving, analysing and presenting evidence held on
computers, phones and networks so that it stands up in court or in an internal investigation. The statewide title is <em>Computer Forensics &amp;
Investigations</em>. <strong>Three Florida public universities</strong> carry it, all at <strong>3 credits</strong>: FIU, Florida Polytechnic and
USF.</p>
<p>USF teaches <em>"the methods of acquiring, preserving, retrieving, and presenting data that have been processed electronically and stored on
computer media for use in legal proceedings."</em></p>
<h3>What each university stresses</h3>
''' + table([
    ('USF', 'Microsoft Windows systems and legal proceedings', 'The narrowest and most traditional version'),
    ('Florida Polytechnic', 'Evidence beyond the PC: mobile devices, networks and the cloud', 'Disk, registry, Linux, memory, packet, internet and email analysis'),
    ('FIU', 'The computational side of forensics', 'Tools and algorithms, large-scale data, machine learning, deepfakes, drones, image and biometric analysis'),
], head=('Institution', 'Emphasis', 'What stands out')) + lo(
    ['Explain the stages of a digital investigation: identification, preservation, acquisition, analysis and reporting.',
     'Acquire a forensic image and verify it with a cryptographic hash.',
     'Maintain a chain of custody and explain why it matters.',
     'Explain how file systems store, delete and recover files.',
     'Examine operating system evidence, including the Windows registry and logs.',
     'Use forensic software and state its limits.',
     'Write a clear, factual report of findings.'],
    ['Analyse Linux artifacts, memory and network packets (Florida Polytechnic).',
     'Trace email and internet activity (FIU, Florida Polytechnic).',
     'Explain evidence collection from mobile devices and the cloud (Florida Polytechnic).',
     'Apply machine learning to forensic data and discuss its trade-offs (FIU).',
     'Recognise signs of manipulated images, audio or video (FIU).',
     'Explain password cracking and the effect of encryption on an investigation (FIU).'],
    ['The forensic process and the role of the examiner.', 'Evidence handling, legal authority and chain of custody.', 'Disks, partitions and file systems.',
     'Imaging, hashing and validation.', 'Windows forensics.', 'Recovery of deleted data.', 'Reporting and testimony.'],
    ['Linux and macOS or iOS systems.', 'Memory analysis.', 'Network and email forensics.', 'Mobile, cloud and social media evidence.', 'Drones and Internet of Things devices (FIU).',
     'Biometric, image and audio analysis (FIU).', 'Big data tools (FIU).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Texts in the state records: Joakim Kävrestad, <em>Fundamentals of Digital Forensics</em> (FIU, 2019); Anson and Bunting, <em>Mastering Windows Network
Forensics and Investigation</em> (USF, 2007). The second is old; confirm before buying.</li>
{{AUTOPSY}}{{CFREDS}}{{S86}}{{S101}}{{WIRE}}</ul>
<p>Disk images are large. Allow for free storage and a computer that can run a virtual machine.</p>
<h2>Career Pathways</h2>
<ul>
{{DFA}}{{SEC}}{{ENG}}</ul>
<p>Some posts, especially in law enforcement and government, require a background investigation or a security clearance. Examiners may also have to view
disturbing material, including evidence of violence and of crimes against children. Ask employers what support they provide, and use it.</p>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + rows(L) + '''
<p>All three carry it at <strong>3 credits</strong>. None publishes a term total of contact hours; the guide's 45 are derived from ''' + CONV + '''</p>
<h3>Evidence in Florida courts</h3>
<p>The rules are in {{CH90}}, the Florida Evidence Code. Section 90.901 requires evidence to be authenticated, which is why hashing and chain of custody
matter. Section 90.702 governs testimony by experts, who may qualify through <em>"knowledge, skill, experience, training, or education"</em>. A course
alone does not make a student an expert witness.</p>
<h3>⚠ Examine only what you are authorised to examine</h3>
{{LEGAL}}
<p>The same applies to a friend's phone or an employer's laptop. Use practice images.</p>
<h3>⚠ One subject, many numbers</h3>
''' + bullets(['<strong>[[CIS4203C]]</strong> Digital Forensics (UCF): the same number, filed as one integrated lecture and laboratory course.',
               '<strong>Other upper-division numbers:</strong> [[CIS4366]] (Miami Dade, UNF), [[CIS4385]] (FSU, Pensacola State), [[CIS4385C]] (FAMU), [[CIS3385]] (UWF), [[EEL4802]] (FIU, Florida Polytechnic), '
               '[[ISM4324]] (six institutions) and [[CJE3213]] (St. Petersburg and USF, in criminal justice).',
               '<strong>Lower division:</strong> [[CIS2381]], [[CET2880C]], [[CGS2135]] and [[CAP2140]]. These cannot supply upper-division hours.',
               '<strong>Further study:</strong> [[CIS4388]] Advanced Computer Forensics (Miami Dade).']) + '''
<p>FIU, Florida Polytechnic and USF each teach the subject under a second number as well, so check which one your degree names. State equivalency does
not cross numbers; send a syllabus when you transfer.</p>
<h3>Certification</h3>
<p>No carrier says the course prepares for an exam. A related professional credential is the {{GCFE}}, which centres on Windows evidence.</p>
<h2>AI Integration (Optional)</h2>
<p>AI tools can sort thousands of images, transcribe audio and summarise long message threads, and FIU includes them in the course. In this field an
unexplained result is a problem: an examiner must be able to say how a conclusion was reached and repeat it. Treat AI output as a lead, confirm it in the
original evidence, and record the tool and version used. Generated images, audio and video also mean that a file's authenticity is now a question to
investigate. Never upload case material to a public AI service, and follow your instructor's policy on AI-assisted work.</p>''',
      'FIU: one college mathematics course and one basic programming course, with a 2000-level programming course (or EEL 2880) before or with it. USF: '
      'COP 2030 and MAD 2104. Florida Polytechnic: CIS 4367 as a corequisite (state record). All three carry it at 3 credits. A working knowledge of operating '
      'systems and file systems helps everywhere. ⚠ Digital forensics runs under many numbers in Florida (among them CIS 4203C, 4366 and 4385, EEL 4802, '
      'ISM 4324 and CJE 3213); check which one your degree names. ⚠ Examine only devices and data you are authorised to examine.',
      'Three Florida public universities carry CIS4203, all at 3 credits. None publishes contact hours.')
