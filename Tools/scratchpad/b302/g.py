# -*- coding: utf-8 -*-
"""Batch 302: drafts for EEL4248, EEE3308, PCB3090.
    python scratchpad/b302/g.py   (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import lo, off, table, write  # noqa: E402

CONV = "Florida's convention of 15 contact hours per credit for a lecture course."

# ---------------------------------------------------------------- EEL4248
UF_CAT = 'https://catalog.ufl.edu/UGRD/courses/electrical_and_computer_engineering/'
html = '''<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>the University of Florida</em> offers EEL4248 in Florida's
public colleges and universities, and it publishes a one-sentence description. This guide sets out what the record shows and what a course
of this kind commonly covers. Check UF's syllabus before relying on it.</div>
<p><strong>What UF publishes.</strong> UF's undergraduate catalogue lists <strong>EEL 4248 Fundamentals of RF and Power Electronic
Devices</strong>, 3 credits, letter grade: <em>"Introduces important semiconductor device technologies for high speed electronics, power
electronics, and energy harvesting applications."</em> The prerequisite is <strong>EEE 3396C</strong>, Solid-State Electronic Devices. The
state course-numbering record (SCNS) has carried the course at UF since January 2019, with the same title statewide and no other public
carrier.</p>
<p><strong>What that places it as.</strong> The prerequisite makes this a <strong>device</strong> course, not a circuits course: it builds on
the semiconductor physics of EEE 3396C (carriers, p-n junctions, MOSFET and bipolar transistor operation) and applies it to the transistors
used where speed and power matter. A course of this title commonly covers why silicon reaches its limits in high-frequency and high-voltage
work and what the <strong>wide-bandgap</strong> materials, gallium nitride (GaN) and silicon carbide (SiC), change; that is an inference from
the title and the description, not a published UF topic list.</p>
<p><strong>Its neighbours at UF.</strong> UF teaches the <em>circuits</em> that use these devices in other courses: <a
href="/courses/EEL4242C">EEL4242C</a> Power Electronic Circuits (power supplies and motor drives) and EEE 4373 Radio Frequency
Integrated Circuits 1. EEL4248 is the device half of that pair, and a student interested in power or RF design normally takes both kinds.</p>
''' + lo(
    ['Describe the semiconductor device technologies used in high-speed (radio-frequency) electronics, power electronics and energy harvesting, as UF\'s description names them.',
     'Explain, from the device physics of EEE 3396C, why a transistor\'s material and structure limit its switching speed, frequency response, breakdown voltage and losses.',
     'Compare device technologies for a given high-speed or high-power application and justify a choice.'],
    ['Commonly covered: compare silicon with wide-bandgap materials (GaN, SiC) on breakdown field, electron mobility, saturation velocity and thermal conductivity.',
     'Commonly covered: explain the operation of high-electron-mobility transistors (HEMTs), power MOSFETs and power diodes, and read a manufacturer\'s data sheet for one.',
     'Commonly covered: describe energy-harvesting devices (for example photovoltaic, thermoelectric or RF rectifying) and the power levels they deliver.',
     'Commonly covered: relate device reliability and heat removal to packaging and operating conditions.'],
    ['Semiconductor device technologies for high-speed electronics.',
     'Semiconductor device technologies for power electronics.',
     'Devices for energy-harvesting applications.'],
    ['Commonly covered: wide-bandgap materials (GaN and SiC) against silicon.',
     'Commonly covered: heterojunctions and the high-electron-mobility transistor.',
     'Commonly covered: power MOSFETs, insulated-gate bipolar transistors (IGBTs) and power diodes; on-resistance, breakdown and switching losses.',
     'Commonly covered: high-frequency figures of merit (cut-off and maximum oscillation frequency).',
     'Commonly covered: thermal management, packaging and reliability.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>UF does not publish a textbook for EEL4248. Ask the department for the current syllabus before buying anything.</li>
<li>The EEE 3396C textbook and notes: this course builds directly on them, so keep them.</li>
<li>Manufacturers' data sheets and application notes for GaN and SiC transistors are free and are how working engineers learn a new
device.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
<li>Electrical and electronics engineering (O*NET <a href="https://www.onetonline.org/link/summary/17-2072.00">17-2072.00 Electronics
Engineers, Except Computer</a>; <a href="https://www.onetonline.org/link/summary/17-2071.00">17-2071.00 Electrical Engineers</a>),
including power-electronics design (converters, chargers, motor drives) and RF hardware design.</li>
<li>Semiconductor device and process engineering, a growing Florida field around the Osceola County NeoCity semiconductor centre and
Florida's defence electronics employers.</li>
<li>Graduate study in solid-state devices, for which a device course like this is the usual undergraduate preparation.</li>
</ul>
<h2>Where to Learn More</h2>
<ul>
<li><a href="''' + UF_CAT + '''">UF's Electrical and Computer Engineering course list</a>, with this course's catalogue entry and its
neighbours (EEE 3396C, EEL 4242C, EEE 4329, EEE 4331).</li>
<li>The same subject in Florida under other numbers: <a href="/courses/EEE3396C">EEE3396C</a> Solid-State Electronic Devices (the
prerequisite), <a href="/courses/EEE4351">EEE4351</a> Solid-State Electronic Devices, <a href="/courses/EEL4242C">EEL4242C</a> Power
Electronic Circuits and <a href="/courses/EEL4241">EEL4241</a> power electronics.</li>
<li>A similar course, not an equivalent for transfer: Stanford's <a href="https://bulletin.stanford.edu/courses/ee-218">EE 218 Power
Semiconductor Devices and Technology</a> (silicon power MOSFETs, IGBTs and thyristors, then GaN and SiC).</li>
<li>Free open material: MIT OpenCourseWare <a href="https://ocw.mit.edu/courses/6-334-power-electronics-spring-2007/">6.334 Power
Electronics</a> (includes the characteristics of power semiconductor devices) and <a
href="https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/">6.012 Microelectronic Devices and Circuits</a>
(device physics and circuit models).</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and hours</h3>
''' + table([('UF', 'Fundamentals of RF and Power Electronic Devices', '3', 'not published')]) + '''
<p>UF is the only public carrier. UF does not publish contact hours; the guide's 45 is derived from ''' + CONV + '''</p>
<h3>Prerequisite and position</h3>
<p>UF requires <strong>EEE 3396C</strong> Solid-State Electronic Devices. This is a senior (4000-level) elective in UF's electrical
engineering programme. UF's current catalogue prints that course itself as <code>EEE 3396</code> (with a laboratory) while
EEL 4248 and other courses still name it <code>EEE 3396C</code>; they are the same course. A transfer student who took solid-state devices under another number (for example <code>EEE3396</code> or
<code>EEE4351</code>) should ask the department whether it meets the prerequisite.</p>
<h3>Transfer</h3>
<p>No other Florida public institution carries EEL4248, so there is no direct equivalent to transfer in or out. Keep the syllabus if you
take it.</p>
<h2>AI Integration (Optional)</h2>
<p>AI tools can explain device physics and summarise a data sheet, but they often mix up figures between device generations and
manufacturers. Check every number against the data sheet itself, and follow your instructor's policy on AI-assisted work.</p>'''
write('EEL4248', 'EEL4248: Fundamentals of RF and Power Electronic Devices', html, 3, 45,
      'EEE 3396C Solid-State Electronic Devices (UF, the only Florida public institution that offers EEL4248). A senior elective in electrical '
      'engineering. A student with solid-state devices under another number should ask UF\'s department whether it meets the prerequisite.',
      dict(summary='Only UF carries EEL4248, at 3 credits. UF does not publish contact hours.', hours_source='derived',
           derived_contact_hours=45, derivation=CONV,
           offerings=[off('UF', 'University of Florida', 'Fundamentals of RF and Power Electronic Devices', 3, None,
                          'Prerequisite EEE 3396C. One-sentence catalogue description.')]))

# ---------------------------------------------------------------- EEE3308
UWF_EEE = 'https://catalog.uwf.edu/courseinformation/courses/eee/'
FP_PDF = 'https://floridapolytechnic.catalog.acalog.com/mime/media/12/490/BS+in+Electrical+Engineering_2018-2019.pdf'
html = '''<h2>Course Description</h2>
<p><strong>EEE3308</strong> is Florida's number for the <strong>first electronic circuits course</strong> in an electrical engineering
degree: diodes, bipolar and field-effect transistors, and the amplifiers built from them. The statewide title is <em>Electronic
Circuits</em>. Three public universities carry the bare (lecture) number, each under its own title:</p>
''' + table([('UNF', 'Microelectronics I', '3', 'not published'),
             ('UWF', 'Electronic Circuits I (with EEE 3308L Electronics Laboratory, 1 credit)', '3', 'not published'),
             ('Florida Poly', 'Transistor Circuit Design', '3', 'not published')]) + '''
<p>The integrated lecture-and-laboratory form, <a href="/courses/EEE3308C">EEE3308C</a> Electronic Circuits 1, is carried by UF at 4
credits and has its own guide.</p>
<p><strong>UNF</strong> describes it as <em>"basic microelectronic design techniques. Topics include operational amplifiers, diodes and
transistor characteristics and applications, and analysis and design of amplifiers. Computer-aided tools in the design and analysis of
microelectronic circuits are used."</em> <strong>UWF</strong> describes <em>"fundamentals of analog electronic circuits and
systems"</em>, with its laboratory, EEE 3308L, covering electronic instrumentation.</p>
<h3>⚠ Florida Poly's course may sit later in the sequence</h3>
<p>Florida Poly's 2018–19 electrical engineering programme listed <strong>EEE 3308 Transistor Circuit Design</strong> as a <strong>program
elective</strong> with the prerequisite <strong>EEE 3304C Analog Electronics</strong>, a required course. So at Florida Poly the first
electronics course is EEE 3304C, and EEE 3308 follows it; at UNF and UWF, EEE3308 <em>is</em> the first electronics course. That record is
several years old and Florida Poly's current catalogue could not be read for this guide, so check before relying on it. A Florida Poly
student comparing courses with UNF or UWF should compare by topic list, not number.</p>
''' + lo(
    ['Describe semiconductor materials, majority and minority carriers, and how current is produced in them (UNF outcome 1).',
     'Model ideal and practical p-n junction diodes for large- and small-signal analysis, and analyse diode circuits including rectifiers and multiple-diode circuits (UNF outcomes 2–3).',
     'Analyse and design bipolar junction transistor (BJT) and field-effect transistor (FET) circuits for small signals, finding gain, input impedance and output impedance (UNF outcome 4).',
     'Compare the three basic BJT and three basic FET amplifier configurations and their advantages (UNF outcome 5).',
     'Analyse operational-amplifier circuits.',
     'Simulate electronic circuits with a computer-aided tool such as SPICE (UNF outcome 6).'],
    ['Where the laboratory is taken (UWF\'s EEE 3308L, UF\'s EEE3308C): build, measure and troubleshoot circuits with bench instruments, and explain differences between measurement and simulation.',
     'Analyse multistage and differential amplifiers, current mirrors and active loads.',
     'Analyse an amplifier\'s frequency response and the effect of feedback.',
     'At Florida Poly, where the course follows Analog Electronics: carry transistor amplifier design further than a first course does.'],
    ['Semiconductor basics: carriers, doping, the p-n junction.',
     'Diodes: models, rectifiers and other diode circuits.',
     'Bipolar junction transistors: operation, biasing, small-signal models.',
     'MOSFETs: operation, biasing, small-signal models.',
     'Single-transistor amplifiers: common-emitter/source, common-base/gate, common-collector/drain.',
     'Operational amplifiers and their applications.',
     'Circuit simulation (SPICE).'],
    ['Multistage and differential amplifiers; current mirrors.',
     'Frequency response and feedback.',
     'Digital logic gates at the transistor level (some institutions leave this to the second course).',
     'Laboratory measurement techniques (where the laboratory is part of the course).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Textbooks vary by institution and term. UF's EEE3308C (Fall 2025) uses Sedra and Smith, <em>Microelectronic Circuits</em> (7th or 8th
edition), a common choice for this course; check your own syllabus.</li>
<li>A SPICE circuit simulator. UNF's description says computer-aided design tools are used; free simulators such as LTspice are widely
used for coursework.</li>
<li>For the laboratory: a breadboard, a digital multimeter, an oscilloscope, a function generator and a bench power supply, normally
provided by the lab.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
<li>Electronics and electrical engineering (O*NET <a href="https://www.onetonline.org/link/summary/17-2072.00">17-2072.00 Electronics
Engineers, Except Computer</a>; <a href="https://www.onetonline.org/link/summary/17-2071.00">17-2071.00 Electrical Engineers</a>).
Florida employers include the defence and aerospace electronics firms of the Space Coast and Central Florida and the semiconductor work
around Osceola County's NeoCity.</li>
<li>Every later electronics course (power electronics, RF, integrated circuits, instrumentation) builds on this one.</li>
<li>The FE Electrical and Computer exam includes electronics (diodes, transistors, amplifiers), so this course is part of the route to
professional engineering licensure in Florida.</li>
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The institutions' own pages: <a href="''' + UWF_EEE + '''">UWF's EEE course list</a> (EEE 3308 and EEE 3308L) and Florida Poly's <a
href="''' + FP_PDF + '''">2018–19 electrical engineering programme sheet</a>.</li>
<li>The same subject in Florida under other numbers: <a href="/courses/EEE3308C">EEE3308C</a> Electronic Circuits 1 (UF, integrated),
and <a href="/courses/EEE3396C">EEE3396C</a> Solid-State Electronic Devices (the device physics behind it).</li>
<li>Free open material: MIT OpenCourseWare <a href="https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/">6.012
Microelectronic Devices and Circuits</a>, which analyses and designs bipolar and field-effect transistor circuits.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and hours</h3>
''' + table([('UNF', 'Microelectronics I', '3', 'not published'),
             ('UWF', 'Electronic Circuits I', '3', 'not published'),
             ('Florida Poly', 'Transistor Circuit Design', '3', 'not published')]) + '''
<p>All three carry the lecture at 3 credits. None publishes contact hours; the guide's 45 is derived from ''' + CONV + ''' At UWF the
1-credit laboratory, EEE 3308L, is a separate registration (4 credits for the pair).</p>
<h3>Prerequisites</h3>
<ul>
<li><strong>UNF:</strong> EEL 3111 Circuit Analysis I.</li>
<li><strong>UWF:</strong> (EGN 3204 or EGM 3344) and EEL 3111, with a grade of C or better, and EEE 3308L taken before or in the same
term. EEE 3308L in turn requires EEE 3308 (before or the same term) and EEL 3111L, so the lecture and laboratory are taken together. UWF
also says credit may not be received in both EEE 3308 and EEL 3304.</li>
<li><strong>Florida Poly (2018–19 record):</strong> EEE 3304C Analog Electronics.</li>
</ul>
<h3>Lecture, laboratory or both</h3>
<p>UWF splits the course into a lecture and a laboratory; UF combines them in EEE3308C; UNF's course list has no separate laboratory course for it. In
Florida a lecture plus its laboratory completes the same course as the combined form. ⚠ The practical point: <strong>where your
institution splits it, register for both halves.</strong> If you take only the lecture somewhere that has no laboratory, expect a
receiving programme that requires electronics laboratory experience to ask how you met it.</p>
<h3>Workload</h3>
<p>This is one of the harder courses in an electrical engineering degree: budget 8–12 hours a week outside class. It depends on circuit
analysis (Kirchhoff's laws, Thévenin equivalents, phasors), so review EEL 3111 before the term starts.</p>
<h2>AI Integration (Optional)</h2>
<p>AI tools can explain a circuit and check algebra, but they often get transistor bias points and small-signal models wrong while sounding
sure. Check any AI answer against a hand calculation and a SPICE simulation, and follow your instructor's policy on AI-assisted work.</p>'''
write('EEE3308', 'EEE3308: Electronic Circuits (Microelectronics I)', html, 3, 45,
      'UNF: EEL 3111 Circuit Analysis I. UWF: (EGN 3204 or EGM 3344) and EEL 3111 with a C or better, and the 1-credit laboratory EEE 3308L '
      'taken before or in the same term (register for both); credit may not be received in both EEE 3308 and EEL 3304. Florida Poly (2018-19 '
      'record): EEE 3304C Analog Electronics, so there EEE 3308 follows a first electronics course. UF teaches the subject as EEE 3308C '
      '(4 credits, with laboratory).',
      dict(summary='UNF, UWF and Florida Poly all carry the lecture at 3 credits. UWF adds the 1-credit EEE 3308L laboratory. No institution '
                   'publishes contact hours.', hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('UNF', 'University of North Florida', 'Microelectronics I', 3, None, 'Prerequisite EEL 3111.'),
                      off('UWF', 'University of West Florida', 'Electronic Circuits I', 3, None,
                          'Taken with EEE 3308L (1 credit); C or better in prerequisites; no credit for both EEE 3308 and EEL 3304.'),
                      off('FLPOLY', 'Florida Polytechnic University', 'Transistor Circuit Design', 3, None,
                          '2018-19 programme sheet: program elective, prerequisite EEE 3304C Analog Electronics.')]))

# ---------------------------------------------------------------- PCB3090
html = '''<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>the University of North Florida</em> offers PCB3090 in
Florida's public colleges and universities, and it publishes no catalogue description: the course is not in UNF's 2025–26 or 2026–27
course lists. What is public is the title, 3 credits and the learning outcomes on a UNF Spring 2026 syllabus. This guide sets out what the
record shows and what a course of this kind commonly covers. Check UNF's syllabus before relying on it.</div>
<p><strong>What the record shows.</strong> The state course-numbering record (SCNS) lists <strong>PCB 3090 Conducting Science with
Integrity</strong> at UNF, 3 credits, effective August 2025. UNF published a syllabus for a Spring 2026 section titled <em>Science
Integrity</em>, whose outcomes are about the <strong>responsible conduct of research (RCR)</strong>: its core principles, the federal
regulations, the history, current issues, how institutions handle departures from it, and reasoning through ethical dilemmas in
scientific research.</p>
<p><strong>Why a biology course on this.</strong> Federal research funders require it. The National Science Foundation requires that
undergraduates, graduate students and postdoctoral researchers it supports to do research receive RCR training, and the Public Health
Service (including NIH) defines research misconduct as fabrication, falsification or plagiarism. A semester course gives students who
want to do laboratory or field research the grounding that most universities otherwise provide through a short online module.</p>
''' + lo(
    ['Define and describe the core principles of the responsible conduct of research (UNF syllabus, outcome 1).',
     'List and explain the federal regulations that apply to research conduct (outcome 2).',
     'Review the history of responsible conduct of research in the sciences (outcome 3).',
     'Give examples of current issues in research conduct (outcome 4).',
     'Describe the procedures institutions follow when research departs from responsible conduct (outcome 5).',
     'Use moral reasoning to recognise and assess ethical dilemmas in scientific research, and make and defend decisions about them (outcomes 6–7).'],
    ['Commonly covered: keep a research record (lab notebook) that would satisfy an audit.',
     'Commonly covered: decide authorship and credit fairly, and recognise plagiarism and duplicate publication.',
     'Commonly covered: identify a conflict of interest and say how it should be disclosed.'],
    ['Responsible conduct of research: its principles.',
     'Federal regulations on research conduct and research misconduct.',
     'History of research ethics in the sciences.',
     'Contemporary issues.',
     'Institutional procedures for allegations of misconduct.',
     'Ethical reasoning applied to cases.'],
    ['Commonly covered: fabrication, falsification and plagiarism, and the line between misconduct and honest error.',
     'Commonly covered: data management, sharing and image manipulation.',
     'Commonly covered: authorship, peer review and publication.',
     'Commonly covered: mentor and trainee responsibilities; collaborative research.',
     'Commonly covered: protection of human research subjects and the welfare of laboratory animals.',
     'Commonly covered: conflicts of interest; rigour and reproducibility.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>UNF does not publish a textbook for PCB3090; check the syllabus.</li>
<li>Case studies are the usual teaching material for this subject; the federal and university sites under <em>Where to Learn More</em>
publish free ones.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
<li>Undergraduate research, and later graduate or medical research, where RCR training is a funding condition.</li>
<li>Research and laboratory careers in biology and the health sciences (for example O*NET <a
href="https://www.onetonline.org/link/summary/19-1029.00">19-1029.00 Biological Scientists, All Other</a> and <a
href="https://www.onetonline.org/link/summary/19-4021.00">19-4021.00 Biological Technicians</a>).</li>
<li>Research compliance and research administration (institutional review boards, research integrity offices).</li>
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The same subject in Florida: <a href="/courses/PHI4633">PHI4633</a> Biomedical Ethics (a philosophy course on related questions,
not a substitute), and the research integrity pages of <a href="https://research.ufl.edu/rcr/">the University of Florida (R4I@UF)</a>
and <a href="https://www.fau.edu/research/administration/integrity/responsible-conduct/">Florida Atlantic University</a>, which set
out the topics and training requirements.</li>
<li>UF's summary of the <a href="https://research.ufl.edu/rcr/training-requirements/national-science-foundation/">NSF RCR training
requirement</a>.</li>
<li>The federal <a href="https://ori.hhs.gov/">Office of Research Integrity</a> (HHS): misconduct case summaries, educational videos and
guidance.</li>
<li>The regulation itself: <a href="https://www.ecfr.gov/current/title-42/chapter-I/subchapter-H/part-93">42 CFR Part 93</a>, Public
Health Service policies on research misconduct, revised to apply to allegations received from January 1, 2026.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and hours</h3>
''' + table([('UNF', 'Conducting Science with Integrity', '3', 'not published')]) + '''
<p>UNF is the only public carrier. No contact hours are published; the guide's 45 is derived from ''' + CONV + '''</p>
<h3>Prerequisites and transfer</h3>
<p>No prerequisite is published. The number is upper-division (3000-level) and the course is new (August 2025). No other Florida public
institution carries PCB3090, so it will not match a course elsewhere by number; a student moving on to research at another university
may still be asked to complete that university's own RCR training module.</p>
<h2>AI Integration (Optional)</h2>
<p>Generative AI is now a research-integrity question in its own right: undisclosed AI-written text, invented citations and manipulated
images are all ways to misreport research. Expect the course to treat AI use as one of its contemporary issues, disclose any AI help you
use, and follow your instructor's policy.</p>'''
write('PCB3090', 'PCB3090: Conducting Science with Integrity', html, 3, 45,
      'None published. Offered only at UNF (3 credits, upper division, new in August 2025).',
      dict(summary='Only UNF carries PCB3090, at 3 credits. No contact hours or catalogue description are published.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('UNF', 'University of North Florida', 'Conducting Science with Integrity', 3, None,
                          'Not in UNF\'s 2025-26 or 2026-27 course lists; outcomes from a Spring 2026 syllabus.')]))
