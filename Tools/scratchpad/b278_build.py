# -*- coding: utf-8 -*-
"""Batch 278: EGN1111, ETD2150, ETD1150C, ETI1414C, MAS1906, MAS4107L, CIS1352 (scheduled request check).

    python scratchpad/b278_build.py      (run from Tools/)

Sources read 2026-12-03:
  SCNS flat file (b270_look.py): EGN1111 SJRSC 3 (2024), FAMU 1-2 "Graphics for Engineers" (1991), IRSC 3 (eff.
      2026-08-15), CF 3 (2018); ETD2150 NWFSC 3; ETD1150C EFSC 3; ETI1414C PSC 3 (2024); MAS1906 UCF VAR (1999); MAS4107L
      FIU 1 (2023); CIS1352 CC 3 (2024) and Keiser (private, left out).
  docs/All_StatewideInventory.xlsx (b271_inv.py): descriptions and outcomes for all but MAS1906 (title and VAR only);
      EFSC ETD1150C six competencies with lecture/lab hours (25 + 23 = 48); Polk ETI1414C objectives 1-15.
  CampusAnswers mirror: polk eti1414c (2 lecture + 2 lab hours, 3 cr); cf egn1111 and eti1414; sjrstate, irsc egn1111;
      chipola cis1352, cts1120; nwfsc etd2150 (all "3 credits, 3 hours").
  NWFSC catalogue catalog.nwfsc.edu/courses/ETD2150 (3 cr, 1 repeat, Fall). EFSC catalogue .../course-descriptions-
      information/etdc/ ("ETDC 1150 Blueprint Reading", 3 cr, lab fee). FIU catalogue courses/0378691 (MAS4107L, 1 cr,
      coreq printed "MAP 4107") and 0378681 (MAS4107, 3 cr). Chipola syllabus CIS-1352.pdf (2023-24; prereq CTS 1120 or
      equivalent certifications or consent; TestOut Ethical Hacker Pro; six outcomes).
  CF engineering technology page (EGN1111 one of six courses for MSSC CPT eligibility). Polk engineering technology page.
  Links read (b278/links.txt): O*NET summaries (2025 medians), CompTIA PenTest+, OWASP Top 10, NIMS, ASME Y14.5, ADDA,
      MIT OCW 18.06 and 18.065, FIU and UCF mathematics, UCF catalogues, flsenate 1009.286 and 815.06.
"""
import sys

sys.path.insert(0, 'scratchpad')
from b262_common import li, ul, a, c, write, table, off  # noqa: E402

ON = 'https://www.onetonline.org/link/summary/'
OCW_1806 = 'https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/'
OCW_18065 = ('https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-'
             'spring-2018/')
ADDA = 'https://www.adda.org/'
ASME = 'https://www.asme.org/codes-standards/find-codes-standards/y14-5-dimensioning-tolerancing'
NIMS = 'https://www.nims-skills.org/'
PENTEST = 'https://www.comptia.org/en-us/certifications/pentest/'
OWASP = 'https://owasp.org/projects/top-ten'
CF_ET = 'https://www.cf.edu/academics/areas-of-study/business-and-technology/engineering-technology/'
POLK_ET = 'https://www.polk.edu/engineering-technology/'
EFSC_ET = 'https://www.easternflorida.edu/academics/engineering-technology/'
EFSC_ETDC = 'https://catalog.easternflorida.edu/course-descriptions-information/etdc/'
NWF_2150 = 'https://catalog.nwfsc.edu/courses/ETD2150'
FIU_4107L = 'https://catalog.fiu.edu/courses/0378691'
FIU_MATH = 'https://case.fiu.edu/mathstat/'
UCF_CAT = 'https://www.ucf.edu/catalog/'
UCF_MATH = 'https://sciences.ucf.edu/math/'
UCF_OUR = 'https://academicsuccess.ucf.edu/our/'
EXCESS = 'https://www.flsenate.gov/Laws/Statutes/2025/1009.286'
FS815 = 'https://www.flsenate.gov/Laws/Statutes/2025/815.06'
CC_1352 = 'https://www.chipola.edu/archived-course-syllabi/cis1352/CIS-1352.pdf'


def onet(soc, name, wage):
    return '%s (O*NET %s): median %s a year (2025).' % (name, a(ON + soc, soc[:7]), wage)


def note(text, title='One institution.'):
    return '<div class="alert alert-info"><strong>%s</strong> %s</div>' % (title, text)


def box(text, title='Limited information.'):
    return '<div class="alert alert-warning"><strong>%s</strong> %s</div>' % (title, text)


def ai(text):
    return '<h2>AI Integration (Optional)</h2><p>' + text + ' Follow your instructor&rsquo;s policy on AI use.</p>'


def otable(rows):
    return table(['Institution', 'Its title', 'Credits', 'Contact hours'], rows)


