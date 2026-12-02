# -*- coding: utf-8 -*-
"""Batch 271: ETS2676, ETS1633C, ETS1633, ETS1603, ETS2604L (robotics; scheduled request check).

    python scratchpad/b271_build.py      (run from Tools/)

Sources read 2026-12-02:
  SCNS flat file (b270_look.py): ETS2676 IRSC only, 3 cr, effective 2026-08-15. ETS1633C FSCJ only, 3 cr, effective
      2026-08-01. ETS1603 GCSC only, 3 cr. ETS2604L GCSC only, 2 cr. ETS1633: NO carrier. ETS1603C nine carriers
      (SJRSC 3, LSSC 2, FSCJ 3, MDC 4, VC 3, EFSC 3, PESC 3, TSC 3, HC 3).
  docs/All_StatewideInventory.xlsx (b271_inv.py): descriptions and outcomes for all five; ETS 1633 was Pasco-Hernando's
      "Industrial Applications Using PLC and Robotics" (prereq ETS 1542; nine objectives).
  Indian River current smartcatalog ETS 2676 (description, prereq ETS 2542 grade C, $20 lab fee, Fall 2026).
  FSCJ Coursedog (coursedog.py find fscj ETS1633C; b271_fscj.py): 60 contact hours, 4 lecture/lab hours, prereqs
      ETS 1542C and ETS 1603C, A.S. only, six outcomes, five-unit outline with hours, NC3 Festo certifications.
  Gulf Coast ETS catalogue page: ETS 1603 (fall, 3 cr, 3 lecture hours); ETS 2604 (1 cr) and ETS 2604L (2 cr, 4 lab).
  Pasco-Hernando smartcatalog: ETS 1633 404 in 2023-24, 2024-25, 2025-26 and 2026-27; ETS list 2025-26 = ETS 1511,
      1535, 1542; ETS 1535 Automated Process and Control (prereq ETS 1542).
  O*NET 17-3024.01 (median $73,900, 2025). OSHA robotics page. Sinclair EGR 2252. Not loaded: nc3.net (202, empty).
"""
import sys

sys.path.insert(0, 'scratchpad')
from b262_common import li, ul, a, c, write, off, table  # noqa: E402

IRSC = ('https://irsc.smartcatalogiq.com/en/current/catalog/courses/ets-engineering-technology/2000/ets-2676')
FSCJ = 'https://catalog.fscj.edu/courses/1222801'
GC_ETS = 'https://www.gulfcoast.edu/catalog/current/courses/ets/index.html'
PHSC_ETS = ('https://phsc.smartcatalogiq.com/en/2025-2026/catalog-and-student-handbook/courses/'
            'ets-engineering-technology-specialty/')
PHSC_1535 = PHSC_ETS + '1000/ets-1535'
ON_ROB = 'https://www.onetonline.org/link/summary/17-3024.01'
ON_IMM = 'https://www.onetonline.org/link/summary/49-9041.00'
BLS_IMM = ('https://www.bls.gov/ooh/installation-maintenance-and-repair/'
           'industrial-machinery-mechanics-and-maintenance-workers-and-millwrights.htm')
OSHA_ROB = 'https://www.osha.gov/robotics'
LOTO = 'https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147'
SINC = 'https://sinclair.edu/course/params/subject/EGR/courseNo/2252/'
MSSC = 'https://www.msscusa.org/certification/production-certification-cpt/'

ROB_CAREER = ('Robotics technicians (O*NET ' + a(ON_ROB, '17-3024.01') + '): build, install, test and maintain robotic '
              'equipment and automated production systems. O*NET reports the parent group&rsquo;s median, $73,900 '
              '(2025), for electro-mechanical and mechatronics technologists and technicians as a whole.')
IMM_CAREER = ('Industrial machinery mechanics and maintenance technicians (O*NET ' + a(ON_IMM, '49-9041') + '): the '
              'larger route in, since plant maintenance staff look after the robots on a line. ' + a(BLS_IMM, 'BLS') +
              ' gives a median of $64,100, growth of 14% for 2025&ndash;35, and a high school diploma as the entry '
              'education; robotics coursework is how a candidate stands out.')
FL_CAREER = ('Automation and controls technicians in Florida manufacturing, distribution and fulfilment centres, '
             'food and beverage packaging, and aerospace.')
