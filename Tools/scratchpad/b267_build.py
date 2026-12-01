# -*- coding: utf-8 -*-
"""Batch 267: EET1015 DC Circuits, EET1025 AC Circuits, EET1021 AC Circuits, EGN3373 Electrical Systems I.

    python scratchpad/b267_build.py      (run from Tools/)

Sources read 2026-12-01:
  pr.cf.edu/files/college-catalog/CF-2025-2026-College-Catalog.pdf   (pypdf: p.247 EET1015/EET1025, p.248 EET1084,
      pp.132-133 Engineering Technology - Electronics Specialization A.S. 2385, p.91 course fees)
      The 2026-2027 file name returned an HTML page, not a PDF.
  www.cf.edu/explore/programs/business/engineering-technology/       (programme list)
  cloud.usf.edu/academic-programs/details/prefix/EGN/code/3373 and /3374
  ucf.kuali.co 2026-2027 undergraduate catalogue (b267_ucf.py): EGN3373, EEL3004C
  www.ucf.edu/degree/{mechanical-engineering-bsme,aerospace-engineering-bsae,industrial-engineering-bsie}/
  SCNS flat file (b267_look.py): EET1015/EET1025 CF only; EET1021 CBT Technology Institute only (private);
      EGN3373 USF, UCF (+ Florida College, private); EET1015C/EET1025C ten public carriers each
  Outside links fetched and read (b267_grep.py): MIT OCW 6.002, LibreTexts Fiore DC and AC, All About Circuits DC
      and AC, Georgia Tech catalogue ECE 3710, FLVC Common Prerequisites Manual.
"""
import sys

sys.path.insert(0, 'scratchpad')
from b262_common import li, ul, table, a, c, write, off  # noqa: E402

CF_CAT = 'https://pr.cf.edu/files/college-catalog/CF-2025-2026-College-Catalog.pdf'
CF_PROG = 'https://www.cf.edu/explore/programs/business/engineering-technology/'
USF73 = 'https://cloud.usf.edu/academic-programs/details/prefix/EGN/code/3373'
USF74 = 'https://cloud.usf.edu/academic-programs/details/prefix/EGN/code/3374'
UCF_ME = 'https://www.ucf.edu/degree/mechanical-engineering-bsme/'
UCF_AE = 'https://www.ucf.edu/degree/aerospace-engineering-bsae/'
UCF_IE = 'https://www.ucf.edu/degree/industrial-engineering-bsie/'
OCW = 'https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/'
LT_DC = ('https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/'
         'DC_Electrical_Circuit_Analysis_-_A_Practical_Approach_(Fiore)')
LT_AC = ('https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/'
         'AC_Electrical_Circuit_Analysis%3A_A_Practical_Approach_(Fiore)')
AAC_DC = 'https://www.allaboutcircuits.com/textbook/direct-current/'
AAC_AC = 'https://www.allaboutcircuits.com/textbook/alternating-current/'
GT = 'https://catalog.gatech.edu/search/?P=ECE%203710'
CPM = 'https://dlss.flvc.org/purpose-of-the-common-prerequisites-manual'

TECH_CAREERS = ul([
    'Electrical and electronic engineering technicians (SOC 17-3023), the occupation College of Central Florida '
    'names for its Electronics Specialization A.S.: electronics technician and electronics test technician.',
    'Electrical and electronics installers and repairers, field service technicians, avionics technicians and '
    'instrumentation technicians, who all build on DC and AC circuit analysis.',
    'Central Florida employers of electronics technicians include simulation and training, defense, aerospace, '
    'photonics and electronics manufacturing firms; check current openings for the specific titles.',
])

FL_DC = ('Ten Florida public colleges carry the subject as <strong>EET1015C</strong> (statewide <em>Basic '
         'Electricity&ndash;DC</em>), with a laboratory: Broward, Indian River State, Northwest Florida State, Palm Beach '
         'State, Pensacola State, Seminole State, Tallahassee State and Valencia at 3 credits, and Miami Dade and South '
         'Florida State at 4.')
FL_AC = ('Ten Florida public colleges carry the subject as <strong>EET1025C</strong> (statewide <em>Basic '
         'Electricity&ndash;AC</em>), with a laboratory: Broward, Indian River State, Northwest Florida State, Palm Beach '
         'State, Pensacola State, Tallahassee State and Valencia at 3 credits, and Eastern Florida State, Miami Dade and '
         'South Florida State at 4.')

