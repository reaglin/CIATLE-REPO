# -*- coding: utf-8 -*-
"""Batch 260: requested guides, part 2 (OCE2001L, ETM3311C, ETS1535, ETS1520, ETI2151C, ETI1151).

    python scratchpad/b260_build2.py     (run from Tools/; re-runs part 1 first through the import)

Sources (read 2026-11-30):
  spcollege.edu/documents/2024-2025-college-catalog.pdf (b260_dl.py + b260_pdf.py)   SPC OCE 2001L, OCE 2001 core
  Coursedog caches (b259_cache.py)        FSCJ OCE2001, OCE2001L, ETS1520C, ETS1535C; FAU OCE2001
  phsc.smartcatalogiq.com/.../ets-1535                                               PHSC ETS 1535
  nfc.edu College Catalog 2026-2027 PDF (scratchpad/b249/nfc_catalog.pdf)            NFC ETS paragraphs
  hcfl.edu/node/182396                    Hillsborough Engineering Technology A.S. (ETS 1535 listed; no ETI 2151C)
  cf.edu/explore/programs/business/engineering-technology/                           CF: ETI 1151 for MSSC CPT
  seminolestate.edu/catalog/courses/ets1535c                                        Seminole State ETS 1535C
  floridacourserepo.com ETM2310C guide    FAMU's fluid mechanics sequence (earlier batch)
  SCNS flat file (b260_offer.py, b260_title.py)
"""
import sys

sys.path.insert(0, 'scratchpad')
from b260_build import (INSTR_AI, ISA_CCST, ASQ_CCT, NIST_METRO, NIST_OWM, OCW_FLUIDS, OCW_CONTROL, SSC, a, c,  # noqa
                        li, off, table, ul, write)

SPC_PDF = 'https://www.spcollege.edu/documents/2024-2025-college-catalog.pdf'
LIBRE_OCE = 'https://geo.libretexts.org/Bookshelves/Oceanography/Introduction_to_Oceanography_(Webb)'
NOAA_EDU = 'https://oceanservice.noaa.gov/education/'
PHSC_1535 = ('https://phsc.smartcatalogiq.com/en/2024-2025/catalog-and-student-handbook/courses/'
             'ets-engineering-technology-specialty/1000/ets-1535')
HC_AS = 'https://www.hcfl.edu/node/182396'
CF_ET = 'https://www.cf.edu/explore/programs/business/engineering-technology/'
NFC_PDF = 'https://www.nfc.edu/admissions/catalog-and-schedule/College%20Catalog%202026-2027.pdf'

