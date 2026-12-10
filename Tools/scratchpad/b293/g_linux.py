# -*- coding: utf-8 -*-
"""Batch 293 (Linux group): write drafts/CTS2321_guide.json and drafts/CTS2322_guide.json.
    python scratchpad/b293/g_linux.py   (from Tools/)"""
import json

LI = '<li class="list-group-item">%s</li>'


def lst(items):
    return '<ul class="list-group list-group-flush">\n' + '\n'.join(LI % i for i in items) + '\n</ul>'


def off(inst, name, title, cr, hrs=None, note=''):
    return dict(institution=inst, institution_name=name, title=title, credits=cr, contact_hours=hrs, note=note)


def table(rows):
    body = '\n'.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in rows)
    return ('<table class="table table-sm">\n<thead><tr><th>Institution</th><th>Its title</th><th>Credits</th>'
            '<th>Contact hours</th></tr></thead>\n<tbody>\n' + body + '\n</tbody></table>')


DSC_URL = 'https://daytonastate.smartcatalogiq.com/en/2026-2027/college-catalog/course-descriptions/cts-computer-science/2000/cts2321'
SPC_URL = 'https://courses.spcollege.edu/description/CTS-2321/expopup'
HC_URL = 'https://www.hcfl.edu/doc/2026-2027-hc-catalog'

