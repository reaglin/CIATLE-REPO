# -*- coding: utf-8 -*-
"""Batch 261: requested guides ETS2530C, EET2215C, ETS1539C, ETI1152C.

    python scratchpad/b261_build.py      (run from Tools/)

Sources (read 2026-11-30, b260_fetch.py / b260_dl.py):
  palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/ets-engineering/2000/ets2530c/   PBSC 2026-27
  irsc.smartcatalogiq.com/en/2025-2026/catalog/courses/ets-engineering-technology/2000/ets-2530 IRSC ETS 2530
  pensacolastate.smartcatalogiq.com/en/2025-2026/.../eet-electronic-engineering-technology/2000/eet-2215c
  catalog.polk.edu/preview_course_nopop.php?catoid=52&coid=83874   Polk Catalog/Handbook 2024-25 (2+2 h)
  catalog.polk.edu/preview_course_nopop.php?catoid=51&coid=81918   Polk Basic Course Information 2024-25 (1+2 h)
  www.mdc.edu/asa/documents/competencies/pdf/ETI1152C Mechanical Measurement and Instrumentation.pdf (Fall 2025)
  SCNS flat file (cached carriers.py): one carrier each; ETS2530 (IRSC) twin.
  Outside links read: Kuphaldt, Lessons In Industrial Instrumentation (ibiblio); ISA certificate programmes;
  ISA CCST and ASQ CCT, NIST metrology and OWM (read in batch 260); MIT OCW 2.14.
"""
import io
import json

PBSC = 'https://palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/ets-engineering/2000/ets2530c/'
IRSC = 'https://irsc.smartcatalogiq.com/en/2025-2026/catalog/courses/ets-engineering-technology/2000/ets-2530'
PESC = ('https://pensacolastate.smartcatalogiq.com/en/2025-2026/catalog/courses/'
        'eet-electronic-engineering-technology/2000/eet-2215c')
PESC_AS = 'https://pensacolastate.edu/academic-programs/elec-as/'
POLK = 'https://catalog.polk.edu/preview_course_nopop.php?catoid=52&coid=83874'
MDC = ('https://www.mdc.edu/asa/documents/competencies/pdf/'
       'ETI1152C%20Mechanical%20Measurement%20and%20Instrumentation.pdf')
LIII = 'https://www.ibiblio.org/kuphaldt/socratic/sinst/'
ISA_CERTS = 'https://www.isa.org/certification/certificate-programs'
ISA_CCST = 'https://www.isa.org/certification/ccst'
ASQ_CCT = 'https://www.asq.org/cert/calibration-technician'
NIST_METRO = 'https://www.nist.gov/metrology'
NIST_OWM = 'https://www.nist.gov/pml/owm'
OCW_CONTROL = 'https://ocw.mit.edu/courses/2-14-analysis-and-design-of-feedback-control-systems-spring-2014/'


def li(items):
    return '<ul class="list-group list-group-flush">%s</ul>' % ''.join(
        '<li class="list-group-item">%s</li>' % i for i in items)


def ul(items):
    return '<ul>%s</ul>' % ''.join('<li>%s</li>' % i for i in items)


def table(head, rows):
    return ('<table class="table table-sm table-bordered"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (
        ''.join('<th>%s</th>' % h for h in head),
        ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows)))


def a(href, text):
    return '<a href="%s">%s</a>' % (href, text)


def c(cid, text=None):
    return a('/courses/%s' % cid, text or cid)


def write(cid, guide):
    with io.open('drafts/%s_guide.json' % cid, 'w', encoding='utf-8') as f:
        json.dump(guide, f, ensure_ascii=False, indent=2)
    print(cid, len(guide['html_content']), len(guide['prerequisites'] or ''))


def off(inst, name, title, credits, note='', hours=None):
    return {'institution': inst, 'institution_name': name, 'title': title, 'credits': credits,
            'contact_hours': hours, 'note': note}


LIII_LINK = (a(LIII, 'Lessons In Industrial Instrumentation') + ' by Tony R. Kuphaldt, a free textbook (Creative '
             'Commons licensed) written for a two-year instrumentation technician programme, with worksheets and '
             'videos')


def ai(task_good, task_bad, check):
    return ('<h2>AI Integration (Optional)</h2>'
            '<p>General-purpose AI assistants are useful in this subject for ' + task_good + '. They are poor at the '
            'part the course grades: they cannot see the equipment in front of you, and ' + task_bad + '. Treat any '
            'number or procedure an AI gives you as a claim to check against ' + check + '. Use of AI on graded work '
            'follows your instructor&rsquo;s policy.</p>')