# ---------------------------------------------------------------------------------------------------- OCE2001L
oce = (
    '<h2>Course Description</h2>'
    '<p><strong>OCE2001L Oceanography Laboratory</strong> is the 1-credit laboratory that goes with the '
    'introductory oceanography lecture ' + c('OCE2001') + '. Two Florida public colleges carry it: Florida State '
    'College at Jacksonville and St. Petersburg College, both at 1 credit.</p>'
    '<ul><li><strong>St. Petersburg College</strong>: <em>&ldquo;This laboratory course introduces the student to '
    'basic principles of physical, geological, chemical, and biological oceanography. Topics will include the '
    'analysis of ocean basin features, properties of seawater, the physical properties driving ocean currents, '
    'identification of marine organisms, and other related items. This laboratory will include field '
    'trips.&rdquo;</em> Prerequisite: OCE 2001 with a minimum grade of C (' + a(SPC_PDF, '2024&ndash;25 catalogue') +
    ').</li>'
    '<li><strong>Florida State College at Jacksonville</strong>: <em>&ldquo;This is a laboratory course intended to '
    'supplement Survey of Oceanography and includes field trips for application of oceanographic '
    'techniques.&rdquo;</em> No prerequisite or corequisite listed; 45 contact hours.</li></ul>'
    '<p>Both include field trips, and both pair the laboratory with the lecture: SPC requires the lecture first '
    '(with a C or better), and FSCJ describes the lab as a supplement to its lecture, which it titles <em>Survey of '
    'Oceanography</em>.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Read bathymetric maps and profiles and identify ocean-basin features (continental margins, ridges, '
        'trenches, abyssal plains).',
        'Measure and interpret the properties of seawater: temperature, salinity and density, and how they '
        'stratify the ocean.',
        'Explain from measurements and models the physical properties that drive ocean currents.',
        'Identify representative marine organisms.',
        'Collect, record and analyse data in the laboratory and in the field, and report results in writing.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Use field techniques on a coastal trip (water sampling, beach profiling, plankton tows), where the college '
        'runs one.',
        'Interpret tide and wave records.',
        'Analyse sediment samples.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Ocean basins and seafloor features',
        'Properties of seawater',
        'Physical drivers of ocean currents',
        'Identification of marine organisms',
        'Field trips applying oceanographic techniques',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'Tides and waves',
        'Marine sediments',
        'Coastal processes along Florida&rsquo;s shores',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'A laboratory manual chosen by the college; the lecture textbook.',
        'Free open text: ' + a(LIBRE_OCE, '<em>Introduction to Oceanography</em> (Webb), LibreTexts') + '.',
        'NOAA&rsquo;s ' + a(NOAA_EDU, 'National Ocean Service education pages') + ' (tides, currents, corals, '
        'estuaries, sea-floor mapping).',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Contact hours', 'Prerequisite'], [
        ['Florida State College at Jacksonville', 'Oceanography Laboratory', '1', '45 (published)', 'None listed'],
        ['St. Petersburg College', 'Oceanography Laboratory', '1', 'not published', 'OCE 2001, grade C or higher'],
    ]) +
    '<p><strong>Both carry it at 1 credit.</strong> The guide uses FSCJ&rsquo;s published 45 contact hours.</p>'
    '<h3>General education</h3>'
    '<p>St. Petersburg College&rsquo;s 2024&ndash;25 catalogue says that students who complete the lecture, OCE 2001, '
    'satisfy the Natural Sciences Core requirement (from Fall 2024). The laboratory is a separate credit; some '
    'programmes ask for a natural science with a laboratory, and this is how an OCE2001 student meets that. Ask '
    'your adviser whether yours does.</p>'
    '<h3>Other oceanography laboratories in Florida</h3>'
    '<p>Other colleges number the introductory course ' + c('OCE1001') + ' (its laboratory ' + c('OCE1001L') +
    ' at Broward and Daytona State), or build the laboratory into the lecture as ' + c('OCE1001C') + ' or ' +
    c('OCE2001C') + '. Florida International University teaches ' + c('OCE3014L') + '. Register for the laboratory '
    'number your college pairs with the lecture you take.</p>'
    '<h2>AI Integration (Optional)</h2>'
    '<p>An AI assistant can explain why a water mass sinks or help you set up a density calculation, but it cannot '
    'stand in for the measurements: lab reports are graded on the data you collected. Do not let a tool write '
    '&ldquo;expected&rdquo; results into a report, and check any figure it gives you (a salinity, a current '
    'speed) against your own data and the lab manual. Follow your instructor&rsquo;s policy on AI use.</p>'
)
write('OCE2001L', {
    'title': 'Oceanography Laboratory',
    'html_content': oce,
    'credits': 1,
    'contact_hours': 45,
    'prerequisites': (
        'St. Petersburg College: OCE 2001 with a grade of C or higher. FSCJ: none listed; the lab supplements its '
        'OCE 2001 Survey of Oceanography lecture. Both include field trips.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'FSCJ and St. Petersburg College carry OCE2001L at 1 credit.',
        'hours_source': 'published',
        'derived_contact_hours': None,
        'derivation': 'FSCJ publishes 45 contact hours; SPC publishes none.',
        'offerings': [
            off('FSCJ', 'Florida State College at Jacksonville', 'Oceanography Laboratory', 1,
                'Supplements Survey of Oceanography; field trips.', 45),
            off('SPC', 'St. Petersburg College', 'Oceanography Laboratory', 1,
                'Prerequisite OCE 2001 with a C or higher; field trips.'),
        ],
    },
})

