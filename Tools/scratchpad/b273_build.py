# -*- coding: utf-8 -*-
"""Batch 273: ETI2411, ETD2320, ETS1531C, ETI2542C, ETS2550, ETS1680C, ETS1681C, ETS2681C, ETS2424C, ETM1401C
(scheduled request check), and a corrected republish of ETD2320C (v1.1).

    python scratchpad/b273_build.py      (run from Tools/)

Sources read 2026-12-02:
  SCNS flat file (b270_look.py): ETI2411 FAMU 3, SFC 3 (eff. 2026-07-27); ETD2320 PHSC 3, UWF 3; ETD2320C PBSC 3, DSC 3,
      EFSC 4; ETS1531C FSCJ 3; ETI2542C VC 3; ETS2550 IRSC 3 (ETS2550C LSSC 3); ETS1680C, ETS1681C FSCJ 3 (eff.
      2026-08); ETS2681C no carrier; ETS2680C PBSC 3; ETS2424C SPC 3; ETM1401C CC 3.
  docs/All_StatewideInventory.xlsx (b271_inv.py): descriptions, outlines, outcomes and texts for every carrier
      (including Gulf Coast's ETS2681C and ETS2680C rows, which the flat file no longer carries).
  FSCJ Coursedog (b273_fscj.py) and catalog.fscj.edu/courses/{1096231,1222811,1222821}: outcomes and hour outlines.
  Valencia catalogue (ETI page and search): ETI 2542C 3 cr, 2 lecture + 2 lab, $43 fee, EET 1084C.
  Indian River smartcatalogiq ets-2550: prereq ETS 2676 grade C, lab fee $20.
  Pasco-Hernando 2026-27 smartcatalogiq etd-2320: 45 class hours, lab fee. UWF catalogue search ETD 2320: 3 sh, Civil
      Engineering and Construction Management.
  Gulf Coast current ETS course page: no ETS 2680C or 2681C; ETS 2604/2604L and ETS 2606C robotics.
  SPC courses.spcollege.edu ETS-2424C. Chipola archived syllabus etm1401c (Amatrol Mechanical Drives 1, outcomes).
  O*NET (b272_onet.py): 49-9062 $61,660; 17-3024.01 $73,900; 49-9041 $64,520; 51-9161 $50,690; 17-3026 $66,120;
      51-8031 $60,020; 19-4021 $57,510; 17-3023 $78,190 (2025 medians; 2025-35 outlooks). 49-2094 and 17-3013 from b272.
  VCCS course pages (b273_vccsdesc.py): ELE 237, ELE 239, MEC 140, MEC 113, DRF 231.
"""
import sys

sys.path.insert(0, 'scratchpad')
from b262_common import li, ul, a, c, write, off, table  # noqa: E402

ON = 'https://www.onetonline.org/link/summary/'
VCCS = 'https://courses.vccs.edu/courses/'
ELE237 = VCCS + 'ELE237-HumanMachineInterfaceSystems'
ELE239 = VCCS + 'ELE239-ProgrammableControllers'
MEC140 = VCCS + 'MEC140-IntroductiontoMechatronics'
MEC113 = VCCS + 'MEC113-MaterialsandProcessesofIndustry'
DRF231 = VCCS + 'DRF231-ComputerAidedDraftingI'
FSCJ = 'https://catalog.fscj.edu/courses/'
VC_ETI = 'https://catalog.valenciacollege.edu/coursedescriptions/coursesoffered/eti/'
IRSC_2550 = 'https://irsc.smartcatalogiq.com/en/current/catalog/courses/ets-engineering-technology/2000/ets-2550'
PH_2320 = ('https://phsc.smartcatalogiq.com/en/2026-2027/catalog-and-student-handbook/courses/'
           'etd-engineering-technology-drafting/2000/etd-2320')
UWF_2320 = 'https://catalog.uwf.edu/search/?P=ETD%202320'
GC_ETS = 'https://www.gulfcoast.edu/catalog/current/courses/ets/index.html'
SPC_2424 = 'https://courses.spcollege.edu/description/ETS-2424C/expopup'
CC_1401 = 'https://www.chipola.edu/archived-course-syllabi/etm1401c/'
LOTO = 'https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147'


def onet(soc, name, text):
    return '%s (O*NET %s): %s' % (name, a(ON + soc, soc[:7]), text)


def box(text, title='Limited information.'):
    return '<div class="alert alert-warning"><strong>%s</strong> %s</div>' % (title, text)


def note(text, title='One college.'):
    return '<div class="alert alert-info"><strong>%s</strong> %s</div>' % (title, text)


def ai(text):
    return '<h2>AI Integration (Optional)</h2><p>' + text + ' Follow your instructor&rsquo;s policy on AI use.</p>'


def otable(rows):
    return table(['Institution', 'Its title', 'Credits', 'Notes'], [[r[0], r[1], str(r[2]), r[3]] for r in rows])


ROBOT = onet('17-3024.01', 'Robotics and automation technicians', 'median $73,900 (2025); average growth (3&ndash;4%) '
             'to 2035. The O*NET group that covers electro-mechanical and mechatronics technicians.')
MECH = onet('49-9041.00', 'Industrial machinery mechanics', 'install, maintain and repair production machinery. Median '
            '$64,520 (2025); much faster than average growth (7% or more) to 2035.')
EREP = onet('49-2094.00', 'Electrical and electronics repairers, commercial and industrial equipment', 'median $74,090 '
            '(2025); little or no change in employment to 2035.')
EETT = onet('17-3023.00', 'Electrical and electronic engineering technicians', 'median $78,190 (2025); slower than '
            'average growth (1&ndash;2%) to 2035.')
IET = onet('17-3026.00', 'Industrial engineering technicians', 'median $66,120 (2025); average growth (3&ndash;4%).')
DRAFT = onet('17-3013.00', 'Mechanical drafters', 'median $71,550 (2025); O*NET projects a decline (&minus;1% or lower) '
             'to 2035, which is why CAD is now taught as a tool for many technical jobs rather than a job in itself.')

