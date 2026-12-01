# -*- coding: utf-8 -*-
"""Batch 260: requested guides, part 1 (ETM3312, ETM1010, ETS2520C, ETM1352, OCE2001L).

    python scratchpad/b260_build.py      (run from Tools/)

Sources (read 2026-11-30):
  seminolestate.edu/catalog/courses/etm3312, etm3331c, ets1535c       Seminole State descriptions (b260_fetch.py)
  daytonastate.smartcatalogiq.com/.../etm1010/, .../etm4331/, .../eti1411/   Daytona State descriptions
  palmbeachstate.smartcatalogiq.com/.../ets-engineering/2000/ets2520c/        Palm Beach State description
  Coursedog caches (b259_cache.py)          FSCJ ETM1010C, ETS1520C, ETS1535C, ETS1352C, OCE2001, OCE2001L;
                                            NWFSC ETM1010C; FAU OCE2001
  SCNS flat file (b260_offer.py, b260_title.py)   carriers, titles and credits
  Outside links checked by fetching each page (b260_links.py).
"""
import io
import json

SSC = 'https://www.seminolestate.edu/catalog/courses/%s'
DSC = 'https://daytonastate.smartcatalogiq.com/en/2025-2026/college-catalog/course-descriptions/%s'
PBSC = 'https://palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/ets-engineering/2000/ets2520c/'
OCW_FLUIDS = 'https://ocw.mit.edu/courses/2-06-fluid-dynamics-spring-2013/'
OCW_CONTROL = 'https://ocw.mit.edu/courses/2-14-analysis-and-design-of-feedback-control-systems-spring-2014/'
NIST_METRO = 'https://www.nist.gov/metrology'
NIST_OWM = 'https://www.nist.gov/pml/owm'
ISA_CCST = 'https://www.isa.org/certification/ccst'
ASQ_CCT = 'https://www.asq.org/cert/calibration-technician'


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


INSTR_AI = (
    '<h2>AI Integration (Optional)</h2>'
    '<p>General-purpose AI assistants are useful in this subject for explaining a sensor principle in other words, '
    'checking a unit conversion, or drafting a lab report outline. They are poor at the part the course grades: '
    'they cannot see the instrument in front of you, they will state a transmitter range or a calibration point '
    'with confidence when the data sheet says something else, and they routinely mix up gauge and absolute pressure '
    'or 4&ndash;20 mA scaling arithmetic. Treat any number an AI gives you as a claim to check against the '
    'manufacturer&rsquo;s data sheet, the calibration standard and your own measurement. Use of AI on graded work '
    'follows your instructor&rsquo;s policy.</p>')