# ---------------------------------------------------------------------------------------------------- ETM3311C
etm3311 = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>Florida A&amp;M '
    'University</em> carries ETM3311C in Florida&rsquo;s public colleges and universities, and it publishes no '
    'current description: the course appears in the state&rsquo;s course-numbering record with a title and '
    'credits only. This guide sets out what the record shows and what a course of this kind commonly covers. Ask '
    'FAMU whether it still runs before planning on it.</div>'
    '<p><strong>ETM3311C Fluid Mechanics II</strong> (statewide title <em>Fluid Mechanics (Cont.)</em>) is recorded '
    'at Florida A&amp;M University at 3 credits, as the upper-division continuation of FAMU&rsquo;s ' +
    c('ETM2310C') + ' <em>Fluid Mechanics I</em> (with its separate 1-credit lab ETM 2310L). The C suffix marks a '
    'combined lecture and laboratory.</p>'
    '<p>This site could not find ETM3311C in FAMU&rsquo;s current catalogue or in the course lists of its engineering '
    'technology programmes, and the guide to ETM2310C records that FAMU&rsquo;s catalogue has not described the '
    'second course for many years. The number is still active in the state record, so it is not formally retired, '
    'but a student should not count on it being scheduled. FAMU&rsquo;s upper-division ' + c('ETM3316') +
    ' <em>Hydraulics</em> is the fluids course its programmes describe after Fluid Mechanics I.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>The record makes only this certain: the course continues Fluid Mechanics I. A student should be able '
    'to:</p>' + li([
        'Apply the continuity, energy and momentum equations to problems beyond those of the first course.',
        'Analyse flow in piping systems with friction and minor losses.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>What a second engineering technology fluids course commonly covers (not stated by FAMU):</p>' + li([
        'Select pumps from performance curves and match them to a system curve; check net positive suction head.',
        'Analyse series, parallel and branching pipe systems.',
        'Analyse open-channel flow, including uniform flow and flow measurement with weirs.',
        'Estimate drag and lift on bodies.',
        'Describe fluid machinery: pumps, fans, turbines and hydraulic systems.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Review of fluid statics and the basic flow equations',
        'Pipe flow with losses',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'Pumps and system curves',
        'Pipe networks',
        'Open-channel flow',
        'Drag and lift',
        'Fluid machinery',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'Fluid mechanics for engineering technology elsewhere in Florida: ' + c('ETM3312') + ' <em>Applied Fluid '
        'Mechanics</em> at Seminole State (' + a(SSC % 'etm3312', 'catalogue') + '), ' + c('ETM3331C') +
        ' <em>Applied Thermodynamics and Fluid Mechanics</em> at Seminole State, ' + c('ETM4331') + ' <em>Applied '
        'Fluid Mechanics</em> at Daytona State, and FAMU&rsquo;s own ' + c('ETM3316') + ' <em>Hydraulics</em>.',
        'The engineering course: ' + c('EGN3353C') + ' <em>Fluid Mechanics</em>.',
        'Free open material: MIT OpenCourseWare ' + a(OCW_FLUIDS, '2.06 Fluid Dynamics (Spring 2013)') + ', an '
        'undergraduate engineering course (calculus-based); a similar course, not an equivalent for transfer.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits'], [['Florida A&amp;M University', 'Fluid Mechanics II', '3']]) +
    '<p>FAMU does not publish contact hours; the 60 shown are derived from Florida&rsquo;s convention for a 3-credit '
    'combined lecture and laboratory (C) course.</p>'
    '<h3>Transfer</h3>'
    '<p>Like the first course, this is engineering technology fluid mechanics, built on algebra and trigonometry. '
    'An engineering programme will not normally accept it in place of its calculus-based fluids course.</p>'
)
write('ETM3311C', {
    'title': 'Fluid Mechanics II',
    'html_content': etm3311,
    'credits': 3,
    'contact_hours': 60,
    'prerequisites': (
        'FAMU: ETM 2310C Fluid Mechanics I (expected; FAMU publishes no current entry for ETM3311C). Ask the '
        'department whether the course is scheduled before planning on it; ETM 3316 Hydraulics is the fluids course '
        "FAMU's programmes describe after Fluid Mechanics I."),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Florida A&M University is the only carrier, at 3 credits; no current catalogue description.',
        'hours_source': 'derived',
        'derived_contact_hours': 60,
        'derivation': "Florida's convention of 60 contact hours for a 3-credit C course.",
        'offerings': [off('FAMU', 'Florida A&M University', 'Fluid Mechanics II', 3,
                          'Continues ETM 2310C. Not found in the current catalogue.')],
    },
})

