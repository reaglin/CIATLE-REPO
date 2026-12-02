# -*- coding: utf-8 -*-
"""Batch 274: EET2515C, EET2527C, ETI2843C, ETI1486C, EET2271C (scheduled request check).

    python scratchpad/b274_build.py      (run from Tools/)

Sources read 2026-12-02:
  SCNS flat file (b270_look.py): EET2515C IRSC 3 (eff. 2026-08-15); EET2527C IRSC 3 (eff. 2026-08-15); ETI2843C VC 3
      (eff. 2025-07-02); ETI1486C VC 3 (eff. 2023-09-19); EET2271C FSCJ 3 (eff. 2024-08-02). No bare twins carried.
  docs/All_StatewideInventory.xlsx (b271_inv.py): descriptions, prerequisites, outcomes and texts for all five.
  Indian River smartcatalogiq .../eet-electronic-engineering-technology/2000/eet-2515c and eet-2527c: description,
      3 credits, prerequisite EET 1025C grade C; no contact hours published.
  Valencia 2026-27 catalogue ETI page: ETI 1486C 3 cr, 3 contact + 1 lab (title only, no description); ETI 2843C 3 cr,
      3 contact + 1 lab, prereq EET 1084C and ETI 1701, $50 special fee.
  FSCJ catalog.fscj.edu/courses/1223981 (EET 2271C: 3 cr, 4 contact hours a week, lecture/lab combination, A.S.) and
      1223951 (CAI 2100C Machine Learning Foundations); Coursedog outline (b273_fscj.py): 9+6+6+18+3+3+15 = 60 h.
  VCCS ELE 141, ELE 211, ELE 148, ELE 225, ELE 156, ELE 159, ETR 246 course pages; MIT OCW 6.685 and 6.0002; OSHA
      1910.147, 1910.178 and powered-industrial-trucks; MHI home page (b274_links.py).
  O*NET (b274_links.py): 49-2092 $56,210 avg (3-4%); 49-9041 $64,520 much faster; 17-3024.01 $73,900 avg;
      49-2095 $103,020 much faster; 51-8013 $102,040 decline; 43-5071 $45,260 decline; 53-7051 $46,420 slower;
      17-3023 $78,190 slower; 15-2051 $120,230 much faster; 49-2094 $74,090 little or no change; 47-2111 $63,190 much
      faster; 49-9071 $49,590 avg (2025 medians, 2025-35 outlooks).
"""
import sys

sys.path.insert(0, 'scratchpad')
from b262_common import li, ul, a, c, write, off, table  # noqa: E402

ON = 'https://www.onetonline.org/link/summary/'
VCCS = 'https://courses.vccs.edu/courses/'
IRSC_EET = 'https://irsc.smartcatalogiq.com/en/current/catalog/courses/eet-electronic-engineering-technology/2000/'
VC_ETI = 'https://catalog.valenciacollege.edu/coursedescriptions/coursesoffered/eti/'
FSCJ = 'https://catalog.fscj.edu/courses/'
LOTO = 'https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147'
PIT = 'https://www.osha.gov/powered-industrial-trucks'
PIT_STD = 'https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178'
MIT_MACH = 'https://ocw.mit.edu/courses/6-685-electric-machines-fall-2013/'
MIT_DS = 'https://ocw.mit.edu/courses/6-0002-introduction-to-computational-thinking-and-data-science-fall-2016/'
MHI = 'https://www.mhi.org/'


def onet(soc, name, text):
    return '%s (O*NET %s): %s' % (name, a(ON + soc, soc[:7]), text)


def note(text, title='One college.'):
    return '<div class="alert alert-info"><strong>%s</strong> %s</div>' % (title, text)


def box(text, title='Limited information.'):
    return '<div class="alert alert-warning"><strong>%s</strong> %s</div>' % (title, text)


def ai(text):
    return '<h2>AI Integration (Optional)</h2><p>' + text + ' Follow your instructor&rsquo;s policy on AI use.</p>'


def otable(rows):
    return table(['Institution', 'Its title', 'Credits', 'Contact hours'], rows)


MOTREP = onet('49-2092.00', 'Electric motor, power tool and related repairers', 'median $56,210 (2025); average growth '
              '(3&ndash;4%) to 2035.')