MECHDR = onet('17-3013.00', 'Mechanical drafters', '$71,550')
ARCHDR = onet('17-3011.00', 'Architectural and civil drafters', '$66,150')
METECH = onet('17-3027.00', 'Mechanical engineering technologists and technicians', '$74,510')
MACHINIST = onet('51-4041.00', 'Machinists', '$58,750')
CNCOP = onet('51-9161.00', 'CNC tool operators', '$50,690')
CNCPROG = onet('51-9162.00', 'CNC tool programmers', '$68,120')
INSPECT = onet('51-9061.00', 'Inspectors, testers, sorters, samplers and weighers', '$48,570')
MACHMECH = onet('49-9041.00', 'Industrial machinery mechanics', '$64,520')
WELDER = onet('51-4121.00', 'Welders, cutters, solderers and brazers', '$53,750')
INFOSEC = onet('15-1212.00', 'Information security analysts', '$129,180')
PENTESTER = ('Penetration testers (O*NET %s): median $116,580 a year (2025), ⚠ the figure O*NET reports for the whole '
             'group <em>Computer Occupations, All Other</em>, not for penetration testers alone.' %
             a(ON + '15-1299.04', '15-1299.04'))
NETADMIN = onet('15-1244.00', 'Network and computer systems administrators', '$99,130')
DATASCI = onet('15-2051.00', 'Data scientists', '$120,230')
MATHEM = onet('15-2021.00', 'Mathematicians', '$126,710')
MECHENG = onet('17-2141.00', 'Mechanical engineers', '$104,110')

H45 = '3 credits of lecture, 45 contact hours over a 15-week term'