# ---------------------------------------------------------------------------------------------------- ETS1535
ets1535_rows = [
    ['College of Central Florida', 'Automation Process Control', '3', 'ETS1535'],
    ['Hillsborough College', 'Automated Process Control', '3', 'ETS1535 (A.S. elective, also online)'],
    ['North Florida College', 'Automated Process Control', '3', 'ETS1535'],
    ['Pasco-Hernando State College', 'Automated Process Control (catalogue: Automated Process and Control)', '3', 'ETS1535 (prerequisite ETS 1542)'],
    ['South Florida State College', 'Automated Process Control', '3', 'ETS1535'],
    ['Lake-Sumter State College', 'Automation Process Control', '3', 'ETS1535C'],
    ['Polk State College', 'Automated Process Control', '3', 'ETS1535C'],
    ['State College of Florida, Manatee-Sarasota', 'Automated Process Controls', '3', 'ETS1535C'],
    ['St. Johns River State College', 'Automated Process Control', '3', 'ETS1535C'],
    ['St. Petersburg College', 'Automation and Sensors', '3', 'ETS1535C'],
    ['Seminole State College of Florida', 'Automation and Sensors', '3', 'ETS1535C (prerequisite EET 1015C; fall)'],
]
ets1535 = (
    '<h2>Course Description</h2>'
    '<p><strong>ETS1535 Automated Process Control</strong> is the Engineering Technology A.S. course on how '
    'industrial processes are measured and controlled automatically: sensors, controllers and the closed loop '
    'between them, with PID control at its centre. Five Florida public colleges carry it under this unsuffixed '
    'number, all at 3 credits: College of Central Florida, Hillsborough, North Florida, Pasco-Hernando State and '
    'South Florida State.</p>'
    '<ul><li><strong>Pasco-Hernando State</strong> (<em>Automated Process and Control</em>): <em>&ldquo;This course '
    'prepares the student for working in the area of process control automation. Modern control theory and state of '
    'the art control systems used in industry will be introduced.&rdquo;</em> Prerequisite ETS 1542 (' +
    a(PHSC_1535, 'catalogue') + ').</li>'
    '<li><strong>North Florida College</strong>&rsquo;s 2026&ndash;27 catalogue (' + a(NFC_PDF, 'PDF') + ') '
    'carries, among its ETS course descriptions, a fuller version of the same wording: <em>&ldquo;This course '
    'provides a broad perspective of control system principles commonly used in modern industrial processes and '
    'introduces modern control theory and the use of sensors, actuators, and controllers. The student will be '
    'introduced to state of the art control systems used in industry and the elements that comprise a closed-loop '
    'network.&rdquo;</em></li></ul>'
    '<h3>One course, filed under two numbers</h3>'
    '<p>Six more public colleges teach the course as ' + c('ETS1535C') + ', also at 3 credits; no college carries '
    'both. Seminole State and St. Petersburg title theirs <em>Automation and Sensors</em>. Seminole State&rsquo;s '
    'description shows what the laboratory side looks like: <em>&ldquo;Lecture and lab assignments provide '
    'experience with sensors, level control, flow control, pressure control, temperature control, digital set point '
    'and analog processing, and Proportional, Integral, and Derivative Control&rdquo;</em> (' +
    a(SSC % 'ets1535c', 'catalogue') + '). The suffix is a filing choice; the outcomes are the same and the credit '
    'transfers as the same course.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Describe the elements of a closed control loop (process, sensor, transmitter, controller, final control '
        'element) and draw its block diagram.',
        'Explain open-loop and closed-loop control, and on-off against continuous control.',
        'Explain proportional, integral and derivative action and their effect on a process response; tune a PID '
        'loop on a trainer.',
        'Select and connect sensors for temperature, pressure, flow and level control.',
        'Explain analog and digital signals in a control system (4&ndash;20 mA, analog-to-digital and '
        'digital-to-analog conversion, set points).',
        'Troubleshoot a control loop safely.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Configure a PLC or distributed control system as the process controller (Allen-Bradley and Siemens '
        'controllers are common in Florida college labs).',
        'Use Laplace transforms and frequency response to describe a control system, where the college takes the '
        'mathematical route.',
        'Apply cascade, ratio and feedforward control.',
        'Read loops on a piping and instrumentation diagram (ISA-5.1 symbols).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Control system principles and terminology',
        'Sensors and transmitters for process variables',
        'Controllers and final control elements (valves, drives)',
        'PID control and loop tuning',
        'Analog and digital signals; set points',
        'Level, flow, pressure and temperature control on a trainer',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'PLC and DCS process control',
        'Laplace transforms, frequency domain, compensating networks',
        'Advanced control strategies',
        'Instrumentation diagrams',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Process control trainers with level, flow, pressure and temperature loops; PLC or controller hardware.',
        'A process control textbook chosen by the college; manufacturers&rsquo; controller and transmitter manuals.',
        'Free open material: MIT OpenCourseWare ' + a(OCW_CONTROL, '2.14 Analysis and Design of Feedback Control '
                                                                    'Systems (Spring 2014)') + ', an undergraduate '
        'engineering course in feedback control (transfer functions, time and frequency domains); more mathematical '
        'than ETS1535 and a similar course, not an equivalent for transfer.',
        'The ' + a(ISA_CCST, 'ISA Certified Control Systems Technician') + ' page and its body of knowledge.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Instrumentation and control technicians (in SOC 17-3023, 17-3024 and 49-2094)',
        'Electro-mechanical and mechatronics technicians (SOC 17-3024)',
        'Industrial maintenance technicians (SOC 49-9041)',
        'Florida employers include power and water utilities, phosphate and chemical processing, food and beverage '
        'plants, and semiconductor and pharmaceutical manufacturing.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Number and notes'], ets1535_rows) +
    '<p><strong>All eleven public carriers give it 3 credits.</strong> None of the five unsuffixed carriers '
    'publishes contact hours; the 45 shown are derived from Florida&rsquo;s convention for a course without a C or L '
    'suffix. Florida State College at Jacksonville&rsquo;s catalogue record for its ETS1535C, now inactive, gave 60 contact '
    'hours.</p>'
    '<h3>Prerequisites differ</h3>'
    '<p>Pasco-Hernando State requires ETS 1542 (a PLC course) first; Seminole State requires EET 1015C (DC '
    'circuits). Expect to need basic electricity and, at some colleges, PLCs before this course.</p>'
    '<h3>Certification</h3>'
    '<p>The course is part of the preparation for the ' + a(ISA_CCST, 'ISA Certified Control Systems Technician '
                                                                       '(CCST)') + ' credential, which also '
    'requires work experience.</p>' + INSTR_AI
)
write('ETS1535', {
    'title': 'Automated Process Control',
    'html_content': ets1535,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'Varies: Pasco-Hernando State requires ETS 1542 (PLCs); Seminole State (ETS1535C) requires EET 1015C (DC '
        'circuits). Basic electricity is expected everywhere. The same course is numbered ETS1535C at six colleges; '
        'the two numbers transfer as the same course.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'CF, Hillsborough, North Florida, Pasco-Hernando and South Florida State carry ETS1535 at 3 '
                   'credits; six more colleges teach the same course as ETS1535C.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "Florida's convention of 15 contact hours per credit for a course with no C or L suffix.",
        'offerings': [
            off('CF', 'College of Central Florida', 'Automation Process Control', 3),
            off('HC', 'Hillsborough College', 'Automated Process Control', 3, 'Engineering Technology A.S. elective.'),
            off('NFC', 'North Florida College', 'Automated Process Control', 3),
            off('PHSC', 'Pasco-Hernando State College', 'Automated Process and Control', 3, 'Prerequisite ETS 1542.'),
            off('SFSC', 'South Florida State College', 'Automated Process Control', 3),
        ],
    },
})