MECH = onet('49-9041.00', 'Industrial machinery mechanics', 'median $64,520 (2025); much faster than average growth (7% '
            'or more) to 2035.')
EREP = onet('49-2094.00', 'Electrical and electronics repairers, commercial and industrial equipment', 'median $74,090 '
            '(2025); little or no change in employment to 2035.')
POWERHOUSE = onet('49-2095.00', 'Electrical and electronics repairers, powerhouse, substation and relay', 'inspect, test, '
                  'repair and maintain equipment in generating stations and substations. Median $103,020 (2025); much '
                  'faster than average growth (7% or more) to 2035.')
PLANTOP = onet('51-8013.00', 'Power plant operators', 'median $102,040 (2025); O*NET projects a decline (&minus;1% or '
               'lower) to 2035.')
ELEC = onet('47-2111.00', 'Electricians', 'including industrial and control electricians. Median $63,190 (2025); much '
            'faster than average growth (7% or more) to 2035.')
ROBOT = onet('17-3024.01', 'Robotics technicians', 'median $73,900 (2025); average growth (3&ndash;4%) to 2035.')
EETT = onet('17-3023.00', 'Electrical and electronic engineering technicians', 'median $78,190 (2025); slower than '
            'average growth (1&ndash;2%) to 2035.')
MAINT = onet('49-9071.00', 'Maintenance and repair workers, general', 'median $49,590 (2025); average growth '
             '(3&ndash;4%) to 2035, with about 148,700 openings a year.')

MOTOR_TWINS = ('Motors and Controls is taught in Florida under several numbers: %s (Valencia), %s and %s, and %s and %s. '
               'Electric machines at university level are %s.' % (c('ETI2843C'), c('ETI1843'), c('ETI1843C'),
                                                                   c('ETS1511'), c('ETS1511C'), c('EEL4205')))
IRSC_HOURS = ('Indian River publishes the credit (3) but not the weekly hours. Florida&rsquo;s convention for a 3-credit '
              '<code>C</code> (lecture and laboratory) course is <strong>60 contact hours</strong>; that derived figure '
              'is used here. Check the class schedule for the actual meeting pattern.')

