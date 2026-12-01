# -*- coding: utf-8 -*-
"""Batch 263: ETS1540 Industrial Applications Using PLCs and Robotics (CF, HC, NFC, SCF).

    python scratchpad/b263_ets.py      (run from Tools/)

Sources (read 2026-12-01):
  Flat file: ETS1540 CF, HC, NFC, SCFMS, all 3 cr; ETS1540C FSCJ 3, LSSC 2, PSC 3 (live guide, 60 h);
    ETS1542 CF, HC, NFC, PHSC, SFSC (live guide).
  NFC 2026-27 catalogue (scratchpad/b249/nfc_catalog.pdf, pypdf p.233): "ETS 1540. INDUSTRIAL APPLICATION OF PLCS AND
    ROBOTICS: 3 Credits, 3 Hours" + description; pp.137-138 A.S. Engineering Technology, Advanced Manufacturing
    specialization, ETS1540 one of the electives, ETS1542 required.
  Hillsborough 2026-27 catalogue (www.hcfl.edu/doc/2026-2027-hc-catalog, p.260): title and description; no 2026-27
    programme lists ETS1540 (A.S. uses ETS1542 and ETS2604 Robotics Applications).
  CF programme page www.cf.edu/explore/programs/business/engineering-technology/ (ETS 1540 before Fanuc Certified
    Robotic Training). catalog.cf.edu 403. FDOE A.S. Engineering Technology framework excerpt (standards 14-17).
  SCF: catalog.scf.edu 403; nothing read.
  Outside: ibiblio.org/kuphaldt/socratic/sinst/; allaboutcircuits.com PLC page; osha.gov/robotics; sinclair.edu IRPLC.
"""
import sys

sys.path.insert(0, 'scratchpad')
from b263_common import li, ul, table, a, c, write, off  # noqa: E402

CF = 'https://www.cf.edu/explore/programs/business/engineering-technology/'
HC = 'https://www.hcfl.edu/doc/2026-2027-hc-catalog'
HC_ET = 'https://www.hcfl.edu/node/182396'
KUP = 'https://www.ibiblio.org/kuphaldt/socratic/sinst/'
AAC = 'https://www.allaboutcircuits.com/textbook/digital/chpt-6/programmable-logic-controllers-plc/'
OSHA = 'https://www.osha.gov/robotics'
SINC = 'https://www.sinclair.edu/program/params/programCode/IRPLC-S-STC'

