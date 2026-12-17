# -*- coding: utf-8 -*-
"""Batch 304: draft for EEL5245.
    python scratchpad/b304/g.py   (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import lo, off, table, write  # noqa: E402

CONV = "Florida's convention of 15 contact hours per credit for a lecture course."
FP_SYL = 'https://floridapoly.edu/wp-content/uploads/2026/01/EEL-5245-01_SP-2026.pdf'
UWF_SEARCH = 'https://catalog.uwf.edu/search/?P=EEL%205245'
MIT = 'https://ocw.mit.edu/courses/6-334-power-electronics-spring-2007/'
CU = 'https://catalog.colorado.edu/search/?P=ECEN%205797'

html = '''<h2>Course Description</h2>
<p><strong>EEL5245</strong> is Florida's number for a <strong>graduate course in power electronics</strong>: the circuits that use
semiconductor switches to convert electric power from one form to another (ac to dc, dc to dc, dc to ac) efficiently and under control.
Power supplies, motor drives, solar inverters, battery chargers and electric-vehicle drivetrains are all power electronic converters. The
statewide (SCNS) title is <em>Power Electronics I (G)</em>. Three Florida public universities offer it, all at 3 credits:</p>
''' + table([('UCF', 'Power Electronics', '3', 'not published; no laboratory hours'),
             ('Florida Poly', 'Power Electronics', '3', '3 lecture hours a week, no laboratory (Spring 2026 syllabus)'),
             ('UWF', 'Advanced Topics in Power Electronics', '3', 'not published')]) + '''
<p><strong>What each university publishes:</strong></p>
<ul>
<li><strong>UCF</strong> (2026-27 graduate catalogue): <em>"Principles of power electronics, power semiconductor devices, inverter
topologies, switch-mode and resonant dc-to-dc converters, cyclo-converters, applications."</em> Offered in fall. UCF follows it with
<a href="/courses/EEL6246">EEL6246</a> Power Electronics II.</li>
<li><strong>Florida Poly</strong> (catalogue description, as printed on its Spring 2026 syllabus): <em>"Circuit topologies, analysis,
design and simulation of power electronic circuits such as power supplies and motor drives."</em> The syllabus adds that computer-aided
analysis and design are emphasised.</li>
<li><strong>UWF</strong> (2026-27 catalogue): <em>"Advanced topics and trend in power electronics such as converters topologies for
renewable energies and electric vehicles applications, Grid synchronization, power and voltage control, multilevel converters and wideband
gap semiconductors."</em> It is <strong>offered concurrently with <a href="/courses/EEL4241">EEL4241</a></strong>, the undergraduate
course of the same title, and graduate students are assigned additional work.</li>
</ul>
<h3>Two kinds of course under one number</h3>
<p>At <strong>UCF and Florida Poly</strong>, EEL5245 is the <strong>first graduate course</strong> in the subject: it works through the
standard converter families (rectifiers, dc-dc converters, inverters, resonant converters) and the switching devices behind them. At
<strong>UWF</strong>, the title and description describe an <strong>applications course</strong> on current developments (renewable energy
and electric-vehicle converters, grid connection, multilevel converters, wide-bandgap devices) taught alongside a senior undergraduate
course. Both are power electronics and the number transfers as one course, but a UWF student moving to UCF's EEL6246, or a UCF student
taking UWF's course, should compare topic lists. A quick test: if the syllabus spends most of the term on rectifier, buck/boost and
inverter analysis, it is the foundation course; if it spends most of it on grid-tied, EV and multilevel systems, it is the applications
course.</p>
''' + lo(
    ['Explain the characteristics and switching behaviour of power semiconductor devices (diodes, thyristors, power MOSFETs, IGBTs) and choose a device for an application.',
     'Analyse uncontrolled (diode) and controlled (thyristor) rectifiers and evaluate their output voltage, ripple and input power factor.',
     'Analyse switch-mode dc-dc converters (buck, boost, buck-boost and related topologies) in steady state.',
     'Analyse inverters and their pulse-width modulation (PWM) control of output voltage and frequency.',
     'Design a power electronic converter to meet a specification and check the design by circuit simulation.'],
    ['Analyse resonant converters and resonant pulse inverters (UCF names resonant dc-dc converters; Florida Poly\'s schedule has two weeks of resonant pulse inverters).',
     'Analyse ac voltage controllers and cycloconverters (UCF names cyclo-converters; Florida Poly\'s schedule ends with ac voltage controllers).',
     'Explain converter topologies for renewable energy and electric vehicles, grid synchronisation, and power and voltage control of grid-connected converters (UWF).',
     'Explain multilevel converters and the advantages of wide-bandgap (SiC and GaN) devices (UWF).',
     'Report on a new development in power electronics and present it (Florida Poly\'s final assessment).',
     'Recognise the ethical and professional responsibilities of the engineer (Florida Poly grades the IEEE Code of Ethics).'],
    ['Power semiconductor devices: diodes, thyristors, power transistors (MOSFET, IGBT) and their switching characteristics.',
     'Diode rectifiers and controlled rectifiers.',
     'Switch-mode dc-dc converters.',
     'Inverters and PWM techniques for voltage and frequency control.',
     'Circuit simulation of power converters (SPICE or similar).',
     'Applications: power supplies and motor drives.'],
    ['Resonant converters and resonant pulse inverters.',
     'AC voltage controllers and cycloconverters.',
     'Converters for renewable energy and electric vehicles; grid synchronisation; power and voltage control (UWF).',
     'Multilevel converters (UWF).',
     'Wide-bandgap semiconductors: silicon carbide and gallium nitride (UWF).',
     'Circuit design considerations: losses, heat, magnetics and filters.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Florida Poly's Spring 2026 section requires M. H. Rashid, <em>Power Electronics: Circuits, Devices and Applications</em> (Pearson,
4th edition) and Rashid, <em>SPICE and LTspice for Power Electronics and Electric Power</em> (CRC Press, 2024), with Rashid,
<em>Simulation and Analysis of Circuits for Power Electronics</em> (IET, 2025) as a reference. UCF and UWF publish no textbook in their
catalogues; buy the edition your instructor names.</li>
<li>Circuit simulation: LTspice (free) is what Florida Poly's section uses; other sections may use PSpice, PLECS or MATLAB/Simulink.</li>
<li>Your electronics notes: UCF requires its second electronics course first (see Special Information).</li>
</ul>
<h2>Career Pathways</h2>
<ul>
<li>Electrical engineering (O*NET <a href="https://www.onetonline.org/link/summary/17-2071.00">17-2071.00 Electrical Engineers</a>):
power conversion for utilities, renewable energy, battery storage and electric-vehicle charging.</li>
<li>Electronics engineering (O*NET <a href="https://www.onetonline.org/link/summary/17-2072.00">17-2072.00 Electronics Engineers, Except
Computer</a>): power supply and motor-drive design.</li>
<li>In Florida, power electronics work is found at electric utilities and solar and battery-storage developers, and in the aerospace and
defence electronics industry on the Space Coast and in Central Florida, which designs power supplies and motor drives for aircraft and
spacecraft.</li>
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The universities' own pages: <a href="''' + UWF_SEARCH + '''">UWF's catalogue entry for EEL 5245</a> and
<a href="''' + FP_SYL + '''">Florida Poly's Spring 2026 syllabus</a> (textbooks, outcomes and the week-by-week schedule).</li>
<li>The same subject in Florida under other numbers. Undergraduate: <a href="/courses/EEL4241">EEL4241</a> (FIU, UNF, USF, UWF),
<a href="/courses/EEL4242">EEL4242</a> (Florida Poly), <a href="/courses/EEL4242C">EEL4242C</a> (UF) and
<a href="/courses/EEL4243">EEL4243</a> (FAMU-FSU). Graduate: <a href="/courses/EEE5317C">EEE5317C</a> Introduction to Power
Electronics (UF), and the next course, <a href="/courses/EEL6246">EEL6246</a> Power Electronics II (UCF, UF; UWF titles it <em>Power
Electronics and Utility Applications</em>).</li>
<li>Similar courses outside Florida (similar courses, not equivalents for transfer): University of Colorado Boulder
<a href="''' + CU + '''">ECEN 5797 Introduction to Power Electronics</a> (switched-mode converters, steady-state and averaged ac modelling,
feedback loop and transformer design).</li>
<li>Free open material: MIT OpenCourseWare <a href="''' + MIT + '''">6.334 Power Electronics</a> (Spring 2007, graduate): modelling,
analysis and control; inverters, rectifiers and dc-dc converters; magnetic components and filters.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and hours</h3>
<p>All three universities offer EEL5245 at <strong>3 credits</strong>. Florida Poly's syllabus gives 3 lecture hours a week and no
laboratory; UCF's catalogue lists no laboratory hours; UWF publishes no hours. The guide's 45 is derived from ''' + CONV + '''</p>
<h3>Prerequisites and position</h3>
''' + table([('UCF', '<a href="/courses/EEE4309C">EEE 4309C</a> Electronics II (2026-27 graduate catalogue)'),
             ('Florida Poly', 'Graduate standing or department chair approval (Spring 2026 syllabus)'),
             ('UWF', 'None printed for EEL 5245; the paired undergraduate EEL 4241 requires EEE 3308')], head=('University', 'Prerequisites')) + '''
<p>Students should come with circuit analysis, electronics (diodes and transistors as switches), Fourier series and Laplace transforms. At
UCF the course is the first of a two-course sequence: <a href="/courses/EEL6246">EEL6246</a> Power Electronics II (soft switching,
small-signal modelling of PWM and resonant converters, control techniques, power factor correction) requires EEL 5245.</p>
<h3>Offered with an undergraduate course (UWF)</h3>
<p>UWF teaches EEL 5245 in the same room as the undergraduate EEL 4241, with extra work for graduate students. A UWF student who has
already taken EEL 4241 for undergraduate credit should ask the department, before registering, whether EEL 5245 can also count: paired
courses usually cannot both be counted for the same content.</p>
<h3>Transfer</h3>
<p>Graduate credit is accepted course by course by the receiving university's graduate school, usually up to a set number of credits.
Carry the syllabus, and check the difference between the foundation and applications versions described above.</p>
<h3>Licensure</h3>
<p>Power electronics belongs to the power side of electrical engineering. In Florida, the Professional Engineer licence follows the FE exam
and the NCEES PE exam (for this field, the Electrical and Computer: Power exam); check the current NCEES specification for the topics.</p>
<h2>AI Integration (Optional)</h2>
<p>AI assistants can explain a converter's operation, suggest a topology or draft a simulation netlist, and machine learning is being studied
for converter control and fault detection. But a converter design is only right if it meets the specification in simulation and on the
bench: a generated component value that is slightly wrong can overheat a switch or a magnetic core. Check every result against your own
steady-state analysis and a simulation, never treat a generated design as tested, and follow your instructor's policy on AI-assisted work
(Florida Poly's syllabus counts unauthorised AI use as an academic integrity violation).</p>'''

write('EEL5245', 'EEL5245: Power Electronics (graduate)', html, 3, 45,
      'Graduate standing in electrical engineering. UCF: EEE 4309C Electronics II. Florida Poly: graduate standing or department chair '
      'approval. UWF: none printed; its course is taught with the undergraduate EEL 4241 (prerequisite EEE 3308), so ask whether both can '
      'count before taking EEL 5245 after EEL 4241. Come with circuit analysis, electronics, Fourier series and Laplace transforms. UWF '
      'teaches advanced topics (renewables, electric vehicles, grid connection) rather than the foundation course UCF and Florida Poly teach; '
      'carry the syllabus when transferring.',
      dict(summary='All three universities offer it at 3 credits. Florida Poly gives 3 lecture hours a week; UCF lists no laboratory hours; UWF '
                   'publishes no hours. UWF titles it Advanced Topics in Power Electronics and teaches it with EEL 4241.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('UCF', 'University of Central Florida', 'Power Electronics', 3, None,
                          'Prerequisite EEE 4309C. Fall. Followed by EEL 6246 Power Electronics II.'),
                      off('FLPOLY', 'Florida Polytechnic University', 'Power Electronics', 3, None,
                          'Spring 2026 syllabus: 3 lecture hours a week, no lab; graduate standing or chair approval; Rashid texts and LTspice.'),
                      off('UWF', 'University of West Florida', 'Advanced Topics in Power Electronics', 3, None,
                          'Offered concurrently with EEL 4241; graduate students do additional work.')]))