# ---------------------------------------------------------------------------------------------------- ETM3312
etm3312 = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>Seminole State College of '
    'Florida</em> offers ETM3312 in Florida&rsquo;s public colleges and universities, and it publishes a '
    'one-sentence description. This guide sets out what the record shows and what a course of this kind commonly '
    'covers. Check the college&rsquo;s syllabus before relying on it.</div>'
    '<p><strong>ETM3312 Applied Fluid Mechanics</strong> is an upper-division (3000-level) engineering technology '
    'course in fluid mechanics. Seminole State College carries it at 3 credits, typically in the spring, and '
    'describes it as follows (' + a(SSC % 'etm3312', 'Seminole State catalogue') + '):</p>'
    '<blockquote><em>&ldquo;This course deals with fluid properties, fluid statics, buoyancy and stability, flow '
    'of fluids in pipes and open channels, flow measurement and forces due to fluids in motion.&rdquo;</em> '
    'Prerequisite: ETG 2502 or EGN 2312.</blockquote>'
    '<p>The prerequisite is statics (' + c('ETG2502') + ' in engineering technology or ' + c('EGN2312') +
    ' in engineering), so the course is the applied, algebra-and-calculus-light treatment of fluids that an '
    'engineering technology baccalaureate uses, rather than the calculus-based ' + c('EGN3353C') + ' an '
    'engineering major takes. The statewide title is <em>Applied Fluid Mechanics</em>, the same as Seminole '
    'State&rsquo;s. Its description is word for word the statewide description of the lower-division ' +
    c('ETM2310C') + ' <em>Fluid Mechanics I</em>, so expect the same ground covered at upper-division level.</p>'
    '<p>Seminole State also teaches a combined course, ' + c('ETM3331C') + ' <em>Applied Thermodynamics and Fluid '
    'Mechanics</em>, with the same prerequisite. Check which of the two your programme requires: they are not the '
    'same course, and ETM3312 spends the whole term on fluids.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>From the published description, a student who completes ETM3312 should be able to:</p>' + li([
        'Describe the properties of fluids (density, specific weight, viscosity, pressure) and work in both SI and '
        'U.S. customary units.',
        'Calculate pressure at depth and the hydrostatic forces on plane and curved submerged surfaces.',
        'Apply the principles of <strong>buoyancy and stability</strong> to floating and submerged bodies.',
        'Analyse flow in pipes using continuity and the energy (Bernoulli) equation, including friction and minor '
        'losses.',
        'Analyse uniform flow in <strong>open channels</strong>.',
        'Select and use devices for <strong>flow measurement</strong> (for example venturi, orifice and nozzle '
        'meters, pitot tubes, weirs).',
        'Calculate the <strong>forces due to fluids in motion</strong> using the momentum (impulse-momentum) '
        'principle.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>Commonly covered in courses of this kind; Seminole State&rsquo;s description does not name them:</p>' + li([
        'Size pumps and read pump performance curves; compute net positive suction head.',
        'Analyse series and parallel pipe systems.',
        'Estimate drag and lift on bodies in a moving fluid.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Fluid properties and units',
        'Fluid statics: pressure, manometers, forces on submerged surfaces',
        'Buoyancy and stability',
        'Continuity and the energy equation; flow in pipes, friction factor, minor losses',
        'Flow in open channels',
        'Flow measurement',
        'Forces due to fluids in motion (momentum principle)',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'Pump selection and system curves',
        'Pipe networks',
        'Drag and lift',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Textbooks of the applied kind, such as Mott and Untener, <em>Applied Fluid Mechanics</em> (Pearson). '
        'Seminole State lists this book for its related course ETM3331C; check the ETM3312 section&rsquo;s own '
        'textbook listing on the college&rsquo;s course page.',
        'A scientific calculator and a spreadsheet for pipe-flow and friction-factor iteration.',
        'Moody diagram and standard pipe dimension tables.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Mechanical engineering technologists and technicians (SOC 17-3027)',
        'Civil engineering technologists and technicians (SOC 17-3022), particularly in water, stormwater and '
        'drainage work',
        'Industrial and facilities technicians who work with pumping, piping and hydraulic systems',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'Seminole State&rsquo;s catalogue entries: ' + a(SSC % 'etm3312', 'ETM3312 Applied Fluid Mechanics') +
        ' and ' + a(SSC % 'etm3331c', 'ETM3331C Applied Thermodynamics and Fluid Mechanics') + '.',
        'The same subject in Florida under other numbers: ' + c('ETM4331') + ' <em>Applied Fluid Mechanics</em> at '
        'Daytona State College (fluid statics, ideal flow, continuity, momentum, energy, pipe flow; ' +

        a(DSC % 'etm-engineering-tech-mech/4000/etm4331/', 'catalogue') + '); ' + c('ETM2310C') + ' and ' +
        c('ETM3311C') + ' <em>Fluid Mechanics I and II</em> at Florida A&amp;M University; and the engineering '
        'course ' + c('EGN3353C') + ' <em>Fluid Mechanics</em>.',
        'Free open material: MIT OpenCourseWare ' + a(OCW_FLUIDS, '2.06 Fluid Dynamics (Spring 2013)') +
        ', an undergraduate engineering course covering pressure, hydrostatics, buoyancy, control volumes and '
        'conservation of mass and momentum. It is calculus-based and goes further than ETM3312; a similar course, '
        'not an equivalent for transfer.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Terms', 'Prerequisite'], [
        ['Seminole State College of Florida', 'Applied Fluid Mechanics', '3', 'Spring',
         'ETG 2502 or EGN 2312 (Statics)']]) +
    '<p>Seminole State does not publish contact hours; the 45 shown are derived from Florida&rsquo;s convention '
    'of 15 per credit for a lecture course (no C or L suffix).</p>'
    '<h3>Transfer</h3>'
    '<p>Engineering technology fluid mechanics does not normally substitute for an engineering programme&rsquo;s '
    'fluid mechanics (EGN3353C or a mechanical or civil engineering fluids course), which assumes calculus and '
    'differential equations. A student moving from engineering technology into an engineering degree should '
    'expect to take the engineering course.</p>' + INSTR_AI.replace(
        'explaining a sensor principle in other words, checking a unit conversion, or drafting a lab report outline. '
        'They are poor at the part the course grades: they cannot see the instrument in front of you, they will '
        'state a transmitter range or a calibration point with confidence when the data sheet says something else, '
        'and they routinely mix up gauge and absolute pressure or 4&ndash;20 mA scaling arithmetic.',
        'explaining a concept in other words, checking a unit conversion, or setting up a friction-factor '
        'iteration in a spreadsheet. They are unreliable at the part the course grades: they mix up gauge and '
        'absolute pressure, drop the minor losses, misread the Moody diagram, and give a confident head loss in '
        'the wrong units.').replace(
        'the manufacturer&rsquo;s data sheet, the calibration standard and your own measurement',
        'your own free-body or control-volume sketch and a hand calculation')
)
write('ETM3312', {
    'title': 'Applied Fluid Mechanics',
    'html_content': etm3312,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'Seminole State: ETG 2502 or EGN 2312 (Statics). College algebra and trigonometry are assumed. An '
        'engineering technology course: it does not normally replace an engineering fluid mechanics course such '
        'as EGN3353C. Seminole State also has ETM3331C (thermodynamics and fluids combined); check which your '
        'programme requires.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Seminole State College of Florida is the only carrier, at 3 credits.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "Florida's convention of 15 contact hours per credit for a lecture course.",
        'offerings': [off('SSCF', 'Seminole State College of Florida', 'Applied Fluid Mechanics', 3,
                          'Spring. Prerequisite ETG 2502 or EGN 2312.')],
    },
})