# ---------------------------------------------------------------------------------------------------- ETS1520
ets1520 = (
    '<h2>Course Description</h2>'
    '<p><strong>ETS1520 Instrumentation Fundamentals</strong> is the first instrumentation course of the '
    'Engineering Technology A.S.: what sensors measure in a plant, how they work, and how their signals are used '
    'for control. Two Florida public colleges carry it under this unsuffixed number, both at 3 credits: Eastern '
    'Florida State College and North Florida College.</p>'
    '<p>North Florida College&rsquo;s 2026&ndash;27 catalogue (' + a(NFC_PDF, 'PDF') + ') carries, among its ETS '
    'course descriptions, this paragraph: <em>&ldquo;Provides students with a basic knowledge of instrumentation '
    'and how sensors are used in the manufacturing field. Topics include principles of temperature, pressure, flow '
    'and level, and the relationship of devices used to measure these for control.&rdquo;</em> Florida State College '
    'at Jacksonville uses almost the same words for its ' + c('ETS1520C') + ' <em>Basics of Instrumentation</em>.</p>'
    '<h3>One course, filed under two numbers</h3>'
    '<p>' + c('ETS1520C') + ' is the same course with a C suffix for its combined laboratory, carried at 3 credits by '
    'Florida State College at Jacksonville (60 contact hours) and the College of the Florida Keys, which titles it '
    '<em>Mechanical Measurement and Instrumentation</em>. The suffix is a filing choice; the outcomes are the same '
    'and the credit transfers as the same course. The state gives the same statewide title, <em>Instrumentation '
    'Fundamentals</em>, to the second-year ' + c('ETS2520C') + '/' + c('ETS2520') + ' <em>Process Measurement '
    'Fundamentals</em>, which goes further into sensor physics.</p>'
    '<p>Hillsborough College&rsquo;s Engineering Technology A.S. (' + a(HC_AS, 'programme page') + ') lists '
    '&ldquo;ETS 1520 Process Measurement Fundamentals&rdquo; among its specified electives, although the state '
    'record does not show Hillsborough carrying ETS1520; check Hillsborough&rsquo;s schedule for the number it '
    'uses.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Explain the principles of temperature, pressure, flow and level measurement.',
        'Identify the common devices for each measurement and describe how each works.',
        'Relate a measurement to its use in control: how a sensor&rsquo;s signal reaches a controller.',
        'Use correct units and convert between them.',
        'Read instrument specifications: range, span, accuracy.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Scale a 4&ndash;20 mA signal to engineering units.',
        'Check or calibrate a transmitter against a reference.',
        'Read instrument symbols on a piping and instrumentation diagram (ISA-5.1).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Measurement and control basics',
        'Temperature measurement (thermocouples, RTDs, thermistors)',
        'Pressure measurement (gauge, absolute, differential)',
        'Flow measurement',
        'Level measurement',
        'Instruments in a control loop',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'Signal standards and scaling',
        'Calibration',
        'Instrumentation diagrams and symbols',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Sensors, transmitters, calibrators and process trainers in the college laboratory.',
        'An industrial instrumentation textbook chosen by the college; manufacturers&rsquo; data sheets.',
        'The ' + a(ISA_CCST, 'ISA Certified Control Systems Technician') + ' body of knowledge as a map of the field.',
        'NIST&rsquo;s ' + a(NIST_METRO, 'metrology pages') + '.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Instrumentation and control technicians (in SOC 17-3023, 17-3024 and 49-2094)',
        'Calibration technologists and technicians (SOC 17-3028)',
        'Industrial maintenance technicians (SOC 49-9041)',
        'Florida employers include aerospace and launch operations on the Space Coast, power and water utilities, '
        'and process manufacturing.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Number'], [
        ['Eastern Florida State College', 'Instrumentation Fundamentals', '3', 'ETS1520'],
        ['North Florida College', 'Instrumentation Fundamentals', '3', 'ETS1520'],
        ['Florida State College at Jacksonville', 'Basics of Instrumentation', '3 (60 contact hours)', 'ETS1520C'],
        ['The College of the Florida Keys', 'Mechanical Measurement and Instrumentation', '3', 'ETS1520C'],
    ]) +
    '<p><strong>All four carriers give it 3 credits.</strong> Neither unsuffixed carrier publishes contact hours; '
    'the 45 shown are derived from Florida&rsquo;s convention for a course without a C or L suffix. Eastern Florida '
    'State&rsquo;s catalogue could not be read for this guide; check its prerequisite there.</p>' + INSTR_AI
)
write('ETS1520', {
    'title': 'Instrumentation Fundamentals',
    'html_content': ets1520,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'Check your college: an introductory electricity or electronics course is commonly required first. The same '
        'course is numbered ETS1520C at FSCJ and the College of the Florida Keys; the two numbers transfer as the '
        'same course.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Eastern Florida State and North Florida College carry ETS1520 at 3 credits; FSCJ and the '
                   'College of the Florida Keys teach it as ETS1520C.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "Florida's convention of 15 contact hours per credit for a course with no C or L suffix.",
        'offerings': [
            off('EFSC', 'Eastern Florida State College', 'Instrumentation Fundamentals', 3),
            off('NFC', 'North Florida College', 'Instrumentation Fundamentals', 3),
        ],
    },
})