# ================================================================ EGN1111
ROWS_1111 = [
    ('CF', 'College of Central Florida', 'Engineering Graphics', 3, None,
     'AutoCAD; grade C or better required to complete; in five college credit certificates.'),
    ('FAMU', 'Florida A&amp;M University', 'Graphics for Engineers', None,
     None, 'Variable 1–2 credits; the state record dates from 1991.'),
    ('IRSC', 'Indian River State College', 'Engineering Graphics', 3, None,
     'Hand drafting with drafting equipment; record effective 2026-08-15.'),
    ('SJRSC', 'St. Johns River State College', 'Engineering Graphics', 3, None,
     'AutoCAD, including 3D modelling; Engineering Technology A.S.'),
]
html = (
    '<h2>Course Description</h2>'
    '<p><strong>EGN1111 Engineering Graphics</strong> is a first course in the language of technical drawing: lines and '
    'lettering, geometric construction, <strong>multiview (orthographic) projection</strong>, section and auxiliary views, '
    'and dimensioning. Three Florida state colleges teach it at 3 credits (College of Central Florida, Indian River, St. '
    'Johns River); Florida A&amp;M&rsquo;s entry, <em>Graphics for Engineers</em> at 1–2 credits, dates from 1991.</p>'
    '<p>⚠ <strong>The colleges do not all draw the same way.</strong> Central Florida and St. Johns River teach the '
    'course in <strong>AutoCAD</strong>, and St. Johns River adds 3D modelling. Indian River&rsquo;s new description '
    '(effective August 2026) is a <strong>hand drafting</strong> course: &ldquo;basic hand drafting skills, such as line '
    'techniques, lettering, scaling, dimensioning, and symbols &hellip; using drafting equipment.&rdquo; The subject is '
    'the same; the tool differs. Ask which one your section uses.</p>'
    '<p>It sits in Engineering Technology programmes. At Central Florida it is one of the six courses after which a '
    'student may sit the MSSC Certified Production Technician exam (' + a(CF_ET, 'CF Engineering Technology') + '). The '
    'same subject with the laboratory written into the number is ' + c('EGN1111C') + ' (five institutions); see also ' +
    c('EGN1110C') + ' Engineering Drawing and ' + c('ETD1100') + ' Technical Drawing I.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>Common to the colleges&rsquo; course records:</p>' + li([
        'Draw geometric constructions: tangents, arcs and basic shapes.',
        'Create multiview (orthographic) projection drawings.',
        'Create section views and auxiliary views.',
        'Dimension a drawing correctly, with tolerances.',
        'Use the drafting tool the course is taught in (AutoCAD or drafting equipment) to produce engineering drawings.',
    ]) + '<h3>Optional Outcomes</h3>' + li([
        'Build 3D models (St. Johns River; Central Florida&rsquo;s state record).',
        'Sketch freehand with proportion, scale and correct line types (Indian River).',
        'Identify and use common drafting equipment (Indian River).',
        'Communicate clearly and precisely about basic engineering concepts (Indian River).']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Line types, lettering and scales', 'Geometric construction', 'Multiview projection', 'Section views',
        'Auxiliary views', 'Dimensioning and tolerancing']) +
    '<h3>Optional Topics</h3>' + li(['AutoCAD drawing and editing', '3D modelling', 'Freehand sketching',
                                     'Pictorial (isometric) drawing']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'AutoCAD (Autodesk; free education licence) at Central Florida and St. Johns River; drafting instruments at '
        'Indian River.',
        'Central Florida&rsquo;s state record names SolidProfessor, an online CAD training platform.',
        a(ASME, 'ASME Y14.5 Dimensioning and Tolerancing') + ', the U.S. standard for dimensions on engineering drawings.',
        a(ADDA, 'American Design Drafting Association (ADDA)') + ': drafter certification and resources.']) +
    '<h2>Career Pathways</h2>' + ul([MECHDR, ARCHDR, METECH,
                                     'Drafting and CAD work in Florida&rsquo;s aerospace, marine, construction and '
                                     'manufacturing firms.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([[n, t, str(cr) if cr else '1–2 (variable)', 'not published'] for (_, n, t, cr, h, _) in ROWS_1111]) +
    '<p>Central Florida, Indian River and St. Johns River carry it at 3 credits and list 3 hours a week: 45 contact '
    'hours (' + H45 + '). Florida A&amp;M&rsquo;s variable 1–2 credit entry is old; its current engineering graphics '
    'course in the state record is ' + c('EGN1110C') + ' (2 credits). Check FAMU&rsquo;s catalogue before relying on '
    'EGN 1111 there.</p>'
    '<h3>Prerequisites</h3><p>None at the three colleges. Central Florida requires a grade of C or better for the course '
    'to count as completed.</p>'
    '<h3>Transfer</h3><p>EGN 1111 and EGN 1111C are the same subject; the C records a laboratory. A hand-drafting course '
    'and a CAD course both meet the subject; a programme that expects CAD skill in the next course may ask what you used.'
    '</p>' +
    ai('Generative tools can now sketch parts and AutoCAD has assistant features, but neither knows drafting standards: '
       'a drawing a machinist builds from must have every view, dimension and tolerance right. Check generated geometry '
       'against the projection rules this course teaches.'))
write('EGN1111', {'title': 'Engineering Graphics', 'html_content': html, 'credits': 3, 'contact_hours': 45,
                  'prerequisites': 'None at College of Central Florida, Indian River or St. Johns River. Central Florida '
                                   'requires a grade of C or better. Indian River teaches it by hand; Central Florida and '
                                   'St. Johns River in AutoCAD.', 'version': '1.0',
                  'offering_notes': {
                      'summary': 'Three state colleges at 3 credits; FAMU’s 1991 entry at 1–2.',
                      'hours_source': 'derived', 'derived_contact_hours': 45,
                      'derivation': 'Florida convention: 45 hours for a 3-credit course; the colleges list 3 hours a '
                                    'week.',
                      'offerings': [off(code, n.replace('&amp;', '&'), t, cr, nt, h)
                                    for (code, n, t, cr, h, nt) in ROWS_1111]}})

# ================================================================ ETD2150
html = (
    '<h2>Course Description</h2>' +
    box('Only <em>Northwest Florida State College</em> offers ETD2150 in Florida&rsquo;s public colleges and '
        'universities, and it publishes a one-sentence description. This guide sets out what the record shows and what a '
        'course of this kind commonly covers. Check the college&rsquo;s syllabus before relying on it.') +
    '<p>Northwest Florida State&rsquo;s description: &ldquo;The beginning level aspects of reading industrial prints such '
    'as drawing notes, title blocks, revision blocks, legends, schedules, multiviews, and parts list&rdquo; (' +
    a(NWF_2150, 'NWF State catalogue, ETD2150') + '). The state record names the textbook by Russ Schultz and Larry '
    'Smith, <em>Industrial Print Reading</em> (Prentice Hall).</p>'
    '<p>It is a <strong>reading</strong> course, not a drawing course: the student learns to take information off a '
    'print someone else made. The college lists it in its Engineering Technology A.S. and its Rapid Prototyping '
    'Specialist certificate. The state record titles it <em>Industrial Print Reading I</em>; the current catalogue drops '
    'the &ldquo;I&rdquo;, and no &ldquo;II&rdquo; is on record.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From the description:</p>' + li([
        'Read the title block, revision block, legends and notes of an industrial print.',
        'Interpret multiview drawings to picture the part or assembly.',
        'Read schedules and parts lists and relate them to the drawing.']) +
    '<h3>Optional Outcomes</h3><p>What a beginning print reading course commonly covers:</p>' + li([
        'Read dimensions, tolerances and scales.', 'Recognise line types, section views and auxiliary views.',
        'Read basic geometric dimensioning and tolerancing (GD&amp;T) symbols.',
        'Recognise welding, piping, electrical or hydraulic symbols.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Title blocks and revision blocks', 'Drawing notes and legends', 'Schedules and parts lists',
        'Multiview drawings']) +
    '<h3>Optional Topics</h3>' + li(['Dimensions and tolerances', 'Section and auxiliary views', 'GD&amp;T symbols',
                                     'Welding and fluid-power symbols']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Schultz and Smith, <em>Industrial Print Reading</em> (Prentice Hall), named in the state record; check the '
        'edition on the syllabus.',
        a(ASME, 'ASME Y14.5 Dimensioning and Tolerancing') + ', the standard behind dimension and tolerance symbols.']) +
    '<h2>Career Pathways</h2>' + ul([MACHINIST, INSPECT, MACHMECH, WELDER]) +
    '<h2>Where to Learn More</h2>' + ul([
        a(NWF_2150, 'NWF State catalogue entry for ETD2150') + '.',
        'In Florida, print reading under other numbers: ' + c('ETD1150C') + ' Blueprint Reading (Eastern Florida), ' +
        c('ETD1151') + ' and ' + c('ETD1151C') + ' Print Reading for Trades (Valencia), ' + c('BCN1272') + ' and ' +
        c('BCN2272') + ' construction blueprint reading, and ' + c('TDR0070') + ' Blueprint Reader at technical colleges.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Northwest Florida State College', 'Industrial Print Reading', '3', 'not published']]) +
    '<p>3 credits; 45 contact hours derived (' + H45 + '). No prerequisite is listed. The catalogue allows one repeat and '
    'shows it offered in the fall; the description line lists fall, spring and summer, so check the schedule.</p>'
    '<h3>Transfer</h3><p>An A.S. course in a career programme; it may count as an elective elsewhere. Other print reading '
    'courses use different numbers, so a receiving college decides equivalence from the syllabus.</p>')