# ================================================================ EET2515C
html = (
    '<h2>Course Description</h2>' +
    note('Only Indian River State College carries EET2515C in Florida&rsquo;s public colleges and universities. It was '
         'added to the statewide numbering system for 2026&ndash;27 (effective August 2026). This guide follows Indian '
         'River&rsquo;s description and its statewide course record.') +
    '<p>Indian River describes the course this way: &ldquo;students learn how to analyze, troubleshoot, and repair '
    'rotating electric machinery, emphasizing industrial applications. Students learn terminology specific to motors, '
    'generators, and transformers, electromechanical device theory, circuits connecting electromechanical devices to '
    'voltage sources and loads, and how to apply mathematical analysis to determine quantitative circuit functioning in '
    'terms of voltage, current, and power.&rdquo;</p>'
    '<p>It is a technician&rsquo;s machines course: the theory is there to support installation, testing and repair. '
    'It follows ' + c('EET1025C') + ' (AC Circuits), which it requires with a grade of C or higher, so students arrive '
    'able to work with phasors, power factor and three-phase circuits. Its companion at Indian River is ' +
    c('EET2527C') + ' (Motor Starters, Controllers, and Breakers), which takes the same prerequisite and moves from the '
    'machine to the equipment that starts, controls and protects it.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From Indian River&rsquo;s statewide course record:</p>' + li([
        'List the characteristics of DC series, shunt and compound motors and generators.',
        'Define the main functional elements of AC single-phase and polyphase motors.',
        'State the basic principles of generator theory and the properties of the magnetic field in a generator.',
        'Explain each component of a generator, how the components interrelate, and the function of each.',
        'Interpret circuits connecting electromechanical devices to voltage sources and loads.',
        'Determine the voltage, current and power in motor and generator circuits.',
        'Install and operate DC and AC motors.',
        'List and explain the relevant IEEE, NEMA and ANSI codes.',
        'Troubleshoot and repair motors, generators and their component parts.',
    ]) + '<h3>Optional Outcomes</h3><p>What a course of this kind commonly adds; check the syllabus:</p>' + li([
        'Read a NEMA motor nameplate (voltage, full-load current, service factor, insulation class, design letter, frame) '
        'and use it to select or replace a motor.',
        'Test winding insulation with a megohmmeter and interpret the readings.',
        'Calculate slip, synchronous speed, torque and efficiency for an induction motor.',
        'Connect dual-voltage and wye/delta three-phase motors and reverse their rotation.',
        'Describe single-phase transformer and three-phase transformer connections and their ratings.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Magnetism, electromagnetic induction and force on a conductor', 'DC generators: construction, excitation, '
        'voltage regulation', 'DC motors: series, shunt and compound; speed and torque characteristics',
        'AC generators (alternators) and their magnetic field', 'Single-phase motors and their starting methods',
        'Three-phase induction and synchronous motors', 'Transformers as electromechanical devices',
        'Connections to sources and loads; voltage, current and power calculations', 'IEEE, NEMA and ANSI standards',
        'Installation, testing, troubleshooting and repair']) + '<h3>Optional Topics</h3>' + li([
        'Motor nameplates and NEMA design letters', 'Insulation resistance and winding tests', 'Bearings, alignment '
        'and mechanical failure', 'Variable-frequency drives as a load on the motor', 'Generator paralleling and '
        'synchronising']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Indian River&rsquo;s listed text: <em>Motors</em> (American Technical Publishers, ISBN 978-0826919755).',
        'Laboratory: DC and AC motors and generators, transformers, a dynamometer or loading bench, digital multimeters, '
        'clamp-on ammeters, a megohmmeter and a tachometer.',
        'NEMA MG 1 (motors and generators) and the IEEE and ANSI standards the course names.',
        'Electrical safety: OSHA&rsquo;s ' + a(LOTO, 'lockout/tagout standard, 29 CFR 1910.147') + ', which governs '
        'work on machines that can be energised.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([MOTREP, EREP, POWERHOUSE, MECH, ELEC,
                                     'In Florida: utilities and power generation, water and wastewater plants, '
                                     'manufacturing plants, ports and the space industry all keep motor and generator '
                                     'maintenance staff.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(IRSC_EET + 'eet-2515c', 'Indian River&rsquo;s catalogue entry for EET 2515C') + '.',
        'In Florida: ' + MOTOR_TWINS,
        'A similar course outside Florida, not an equivalent for transfer: ' + a(VCCS + 'ELE141-DCandACMachines',
                                                                                 'Virginia&rsquo;s ELE 141 D.C. and A.C. Machines') + ' and ' +
        a(VCCS + 'ELE211-ElectricalMachinesI', 'ELE 211 Electrical Machines I') + '.',
        'Free and deeper: ' + a(MIT_MACH, 'MIT OpenCourseWare 6.685 Electric Machines') + ' (graduate engineering level; '
        'useful for the theory behind the equivalent circuits).',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Indian River State College', 'Motors and Generators', '3', 'not published (60 derived)']]) +
    '<p>' + IRSC_HOURS + '</p>'
    '<h3>Prerequisite</h3><p>' + c('EET1025C') + ' AC Circuits with a grade of C or higher.</p>'
    '<h3>Transfer</h3><p>EET2515C is an A.S. course in an Engineering Technology programme. It may count toward a '
    'Bachelor of Applied Science in engineering technology; it does not substitute for a university electric machines '
    'course such as ' + c('EEL4205') + ' in an engineering degree.</p>'
    '<h3>Safety</h3><p>Rotating machinery stores energy mechanically as well as electrically. Expect lockout/tagout, '
    'guarding and arc-flash awareness to be taught and enforced in the laboratory.</p>' +
    ai('A chatbot can explain a slip calculation or suggest why a motor trips on start, and it is useful for checking '
       'arithmetic. It cannot see the nameplate, hear the bearing or read the meter, and it will state a cause with '
       'confidence it has not earned. Treat its answer as a list of things to test, and test them with the power locked '
       'out.'))
write('EET2515C', {'title': 'Motors and Generators', 'html_content': html, 'credits': 3, 'contact_hours': 60,
                   'prerequisites': 'EET 1025C (AC Circuits) with a grade of C or higher. Indian River State College '
                                    'only. Lecture and laboratory; contact hours not published (60 by the 3-credit '
                                    'C-course convention).',
                   'version': '1.0'})

# ================================================================ EET2527C
html = (
    '<h2>Course Description</h2>' +
    note('Only Indian River State College carries EET2527C in Florida&rsquo;s public colleges and universities. It was '
         'added to the statewide numbering system for 2026&ndash;27 (effective August 2026). Indian River titles it '
         '<em>Motor Starters, Controllers, and Breakers</em>; the statewide record reads <em>Motors, Starters, '
         'Controllers, and Breakers</em>. They are the same course.') +
    '<p>Indian River describes it this way: &ldquo;students learn operating principles, troubleshooting, repair, and '
    'maintenance of switch gear, motor control centers, breaker panel power, control, instrument cable, raceways, '
    'protective devices, and grounding as related to the generating station. Hands-on laboratory exercises reinforce '
    'each major concept studied.&rdquo;</p>'
    '<p>The words &ldquo;as related to the generating station&rdquo; matter: this is motor control and protection as a '
    'power plant&rsquo;s electrical maintenance staff meet it &mdash; medium-voltage breakers, motor control centres, '
    'one-line diagrams and auxiliary, reserve and DC power systems &mdash; rather than the relay-and-ladder motor '
    'control of a factory course. It requires ' + c('EET1025C') + ' with a grade of C or higher and pairs with ' +
    c('EET2515C') + ' Motors and Generators.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From Indian River&rsquo;s statewide course record:</p>' + li([
        'Identify the basic elements of electric motor controls.',
        'List the methods of starting AC and DC motors, the advantages and disadvantages of each, and the difference '
        'between open- and closed-transition starting.',
        'Describe the operation and maintenance of fuses.',
        'Explain how medium-voltage circuit breakers work and how they are used in maintenance operations.',
        'Perform an acceptance test on a breaker, a fuse and an overcurrent relay.',
        'Apply plant one-line diagrams and distribution configurations, including auxiliary, reserve and DC power '
        'systems and automatic transfer.',
        'List the common NEMA standards and ratings on a motor nameplate.',
        'Test DC and AC motors against receiving criteria, and select a motor for replacement or a new application.',
        'Maintain switches, coils, overloads, magnetic starters and the other elements of motor control.',
    ]) + '<h3>Optional Outcomes</h3><p>What a course of this kind commonly adds; check the syllabus:</p>' + li([
        'Read and draw ladder diagrams for start/stop, jog, reversing and interlocked circuits.',
        'Size overload protection from nameplate full-load current.',
        'Use insulation-resistance and contact-resistance tests on switchgear.',
        'Recognise arc-flash labels and the protective equipment they call for.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Motor control elements: contactors, starters, overloads, relays, coils', 'Starting methods: across-the-line, '
        'reduced voltage, open and closed transition', 'Fuses: types, ratings, maintenance', 'Low- and medium-voltage '
        'circuit breakers', 'Switchgear and motor control centres', 'Protective relays and acceptance testing',
        'One-line diagrams and plant distribution: auxiliary, reserve and DC power, automatic transfer',
        'Power, control and instrument cable; raceways', 'Grounding', 'NEMA nameplate ratings and motor selection',
        'Troubleshooting, repair and maintenance']) + '<h3>Optional Topics</h3>' + li([
        'Ladder logic for motor control', 'Variable-frequency drives', 'Arc-flash hazard and NFPA 70E',
        'Battery systems for DC power']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Indian River&rsquo;s listed text: Rockis and Mazur, <em>Electrical Motor Controls for Integrated Systems</em> '
        '(American Technical Publishers, ISBN 978-0826912176).',
        'Laboratory: starters, contactors, overload relays, fuses and breakers, a breaker or relay test set, '
        'multimeters and a megohmmeter.',
        'OSHA&rsquo;s ' + a(LOTO, 'lockout/tagout standard, 29 CFR 1910.147') + '; NFPA 70E for electrical safe work '
        'practice.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([POWERHOUSE, PLANTOP, EREP, ELEC,
                                     'In Florida: Florida Power &amp; Light, municipal and cooperative utilities, and '
                                     'the generating stations in Indian River&rsquo;s service area employ electrical '
                                     'maintenance technicians; manufacturing plants and water utilities run motor '
                                     'control centres too.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(IRSC_EET + 'eet-2527c', 'Indian River&rsquo;s catalogue entry for EET 2527C') + '.',
        'In Florida: ' + MOTOR_TWINS,
        'Similar courses outside Florida, not equivalents for transfer: Virginia&rsquo;s ' +
        a(VCCS + 'ELE148-PowerDistributionSystems', 'ELE 148 Power Distribution Systems') + ' (transformers, '
        'over-current protection, substations and switchboards) and ' +
        a(VCCS + 'ELE225-ElectricalControlSystems', 'ELE 225 Electrical Control Systems') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Indian River State College', 'Motor Starters, Controllers, and Breakers', '3', 'not published (60 derived)']]) +
    '<p>' + IRSC_HOURS + '</p>'
    '<h3>Prerequisite</h3><p>' + c('EET1025C') + ' AC Circuits with a grade of C or higher.</p>'
    '<h3>Transfer</h3><p>An A.S. technician course. It may count toward a Bachelor of Applied Science in engineering '
    'technology; it is not a substitute for a university power systems course.</p>'
    '<h3>Safety</h3><p>Switchgear and medium-voltage breakers carry arc-flash and shock hazards that low-voltage '
    'laboratory work does not. Follow the laboratory&rsquo;s energised-work rules exactly; a plant will expect the '
    'same.</p>' +
    ai('AI tools can explain a one-line diagram or the logic of a reduced-voltage starter. They cannot know a '
       'plant&rsquo;s actual configuration, and a wrong answer about which breaker isolates which bus is a safety '
       'error, not a study error. Verify against the drawings and the procedure, never against the chatbot.'))
write('EET2527C', {'title': 'Motor Starters, Controllers, and Breakers', 'html_content': html, 'credits': 3,
                   'contact_hours': 60,
                   'prerequisites': 'EET 1025C (AC Circuits) with a grade of C or higher. Indian River State College '
                                    'only. Lecture and laboratory; contact hours not published (60 by the 3-credit '
                                    'C-course convention).',
                   'version': '1.0'})

# ================================================================ ETI2843C
html = (
    '<h2>Course Description</h2>' +
    note('Only Valencia College carries ETI2843C in Florida&rsquo;s public colleges and universities. Other colleges '
         'teach a course of the same title under ' + c('ETI1843') + ', ' + c('ETI1843C') + ', ' + c('ETS1511') +
         ' and ' + c('ETS1511C') + '.') +
    '<p>Valencia&rsquo;s 2026&ndash;27 catalogue describes it as &ldquo;an entry-level course to study devices and '
    'components and their operations converting electrical energy into mechanical motion such as AC and DC motors, '
    'transformers, generators, servo and stepping motors, solenoids, linear motors and actuators and how electronic '
    'motor control systems can be used to improve efficiency.&rdquo;</p>'
    '<p>Though numbered at the 2000 level, Valencia calls it entry-level: it follows ' + c('EET1084C') +
    ' (Introduction to Electronics) and ' + c('ETI1701') + ' (Industrial Safety), both required, and it sits with '
    'Valencia&rsquo;s industrial and manufacturing technology courses. It covers both the machines and the control '
    'circuits that run them, ending with adjustable-speed drives and PLC installations.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>Built from Valencia&rsquo;s description and its topic list '
    'in the statewide record:</p>' + li([
        'Work safely around motors, drives and control panels.',
        'Read the electrical drawings used for motor control: ladder diagrams, wiring diagrams and one-line diagrams.',
        'Explain how AC and DC motors, servo and stepping motors, solenoids, linear motors and actuators convert '
        'electrical energy into motion.',
        'Describe transformers and distribution systems that supply motors.',
        'Identify motor control devices and explain the operation of contactors, motor starters and relays.',
        'Wire and troubleshoot basic motor control circuits.',
        'Explain how adjustable-speed drives and PLCs are installed in a motor control system, and how electronic '
        'control improves efficiency.',
    ]) + '<h3>Optional Outcomes</h3><p>What a course of this kind commonly adds; check the syllabus:</p>' + li([
        'Read a NEMA motor nameplate and size overload protection from it.',
        'Set basic parameters on a variable-frequency drive.',
        'Compare closed-loop servo control with open-loop stepper control.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Safety in the workplace', 'Electrical drawings', 'Motor transformers and distribution systems',
        'Motor control devices', 'Electric motors, contactors and motor starters', 'Relays, motor control circuits '
        'and electronics', 'Adjustable-speed drives and PLC installations']) + '<h3>Optional Topics</h3>' + li([
        'Servo and stepping motor systems', 'Solenoids and linear actuators', 'Energy efficiency and motor '
        'selection']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'A motor-controls text such as American Technical Publishers&rsquo; <em>Electrical Motor Controls for '
        'Integrated Systems</em>; check Valencia&rsquo;s bookstore listing for the current text.',
        'Laboratory trainers with motors, starters, relays, a variable-frequency drive and a PLC; multimeters and '
        'clamp-on ammeters. Valencia charges a $50 special fee.',
        'OSHA&rsquo;s ' + a(LOTO, 'lockout/tagout standard, 29 CFR 1910.147') + '.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([MECH, ELEC, ROBOT, EREP,
                                     'In Central Florida: manufacturing, distribution centres, theme-park ride '
                                     'maintenance and the simulation and aerospace industries all employ technicians '
                                     'who keep motors and drives running.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(VC_ETI, 'Valencia&rsquo;s ETI course descriptions') + ' (ETI 2843C is listed there).',
        'In Florida: ' + MOTOR_TWINS,
        'Similar courses outside Florida, not equivalents for transfer: Virginia&rsquo;s ' +
        a(VCCS + 'ELE156-ElectricalControlSystems', 'ELE 156 Electrical Control Systems') + ' and ' +
        a(VCCS + 'ETR246-ElectronicMotorDrivesSystems', 'ETR 246 Electronic Motor Drives Systems') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Valencia College', 'Motors and Controls', '3', '3 class + 1 lab a week (60 a term)']]) +
    '<p>Valencia lists 3 contact hours and 1 laboratory hour a week, which comes to 60 hours over a 15-week term.</p>'
    '<h3>Prerequisites</h3><p>' + c('EET1084C') + ' and ' + c('ETI1701') + '.</p>'
    '<h3>One title, five numbers</h3><p>A student moving between colleges should compare topic lists rather than '
    'course numbers: Valencia&rsquo;s ETI2843C covers drives and PLC installation, which some of the 1000-level '
    'versions leave to a later course.</p>' +
    ai('A chatbot is good at explaining why a three-wire start/stop circuit seals in, and poor at a real panel it '
       'cannot see. Use it to understand the drawing; use the meter, with the power locked out, to find the fault.'))
write('ETI2843C', {'title': 'Motors and Controls', 'html_content': html, 'credits': 3, 'contact_hours': 60,
                   'prerequisites': 'EET 1084C and ETI 1701. Valencia College only. 3 class hours and 1 laboratory '
                                    'hour a week; $50 special fee.',
                   'version': '1.0'})

# ================================================================ ETI1486C
html = (
    '<h2>Course Description</h2>' +
    box('Only <em>Valencia College</em> offers ETI1486C in Florida&rsquo;s public colleges and universities, and its '
        'current catalogue publishes only the title, the credits and the weekly hours. The description and topic list '
        'below come from Valencia&rsquo;s statewide course record. Check Valencia&rsquo;s syllabus before relying on the '
        'rest.') +
    '<p>Valencia&rsquo;s statewide record describes ETI1486C as &ldquo;an industrial technology overview course covering '
    'the basic knowledge and skills needed for supply chain technicians to successfully work in an automated '
    'distribution center. Introduction to the troubleshooting and maintenance of electro-mechanical systems is a major '
    'focus of this course.&rdquo;</p>'
    '<p>The job it prepares for is the <strong>supply chain automation technician</strong>: the person who keeps the '
    'conveyors, sorters, scanners, automated storage and retrieval systems and robots of a modern distribution centre '
    'running. Central Florida&rsquo;s many large distribution centres are the obvious employers. The course has no '
    'prerequisite listed.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From the topics in Valencia&rsquo;s record:</p>' + li([
        'Explain the safety functions and strategy of an automated distribution centre.',
        'Identify the main kinds of materials handling equipment and what each does.',
        'Apply the fundamentals of mechanics, electrical principles, hydraulics and pneumatics to that equipment.',
        'Describe scanning and optical sensors and label makers and how they track goods.',
        'Describe the role of PLCs and HVAC systems in the building.',
        'Carry out basic troubleshooting and maintenance on electro-mechanical systems.',
    ]) + '<h3>Optional Outcomes</h3><p>What a course of this kind commonly covers; check the syllabus:</p>' + li([
        'Follow lockout/tagout to isolate a conveyor before working on it.',
        'Describe how a warehouse management system directs automated equipment.',
        'Read a simple electrical or pneumatic schematic.',
        'Describe the safe operation of powered industrial trucks (forklifts) and why operators must be trained.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Safety function and strategy', 'Materials handling equipment', 'Fundamentals of mechanics, electrical '
        'principles, hydraulics and pneumatics', 'Scanning and optical sensors, and label makers', 'PLCs and HVAC '
        'systems', 'Troubleshooting and maintenance of electro-mechanical systems']) +
    '<h3>Optional Topics</h3>' + li(['Conveyors and sortation', 'Automated storage and retrieval systems',
                                     'Mobile robots in the warehouse', 'Preventive maintenance and work orders']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Valencia does not list a text in its record; check the bookstore.',
        'Equipment trainers for mechanics, electricity, fluid power, sensors and PLCs.',
        'OSHA&rsquo;s ' + a(LOTO, 'lockout/tagout standard') + ' and its ' + a(PIT, 'powered industrial trucks '
        'page') + ' (the training rule is ' + a(PIT_STD, '29 CFR 1910.178') + ').',
        a(MHI, 'MHI') + ', the trade association of the material handling and supply chain industry.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([MAINT, MECH, ROBOT,
                                     'Supply chain automation technician is how employers usually advertise the job; '
                                     'O*NET has no separate code, so check local postings for pay.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(VC_ETI, 'Valencia&rsquo;s ETI course descriptions') + ' (ETI 1486C is listed with its hours).',
        'Related Florida courses: ' + c('ETI1701') + ' Industrial Safety, ' + c('ETS1511') + ' Motors and Controls.',
        a(MHI, 'MHI') + ' publishes industry reports on warehouse automation.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Valencia College', 'Introduction to Automated Warehousing', '3', '3 class + 1 lab a week (60 a term)']]) +
    '<p>Valencia lists 3 contact hours and 1 laboratory hour a week, which comes to 60 hours over a 15-week term. No '
    'prerequisite is listed.</p>' +
    ai('Distribution centres already run on software that decides where goods go; technicians increasingly use '
       'AI-assisted diagnostics. A chatbot can explain how a photo-eye works; it cannot tell you which one on the line '
       'is dirty. Use it to learn the system and the equipment manual to fix it.'))
write('ETI1486C', {'title': 'Introduction to Automated Warehousing', 'html_content': html, 'credits': 3,
                   'contact_hours': 60,
                   'prerequisites': 'None listed. Valencia College only. 3 class hours and 1 laboratory hour a week.',
                   'version': '1.0'})

# ================================================================ EET2271C
html = (
    '<h2>Course Description</h2>' +
    note('Only Florida State College at Jacksonville (FSCJ) carries EET2271C in Florida&rsquo;s public colleges and '
         'universities. It is part of FSCJ&rsquo;s Associate in Science work in artificial intelligence.') +
    '<p>FSCJ describes the course in one sentence: it &ldquo;presents a holistic view of how physical data from the '
    'environment is collected, processed, and interpreted using intelligent algorithms.&rdquo; Its outline makes the '
    'emphasis clearer: sensors and their industrial uses, autonomous vehicles as the running example (SAE levels of '
    'automation, CAN bus, GPS/GNSS), the mathematics and tools, collecting and cleaning sensor data, and the largest '
    'block, algorithms that interpret sensor data in batch and in real time.</p>'
    '<p><strong>Sensor fusion</strong> means combining readings from several sensors (camera, lidar, radar, GPS, '
    'inertial) so that the estimate is better than any one sensor gives. The course requires ' + c('CAI2100C', 'CAI 2100C') +
    ' Machine Learning Foundations and ' + c('COP2034C') + ' Programming in Python, so students arrive able to '
    'program and to train a basic model.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>FSCJ&rsquo;s course outcomes:</p>' + li([
        'Identify the basic principles of various types of sensors.',
        'Identify the Society of Automotive Engineers (SAE) levels of automation.',
        'Describe architecture and sensor fusion concepts and applications for autonomous vehicles.',
        'Set up sensors for data collection.',
        'Apply techniques for cleaning, preprocessing and normalizing sensor data.',
        'Implement learning algorithms to interpret and react to sensor data.',
        'Design a simple system that combines sensors and AI for a specific application.',
    ]) + '<h3>Optional Outcomes</h3><p>What a course of this kind commonly adds; check the syllabus:</p>' + li([
        'Use a Kalman or complementary filter to fuse two noisy measurements.',
        'Deploy a trained model on a small computer such as a Raspberry Pi.',
        'Identify security risks in connected sensors and vehicle networks.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3><p>FSCJ&rsquo;s outline, with its hours:</p>' + li([
        'Sensor technology; industrial applications of sensors and AI; sensors in autonomous vehicles; SAE levels; CAN '
        'systems; GPS and GNSS; configuration and calibration; AV software and control modules (9 hours)',
        'Mathematical concepts, programming languages and tools (6 hours)',
        'Data collection and data cleaning; challenges of sensor data (6 hours)',
        'Techniques and algorithms: general algorithms, historical/batch data, real-time data, AV-specific algorithms '
        '(18 hours)', 'Security (3 hours)', 'New developments and trends in sensors and AI (3 hours)',
        'Laboratory exercises (15 hours)']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'FSCJ&rsquo;s listed texts: Fraden, <em>Handbook of Modern Sensors</em>, 5th ed. (Springer, ISBN '
        '978-3319193021); Shah, <em>A Hands-On Introduction to Machine Learning</em> (Cambridge, ISBN 978-1009123303); '
        'Norris, <em>Machine Learning with the Raspberry Pi</em> (Apress, ISBN 978-1484251737).',
        'Python with the usual data libraries; a Raspberry Pi or similar board with sensors.',
        'SAE J3016, the standard that defines the six levels of driving automation.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        EETT, ROBOT,
        onet('15-2051.00', 'Data scientists', 'median $120,230 (2025); much faster than average growth (7% or more). '
             'Usually needs a bachelor&rsquo;s degree; this course is a first step toward that field, not an entry '
             'to it.'),
        'In Florida: autonomous-vehicle testing (SunTrax near Lakeland), logistics and port automation in Jacksonville, '
        'and the defence and aerospace industries use sensor fusion.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(FSCJ + '1223981', 'FSCJ&rsquo;s catalogue entry for EET 2271C') + ' and ' +
        a(FSCJ + '1223951', 'for CAI 2100C Machine Learning Foundations') + '.',
        'Free and open: ' + a(MIT_DS, 'MIT OpenCourseWare 6.0002 Introduction to Computational Thinking and Data '
                                      'Science') + ' (Python, simulation and machine-learning basics).',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Florida State College at Jacksonville', 'AI Industry Applications and Sensor Fusion', '3',
             '4 a week, lecture/lab combined (60 a term)']]) +
    '<p>FSCJ publishes 4 contact hours a week; its outline adds up to 60 hours, 15 of them laboratory.</p>'
    '<h3>Prerequisites</h3><p>CAI 2100C Machine Learning Foundations and ' + c('COP2034C') + ' Programming in Python. '
    'The <code>EET</code> prefix places it in electronics technology, but the course is as much programming as '
    'electronics.</p>'
    '<h3>Transfer</h3><p>A workforce A.S. course. It is not a general-education course and is unlikely to substitute '
    'for a university course; check with the receiving programme.</p>' +
    ai('AI is the subject here, so the usual caution becomes part of the content. A model trained on sensor data '
       'inherits every bias and gap in that data: the lighting it never saw, the sensor that drifted. Generative '
       'assistants can write the Python for a filter or a classifier quickly; you still have to check the units, the '
       'sample rate and whether the result makes physical sense. That checking is the skill this course is '
       'teaching.'))
write('EET2271C', {'title': 'AI Industry Applications and Sensor Fusion', 'html_content': html, 'credits': 3,
                   'contact_hours': 60,
                   'prerequisites': 'CAI 2100C (Machine Learning Foundations) and COP 2034C (Programming in Python). '
                                    'Florida State College at Jacksonville only. 4 lecture/laboratory hours a week.',
                   'version': '1.0'})