# ---------------------------------------------------------------------------------------------------- ETI2151C / ETI1151
METRO_LINKS = ul([
    'NIST&rsquo;s ' + a(NIST_METRO, 'metrology pages') + ' (dimensional, mass, temperature, electrical and other '
    'measurement science) and its ' + a(NIST_OWM, 'Office of Weights and Measures') + ' (SI units, traceability, '
    'legal metrology).',
    'ASQ&rsquo;s ' + a(ASQ_CCT, 'Certified Calibration Technician (CCT)') + ' page, which sets out what a calibration '
    'technician is expected to know.',
])

METRO_OUT = [
    'Explain accuracy, precision, resolution, repeatability and measurement uncertainty.',
    'Explain calibration and traceability to national standards (NIST) and the International System of Units.',
    'Select and use measuring instruments appropriate to a task, and record results with their uncertainty.',
]
METRO_OPT = [
    'Use precision dimensional instruments (micrometers, calipers, height gages, gage blocks, dial indicators).',
    'Calibrate pressure, temperature or electrical instruments against a reference and document as-found and '
    'as-left results.',
    'Apply basic statistics (mean, standard deviation, control charts, gage repeatability and reproducibility) to '
    'measurement data.',
    'Read tolerances, including basic GD&amp;T, on engineering drawings.',
]
METRO_TOP = ['Units, standards and traceability', 'Measurement error and uncertainty', 'Calibration practice']
METRO_TOP_OPT = ['Dimensional metrology', 'Process instrument calibration (pressure, temperature, flow)',
                 'Measurement system analysis and SPC', 'Drawings and tolerances']