html = (
    '<h2>Course Description</h2>'
    '<p><strong>ETS1540 Industrial Applications Using PLCs and Robotics</strong> applies programmable logic '
    'controllers (PLCs) to automated production: conveyors, robotic lines, sensors and material handling. Four '
    'state colleges carry the number, all at 3 credits, and their entries differ:</p>' + ul([
        '<strong>North Florida College</strong> (<em>Industrial Application of PLCs and Robotics</em>, 3 credits, 3 '
        'hours): &ldquo;Industrial uses of PLCs are explored and covered during several presentations, labs, and '
        'research. Multi-function PLCs and their applications are studied in class and in real-world industrial '
        'sites. Supply chain/logistics and materials flow; high-tech manufacturing and processing uses for robotic '
        'lines, conveyors, switches; and PLCs in various settings are explored, including ladder logic, video feed, '
        'and IR control for product movement and identification. Industry representatives provide hands-on '
        'experiences within the local workforce where allowable, and computer simulations and labs provide '
        'instruction in PLC and robotic placement and use in industrial settings.&rdquo; It is one of the elective '
        'courses of the Advanced Manufacturing specialisation of North Florida&rsquo;s A.S. in Engineering '
        'Technology (2026&ndash;27 catalogue).',
        '<strong>Hillsborough College</strong> (<em>Industrial Applications Using Programmable Logic Controllers '
        'and Robotics</em>): &ldquo;Provides basic operational concepts common for the control of multi station '
        'industrial robotic systems. Topics include the role of programmable controllers, interface of analog and '
        'digital components in robotic systems and writing ladder diagram programs&rdquo; (' + a(HC, '2026&ndash;27 '
                                                                                                    'catalogue') +
        '). &#9888; None of Hillsborough&rsquo;s 2026&ndash;27 programmes lists it: its Engineering Technology A.S. '
        'uses ' + c('ETS1542') + ' and ETS 2604 <em>Robotics Applications</em>. Ask whether it is scheduled.',
        '<strong>College of Central Florida</strong> (<em>Industrial Applications using PLC&rsquo;s and '
        'Robotics</em>): part of the Advanced Manufacturing specialisation of its A.S. in Engineering Technology, '
        'and listed on its programme page before the Fanuc Certified Robotic Training credential (' + a(CF, 'CF '
        'Engineering Technology') + '). Its catalogue entry could not be read.',
        '<strong>State College of Florida, Manatee-Sarasota</strong>: carries the number in the statewide course '
        'file; its catalogue entry could not be read for this guide.',
    ]) +
    '<p>The same course is filed as ' + c('ETS1540C') + ' (combined lecture and lab) at FSCJ, Lake-Sumter and '
    'Pensacola State; that guide covers the hardware and lab work in more detail. Despite the bare number, '
    'ETS1540 is not lecture only: North Florida names labs, simulations and industry visits, and '
    'Hillsborough&rsquo;s description has students writing ladder programs. It usually follows ' + c('ETS1542') +
    ' Introduction to Programmable Logic Controllers.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Explain the role of a PLC in an automated industrial system and how it interfaces with sensors, '
        'actuators, conveyors and robots.',
        'Interface digital (discrete) and analog inputs and outputs to a PLC.',
        'Write, enter and test ladder-logic programs for industrial sequences, using timers, counters and '
        'interlocks.',
        'Describe the types and parts of industrial robots and how a PLC coordinates a multi-station robotic '
        'cell.',
        'Apply PLCs and robots to material flow: moving, identifying and sorting product.',
        'Work safely around automated machinery: lockout/tagout, guarding and robot safety zones.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Use vision (video feed) and infrared sensing to identify and track product (North Florida).',
        'Relate automation to supply-chain and logistics operations (North Florida).',
        'Simulate a PLC or robot program before running it on equipment.',
        'Build or modify a human-machine interface (HMI) screen.',
        'Teach and run a robot program on an industrial robot (prepares for Fanuc training at CF).',
        'Troubleshoot a faulted automated system.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'PLCs in industry: architecture and I/O', 'Discrete and analog interfacing', 'Ladder diagram programming',
        'Timers, counters and sequencing', 'Industrial robot types and components', 'Robotic cells and conveyors',
        'Automation safety']) +
    '<h3>Optional Topics</h3>' + li([
        'Machine vision and infrared identification', 'Supply chain, logistics and material flow',
        'Simulation software', 'Human-machine interfaces', 'Robot teach-pendant programming',
        'Troubleshooting automated systems', 'Industry site visits']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'PLC trainers and software from the college&rsquo;s lab: commonly Allen-Bradley (Rockwell Studio 5000 or '
        'RSLogix) or Siemens (TIA Portal).',
        'Industrial robots and simulation where the college has them (Fanuc robots and ROBOGUIDE at colleges that '
        'offer Fanuc training).',
        'Free references: ' + a(KUP, 'Kuphaldt, <em>Lessons In Industrial Instrumentation</em> and the Socratic '
                                     'Instrumentation worksheets') + ' (CC BY); ' +
        a(AAC, 'All About Circuits: Programmable Logic Controllers') + '.',
        'Safety: ' + a(OSHA, 'OSHA&rsquo;s robotics page') + ' (no robot-specific OSHA standard exists; general '
                                                               'machine-guarding and lockout rules apply).',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Industrial engineering technicians (SOC 17-3026), electro-mechanical and mechatronics technicians '
        '(17-3024), industrial machinery mechanics and maintenance technicians (49-9041), and electrical and '
        'electronics engineering technicians (17-3023).',
        'Robot operators and automation technicians in manufacturing, distribution and logistics centres.',
        'Florida employers include manufacturers in the Tampa Bay and Ocala areas, distribution and fulfilment '
        'centres along the I-4 and I-75 corridors, food and beverage processors, and aerospace manufacturers on '
        'the Space Coast.',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'The institutions&rsquo; own pages: ' + a(CF, 'College of Central Florida Engineering Technology') + '; ' +
        a(HC_ET, 'Hillsborough Engineering Technology') + '; ' + a(HC, 'Hillsborough 2026&ndash;27 catalogue') + '.',
        'The same subject in Florida under other numbers: ' + c('ETS1540C') + ' (the lab-integrated filing), ' +
        c('ETS1542') + ' (Introduction to PLCs, usually taken first).',
        'A similar programme outside Florida (a similar course, not an equivalent for transfer): ' +
        a(SINC, 'Sinclair College (Ohio) Industrial Robotics &amp; PLC Programming Technician certificate') +
        ', which builds in FANUC Handling Tool certification.',
        'Free open materials: ' + a(KUP, 'Socratic Instrumentation') + '; ' + a(AAC, 'All About Circuits, PLC '
                                                                                    'chapter') + '.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Contact hours'], [
        ['College of Central Florida', 'Industrial Applications using PLC&rsquo;s and Robotics', '3', 'not read'],
        ['Hillsborough College', 'Industrial Applications Using Programmable Logic Controllers and Robotics', '3',
         'not published'],
        ['North Florida College', 'Industrial Application of PLCs and Robotics', '3', '3 hours a week (45)'],
        ['State College of Florida, Manatee-Sarasota', 'Industrial Applications Using PLC&rsquo;s &amp; Robotics',
         '3', 'not read'],
    ]) +
    '<p>All four carry it at 3 credits. North Florida publishes 3 hours a week, which is 45 contact hours over a '
    'term; the guide uses that figure. The lab-integrated ETS1540C runs at 60.</p>'
    '<h3>Prerequisites</h3>'
    '<p>No carrier whose entry could be read prints a prerequisite. In practice it follows ' + c('ETS1542') +
    ' Introduction to PLCs, which North Florida requires in the same specialisation; ETS1540C at other colleges '
    'requires it or an electronics course. Ask before registering.</p>'
    '<h3>Credentials</h3>'
    '<p>The course supports industry credentials the A.S. in Engineering Technology is built around: the MSSC '
    'Certified Production Technician (which can count for 15 credits of the degree&rsquo;s core under the '
    'statewide articulation agreement, as North Florida notes) and, at CF, Fanuc robot training.</p>'
    '<h3>&#9888; The Advanced Manufacturing specialisation is changing</h3>'
    '<p>ETS1540 belongs to the Advanced Manufacturing specialisation of the Florida A.S. in Engineering '
    'Technology, whose standards include operating, troubleshooting and maintaining industrial automation, '
    'applying robotics, and building human-machine interfaces. The state has been revising the degree&rsquo;s '
    'specialisations; a student starting now should ask the college which track and courses its current '
    'catalogue uses.</p>'
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI assistants can draft ladder logic and structured text, explain an instruction, and suggest causes for a '
    'fault. They also produce programs that look right and are unsafe: missing interlocks, wrong stop logic, '
    'outputs that energise on power-up. PLC and robot programs move real machinery, so every AI-suggested change '
    'must be understood, simulated and tested with the machine safe. Vendors are adding AI assistants to their '
    'own programming software, and industry is adopting AI vision for inspection; the technician remains '
    'responsible for what runs.</p>')