# ---------------------------------------------------------------------------------------------------- EET1015
dc = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-warning"><strong>One institution.</strong> Only <em>College of Central Florida</em> '
    'offers EET1015 (without a lab suffix) in Florida&rsquo;s public colleges and universities. This guide sets out '
    'what its catalogue says and what a first DC circuits course commonly covers. Check the college&rsquo;s syllabus '
    'before relying on it.</div>'
    '<p><strong>EET1015 DC Circuits</strong> (3 credits) is the first circuit analysis course in College of Central '
    'Florida&rsquo;s <strong>Engineering Technology &ndash; Electronics Specialization A.S.</strong> In the '
    'college&rsquo;s words (' + a(CF_CAT, '2025&ndash;2026 catalogue') + '):</p>'
    '<blockquote>&ldquo;This course provides the fundamental of DC circuits: theory of electrical current, voltage, and '
    'resistance in DC circuits, DC circuit analysis involving Ohm&rsquo;s law, Kirchhoff&rsquo;s laws, '
    'Thevenin&rsquo;s and Norton&rsquo;s theorems, and similar analysis techniques; mathematics necessary for the '
    'application of circuit analysis will be studied.&rdquo;</blockquote>'
    '<p>The prerequisite is ' + c('EET1084', 'EET 1084 Survey of Electronics') + ', and the catalogue lists it as '
    'offered in the fall. It leads to ' + c('EET1025') + ' AC Circuits and to EET1140 Electronic Devices and '
    'Circuits, both of which name it as their prerequisite.</p>'
    '<p>' + FL_DC + ' The statewide record for CF&rsquo;s EET1015 is the same <em>Basic Electricity&ndash;DC</em> '
    'course; College of Central Florida simply files it without the C. The live guide for the integrated form is ' +
    c('EET1015C') + '.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>From College of Central Florida&rsquo;s description. A student who completes EET1015 should be able to:</p>' +
    li([
        'Explain current, voltage, resistance and power in DC circuits, with their units and prefixes.',
        'Apply Ohm&rsquo;s law and the power equations to resistive circuits.',
        'Analyse series, parallel and series-parallel resistive circuits.',
        'Apply Kirchhoff&rsquo;s voltage and current laws.',
        'Reduce a circuit to its Th&eacute;venin or Norton equivalent and use it to find a load&rsquo;s voltage, '
        'current and power.',
        'Use the algebra the analysis needs: scientific and engineering notation, and simultaneous equations.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>Commonly covered in a first DC course (the description&rsquo;s &ldquo;similar analysis techniques&rdquo;); '
    'confirm with the syllabus:</p>' + li([
        'Use mesh (loop) and nodal analysis and the superposition theorem.',
        'Find the maximum power transfer condition.',
        'Describe capacitors and inductors and RC and RL time constants in DC switching circuits.',
        'Measure voltage, current and resistance with a digital multimeter and check a calculation against a '
        'measurement.',
        'Simulate a circuit (for example with Multisim or LTspice) and compare the result with hand analysis.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Current, voltage, resistance and power', 'Ohm&rsquo;s law', 'Series, parallel and series-parallel circuits',
        'Kirchhoff&rsquo;s laws', 'Th&eacute;venin&rsquo;s and Norton&rsquo;s theorems',
        'Mathematics for circuit analysis',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'Mesh and nodal analysis', 'Superposition', 'Maximum power transfer', 'Capacitance, inductance and transients',
        'Meters and measurement', 'Circuit simulation',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'The textbook the college assigns; Boylestad&rsquo;s <em>Introductory Circuit Analysis</em> and Floyd&rsquo;s '
        '<em>Principles of Electric Circuits</em> are the usual texts for this course in technician programmes.',
        'A scientific calculator, and a digital multimeter if the course includes bench work.',
        'Free texts: ' + a(LT_DC, 'Fiore, <em>DC Electrical Circuit Analysis: A Practical Approach</em>') +
        ' (LibreTexts) and ' + a(AAC_DC, 'All About Circuits, <em>Direct Current</em>') + '.',
    ]) +
    '<h2>Career Pathways</h2>' + TECH_CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'College of Central Florida: the ' + a(CF_CAT, '2025&ndash;2026 catalogue') + ' (course descriptions and the '
        'Electronics Specialization A.S.) and its ' + a(CF_PROG, 'Engineering Technology programmes') + '.',
        'The same subject in Florida under the integrated number: ' + c('EET1015C') + '. The next course: ' +
        c('EET1025') + ' (or ' + c('EET1025C') + ').',
        'Free open materials: ' + a(LT_DC, 'Fiore&rsquo;s DC text') + ', ' + a(AAC_DC, 'All About Circuits') +
        ', and ' + a(OCW, 'MIT OpenCourseWare 6.002 Circuits and Electronics') + ' (a university first course, '
        'more mathematical than this one).',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Number and title', 'Credits', 'Hours'], [
        ['College of Central Florida', 'EET1015 DC Circuits', '3',
         'not published; 45 by the 3-credit lecture convention'],
    ]) +
    '<p>College of Central Florida does not publish contact hours. The catalogue lists a course fee for EET1015 '
    '($43.50 in 2025&ndash;2026), so ask whether part of the class is bench work. Its catalogue labels the course '
    '<em>Occupational</em>: it is built for the A.S. degree, not for the A.A. transfer degree.</p>'
    '<h3>Transfer and the common prerequisite</h3>'
    '<p>The statewide record marks this course as a <strong>common prerequisite</strong>, that is, a course a Florida '
    'baccalaureate programme names as required before admission (' + a(CPM, 'Common Prerequisites Manual') + '). '
    'Engineering technology bachelor&rsquo;s programmes most often name the integrated EET1015C. The two share one '
    'statewide course record, but a student moving from College of Central Florida should still ask the receiving '
    'department in writing whether EET1015 meets its EET1015C requirement, and keep the syllabus.</p>'
    '<p>&#9888; EET1015 is a technician&rsquo;s course. It does not substitute for the circuits course in an '
    'engineering (B.S.E.E. or B.S.M.E.) degree, such as ' + c('EEL3111') + ', ' + c('EEL3004C') + ' or ' +
    c('EGN3373') + ', which use calculus.</p>'
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI assistants can explain a step of Th&eacute;venin reduction or check algebra, but they make sign and '
    'unit errors in multi-loop circuits and state them confidently. Check every answer against Kirchhoff&rsquo;s laws, '
    'a simulation or a meter reading; that habit is the skill the course builds. Follow your instructor&rsquo;s '
    'policy on AI use.</p>'
)
write('EET1015', {
    'title': 'DC Circuits',
    'html_content': dc,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'EET 1084 Survey of Electronics (College of Central Florida, the only public institution that offers EET1015; '
        'offered in the fall). Ten other Florida colleges teach the subject as EET1015C, with a laboratory, and set '
        'their own prerequisites.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'College of Central Florida is the only public carrier, at 3 credits. Ten colleges carry EET1015C.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': 'Florida convention: 45 hours for a 3-credit lecture course. CF does not publish hours.',
        'offerings': [
            off('CF', 'College of Central Florida', 'DC Circuits', 3,
                'Prerequisite EET 1084. Fall. Electronics Specialization A.S.'),
        ],
    },
})