METRO_CAREERS = ul([
    'Calibration technologists and technicians (SOC 17-3028)',
    'Quality control inspectors (SOC 51-9061)',
    'Instrumentation and engineering technicians (SOC 17-3023, 17-3024, 17-3026)',
])

eti2151 = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>Hillsborough College</em> '
    'offers ETI2151C in Florida&rsquo;s public colleges and universities, and this site could not find a published '
    'description for it: the state record gives only a title and credits. This guide sets out what the record shows '
    'and what a course of this kind commonly covers. Check the college&rsquo;s syllabus before relying on it.</div>'
    '<p><strong>ETI2151C Process Metrology</strong> is recorded at Hillsborough College (Tampa) at 3 credits, as a '
    'combined lecture and laboratory (C). Its statewide title is <em>Introduction to Metrology</em>. Metrology is '
    'the science of measurement; &ldquo;process&rdquo; metrology usually means measurement in a production or '
    'process plant: calibrating the instruments that measure pressure, temperature, flow and level, as well as '
    'dimensional inspection. The course does not appear on Hillsborough&rsquo;s current Engineering Technology A.S. '
    'course list (' + a(HC_AS, 'programme page') + '), so ask the department whether it is scheduled.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>From the title, a student should be able to:</p>' + li(METRO_OUT) +
    '<h3>Optional Outcomes</h3>'
    '<p>What a course of this kind commonly covers (not stated by Hillsborough):</p>' + li(METRO_OPT) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li(METRO_TOP) +
    '<h3>Optional Topics</h3>' + li(METRO_TOP_OPT) +
    '<h2>Career Pathways</h2>' + METRO_CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'Hillsborough College&rsquo;s ' + a(HC_AS, 'Engineering Technology A.S.') + ' page.',
        'The same statewide subject at another college: ' + c('ETI1151') + ' <em>Instrument Techniques and '
        'Measurement</em> at the College of Central Florida (statewide title also <em>Introduction to '
        'Metrology</em>). Related measurement courses: ' + c('ETM1010') + '/' + c('ETM1010C') + ' <em>Mechanical '
        'Measurement and Instrumentation</em> and ' + c('ETS2520C') + ' <em>Process Measurement Fundamentals</em>.',
    ]) + METRO_LINKS.replace('<ul>', '<ul>', 1) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits'], [['Hillsborough College', 'Process Metrology', '3']]) +
    '<p>No contact hours are published; the 60 shown are derived from Florida&rsquo;s convention for a 3-credit '
    'combined lecture and laboratory (C) course.</p>' + INSTR_AI
)
write('ETI2151C', {
    'title': 'Process Metrology',
    'html_content': eti2151,
    'credits': 3,
    'contact_hours': 60,
    'prerequisites': (
        'Not published. Hillsborough College is the only carrier, and the course is not on its current Engineering '
        'Technology A.S. list; ask the department whether it is scheduled and what it requires.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Hillsborough College is the only carrier, at 3 credits; no published description.',
        'hours_source': 'derived',
        'derived_contact_hours': 60,
        'derivation': "Florida's convention of 60 contact hours for a 3-credit C course.",
        'offerings': [off('HC', 'Hillsborough College', 'Process Metrology', 3,
                          'Not on the current Engineering Technology A.S. list.')],
    },
})

