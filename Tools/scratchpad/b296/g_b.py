# -*- coding: utf-8 -*-
"""Batch 296: drafts for CTS2664, CTS2940, CTS4124, CTS0019, CTS0021.   python scratchpad/b296/g_b.py (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import (AI_SEC, ATTACK, CSF, CYSA, IR, NICE, O_ADMIN, O_DBA, O_MGR, O_SEC, O_SUPPORT, PSAV_SCHOOLS, SECPLUS, lo, off,  # noqa: E402
                    table, ul, write)

CONV = "Florida's convention of 15 contact hours per credit for a lecture course."

# ================================================================ CTS2664
H = '''<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Limited information.</strong> Two colleges carry CTS2664 — <em>Miami Dade College</em> and
<em>Palm Beach State College</em> — and neither published a description or syllabus that could be found. This guide sets out what the record
shows, quotes the one description that exists (from a college that has since stopped offering the course), and says what a course of this kind
commonly covers. Check the college's syllabus before relying on it.</div>
<p><strong>CTS2664</strong> carries the statewide title <em>CCNA Security</em>, after a Cisco certification of that name: securing routers and
switches and the network they make up. <strong>Miami Dade</strong> titles it <em>Cisco Certified Network Associate (CCNA) Security</em>
(4 credits); <strong>Palm Beach State</strong> titles it <em>Router and Switch Security</em> (3 credits).</p>
<p>Florida State College at Jacksonville taught it until recently (4 credits, 60 contact hours; now marked inactive there). Its description:
<em>"This hands-on course equips students with the knowledge and skills needed to prepare for entry-level security specialist careers.
Students will apply the skills required to develop a security infrastructure, recognize security threats and vulnerabilities, and prepare the
network devices to mitigate security threats."</em></p>
<p>The statewide title names a specific Cisco exam. Cisco's certification line-up changes; ask the college which certification, if any, the
section now prepares for.</p>
''' + lo([
    'Recognise threats and vulnerabilities to network infrastructure.',
    'Secure administrative access to routers and switches.',
    'Configure network devices to mitigate security threats.',
], [
    'Commonly covers: authentication, authorisation and accounting (AAA); access control lists; firewall and intrusion prevention features.',
    'Commonly covers: Layer 2 security (port security, VLAN attacks, DHCP snooping).',
    'Commonly covers: site-to-site and remote-access VPNs.',
    'Miami Dade (by its title): prepare for a Cisco certification.',
], [
    'Network security threats and vulnerabilities.',
    'Securing device management access.',
    'Device configuration to mitigate threats.',
], [
    'AAA and access control lists.',
    'Firewalls and intrusion prevention.',
    'Layer 2 (switch) security.',
    'VPNs and cryptography.',
    'Security policy.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>A lab of Cisco routers and switches, or Cisco Packet Tracer, for configuration exercises.</li>
''' + SECPLUS + CSF + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_ADMIN + O_SEC + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Network security under other Florida numbers: <a href="/courses/CTS2314">CTS2314</a> <em>Network Defense and Countermeasures</em> (five
colleges, including Palm Beach State's <em>Attack Prevention and Detection</em> and Miami Dade), <a href="/courses/CET2660">CET2660</a>, and
<a href="/courses/CTS1314">CTS1314</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Miami Dade College', 'Cisco Certified Network Associate (CCNA) Security', '<strong>4</strong>', 'not published'),
    ('Palm Beach State College', 'Router and Switch Security', '3', 'not published'),
]) + '''
<p>Miami Dade carries it at 4 credits, as it does its other networking courses (they include a weekly laboratory); Palm Beach State at 3. The
guide uses 3 credits and 45 contact hours, derived from ''' + CONV + ''' A student moving between the two will be a credit long or short.</p>
''' + AI_SEC
write('CTS2664', 'CCNA Security / Router and Switch Security', H, 3, 45,
      'Not published by either carrier (Miami Dade College, Palm Beach State College). Expect a networking course first (routing and switching, '
      'for example CTS1650 or equivalent). Miami Dade carries it at 4 credits, Palm Beach State at 3.',
      dict(summary='Two carriers: Miami Dade 4 credits, Palm Beach State 3; no description or hours published.', hours_source='derived',
           derived_contact_hours=45, derivation=CONV, offerings=[
               off('MDC', 'Miami Dade College', 'Cisco Certified Network Associate (CCNA) Security', 4, None, ''),
               off('PBSC', 'Palm Beach State College', 'Router and Switch Security', 3, None, '')]))

# ================================================================ CTS2940
H = '''<h2>Course Description</h2>
<div class="alert alert-warning"><strong>An experiential course.</strong> CTS2940 sits in the statewide category <em>Internships / Practicums /
Clinical Practice</em>: what you do in it depends on your placement or your project, not on a fixed syllabus. This guide explains how the
course works at the two colleges that carry it, not what a particular section will teach.</div>
<p>Two public colleges carry it, both at 3 credits, and they use it for <strong>two different kinds of course</strong>:</p>
<ul>
<li><strong>Gulf Coast State College — <em>Cybersecurity Capstone</em></strong> (spring; run as independent study). <em>"The capstone project is
designed to be inclusive of any possible expression of research and scholarly output in cybersecurity, ranging from the practical development
of systems and software related to cybersecurity to the theoretical analysis or interpretive contribution to a research topic."</em> The project
should show <em>"the student's summative expression of what the student has learned in the Cybersecurity AS (CYSE-AS) program"</em>, in a
significant project document. Prerequisites: CGS 1103, CTS 2315, CIS 2352 and CIS 2381, or the instructor's permission.</li>
<li><strong>St. Petersburg College — <em>Cybersecurity Internship</em></strong>. <em>"The purpose of this course is to allow students a 'real
world' experience with major-related, supervised, evaluated practical work experiences which may be paid or voluntary. Students are graded on the
basis of documented learning acquired through hands-on experiences in an actual work setting."</em> Students complete <strong>180
on-the-job hours</strong> plus written assignments, and need the programme's permission; the steps are on the programme's internship
checklist.</li>
</ul>
''' + lo([
    'Apply what the cybersecurity programme taught to real work or a substantial project.',
    'Document the work: logs, reports or a project document.',
    'Communicate the results to a supervisor or instructor.',
], [
    'Gulf Coast: design and complete a capstone project (systems, software or research) and write it up.',
    'St. Petersburg: complete 180 supervised hours at a work site and be evaluated on documented learning.',
    'Commonly: build a portfolio piece to show employers.',
], [
    'Project or placement planning and approval.',
    'Supervised work or independent project work.',
    'Documentation and reflection.',
    'Final report or presentation.',
], [
    'Professional conduct and confidentiality at a work site.',
    'Portfolio and résumé preparation.',
]) + '''
<h2>How the course works</h2>
<h3>Getting in</h3>
<p>Both colleges treat it as an end-of-programme course. At Gulf Coast, finish the listed prerequisites (or get the instructor's permission)
and agree a project with the instructor before the spring term. At St. Petersburg, get programme permission and follow the internship checklist;
the placement has to be arranged before the term, and it may be paid or unpaid.</p>
<h3>What is graded</h3>
<p>At Gulf Coast, the project and its document. At St. Petersburg, documented learning from the placement (180 hours) and the written
assignments.</p>
<h3>Confidentiality and authorisation</h3>
<p>Security work touches other people's systems and data. Follow the host's confidentiality rules, and test only what you have written
permission to test: unauthorised access is a crime under federal law and Chapter 815 of the Florida Statutes, whatever the purpose.</p>
<h2>Resources &amp; Tools</h2>
<ul>
''' + NICE + '''<li>The college's internship checklist or capstone guidelines, and its career services office.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SEC + O_SUPPORT + '''</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Gulf Coast State College', 'Cybersecurity Capstone', '3', 'not published; independent study'),
    ('St. Petersburg College', 'Cybersecurity Internship', '3', '180 on-the-job hours plus assignments'),
]) + '''
<p>Both carry it at 3 credits. The guide's 45 contact hours is the classroom equivalent of 3 credits by ''' + CONV + ''' St. Petersburg's
placement asks for 180 hours of work; Gulf Coast's project time is set with the instructor.</p>
<h3>Transfer</h3>
<p>A capstone or internship rarely transfers as a matching course; it usually counts as an elective, if at all. Take it at the college whose
programme you are finishing.</p>'''
write('CTS2940', 'Cybersecurity Capstone / Cybersecurity Internship', H, 3, 45,
      'Gulf Coast State College (capstone, spring): CGS 1103, CTS 2315, CIS 2352 and CIS 2381, or permission of the instructor. St. Petersburg '
      'College (internship): permission of the programme and a placement arranged in advance; 180 on-the-job hours plus written work.',
      dict(summary='Two carriers, both 3 credits: a capstone project at Gulf Coast, an internship at St. Petersburg.', hours_source='mixed',
           derived_contact_hours=45, derivation=CONV, offerings=[
               off('GCSC', 'Gulf Coast State College', 'Cybersecurity Capstone', 3, None, 'Spring; independent study; project document.'),
               off('SPC', 'St. Petersburg College', 'Cybersecurity Internship', 3, None, '180 on-the-job hours plus written assignments.')]))

# ================================================================ CTS4124
H = '''<h2>Course Description</h2>
<p><strong>CTS4124</strong> carries the statewide title <em>Incident Response</em>. It is an upper-division course in two state colleges'
bachelor's (B.A.S.) programmes, both at 3 credits: <strong>St. Petersburg College</strong> (<em>Threat Detection and Mitigation</em>;
Cybersecurity and Technology Development and Management B.A.S.) and <strong>Santa Fe College</strong> (<em>Incident Response</em>;
Information Systems Technology B.A.S.; state record from July 2026).</p>
<p>St. Petersburg's description: <em>"This course examines threats to computer networks, network vulnerabilities, techniques for strengthening
passive defenses, tools for establishing an active network defense, and policies for enhancing forensic analysis of crimes and attacks on
computer networks. Topics include private and public key cryptography, digital signatures, secret sharing, security protocols, formal methods
for analyzing network security, electronic mail security, firewalls, intrusion detection, internet privacy and public key infrastructure."</em>
It gives <em>"foundational coverage in preparing for CompTIA's CySA+"</em>, and the college warns that students will need additional
preparation to pass the exam.</p>
<p>Santa Fe uses the same list of topics and calls the course <em>"one of two courses to assist students in preparing for CompTIA's
CySA+."</em> Its prerequisites are CET 2661C, CET 2883C and CIS 2352.</p>
<p>Despite the statewide title, both descriptions read more as network threat detection and cryptography than as the incident-response
process itself; expect incident handling to be one part of the course rather than all of it.</p>
''' + lo([
    'Analyse threats to networks and network vulnerabilities.',
    'Apply passive and active defences: firewalls, intrusion detection, security protocols.',
    'Explain public and private key cryptography, digital signatures, secret sharing and public key infrastructure.',
    'Secure email and protect privacy on the internet.',
    'Support forensic analysis of attacks through policy and evidence handling.',
], [
    'Both: build toward the CompTIA CySA+ exam.',
    'Commonly covers: the incident-response life cycle (preparation, detection and analysis, containment, eradication, recovery, lessons '
    'learned) as NIST SP 800-61 describes it.',
    'St. Petersburg: formal methods for analysing network security.',
], [
    'Threats, vulnerabilities and attacks on networks.',
    'Cryptography, digital signatures and PKI.',
    'Security protocols and email security.',
    'Firewalls and intrusion detection.',
    'Internet privacy.',
    'Forensic readiness.',
], [
    'Incident-response planning and handling.',
    'Threat intelligence and adversary techniques (MITRE ATT&amp;CK).',
    'Formal analysis of security protocols.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + CYSA + IR + ATTACK + CSF + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SEC + NICE + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Carriers' own page: <a href="https://courses.spcollege.edu/description/CTS-4124/expopup">St. Petersburg College's description of CTS 4124</a>.</li>
<li>Santa Fe's prerequisites: <a href="/courses/CET2661C">CET2661C</a>. CySA+ under other Florida numbers: <a href="/courses/CIS2350">CIS2350</a>
and <a href="/courses/CTS2126C">CTS2126C</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('St. Petersburg College', 'Threat Detection and Mitigation', '3', 'not published; admission to the B.A.S.'),
    ('Santa Fe College', 'Incident Response', '3', '3 hours a week'),
]) + '''
<p>Both carry it at 3 credits; 45 contact hours is Santa Fe's 3 hours a week over a term. It is upper division (4000 level) and counts toward
the upper-division hours a bachelor's degree requires.</p>
''' + AI_SEC
write('CTS4124', 'Incident Response / Threat Detection and Mitigation', H, 3, 45,
      'St. Petersburg College: admission to the Cybersecurity or Technology Development and Management B.A.S. Santa Fe College: CET 2661C, '
      'CET 2883C and CIS 2352 (Information Systems Technology B.A.S.). Upper division; expect Security+-level knowledge.',
      dict(summary='Two carriers, both 3 credits, both B.A.S. programmes.', hours_source='mixed', derived_contact_hours=45,
           derivation='Santa Fe lists 3 hours a week; 15 a credit.', offerings=[
               off('SFC', 'Santa Fe College', 'Incident Response', 3, 45, 'Prerequisites CET 2661C, CET 2883C, CIS 2352.'),
               off('SPC', 'St. Petersburg College', 'Threat Detection and Mitigation', 3, None, 'B.A.S. admission.')]))


# ================================================================ PSAV pair
def psav_table(schools, extra=None):
    rows = [(n, '150 clock hours') for _, n in schools] + (extra or [])
    return table(rows, head=('College', 'Hours'))


STRUCT = '''<h3>Programme structure</h3>
<p>Applied Cybersecurity career certificate (programme 0511100302, CIP 11.1003): OCP A is <a href="/courses/CTS0018">CTS0018</a> Cybersecurity
Associate (600 hours); OCP B is <strong>one</strong> of five 150-hour specialist courses: CTS0019 Information Security Manager, CTS0021 Data Security
Specialist, <a href="/courses/CTS0060">CTS0060</a> Software Security Specialist, <a href="/courses/CTS0085">CTS0085</a> Web Security Specialist or
<a href="/courses/CTS0089">CTS0089</a> Information Security Administrator. 750 hours in all. The framework's standards for these courses were updated
for 2026-27.</p>
<h3>Credit toward a degree</h3>
<p>Clock hours are not college credit. Some state colleges award credit toward an A.S. for a completed career certificate or for industry
certifications; ask the receiving college what it accepts before you enrol.</p>'''
PRE = ("CTS0018 Cybersecurity Associate (600 hours, OCP A) first; this is one of the five OCP B choices of the Applied Cybersecurity career "
       "certificate. The programme runs 450 hours or more, so Rule 6A-10.040 F.A.C. basic-skills levels apply before completion.")

H = '''<h2>Course Description</h2>
<p><strong>CTS0019 Information Security Manager</strong> is a <strong>150-clock-hour</strong> postsecondary career course: one of the five
specialist courses (OCP B) a student chooses after <a href="/courses/CTS0018">CTS0018</a> Cybersecurity Associate to finish Florida's
<strong>Applied Cybersecurity</strong> career certificate. Thirteen technical colleges and Tallahassee State College carry it, all at 150 hours.</p>
<p>It is the <strong>management</strong> option: planning, policy and continuity rather than hands-on configuration. The state framework's nine
standards are the required outcomes below.</p>
''' + lo([
    'Plan cybersecurity risk mitigation.',
    'Establish a risk management framework.',
    'Create a corporate security policy.',
    'Address process risks.',
    'Address physical security risks.',
    'Plan for cybersecurity contingencies.',
    'Plan cybersecurity disaster recovery.',
    'Plan business continuity.',
    'Apply the essential elements of forensic analysis.',
], [
    'Commonly covers: map controls to the NIST Cybersecurity Framework.',
    'Commonly covers: prepare for a security-management or governance certification later in a career.',
], [
    'Risk assessment and mitigation planning.',
    'Risk management frameworks.',
    'Security policy.',
    'Process and physical security.',
    'Contingency, disaster recovery and business continuity planning.',
    'Forensic analysis basics.',
], [
    'Security governance and compliance.',
    'Incident response planning.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + CSF + IR + NICE + '''</ul>
<h2>Career Pathways</h2>
<ul>
<li>The framework ties the course to <strong>Computer Network Support Specialists</strong> (O*NET
<a href="https://www.onetonline.org/link/summary/15-1231.00">15-1231.00</a>): the entry job the certificate leads to.</li>
''' + O_SEC + O_MGR + '''</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + psav_table(PSAV_SCHOOLS, [('Tallahassee State College', '150 clock hours')]) + '''
<p>All fourteen carry it at 150 clock hours, the framework's figure. Clock-hour courses earn no college credit.</p>
''' + STRUCT + '''
<h2>AI Integration (Optional)</h2>
<p>AI tools draft policies and plans quickly, and they produce generic text that names controls an organisation does not have. Use them for a
first draft only, check every control against the organisation's real systems, never paste an employer's risk register or incident details into
a public AI tool, and follow your instructor's policy on AI-assisted work.</p>'''
offs = [off(c, n, 'Information Security Manager', 0, 150, '') for c, n in PSAV_SCHOOLS] + [
    off('TSC', 'Tallahassee State College', 'Information Security Manager', 0, 150, '')]
write('CTS0019', 'Information Security Manager (Applied Cybersecurity, OCP B)', H, 0, 150, PRE,
      dict(summary='Fourteen carriers, all 150 clock hours.', hours_source='published', offerings=offs))

H = '''<h2>Course Description</h2>
<p><strong>CTS0021 Data Security Specialist</strong> is a <strong>150-clock-hour</strong> postsecondary career course: one of the five
specialist courses (OCP B) a student chooses after <a href="/courses/CTS0018">CTS0018</a> Cybersecurity Associate to finish Florida's
<strong>Applied Cybersecurity</strong> career certificate. Thirteen technical colleges carry it, all at 150 hours.</p>
<p>It is the <strong>database</strong> option: how databases work, SQL, and how to secure them and recover them after an attack. The state
framework's six standards are the outcomes below.</p>
<p>⚠ The SCNS statewide title for this number is still <em>Information Security Administrator I (150 Hours)</em>. Every college and the framework
call it <em>Data Security Specialist</em>; <em>Information Security Administrator</em> is now <a href="/courses/CTS0089">CTS0089</a>, a different
OCP B choice. Do not mistake one for the other on a transcript.</p>
''' + lo([
    'Explain database design, structure and operation.',
    'Write fundamental Structured Query Language (SQL).',
    'Explain database security policies.',
    'Apply database access control: functions, methods and verification.',
    'Identify database vulnerabilities, attack vectors and countermeasures (for example SQL injection).',
    'Take pre- and post-intrusion actions that make database recovery possible.',
], [
    'Commonly covers: encryption of data at rest and in transit, auditing, and backups.',
], [
    'Relational database design and operation.',
    'SQL fundamentals.',
    'Database security policy.',
    'Access control and authentication.',
    'Vulnerabilities, attacks and countermeasures.',
    'Backup, recovery and intrusion response.',
], [
    'Encryption and auditing.',
    'Web application attacks that reach the database.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://owasp.org/www-project-top-ten/">OWASP Top 10</a> (2025 is current): the web application risks, including injection, that
most often reach a database.</li>
''' + CSF + '''<li>A database server (for example MySQL, PostgreSQL or SQL Server) in a virtual machine for practice.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + O_SUPPORT + O_DBA + O_SEC + '''</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + psav_table(PSAV_SCHOOLS) + '''
<p>All thirteen carry it at 150 clock hours, the framework's figure. Clock-hour courses earn no college credit.</p>
''' + STRUCT + '''
<h2>AI Integration (Optional)</h2>
<p>AI assistants write SQL quickly, and they also write queries that build strings from user input, the pattern behind SQL injection. Check
generated SQL for parameterised queries and least privilege, never paste real data or connection strings into a public AI tool, and follow
your instructor's policy on AI-assisted work.</p>'''
write('CTS0021', 'Data Security Specialist (Applied Cybersecurity, OCP B)', H, 0, 150, PRE,
      dict(summary='Thirteen technical colleges, all 150 clock hours.', hours_source='published',
           offerings=[off(c, n, 'Data Security Specialist', 0, 150, '') for c, n in PSAV_SCHOOLS]))