# ---------------------------------------------------------------------------------------------------- ETM1010
etm1010_rows = [
    ['Daytona State College', 'Mechanical Measurement and Instrumentation', '3', 'ETM1010'],
    ['Pasco-Hernando State College', 'Mechanical Measurement &amp; Instrumentation', '3', 'ETM1010'],
    ['Pensacola State College', 'Mechanical Measurement and Instrumentation', '3', 'ETM1010'],
]
etm1010c_rows = [
    ['Broward College', 'Measurement and Instrumentation', '3'],
    ['Chipola College', 'Mechanical Measurement and Instrumentation', '3'],
    ['Eastern Florida State College', 'Mechanical Measurement', '1'],
    ['Hillsborough College', 'Mechanical Measurement and Instrumentation', '3'],
    ['Lake-Sumter State College', 'Mechanical Measurement and Instrumentation', '3'],
    ['North Florida College', 'Mechanical Measurement and Instrumentation', '3'],
    ['Northwest Florida State College', 'Mechanical Measurement and Instrumentation', '3 (2 lecture + 2 lab hours a week)'],
    ['Palm Beach State College', 'Mechanical Measurements &amp; Instruments', '3'],
    ['Polk State College', 'Mechanical Measurements &amp; Instrumentation', '3'],
    ['Santa Fe College', 'Mechanical Measurement and Instrumentation', '3'],
    ['South Florida State College', 'Mechanical Measurement and Instrumentation', '3'],
    ['St. Johns River State College', 'Mechanical Measurement and Instrumentation', '3'],
    ['St. Petersburg College', 'Mechanical Measurement', '3'],
    ['Seminole State College of Florida', 'Mechanical Measurement and Instrumentation', '3'],
    ['State College of Florida, Manatee-Sarasota', 'Mechanical Measurements &amp; Instrumentation', '3'],
    ['Tallahassee State College', 'Mechanical Measurement and Instrumentation (recorded as &ldquo;Mechanical Management&rdquo;)', '3'],
]
etm1010 = (
    '<h2>Course Description</h2>'
    '<p><strong>ETM1010 Mechanical Measurement and Instrumentation</strong> is the first measurement course of '
    'Florida&rsquo;s Engineering Technology A.S. degree and its technical certificates: how to measure a part or a '
    'circuit correctly, with the right instrument, and how to say how good the measurement is. Three Florida public '
    'colleges carry it under this unsuffixed number, all at 3 credits: Daytona State, Pasco-Hernando State and '
    'Pensacola State.</p>'
    '<p>Daytona State describes it this way (' +
    a(DSC % 'etm-engineering-tech-mech/1000/etm1010/', 'catalogue') + '):</p>'
    '<blockquote><em>&ldquo;This course provides the basic foundation for both mechanical and electronic '
    'measurement techniques used in manufacturing environments. The course will integrate the concepts, '
    'principles, and techniques of mechanical measurement with the use of various types of instruments including '
    'micrometers, verniers, calipers, gages, and other types of measuring equipment. The course will also introduce '
    'the student to the basic measurement techniques employing electronic test equipment including the operation '
    'and usage of digital multimeters, function generators, and oscilloscopes.&rdquo;</em></blockquote>'
    '<h3>One course, filed under two numbers</h3>'
    '<p>Sixteen other public colleges teach the same course as ' + c('ETM1010C') + ', with a C suffix for its '
    'combined lecture and laboratory. Both numbers carry the same statewide title, and no college carries both. '
    'Northwest Florida State&rsquo;s ETM1010C description is almost word for word Daytona State&rsquo;s ETM1010, '
    'which is what the two numbers are: one course, filed two ways. The work is hands-on under either number. The '
    'suffix is a filing choice; the outcomes are the same and the credit transfers as the same course.</p>'
    '<p>Some colleges lean the second half of the course toward <strong>process instruments</strong> (pressure, '
    'flow, level and temperature) rather than electronic test equipment. Florida State College at Jacksonville&rsquo;s '
    'ETM1010C, for example, uses &ldquo;instrumentation measuring devices used to control pressure, flow, level, '
    'and temperature&rdquo;. Ask which emphasis your section has.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Explain accuracy, precision, resolution, repeatability and measurement error, and report a measurement '
        'with an appropriate number of significant figures.',
        'Measure parts with steel rules, vernier and dial calipers, micrometers, height gages and dial indicators, '
        'and read each to its resolution.',
        'Convert between U.S. customary and SI units.',
        'Read dimensions and tolerances on an engineering drawing and decide whether a measured part conforms.',
        'Measure voltage, current and resistance with a digital multimeter.',
        'Set up a function generator and display and measure a waveform (amplitude, period, frequency) on an '
        'oscilloscope.',
        'Care for, store and check precision instruments, and explain why calibration is traceable to national '
        'standards.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Use gage blocks, surface plates, sine bars and optical comparators.',
        'Read basic geometric dimensioning and tolerancing (GD&amp;T) symbols.',
        'Describe sensors for pressure, flow, level and temperature and how a transmitter reports them.',
        'Summarise repeated measurements with a mean, a standard deviation and a control chart.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Measurement concepts and error; significant figures; units and conversion',
        'Linear measurement: rules, calipers, micrometers, height gages, dial indicators',
        'Engineering drawings, tolerances and inspection',
        'Calibration, traceability and the care of instruments',
        'Electronic test equipment: multimeter, function generator, oscilloscope',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'Comparison measurement: gage blocks, surface plate work, sine bars, optical comparators',
        'GD&amp;T basics',
        'Process measurement: pressure, flow, level, temperature',
        'Statistical summaries of measurement data',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Precision hand instruments: calipers, outside micrometers, dial indicators, height gage, gage blocks, surface '
        'plate.',
        'Bench electronic equipment: digital multimeter, function generator, oscilloscope.',
        'A metrology or measurement textbook chosen by the college, and instrument manufacturers&rsquo; manuals.',
        'NIST&rsquo;s ' + a(NIST_METRO, 'metrology pages') + ' on dimensional, electrical and other measurement.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Quality control inspectors (SOC 51-9061)',
        'Calibration technologists and technicians (SOC 17-3028)',
        'Mechanical, electro-mechanical and industrial engineering technicians (SOC 17-3027, 17-3024, 17-3026)',
        'Machinists and CNC operators who inspect their own work',
        'Florida employers include aerospace and defence manufacturers on the Space Coast and in Central Florida, '
        'medical device makers, and the plants the colleges&rsquo; advanced manufacturing programmes serve.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>'
    '<p><strong>All three carriers of ETM1010 give it 3 credits.</strong> None publishes contact hours; the 45 '
    'shown are derived from Florida&rsquo;s convention for a course without a C or L suffix. The same course as '
    'ETM1010C is published at 60 contact hours by Florida State College at Jacksonville and at 4 hours a week (2 '
    'lecture, 2 laboratory) by Northwest Florida State, so expect laboratory time whichever number you register '
    'for.</p>' +
    table(['Institution', 'Title', 'Credits', 'Number'], etm1010_rows) +
    '<p>The same course as ETM1010C:</p>' +
    table(['Institution', 'Title', 'Credits'], etm1010c_rows) +
    '<p>Credits as recorded in the Statewide Course Numbering System. ⚠ Eastern Florida State records ETM1010C at '
    '<strong>1 credit</strong> under the title <em>Mechanical Measurement</em>; check its catalogue before '
    'counting it as the 3-credit course.</p>'
    '<h3>Certifications this course prepares for</h3>' + ul([
        'ASQ ' + a(ASQ_CCT, 'Certified Calibration Technician (CCT)') + ' and Certified Quality Inspector (CQI), '
        'later in a career; both require work experience.',
        'The measurement portions of manufacturing credentials such as the MSSC Certified Production Technician '
        'and NIMS measurement credentials, where a programme offers them.',
    ]) + INSTR_AI
)
write('ETM1010', {
    'title': 'Mechanical Measurement and Instrumentation',
    'html_content': etm1010,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'None at Daytona State. Basic algebra and comfort with decimals and fractions help. The same course is '
        'numbered ETM1010C at sixteen other Florida colleges; the two numbers have the same outcomes and transfer as '
        'the same course. Expect hands-on laboratory work under either number.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Daytona State, Pasco-Hernando State and Pensacola State carry ETM1010 at 3 credits; sixteen '
                   'other public colleges teach the same course as ETM1010C.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "Florida's convention of 15 contact hours per credit for a course with no C or L suffix. "
                      'FSCJ publishes 60 for ETM1010C.',
        'offerings': [
            off('DSC', 'Daytona State College', 'Mechanical Measurement and Instrumentation', 3, 'Spring, Summer.'),
            off('PHSC', 'Pasco-Hernando State College', 'Mechanical Measurement & Instrumentation', 3),
            off('PESC', 'Pensacola State College', 'Mechanical Measurement and Instrumentation', 3),
        ],
    },
})