write('ETD2150', {'title': 'Industrial Print Reading', 'html_content': html, 'credits': 3, 'contact_hours': 45,
                  'prerequisites': 'None listed. Northwest Florida State College only.', 'version': '1.0',
                  'offering_notes': {
                      'summary': 'One institution, 3 credits; no contact hours published.', 'hours_source': 'derived',
                      'derived_contact_hours': 45, 'derivation': 'Florida convention: 45 hours for a 3-credit lecture.',
                      'offerings': [off('NWFSC', 'Northwest Florida State College', 'Industrial Print Reading', 3,
                                        'One repeat allowed; Engineering Technology A.S., Rapid Prototyping '
                                        'Specialist certificate.')]}})

# ================================================================ ETD1150C
html = (
    '<h2>Course Description</h2>' +
    note('Only Eastern Florida State College carries ETD1150C in Florida&rsquo;s public colleges and universities. It '
         'publishes the description, 3 credits and a lab fee; its state course record lists six competencies with '
         'their hours.') +
    '<p>Eastern Florida&rsquo;s description: &ldquo;This introductory course will provide the student with essential '
    'skills and knowledge for interpreting the elements of engineering drawings. The course will examine technical '
    'drawings from the fields of architectural, civil, and mechanical markets. Students will find information contained '
    'in a set of working project drawings, identify completed project characteristics, extrapolate 2D data into 3D '
    'models, and identify incorrect elements or missing information in drawings from each field&rdquo; (' +
    a(EFSC_ETDC, 'EFSC catalogue') + ', where it is listed as &ldquo;ETDC 1150&rdquo;).</p>'
    '<p>Unlike most blueprint reading courses, which keep to one trade, this one compares <strong>three fields</strong> '
    '&mdash; architectural, civil and mechanical &mdash; and asks the student to find <strong>errors</strong> in a '
    'drawing set, not only read it.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>The six competencies in the state record:</p>' + li([
        'Survey the elements of engineering blueprints: title blocks, symbols, bills of materials, line types, views, '
        'notes, sheet sizes and references between sheets.',
        'Compare blueprints from the architectural, mechanical and civil fields: scales, dimensions, units and '
        'precision, areas and volumes, terminology and sheet types.',
        'Recognise poor quality: missing or misplaced dimensions, wrong line types, missing title block information, '
        'missing or unnecessary views.',
        'Research the codes and standards behind notes and symbols, including ADA-related standards.',
        'Infer fabrication from annotations: welding symbols, materials in bills of materials, and GD&amp;T.',
        'Deduce the 3D shape of a design from its 2D drawings, including near-side and far-side elements.',
    ]) + '<h3>Optional Outcomes</h3>' + li([
        'Calculate material quantities and acreage from a drawing set.',
        'Name the bodies that write drawing standards in each field.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Elements of a drawing set', 'Architectural, civil and mechanical drawings compared', 'Scales and dimensions',
        'Drawing errors', 'Codes and standards on drawings', 'Welding symbols and GD&amp;T', '2D to 3D']) +
    '<h3>Optional Topics</h3>' + li(['ADA requirements on drawings', 'Quantity take-off']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Sets of working drawings from each field (supplied by the course; the state record names no textbook).',
        a(ASME, 'ASME Y14.5 Dimensioning and Tolerancing') + ' for mechanical drawings.']) +
    '<h2>Career Pathways</h2>' + ul([MECHDR, ARCHDR, INSPECT, WELDER]) +
    '<h2>Where to Learn More</h2>' + ul([
        a(EFSC_ETDC, 'EFSC catalogue, ETDC courses') + '; ' + a(EFSC_ET, 'EFSC Engineering Technology A.S.') + '.',
        'In Florida, print reading under other numbers: ' + c('ETD2150') + ' Industrial Print Reading (NWF State), ' +
        c('ETD1151C') + ' Print Reading for Trades (Valencia), ' + c('BCN1272') + ' Blueprint Reading (construction), '
        'and ' + c('TDR0070') + ' Blueprint Reader at technical colleges.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Eastern Florida State College', 'Blueprint Reading', '3', 'not published']]) +
    '<p>3 credits with a lab fee. Eastern Florida publishes no contact hours. Its competency list allocates 48 hours '
    '(25 lecture, 23 lab); this guide uses 60 contact hours, the Florida convention for a 3-credit C course, and the '
    'difference is likely exams and review. No prerequisite.</p>'
    '<h3>The &ldquo;ETDC&rdquo; listing</h3><p>Eastern Florida&rsquo;s catalogue files lecture-and-lab courses under '
    'a separate heading, so ETD 1150C appears as &ldquo;ETDC 1150&rdquo;. It is the same course.</p>')