# ---------------------------------------------------------------------------------------------------- EET1025
ac = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-warning"><strong>One institution.</strong> Only <em>College of Central Florida</em> '
    'offers EET1025 (without a lab suffix) in Florida&rsquo;s public colleges and universities. This guide sets out '
    'what its catalogue says and what a first AC circuits course commonly covers. Check the college&rsquo;s syllabus '
    'before relying on it.</div>'
    '<p><strong>EET1025 AC Circuits</strong> (3 credits) follows ' + c('EET1015') + ' DC Circuits in College of '
    'Central Florida&rsquo;s <strong>Engineering Technology &ndash; Electronics Specialization A.S.</strong> In the '
    'college&rsquo;s words (' + a(CF_CAT, '2025&ndash;2026 catalogue') + '):</p>'
    '<blockquote>&ldquo;Study of wave-forms with emphasis on sinusoidal waves and analysis of steady-state electrical '
    'circuits. Topical units of instruction include: sinusoidal alternating current phasors, series and parallel AC '
    'circuits and networks, power, transformers and resonance. Emphasis on the proper use of modern electronics '
    'measuring equipment is included.&rdquo;</blockquote>'
    '<p>The prerequisite is EET 1015, and the catalogue lists the course as offered in the fall. ' + FL_AC +
    ' The statewide record for CF&rsquo;s EET1025 is the same <em>Basic Electricity&ndash;AC</em> course, filed '
    'without the C. The live guide for the integrated form is ' + c('EET1025C') + '.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>From College of Central Florida&rsquo;s description. A student who completes EET1025 should be able to:</p>' +
    li([
        'Describe a sinusoidal waveform by its amplitude, peak-to-peak and RMS values, period, frequency and phase.',
        'Represent sinusoidal voltages and currents as phasors and use complex numbers in rectangular and polar form.',
        'Find the reactance and impedance of resistors, inductors and capacitors, and analyse series, parallel and '
        'series-parallel AC circuits.',
        'Calculate real, reactive and apparent power and the power factor.',
        'Explain transformer action and the voltage, current and impedance ratios of an ideal transformer.',
        'Find the resonant frequency, bandwidth and Q of series and parallel resonant circuits.',
        'Measure AC quantities correctly with an oscilloscope, a function generator and a digital multimeter.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>Commonly covered in a first AC course; confirm with the syllabus:</p>' + li([
        'Apply network theorems (superposition, Th&eacute;venin, Norton) and mesh or nodal analysis to AC circuits.',
        'Analyse RC and RL filters and read a frequency response.',
        'Correct power factor with a capacitor.',
        'Describe three-phase systems.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Sinusoidal waveforms', 'Phasors and complex numbers', 'Reactance and impedance', 'Series and parallel AC '
        'circuits and networks', 'AC power and power factor', 'Transformers', 'Resonance', 'AC measurement equipment',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'AC network theorems', 'Filters and frequency response', 'Power factor correction', 'Three-phase circuits',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'The textbook the college assigns, usually the same circuit analysis text as EET1015.',
        'A scientific calculator that works in complex numbers (polar and rectangular form).',
        'Oscilloscope, function generator and digital multimeter: the description puts their proper use in the '
        'course.',
        'Free texts: ' + a(LT_AC, 'Fiore, <em>AC Electrical Circuit Analysis: A Practical Approach</em>') +
        ' (LibreTexts) and ' + a(AAC_AC, 'All About Circuits, <em>Alternating Current</em>') + '.',
    ]) +
    '<h2>Career Pathways</h2>' + TECH_CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'College of Central Florida: the ' + a(CF_CAT, '2025&ndash;2026 catalogue') + ' and its ' +
        a(CF_PROG, 'Engineering Technology programmes') + '.',
        'The same subject in Florida under other numbers: ' + c('EET1025C') + ' at ten colleges, and ' +
        c('EET1021C') + ' at Daytona State. ' + c('EET1021') + ' (no public carrier) explains the difference.',
        'Free open materials: ' + a(LT_AC, 'Fiore&rsquo;s AC text') + ', ' + a(AAC_AC, 'All About Circuits') + '.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Number and title', 'Credits', 'Hours'], [
        ['College of Central Florida', 'EET1025 AC Circuits', '3',
         'not published; 45 by the 3-credit lecture convention'],
    ]) +
    '<p>College of Central Florida does not publish contact hours. The description includes work with measuring '
    'equipment, so expect some bench time; ask how it is scheduled. Both EET1015 and EET1025 are listed for the fall '
    'term, so check the year the college schedules each before planning the sequence. The course is labelled '
    '<em>Occupational</em> (built for the A.S. degree).</p>'
    '<h3>Transfer and the common prerequisite</h3>'
    '<p>The statewide record marks this course as a <strong>common prerequisite</strong> (' +
    a(CPM, 'Common Prerequisites Manual') + '). Bachelor&rsquo;s programmes in engineering technology most often name '
    'the integrated EET1025C, so a College of Central Florida student should ask the receiving department in writing '
    'whether EET1025 meets that requirement, and keep the syllabus. &#9888; It does not substitute for an engineering '
    'degree&rsquo;s circuits course, which uses calculus and differential equations.</p>'
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI assistants can walk through phasor arithmetic, but they often confuse peak and RMS values and drop the '
    'sign of a phase angle. Check results with your calculator&rsquo;s complex mode and against a simulation or an '
    'oscilloscope reading. Follow your instructor&rsquo;s policy on AI use.</p>'
)
write('EET1025', {
    'title': 'AC Circuits',
    'html_content': ac,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'EET 1015 DC Circuits (College of Central Florida, the only public institution that offers EET1025; offered in '
        'the fall). Ten other Florida colleges teach the subject as EET1025C, with a laboratory, and set their own '
        'prerequisites.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'College of Central Florida is the only public carrier, at 3 credits. Ten colleges carry EET1025C.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': 'Florida convention: 45 hours for a 3-credit lecture course. CF does not publish hours.',
        'offerings': [
            off('CF', 'College of Central Florida', 'AC Circuits', 3,
                'Prerequisite EET 1015. Fall. Electronics Specialization A.S.'),
        ],
    },
})