# ---------------------------------------------------------------------------------------------------- ETS2530C
ets2530c = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>Palm Beach State College</em> '
    'offers ETS2530C in Florida&rsquo;s public colleges and universities, and it publishes a short description. '
    'This guide sets out what the record shows and what a course of this kind commonly covers. Check the '
    'college&rsquo;s syllabus before relying on it.</div>'
    '<p><strong>ETS2530C Process Control Technology</strong> is a second-year engineering technology course on '
    'industrial process control loops. Palm Beach State College carries it at 3 credits in its A.S. programme and '
    'describes it as follows (' + a(PBSC, 'catalogue, 2026&ndash;2027') + '):</p>'
    '<blockquote><em>&ldquo;This course teaches theory and applications in industrial process control loops. Common '
    'process loops are developed, the physics is covered, and loop tuning methods are used to analyze process '
    'response. Process control models are used to show the advantages and disadvantages of the common types control '
    'methodology used for loop tuning.&rdquo;</em> Prerequisite: EET1215C or EET1084C. Corequisite: ETS2520C. Both '
    'with a grade of C or higher.</blockquote>'
    '<p>The C suffix marks a combined lecture and laboratory course. It is taken alongside ' + c('ETS2520C') +
    ' <em>Process Measurement Fundamentals</em>, which covers the sensors and transmitters; ETS2530C covers what the '
    'controller does with the measurement.</p>'
    '<p><strong>The same number without the C teaches something different.</strong> Indian River State College '
    'carries ' + c('ETS2530') + ', also titled <em>Process Control Technology</em> and also 3 credits, but its '
    'description (' + a(IRSC, 'IRSC catalogue') + ') is about electrical systems: open and closed loop systems, '
    'transducers, transformers, transmission and distribution systems, for students of &ldquo;electric machinery '
    'and industrial controls&rdquo;, after EET 1025C (Electronics II). Do not assume one stands in for the other '
    'without asking the receiving college.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>From the published description, a student who completes ETS2530C should be able to:</p>' + li([
        'Describe the elements of an industrial process control loop (process, measurement, controller, final '
        'control element) and draw it as a block diagram.',
        'Explain the physics of common process loops (flow, pressure, level, temperature) and why each responds as '
        'it does: gain, dead time and time constants.',
        'Explain open-loop and closed-loop (feedback) control and the action of proportional, integral and '
        'derivative (PID) control.',
        'Apply loop tuning methods to a process and analyse the process response.',
        'Compare common control methods and state the advantages and disadvantages of each for a given loop.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>Commonly covered in courses of this kind; Palm Beach State&rsquo;s description does not name them:</p>' + li([
        'Carry out an open-loop step test and estimate process gain, dead time and time constant from it.',
        'Apply a named tuning method (for example Ziegler&ndash;Nichols or lambda tuning) and judge the result.',
        'Describe cascade, ratio and feedforward control.',
        'Read control loops on a piping and instrumentation diagram (ISA-5.1 symbols).',
        'Configure a single-loop controller or a PLC/DCS PID block.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'The process control loop and its block diagram',
        'Process dynamics: gain, dead time, time constant',
        'Feedback control and PID action',
        'Loop tuning and the analysis of process response',
        'Common control methods compared',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'Step testing',
        'Named tuning methods',
        'Advanced loops: cascade, ratio, feedforward',
        'P&amp;IDs and instrument symbols',
        'Controllers, PLCs and distributed control systems',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        LIII_LINK + '; its chapters on closed-loop control, PID and process dynamics and tuning match this course.',
        'Loop simulation software or a trainer with a real loop (flow, level or temperature) and a controller.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Electro-mechanical and mechatronics technologists and technicians, and instrumentation technicians '
        '(SOC 17-3024, 17-3023)',
        'Industrial machinery mechanics and maintenance technicians in process plants (SOC 49-9041)',
        'Control and valve installers and repairers (SOC 49-2094 and related)',
        'Plant and system operators in water, wastewater and power (SOC 51-8031, 51-8013)',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'Palm Beach State&rsquo;s ' + a(PBSC, 'catalogue entry for ETS2530C') + '.',
        'Related courses in Florida: the corequisite ' + c('ETS2520C') + '; ' + c('ETS2535C') + ' <em>Process '
        'Control and Instrumentation</em> (Chipola, Gulf Coast State); ' + c('ETS1535C') + ' <em>Automated '
        'Process Control</em> (six colleges); and IRSC&rsquo;s ' + c('ETS2530') + ' (see above).',
        'ISA&rsquo;s ' + a(ISA_CCST, 'Certified Control Systems Technician (CCST)') + ' page, the credential a '
        'process control technician commonly works towards.',
        'Free open material: MIT OpenCourseWare ' + a(OCW_CONTROL, '2.14 Analysis and Design of Feedback Control '
        'Systems') + ' (transfer functions, root locus, loop shaping). It is a calculus-based engineering course and '
        'goes much further than ETS2530C; a similar subject, not an equivalent for transfer.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Number', 'Title', 'Credits', 'Requisites'], [
        ['Palm Beach State College', 'ETS2530C', 'Process Control Technology', '3',
         'EET1215C or EET1084C; corequisite ETS2520C'],
        ['Indian River State College', 'ETS2530', 'Process Control Technology', '3', 'EET 1025C'],
    ]) +
    '<p>Neither college publishes contact hours. The 60 shown are derived from Florida&rsquo;s convention for a '
    '3-credit combined lecture and laboratory (C) course; IRSC&rsquo;s ETS2530, with no suffix, would be 45.</p>' +
    ai('explaining what integral action does, checking a step-test calculation, or comparing tuning rules',
       'they will give tuning constants for a loop they have never seen, mix up controller conventions (gain versus '
       'proportional band, repeats per minute versus minutes per repeat) and treat every loop as first-order',
       'the controller&rsquo;s manual, a trend of the real loop and your own calculation')
)
write('ETS2530C', {
    'title': 'Process Control Technology',
    'html_content': ets2530c,
    'credits': 3,
    'contact_hours': 60,
    'prerequisites': (
        'Palm Beach State: EET1215C or EET1084C, with a grade of C or higher; corequisite ETS2520C Process '
        'Measurement Fundamentals (grade of C or higher). IRSC teaches a different course under ETS2530 (no C), '
        'after EET 1025C.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Palm Beach State College is the only carrier of ETS2530C, at 3 credits; IRSC carries ETS2530 '
                   '(3 credits) with different content.',
        'hours_source': 'derived',
        'derived_contact_hours': 60,
        'derivation': "Florida's convention of 60 contact hours for a 3-credit C course.",
        'offerings': [off('PBSC', 'Palm Beach State College', 'Process Control Technology', 3,
                          'Corequisite ETS2520C.')],
    },
})

# ---------------------------------------------------------------------------------------------------- EET2215C
eet2215c = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>Pensacola State College</em> '
    'offers EET2215C in Florida&rsquo;s public colleges and universities, and it publishes a two-sentence '
    'description. This guide sets out what the record shows and what a course of this kind commonly covers. Check '
    'the college&rsquo;s syllabus before relying on it.</div>'
    '<p><strong>EET2215C Instrumentation Electronics</strong> is a second-year course in Pensacola State '
    'College&rsquo;s electronics engineering technology programme, at 3 credits. The college describes it as '
    'follows (' + a(PESC, 'catalogue, 2025&ndash;2026') + '):</p>'
    '<blockquote><em>&ldquo;Introduces the theory and application of electronics control circuits and systems used '
    'in electronics instrumentation. Emphasizes the function of interfacing devices, test instruments, and sensors '
    'which are used in instrumentation measurements.&rdquo;</em> Prerequisite: EET 1015C. Offered in spring. '
    '&ldquo;AS only&rdquo;; lab fee.</blockquote>'
    '<p>The C suffix marks a combined lecture and laboratory course. &ldquo;AS only&rdquo; marks it as a course for '
    'Pensacola State&rsquo;s Associate in Science (career) programmes. The statewide title is <em>Electronic Instrumentation</em>.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>From the published description, a student who completes EET2215C should be able to:</p>' + li([
        'Explain the theory of the electronic circuits used in instrumentation and control systems.',
        'Describe common sensors and transducers (temperature, pressure, position, light, strain) and the electrical '
        'signal each produces.',
        'Explain the function of interfacing devices that connect a sensor to a measuring or control system.',
        'Use electronic test instruments to make and check instrumentation measurements in the laboratory.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>Commonly covered in courses of this kind; Pensacola State&rsquo;s description does not name them:</p>' + li([
        'Design and test signal-conditioning circuits with operational amplifiers (amplifiers, filters, bridges, '
        'instrumentation amplifiers).',
        'Explain analogue-to-digital and digital-to-analogue conversion: resolution, sampling and aliasing.',
        'Scale a 4&ndash;20 mA or 0&ndash;10 V signal to engineering units.',
        'Use a data-acquisition system or computer-based instrument to record measurements.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Electronic control circuits and systems in instrumentation',
        'Sensors and transducers',
        'Interfacing devices',
        'Test instruments and measurement practice',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'Op-amp signal conditioning and bridges',
        'Data conversion and data acquisition',
        'Current loops and standard signal ranges',
        'Noise, grounding and shielding',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        LIII_LINK + '; its chapters on DC and AC electricity, and analog electronic '
        'instrumentation match this course.',
        'Bench test equipment: digital multimeter, oscilloscope, function generator and power supply.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Electrical and electronic engineering technologists and technicians (SOC 17-3023)',
        'Electro-mechanical and mechatronics technicians (SOC 17-3024)',
        'Electrical and electronics repairers, commercial and industrial equipment (SOC 49-2094)',
    ]) +
    '<p>Pensacola State&rsquo;s ' + a(PESC_AS, 'Electronics Engineering Technology A.S. page') + ' names '
    'instrumentation technician among the jobs the programme leads to.</p>'
    '<h2>Where to Learn More</h2>' + ul([
        'Pensacola State&rsquo;s ' + a(PESC, 'catalogue entry for EET 2215C') + ' and its ' +
        a(PESC_AS, 'Electronics Engineering Technology A.S.') + ' page.',
        'Related courses in Florida: the prerequisite ' + c('EET1015C') + ' <em>Electronics I</em>; ' +
        c('EET2214C') + ' <em>LabVIEW Instrumentation</em> (Gulf Coast State, Palm Beach State); ' + c('ETS2520C') +
        ' <em>Process Measurement Fundamentals</em> and ' + c('ETM1010C') + ' <em>Mechanical Measurement and '
        'Instrumentation</em> (16 colleges).',
        'ISA&rsquo;s ' + a(ISA_CCST, 'Certified Control Systems Technician (CCST)') + ' page.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Terms', 'Prerequisite'], [
        ['Pensacola State College', 'Instrumentation Electronics', '3', 'Spring', 'EET 1015C']]) +
    '<p>Pensacola State does not publish contact hours; the 60 shown are derived from Florida&rsquo;s convention for '
    'a 3-credit combined lecture and laboratory (C) course.</p>' +
    ai('explaining how an instrumentation amplifier works, checking a gain or scaling calculation, or reading a '
       'sensor data sheet with you',
       'they will give pin-outs, resistor values and sensor ranges with confidence when the data sheet says something '
       'else, and they forget loading, offset and noise',
       'the data sheet, a circuit simulation and your own measurement on the bench')
)
write('EET2215C', {
    'title': 'Instrumentation Electronics',
    'html_content': eet2215c,
    'credits': 3,
    'contact_hours': 60,
    'prerequisites': (
        'Pensacola State: EET 1015C Electronics I. Offered in spring; an A.S.-only course with a lab fee.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Pensacola State College is the only carrier, at 3 credits.',
        'hours_source': 'derived',
        'derived_contact_hours': 60,
        'derivation': "Florida's convention of 60 contact hours for a 3-credit C course.",
        'offerings': [off('PESC', 'Pensacola State College', 'Instrumentation Electronics', 3,
                          'Spring. AS only. Prerequisite EET 1015C.')],
    },
})

# ---------------------------------------------------------------------------------------------------- ETS1539C
ets1539c = (
    '<h2>Course Description</h2>'
    '<p><strong>ETS1539C Instrumentation Systems Safety</strong> is a course on <strong>safety instrumented systems '
    '(SIS)</strong>: the independent layer of sensors, logic solvers and final elements that brings a process plant '
    'to a safe state when something goes wrong. Only Polk State College offers it in Florida&rsquo;s public colleges '
    'and universities, at 3 credits. Polk describes it as follows (' +
    a(POLK, 'Catalog/Handbook 2024&ndash;2025') + '):</p>'
    '<blockquote><em>&ldquo;This course focuses on the engineering requirements necessary for the specification, '
    'design, analysis, and justification of Safety Instrumented Systems (SISs) for process industries. Students '
    'explore device failure rates in the lab. Students practice determining Safety Integrity Levels (SILs) and '
    'evaluate whether proposed or existing systems meet the performance requirements. Students evaluate SILs and '
    'analyze the impact performance of various sensors, field devices, and diagnostics. They study, specify, and '
    'select Safety Instrumented Systems (SISs). This course is designed to meet the competency requirements for '
    'national certification from the Instrumentation Society of America (ISA).&rdquo;</em></blockquote>'
    '<p>Prerequisites: ETM 1010C, ETI 1110C, ETI 1420C, ETI 1701C, EET 1084C and ETD 1320C, or permission of the '
    'Program Director (one 2024&ndash;2025 listing adds ETS 1535C). So it comes late in the programme, after '
    'measurement, quality, manufacturing processes, industrial safety, electricity and drafting.</p>'
    '<p>The national standard behind the course is ANSI/ISA-84 (ISA/IEC 61511), and ISA&rsquo;s certificate '
    'programme in it starts with the <em>ISA/IEC 61511 SIS Fundamentals Specialist</em> certificate (' +
    a(ISA_CERTS, 'ISA certificate programmes') + '). Polk&rsquo;s description says the course is designed to meet '
    'ISA&rsquo;s competency requirements; it does not say the course includes the ISA examination, so ask the '
    'programme how a student sits it.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>From the published description, a student who completes ETS1539C should be able to:</p>' + li([
        'Explain what a safety instrumented system is, how it differs from the basic process control system, and '
        'where it sits among the layers of protection in a process plant.',
        'State the engineering requirements for specifying, designing, analysing and justifying an SIS.',
        'Determine the required Safety Integrity Level (SIL) of a safety function.',
        'Use device failure rates, measured or published, to evaluate whether a proposed or existing system meets '
        'its required SIL.',
        'Analyse how the choice of sensors, field devices (valves and actuators) and diagnostics affects SIS '
        'performance.',
        'Specify and select the components of an SIS.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>Commonly covered in courses of this kind; Polk&rsquo;s description does not name them:</p>' + li([
        'Describe the safety life cycle of ISA-84 / IEC 61511, from hazard analysis to decommissioning.',
        'Use a risk graph, risk matrix or layer-of-protection analysis (LOPA) to select a SIL.',
        'Calculate the average probability of failure on demand (PFDavg) of simple 1oo1, 1oo2 and 2oo3 '
        'architectures, and the effect of the proof-test interval.',
        'Explain common-cause failure, diagnostic coverage and safe failure fraction.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Safety instrumented systems and layers of protection',
        'Safety Integrity Levels and how they are determined',
        'Device failure rates and SIS performance (laboratory)',
        'Sensors, final elements and diagnostics',
        'Specifying and selecting an SIS',
        'The ISA competency requirements the course is built on',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'The ISA-84 / IEC 61511 safety life cycle',
        'Risk graphs, risk matrices and LOPA',
        'Voting architectures, PFDavg and proof testing',
        'Common-cause failure and diagnostic coverage',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        LIII_LINK + '; its chapter on process safety and instrumentation (including safety instrumented functions and '
        'SIL) is free background reading.',
        'The standard itself, ANSI/ISA-61511 (ISA-84), is a purchased document; the course&rsquo;s own materials '
        'usually summarise what a student needs.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Instrumentation and electro-mechanical technicians in process plants (SOC 17-3024, 17-3023)',
        'Industrial machinery mechanics and maintenance technicians (SOC 49-9041)',
        'Health and safety engineering technicians (SOC 19-5012 occupational health and safety technicians)',
        'Plant operators in chemical, power and water plants (SOC 51-8091, 51-8013, 51-8031)',
    ]) +
    '<p>Central Florida&rsquo;s phosphate and fertiliser plants, power generation and water treatment are the kind '
    'of process industries where safety instrumented systems are required.</p>'
    '<h2>Where to Learn More</h2>' + ul([
        'Polk State&rsquo;s ' + a(POLK, 'catalogue entry for ETS 1539C') + ' (2024&ndash;2025).',
        'ISA&rsquo;s ' + a(ISA_CERTS, 'certificate programmes') + ', including the three ISA/IEC 61511 safety '
        'certificates (SIS Fundamentals Specialist, SIL Selection Specialist, SIL Verification Specialist), and the ' +
        a(ISA_CCST, 'Certified Control Systems Technician (CCST)') + '.',
        'Related courses in Florida: the prerequisite ' + c('ETM1010C') + ' <em>Mechanical Measurement and '
        'Instrumentation</em>; ' + c('ETS1535C') + ' <em>Automated Process Control</em> (six colleges, Polk among '
        'them); ' + c('ETS1540C') + ' <em>Industrial Applications Using PLCs and Robotics</em>.',
        'Free open material: ' + LIII_LINK + '.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Hours per week'], [
        ['Polk State College', 'Instrumentation Systems Safety', '3',
         '2 lecture + 2 laboratory (Catalog/Handbook 2024&ndash;25); 1 lecture + 2 laboratory (Basic Course '
         'Information 2024&ndash;25)']]) +
    '<p>Polk&rsquo;s two 2024&ndash;2025 listings disagree on the lecture hours. The 60 contact hours shown follow '
    'the Catalog/Handbook (4 hours a week over a 15-week term), which is also Florida&rsquo;s convention for a '
    '3-credit C course. This site could not read Polk&rsquo;s current (2026&ndash;2027) catalogue; earlier Polk '
    'catalogues split the course into one-credit parts (ETS 1539C-1, -2 and -T), so check the current listing.</p>' +
    ai('explaining what a SIL means, checking a PFDavg calculation, or summarising the safety life cycle',
       'they will quote failure rates, SIL tables and clauses of IEC 61511 that are wrong or out of date, and a '
       'safety calculation that is nearly right is wrong',
       'the standard, the manufacturer&rsquo;s safety manual and certified failure data, and your instructor')
)
write('ETS1539C', {
    'title': 'Instrumentation Systems Safety',
    'html_content': ets1539c,
    'credits': 3,
    'contact_hours': 60,
    'prerequisites': (
        'Polk State (2024-25): ETM 1010C, ETI 1110C, ETI 1420C, ETI 1701C, EET 1084C and ETD 1320C (one listing '
        'adds ETS 1535C), or permission of the Program Director.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Polk State College is the only carrier, at 3 credits.',
        'hours_source': 'published',
        'derivation': "Polk's 2024-25 Catalog/Handbook gives 2 lecture + 2 lab hours a week (60 over 15 weeks); "
                      "its Basic Course Information listing gives 1 + 2.",
        'offerings': [off('PSC', 'Polk State College', 'Instrumentation Systems Safety', 3,
                          'Late in the engineering technology coursework; designed to ISA competency requirements.', 60)],
    },
})

# ---------------------------------------------------------------------------------------------------- ETI1152C
eti1152c = (
    '<h2>Course Description</h2>'
    '<p><strong>ETI1152C Mechanical Measurement and Instrumentation</strong> is a first-year course in '
    '<strong>dimensional measurement for manufacturing</strong>. Only Miami Dade College offers it in Florida&rsquo;s '
    'public colleges and universities, at 3 credits. Miami Dade&rsquo;s course competencies (' +
    a(MDC, 'updated Fall 2025') + ') describe it as follows:</p>'
    '<blockquote><em>&ldquo;This course provides the basic foundation for mechanical measurement techniques used in '
    'manufacturing environments. Students will learn to integrate the concepts, principles, and techniques of '
    'mechanical measurement with the use of various types of instruments including micrometers, verniers, '
    'calipers, gages, and other types of measuring equipment.&rdquo;</em></blockquote>'
    '<p>The C suffix marks a combined lecture and laboratory course, and the statewide title is '
    '<em>Metrology</em>, the science of measurement.</p>'
    '<p><strong>Same title, different course from ETM1010C.</strong> Sixteen Florida colleges teach ' +
    c('ETM1010C') + ' under the same title, <em>Mechanical Measurement and Instrumentation</em>. Miami Dade files '
    'its course under ETI (industrial engineering technology) and, by its competencies, teaches dimensional '
    'metrology: scales, verniers, micrometers, tolerances and geometric dimensioning and tolerancing. The ETM course '
    'at most colleges also covers process measurements such as pressure, temperature and flow. Check with the '
    'receiving college before treating one as the other.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>From Miami Dade&rsquo;s published competencies, a student who completes ETI1152C should be able to:</p>' + li([
        'Define the terms of measurement and metrology, and explain why measurement is essential to communication in '
        'industry, to inspection and to national and international trade.',
        'Define tolerance as applied to metrology, the basic symbols of geometric dimensioning and tolerancing '
        '(GD&amp;T), maximum and least material condition (MMC, LMC) and the types of geometric characteristic.',
        'Define precision, accuracy and reliability, and compare the English (U.S. customary) and metric systems.',
        'Use rules and graduated scales within their limits, and describe the error of measurement and the role of '
        'error in repeated measurement.',
        'Describe the relationship between scale divisions and discrimination, and select the instrument with the '
        'accuracy a task requires.',
        'Read vernier instruments and micrometers, and use them to measure parts, recognising positional (alignment) '
        'problems.',
        'Apply the appropriate safety measures when using measuring equipment.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>Commonly covered in courses of this kind; Miami Dade&rsquo;s competencies do not name them:</p>' + li([
        'Use dial indicators, height gages, gage blocks and go/no-go gages.',
        'Explain calibration and traceability to national standards (NIST).',
        'Apply basic statistics (mean, range, standard deviation) and gage repeatability and reproducibility to '
        'measurement data.',
        'Inspect a part against an engineering drawing and record the results.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Measurement, metrology and their role in industry and trade',
        'Tolerances and GD&amp;T basics',
        'Systems of measurement: precision, accuracy, reliability; English and metric',
        'Rules, scales and measurement error',
        'Vernier instruments and micrometers',
        'Safe use of measuring equipment',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'Comparators: dial indicators, gage blocks, fixed gages',
        'Calibration and traceability',
        'Measurement statistics and gage R&amp;R',
        'Inspection against drawings',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'A basic dimensional metrology kit: steel rule, vernier and dial calipers, outside micrometers, a dial '
        'indicator and gage blocks.',
        'NIST&rsquo;s ' + a(NIST_OWM, 'Office of Weights and Measures') + ' pages on SI and customary units.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Quality control inspectors, testers and samplers (SOC 51-9061)',
        'Machinists and CNC operators (SOC 51-4041, 51-9161)',
        'Calibration technologists and technicians (SOC 17-3028)',
        'Industrial engineering technologists and technicians (SOC 17-3026)',
    ]) +
    '<p>South Florida&rsquo;s aerospace, medical-device and precision manufacturers hire inspectors and machinists '
    'who need these skills.</p>'
    '<h2>Where to Learn More</h2>' + ul([
        'Miami Dade College&rsquo;s ' + a(MDC, 'ETI1152C course competencies') + ' (PDF).',
        'The same title in Florida under another number: ' + c('ETM1010C') + ' (16 colleges) and ' + c('ETM1010') +
        '. Other measurement courses: ' + c('ETI1151') + ' <em>Instrument Techniques and Measurement</em> (College of '
        'Central Florida) and ' + c('ETI2151C') + ' <em>Process Metrology</em> (Hillsborough College), which share '
        'the statewide title <em>Introduction to Metrology</em>.',
        'NIST&rsquo;s ' + a(NIST_METRO, 'metrology pages') + ' and ASQ&rsquo;s ' +
        a(ASQ_CCT, 'Certified Calibration Technician (CCT)') + ' page.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits'], [['Miami Dade College', 'Mechanical Measurement and Instrumentation',
                                                  '3']]) +
    '<p>Miami Dade does not publish contact hours or a prerequisite in its competencies; the 60 contact hours shown '
    'are derived from Florida&rsquo;s convention for a 3-credit combined lecture and laboratory (C) course.</p>' +
    ai('explaining how a vernier scale works, converting between inches and millimetres, or checking a tolerance '
       'stack',
       'they misread GD&amp;T symbols, invent instrument resolutions and cannot read a micrometer thimble for you',
       'the drawing, the instrument&rsquo;s own markings and a second measurement')
)
write('ETI1152C', {
    'title': 'Mechanical Measurement and Instrumentation',
    'html_content': eti1152c,
    'credits': 3,
    'contact_hours': 60,
    'prerequisites': (
        'None published in Miami Dade College\'s course competencies; check the current catalogue or programme '
        'sheet. Not the same course as ETM1010C despite the shared title.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Miami Dade College is the only carrier, at 3 credits.',
        'hours_source': 'derived',
        'derived_contact_hours': 60,
        'derivation': "Florida's convention of 60 contact hours for a 3-credit C course.",
        'offerings': [off('MDC', 'Miami Dade College', 'Mechanical Measurement and Instrumentation', 3,
                          'Dimensional metrology (competencies updated Fall 2025).')],
    },
})
