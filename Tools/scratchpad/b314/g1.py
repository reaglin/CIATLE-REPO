# -*- coding: utf-8 -*-
"""Batch 314: drafts for CIS4622, CNT4524, CJE4694.  python scratchpad/b314/g1.py  (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b313')
from h313 import B, CONV, N, a, ai, bullets, guide, lo, onet, rows, table  # noqa: E402

ALL3 = '<p>All three carry it at <strong>3 credits</strong>. %s The guide\'s 45 contact hours are derived from ' + CONV + '</p>'
SEED = ('<li>' + a('https://seedsecuritylabs.org/', 'SEED Labs') + ': more than 40 free security labs, covering software, network, web, operating system and mobile app '
        'security.</li>\n')
B['DET'] = onet('33-3021.00', 'Detectives and Criminal Investigators', 'Criminal investigation')
B['INTEL'] = onet('33-3021.06', 'Intelligence Analysts', 'Intelligence and crime analysis')
B['SEED'] = SEED

# ---------------------------------------------------------------------------------------------------------------- CIS4622
L = [
    ('FGCU', 'Florida Gulf Coast University', 'Hands-on Cybersecurity', 3, 'COP 3003'),
    ('FLPOLY', 'Florida Polytechnic University', 'Secure Systems Lab', 3, 'CEN 4010, CIS 4362 and CNT 4409 (secure software engineering, applied cryptography, network security), in the state record'),
    ('USF', 'University of South Florida', 'Hands-on Cybersecurity', 3, 'COP 2513, grade B; majors only'),
]
guide('CIS4622', 'Hands-On Cybersecurity', L, '''<h2>Course Description</h2>
<p><strong>CIS4622 Hands-On Cybersecurity</strong> is an upper-division course in which students attack and defend computer networks in a lab instead of
only reading about it. <strong>Three Florida public universities</strong> carry it, all at <strong>3 credits</strong>: FGCU, Florida Polytechnic and
USF.</p>
<p>FGCU and USF share one description: <em>"how to perform common offense and defense activities on computer networks, penetration testing, software
exploit basics, basic network forensics, and basics on incident response."</em></p>
<h3>⚠ A first security course at two universities, a late one at the third</h3>
''' + table([
    ('FGCU and USF, <em>Hands-on Cybersecurity</em>', 'One programming course', 'A broad practical introduction: networking basics, sniffing, scanning, exploits, basic cryptography, forensics and incident response'),
    ('Florida Polytechnic, <em>Secure Systems Lab</em>', 'Three courses: secure software engineering, applied cryptography and network security',
     'A lab that puts earlier security courses to work: ethical hacking, penetration testing, fault tolerance and forensics after an attack'),
], head=('Institution and title', 'What you need first', 'What the course is')) + '''
<p>The prerequisites tell you more than the titles do. A student who takes the FGCU or USF version has not covered what Florida Polytechnic assumes on the
first day.</p>
''' + lo(
    ['Capture and interpret network traffic.',
     'Scan a network and identify hosts, services and likely weaknesses.',
     'Use common penetration testing tools in an isolated lab.',
     'Explain how a basic software vulnerability is exploited and how it is prevented.',
     'Carry out basic network forensics after an incident.',
     'Describe the first steps of incident response.',
     'Relate technical findings to the risks an organisation faces.'],
    ['Assess the security posture of a realistic enterprise network (FGCU, USF).',
     'Analyse security data both by hand and with automated tools (FGCU, USF).',
     'Design a new security tool for a stated need (FGCU, USF).',
     'Apply cryptography and secure design to a working system (Florida Polytechnic).',
     'Explain how fault tolerance keeps a system running under attack or failure (Florida Polytechnic).'],
    ['Networking review.', 'Traffic sniffing and analysis.', 'Scanning and reconnaissance.', 'Penetration testing.', 'Basics of software exploits.', 'Network forensics.',
     'Incident response.', 'Law and ethics of testing.'],
    ['Basic cryptography (USF).', 'Security analytics.', 'Building security tools.', 'Fault tolerance.', 'Digital forensics after an attack.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>No carrier's state record names a textbook. Expect lab instructions, tool documentation and virtual machines.</li>
{{SEED}}{{WIRE}}{{KALI}}{{OTW}}{{S115}}{{ATTACK}}{{IR}}<li>''' + a('https://www.virtualbox.org/', 'Oracle VirtualBox') + ''': open-source software for running lab
machines on your own computer.</li>
</ul>
<h2>Career Pathways</h2>
<p>A course like this gives you something to show in an interview. Keep a record of the labs you completed, what you found and how you fixed it, within
your instructor's rules on sharing solutions.</p>
<ul>
{{SEC}}{{PEN}}{{ENG}}{{DFA}}{{NICE}}</ul>
<h2>Special Information</h2>
<h3>⚠ The lab is the only place to practise</h3>
{{LEGAL}}
<p>A campus network, a neighbour's Wi-Fi and an employer's server are all outside the lab, even when you mean no harm.</p>
<h3>Credits and prerequisites by institution</h3>
''' + rows(L) + ALL3 % 'None publishes a term total of contact hours.' + '''
<p>⚠ USF sets the bar at a <strong>grade of B</strong> in COP 2513 and restricts the course to majors, so check both before you plan a term around it.</p>
<h3>How to prepare</h3>
<p>None of the FGCU and USF prerequisites is a networking course, though most of the work happens on networks. Before the term, review IP addresses,
ports, the TCP handshake and DNS, and be comfortable at a Linux command line. Expect lab time beyond the scheduled class.</p>
<h3>Related courses under other numbers</h3>
''' + bullets(['<strong>[[CIS4204]] Ethical Hacking</strong> and <strong>[[CIS4200]] Penetration Testing</strong>: deeper on offence. USF carries both as well as CIS4622.',
               '<strong>[[CIS4364]] Intrusion Detection</strong> and <strong>[[CIS4203]]</strong> digital forensics: deeper on defence and evidence.',
               '<strong>[[CIS4626]] Introduction to Offensive Computer Security</strong> (FSU).',
               '<strong>[[CIS2352]] Ethical Hacking</strong>: the state college course. It is lower division and cannot supply upper-division hours toward a Florida bachelor\'s degree.']) + '''
<p>State equivalency does not cross numbers. ⚠ Because the number means a first course at two universities and an advanced lab at the third, send a
syllabus and a list of labs when you transfer it.</p>
''' + ai('AI assistants can explain a packet capture or an error message and speed up small scripts. This course is about doing the work yourself, so use them to '
         'understand a step and not to skip it.'),
      'FGCU: COP 3003. USF: COP 2513 with a grade of B; majors only. Florida Polytechnic (Secure Systems Lab): CEN 4010, CIS 4362 and CNT 4409 in the state record. '
      '⚠ The gates differ because the courses do: a first practical course at FGCU and USF, an advanced lab at Florida Polytechnic. Review TCP/IP, ports, DNS and the '
      'Linux command line before starting, even though no networking course is required at FGCU or USF. ⚠ Test only lab systems or systems you have written '
      'permission to test: unauthorised access is a crime under Chapter 815, Florida Statutes.',
      'Three Florida public universities carry CIS4622, all at 3 credits. None publishes contact hours.')

# ---------------------------------------------------------------------------------------------------------------- CNT4524
L = [
    ('FSWSC', 'Florida SouthWestern State College', 'Mobile Security', 3, 'CNT 1000 and CNT 1512 (networking and wireless)'),
    ('SFC', 'Santa Fe College', 'Mobile Security', 3, 'CGS 1060 and CTS 1131 in the current listing; none in the state record'),
    ('SSCF', 'Seminole State College of Florida', 'Mobile Security', 3, 'CIS 3360; offered in fall and spring'),
]
guide('CNT4524', 'Mobile Security', L, '''<h2>Course Description</h2>
<p><strong>CNT4524 Mobile Security</strong> is an upper-division course in protecting phones, tablets and other portable devices, the data they hold and
the networks they use. It belongs to bachelor of applied science (BAS) study in information technology. <strong>Three Florida public colleges</strong>
carry it, all at <strong>3 credits</strong>: Florida SouthWestern, Santa Fe and Seminole State.</p>
<p>Seminole State describes the problem: as each generation of devices becomes <em>"smaller, higher in capacity and easier to transport, it is becoming
increasingly difficult to protect the data on these devices while still enabling their productive use in the workplace."</em></p>
<h3>Three emphases</h3>
''' + table([
    ('Seminole State', 'Managing devices in an organisation', 'Security policy, encryption, access controls and a plan for deployment'),
    ('Florida SouthWestern', 'Threats and testing', 'The mobile risk ecosystem, mobile malware, securing mobile services and web, reading a penetration test report'),
    ('Santa Fe', 'Security foundations applied to mobile', 'Cryptography, digital signatures, wireless standards such as IEEE 802.11i, firewalls, law, ethics and privacy'),
], head=('Institution', 'Centre of the course', 'What stands out')) + lo(
    ['Identify the main threats to mobile devices, apps and the services they use.',
     'Explain how encryption and access controls protect data on a device.',
     'Compare security measures and judge which suit a given organisation.',
     'Explain the risks of wireless and mobile networks.',
     'Develop mobile device policy and best practices.',
     'Explain the privacy and legal questions that mobile devices raise.'],
    ['Plan the deployment of mobile device security across an organisation (Seminole State).',
     'Analyse a mobile malware sample: its type, how it spreads and its effect (Florida SouthWestern).',
     'Read a penetration testing report and recommend fixes (Florida SouthWestern).',
     'Encrypt and decrypt messages, and explain digital signatures and non-repudiation (Santa Fe).',
     'Explain wireless security standards and firewall configuration (Santa Fe).'],
    ['The mobile threat landscape.', 'Device, operating system and app security.', 'Encryption and authentication.', 'Wireless network security.',
     'Mobile device management and policy.', 'Lost and stolen devices.', 'Privacy, law and ethics.'],
    ['Mobile malware analysis.', 'Mobile services and web security.', 'Employee-owned devices (BYOD).', 'Penetration test reports.', 'OSI security architecture (Santa Fe).', 'Intellectual property law (Santa Fe).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Seminole State requires Stephen Fried, <em>Mobile Device Security</em> (CRC Press, 2010). ⚠ It is good on policy, but phones have changed greatly since
2010, so pair it with the current sources below.</li>
<li>''' + a(N + 'sp/800/124/r2/final', 'NIST SP 800-124 Rev. 2') + ''', <em>Guidelines for Managing the Security of Mobile Devices in the Enterprise</em> (May
2023): the best free companion to this course.</li>
<li>''' + a(N + 'sp/1800/22/final', 'NIST SP 1800-22') + ''', <em>Mobile Device Security: Bring Your Own Device (BYOD)</em> (September 2023): a worked example for
employee-owned Android and Apple devices.</li>
<li>''' + a(N + 'sp/800/163/r1/final', 'NIST SP 800-163 Rev. 1') + ''', <em>Vetting the Security of Mobile Applications</em> (April 2019).</li>
<li>''' + a('https://mas.owasp.org/', 'OWASP Mobile Application Security') + ''': the free standard for app security and its testing guide. The ''' + a(
    'https://owasp.org/projects/mobile-top-10', 'OWASP Mobile Top 10') + ''' was last released in 2024.</li>
<li>From the makers: ''' + a('https://support.apple.com/guide/security/welcome/web', 'Apple Platform Security') + ''' and ''' + a(
    'https://source.android.com/docs/security', 'Android Security') + '''.</li>
<li>''' + a('https://attack.mitre.org/matrices/mobile/', 'MITRE ATT&amp;CK for Mobile') + ''': attacker tactics and techniques on Android and iOS.</li>
</ul>
<h2>Career Pathways</h2>
<p>Few job titles say "mobile security". The skills appear inside security, network and support roles, wherever an organisation issues phones or lets staff
use their own. Florida's hospitals, banks and field-service companies all do.</p>
<ul>
{{SEC}}{{ADMIN}}{{ENG}}</ul>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + rows(L) + ALL3 % 'None publishes a term total of contact hours.' + '''
<p>⚠ The gates are quite different: an upper-division security course at Seminole State ([[CIS3360]]), networking at Florida SouthWestern, and introductory
computing and hardware at Santa Fe. Santa Fe's version teaches security basics that Seminole State expects you to have already.</p>
<h3>Study habits for a fast-moving subject</h3>
<p>Check the date on everything. Advice about a version of Android or iOS that is three years old may be wrong now. Learn the ideas that last (hardware
trust, sandboxing, permissions, encryption, updates) and look up the current details.</p>
<h3>⚠ Other people's phones are off limits</h3>
{{LEGAL}}
<p>Installing monitoring software on a partner's or family member's phone without permission can also be stalking: ''' + a(
    'https://www.flsenate.gov/Laws/Statutes/2026/784.048', 'section 784.048, Florida Statutes') + ''' covers accessing another person's accounts or connected home
systems without permission. Analyse malware only in an isolated lab.</p>
<h3>Similar courses under other numbers</h3>
''' + bullets(['<strong>[[CIS4387]]</strong> Mobile and Wireless Security (USF) and <strong>[[CIS4387C]]</strong> Mobile Forensics (FAMU).',
               '<strong>[[CNT4182]]</strong> Mobile and IoT Cybersecurity Policies and Practices (FIU).',
               '<strong>[[CET2850]]</strong> Wireless and Mobile Security (Daytona State) and <strong>[[CNT2510]]</strong> (Hillsborough, Pasco-Hernando): lower division, with more on wireless '
               'networks. They cannot supply upper-division hours toward a Florida bachelor\'s degree.']) + '''
<p>State equivalency does not cross numbers. Send a syllabus when you transfer.</p>
<h2>AI Integration (Optional)</h2>
<p>AI assistants now run on phones themselves, which makes them part of the subject: what they can read, what leaves the device, and what an employer's
policy should say. As a study aid they are weakest exactly where this course is hardest, because their knowledge of operating system versions and settings
goes out of date. Check any setting against the maker's current documentation. Never upload a real device backup, message history or company policy to a
public tool, and follow your instructor's policy on AI-assisted work.</p>''',
      'Florida SouthWestern: CNT 1000 and CNT 1512. Seminole State: CIS 3360. Santa Fe: CGS 1060 and CTS 1131 in the current listing; none in the state record. All three '
      'carry it at 3 credits. ⚠ The gates differ because the starting points do: Seminole State expects an earlier security course, while Santa Fe teaches security '
      'basics inside this one. Know basic networking and wireless before starting. ⚠ Practise only on devices you own or are authorised to test. ⚠ CIS 4387 and CNT '
      '4182 cover similar ground under other numbers.',
      'Three Florida public colleges carry CNT4524, all at 3 credits. None publishes a term total of contact hours.')

# ---------------------------------------------------------------------------------------------------------------- CJE4694
L = [
    ('FIU', 'Florida International University', 'Cyber Crime', 3, 'none; offered fall, spring and summer'),
    ('PESC', 'Pensacola State College', 'Cybercrime', 3, 'none; offered fall, spring and summer'),
    ('UCF', 'University of Central Florida', 'Cybercrime and the Criminal Justice System', 3, 'CCJ 3024 or consent of the instructor, in the state record; offered occasionally'),
]
CO = 'https://www.law.cornell.edu/supremecourt/text/'
guide('CJE4694', 'Cyber Crime', L, '''<h2>Course Description</h2>
<p><strong>CJE4694 Cyber Crime</strong> is an upper-division criminal justice course on crime committed with or against computers: who commits it, who is
harmed, what the law says, and how police and prosecutors respond. It is a social science and law course, not a technical one, and needs no programming.
<strong>Three Florida public institutions</strong> carry it, all at <strong>3 credits</strong>: FIU, Pensacola State and UCF.</p>
<p>The scale is large. The FBI's Internet Crime Complaint Center (IC3) received 1,008,597 complaints in 2025, reporting $20.877 billion in losses. Florida
ranked third among the states, with 71,843 complaints and about $1.6 billion lost. These are only the crimes people reported.</p>
<h3>Three emphases</h3>
''' + table([
    ('FIU', 'Law and procedure', '<em>"the constitutional protections and procedural law that governs its detection and prosecution"</em>; hacking, fraud, cyberterrorism, evidence and privacy law'),
    ('UCF', 'Research and theory', 'Definitions and typologies, how cybercrime is measured, criminological theory, victimisation, and prevention by agencies and companies'),
    ('Pensacola State', 'Crime and forensics', '<em>"topics in cybercrime and computer forensics"</em>; hackers, victims and IT managers, theory, and tools for collecting data'),
], head=('Institution', 'Centre of the course', 'What stands out')) + lo(
    ['Define cybercrime and describe its main types.',
     'Explain what motivates offenders, using criminological theory.',
     'Describe who is victimised and what raises or lowers the risk.',
     'Explain how law enforcement and the private sector investigate, prosecute and prevent cybercrime.',
     'Identify major federal and Florida laws on computer crime.',
     'Explain why digital evidence needs careful handling.',
     'Discuss the balance between investigation and privacy.'],
    ['Explain constitutional limits on searching digital devices and records (FIU).',
     'Evaluate the sources and limits of cybercrime data (UCF).',
     'Critique peer-reviewed research on cybercrime (UCF).',
     'Apply situational crime prevention to a person or organisation (UCF).',
     'Describe tools for collecting data in cyberspace, and apply the research process (Pensacola State).',
     'Discuss cyberterrorism, cyberwarfare and protection of infrastructure (FIU, UCF).'],
    ['Definitions, types and history of cybercrime.', 'Hackers and other offenders.', 'Online fraud and identity theft.', 'Malware and intrusions.', 'Cyberstalking, harassment and exploitation.',
     'Computer crime law.', 'Investigation and digital evidence.', 'Prevention.'],
    ['Cyberterrorism and cyberwarfare.', 'Intellectual property crime.', 'Online extremism and hate.', 'Data sources and research methods.', 'International cooperation.', 'Digital forensics.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Texts in the state records: Taylor and others, <em>Digital Crime and Digital Terrorism</em> (FIU); Holt and Bossler, <em>Cybercrime in Progress</em>, 2016
(UCF); Kremling and Parker, <em>Cyberspace, Cybersecurity, and Cybercrime</em>, 2017 (Pensacola State). Confirm the edition with your instructor.</li>
<li>''' + a('https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf', 'FBI IC3 2025 Annual Report') + ''': complaints and losses by type of crime, age and state.</li>
<li>''' + a('https://www.justice.gov/criminal/criminal-ccips', 'Computer Crime and Intellectual Property Section') + ''' (U.S. Department of Justice): cases, policy
and reports.</li>
<li>''' + a('https://www.ojp.gov/pdffiles1/nij/219941.pdf', 'Electronic Crime Scene Investigation: A Guide for First Responders') + ''', 2nd edition (National
Institute of Justice, 2008). The devices have dated; the principles of handling evidence have not.</li>
<li>''' + a('https://bjs.ojp.gov/topics/crime/identity-theft', 'Identity Theft and Financial Fraud') + ''' (Bureau of Justice Statistics): survey data on victims,
including crimes never reported to police.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
{{DET}}{{INTEL}}{{DFA}}{{SEC}}{{CMP}}</ul>
<p>⚠ This course gives you the criminal justice side only. Digital forensics and security analyst jobs also ask for technical coursework, so pair it with
courses such as [[CJE3213]] or [[CIS4203]]. A sworn police job in Florida requires academy training and certification in addition to any degree.</p>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + rows(L) + ALL3 % 'None publishes a term total of contact hours.' + '''
<p>⚠ UCF lists the course as offered occasionally, so do not build a graduation plan around one particular term.</p>
<h3>Laws and cases worth knowing</h3>
''' + bullets([a('https://www.law.cornell.edu/uscode/text/18/1030', '18 U.S.C. § 1030') + ', the federal Computer Fraud and Abuse Act.',
               a('https://www.flsenate.gov/Laws/Statutes/2026/Chapter815/All', 'Chapter 815, Florida Statutes') + ', the Florida Computer Crimes Act.',
               a('https://www.flsenate.gov/Laws/Statutes/2026/817.568', 'Section 817.568') + ' (criminal use of personal identification information) and '
               + a('https://www.flsenate.gov/Laws/Statutes/2026/784.048', 'section 784.048') + ' (stalking, including cyberstalking).',
               a(CO + '13-132', '<em>Riley v. California</em>') + ' (2014): police generally need a warrant to search the phone of a person they arrest.',
               a(CO + '16-402', '<em>Carpenter v. United States</em>') + ' (2018): obtaining historical cell-site location records was a Fourth Amendment search.',
               a(CO + '19-783', '<em>Van Buren v. United States</em>') + ' (2021): what "exceeds authorized access" means under the federal act.']) + '''
<h3>Difficult subject matter</h3>
<p>Some units deal with stalking, sexual exploitation and hate. Students who have been victims may find them hard. You can ask your instructor in advance
what is covered and when, and campus counselling is there for you. To report an internet crime, use ''' + a('https://www.ic3.gov/', 'IC3') + ''' and your local police; in
an emergency call 911. The Department of Justice lists ''' + a(
    'https://www.justice.gov/criminal/criminal-ccips/reporting-computer-internet-related-or-intellectual-property-crime', 'where to report each kind of crime') + '''.</p>
<p>⚠ Research the subject through assigned sources. Do not contact offenders, buy illegal goods or visit exploitation material "for research": possessing
some of it is itself a crime.</p>
<h3>⚠ One subject, many numbers</h3>
''' + bullets(['<strong>[[CJE3694]]</strong> (UWF): the same title, one digit away.',
               '<strong>[[CJE4668]]</strong> Computer Crime (FAU, Miami Dade, State College of Florida), <strong>[[CCJ3075]]</strong> (St. Petersburg, USF), <strong>[[CCJ4075]]</strong> (FSU) and '
               '<strong>[[CCJ3085]]</strong> (FAMU).',
               '<strong>Related:</strong> [[CCJ3081]] Combating Cybercrime (St. Johns River State, USF) and [[CJE4696]] Criminal Justice System Responses to Cyber Crimes (Pensacola State).',
               '<strong>Lower division:</strong> [[CCJ2082]] (Daytona State), [[CJE1680]] (Hillsborough, Miami Dade, Tallahassee State) and [[CJE1686]] (Seminole State). These cannot supply '
               'upper-division hours toward a Florida bachelor\'s degree.']) + '''
<p>State equivalency does not cross numbers. Get any substitution in writing before you register.</p>
<h2>AI Integration (Optional)</h2>
<p>AI has become part of the subject. The IC3 report counts AI-related complaints separately, with about $893 million in reported losses in 2025, and cloned
voices and fabricated images raise new questions about evidence. As a writing aid AI needs care in this field: chatbots invent cases, statutes and
quotations. Open every case and statute yourself before you cite it. Do not enter details of real victims or investigations into a public tool, and follow
your instructor's policy on AI-assisted writing.</p>''',
      'FIU and Pensacola State: none. UCF: CCJ 3024 or consent of the instructor, in the state record. All three carry it at 3 credits. No programming or technical background '
      'is needed; upper-division reading and writing are. ⚠ UCF offers it only occasionally. ⚠ Some units cover stalking, exploitation and hate; ask the instructor '
      'about content in advance if that concerns you. ⚠ The same subject runs under other numbers (CJE 3694, CJE 4668, CCJ 3075, CCJ 4075), so check which one your '
      'degree names.',
      'Three Florida public institutions carry CJE4694, all at 3 credits. None publishes contact hours.')