# ================================================================ ETI2411
html = (
    '<h2>Course Description</h2>' +
    note('ETI2411 is carried by two Florida public institutions, and they teach <strong>two different courses</strong> '
         'under it: an engineering technology course in manufacturing processes at Florida A&amp;M University, and an '
         'introduction to biomanufacturing for biotechnology students at Santa Fe College. Read the section for your '
         'institution.', 'Two courses under one number.') +
    '<h3>Florida A&amp;M University: <em>Manufacturing Process</em></h3>'
    '<p>FAMU&rsquo;s record describes a lecture course &ldquo;designed to introduce various aspects of manufacturing '
    'including materials, processes and equipments&rdquo;. &ldquo;The first part of the lecture series covers the '
    'background of traditional manufacturing processes. The second part emphasizes the machine tools, assembly and '
    'non-traditional process.&rdquo; It asks for basic algebra and basic computer knowledge. FAMU&rsquo;s catalogue '
    'could not be read for this guide, so check the current FAMU catalogue and syllabus for the topics and hours.</p>'
    '<h3>Santa Fe College: <em>Introduction to Manufacturing</em></h3>'
    '<p>Santa Fe&rsquo;s course, added to the statewide numbering system for 2026&ndash;27, is &ldquo;intended for '
    'biotechnology majors&rdquo;. It introduces &ldquo;the processes and materials used in today&rsquo;s manufacturing '
    'environments including the medical diagnostic, biopharmaceutical and medical device sectors&rdquo;, so that '
    'students &ldquo;gain an appreciation for working in a regulated environment&rdquo;. Its topics are the departments '
    'of a company, regulatory agencies, current good manufacturing and laboratory practices, safety, engineering '
    'controls, aseptic and sterile processing, inventory management and documentation. It is taken with the laboratory '
    'ETI 2411L, which walks through &ldquo;a typical biotechnology procedure with the appropriate manufacturing '
    'documentation including batch records, raw materials, and excursions&rdquo;.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>What both courses share:</p>' + li([
        'Describe how a manufactured product moves from design to finished goods, and the departments involved.',
        'Explain why process control, documentation and safety are needed to make a product of consistent quality.',
        'Use the vocabulary of manufacturing: materials, processes, equipment, inventory and quality control.',
    ]) + '<h3>Optional Outcomes</h3>' + li([
        'Classify the traditional processes (casting, forming, machining, joining) and the materials they use (FAMU).',
        'Describe machine tools, assembly and non-traditional processes such as electrical discharge, laser and '
        'water-jet machining (FAMU).',
        'Classify products as medical devices, diagnostics or biopharmaceuticals and compare how each is regulated '
        '(Santa Fe).',
        'Describe cleanroom classifications, protocols and monitoring, and use aseptic technique (Santa Fe).',
        'Explain quarantine and release, lot numbers and labelling in inventory control (Santa Fe).',
        'Identify batch records, test records, excursions and corrective and preventive action (CAPA) plans (Santa '
        'Fe).',
        'Name the critical control points in HVAC, product flow and water purification (Santa Fe).',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'The organisation of a manufacturing company', 'From idea to product', 'Process control and quality',
        'Safety in production']) +
    '<h3>Optional Topics</h3>' + li([
        'Engineering materials and their properties (FAMU)', 'Casting, forming, machining and joining (FAMU)',
        'Machine tools and assembly (FAMU)', 'Non-traditional processes (FAMU)',
        'Regulatory agencies and the Code of Federal Regulations (Santa Fe)', 'Cleanrooms (Santa Fe)',
        'Upstream and downstream processing (Santa Fe)', 'Process and product validation, batch records, CAPA '
        '(Santa Fe)', 'Engineering controls: HVAC, building design, water purification (Santa Fe)']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'FAMU&rsquo;s version: a manufacturing processes textbook of the instructor&rsquo;s choice.',
        'Santa Fe&rsquo;s version: Santa Fe files no textbook; the FDA&rsquo;s current good manufacturing practice '
        'regulations (21 CFR parts 210, 211 and 820) are the subject&rsquo;s primary sources.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        IET,
        onet('51-9161.00', 'CNC tool operators', 'median $50,690 (2025); O*NET projects a decline (&minus;1% or lower) '
             'to 2035.') + ' (FAMU&rsquo;s version)',
        onet('19-4021.00', 'Biological technicians', 'median $57,510 (2025); much faster than average growth (7% or '
             'more).') + ' Biomanufacturing technicians in Florida&rsquo;s medical device and biopharmaceutical plants '
        'start here (Santa Fe&rsquo;s version).',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'In Florida under other numbers: ' + c('ETI1420') + ' Manufacturing Processes and Materials (13 colleges), the '
        'most common Florida course on FAMU&rsquo;s subject; ' + c('ETI2411C') + ', a number FAMU and three colleges '
        'use for different processes courses.',
        'A similar course to FAMU&rsquo;s, not an equivalent for transfer: ' + a(MEC113, 'Virginia&rsquo;s Community '
        'Colleges, MEC 113 Materials and Processes of Industry') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>'
    '<p>Both institutions list ETI 2411 at 3 credits; neither publishes contact hours. 45 is the Florida convention for '
    'a 3-credit lecture course. Santa Fe pairs it with the laboratory ETI 2411L.</p>' + otable([
        ('Florida A&amp;M University', 'Manufacturing Process', 3, 'Basic algebra and computer knowledge.'),
        ('Santa Fe College', 'Introduction to Manufacturing', 3, 'For biotechnology majors; with ETI 2411L.'),
    ]) +
    '<h3>Transfer</h3><p>The shared number does not make the two courses interchangeable: a FAMU engineering technology '
    'student and a Santa Fe biotechnology student learn different things. Keep the syllabus, and expect a receiving '
    'programme to judge the course by its content.</p>'
    + ai('An assistant can explain a process or summarise a regulation. Check every regulatory citation against the '
         'eCFR and FDA guidance; generated answers often confuse device, drug and laboratory rules.')
)
write('ETI2411', {
    'title': 'Manufacturing Process', 'html_content': html, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'Basic algebra and basic computer knowledge at FAMU. Santa Fe lists no prerequisite; its course '
                     'is for biotechnology majors and is taken with the laboratory ETI 2411L.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'FAMU (manufacturing processes) and Santa Fe (biomanufacturing), both 3 credits.',
        'hours_source': 'derived', 'derived_contact_hours': 45,
        'derivation': 'Florida convention: 45 hours for a 3-credit lecture course.',
        'offerings': [off('FAMU', 'Florida A&M University', 'Manufacturing Process', 3),
                      off('SFC', 'Santa Fe College', 'Introduction to Manufacturing', 3, 'With ETI 2411L.')],
    },
})

# ================================================================ ETD2320
CAD_OUT = [
    'Set up the AutoCAD drawing environment: units, limits, templates, drawing aids and layers.',
    'Create and edit geometry with the draw and modify commands, using absolute, relative and polar coordinates.',
    'Change the display (zoom, pan, views) and query a drawing.',
    'Apply text and dimensions to a drawing.',
    'Organise and store drawing files, and plot accurately scaled drawings.',
    'Combine drawing elements into a finished project drawing.',
]
CAD_TOP = ['The AutoCAD interface and file management', 'Coordinates, grid, snap and object snaps',
           'Drawing and editing commands', 'Layers, linetypes and lineweights', 'Text and dimensioning',
           'Orthographic and multiview drawings', 'Layouts, scale and plotting']