SAFETY = (a(OSHA_ROB, 'OSHA Robotics') + ', which notes there are &ldquo;no specific OSHA standards for the robotics '
          'industry&rdquo; and points to the general industry rules, among them ' +
          a(LOTO, '29 CFR 1910.147 (lockout/tagout)') + '.')


def box(text, title='Limited information.'):
    return '<div class="alert alert-warning"><strong>%s</strong> %s</div>' % (title, text)


def ai(text):
    return '<h2>AI Integration (Optional)</h2><p>' + text + ' Follow your instructor&rsquo;s policy on AI use.</p>'


def one_table(inst, title, cr, note):
    return table(['Institution', 'Its title', 'Credits', 'Notes'], [[inst, title, str(cr), note]])


# ================================================================ ETS2676
html = (
    '<h2>Course Description</h2>'
    + box('Only <em>Indian River State College</em> offers ETS2676 in Florida&rsquo;s public colleges and universities. '
          'It is a new listing (effective August 2026), and the college publishes a two-sentence description and a '
          'list of course objectives. This guide sets out what the record shows; anything beyond it is marked as what '
          'such a course commonly covers. Check the college&rsquo;s syllabus before relying on it.') +
    '<p><strong>ETS2676 Introduction to Robotics</strong> is a 3-credit course at Indian River State College. Its '
    'catalogue entry (' + a(IRSC, 'Indian River, ETS 2676') + ') reads:</p>'
    '<blockquote>&ldquo;In this course, students learn the basic principles of industrial electronics, computers, '
    'automated equipment, sensors, servo systems, stepper motors, relays, and controllers. Students gain practical '
    'experience by programming multiple robotic inventory handling systems.&rdquo;</blockquote>'
    '<p>It requires ETS 2542 (programmable logic controllers) with a grade of C or higher and carries a $20 lab fee, '
    'so despite the bare number it includes hands-on work. The objectives the college filed with the state centre on '
    'small robotic platforms: DC motors and gearing, encoders, infrared and ultrasonic sensing, feedback control and '
    'writing and downloading control programs. That is a different starting point from Florida&rsquo;s most widely '
    'carried robotics course, ' + c('ETS1603C') + ' Fundamentals of Robotics (nine colleges), which starts from the '
    'industrial arm and its work cell.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>The objectives Indian River lists for the course:</p>'
    + li([
        'Identify the major parts of a robotic system.',
        'Outline serial communication and data collection.',
        'Illustrate the use of sensors in robotic applications.',
        'Detail the operation of DC motors, gearing and electronic control.',
        'Describe proportional, integral and derivative feedback control.',
        'Explain shaft encoding, infrared sensing and ultrasonic distance sensing.',
        'Write control programs for robotic applications, then download and test them on a robotic platform.',
        'Construct and manipulate a robotic platform.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>What an introductory robotics course of this kind commonly adds, depending on the equipment:</p>'
    + li([
        'Program pick-and-place and inventory-handling sequences (the description&rsquo;s &ldquo;robotic inventory '
        'handling systems&rdquo;).',
        'Coordinate a robot with a programmable logic controller through discrete I/O.',
        'Work safely around moving equipment and follow lockout/tagout.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>'
    + li(['Parts of a robotic system', 'Industrial electronics, relays and controllers', 'Sensors: encoders, '
          'infrared, ultrasonic', 'DC, servo and stepper motors; gearing', 'Feedback control (P, I, D)',
          'Serial communication and data collection', 'Programming, downloading and testing on a robotic platform']) +
    '<h3>Optional Topics</h3>'
    + li(['Inventory handling and pick-and-place', 'PLC and robot interfacing', 'Robot safety']) +
    '<h2>Resources &amp; Tools</h2>'
    + ul([
        'Indian River&rsquo;s filing names <em>Robots and Robotics: Principles, Systems, and Industrial '
        'Applications</em> by M. Miller (McGraw Hill, 1st edition).',
        'A programmable robotic platform and the controllers the college uses.',
        SAFETY,
    ]) +
    '<h2>Career Pathways</h2>'
    + ul([ROB_CAREER, IMM_CAREER, FL_CAREER]) +
    '<h2>Where to Learn More</h2>'
    + ul([
        a(IRSC, 'Indian River State College, ETS 2676') + ' (current catalogue entry).',
        'In Florida under other numbers: ' + c('ETS1603C') + ' Fundamentals of Robotics, the introductory course at nine '
        'colleges; ' + c('ETS1603') + ' (Gulf Coast&rsquo;s lecture form); ' + c('ETS2604') + ' Robotics Applications. '
        'The prerequisite is ' + c('ETS2542') + '.',
        'A similar course, not an equivalent for transfer: ' + a(SINC, 'Sinclair College EGR 2252, Teach Pendant Robot '
        'Programming') + ' (Ohio; motion, I/O and palletizing on Fanuc robots).',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>'
    '<p>One carrier. Indian River lists ETS 2676 at 3 credits and does not publish contact hours; 45 is the Florida '
    'convention for a 3-credit course without a C suffix.</p>'
    + one_table('Indian River State College', 'Introduction to Robotics', 3, 'Prerequisite ETS 2542 with a C or '
                'higher; $20 lab fee; listed for Fall 2026.') +
    '<h3>Transfer</h3>'
    '<p>Only Indian River uses the number, so another college will evaluate it by content rather than by number. Keep '
    'the syllabus. A programme that names ' + c('ETS1603C') + ' may or may not accept it in its place; ask before '
    'counting on it.</p>'
    + ai('An assistant can explain a PID loop or help debug a short control program. Test generated code on the '
         'platform at low speed, and check that its pin, port and library names match the hardware you actually '
         'have; that is where generated code most often goes wrong.')
)
write('ETS2676', {
    'title': 'Introduction to Robotics', 'html_content': html, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'ETS 2542 (programmable logic controllers) with a grade of C or higher (Indian River State '
                     'College, the only carrier).',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Indian River State College only, 3 credits.', 'hours_source': 'derived',
        'derived_contact_hours': 45, 'derivation': 'Florida convention: 45 hours for a 3-credit course.',
        'offerings': [off('IRSC', 'Indian River State College', 'Introduction to Robotics', 3,
                          'Prerequisite ETS 2542, grade C; $20 lab fee.')],
    },
})

# ================================================================ ETS1633C
UNITS = [
    ('Mathematics for robotics: spatial geometry, kinematics, basics of linear algebra', 5),
    ('Sensors: sensor types; magneto-resistive, inductive, capacitive and optical proximity switches; NC3 Festo '
     'Sensors certification', 13),
    ('Applied robotics: safety, components, operation, programming, work-cell interfacing; NC3 Festo Applied Robotics '
     'and Mechatronic certifications', 13),
    ('Robotic systems integration: introductory Python; Ethernet, Profibus and Bluetooth; integrating robots with '
     'sensors, PLCs and other robots', 3),
    ('Advanced applications: pick and place, palletizing, machine tending, adhesive application, packaging, '
     'assembly', 16),
]
html = (
    '<h2>Course Description</h2>'
    '<p><strong>ETS1633C Applied Robotics</strong> is a 3-credit integrated lecture and laboratory course at Florida '
    'State College at Jacksonville (FSCJ), the only public college that carries the number. FSCJ lists it at 60 '
    'contact hours (4 lecture/laboratory hours a week) in its Associate in Science programmes. The catalogue '
    'description (' + a(FSCJ, 'FSCJ, ETS1633C') + '):</p>'
    '<blockquote>&ldquo;This course explores industrial applications of robotic systems. Students will gain experience '
    'working with industry-standard robotic equipment. Students will integrate robots with peripheral devices such as '
    'sensors, PLCs, and other robots to create functional production systems. Students have the opportunity to earn '
    'multiple industry-recognized certificates.&rdquo;</blockquote>'
    '<p>It is the second robotics course at FSCJ: it requires ETS 1542C (programmable logic controllers) and ' +
    c('ETS1603C') + ' Robotics &ndash; Mechanics and Controls. Where the first course introduces the robot, this one '
    'puts it to work in a production cell. Because one college writes it, the content below follows FSCJ&rsquo;s own '
    'course outline.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>FSCJ&rsquo;s stated outcomes:</p>'
    + li([
        'Perform the basic calculations needed to position and move robots in 3D space.',
        'Operate an industry-standard robot in a safe and controlled manner.',
        'Select and implement appropriate sensors for robotic applications.',
        'Connect and operate a robotic system networked with peripheral devices.',
        'Connect and operate a robotic system made up of several robots.',
        'Program robotic devices for specialised applications.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    + li([
        'Earn the NC3 certifications FSCJ offers in the course (Festo Sensors, Applied Robotics, Mechatronics).',
        'Write short Python programs that exchange data with a robot or sensor.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>'
    '<p>FSCJ&rsquo;s outline, with its planned contact hours:</p>'
    + table(['Unit', 'Hours'], [[u, str(h)] for u, h in UNITS]) +
    '<h3>Optional Topics</h3>'
    + li(['Industrial networks beyond Ethernet and Profibus', 'Collaborative robots', 'Cycle-time and cell layout']) +
    '<h2>Resources &amp; Tools</h2>'
    + ul([
        'FSCJ lists the text materials as provided; its first robotics course uses Festo Industry 4.0 curriculum '
        'materials, and the certifications in this one are NC3&rsquo;s Festo credentials.',
        'Industrial robots, proximity and optical sensors, a PLC trainer and the network hardware to connect them.',
        SAFETY,
    ]) +
    '<h2>Career Pathways</h2>'
    + ul([ROB_CAREER, IMM_CAREER, FL_CAREER]) +
    '<h2>Where to Learn More</h2>'
    + ul([
        a(FSCJ, 'FSCJ catalogue, ETS1633C Applied Robotics') + '.',
        'In Florida under other numbers: ' + c('ETS1603C') + ' (the prerequisite, at nine colleges), ' + c('ETS2604') +
        ' and ' + c('ETS2604C') + ' Robotics Applications, and ' + c('ETS1542C') + ' (PLCs).',
        'A similar course, not an equivalent for transfer: ' + a(SINC, 'Sinclair College EGR 2252, Teach Pendant Robot '
        'Programming') + ' (Ohio; motion, I/O and palletizing).',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>'
    '<p>One carrier: FSCJ, 3 credits, 60 contact hours (published), effective August 2026 in the state&rsquo;s course '
    'file. It counts toward FSCJ&rsquo;s A.S. programmes and is listed as an A.S. elective.</p>'
    + one_table('Florida State College at Jacksonville', 'Applied Robotics', 3, '60 contact hours; prerequisites ETS '
                '1542C and ETS 1603C.') +
    '<h3>Transfer</h3>'
    '<p>No other Florida public college uses the number, so another college will evaluate it by content. The closest '
    'statewide equivalent in level and purpose is ' + c('ETS2604C') + ' Robotics Applications; keep the syllabus and '
    'any NC3 certificates, which are what an employer or another college can check.</p>'
    + ai('Robot and PLC makers now offer AI help with programs, and a general assistant can draft a Python script or '
         'explain a Profibus fault. In an integrated cell the risk multiplies: a generated routine knows nothing about '
         'the other robot, the conveyor or the person reaching in. Run new code at reduced speed with the safety '
         'system active, and confirm addresses and tags against the cell&rsquo;s own documentation.')
)
write('ETS1633C', {
    'title': 'Applied Robotics', 'html_content': html, 'credits': 3, 'contact_hours': 60,
    'prerequisites': 'ETS 1542C (programmable logic controllers) and ETS 1603C Robotics - Mechanics and Controls '
                     '(Florida State College at Jacksonville, the only carrier).',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Florida State College at Jacksonville only, 3 credits, 60 contact hours.',
        'hours_source': 'published', 'derived_contact_hours': None, 'derivation': None,
        'offerings': [off('FSCJ', 'Florida State College at Jacksonville', 'Applied Robotics', 3,
                          '4 lecture/laboratory hours a week.', 60)],
    },
})

# ================================================================ ETS1633
html = (
    '<h2>Course Description</h2>'
    + box('ETS1633 was Pasco-Hernando State College&rsquo;s course, and no Florida public college lists it now: it is '
          'not in the state&rsquo;s current course file, and Pasco-Hernando&rsquo;s catalogues from 2023&ndash;24 '
          'onward do not include it. This guide records what the course was and points to the courses that teach its '
          'subject today.', 'No longer offered.') +
    '<p><strong>ETS1633 Industrial Applications Using PLC and Robotics</strong> was a 3-credit course at Pasco-Hernando '
    'State College (PHSC), with ETS 1542 (introduction to programmable logic) as its prerequisite. The '
    'description PHSC filed with the state read:</p>'
    '<blockquote>&ldquo;This course explores and teaches the basics of process control and automated manufacturing '
    'processes. This course also examines the benefits realized using computer integrated manufacturing as applied to '
    'a production or assembly process.&rdquo;</blockquote>'
    '<p>The number is easily confused with ' + c('ETS1633C') + ' Applied Robotics, a different course at Florida State '
    'College at Jacksonville. The two share digits, not content.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>The objectives PHSC listed for the course:</p>'
    + li([
        'Understand and troubleshoot industrial automation systems.',
        'Understand programmable logic controllers and identify discrete and analog I/O.',
        'Identify PID loops in creating and modifying materials-handling processes.',
        'Identify automated three-state conveyor applications.',
        'Identify the physical, chemical and electronic principles involved.',
        'Examine the benefits of computer integrated manufacturing.',
        'Apply the principles of robotics to automated systems.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>'
    + li(['Industrial automation systems and troubleshooting', 'PLCs; discrete and analog I/O', 'PID process control',
          'Conveyor and materials-handling automation', 'Computer integrated manufacturing', 'Robots in automated '
          'systems']) +
    '<h2>Career Pathways</h2>'
    + ul([ROB_CAREER, IMM_CAREER]) +
    '<h2>Where to Learn More</h2>'
    + ul([
        'At Pasco-Hernando today: ' + a(PHSC_1535, 'ETS 1535 Automated Process and Control') + ' (3 credits, '
        'prerequisite ETS 1542) covers process control automation. PHSC&rsquo;s current ' +
        a(PHSC_ETS, 'ETS course list') + ' is ETS 1511, ETS 1535 and ETS 1542.',
        'Elsewhere in Florida: ' + c('ETS1535') + ' and ' + c('ETS1535C') + ' (automated process control), ' +
        c('ETS1603C') + ' Fundamentals of Robotics (nine colleges), ' + c('ETS2604') + ' Robotics Applications and ' +
        c('ETS1633C') + ' Applied Robotics (PLCs and robots integrated, FSCJ).',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>If ETS1633 is on your transcript</h3>'
    '<p>It was a 3-credit course; no contact-hour figure was published, and 45 is the Florida convention for a 3-credit '
    'course without a C suffix. A college evaluating it now will do so by content, so a syllabus or the description '
    'above is the thing to provide.</p>'
)
write('ETS1633', {
    'title': 'Industrial Applications Using PLC and Robotics', 'html_content': html, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'Was ETS 1542 (introduction to programmable logic) at Pasco-Hernando State College. No longer '
                     'offered; see ETS 1535 Automated Process and Control.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'No current carrier. Formerly Pasco-Hernando State College, 3 credits.', 'hours_source': 'derived',
        'derived_contact_hours': 45, 'derivation': 'Florida convention: 45 hours for a 3-credit course.',
        'offerings': [off('PHSC', 'Pasco-Hernando State College', 'Industrial Applications Using PLC and Robotics', 3,
                          'Former carrier; not in its catalogues from 2023-24 on or in the current state course file.')],
    },
})

# ================================================================ ETS1603
html = (
    '<h2>Course Description</h2>'
    '<p><strong>ETS1603 Introduction to Robotics</strong> is a 3-credit course at Gulf Coast State College, offered in '
    'the fall with 3 lecture hours a week. Gulf Coast is the only college that uses the bare number; nine others teach '
    'the subject as ' + c('ETS1603C') + ' Fundamentals of Robotics, the integrated lecture-and-laboratory form. '
    'Gulf Coast&rsquo;s description (' + a(GC_ETS, 'Gulf Coast ETS courses') + '):</p>'
    '<blockquote>&ldquo;This course introduces the student to robotics and defines the uses in the computer integrated '
    'manufacturing industry. Various topics cover robotic classifications, applications, socioeconomic impact, '
    'work-cell design, and the different software packages for programming different manufacturers robots, plus I/O '
    'and sensor interfacing with class projects centered on a CIM work-cell. This course provides experiences in '
    'programming an industrial robot for applications ranging from assembly applications involving the interfacing '
    'and control for clamping, parts feeding, index table control, conveyor integration, and fault detection. A host '
    'computer will be integrated into the factory lab for just in time and flexible manufacturing for students '
    'manufacturing a product. Students gain operating and troubleshooting experience, plus application engineering '
    'and systems integration experience on dedicated machinery and assembly robots.&rdquo;</blockquote>'
    '<p>That is close to word for word the description Florida State College at Jacksonville uses for its ETS1603C, so '
    'the subject is the same; the difference is packaging. Gulf Coast schedules the hours as lecture, though the '
    'description promises programming and work-cell projects in its factory lab.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    + li([
        'Classify robots and describe their applications in computer integrated manufacturing (CIM).',
        'Discuss the socioeconomic impact of robotics.',
        'Describe work-cell design and the software used to program different manufacturers&rsquo; robots.',
        'Interface a robot with I/O and sensors for clamping, parts feeding, index tables and conveyors.',
        'Program an industrial robot for assembly applications, including fault detection.',
        'Operate and troubleshoot robots and dedicated machinery in a manufacturing cell.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    + li(['Integrate a host computer for just-in-time and flexible manufacturing.', 'Use offline programming or '
          'simulation software.', 'Follow robot safety practice and lockout/tagout.']) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>'
    + li(['Robot classification and applications', 'Socioeconomic impact', 'CIM and work-cell design',
          'Robot programming software', 'I/O and sensor interfacing', 'Assembly applications: clamping, parts '
          'feeding, index tables, conveyors', 'Fault detection and troubleshooting']) +
    '<h3>Optional Topics</h3>'
    + li(['Host-computer integration, just-in-time and flexible manufacturing', 'Simulation', 'Robot safety']) +
    '<h2>Resources &amp; Tools</h2>'
    + ul(['An industrial robot and a CIM work cell (Gulf Coast&rsquo;s factory lab).', SAFETY]) +
    '<h2>Career Pathways</h2>'
    + ul([ROB_CAREER, IMM_CAREER, FL_CAREER]) +
    '<h2>Where to Learn More</h2>'
    + ul([
        a(GC_ETS, 'Gulf Coast State College, ETS courses') + ' (ETS 1603, and the follow-on ETS 2604 with its lab ETS '
        '2604L).',
        'In Florida under other numbers: ' + c('ETS1603C') + ' at nine colleges; ' + c('ETS2604') + ' and ' +
        c('ETS2604L') + ' at Gulf Coast.',
        'A similar course, not an equivalent for transfer: ' + a(SINC, 'Sinclair College EGR 2252') + ' (Ohio).',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>'
    + one_table('Gulf Coast State College', 'Introduction to Robotics', 3, '3 lecture hours a week; offered fall.') +
    '<p>45 contact hours follow from Gulf Coast&rsquo;s 3 weekly lecture hours over a 15-week term. The ETS1603C '
    'carriers run 3 credits at most colleges (60 hours at FSCJ), 2 at Lake-Sumter and 4 at Miami Dade.</p>'
    '<h3>ETS1603 and ETS1603C</h3>'
    '<p>Same subject, two packagings: Gulf Coast&rsquo;s lecture-numbered form and the integrated form elsewhere. '
    'Because the numbers differ, a programme that names ETS1603C will see a different identifier on a Gulf Coast '
    'transcript; a short note from the department, or the description above, settles it. At Gulf Coast the course '
    'leads to ' + c('ETS2604') + ' and its capstone lab ' + c('ETS2604L') + ', which lists ETS 1603 as its '
    'prerequisite.</p>'
    + ai('Simulation packages and robot makers now offer AI help for planning paths and writing programs. A generated '
         'program has never seen your cell, its fixtures or its people: run anything new at reduced speed with the '
         'safety system active.')
)
write('ETS1603', {
    'title': 'Introduction to Robotics', 'html_content': html, 'credits': 3, 'contact_hours': 45,
    'prerequisites': None,
    'version': '1.0',
    'offering_notes': {
        'summary': 'Gulf Coast State College only, 3 credits, 3 lecture hours a week; nine colleges carry ETS1603C.',
        'hours_source': 'derived', 'derived_contact_hours': 45,
        'derivation': '3 weekly lecture hours (published) x 15 weeks.',
        'offerings': [off('GCSC', 'Gulf Coast State College', 'Introduction to Robotics', 3,
                          '3 lecture hours a week; fall.')],
    },
})

# ================================================================ ETS2604L
html = (
    '<h2>Course Description</h2>'
    '<p><strong>ETS2604L Robotics Applications Lab (Capstone)</strong> is a 2-credit laboratory at Gulf Coast State '
    'College, with 4 lab hours a week. It is the hands-on half of Gulf Coast&rsquo;s ' + c('ETS2604') + ' Robotics '
    'Applications: the lecture is 1 credit, the lab 2, and the two are corequisites, so together they make the 3-credit '
    'course that other colleges teach as ETS2604 or ' + c('ETS2604C') + '. Gulf Coast is the only college with this '
    'number. Its description (' + a(GC_ETS, 'Gulf Coast ETS courses') + '):</p>'
    '<blockquote>&ldquo;Laboratory work designed to practice and reinforce basic principles of robotics technology '
    'learned in the corequisite course, ETS2604 including: classification, operation, maintenance, and troubleshooting '
    'in the robotics industry. Students use hands-on practices to become familiar with various sections of a robotic '
    'system.&rdquo;</blockquote>'
    '<p>Its prerequisite is ' + c('ETS1603') + ' Introduction to Robotics. Gulf Coast calls it a capstone: it is where '
    'the robotics sequence is put into practice on equipment.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    + li([
        'Identify the sections of a robot system on real equipment: manipulator, drives, controller, teach pendant, '
        'end-of-arm tooling and sensors.',
        'Operate a robot safely: jog it, respect the work envelope and guarding, and follow lockout/tagout.',
        'Carry out routine maintenance on a robot.',
        'Troubleshoot common faults.',
        'Relate robot classifications and applications from the lecture to the equipment in the lab.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    + li(['Write and edit simple point-to-point programs.', 'Use I/O to coordinate a robot with other equipment.',
          'Complete a capstone project on a robotic cell.']) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>'
    + li(['Robot system components', 'Safe operation', 'Maintenance', 'Troubleshooting', 'Classification and '
          'applications in practice']) +
    '<h3>Optional Topics</h3>'
    + li(['Programming and I/O', 'Capstone project']) +
    '<h2>Resources &amp; Tools</h2>'
    + ul(['Industrial robots and the CIM work cell in Gulf Coast&rsquo;s lab.', SAFETY]) +
    '<h2>Career Pathways</h2>'
    + ul([ROB_CAREER, IMM_CAREER]) +
    '<h2>Where to Learn More</h2>'
    + ul([
        a(GC_ETS, 'Gulf Coast State College, ETS courses') + ' (ETS 1603, ETS 2604 and ETS 2604L).',
        'The full guide to the course this lab completes: ' + c('ETS2604') + ' Robotics Applications (five colleges) '
        'and ' + c('ETS2604C') + ' (four).',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>'
    + one_table('Gulf Coast State College', 'Robotics Applications Lab (Capstone)', 2, '4 lab hours a week; '
                'corequisite ETS 2604 (1 credit); prerequisite ETS 1603.') +
    '<p>60 contact hours follow from 4 weekly lab hours over a 15-week term.</p>'
    '<h3>Register for both halves</h3>'
    '<p>ETS 2604 (1 credit) and ETS 2604L (2 credits) are corequisites at Gulf Coast. Together they equal the 3-credit '
    'ETS2604 or ETS2604C taught elsewhere, and transfer as that course: two packagings of one course, not a '
    'difference in content. Taken alone, the lab is 2 credits of a course a receiving college will expect to see '
    'complete.</p>'
    + ai('An assistant can explain a fault code or a maintenance step, but codes and procedures differ by controller '
         'and software version. Check against the manufacturer&rsquo;s manual for the robot in front of you.')
)
write('ETS2604L', {
    'title': 'Robotics Applications Lab (Capstone)', 'html_content': html, 'credits': 2, 'contact_hours': 60,
    'prerequisites': 'ETS 1603 Introduction to Robotics; corequisite ETS 2604 Robotics Applications (1 credit). Gulf '
                     'Coast State College, the only carrier. Register for both: together they equal the 3-credit '
                     'ETS2604.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Gulf Coast State College only, 2 credits, 4 lab hours a week; corequisite ETS 2604 (1 credit).',
        'hours_source': 'derived', 'derived_contact_hours': 60,
        'derivation': '4 weekly lab hours (published) x 15 weeks.',
        'offerings': [off('GCSC', 'Gulf Coast State College', 'Robotics Applications Lab (Capstone)', 2,
                          '4 lab hours a week; corequisite ETS 2604.')],
    },
})