write('ETS1540', {
    'title': 'Industrial Applications Using PLCs and Robotics',
    'html_content': html,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'None printed by North Florida or Hillsborough; CF and SCF entries not read. Usually taken after ETS 1542 '
        'Introduction to Programmable Logic Controllers. Check the college\'s catalogue.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Four state colleges, all 3 credits. North Florida publishes 3 hours a week.',
        'hours_source': 'mixed', 'derived_contact_hours': 45,
        'derivation': 'North Florida: 3 hours a week over a 15-week term.',
        'offerings': [
            off('CF', 'College of Central Florida', "Industrial Applications using PLC's and Robotics", 3,
                'Advanced Manufacturing specialisation; before Fanuc Certified Robotic Training. Entry not read.'),
            off('HC', 'Hillsborough College', 'Industrial Applications Using Programmable Logic Controllers and '
                                              'Robotics', 3, 'In the 2026-27 descriptions; no programme lists it.'),
            off('NFC', 'North Florida College', 'Industrial Application of PLCs and Robotics', 3,
                'Elective, A.S. Engineering Technology Advanced Manufacturing specialisation.', hours=45),
            off('SCFMS', 'State College of Florida, Manatee-Sarasota', "Industrial Applications Using PLC's & Robotics",
                3, 'Entry not read.'),
        ],
    },
})