# ---------------------------------------------------------------------------------------------------- ETS2520C
ets2520c = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>Palm Beach State '
    'College</em> offers ETS2520C in Florida&rsquo;s public colleges and universities, and it publishes a short '
    'description. This guide sets out what the record shows and what a course of this kind commonly covers. Check '
    'the college&rsquo;s syllabus before relying on it.</div>'
    '<p><strong>ETS2520C Process Measurement Fundamentals</strong> is a second-year engineering technology course '
    'on the measurements made in industrial control loops. Palm Beach State College carries it at 3 credits in its '
    'A.S. programme and describes it as follows (' + a(PBSC, 'catalogue') + '):</p>'
    '<blockquote><em>&ldquo;This course teaches the typical measurements made in industrial measurement and '
    'control loops. The basic physics involved in the measurements is covered, as well as the common types of '
    'sensors used in industry. Temperature, pressure, flow, level, strain, force, acceleration, displacement and '
    'analytical measurement theory is emphasized.&rdquo;</em> Prerequisite: EET1215C or EET1084C, with a grade of C '
    'or higher.</blockquote>'
    '<p>The C suffix marks a combined lecture and laboratory course. The statewide title is <em>Instrumentation '
    'Fundamentals</em>, the same title the state gives the first-year ' + c('ETS1520') + '/' + c('ETS1520C') +
    '; Palm Beach State&rsquo;s version sits later in the programme, after an electronics course.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>From the published description, a student who completes ETS2520C should be able to:</p>' + li([
        'Describe the parts of an industrial measurement and control loop (sensor, transmitter, controller, final '
        'element) and the role of the measurement in it.',
        'Explain the physics behind the common industrial measurements: temperature, pressure, flow, level, strain, '
        'force, acceleration and displacement.',
        'Identify the common sensor types for each measurement and state where each is suited and where it fails.',
        'Explain the principles of analytical measurement (for example pH, conductivity, dissolved oxygen).',
        'Connect, read and check sensors and transmitters in the laboratory.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>Commonly covered in courses of this kind; Palm Beach State&rsquo;s description does not name them:</p>' + li([
        'Scale a 4&ndash;20 mA signal to engineering units and back.',
        'Calibrate a transmitter against a reference (zero and span; as-found and as-left).',
        'Read instrument tags and loops on a piping and instrumentation diagram (ISA-5.1 symbols).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Measurement and control loops',
        'Temperature: thermocouples, RTDs, thermistors',
        'Pressure: gauge, absolute, differential; pressure elements and transmitters',
        'Flow: differential-pressure, magnetic, vortex, Coriolis and other meters',
        'Level: hydrostatic, float, ultrasonic, radar and other methods',
        'Strain, force, acceleration and displacement sensors',
        'Analytical measurement',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'Signal standards and scaling (4&ndash;20 mA, HART)',
        'Calibration practice and documentation',
        'P&amp;ID symbols and loop diagrams',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Process instrumentation trainers, transmitters and calibrators in the college laboratory.',
        'An industrial instrumentation textbook chosen by the college, and manufacturers&rsquo; data sheets.',
        'ISA standards and the ' + a(ISA_CCST, 'ISA Certified Control Systems Technician') + ' body of knowledge as '
        'a map of what the field expects.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Instrumentation and control technicians (in SOC 17-3023 and 17-3024, and 49-2094 for repair work)',
        'Calibration technologists and technicians (SOC 17-3028)',
        'Florida employers include power generation, water and wastewater utilities, phosphate and chemical '
        'processing, food and beverage plants, and pharmaceutical and medical manufacturing.',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'Palm Beach State&rsquo;s ' + a(PBSC, 'catalogue entry for ETS2520C') + '.',
        'The same subject in Florida under other numbers: ' + c('ETS2520') + ' at Indian River State College, the '
        'first-year ' + c('ETS1520') + ' and ' + c('ETS1520C') + ' <em>Instrumentation Fundamentals</em>, and the '
        'process-control follow-on ' + c('ETS1535') + '/' + c('ETS1535C') + '.',
        'The ' + a(ISA_CCST, 'ISA Certified Control Systems Technician (CCST)') + ' page, which lists the body of '
        'knowledge for instrumentation technicians.',
        'NIST&rsquo;s ' + a(NIST_METRO, 'metrology pages') + ' (temperature, pressure, flow and other measurement '
        'science).',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Prerequisite'], [
        ['Palm Beach State College', 'Process Measurement Fundamentals (A.S.)', '3',
         'EET1215C or EET1084C, grade C or higher']]) +
    '<p>Palm Beach State does not publish contact hours; the 60 shown are derived from Florida&rsquo;s convention '
    'for a 3-credit combined lecture and laboratory (C) course.</p>'
    '<h3>The same course without the C at Indian River State</h3>'
    '<p>Indian River State College carries ' + c('ETS2520') + ' at 3 credits. Its 2025&ndash;26 catalogue titles it '
    '<em>Process Measurement Fundamentals</em>, as Palm Beach State does (the state record still shows an older '
    'title, <em>Process Management Fundamentals</em>), and describes the same subject: the physics of industrial '
    'measurements and the common sensors, emphasising pressure, temperature, flow, level and analytical measurement, '
    'with students performing those measurements; its prerequisite is EET 1025C (' +
    a('https://irsc.smartcatalogiq.com/en/2025-2026/catalog/courses/ets-engineering-technology/2000/ets-2520',
      'IRSC catalogue') + '). The two are one course filed under two numbers.</p>' + INSTR_AI
)
write('ETS2520C', {
    'title': 'Process Measurement Fundamentals',
    'html_content': ets2520c,
    'credits': 3,
    'contact_hours': 60,
    'prerequisites': (
        'Palm Beach State: EET1215C or EET1084C (an introductory electronics course), grade C or higher. Combined '
        'lecture and laboratory.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Palm Beach State College is the only carrier of ETS2520C, at 3 credits.',
        'hours_source': 'derived',
        'derived_contact_hours': 60,
        'derivation': "Florida's convention of 60 contact hours for a 3-credit C course.",
        'offerings': [off('PBSC', 'Palm Beach State College', 'Process Measurement Fundamentals', 3,
                          'A.S. Prerequisite EET1215C or EET1084C, grade C or higher.')],
    },
})

# ---------------------------------------------------------------------------------------------------- ETM1352
etm1352 = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-warning"><strong>No public carrier.</strong> No Florida public college or university '
    'offers ETM1352. The only institution that records the number is a private university. This page names the '
    'public courses that teach an introduction to manufacturing, so that a student can find one.</div>'
    '<p><strong>ETM1352 Introduction to Manufacturing</strong> (3 credits) appears in the Statewide Course '
    'Numbering System under that title, carried only by Florida National University, a private institution. This '
    'site covers Florida&rsquo;s public colleges and universities, so it does not describe the private '
    'course.</p>'
    '<p>Florida&rsquo;s public colleges teach the subject under other numbers. The two most common are:</p>' + ul([
        c('ETI1420') + ' and ' + c('ETI1420C') + ' <em>Manufacturing Processes and Materials</em> (statewide '
        '<em>Engineering Materials and Processes</em>), at thirteen public colleges between them, the usual first '
        'manufacturing course in the Engineering Technology A.S.',
        c('ETI1411') + ', which Pasco-Hernando State titles <em>Introduction to Manufacturing</em> and Daytona '
        'State <em>Survey of Manufacturing Processes</em>: &ldquo;an overview of all the standard manufacturing '
        'methods used in industrial production including casting methods, imaging and coating methods, molding, '
        'forming, machining, and joining&rdquo; (' + a(DSC % 'eti-engineering-tech-indust/1000/eti1411/',
                                                         'Daytona State catalogue') + ').',
    ]) +
    '<p>Others: ' + c('ETI2411') + ', which Santa Fe College titles <em>Introduction to Manufacturing</em>; and ' +
    c('ETS1352C') + ' <em>Introduction to Manufacturing Processes</em> at Florida State College at Jacksonville '
    '(measurement, layout and inspection, machine tools, metallurgy, welding, shop math and blueprint reading, with '
    'hands-on work; 60 contact hours).</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>What an introduction to manufacturing commonly covers, drawn from the public courses above (not from the '
    'private course):</p>' + li([
        'Describe the main families of manufacturing processes: casting, forming, machining, joining, molding and '
        'finishing.',
        'Relate a process to the materials it suits and to the properties of the part it produces.',
        'Read a basic engineering drawing and measure a part against it.',
        'Describe how a production operation is organised for quality, safety and cost.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Materials and their properties',
        'Casting, forming and molding',
        'Machining and CNC',
        'Joining, including welding',
        'Measurement, inspection and quality',
        'Safety in the manufacturing workplace',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'The public courses on this site: ' + c('ETI1420') + ', ' + c('ETI1420C') + ', ' + c('ETI1411') + ', ' +
        c('ETI2411') + ' and ' + c('ETS1352C') + '.',
        'NIST&rsquo;s ' + a(NIST_METRO, 'metrology pages') + ' for the measurement and quality side of '
        'manufacturing.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Transfer</h3>'
    '<p>A course number at a private institution is matched by the receiving college like any other SCNS number, '
    'but this guide cannot say what the private course covered. A student bringing ETM1352 to a public college '
    'should take the syllabus to the engineering technology department and ask which of the courses above it '
    'stands in for.</p>'
)
write('ETM1352', {
    'title': 'Introduction to Manufacturing',
    'html_content': etm1352,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'No Florida public institution offers ETM1352. Public colleges teach the subject as ETI1420/ETI1420C '
        '(Manufacturing Processes and Materials), ETI1411, ETI2411 or ETS1352C; check the prerequisites of the one '
        'you take.'),
    'version': '1.0',
})