eti1151 = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-warning"><strong>Limited information.</strong> Only the <em>College of Central '
    'Florida</em> offers ETI1151 in Florida&rsquo;s public colleges and universities, and this site could not read '
    'a description for it: the state record gives a title and credits, and the college&rsquo;s programme page names '
    'it. This guide sets out what the record shows and what a course of this kind commonly covers. Check the '
    'college&rsquo;s syllabus before relying on it.</div>'
    '<p><strong>ETI1151 Instrument Techniques and Measurement</strong> is recorded at the College of Central Florida '
    '(Ocala) at 3 credits. Its statewide title is <em>Introduction to Metrology</em>, the science of '
    'measurement.</p>'
    '<p>The college&rsquo;s Engineering Technology programme page (' + a(CF_ET, 'CF') + ') names it as one of six '
    'courses that make a student eligible to sit the <strong>MSSC Certified Production Technician (CPT)</strong> '
    'examinations, with EGN 1111 Engineering Graphics, EET 1084 Survey of Electronics, ETI 1411 Manufacturing '
    'Processes I, ETI 1117 Introduction to Quality Control and ETI 1720C Industrial Safety. So it is an early, '
    'first-year course in measurement for manufacturing.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>From the title, a student should be able to:</p>' + li(METRO_OUT + [
        'Use common measuring instruments correctly and read them to their resolution.']) +
    '<h3>Optional Outcomes</h3>'
    '<p>What a course of this kind commonly covers (not stated by CF):</p>' + li(METRO_OPT + [
        'Use electronic test equipment (multimeter, oscilloscope).']) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li(METRO_TOP + ['Using measuring instruments']) +
    '<h3>Optional Topics</h3>' + li(METRO_TOP_OPT + ['Electronic test equipment']) +
    '<h2>Career Pathways</h2>' + METRO_CAREERS.replace(
        '</ul>', '<li>Production technicians in manufacturing (the MSSC CPT credential the course feeds; SOC '
                 '51-2092 team assemblers and related production occupations)</li></ul>') +
    '<h2>Where to Learn More</h2>' + ul([
        'The College of Central Florida&rsquo;s ' + a(CF_ET, 'Engineering Technology programme page') + '.',
        'The same statewide subject at another college: ' + c('ETI2151C') + ' <em>Process Metrology</em> at '
        'Hillsborough College. The most widely taught measurement course in Florida&rsquo;s Engineering Technology '
        'A.S. is ' + c('ETM1010C') + '/' + c('ETM1010') + ' <em>Mechanical Measurement and Instrumentation</em> (19 '
        'public colleges).',
    ]) + METRO_LINKS +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits'], [['College of Central Florida', 'Instrument Techniques and '
                                                                                'Measurement', '3']]) +
    '<p>No contact hours are published; the 45 shown are derived from Florida&rsquo;s convention for a 3-credit '
    'course without a C or L suffix.</p>' + INSTR_AI
)
write('ETI1151', {
    'title': 'Instrument Techniques and Measurement',
    'html_content': eti1151,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'Not published. A first-year course at the College of Central Florida, part of the coursework for MSSC '
        'Certified Production Technician eligibility; check the college for any prerequisite.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'The College of Central Florida is the only carrier, at 3 credits.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "Florida's convention of 15 contact hours per credit for a course with no C or L suffix.",
        'offerings': [off('CF', 'College of Central Florida', 'Instrument Techniques and Measurement', 3,
                          'One of six courses for MSSC CPT eligibility.')],
    },
})