write('ETD1150C', {'title': 'Blueprint Reading', 'html_content': html, 'credits': 3, 'contact_hours': 60,
                   'prerequisites': 'None. Eastern Florida State College only (catalogue lists it as ETDC 1150); lab fee.',
                   'version': '1.0',
                   'offering_notes': {
                       'summary': 'One institution, 3 credits; no contact hours published.', 'hours_source': 'derived',
                       'derived_contact_hours': 60,
                       'derivation': 'Florida convention: 60 hours for a 3-credit C course; the competency list '
                                     'allocates 48 (25 lecture, 23 lab).',
                       'offerings': [off('EFSC', 'Eastern Florida State College', 'Blueprint Reading', 3,
                                         'Listed as ETDC 1150; lab fee.')]}})

# ================================================================ ETI1414C
html = (
    '<h2>Course Description</h2>' +
    note('Only Polk State College carries ETI1414C in Florida&rsquo;s public colleges and universities. It publishes '
         'the description, prerequisites, 3 credits and 2 lecture plus 2 lab hours a week.') +
    '<p>Polk State&rsquo;s description: &ldquo;This course provides students with a thorough understanding of CNC '
    'operations. Beginning with fundamental safety protocols, mechanical drawings, CNC machine construction, tooling '
    'selection, machine setup, CNC programming commands, linear motion control, hole drilling operations, and machine '
    'center setup. The course focuses on advanced topics including writing, interpreting, and editing CNC programs, '
    'computing cutter offsets, and programming circular interpolation commands. Through a blend of laboratory exercises '
    'and online learning modules, students will gain the skills necessary to confidently operate CNC turning and '
    'machining centers while adhering to industry-standard procedures.&rdquo;</p>'
    '<p><strong>CNC</strong> (computer numerical control) machines cut metal under a program of G-code and M-code '
    'commands. This is Polk&rsquo;s first CNC course, in its Engineering Technology A.S. (' + a(POLK_ET, 'Polk State '
    'Engineering Technology') + '), where the advanced manufacturing and fabrication specialisation covers 3D modelling '
    'and CNC machining and programming. It follows three first-year courses &mdash; ' + c('ETI1701C') + ' Industrial '
    'Safety, ' + c('ETM1010C') + ' Mechanical Measurement and Instrumentation, and ' + c('ETI1420C') + ' Engineering '
    'Materials and Processes &mdash; and leads to ' + c('ETI2411C') + ' CNC Machine Processes and ' + c('ETI2412C') +
    ' Advanced CNC Machine Processes.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From Polk State&rsquo;s course objectives:</p>' + li([
        'Explain computer numerical control (CNC).',
        'Describe general safety rules for a shop with manual and CNC machines.',
        'Set up tooling and work offsets in CNC machining and turning centres.',
        'Identify cutting tool geometry and materials and select tools for CNC machining.',
        'Calculate speeds and feeds.',
        'Identify coordinate and primary machining axes.',
        'Identify chip formation, load and material removal rates.',
        'Write CNC programs for linear profiling and generate a CNC program.',
        'Determine cutter offsets for line-arc profiles and apply cutter diameter compensation in milling.',
        'Program circular interpolation by the arc-centre (I, J) and radius (R) methods.',
    ]) + '<h3>Optional Outcomes</h3><p>Listed in the state record&rsquo;s course content:</p>' + li([
        'Describe careers in machining technology.', 'Read mechanical drawings for machining.',
        'Use measurement, layout and hand tools.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Shop and CNC safety', 'CNC machine construction and axes', 'Tooling, speeds and feeds', 'Machine and work offset '
        'setup', 'G-code and M-code programming', 'Linear and circular interpolation', 'Cutter diameter compensation',
        'Hole-drilling operations', 'CNC turning and machining centres']) +
    '<h3>Optional Topics</h3>' + li(['Mechanical drawings', 'Measurement and layout', 'Careers in machining']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'CNC mills and lathes in the college lab, and online learning modules (named in the description). Polk lists its '
        'textbook on the syllabus and the bookstore site.',
        a(NIMS, 'NIMS (National Institute for Metalworking Skills)') + ': the industry credentials for CNC operators '
        'and machinists.']) +
    '<h2>Career Pathways</h2>' + ul([CNCOP, CNCPROG, MACHINIST,
                                     'Florida manufacturing, especially aerospace and defence suppliers, where CNC '
                                     'machining is a core trade.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Polk State College', 'Introduction to CNC Machining', '3', '60 (2 lecture + 2 lab hours a week)']]) +
    '<p>3 credits; 2 lecture and 2 lab hours a week, 60 contact hours over 15 weeks.</p>'
    '<h3>Not the same as ETI 1414</h3><p>College of Central Florida carries ' + c('ETI1414') + ' Introduction to CNC '
    'Machining without the C. Its description centres on manual and computer-assisted programming, trigonometric '
    'calculation of tool centres and CAM software, with ETD 2364 as the prerequisite; Polk&rsquo;s course is more '
    'hands-on with machine setup. Same subject, different emphasis.</p>'
    '<h3>Safety</h3><p>A CNC machine does exactly what the program says, including a crash into the vise. Expect to '
    'prove programs in simulation or single-block mode before cutting, and to wear eye protection in the shop.</p>' +
    ai('CAM software and chatbots will write G-code. Programs from either must be checked line by line and simulated '
       'before a cut: a wrong sign on an offset or a missing safe-retract move breaks tools and machines.'))