# ---------------------------------------------------------------- CTS2321
CTS2321_HTML = '''
<h2>Course Description</h2>
<p><strong>CTS2321 Linux System Administration</strong> is a 3-credit lower-division course taught at eight Florida state colleges,
usually in an A.S. in Network Systems Technology, Computer Information Technology or Cybersecurity, or in a networking certificate.
Students install a Linux system and learn to run it from the command line: files and permissions, users and groups, the shell,
software, services, networking and security.</p>
<div class="alert alert-warning"><strong>One number, two starting points.</strong> At Santa Fe, Florida Gateway and Tallahassee State
CTS2321 is written for <em>new users</em> of Linux (Tallahassee State titles it <em>Introduction to Linux</em>). At Daytona State,
State College of Florida, Lake-Sumter, Florida SouthWestern and St. Petersburg it is a <em>server administration</em> course, and
Daytona State expects previous experience with hardware configuration, network services and network operating systems. Read your
college's description before assuming which one you are taking.</div>
<p>What the colleges say:</p>
<ul>
<li><strong>Daytona State</strong> (titled <em>Linux Fundamentals</em> in its 2026-27 catalogue): Linux server installation,
configuration, administration, networking services, security, system maintenance and troubleshooting. Offered fall and spring.</li>
<li><strong>St. Petersburg</strong>: configuring, managing, troubleshooting and maintaining Linux systems; the file system, commands,
utilities, text editing, user account administration, shell programming and text-processing utilities; it prepares students to sit
the <strong>CompTIA Linux+</strong> exam. Prerequisite CTS 2106.</li>
<li><strong>State College of Florida</strong>: planning a Linux implementation, installation, configuration, administration, system
maintenance, troubleshooting and system hardware, with open-source utilities used in network and security administration.</li>
<li><strong>Lake-Sumter</strong>: installing, configuring and troubleshooting client and server versions of Linux; file systems, users,
groups and policies, network protocols and services, print services, security and reliability, backup, software deployment and
network management, through lectures, demonstrations and labs.</li>
<li><strong>Florida SouthWestern</strong> (<em>Linux Internet Servers</em>): the network operating system and its tools, then Internet
services &mdash; DNS, web servers and virtual hosting, FTP, email, PPP and virtual machines.</li>
<li><strong>Santa Fe</strong> and <strong>Florida Gateway</strong> (<em>Linux Admin I</em>): for new users &mdash; Linux distributions,
command-line navigation, file permissions, the vi and emacs editors, Korn and Bash shell features, basic network use and the
graphical desktop. Florida Gateway's entry points students to the Linux Professional Institute's <em>Linux Essentials</em>
certificate.</li>
<li><strong>Tallahassee State</strong> (<em>Introduction to Linux</em>): installation, configuration and management of the operating
system, the shell and commands for administration, and Linux networking and security.</li>
</ul>
<h2>Learning Outcomes</h2>
<h3>Required Outcomes</h3>
''' + lst([
    'Install a Linux distribution and complete its initial configuration.',
    'Navigate the file system and manage files and directories from the command line.',
    'Set and interpret file permissions and ownership.',
    'Create and manage user and group accounts.',
    'Use the shell, a command-line text editor and common text-processing utilities.',
    'Install and update software and manage system services.',
    'Configure basic networking on a Linux system and use it on a network.',
    'Apply basic security and maintenance practices, and troubleshoot common system problems.',
]) + '''
<h3>Optional Outcomes</h3>
''' + lst([
    'Plan a Linux implementation for an organisation (State College of Florida).',
    'Install and configure Internet services such as DNS, a web server with virtual hosting, FTP and email (Florida SouthWestern).',
    'Write shell scripts to automate administrative tasks (St. Petersburg names shell programming).',
    'Perform backups and deploy software across systems (Lake-Sumter).',
    'Use the graphical desktop and its applications (Santa Fe, Florida Gateway).',
    'Prepare for CompTIA Linux+ (St. Petersburg) or LPI Linux Essentials (Florida Gateway).',
]) + '''
<h2>Major Topics</h2>
<h3>Required Topics</h3>
''' + lst([
    'Linux distributions and installation.',
    'The file system: navigation, structure and mounting.',
    'Permissions and ownership.',
    'Users, groups and account administration.',
    'The shell, commands and command-line text editors (vi).',
    'Software and service management.',
    'Basic Linux networking.',
    'Security, system maintenance and troubleshooting.',
]) + '''
<h3>Optional Topics</h3>
''' + lst([
    'Shell programming and text-processing utilities.',
    'Network services: DNS, web, FTP, email, print and file services.',
    'Virtual machines for practice systems.',
    'Backup and restore.',
    'Open-source tools for network and security administration.',
    'The graphical desktop environments.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>A Linux system to practise on &mdash; usually a virtual machine on the student's own computer or in the college lab, so that
mistakes made as the administrator cost nothing.</li>
<li><a href="https://linuxcommand.org/tlcl.php">William Shotts, <em>The Linux Command Line</em></a>: a free book (Creative Commons
licence, PDF) on the command line and shell scripting for new users.</li>
<li><a href="https://www.comptia.org/en-us/certifications/linux/">CompTIA Linux+</a> (exam XK0-006, launched July 2025): the
certification St. Petersburg names.</li>
<li><a href="https://www.lpi.org/our-certifications/linux-essentials-overview/">LPI Linux Essentials</a>: the entry certificate
Florida Gateway names.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
<li>Systems and network administration (O*NET <a href="https://www.onetonline.org/link/summary/15-1244.00">15-1244.00 Network and
Computer Systems Administrators</a>), the destination of the A.S. programmes that require this course.</li>
<li>Linux administration is also a foundation for cybersecurity, cloud and web-server work; several of the colleges place the course
in their cybersecurity and network security programmes.</li>
<li><a href="https://www.redhat.com/en/services/certification/rhcsa">Red Hat Certified System Administrator (RHCSA)</a>: the
performance-based certification for administering Red Hat Enterprise Linux, a common next step after a first administration course.</li>
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The colleges' own entries: <a href="''' + DSC_URL + '''">Daytona State's catalogue entry</a> and
<a href="''' + SPC_URL + '''">St. Petersburg's course description</a>.</li>
<li>The second course: <a href="/courses/CTS2322">CTS2322 Linux System Administration II</a> (Santa Fe follows CTS2321 with it).
The laboratory twin of this course, <a href="/courses/CTS2321C">CTS2321C</a>, is taught at Pensacola State (titled
<em>Linux+</em>) and Valencia.</li>
<li>Other Linux numbers in Florida: <a href="/courses/CTS2106">CTS2106</a> (St. Petersburg's prerequisite), <a href="/courses/CTS1106">CTS1106</a>,
<a href="/courses/CTS1111">CTS1111</a> and <a href="/courses/CTS1111C">CTS1111C</a> (Linux+), <a href="/courses/CTS2301C">CTS2301C</a>
(Hillsborough's first administration course), <a href="/courses/CTS2311">CTS2311</a> (Linux security, Daytona State and Hillsborough), and
the upper-division <a href="/courses/CTS3348">CTS3348</a> and <a href="/courses/CTS4348">CTS4348</a>.</li>
<li>The prerequisites the colleges name: <a href="/courses/CTS1134">CTS1134</a> (Santa Fe, Florida Gateway), <a href="/courses/CTS1133">CTS1133</a>
(Florida SouthWestern), <a href="/courses/CET1600">CET1600</a>, <a href="/courses/CTS2390">CTS2390</a> and <a href="/courses/CTS2143">CTS2143</a>
(State College of Florida), <a href="/courses/CGS1000">CGS1000</a> and <a href="/courses/CGS1060">CGS1060</a> (Tallahassee State).</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Daytona State College', 'Linux System Administration (state record); <em>Linux Fundamentals</em> in its catalogue', '4 in the state record; 3 in its 2025-26 and 2026-27 catalogues', 'not published'),
    ('Florida Gateway College', 'Linux Admin I', '3', '3 a week'),
    ('Florida SouthWestern State College', 'Linux Internet Servers', '3', 'not published'),
    ('Lake-Sumter State College', 'Linux System Administration', '3', '3 a week'),
    ('State College of Florida, Manatee-Sarasota', 'Linux System Administration', '3', '3 a week'),
    ('Santa Fe College', 'Linux Administration', '3', '3 a week'),
    ('St. Petersburg College', 'Linux System Administration', '3', 'not published'),
    ('Tallahassee State College', 'Introduction to Linux', '3', '3 a week'),
]) + '''
<p>Seven public carriers give 3 credits. <strong>Daytona State</strong> is recorded at 4 credits in the statewide course file, but its
2025-26 and 2026-27 catalogues list the course at 3; check the credit on your Daytona State transcript or schedule. Where weekly hours
are published they are 3, so the guide's 45 contact hours are 3 hours a week over a 15-week term. CBT Technology Institute, a private
institution, also carries CTS2321 (4 credits, <em>Implementing the Linux Operating System</em>).</p>
<h3>Transfer</h3>
<p>The course is shared by number across the eight colleges, so it transfers between them as CTS2321. Because the colleges teach it at
two levels, a student who took the new-user version and moves to a programme where CTS2321 is a server course may find the next
course assumes more; ask the department. The course is mostly taken for A.S. and certificate programmes. At university level the
subject is the upper-division <a href="/courses/CTS4348">CTS4348</a> (FIU, USF, UWF) or Daytona State's <a href="/courses/CTS3348">CTS3348</a>
in its bachelor's programme; Daytona State's <a href="/courses/CIS4360">CIS4360</a> <em>Applied Cybersecurity</em> accepts CTS2321 or
CTS3348 as part of its prerequisite.</p>
<h2>AI Integration (Optional)</h2>
<p>AI assistants are good at explaining a command, a man page or an error message, and at drafting a shell script. They also
confidently produce commands for the wrong distribution or with destructive options. Read every command before running it, run
unfamiliar ones on a practice virtual machine rather than a real server, and never paste passwords, keys or private configuration
into an AI tool. Follow your instructor's policy on AI-assisted work.</p>
'''

# ---------------------------------------------------------------- CTS2322
CTS2322_HTML = '''
<h2>Course Description</h2>
<p><strong>CTS2322 Linux System Administration II</strong> is a 3-credit lower-division course and the second Linux
administration course at the two public colleges that carry it, Hillsborough and Santa Fe. Students who already run a Linux system
learn to install, configure and maintain the services a Linux server provides to a network.</p>
<div class="alert alert-warning"><strong>Two public carriers, two routes in.</strong> At <em>Santa Fe</em> CTS2322 follows
<a href="/courses/CTS2321">CTS2321</a>. At <em>Hillsborough</em> it follows <a href="/courses/CTS2301C">CTS2301C</a> Linux
Administration I, not CTS2321. Both colleges publish only a short description; check the syllabus.</div>
<p>What the colleges say:</p>
<ul>
<li><strong>Hillsborough</strong> (<em>Linux Administration II</em>, 2026-27 catalogue): a continuation of CTS 2301C focused on Linux
administration &mdash; software development tools, software licensing and open-source issues, managing documentation and creating man
pages, configuring network services including email, web and DNS, building and configuring custom kernels and kernel modules, patching
and updating the kernel and applications, system and service monitoring and logging, and basic system security, with hands-on
installation, configuration and use of Linux. Prerequisite CTS 2301C.</li>
<li><strong>Santa Fe</strong> (<em>Linux Administration 2</em>): installing, troubleshooting and maintaining DNS, DHCP, FTP, HTTP,
POP3, SMTP, MySQL and PHP server software. Prerequisite CTS 2321; 3 hours a week.</li>
</ul>
<h2>Learning Outcomes</h2>
<h3>Required Outcomes</h3>
''' + lst([
    'Install, configure and troubleshoot network services on a Linux server: DNS, web (HTTP) and email.',
    'Maintain a Linux server: apply updates and patches to the system and its applications.',
    'Monitor services and review system logs to diagnose problems.',
    'Apply basic security to a Linux server and the services it runs.',
]) + '''
<h3>Optional Outcomes</h3>
''' + lst([
    'Configure DHCP and FTP services (Santa Fe).',
    'Install and maintain a database server (MySQL) and a PHP web application stack (Santa Fe).',
    'Build and configure a custom kernel and kernel modules (Hillsborough).',
    'Use software development tools, write documentation and create man pages (Hillsborough).',
    'Explain software licensing and open-source issues (Hillsborough).',
]) + '''
<h2>Major Topics</h2>
<h3>Required Topics</h3>
''' + lst([
    'Network services: DNS, web and email (SMTP, POP3).',
    'Patching and updating the system and applications.',
    'System and service monitoring and logging.',
    'Basic server security.',
]) + '''
<h3>Optional Topics</h3>
''' + lst([
    'DHCP and FTP.',
    'MySQL and PHP (the LAMP stack).',
    'The kernel: custom builds, modules and kernel updates.',
    'Development tools, documentation and man pages.',
    'Software licensing and open source.',
]) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>One or more Linux virtual machines on an isolated network, so that services such as DNS and DHCP can be run without disturbing a
real network.</li>
<li><a href="https://linuxcommand.org/tlcl.php">William Shotts, <em>The Linux Command Line</em></a>: a free book (Creative Commons
licence, PDF) for the shell and scripting the course assumes.</li>
<li><a href="https://www.redhat.com/en/services/certification/rhcsa">Red Hat Certified System Administrator (RHCSA)</a> and
<a href="https://www.comptia.org/en-us/certifications/linux/">CompTIA Linux+</a>: certifications that cover Linux administration.
Neither college names a certification for this course.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
<li>Systems and network administration (O*NET <a href="https://www.onetonline.org/link/summary/15-1244.00">15-1244.00 Network and
Computer Systems Administrators</a>). Hillsborough's 2026-27 programme plans include it, among them the Network Server Administration
certificate, whose coursework applies to the Network Systems Technology A.S.; Santa Fe in its Computer Information Technology and Network Systems Technology A.S.
degrees and its Network Server Administration certificate.</li>
<li>Web hosting and server roles that run DNS, mail and web services on Linux.</li>
</ul>
<h2>Where to Learn More</h2>
<ul>
<li><a href="''' + HC_URL + '''">Hillsborough College 2026-27 catalogue</a> (PDF; the CTS 2301C, CTS 2322 and CTS 2333 descriptions
are on pp. 236-237).</li>
<li>The first course at each college: <a href="/courses/CTS2321">CTS2321</a> (Santa Fe) and <a href="/courses/CTS2301C">CTS2301C</a>
(Hillsborough). Hillsborough continues with <a href="/courses/CTS2333">CTS2333</a> Linux Networking (Samba, DNS, email, DHCP, FTP,
LDAP, NTP), which requires CTS2322.</li>
<li>Valencia's two-credit <a href="/courses/CTS2322C">CTS2322C</a> <em>Red Hat Enterprise Linux</em> carries the same statewide subject
with a laboratory; <a href="/courses/CTS2311">CTS2311</a> covers Linux security; the upper-division <a href="/courses/CTS4348">CTS4348</a>
is the university course on Linux and Unix administration.</li>
</ul>
<h2>Special Information</h2>
<h3>Offering Notes</h3>
''' + table([
    ('Hillsborough College', 'Linux Administration II', '3', 'not published'),
    ('Santa Fe College', 'Linux Administration 2', '3', '3 a week'),
]) + '''
<p>Both public carriers give 3 credits; Santa Fe publishes 3 hours a week, so the guide's 45 contact hours are 3 hours a week over a
15-week term. Atlantis University (private) also carries CTS2322 as <em>Advanced Linux</em> (3 credits).</p>
<h3>Transfer</h3>
<p>CTS2322 transfers between Hillsborough and Santa Fe by number, but the first course differs (CTS2301C at Hillsborough, CTS2321 at
Santa Fe), so a student moving between them should check which first course the receiving college will accept. The course is taken
mainly in A.S. and certificate programmes.</p>
<h2>AI Integration (Optional)</h2>
<p>AI assistants can explain a service's configuration file or a log message and suggest a fix, but their suggestions for DNS, mail
and web servers often mix versions and distributions, and a wrong mail or DNS setting can expose a server to the internet. Test changes
on a practice machine, keep a copy of each working configuration, and never paste keys, passwords or real host details into an AI
tool. Follow your instructor's policy on AI-assisted work.</p>
'''

CONV = '3 published weekly hours over a 15-week term (Florida\'s 15 contact hours a credit for a lecture course).'
G = {
    'CTS2321': dict(
        title='Linux System Administration',
        html=CTS2321_HTML, credits=3, contact_hours=45,
        prerequisites=('Varies by college: Santa Fe and Florida Gateway CTS 1134; Florida SouthWestern CTS 1133; State College of '
                       'Florida lists CET 1600, CTS 2390 and CTS 2143; Tallahassee State CGS 1000 and CGS 1060; St. Petersburg CTS 2106; '
                       'Daytona State requires previous experience with computer hardware configuration, network services and network '
                       'operating systems. Lake-Sumter: none found. Taught as a new-user course at Santa Fe, Florida Gateway and '
                       'Tallahassee State and as a server administration course elsewhere.'),
        notes=dict(
            summary='Eight public carriers, all 3 credits except Daytona State, recorded at 4 in the state file but 3 in its 2025-26 and '
                    '2026-27 catalogues. Florida Gateway, Lake-Sumter, State College of Florida, Santa Fe and Tallahassee State publish '
                    '3 hours a week. CBT Technology Institute (private) also carries it at 4.',
            hours_source='derived', derived_contact_hours=45, derivation=CONV,
            offerings=[
                off('DSC', 'Daytona State College', 'Linux System Administration', 4, None,
                    'State record 4 credits; catalogue (2025-26, 2026-27) titles it Linux Fundamentals at 3 credits; fall and spring.'),
                off('FGC', 'Florida Gateway College', 'Linux Admin I', 3, None, '3 hours a week; prerequisite CTS 1134; refers to LPI Linux Essentials.'),
                off('FSWSC', 'Florida SouthWestern State College', 'Linux Internet Servers', 3, None, 'Internet services; prerequisite CTS 1133.'),
                off('LSSC', 'Lake-Sumter State College', 'Linux System Administration', 3, None, '3 hours a week; client and server.'),
                off('SCFMS', 'State College of Florida, Manatee-Sarasota', 'Linux System Administration', 3, None,
                    '3 hours a week; prerequisites listed CET 1600, CTS 2390, CTS 2143.'),
                off('SFC', 'Santa Fe College', 'Linux Administration', 3, None, '3 hours a week; new users; prerequisite CTS 1134; followed by CTS 2322.'),
                off('SPC', 'St. Petersburg College', 'Linux System Administration', 3, None, 'Prepares for CompTIA Linux+; prerequisite CTS 2106.'),
                off('TSC', 'Tallahassee State College', 'Introduction to Linux', 3, None, '3 contact hours; prerequisites CGS 1000, CGS 1060.'),
            ])),
    'CTS2322': dict(
        title='Linux System Administration II',
        html=CTS2322_HTML, credits=3, contact_hours=45,
        prerequisites=('Hillsborough: CTS 2301C (Linux Administration I). '
                       'Santa Fe: CTS 2321. The second Linux administration course at both colleges.'),
        notes=dict(
            summary='Two public carriers, Hillsborough and Santa Fe, both 3 credits; Santa Fe publishes 3 hours a week. Atlantis '
                    'University (private) also carries it at 3.',
            hours_source='derived', derived_contact_hours=45, derivation=CONV,
            offerings=[
                off('HC', 'Hillsborough College', 'Linux Administration II', 3, None, 'Follows CTS 2301C; required for CTS 2333 Linux Networking.'),
                off('SFC', 'Santa Fe College', 'Linux Administration 2', 3, None, '3 hours a week; follows CTS 2321; network and LAMP services.'),
            ])),
}

for cid, g in G.items():
    d = {'title': g['title'], 'html_content': g['html'].strip(), 'credits': g['credits'], 'contact_hours': g['contact_hours'],
         'prerequisites': g['prerequisites'], 'version': '1.0', 'offering_notes': g['notes']}
    json.dump(d, open('drafts/%s_guide.json' % cid, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(cid, len(d['html_content']), len(d['prerequisites']))