# ---------------------------------------------------------------------------------------------------- EET1021
ac21 = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-warning"><strong>No public carrier.</strong> No Florida public college or university '
    'offers EET1021. The only institution that records the number is a private school. This page names the public '
    'courses that teach AC circuits, so that a student can find one.</div>'
    '<p><strong>EET1021 AC Circuits</strong> (4 credits) appears in the Statewide Course Numbering System under the '
    'statewide title <em>Introduction to AC Circuits</em>, carried only by CBT Technology Institute, a private '
    'institution. This site covers Florida&rsquo;s public colleges and universities, so it does not describe the '
    'private course.</p>'
    '<p>Florida&rsquo;s public colleges teach the first AC circuits course under these numbers:</p>' + ul([
        c('EET1025C') + ' (statewide <em>Basic Electricity&ndash;AC</em>), with a laboratory, at ten colleges: '
        'Broward, Indian River State, Northwest Florida State, Palm Beach State, Pensacola State, Tallahassee State '
        'and Valencia at 3 credits; Eastern Florida State, Miami Dade and South Florida State at 4.',
        c('EET1025') + ' AC Circuits at College of Central Florida (3 credits): sinusoidal waveforms, phasors, series '
        'and parallel AC circuits and networks, power, transformers and resonance, with measuring equipment.',
        c('EET1021C') + ' <em>Advanced Electrical Circuits and Lab</em> at Daytona State (3 credits), which shares the '
        'number but carries the C and follows Daytona State&rsquo;s ' + c('EET1011C') + '.',
    ]) +
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>What an introductory AC circuits course commonly covers, drawn from the public courses above (not from the '
    'private course):</p>' + li([
        'Describe a sinusoid by amplitude, RMS value, frequency, period and phase.',
        'Use phasors and complex numbers to analyse series and parallel RLC circuits.',
        'Calculate real, reactive and apparent power and power factor.',
        'Explain transformers and resonance.',
        'Measure AC quantities with an oscilloscope, function generator and multimeter.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Sinusoidal waveforms', 'Phasors and impedance', 'Series and parallel AC circuits', 'AC power',
        'Transformers', 'Resonance and filters', 'AC measurement',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'The public courses on this site: ' + c('EET1025C') + ', ' + c('EET1025') + ' and ' + c('EET1021C') + '; '
        'before them, DC circuits as ' + c('EET1015C') + ' or ' + c('EET1015') + '.',
        'Free open materials: ' + a(LT_AC, 'Fiore, <em>AC Electrical Circuit Analysis: A Practical Approach</em>') +
        ' (LibreTexts) and ' + a(AAC_AC, 'All About Circuits, <em>Alternating Current</em>') + '.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Transfer</h3>'
    '<p>A course number at a private institution is matched by the receiving college like any other SCNS number, but '
    'this guide cannot say what the private course covered. A student bringing EET1021 to a public college should '
    'take the syllabus to the engineering technology department and ask whether it stands in for EET1025C (often a '
    'common prerequisite for engineering technology bachelor&rsquo;s programmes; see the ' +
    a(CPM, 'Common Prerequisites Manual') + '). Note that EET1021 and EET1021C are different courses at different '
    'institutions: the suffix and the title differ.</p>'
)
write('EET1021', {
    'title': 'AC Circuits',
    'html_content': ac21,
    'credits': 4,
    'contact_hours': 60,
    'prerequisites': (
        'No Florida public institution offers EET1021. Public colleges teach the subject as EET1025C (ten colleges), '
        'EET1025 (College of Central Florida) or EET1021C (Daytona State); each requires a DC circuits course first. '
        'Check the prerequisites of the one you take.'),
    'version': '1.0',
})

# ---------------------------------------------------------------------------------------------------- EGN3373
es = (
    '<h2>Course Description</h2>'
    '<p><strong>EGN3373</strong> (statewide <em>Electrical Systems</em>, 3 credits) is a junior-level first course in '
    'electrical engineering taught by the electrical and computer engineering departments of two Florida public '
    'universities, for different students:</p>' + ul([
        '<strong>University of South Florida</strong>, <em>Electrical Systems I</em>: &ldquo;A first course in '
        'electrical systems: AC/DC circuit analysis, electronics (diodes, transistors, operational amplifiers), digital '
        'circuits (logic gates, K-maps), control systems concepts (final value theorem), electrical safety, and AC '
        'power.&rdquo; (' + a(USF73, 'USF course inventory') + ') It is followed by EGN3374 <em>Introduction to '
        'Electrical Systems II</em>, &ldquo;a second course in linear passive circuits&rdquo; (' +
        a(USF74, 'USF') + ').',
        '<strong>University of Central Florida</strong>, <em>Principles of Electrical Engineering</em>: '
        '&ldquo;Fundamentals of electrical circuits and analysis; fundamentals of electronics and AC power systems, '
        'transformers, electromechanics and rotating machines.&rdquo; (UCF 2026&ndash;2027 undergraduate catalogue) '
        'It is the electrical course in UCF&rsquo;s ' + a(UCF_ME, 'mechanical') + ', ' + a(UCF_AE, 'aerospace') +
        ' and ' + a(UCF_IE, 'industrial') + ' engineering degrees. UCF&rsquo;s own electrical, computer and photonics '
        'majors take ' + c('EEL3004C') + ' Linear Circuits I instead, which the catalogue restricts to them.',
    ]) +
    '<p>Both begin with DC and AC circuit analysis and both reach electronics and AC power. They differ in what fills '
    'the rest of the semester: USF adds digital logic and control concepts; UCF adds transformers, electromechanics and '
    'rotating machines, the topics mechanical and industrial engineers meet in motors and plant equipment.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>Common to both universities&rsquo; descriptions. A student who completes EGN3373 should be able to:</p>' + li([
        'Analyse DC circuits with Ohm&rsquo;s and Kirchhoff&rsquo;s laws, nodal and mesh analysis, and '
        'Th&eacute;venin and Norton equivalents.',
        'Analyse sinusoidal steady-state (AC) circuits with phasors and impedance.',
        'Calculate AC power: real, reactive and apparent power, power factor and its correction.',
        'Describe the behaviour of basic electronic devices, including diodes, transistors and operational amplifiers, '
        'and analyse simple circuits that use them.',
        'Recognise electrical hazards and the practices that prevent shock and fire.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Analyse transformers and describe single- and three-phase power systems (UCF).',
        'Describe electromechanical energy conversion and the operation of DC and AC motors and generators (UCF).',
        'Simplify logic with Boolean algebra and Karnaugh maps and describe logic gates (USF).',
        'Apply control-system concepts such as the final value theorem (USF).',
        'Analyse first-order RC and RL transients, which both programmes may place here or in the next course.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Circuit variables and elements', 'DC circuit analysis and network theorems', 'Phasors and AC steady state',
        'AC power and power factor', 'Diodes, transistors and operational amplifiers', 'Electrical safety',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'Transformers and three-phase power (UCF)', 'Electromechanics and rotating machines (UCF)',
        'Digital logic and K-maps (USF)', 'Control concepts and the final value theorem (USF)',
        'First-order transients',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'An &ldquo;electrical engineering for non-majors&rdquo; text such as Hambley, <em>Electrical Engineering: '
        'Principles and Applications</em>, or Rizzoni, <em>Principles and Applications of Electrical Engineering</em>, '
        'both written for this kind of course; use what the department assigns.',
        'Circuit simulation (LTspice, Multisim or similar) and MATLAB or Python for complex arithmetic.',
        a(OCW, 'MIT OpenCourseWare 6.002 Circuits and Electronics') + ' and ' +
        a(LT_AC, 'Fiore&rsquo;s AC text on LibreTexts') + ' for free practice.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Mechanical engineers (SOC 17-2141), aerospace engineers (17-2011) and industrial engineers (17-2112), whose '
        'degrees at UCF require this course: motors, drives, sensors and plant power are part of their work.',
        'Electrical engineers (17-2071), who start their circuits sequence here at USF.',
        'Florida employers who hire across these fields include aerospace and defense firms on the Space Coast and in '
        'Orlando, simulation and training companies, utilities and manufacturers.',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'The universities&rsquo; pages: ' + a(USF73, 'USF EGN 3373') + ', ' + a(USF74, 'USF EGN 3374') +
        ', and UCF&rsquo;s ' + a(UCF_ME, 'mechanical engineering degree') + '.',
        'The same subject in Florida under other numbers: ' + c('EEL3003') + ' (an electrical engineering course for '
        'non-majors), and the first circuits courses for majors, ' + c('EEL3111') + ' and ' + c('EEL3004C') + '.',
        'A similar course outside Florida (a similar course, not an equivalent for transfer): Georgia Tech&rsquo;s ' +
        a(GT, 'ECE 3710 Circuits and Electronics') + ', 2 credits, for students outside electrical and computer '
        'engineering.',
        'Free open materials: ' + a(OCW, 'MIT 6.002') + ', ' + a(LT_DC, 'Fiore&rsquo;s DC text') + ' and ' +
        a(LT_AC, 'AC text') + '.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Prerequisites</h3>' +
    table(['Institution', 'Prerequisites', 'Corequisite', 'Terms'], [
        ['University of Central Florida',
         'C or better in MAC2311C, MAC2312 and MAC2313 (Calculus I&ndash;III); PHY2048C or PHY2048 + PHY2048L '
         '(C or better); PHY2049C or PHY2049 + PHY2049L; C or better in CHS1440C or CHM2045C',
         'MAP2302 Differential Equations, completed or taken at the same time', 'Fall, Spring'],
        ['University of South Florida', 'none listed besides the corequisite',
         'EGN 3433 or MAP 2302, minimum grade C, completed or taken at the same time', '&mdash;'],
    ]) +
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Hours'], [
        ['University of South Florida', 'Electrical Systems I', '3', 'not published'],
        ['University of Central Florida', 'Principles of Electrical Engineering', '3',
         'no laboratory hours (catalogue: 0 lab hours)'],
    ]) +
    '<p>Both carry it at 3 credits as a lecture; the guide uses 45 contact hours. Neither has a laboratory.</p>'
    '<h3>Same number, different place in the curriculum</h3>'
    '<p>At USF EGN3373 opens the electrical engineering majors&rsquo; circuits sequence (EGN3373, then EGN3374, then '
    'EEL3100, which requires a B in EGN3374). At UCF it is the one electrical course for mechanical, aerospace and '
    'industrial engineers, while the electrical majors take EEL3004C. A student transferring between the two should '
    'send the syllabus: a UCF student has covered machines and transformers but perhaps not logic, and a USF student '
    'the reverse. Course credit does not move from one plan to the other automatically.</p>'
    '<h3>FE exam</h3>'
    '<p>Circuits, AC power and machines appear in the electrical sections of the FE exam for mechanical engineering and '
    'for other disciplines; this course is the preparation most non-electrical majors get for them.</p>'
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI assistants are useful for checking the setup of a nodal analysis or explaining a phasor diagram, and '
    'MATLAB or Python code they draft can solve the linear systems. They are unreliable on sign conventions, '
    'RMS versus peak values and three-phase line versus phase quantities, the errors this course grades. Verify with '
    'simulation or a hand check; follow your instructor&rsquo;s policy.</p>'
)
write('EGN3373', {
    'title': 'Electrical Systems I (Principles of Electrical Engineering)',
    'html_content': es,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'UCF: C or better in Calculus I-III (MAC2311C, MAC2312, MAC2313), Physics with Calculus I (PHY2048C or PHY2048 '
        '+ PHY2048L, C or better) and II (PHY2049C or PHY2049 + PHY2049L), and CHS1440C or CHM2045C (C or better); '
        'Differential Equations (MAP2302) completed or taken at the same time. USF: EGN 3433 or MAP 2302 (minimum C) '
        'completed or taken at the same time.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Two public universities carry EGN3373, both at 3 credits, both lecture only.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': 'Florida convention: 45 hours for a 3-credit lecture; UCF records 0 laboratory hours.',
        'offerings': [
            off('UCF', 'University of Central Florida', 'Principles of Electrical Engineering', 3,
                'For mechanical, aerospace and industrial engineering majors. Fall and spring.'),
            off('USF', 'University of South Florida', 'Electrical Systems I', 3,
                'First of the EE circuits sequence; followed by EGN3374.'),
        ],
    },
})