write('ETI1414C', {'title': 'Introduction to CNC Machining', 'html_content': html, 'credits': 3, 'contact_hours': 60,
                   'prerequisites': 'ETI 1701C Industrial Safety, ETM 1010C Mechanical Measurement and Instrumentation, '
                                    'and ETI 1420C Engineering Materials and Processes. Polk State College only.',
                   'version': '1.0',
                   'offering_notes': {
                       'summary': 'One institution, 3 credits; 2 lecture + 2 lab hours a week.',
                       'hours_source': 'published', 'derived_contact_hours': None, 'derivation': None,
                       'offerings': [off('PSC', 'Polk State College', 'Introduction to CNC Machining', 3,
                                         'Prerequisites ETI 1701C, ETM 1010C, ETI 1420C.', 60)]}})

# ================================================================ MAS1906
html = (
    '<h2>Course Description</h2>' +
    box('MAS1906 is an <strong>independent study</strong> number: there is no set syllabus. A student and a faculty '
        'member agree the topic and the work. Only <em>the University of Central Florida</em> carries it in the state '
        'course record, at variable credit, with no description. This guide explains how a course of this kind works; '
        'it cannot say what a given student studies.', 'Variable-content course.') +
    '<p>In Florida&rsquo;s numbering system the digits <strong>906</strong> mark directed independent study, the '
    'prefix MAS means algebraic structures (linear and abstract algebra), and the 1 makes it a first-year (lower-division) '
    'number. UCF also carries ' + c('MAS3905') + ' and ' + c('MAS4906') + ' Directed Independent Study for '
    'upper-division work in the same subject.</p>'
    '<p>Independent study is used when a student needs a topic no regular course offers that term, wants to go beyond a '
    'course, or is starting supervised reading or research with a faculty member.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3>' + li([
        'Meet the outcomes written into the study agreement with the supervising faculty member.',
        'Work independently on a defined mathematical topic and report on it as agreed.']) +
    '<h3>Optional Outcomes</h3><p>What lower-division independent study in algebra commonly involves:</p>' + li([
        'Read a chapter-length treatment of a topic (for example matrices, number theory or proof) and work its '
        'exercises.', 'Write up results or present them to the supervisor.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li(['Agreed between the student and the faculty member']) +
    '<h2>How the Course Works</h2>' + ul([
        '<strong>Finding a supervisor:</strong> approach a mathematics faculty member with a topic before the term; the '
        'department must approve.',
        '<strong>The agreement</strong> sets the topic, readings, meetings, what is handed in and how it is graded.',
        '<strong>Credit</strong> is variable and set when you register; plan about 45 hours of work per credit over the '
        'term.',
        '<strong>Repeats:</strong> independent study can usually be taken again on a different topic; ask how many '
        'credits count toward your degree.',
        '<strong>Excess hours:</strong> Florida charges a surcharge on university credits beyond 120 percent of a '
        'degree&rsquo;s hours (' + a(EXCESS, 's. 1009.286, F.S.') + '); plan independent study inside your degree.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(UCF_CAT, 'UCF&rsquo;s catalogues') + ' and ' + a(UCF_MATH, 'UCF Department of Mathematics') + '.',
        a(UCF_OUR, 'UCF Office of Undergraduate Research') + ', for students heading toward supervised research.',
        'Free reading for a first algebra study: ' + a(OCW_1806, 'MIT OpenCourseWare 18.06 Linear Algebra') + '.',
        'In Florida: the regular courses in this subject, ' + c('MAS2103') + ' and ' + c('MAS3105') + ' Linear '
        'Algebra.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['University of Central Florida', 'Independent Study', 'variable', 'not published']]) +
    '<p>The site needs a single figure, so this guide shows 3 credits and 45 contact hours (15 per credit); an '
    'enrolment may carry fewer or more.</p>'
    '<h3>Transfer</h3><p>Independent study transfers by its content, not its number. Keep the agreement, your work and '
    'the supervisor&rsquo;s name; a receiving institution may count it as an elective.</p>')
write('MAS1906', {'title': 'Independent Study in Algebra', 'html_content': html, 'credits': 3, 'contact_hours': 45,
                  'prerequisites': 'Permission of the supervising faculty member and the department. Variable credit; '
                                   'University of Central Florida only.', 'version': '1.0',
                  'offering_notes': {
                      'summary': 'One institution, variable credit; independent study.', 'hours_source': 'derived',
                      'derived_contact_hours': 45,
                      'derivation': '15 contact hours per credit, shown at 3 credits; an enrolment may differ.',
                      'offerings': [off('UCF', 'University of Central Florida', 'Independent Study', None,
                                        'Variable credit, set per enrolment.')]}})

# ================================================================ MAS4107L
html = (
    '<h2>Course Description</h2>' +
    note('Only Florida International University carries MAS4107L in Florida&rsquo;s public universities. FIU publishes '
         'the description, prerequisite and 1 credit; its state record adds outcomes and the textbook.') +
    '<p>FIU&rsquo;s description: &ldquo;Topics include matrix decomposition, orthogonal projections, QR factorization, '
    'determinant and eigenvalues and diagonalization of a matrix, Cholesky decomposition, singular value '
    'decomposition&rdquo; (' + a(FIU_4107L, 'FIU catalogue, MAS4107L') + '). Prerequisite: MAS 3105 and permission of '
    'the instructor.</p>'
    '<p>It is the <strong>computing laboratory</strong> beside FIU&rsquo;s lecture ' + c('MAS4107') + ' Linear Algebra '
    'II, a second linear algebra course aimed at data science. In the state record&rsquo;s words, the lab &ldquo;deepens '
    'knowledge of main course content, and gives students experience in coding, compiling, and debugging&rdquo;: the '
    'decompositions from the lecture are written and run in <strong>Python with NumPy</strong>.</p>'
    '<p>⚠ FIU&rsquo;s catalogue prints the corequisite as &ldquo;MAP 4107&rdquo;. No MAP 4107 is on the state '
    'record; the lecture is MAS 4107. Register for both together and ask the department if the system blocks you.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From the state course record:</p>' + li([
        'Interpret and apply vectors and matrices.',
        'Use matrix arithmetic and the practical meaning of independence, rank and inverses.',
        'Compute the LU and QR decompositions.',
        'Apply eigendecomposition and the singular value decomposition.',
        'Fit least-squares models and carry out principal components analysis.',
        'Implement and adapt the methods in Python.',
    ]) + '<h3>Optional Outcomes</h3><p>From the lecture&rsquo;s record, which the lab follows:</p>' + li([
        'Use the Cholesky decomposition.', 'Build low-rank approximations of large matrices for machine learning.',
        'Visualise linear maps and the geometry of the eigendecomposition and SVD.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Vectors and matrices in NumPy', 'LU and QR factorisation', 'Orthogonal projections and least squares',
        'Eigenvalues and diagonalisation', 'Singular value decomposition', 'Principal components analysis']) +
    '<h3>Optional Topics</h3>' + li(['Cholesky decomposition', 'Low-rank approximation', 'Matrix factorisation for '
                                     'recommender systems']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Mike X. Cohen, <em>Practical Linear Algebra for Data Science: From Core Concepts to Applications Using '
        'Python</em> (O&rsquo;Reilly), named in the lab&rsquo;s record; the lecture&rsquo;s record names Strang, '
        '<em>Introduction to Linear Algebra</em>.',
        'Python with NumPy (and a notebook environment such as Jupyter).',
        a(OCW_1806, 'MIT OpenCourseWare 18.06 Linear Algebra') + ' and ' + a(OCW_18065, 'MIT 18.065 Matrix Methods in '
          'Data Analysis, Signal Processing, and Machine Learning') + ' (free lectures by Strang).']) +
    '<h2>Career Pathways</h2>' + ul([DATASCI, MATHEM,
                                     'Machine learning and scientific computing roles, where these decompositions are '
                                     'daily tools.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(FIU_4107L, 'FIU catalogue entry for MAS4107L') + '; ' + a(FIU_MATH, 'FIU Department of Mathematics and '
                                                                   'Statistics') + '.',
        'In Florida: the lecture ' + c('MAS4107') + ' (FIU; FAU teaches a proof-based Linear Algebra 2 under the same '
        'number), the first course ' + c('MAS3105') + ', and UF&rsquo;s ' + c('MAS4115') + ' Linear Algebra for Data '
        'Science.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Florida International University', 'Linear Algebra II Lab', '1', 'not published']]) +
    '<p>1 credit, not repeatable. FIU publishes no hours; this guide uses 30 contact hours (about 2 hours a week, a '
    'common pattern for a 1-credit computing lab).</p>'
    '<h3>Same number, different course at FAU</h3><p>FAU&rsquo;s MAS 4107 Linear Algebra 2 is a proof course (vector '
    'spaces over general fields, Jordan normal form) with no lab. FIU&rsquo;s is applied and computational. A transfer '
    'student should carry the syllabus.</p>' +
    ai('Code assistants write NumPy well, which makes the lab&rsquo;s real skill the checking: test every routine on a '
       'small matrix whose decomposition you can verify by hand, and compare with numpy.linalg before trusting it.'))
write('MAS4107L', {'title': 'Linear Algebra II Lab', 'html_content': html, 'credits': 1, 'contact_hours': 30,
                   'prerequisites': 'MAS 3105 and permission of the instructor; take with the lecture MAS 4107 (FIU’s '
                                    'catalogue prints “MAP 4107”). Florida International University only.',
                   'version': '1.0',
                   'offering_notes': {
                       'summary': 'One institution, 1 credit; no contact hours published.', 'hours_source': 'derived',
                       'derived_contact_hours': 30,
                       'derivation': 'About 2 hours a week for a 1-credit computing lab.',
                       'offerings': [off('FIU', 'Florida International University', 'Linear Algebra II Lab', 1,
                                         'Corequisite printed as MAP 4107; the lecture is MAS 4107.')]}})

# ================================================================ CIS1352
html = (
    '<h2>Course Description</h2>' +
    note('Only Chipola College carries CIS1352 in Florida&rsquo;s public colleges and universities. It publishes the '
         'description, prerequisite, 3 credits and a syllabus with outcomes.') +
    '<p>Chipola&rsquo;s description: &ldquo;This course is an introduction to the principles and practices of network '
    'and system penetration testing, and techniques to defend against attacks that exploit system vulnerabilities. CIS '
    '1352 prepares students for the EC-Council Certified Ethical Hacking industry certification. This course includes '
    'both lecture and structured lab experiences&rdquo; (' + a(CC_1352, 'Chipola syllabus, CIS 1352') + ').</p>'
    '<p>⚠ <strong>The title undersells it.</strong> &ldquo;Introduction to Server and Network Security&rdquo; sounds like '
    'a security survey; the content is <strong>ethical hacking</strong>: attacking systems, with permission, to find '
    'weaknesses before criminals do. Chipola&rsquo;s security survey is its prerequisite, ' + c('CTS1120') +
    ' Introduction to Network Security (Security+ preparation). Most Florida colleges teach ethical hacking as ' +
    c('CIS2352') + ' (nine colleges) or ' + c('CIS2352C') + '.</p>'
    '<p>It is in Chipola&rsquo;s Network Systems Technology A.S. (Network/Cybersecurity specialisation) and its Network '
    'Security certificate.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From Chipola&rsquo;s syllabus:</p>' + li([
        'Explain ethical hacking, its ethics and its legal limits.',
        'Apply cryptography and encryption resources.',
        'Gather information about networks and hosts (reconnaissance and scanning).',
        'Evaluate system hacking techniques and the defences against them.',
        'Deal with Trojans, backdoors, viruses and worms using best practices.',
        'Evaluate attacks on applications and wireless networks.',
    ]) + '<h3>Optional Outcomes</h3><p>What CEH preparation commonly adds:</p>' + li([
        'Use scanning and exploitation tools such as Nmap and Metasploit in a lab.',
        'Describe social engineering and denial-of-service attacks.', 'Write a penetration test report.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Ethics and law of hacking', 'Cryptography', 'Footprinting, scanning and enumeration', 'System hacking',
        'Malware: Trojans, backdoors, viruses and worms', 'Web application attacks', 'Wireless attacks']) +
    '<h3>Optional Topics</h3>' + li(['Social engineering', 'Denial of service', 'Penetration test reporting']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'TestOut <em>Ethical Hacker Pro</em> (named on the 2023–24 syllabus), an online lab course.',
        'EC-Council Certified Ethical Hacker (CEH), the certification the course prepares for; '
        + a(PENTEST, 'CompTIA PenTest+') + ' covers similar ground.',
        a(OWASP, 'OWASP Top 10') + ': the free reference list of web application risks.']) +
    '<h2>Career Pathways</h2>' + ul([INFOSEC, PENTESTER, NETADMIN]) +
    '<h2>Where to Learn More</h2>' + ul([
        a(CC_1352, 'Chipola&rsquo;s CIS 1352 syllabus') + '.',
        'In Florida: ' + c('CIS2352') + ' and ' + c('CIS2352C') + ' Ethical Hacking, ' + c('CET2892C') + ' Ethical '
        'Hacking (Valencia), and ' + c('CIS2222') + ' Penetration Testing (NWF State).']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Chipola College', 'Introduction to Server and Network Security', '3', 'not published']]) +
    '<p>3 credits; Chipola lists 3 hours a week, 45 contact hours (' + H45 + '), with lab work inside them.</p>'
    '<h3>Prerequisite</h3><p>CTS 1120 or equivalent certifications, or consent of the department.</p>'
    '<h3>⚠ The law</h3><p>Everything in this course is a crime outside a lab or a written authorisation. Florida&rsquo;s '
    'offences against users of computers (' + a(FS815, 's. 815.06, F.S.') + ') cover access &ldquo;without '
    'authorization or exceeding authorization&rdquo;, and federal law covers the same. Practise only on the '
    'course&rsquo;s lab systems or ones you own.</p>' +
    ai('Attackers and defenders both use AI now: to write phishing text, explain exploit code and triage alerts. Treat '
       'AI-generated exploit or scanning commands like any untrusted code, run them only in the lab, and never point '
       'them at a system without written permission.'))
write('CIS1352', {'title': 'Introduction to Server and Network Security (Ethical Hacking)', 'html_content': html,
                  'credits': 3, 'contact_hours': 45,
                  'prerequisites': 'CTS 1120 Introduction to Network Security or equivalent certifications, or consent '
                                   'of the department. Chipola College only.', 'version': '1.0',
                  'offering_notes': {
                      'summary': 'One public institution, 3 credits; 3 hours a week.', 'hours_source': 'derived',
                      'derived_contact_hours': 45, 'derivation': 'Florida convention: 45 hours for a 3-credit course; '
                                                                 'Chipola lists 3 hours a week.',
                      'offerings': [off('CC', 'Chipola College', 'Introduction to Server and Network Security', 3,
                                        'Prerequisite CTS 1120 or certifications or consent; CEH preparation.')]}})