html = (
    '<h2>Course Description</h2>'
    '<p><strong>ETD2320</strong> is a first course in computer-aided drafting at two Florida public institutions, each '
    'at 3 credits. Pasco-Hernando State College calls it <em>Computer Aided Drafting I</em>: &ldquo;an introduction to '
    'using AutoCAD software and preparing elementary project drawings. Understanding of drafting principles and the use '
    'of computers (Windows) is recommended.&rdquo; It lists 45 class hours and a lab fee (' +
    a(PH_2320, 'Pasco-Hernando, ETD 2320') + ').</p>'
    '<p>The University of West Florida calls it <em>Computer Aided Design</em>, offered by its Department of Civil '
    'Engineering and Construction Management: it &ldquo;provides in-depth, hands on experience using a single, '
    'industry-standard CAD application&rdquo;, with application mode settings, drawing aids, shortcuts and other '
    'features used on real-world projects (' + a(UWF_2320, 'UWF, ETD 2320') + '). UWF&rsquo;s course record adds '
    'orthographic, auxiliary and section views, assembly drawings and blocks, and pictorial drawings, all in AutoCAD.</p>'
    '<p>The same course with the laboratory written into the number is ' + c('ETD2320C') + ' (Palm Beach State, '
    'Daytona State, Eastern Florida).</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3>' + li(CAD_OUT) +
    '<h3>Optional Outcomes</h3>' + li([
        'Produce auxiliary views, section views and assembly drawings (UWF).',
        'Create pictorial (isometric) drawings (UWF).',
        'Use blocks and object properties to organise a drawing (UWF).',
        'Explain trends and innovations in CAD technology (UWF).',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li(CAD_TOP) +
    '<h3>Optional Topics</h3>' + li(['Auxiliary and section views', 'Blocks and assemblies', 'Pictorial drawings',
                                     'Templates']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Autodesk AutoCAD; Autodesk offers free educational licences to students.',
        'UWF&rsquo;s course record names an SDC Publications AutoCAD tutorial (Shih, <em>AutoCAD Tutorial: First '
        'Level: 2D Fundamentals</em>); use the edition for the current release.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        DRAFT,
        onet('17-3011.00', 'Architectural and civil drafters', 'median $66,150 (2025); faster than average growth '
             '(5&ndash;6%). UWF teaches the course in civil engineering and construction management.'),
        IET,
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        a(PH_2320, 'Pasco-Hernando State College, ETD 2320') + ' and ' + a(UWF_2320, 'University of West Florida, ETD '
        '2320') + '.',
        'In Florida under other numbers: ' + c('ETD2320C') + ' (three colleges, with laboratory), ' + c('ETD1320') +
        ' and ' + c('ETD1320C') + ' Introduction to CAD.',
        'A similar course, not an equivalent for transfer: ' + a(DRF231, 'Virginia&rsquo;s Community Colleges, DRF 231 '
        'Computer Aided Drafting I') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>'
    '<p>Both list it at 3 credits. Pasco-Hernando publishes 45 class hours; UWF does not publish hours.</p>' + otable([
        ('Pasco-Hernando State College', 'Computer Aided Drafting I', 3, '45 class hours; lab fee; drafting principles '
         'and Windows recommended.'),
        ('University of West Florida', 'Computer Aided Design', 3, 'Civil Engineering and Construction Management; '
         'may not be repeated for credit.'),
    ]) +
    '<h3>Transfer</h3><p>ETD 2320 and ETD 2320C are the same subject; the C records a laboratory. UWF&rsquo;s catalogue '
    'names ETD 1320C, ETD 2320 and ETD 2320C together in its transfer credit information; check how a Florida college '
    'CAD course is applied to the UWF degree.</p>'
    + ai('A chatbot can explain an AutoCAD command or write an AutoLISP routine. Check generated commands in the release '
         'you are using, and check every dimension yourself: a drawing that looks right but is off-scale fails in the '
         'field.')
)
write('ETD2320', {
    'title': 'Computer Aided Drafting I (AutoCAD)', 'html_content': html, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'None required at Pasco-Hernando (an understanding of drafting principles and of Windows is '
                     'recommended) or at UWF.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Pasco-Hernando and UWF, both 3 credits; Pasco-Hernando publishes 45 class hours.',
        'hours_source': 'mixed', 'derived_contact_hours': 45,
        'derivation': 'Pasco-Hernando publishes 45; Florida convention for a 3-credit course.',
        'offerings': [off('PHSC', 'Pasco-Hernando State College', 'Computer Aided Drafting I', 3, 'Lab fee.', 45),
                      off('UWF', 'University of West Florida', 'Computer Aided Design', 3)],
    },
})

# ================================================================ ETD2320C (v1.1, corrected)
html = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-info"><strong>Corrected December 2026.</strong> An earlier version of this page gave 4 '
    'credits and 80 contact hours for every college. Palm Beach State and Daytona State list ETD2320C at 3 credits; '
    'only Eastern Florida lists 4.</div>'
    '<p><strong>ETD2320C</strong> is a first course in AutoCAD, with laboratory, at three Florida public colleges. '
    'Palm Beach State (<em>Introduction to AutoCAD</em>) teaches &ldquo;the skills needed to operate the hardware and '
    'software involving CAD&rdquo;; Daytona State (<em>Computer Aided Drafting I (AutoCAD) and Lab</em>) calls it '
    '&ldquo;a first course in computer aided drafting covering equipment, drawing setup, creating geometry, use of '
    'text, dimensioning, plotting and file management&rdquo;; Eastern Florida (<em>AutoCAD Fundamentals</em>, 4 '
    'credits) teaches &ldquo;the skills required for successful operation of computer aided drafting (CAD) hardware and '
    'software&rdquo;.</p>'
    '<p>The lecture form is ' + c('ETD2320') + ' (Pasco-Hernando, UWF).</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3>' + li(CAD_OUT) +
    '<h3>Optional Outcomes</h3>' + li([
        'Identify the components of a CAD workstation and their functions (Daytona State).',
        'Produce isometric drawings and a working drawing (Daytona State).',
        'Use blocks, attributes, external references, viewports and paper space (Palm Beach State).',
        'Customise toolbars and system variables (Palm Beach State).',
        'Identify object, centre, hidden and phantom lines and plan layers for objects, dimensions and text (Eastern '
        'Florida).',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li(CAD_TOP) +
    '<h3>Optional Topics</h3>' + li(['Blocks, attributes and external references', 'Isometric drawing',
                                     'Viewports and paper space', 'Workstation hardware']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Autodesk AutoCAD; Autodesk offers free educational licences to students.',
        'A CAD laboratory or a computer that can run AutoCAD.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([DRAFT, IET]) +
    '<h2>Where to Learn More</h2>' + ul([
        'In Florida under other numbers: ' + c('ETD2320') + ' (lecture form), ' + c('ETD1320') + ' and ' +
        c('ETD1320C') + ' Introduction to CAD.',
        'A similar course, not an equivalent for transfer: ' + a(DRF231, 'Virginia&rsquo;s Community Colleges, DRF 231 '
        'Computer Aided Drafting I') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>'
    '<p>Palm Beach State and Daytona State list 3 credits, Eastern Florida 4. None publishes total contact hours; 60 is '
    'the Florida convention for a 3-credit C course.</p>' + otable([
        ('Palm Beach State College', 'Introduction to AutoCAD', 3, ''),
        ('Daytona State College', 'Computer Aided Drafting I (AutoCAD) and Lab', 3, ''),
        ('Eastern Florida State College', 'AutoCAD Fundamentals', 4, 'No prerequisite.'),
    ]) +
    '<h3>Transfer</h3><p>A student moving from Eastern Florida carries 4 credits where the other two colleges give 3; '
    'check how the receiving programme applies the extra credit.</p>'
    + ai('A chatbot can explain an AutoCAD command. Check generated commands in your release, and check every dimension '
         'yourself.')
)
write('ETD2320C', {
    'title': 'Computer Aided Drafting I (AutoCAD) with Lab', 'html_content': html, 'credits': 3, 'contact_hours': 60,
    'prerequisites': 'None listed by Palm Beach State, Daytona State or Eastern Florida.',
    'version': '1.1',
    'offering_notes': {
        'summary': 'Palm Beach State and Daytona State 3 credits, Eastern Florida 4.', 'hours_source': 'derived',
        'derived_contact_hours': 60, 'derivation': 'Florida convention: 60 hours for a 3-credit C course.',
        'offerings': [off('PBSC', 'Palm Beach State College', 'Introduction to AutoCAD', 3),
                      off('DSC', 'Daytona State College', 'Computer Aided Drafting I (AutoCAD) and Lab', 3),
                      off('EFSC', 'Eastern Florida State College', 'AutoCAD Fundamentals', 4)],
    },
})

# ================================================================ ETS1531C
html = (
    '<h2>Course Description</h2>' +
    note('Only Florida State College at Jacksonville (FSCJ) carries ETS1531C among Florida&rsquo;s public colleges. '
         'What follows is from FSCJ&rsquo;s own course outline.') +
    '<p><strong>ETS1531C Human Machine Interface and Systems Graphics</strong> (3 credits) &ldquo;teaches the knowledge '
    'and skills needed to configure a computer display for the graphics of a process and its control system, using a '
    'Human Machine Interface (HMI) software package. Topics include designing process graphics, designing alarm '
    'indicators, setting up trending graphs, establishing data logging files, linking the various process input to the '
    'graphic objects created, and linking the process inputs and outputs for display and data logging&rdquo; (' +
    a(FSCJ + '1096231', 'FSCJ, ETS 1531C') + ').</p>'
    '<p>FSCJ&rsquo;s outline gives 60 contact hours in four 15-hour parts: HMIs and programmable logic controllers for '
    'process control, types of HMI displays, Rockwell Automation HMI software, and laboratories. The laboratories are '
    'built on a graphic terminal and a computer-based HMI package: a motor starter, analog and digital displays, a pump '
    'and tank, alarms, math operations, security, trend charts and data logging, and animation. The prerequisite is EST '
    '1540C, FSCJ&rsquo;s introductory instrumentation and process control course.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>FSCJ&rsquo;s stated outcomes:</p>' + li([
        'Define the essential components of an integrated HMI system.',
        'Match computer graphic icons to real field equipment.',
        'Identify the computer input and output signals and their equipment destinations.',
        'Route data flow between the computer and the controlled machines.',
        'Implement manual override appropriately.',
        'Perform computer-based system and machine troubleshooting.',
    ]) + '<h3>Optional Outcomes</h3>' + li([
        'Set up user security and access levels on an HMI.',
        'Build animated graphics that show a process moving.',
        'Apply alarm management practice so that operators see the alarms that matter.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'HMIs and PLCs in process control', 'Types of HMI displays: operator terminals and computer-based HMIs',
        'Tags and linking graphic objects to PLC data', 'Process graphics', 'Alarms', 'Trends and data logging',
        'Security', 'Rockwell Automation HMI software']) +
    '<h3>Optional Topics</h3>' + li(['Animation', 'Math operations and subprograms', 'Alarm management standards',
                                     'Connecting HMIs to SCADA']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Rockwell Automation HMI software and Allen-Bradley PanelView graphic terminals, which FSCJ&rsquo;s labs use '
        '(the software named in the outline depends on what the lab has installed).',
        'A PLC trainer to supply the process data the screens display.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        ROBOT, EREP,
        onet('51-8031.00', 'Water and wastewater treatment plant operators', 'run plants from HMI screens. Median '
             '$60,020 (2025); O*NET projects a decline (&minus;1% or lower) to 2035, with 10,000 openings a year from '
             'retirements.'),
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        a(FSCJ + '1096231', 'FSCJ catalogue, ETS 1531C') + '.',
        'In Florida: SCADA systems, which build on HMIs, as ' + c('ETS2550') + ' (Indian River) and ' + c('ETS2550C') +
        ' (Lake-Sumter).',
        'A similar course, not an equivalent for transfer: ' + a(ELE237, 'Virginia&rsquo;s Community Colleges, ELE 237 '
        'Human Machine Interface Systems') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>'
    '<p>FSCJ lists 3 credits and an outline of 60 contact hours (four parts of 15).</p>' + otable([
        ('Florida State College at Jacksonville', 'Human Machine Interface and Systems Graphics', 3,
         'Prerequisite EST 1540C; 60 contact hours.')]) +
    '<h3>Transfer</h3><p>No other Florida public college carries the number. A student moving to another college '
    'should keep the syllabus and lab list; HMI work is often taught inside a PLC or SCADA course elsewhere.</p>'
    + ai('An assistant can explain a tag structure or suggest an alarm philosophy. Never let a generated screen or tag '
         'mapping reach a running process untested: check every tag address against the PLC program on a trainer '
         'first.')
)
write('ETS1531C', {
    'title': 'Human Machine Interface and Systems Graphics', 'html_content': html, 'credits': 3, 'contact_hours': 60,
    'prerequisites': 'EST 1540C (FSCJ).',
    'version': '1.0',
    'offering_notes': {
        'summary': 'FSCJ only, 3 credits, 60 contact hours in its outline.', 'hours_source': 'published',
        'derived_contact_hours': 60, 'derivation': 'FSCJ outline: four parts of 15 contact hours.',
        'offerings': [off('FSCJ', 'Florida State College at Jacksonville',
                          'Human Machine Interface and Systems Graphics', 3, 'EST 1540C.', 60)],
    },
})

# ================================================================ ETI2542C
html = (
    '<h2>Course Description</h2>' +
    note('Only Valencia College carries ETI2542C among Florida&rsquo;s public colleges.') +
    '<p><strong>ETI2542C Industry 4.0 and Automation Control with PLCs</strong> (3 credits; 2 lecture and 2 laboratory '
    'hours a week) is &ldquo;an introductory coverage of fundamentals of PLCs and PLC networking with emphasis on '
    'Industry 4.0 technology, smart automation, logic controllers, and process control. Students will explore effective '
    'network communication schemes between PLC system components, programming, and troubleshooting. Laboratory '
    'projects will provide an in-depth understanding and hands-on experience with use of Allen-Bradley processor, '
    'RSLogix software, data base collection and manipulation&rdquo; (' + a(VC_ETI, 'Valencia, ETI courses') + ').</p>'
    '<p>Valencia&rsquo;s course record names four units: Industry 4.0 and automation technologies; PLC networking '
    'principles and security; PLC operation, automation and programming; and PLC control logic, diagrams and '
    'organisation. The prerequisite is EET 1084C (or department approval), and there is a $43 special fee.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3>' + li([
        'Explain Industry 4.0: connected machines, smart automation and the use of production data.',
        'Describe the hardware of a PLC system and how its inputs, outputs and processor work.',
        'Write, download and test ladder logic programs on an Allen-Bradley PLC with RSLogix.',
        'Configure network communication between PLCs and other system components.',
        'Explain basic security for networked control systems.',
        'Collect PLC data into a database and work with it.',
        'Troubleshoot PLC programs and hardware.',
    ]) + '<h3>Optional Outcomes</h3>' + li([
        'Apply PLCs to process control loops.',
        'Organise a larger program into routines and document it.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Industry 4.0 and automation technologies', 'PLC hardware and operation', 'Ladder logic programming in RSLogix',
        'Timers, counters and data handling', 'PLC networking',
        'Network security for control systems', 'Data collection and databases', 'Troubleshooting']) +
    '<h3>Optional Topics</h3>' + li(['Process control', 'Program organisation and documentation']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Allen-Bradley PLC trainers and Rockwell RSLogix / Studio 5000 software, which Valencia names.',
        'The ISA/IEC 62443 series is the standard for industrial control system security that the networking unit '
        'introduces.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([ROBOT, EREP, EETT,
                                     'Automation technicians in Central Florida&rsquo;s manufacturing, distribution '
                                     'and theme-park industries.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(VC_ETI, 'Valencia College catalogue, ETI courses') + '.',
        'In Florida under other numbers: the PLC courses ' + c('ETS1542C') + ' and ' + c('CET2127C') + '.',
        'A similar course, not an equivalent for transfer: ' + a(ELE239, 'Virginia&rsquo;s Community Colleges, ELE 239 '
        'Programmable Controllers') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>'
    '<p>Valencia lists 3 credits, 2 lecture and 2 laboratory hours a week: 60 contact hours over a 15-week term.</p>' +
    otable([('Valencia College', 'Industry 4.0 and Automation Control with PLCs', 3,
             '2 lecture + 2 lab hours; EET 1084C or department approval; $43 fee.')]) +
    '<h3>Transfer</h3><p>No other Florida public college carries the number. Its PLC content overlaps the PLC courses '
    'other colleges teach; keep the syllabus to show the networking and Industry 4.0 work.</p>'
    + ai('An assistant can explain an instruction or draft a ladder routine. Test every generated rung in a simulator or '
         'on a trainer before it controls equipment, and never share a plant&rsquo;s network details with a public '
         'chatbot.')
)
write('ETI2542C', {
    'title': 'Industry 4.0 and Automation Control with PLCs', 'html_content': html, 'credits': 3, 'contact_hours': 60,
    'prerequisites': 'EET 1084C or department approval (Valencia).',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Valencia only, 3 credits, 2 lecture + 2 lab hours a week.', 'hours_source': 'published',
        'derived_contact_hours': 60, 'derivation': '4 hours a week over 15 weeks (Valencia catalogue).',
        'offerings': [off('VC', 'Valencia College', 'Industry 4.0 and Automation Control with PLCs', 3,
                          'EET 1084C; $43 fee.', 60)],
    },
})

# ================================================================ ETS2550
SCADA_OUT = [
    'Define the purpose, elements and layout of a typical SCADA system.',
    'Explain what makes a SCADA system real-time.',
    'Explain the use of actuators and sensors as control elements of a SCADA system.',
    'Detail how SCADA remote control works.',
    'Describe the operation of master terminal units (MTUs) and remote terminal units (RTUs).',
    'Present the communication methods between RTUs and the MTU.',
    'Illustrate the basics of the human machine interface (HMI).',
    'Debate the economics of implementing a SCADA system.',
    'Analyse and assess the security concerns of SCADA systems.',
    'Operate and troubleshoot a typical SCADA system in a laboratory setup.',
]
html = (
    '<h2>Course Description</h2>' +
    note('Only Indian River State College carries ETS2550 among Florida&rsquo;s public colleges. Lake-Sumter teaches '
         'the subject with a laboratory as ' + c('ETS2550C') + '.') +
    '<p><strong>ETS2550 SCADA Systems</strong> (3 credits): &ldquo;students learn the basic Supervisory, Control, and '
    'Data Acquisition (SCADA) systems that are widely used in industrial controls. Topics include typical application '
    'uses, common system components, human-machine interface, communications infrastructure, SCADA generational '
    'architectures, and security&rdquo; (' + a(IRSC_2550, 'Indian River, ETS 2550') + '). The prerequisite is ETS 2676 '
    'with a C or higher, and a $20 lab fee is listed for Fall 2026: the last outcome is to operate and troubleshoot a '
    'SCADA system in the laboratory.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>Indian River&rsquo;s stated outcomes:</p>' + li(SCADA_OUT) +
    '<h3>Optional Outcomes</h3>' + li([
        'Compare monolithic, distributed, networked and Internet of Things SCADA architectures.',
        'Relate SCADA security to the ISA/IEC 62443 standards and to incidents in utilities.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'What SCADA is and where it is used: utilities, pipelines, water, manufacturing',
        'Field devices: sensors and actuators', 'RTUs, PLCs and the master station', 'Communications: radio, telephone, '
        'serial and Ethernet; protocols', 'The HMI: graphics, alarms, trends, historians', 'SCADA generations and '
        'architectures', 'Economics of a SCADA system', 'Security of SCADA systems', 'Laboratory operation and '
        'troubleshooting']) +
    '<h3>Optional Topics</h3>' + li(['Industrial protocols such as Modbus and DNP3', 'Cloud and IoT SCADA']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Indian River files Stuart A. Boyer, <em>SCADA: Supervisory Control and Data Acquisition</em>, 4th edition '
        '(ISA).',
        'A SCADA or HMI software package connected to PLC trainers in the laboratory.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        onet('51-8031.00', 'Water and wastewater treatment plant operators', 'median $60,020 (2025); decline '
             '(&minus;1% or lower) to 2035, with openings from retirements. Florida&rsquo;s utilities run their '
             'plants and lift stations through SCADA.'),
        EETT, ROBOT,
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        a(IRSC_2550, 'Indian River State College, ETS 2550') + '.',
        'In Florida under other numbers: ' + c('ETS2550C') + ' (Lake-Sumter, with laboratory); the HMI course ' +
        c('ETS1531C') + ' (FSCJ); Indian River&rsquo;s prerequisite ' + c('ETS2676') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>'
    '<p>Indian River lists 3 credits and does not publish contact hours; 45 is the Florida convention for a 3-credit '
    'course without a C suffix. The lab fee shows that part of the time is spent at a SCADA station.</p>' + otable([
        ('Indian River State College', 'SCADA Systems', 3, 'ETS 2676 with a C or higher; $20 lab fee (Fall 2026).')]) +
    '<h3>Transfer</h3><p>ETS 2550 and ETS 2550C are the same subject; the C records a laboratory.</p>'
    + ai('An assistant can explain a protocol or a SCADA architecture. Never paste a real system&rsquo;s addresses, '
         'passwords or network layout into a public chatbot: that information is exactly what attackers of control '
         'systems look for.')
)
write('ETS2550', {
    'title': 'SCADA Systems', 'html_content': html, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'ETS 2676 with a grade of C or higher (Indian River).',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Indian River only, 3 credits.', 'hours_source': 'derived', 'derived_contact_hours': 45,
        'derivation': 'Florida convention: 45 hours for a 3-credit course.',
        'offerings': [off('IRSC', 'Indian River State College', 'SCADA Systems', 3, 'ETS 2676, grade C; $20 lab fee.')],
    },
})

# ================================================================ ETS1680C
html = (
    '<h2>Course Description</h2>' +
    note('Only Florida State College at Jacksonville (FSCJ) carries ETS1680C, new in August 2026. What follows is from '
         'FSCJ&rsquo;s own course outline.') +
    '<p><strong>ETS1680C Mechatronics I</strong> (3 credits) &ldquo;covers the fundamentals of digital logic and an '
    'introduction to programmable logic controllers (PLCs) in a complex mechatronic system. Students will learn the '
    'role PLCs play within a mechatronic system or subsystem; students will explore basic elements of PLC functions by '
    'writing and testing programs to control them. Course will teach students how to identify malfunctioning PLCs, as '
    'well as to apply troubleshooting strategies to identify and localize problems caused by PLC hardware&rdquo; (' +
    a(FSCJ + '1222811', 'FSCJ, ETS 1680C') + ').</p>'
    '<p>FSCJ&rsquo;s outline gives 60 contact hours in five 12-hour parts: mechatronics sensors (proximity, inductive, '
    'capacitive and optical, leading to the NC3 Fundamentals of Sensors Technology certification), closed-loop control, '
    'PLCs, programmable motion control, and troubleshooting. The PLC part works through modular production stations: a '
    'stacking magazine, a conveyor and a handling (pick-and-place) station, first separately and then combined. The '
    'prerequisite is ETS 1542C, FSCJ&rsquo;s PLC course; ' + c('ETS1681C') + ' Mechatronics II follows.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>FSCJ&rsquo;s stated outcomes:</p>' + li([
        'Chart and analyse ladder logic diagrams for industrial automation systems.',
        'Interpret flow charts to match field device components with the real devices.',
        'Integrate control systems and equipment with production and production support mechanisms.',
        'Analyse data with tools and techniques for productivity and quality problems.',
        'Analyse data for cause-and-effect relationships.',
        'Demonstrate an understanding of process capability and its applications.',
        'Describe quality assurance as a means to higher productivity and zero defects.',
    ]) + '<h3>Optional Outcomes</h3>' + li([
        'Select and apply proximity and optical sensors, and earn the NC3 sensors certification.',
        'Write a pick-and-place sequence program and combine three stations into one line.',
        'Describe open- and closed-loop control, transient and steady-state response, and stability.',
        'Program basic single-axis and coordinated motion.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Mechatronic systems and their sensors', 'Closed-loop control', 'PLC hardware and programming',
        'Station projects: stacking magazine, conveyor, handling', 'Programmable motion control',
        'Troubleshooting and remote diagnostics', 'Safety']) +
    '<h3>Optional Topics</h3>' + li(['Root locus and frequency response', 'Analog-to-digital control',
                                     'Quality tools and process capability']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'FSCJ files <em>Mechatronics with Experiments</em> (Wiley).',
        'Modular mechatronics training stations with PLCs; sensor trainers for the NC3 certification.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([ROBOT, MECH, EREP]) +
    '<h2>Where to Learn More</h2>' + ul([
        a(FSCJ + '1222811', 'FSCJ catalogue, ETS 1680C') + '.',
        'In Florida under other numbers: ' + c('ETS1681C') + ' Mechatronics II (FSCJ) and ' + c('ETS2680C') +
        ' Mechatronics (Palm Beach State).',
        'A similar course, not an equivalent for transfer: ' + a(MEC140, 'Virginia&rsquo;s Community Colleges, MEC 140 '
        'Introduction to Mechatronics') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>'
    '<p>FSCJ lists 3 credits and an outline of 60 contact hours (five parts of 12).</p>' + otable([
        ('Florida State College at Jacksonville', 'Mechatronics I', 3, 'Prerequisite ETS 1542C; new August 2026.')]) +
    '<h3>Transfer</h3><p>The course is new and FSCJ is its only carrier. Keep the syllabus and any NC3 certificate; '
    'the certificate is recognised by employers wherever the course is not.</p>'
    + ai('An assistant can explain a sensor datasheet or draft a sequence. Test generated logic on the station with '
         'the guards in place; a sequence that skips an interlock can crush a part or a hand.')
)
write('ETS1680C', {
    'title': 'Mechatronics I', 'html_content': html, 'credits': 3, 'contact_hours': 60,
    'prerequisites': 'ETS 1542C (FSCJ).',
    'version': '1.0',
    'offering_notes': {
        'summary': 'FSCJ only, 3 credits, 60 contact hours in its outline.', 'hours_source': 'published',
        'derived_contact_hours': 60, 'derivation': 'FSCJ outline: five parts of 12 contact hours.',
        'offerings': [off('FSCJ', 'Florida State College at Jacksonville', 'Mechatronics I', 3, 'ETS 1542C.', 60)],
    },
})

# ================================================================ ETS1681C
html = (
    '<h2>Course Description</h2>' +
    note('Only Florida State College at Jacksonville (FSCJ) carries ETS1681C, new in August 2026. Gulf Coast State '
         'College once taught a different <em>Mechatronics II</em> as ' + c('ETS2681C') + '.') +
    '<p><strong>ETS1681C Mechatronics II</strong> (3 credits) &ldquo;focuses on the study of the mechanical components '
    'that are included in a complex mechatronic system&rdquo;. It includes &ldquo;an overview of statics and '
    'kinetics&rdquo; (force systems, equilibrium, frames and machines, friction, forces and motion) and machine '
    'elements, &ldquo;expanding the material into calculations involving force, stress and wear analysis&rdquo; and '
    'the choice of the right component for a system, applied to keeping a mechatronic system working, correcting '
    'defects and planning preventive maintenance &ldquo;while observing and incorporating safety standards&rdquo; (' +
    a(FSCJ + '1222821', 'FSCJ, ETS 1681C') + ').</p>'
    '<p>FSCJ&rsquo;s outline gives 60 contact hours in four 15-hour parts: mechanisms for motion transmission, '
    'electronic components for mechatronic systems, electrohydraulic motion control, and electric actuators (motors and '
    'drives). The prerequisite is ' + c('ETS1680C') + ' Mechatronics I.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>FSCJ&rsquo;s stated outcomes:</p>' + li([
        'Develop tools and methods to identify problems and solutions in mechatronic systems.',
        'Develop PLC code for a mechatronic system from your own assessment of it.',
        'Interpret drawings and match the interfaces between all field devices in the final application.',
        'Integrate control systems and sensors in mechatronic troubleshooting.',
        'Analyse data for cause-and-effect relationships.',
        'Demonstrate an understanding of process capability and its applications.',
    ]) + '<h3>Optional Outcomes</h3>' + li([
        'Size an actuator, and select couplings for shaft misalignment.',
        'Analyse simple op-amp, digital I/O and A/D and D/A interface circuits.',
        'Size the pump, valve and cylinder of a one-axis hydraulic motion system.',
        'Compare DC servo, AC induction, stepper and linear motors and their drives.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Statics, friction and forces in machines', 'Rotary and translational motion transmission mechanisms',
        'Shaft misalignment and flexible couplings', 'Electronic components and computer interfaces',
        'Electrohydraulic motion control', 'Electric motors and drives', 'Preventive maintenance and safety']) +
    '<h3>Optional Topics</h3>' + li(['Homogeneous transformation matrices', 'Dynamic models of hydraulic and DC motor '
                                     'axes', 'Stress and wear analysis']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'FSCJ files <em>Mechatronics with Experiments</em> (Wiley), whose chapters the outline follows.',
        'Mechatronics stations, hydraulic and motor trainers; ' + a(LOTO, '29 CFR 1910.147 (lockout/tagout)') + '.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([ROBOT, MECH, EREP]) +
    '<h2>Where to Learn More</h2>' + ul([
        a(FSCJ + '1222821', 'FSCJ catalogue, ETS 1681C') + '.',
        'In Florida under other numbers: ' + c('ETS1680C') + ' Mechatronics I (FSCJ), ' + c('ETS2680C') + ' Mechatronics '
        '(Palm Beach State); mechanical drives as ' + c('ETS2527') + ' and ' + c('ETM1401C') + '.',
        'A similar course, not an equivalent for transfer: ' + a(MEC140, 'Virginia&rsquo;s Community Colleges, MEC 140 '
        'Introduction to Mechatronics') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>'
    '<p>FSCJ lists 3 credits and an outline of 60 contact hours (four parts of 15).</p>' + otable([
        ('Florida State College at Jacksonville', 'Mechatronics II', 3, 'Prerequisite ETS 1680C; new August 2026.')]) +
    '<h3>Transfer</h3><p>Do not confuse it with ' + c('ETS2681C') + ', Gulf Coast&rsquo;s former <em>Mechatronics '
    'II</em>, which was a capstone on training stations. The titles match; the courses do not.</p>'
    + ai('An assistant can check a drive-ratio or actuator-sizing calculation. Work the numbers yourself as well, and '
         'check units: an answer off by a factor of 1000 in pressure or torque looks just as confident.')
)
write('ETS1681C', {
    'title': 'Mechatronics II', 'html_content': html, 'credits': 3, 'contact_hours': 60,
    'prerequisites': 'ETS 1680C Mechatronics I (FSCJ).',
    'version': '1.0',
    'offering_notes': {
        'summary': 'FSCJ only, 3 credits, 60 contact hours in its outline.', 'hours_source': 'published',
        'derived_contact_hours': 60, 'derivation': 'FSCJ outline: four parts of 15 contact hours.',
        'offerings': [off('FSCJ', 'Florida State College at Jacksonville', 'Mechatronics II', 3, 'ETS 1680C.', 60)],
    },
})

# ================================================================ ETS2681C (retired)
html = (
    '<h2>Course Description</h2>' +
    box('ETS2681C was taught by Gulf Coast State College, its only Florida public carrier. It is not in Gulf '
        'Coast&rsquo;s current catalogue, and the statewide course numbering system lists no college offering it '
        'now. This page says what the course was and where the subject is taught today.', 'Retired course.') +
    '<p><strong>ETS2681C Mechatronics II</strong> (3 credits) was the second of Gulf Coast&rsquo;s two mechatronics '
    'courses, after ETS 2680C Mechatronics I. Its description in the statewide course inventory: &ldquo;This course '
    'serves as a way to integrate all other courses in the sequence in a single system. Topics include mechatronics '
    'system concepts, safety, machine operation, sensors, pneumatics, electrical systems, and robotics. Laboratory '
    'exercises will consist of operating, programming, and problem solving of mechanical, electronic, and software '
    'systems on seven mechatronics training stations and one robotics training station.&rdquo; Its prerequisite was '
    'EML 2804C.</p>'
    '<p>Gulf Coast&rsquo;s current engineering technology courses end instead in robotics: ' + c('ETS2606C') +
    ' Robotics and the capstone ' + c('ETS2604') + ' Robotics Applications with its laboratory (' +
    a(GC_ETS, 'Gulf Coast, ETS courses') + ').</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>What the description makes certain:</p>' + li([
        'Operate a multi-station mechatronic system safely.',
        'Program and troubleshoot its mechanical, electronic and software subsystems.',
        'Apply sensors, pneumatics, electrical systems and robotics together in one system.',
    ]) + '<h3>Optional Outcomes</h3><p>What a capstone of this kind commonly covered:</p>' + li([
        'Diagnose faults across a production line of linked stations.',
        'Integrate a robot cell with the stations around it.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Mechatronic system concepts', 'Safety', 'Machine operation', 'Sensors', 'Pneumatics', 'Electrical systems',
        'Robotics']) +
    '<h2>Career Pathways</h2>' + ul([ROBOT, MECH]) +
    '<h2>Where to Learn More</h2>' + ul([
        a(GC_ETS, 'Gulf Coast State College, current ETS courses') + ' (ETS 2604, 2604L and 2606C).',
        'Mechatronics in Florida now: ' + c('ETS2680C') + ' Mechatronics (Palm Beach State), ' + c('ETS1680C') +
        ' Mechatronics I and ' + c('ETS1681C') + ' Mechatronics II (FSCJ, a different course from this one).',
        'A similar course, not an equivalent for transfer: ' + a(MEC140, 'Virginia&rsquo;s Community Colleges, MEC 140 '
        'Introduction to Mechatronics') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>'
    '<p>Gulf Coast listed it at 3 credits. No contact hours were published; 60 is the Florida convention for a '
    '3-credit C course.</p>' + otable([
        ('Gulf Coast State College (former)', 'Mechatronics II', 3, 'Prerequisite EML 2804C; no longer offered.')]) +
    '<h3>Transfer</h3><p>A student who completed ETS 2681C keeps the credit on the transcript. A receiving programme '
    'will judge it by its content, so keep the syllabus if you have it.</p>'
)
write('ETS2681C', {
    'title': 'Mechatronics II (retired)', 'html_content': html, 'credits': 3, 'contact_hours': 60,
    'prerequisites': 'EML 2804C (Gulf Coast, when it was offered). No college offers the course now.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Retired: formerly Gulf Coast only, 3 credits.', 'hours_source': 'derived',
        'derived_contact_hours': 60, 'derivation': 'Florida convention: 60 hours for a 3-credit C course.',
        'offerings': [off('GCSC', 'Gulf Coast State College', 'Mechatronics II', 3,
                          'Former carrier; not in the current catalogue.')],
    },
})

# ================================================================ ETS2424C
html = (
    '<h2>Course Description</h2>' +
    note('Only St. Petersburg College carries ETS2424C among Florida&rsquo;s public colleges, and despite its general '
         'title it is a <strong>biomedical equipment</strong> course in SPC&rsquo;s Biomedical Engineering '
         'Technology programme.', 'One college; a biomedical course.') +
    '<p><strong>ETS2424C Electro-Mechanical Systems</strong> (3 credits) &ldquo;teaches the basic concepts of a wide '
    'array of biomedical equipment including ultrasound and x-ray device operation, basic troubleshooting techniques, '
    'and the use of appropriate test equipment&rdquo; (' + a(SPC_2424, 'St. Petersburg College, ETS 2424C') + '). Its '
    'outcomes add electrosurgical generators, ventilators and pumps, with their maintenance and calibration.</p>'
    '<p>Students need EET 1084C and BME 1008C, each with a C or higher, and EET 1205C before or alongside it.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>SPC&rsquo;s stated outcomes:</p>' + li([
        'Identify, classify and describe basic biomedical principles, sensors, transducers and instrumentation.',
        'Demonstrate proficiency in operating electrosurgical generators and related technology for specialty units.',
        'Recognise, describe and operate ventilators, pumps and related technology for specialty units.',
        'Maintain and calibrate ventilators, pumps and related technology.',
        'Test, troubleshoot, calibrate and maintain electrosurgical generators.',
    ]) + '<h3>Optional Outcomes</h3>' + li([
        'Explain the operating principles of ultrasound and x-ray equipment and their hazards.',
        'Perform electrical safety tests on patient-connected equipment.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Biomedical sensors, transducers and instrumentation', 'Electrosurgical generators', 'Ventilators',
        'Infusion and other pumps', 'Ultrasound and x-ray device operation', 'Test equipment and calibration',
        'Troubleshooting and preventive maintenance']) +
    '<h3>Optional Topics</h3>' + li(['Electrical safety testing', 'Radiation safety']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'SPC files no textbook for the course; it uses the programme&rsquo;s biomedical test equipment (electrosurgical '
        'and electrical safety analysers, flow and pressure analysers).',
        'Manufacturers&rsquo; service manuals for each device: the authority on its tests and calibration.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        onet('49-9062.00', 'Medical equipment repairers', 'biomedical equipment technicians. Median $61,660 (2025); '
             'much faster than average growth (7% or more) to 2035.'),
        'Hospital clinical engineering departments and independent service organisations in the Tampa Bay area. The '
        'AAMI Certified Biomedical Equipment Technician (CBET) credential comes after experience.',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        a(SPC_2424, 'St. Petersburg College, ETS 2424C') + '.',
        'In Florida: SPC&rsquo;s other biomedical courses, starting with ' + c('BME1008C') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>'
    '<p>SPC lists 3 credits and does not publish contact hours; 60 is the Florida convention for a 3-credit C '
    'course.</p>' + otable([
        ('St. Petersburg College', 'Electro-Mechanical Systems', 3,
         'EET 1084C and BME 1008C (grade C); EET 1205C before or with it.')]) +
    '<h3>Transfer</h3><p>The title can mislead a degree audit: another college may read <em>Electro-Mechanical '
    'Systems</em> as an industrial course. Keep the syllabus to show it is biomedical equipment.</p>'
    + ai('An assistant can explain how a device works. For tests and calibration follow the manufacturer&rsquo;s '
         'service manual and your hospital&rsquo;s procedures, never a generated procedure: the equipment is attached '
         'to patients.')
)
write('ETS2424C', {
    'title': 'Electro-Mechanical Systems (Biomedical Equipment)', 'html_content': html, 'credits': 3,
    'contact_hours': 60,
    'prerequisites': 'EET 1084C and BME 1008C, each with a C or higher; EET 1205C (C or higher) before or with it '
                     '(St. Petersburg College).',
    'version': '1.0',
    'offering_notes': {
        'summary': 'St. Petersburg College only, 3 credits; a biomedical equipment course.', 'hours_source': 'derived',
        'derived_contact_hours': 60, 'derivation': 'Florida convention: 60 hours for a 3-credit C course.',
        'offerings': [off('SPC', 'St. Petersburg College', 'Electro-Mechanical Systems', 3,
                          'EET 1084C, BME 1008C; EET 1205C.')],
    },
})

# ================================================================ ETM1401C
html = (
    '<h2>Course Description</h2>' +
    note('Only Chipola College carries ETM1401C among Florida&rsquo;s public colleges.') +
    '<p><strong>ETM1401C Mechanical Drive Systems</strong> (3 credits, 5 contact hours a week) &ldquo;covers the '
    'systems used in industry to transfer power from prime movers like electric motors to mechanical devices&rdquo;: '
    'the basic physics, design considerations, and installation and repair techniques for the mechanics of industrial '
    'production equipment, with emphasis on efficient power transmission. Chipola says it is &ldquo;suitable for '
    'industrial maintenance and repair technicians in all industries&rdquo;, and it is one of four courses in its '
    'Pneumatics, Hydraulics and Motors for Industry college credit certificate (' + a(CC_1401, 'Chipola, ETM1401C') +
    ').</p>'
    '<p>Chipola teaches it with Amatrol&rsquo;s <em>Mechanical Drives 1</em> eLearning, at no cost to the student: '
    'gear, belt and chain drives and their components, with mechanic&rsquo;s hand tools and measuring tools (wrenches, '
    'drift pins, dial calipers, feeler gauges, levels, straight edges and dial indicators).</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From Chipola&rsquo;s course-level outcomes:</p>' + li([
        'Identify and use hand tools and inspection equipment properly.',
        'Install, align and maintain gear, belt and chain drives and their components.',
        'Calculate tolerances and work in different unit systems.',
        'Interpret technical drawings and follow written and oral instructions.',
        'Use safe practices while operating, troubleshooting and maintaining industrial equipment.',
        'Troubleshoot to find the root cause of a fault, isolating the system first.',
        'Establish routine maintenance schedules and apply the 5S (sort, set in order, shine, standardise, sustain).',
    ]) + '<h3>Optional Outcomes</h3>' + li([
        'Explain equipment modifications against engineering specifications.',
        'Develop a strategy for system improvements based on troubleshooting, with fail-safe methods.',
        'Perform computer-based system and machine troubleshooting.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Prime movers and power transmission', 'Shafts, keys, bearings and couplings', 'Belt drives: V-belts, tension',
        'Chain drives: sag, sprockets', 'Gear drives and backlash', 'Speed, torque and drive ratios',
        'Shaft alignment with straight edges, feeler gauges and dial indicators', 'Safety and lockout/tagout']) +
    '<h3>Optional Topics</h3>' + li(['5S and maintenance scheduling', 'Efficient power transmission']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Amatrol eLearning, <em>Mechanical Drives 1</em> (provided by Chipola at no cost), with mechanical drive '
        'trainers.',
        a(LOTO, '29 CFR 1910.147 (lockout/tagout)') + '.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([MECH,
                                     onet('49-9071.00', 'Maintenance and repair workers, general', 'the entry job in '
                                          'plant and facility maintenance. Median $49,590 (2025); average '
                                          'growth (3&ndash;4%) to 2035.')]) +
    '<h2>Where to Learn More</h2>' + ul([
        a(CC_1401, 'Chipola College, ETM1401C') + ' (course syllabus page).',
        'In Florida under other numbers: ' + c('ETS2527') + ' Electromechanical Components and Mechanisms (taught as '
        'mechanical power transmission) and ' + c('ETS1511') + ' (Pasco-Hernando&rsquo;s version includes Mechanical '
        'Drives I).',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>'
    '<p>Chipola lists 3 credits and 5 contact hours a week: 75 contact hours over a 15-week term, more than the 60 '
    'usual for a 3-credit C course, because much of the time is hands-on.</p>' + otable([
        ('Chipola College', 'Mechanical Drive Systems', 3, '5 contact hours a week; Pneumatics, Hydraulics and Motors '
         'for Industry CCC.')]) +
    '<h3>Transfer</h3><p>No other Florida public college carries the number. Mechanical drives are taught elsewhere '
    'under ETS 2527 and inside ETS 1511; keep the syllabus to show what was covered.</p>'
    + ai('An assistant can check a drive-ratio or belt-length calculation. Measure and align with the instruments, not '
         'from a generated answer, and lock out the drive before working on it.')
)
write('ETM1401C', {
    'title': 'Mechanical Drive Systems', 'html_content': html, 'credits': 3, 'contact_hours': 75,
    'prerequisites': None,
    'version': '1.0',
    'offering_notes': {
        'summary': 'Chipola only, 3 credits, 5 contact hours a week.', 'hours_source': 'published',
        'derived_contact_hours': 75, 'derivation': '5 contact hours a week over 15 weeks (Chipola).',
        'offerings': [off('CC', 'Chipola College', 'Mechanical Drive Systems', 3, 'Pneumatics, Hydraulics and Motors '
                          'for Industry CCC.', 75)],
    },
})
