# -*- coding: utf-8 -*-
"""Batch 277: ETI2619, ETS2633C, MAS1305, MAS2103, MAS4156, MAS5331, MAS6333, MAS2930, MAS4115, ETD2340
(scheduled request check).

    python scratchpad/b277_build.py      (run from Tools/)

Sources read 2026-12-03:
  SCNS flat file (b270_look.py): ETI2619 SPC 3 (eff. 2019-03-19); ETS2633C PBSC 3 (2019-08-01); MAS1305 FAU 3 (no date);
      MAS2103 SCF, FAMU, BC, PBSC, MDC, SPC, EFSC 3, CF 4, FAU 3 (Matrix Theory and Honors Matrix Theory), Doral 3
      (private, left out); MAS4156 UNF 3, UF 3; MAS5331 FSU 3; MAS6333 FAU 3; MAS2930 UCF VAR (1999); MAS4115 UF 3 (2020);
      ETD2340 PHSC, IRSC, PESC, FSW, CC, TSC 3; ETD2340C PBSC 3, DSC 3, EFSC 4.
  docs/All_StatewideInventory.xlsx (b271_inv.py): descriptions, prerequisites, outcomes and texts for all but MAS1305,
      MAS5331 and MAS2930 (title and credits only).
  Coursedog caches (b277_cache.py): FAU MAS2103 (both versions, prereq MAC 2233 or MAC 2311 grade C; Gordon Rule
      computational on the honors version), FAU MAS6333 (graduate standing, MAS 5311 and MAS 5312 grade C), FAU MAS5311/5312;
      FSU MAS5331 "Inactive" (description: intensive study of groups, rings, fields), MAS5332 inactive, MAS5311/5312 active;
      no FAU MAS1305 in FAU's catalogue; no UCF MAS2930 in UCF's catalogue cache.
  UNF course cache 2026-27: MAS 4156 (GM) Vector Analysis, 3 cr, prereq MAC 2313.
  UF catalogue: MAS 4115 (search and mathematics page; Data Science B.S.; Build-AI attribute); MAS 4156 not found in
      the 2026-27 catalogue (search "Results not found"; not on the mathematics course page).
  St. Petersburg courses.spcollege.edu ETI-2619 (description; credits blank).
  Palm Beach State 2026-27 smartcatalogiq ETS2633C (AS; prereq ETS2606C grade C; 3 credits) and ETS2606C (prereq ETS2680C).
  Pasco-Hernando 2026-27 smartcatalogiq ETD 2340 (45 class hours, lab fee, prereq ETD 2320). Chipola archived syllabus
      ETD2340 (2023-24; Omura, Mastering AutoCAD 2019; recommended coreq ETD 1320 or permission).
  Links read (b277_links.py): O*NET summaries (2025 medians), MIT OCW 18.06, 18.065, 18.02SC, 18.703, 18.705; LibreTexts
      Linear Algebra shelf; ASQ CSSGB; A3 automate.org; ADDA; FAU, UCF catalogue, FSU bulletin, UNF math, FSU/FAU math.
"""
import sys

sys.path.insert(0, 'scratchpad')
from b262_common import li, ul, a, c, write, table, off  # noqa: E402

ON = 'https://www.onetonline.org/link/summary/'
OCW_1806 = 'https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/'
OCW_18065 = ('https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-'
             'spring-2018/')
OCW_1802 = 'https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/'
OCW_18703 = 'https://ocw.mit.edu/courses/18-703-modern-algebra-spring-2013/'
OCW_18705 = 'https://ocw.mit.edu/courses/18-705-commutative-algebra-fall-2008/'
LIBRE_LA = 'https://math.libretexts.org/Bookshelves/Linear_Algebra'
ASQ_GB = 'https://www.asq.org/cert/six-sigma-green-belt'
A3 = 'https://www.automate.org/'
ADDA = 'https://www.adda.org/'
FAU = 'https://www.fau.edu/'
FAU_MATH = 'https://www.fau.edu/science/departments/math/'
UCF_CAT = 'https://www.ucf.edu/catalog/'
FSU_BUL = 'https://bulletin.fsu.edu/'
FSU_MATH = 'https://mathematics.fsu.edu'
UF_4115 = 'https://catalog.ufl.edu/search/?P=MAS%204115'
UF_MATH = 'https://catalog.ufl.edu/UGRD/courses/mathematics/'
UNF_MATH = 'https://www.unf.edu/coas/math-stat/'
SPC_2619 = 'https://courses.spcollege.edu/description/ETI-2619/expopup'
PB_2633 = 'https://palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/ets-engineering/2000/ets2633c/'
PB_2606 = 'https://palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/ets-engineering/2000/ets2606c/'
PH_2340 = ('https://phsc.smartcatalogiq.com/en/2026-2027/catalog-and-student-handbook/courses/'
           'etd-engineering-technology-drafting/2000/etd-2340')
CC_2340 = 'https://www.chipola.edu/archived-course-syllabi/etd2340/'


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


MATHEM = onet('15-2021.00', 'Mathematicians', '$126,710')
DATASCI = onet('15-2051.00', 'Data scientists', '$120,230')
STATIST = onet('15-2041.00', 'Statisticians', '$105,650')
MATHPROF = onet('25-1022.00', 'Mathematical science teachers, postsecondary', '$79,940')
ELEMT = onet('25-2021.00', 'Elementary school teachers, except special education', '$63,970')
MECHDR = onet('17-3013.00', 'Mechanical drafters', '$71,550')
ARCHDR = onet('17-3011.00', 'Architectural and civil drafters', '$66,150')
ROBTECH = onet('17-3024.01', 'Robotics technicians', '$73,900')
MACHMECH = onet('49-9041.00', 'Industrial machinery mechanics', '$64,520')
PMSPEC = onet('13-1082.00', 'Project management specialists', '$102,320')
ORA = onet('15-2031.00', 'Operations research analysts', '$88,940')
IETECH = onet('17-3026.00', 'Industrial engineering technologists and technicians', '$66,120')
MECHENG = onet('17-2141.00', 'Mechanical engineers', '$104,110')
ELECENG = onet('17-2072.00', 'Electronics engineers, except computer', '$130,220')

H45 = '3 credits of lecture, 45 contact hours over a 15-week term'

# ================================================================ ETI2619
html = (
    '<h2>Course Description</h2>' +
    note('Only St. Petersburg College carries ETI2619 in Florida&rsquo;s public colleges and universities. St. '
         'Petersburg publishes its description but not its credits or hours; the state record lists 3 credits.') +
    '<p>St. Petersburg&rsquo;s description: &ldquo;This course provides the concepts and methods for implementing Six '
    'Sigma project management utilizing Six Sigma methodologies. The course will cover the aspects of developing '
    'projects, managing risk, understanding customers&rsquo; needs and requirements, estimating costs, developing '
    'schedules, integrating cost and schedule controls, and evaluating projects. This course will also utilize a variety '
    'of project management tools and performance measures including the model of define, measure, analyze, improve, and '
    'control (DMAIC).&rdquo;</p>'
    '<p>It is the project-management course in St. Petersburg&rsquo;s group of Six Sigma courses, beside ' +
    c('ETI1622') + ' Intro to Lean Six Sigma, ' + c('ETI2610') + ' Six Sigma Methodology and Tools, ' + c('ETI2623') +
    ' Lean Systems and the capstone ' + c('ETI2626') + '. Where the methodology course teaches the statistical tools, '
    'this one teaches how to run the project they are used in: charter, budget, schedule, risk and review. The state '
    'record lists no prerequisite.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From the state course record:</p>' + li([
        'Explain the steps in a Six Sigma project plan.',
        'Prepare a project budget.',
        'Establish a project schedule.',
        'Integrate customer satisfaction into the project.',
        'Use failure modes and effects analysis (FMEA) to assess risk.',
        'Explain the value of evaluating projects.',
        'Apply the fundamentals of the Six Sigma methodology (DMAIC) to project management.',
    ]) + '<h3>Optional Outcomes</h3><p>What a course of this kind commonly covers:</p>' + li([
        'Write a project charter with a problem statement, scope, goal and financial benefit.',
        'Identify stakeholders and capture the voice of the customer (critical-to-quality requirements).',
        'Build a work breakdown structure and a Gantt chart; find the critical path.',
        'Track a project with earned-value measures (cost and schedule variance).',
        'Run tollgate reviews at the end of each DMAIC phase.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Developing and selecting projects', 'Customer needs and requirements', 'Cost estimating and budgets',
        'Scheduling', 'Integrated cost and schedule control', 'Risk management and FMEA', 'Project evaluation',
        'DMAIC as a project model']) +
    '<h3>Optional Topics</h3>' + li(['Project charters and tollgates', 'Earned value', 'Team roles (champion, Black '
                                     'Belt, Green Belt, process owner)', 'Change management']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'The state record names no textbook; check St. Petersburg&rsquo;s current list.',
        'Project scheduling software (Microsoft Project or similar) and a spreadsheet for budgets and FMEA worksheets.',
        a(ASQ_GB, 'ASQ Six Sigma Green Belt (CSSGB) body of knowledge') + ', which includes project management.']) +
    '<h2>Career Pathways</h2>' + ul([IETECH, PMSPEC,
                                     'Process improvement and project roles in Tampa Bay&rsquo;s manufacturing, health '
                                     'systems and financial services employers, which run Lean Six Sigma programmes.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(SPC_2619, 'St. Petersburg College&rsquo;s course description') + '.',
        'In Florida: ' + c('ETI1622') + ' Concepts of Lean and Six Sigma (twelve colleges), ' + c('ETI2610') +
        ' Principles of Six Sigma (Central Florida, State College of Florida, St. Petersburg) and the capstone ' +
        c('ETI2626') + '.',
        a(ASQ_GB, 'ASQ Six Sigma Green Belt certification') + '.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['St. Petersburg College', 'Six Sigma Project Management', '3', 'not published']]) +
    '<p>3 credits; 45 contact hours derived (' + H45 + '). No prerequisite is listed, but the course assumes a first '
    'Six Sigma course; take ETI 1622 first if you are new to the subject.</p>'
    '<h3>Transfer</h3><p>An occupational course; no other public college carries the number. It is not a substitute for '
    'a university project management course.</p>' +
    ai('AI tools draft charters, schedules and FMEA tables quickly, and they will fill an FMEA with plausible severity '
       'ratings nobody measured. The ratings, costs and dates must come from the real process and the team.'))
write('ETI2619', {'title': 'Six Sigma Project Management', 'html_content': html, 'credits': 3, 'contact_hours': 45,
                  'prerequisites': 'None listed. St. Petersburg College only; a first Six Sigma course (ETI 1622) is a '
                                   'sensible start.', 'version': '1.0',
                  'offering_notes': {
                      'summary': 'One institution, 3 credits; no contact hours published.', 'hours_source': 'derived',
                      'derived_contact_hours': 45, 'derivation': 'Florida convention: 45 hours for a 3-credit lecture.',
                      'offerings': [off('SPC', 'St. Petersburg College', 'Six Sigma Project Management', 3)]}})

# ================================================================ ETS2633C
html = (
    '<h2>Course Description</h2>' +
    note('Only Palm Beach State College carries ETS2633C in Florida&rsquo;s public colleges and universities. It '
         'publishes a description, the prerequisite and 3 credits, but no contact hours.') +
    '<p>Palm Beach State&rsquo;s description: &ldquo;This course focuses on laboratory work designed to practice and '
    'reinforce basic principles of robotics technology. The emphasis is on classification, operation, maintenance and '
    'troubleshooting in the robotics industry. Students use hands-on practices to become familiar with various sections '
    'of a robotic system, including design, setup, programming, operations and troubleshooting of robotics '
    'systems.&rdquo; (' + a(PB_2633, 'Palm Beach State, ETS2633C') + ')</p>'
    '<p>It is the second robotics course in Palm Beach State&rsquo;s A.S. engineering technology programme, after ' +
    c('ETS2606C') + ' Robotics (grade C or higher), which itself follows ETS&nbsp;2680C. ⚠ <strong>The title names PLCs; '
    'the description does not.</strong> The course outcomes speak of interfacing a robot with external input and output '
    'devices, which in an industrial cell usually means a programmable logic controller, but the PLC programming itself '
    'is taught in Florida under courses such as ' + c('ETS2542C') + ' and ' + c('ETS2673C') + '.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From the state course record:</p>' + li([
        'Classify robots by mechanical structure.',
        'Program complex robot functions.',
        'Interface a robot with external input and output devices, in hardware and software.',
        'Design a robotic system for an industrial or manufacturing application.',
        'Set up, operate and maintain a complex robotic system.',
        'Troubleshoot robotic systems, hardware and software, at system and component level.',
    ]) + '<h3>Optional Outcomes</h3><p>What a course of this kind commonly covers:</p>' + li([
        'Exchange signals between a robot controller and a PLC to run a work cell.',
        'Teach and edit points and frames on an industrial robot teach pendant.',
        'Apply robot cell safety: guarding, interlocks and emergency stops.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Robot classification and configurations', 'Advanced robot programming', 'Input/output interfacing',
        'Robotic system design for manufacturing', 'Setup and operation', 'Maintenance', 'Troubleshooting']) +
    '<h3>Optional Topics</h3>' + li(['Robot&ndash;PLC handshaking in a work cell', 'Vision and sensors',
                                     'Cell safety standards']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Industrial robot trainers with teach pendants and the college&rsquo;s lab equipment.',
        a(A3, 'A3, the Association for Advancing Automation') + ': industry news, standards and training.']) +
    '<h2>Career Pathways</h2>' + ul([ROBTECH, MACHMECH, IETECH,
                                     'Automation technicians in South Florida&rsquo;s manufacturing, medical device and '
                                     'distribution employers.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(PB_2633, 'Palm Beach State, ETS2633C') + ' and ' + a(PB_2606, 'ETS2606C Robotics') + '.',
        'In Florida: ' + c('ETS2606C') + ' Robotics (Palm Beach State, Gulf Coast), ' + c('ETS1603C') +
        ' Fundamentals of Robotics, and the PLC courses ' + c('ETS2542C') + ' and ' + c('ETS2673C') + '.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Palm Beach State College', 'Industrial Applications Using PLCs and Robotics', '3', 'not published']]) +
    '<p>3 credits; 60 contact hours derived (the Florida convention for a 3-credit C course, lecture with laboratory). '
    'Prerequisite ETS 2606C, grade C or higher.</p>'
    '<h3>Transfer</h3><p>An A.S. course; it counts within Palm Beach State&rsquo;s programme. Credit toward a B.A.S. in '
    'engineering technology is decided by the receiving college.</p>' +
    ai('A chatbot can suggest robot program structure, but it does not know your controller&rsquo;s language or your '
       'cell&rsquo;s I/O map. Never run AI-written motion code on a robot before checking it at reduced speed.'))
write('ETS2633C', {'title': 'Industrial Applications Using PLCs and Robotics', 'html_content': html, 'credits': 3,
                   'contact_hours': 60,
                   'prerequisites': 'ETS 2606C Robotics with a grade of C or higher. Palm Beach State College only.',
                   'version': '1.0',
                   'offering_notes': {
                       'summary': 'One institution, 3 credits; no contact hours published.', 'hours_source': 'derived',
                       'derived_contact_hours': 60,
                       'derivation': 'Florida convention: 60 hours for a 3-credit C (lecture with laboratory) course.',
                       'offerings': [off('PBSC', 'Palm Beach State College',
                                         'Industrial Applications Using PLCs and Robotics', 3,
                                         'Prerequisite ETS 2606C, grade C.')]}})

# ================================================================ MAS1305
html = (
    '<h2>Course Description</h2>' +
    box('Only <em>Florida Atlantic University</em> carries MAS1305 in the state course record, and the record gives only '
        'a title (&ldquo;Topics in Elementary Education Mathematics&rdquo;) and 3 credits, with no effective date. The '
        'course does not appear in FAU&rsquo;s current catalogue, so it may no longer be taught. This guide sets out what '
        'the record shows and what a course of this kind commonly covers. Ask FAU before relying on it.') +
    '<p>The title places it among the mathematics courses written for <strong>future elementary school '
    'teachers</strong>: the number system, operations, fractions, geometry and measurement studied deeply enough to '
    'teach them. Florida&rsquo;s colleges teach that subject today mainly as ' + c('MAE2801') + ' Elementary School '
    'Mathematics, and many education students take ' + c('MGF1106') + ' and ' + c('MGF1107') + ' Mathematics for '
    'Liberal Arts for general education.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>What the title makes certain:</p>' + li([
        'Explain mathematical topics from the elementary school curriculum at a level deeper than the one taught.',
        'Connect those topics to how children learn them.']) +
    '<h3>Optional Outcomes</h3><p>What a course of this kind commonly covers:</p>' + li([
        'Explain place value and number bases.', 'Model operations on whole numbers, fractions and decimals.',
        'Solve problems with ratio and proportion.', 'Reason about shapes, measurement and simple data.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li(['Elementary school mathematics content']) +
    '<h3>Optional Topics</h3>' + li(['Number systems and place value', 'Fractions and decimals', 'Geometry and '
                                     'measurement', 'Problem solving', 'Data and probability']) +
    '<h2>Career Pathways</h2>' + ul([ELEMT]) +
    '<h2>Where to Learn More</h2>' + ul([
        a(FAU, 'Florida Atlantic University') + ': ask its College of Education or ' + a(FAU_MATH, 'Department of '
        'Mathematical Sciences') + ' whether MAS 1305 is still offered.',
        'In Florida: ' + c('MAE2801') + ' Elementary School Mathematics, the course most colleges use for this subject; ' +
        c('MGF1106') + ' and ' + c('MGF1107') + ' Mathematics for Liberal Arts.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Florida Atlantic University', 'Topics in Elementary Education Mathematics', '3', 'not published']]) +
    '<p>3 credits; 45 contact hours derived (' + H45 + '). No prerequisite is published.</p>'
    '<h3>Transfer</h3><p>If you took it, keep the syllabus: an education programme will compare it with MAE&nbsp;2801. '
    'Whether it meets the general education mathematics requirement is not on record.</p>')
write('MAS1305', {'title': 'Topics in Elementary Education Mathematics', 'html_content': html, 'credits': 3,
                  'contact_hours': 45,
                  'prerequisites': 'None published. Florida Atlantic University only, and not in its current catalogue.',
                  'version': '1.0',
                  'offering_notes': {
                      'summary': 'One institution, 3 credits, title only; not in the current catalogue.',
                      'hours_source': 'derived', 'derived_contact_hours': 45,
                      'derivation': 'Florida convention: 45 hours for a 3-credit lecture.',
                      'offerings': [off('FAU', 'Florida Atlantic University',
                                        'Topics in Elementary Education Mathematics', 3,
                                        'Not in FAU’s current catalogue.')]}})

# ================================================================ MAS2103
ROWS_2103 = [
    ('BC', 'Broward College', 'Linear Algebra', 3, 'MAC 1114 and MAC 1140, or MAC 1147, grade C.'),
    ('CF', 'College of Central Florida', 'Matrix and Linear Algebra', 4, 'MAC 2312. Lay, Lay and McDonald text.'),
    ('EFSC', 'Eastern Florida State College', 'Linear Algebra', 3, 'MAC 2311 or MAC 1311H, grade C.'),
    ('FAMU', 'Florida A&M University', 'Linear Algebra', 3, 'MAC 2312 Calculus II.'),
    ('FAU', 'Florida Atlantic University', 'Matrix Theory (and Honors Matrix Theory)', 3,
     'MAC 2233 or MAC 2311, grade C. Repeatable to 6 credits.'),
    ('MDC', 'Miami Dade College', 'Elementary Linear Algebra', 3, 'MAC 2311.'),
    ('PBSC', 'Palm Beach State College', 'Linear Algebra', 3, 'MAC 2311 or MAC 2233.'),
    ('SPC', 'St. Petersburg College', 'Linear Algebra', 3, 'MAC 2311, grade C.'),
    ('SCFMS', 'State College of Florida', 'Linear Algebra', 3, 'MAC 2311 or permission.'),
]
html = (
    '<h2>Course Description</h2>'
    '<p><strong>MAS2103</strong> is the lower-division first course in <strong>linear algebra</strong>: systems of linear '
    'equations, matrices, determinants, vectors and vector spaces, linear transformations, and eigenvalues and '
    'eigenvectors. Seven Florida state colleges and two universities (Florida A&amp;M and Florida Atlantic) carry it. '
    'Miami Dade&rsquo;s description is typical: &ldquo;linear systems of equations, matrices, determinants, vector spaces, '
    'inner product spaces, linear transformations, linear independence and basis, eigenvalues and eigenvectors, '
    'decomposition theorems, and elements of proof writing. Computational course.&rdquo;</p>'
    '<p>It is taken by mathematics, engineering, physics and computer science students, usually alongside or after '
    'Calculus I. The emphasis is computational at most colleges; Miami Dade, St. Petersburg and Florida A&amp;M add some '
    'proof and abstract vector spaces. Most of Florida&rsquo;s universities teach the first linear algebra course as ' +
    c('MAS3105') + ' instead (often 4 credits), and UF as MAS&nbsp;3114 or MAS&nbsp;4105.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>Common to the colleges&rsquo; course records:</p>' + li([
        'Solve systems of linear equations by Gaussian and Gauss&ndash;Jordan elimination.',
        'Perform matrix algebra and find the inverse of a matrix.',
        'Compute determinants and use their properties.',
        'Perform vector operations in R<sup>n</sup>; decide linear independence and span.',
        'Find a basis and the dimension of a vector space or subspace, and the null space, column space and rank of a '
        'matrix.',
        'Find the matrix of a linear transformation, its kernel and range.',
        'Compute eigenvalues and eigenvectors and diagonalise a matrix.',
    ]) + '<h3>Optional Outcomes</h3><p>Named by some colleges:</p>' + li([
        'Apply the Gram&ndash;Schmidt process and orthogonal projection, including least squares (FAU, Palm Beach State, '
        'Miami Dade).',
        'Work with abstract spaces of polynomials, functions and matrices (Miami Dade).',
        'Write short proofs (Miami Dade, Florida A&amp;M).',
        'Use the dot and cross products and the equations of lines and planes (State College of Florida, FAU).',
        'Use software or a graphing calculator for linear algebra (Palm Beach State, FAU).',
        'Find a singular value decomposition (Central Florida).']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Systems of linear equations and row reduction', 'Matrix operations and inverses', 'Determinants',
        'Vectors, span and linear independence', 'Vector spaces, subspaces, basis, dimension and rank',
        'Linear transformations', 'Eigenvalues, eigenvectors and diagonalisation']) +
    '<h3>Optional Topics</h3>' + li(['Inner product spaces and orthogonality', 'Gram&ndash;Schmidt and least squares',
                                     'Change of basis', 'Cramer&rsquo;s rule', 'Singular value decomposition',
                                     'Applications (networks, Markov chains, differential equations)']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Texts named in the course records: Anton, <em>Elementary Linear Algebra</em> (Palm Beach State, FAU); Lay, Lay '
        'and McDonald, <em>Linear Algebra and Its Applications</em> (Central Florida). Check the current list.',
        a(OCW_1806, 'MIT OpenCourseWare 18.06 Linear Algebra') + ' (Gilbert Strang; free lectures and problem sets).',
        a(LIBRE_LA, 'LibreTexts linear algebra textbooks') + ' (free).',
        'Software: MATLAB, Python with NumPy, or a graphing calculator.']) +
    '<h2>Career Pathways</h2>' + ul([DATASCI, STATIST, ORA, MECHENG,
                                     'Linear algebra is a prerequisite for differential equations, numerical methods, '
                                     'machine learning, computer graphics and structural analysis.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([[n, t, str(cr), '60 derived' if cr == 4 else '45 derived'] for (_, n, t, cr, _) in ROWS_2103]) +
    '<p>Eight of the nine carry it at 3 credits; <strong>College of Central Florida carries it at 4</strong> (Matrix and '
    'Linear Algebra). No institution publishes contact hours: 45 derived for 3 credits, 60 for Central Florida&rsquo;s 4. '
    'FAU files an Honors College version under the same number.</p>'
    '<h3>Prerequisites differ</h3><p>Calculus I (MAC 2311) at most colleges; Calculus II (MAC 2312) at Florida A&amp;M '
    'and Central Florida; MAC 2233 Business Calculus also accepted at FAU and Palm Beach State; and only precalculus at '
    'Broward (MAC 1114 and MAC 1140, or MAC 1147, grade C).</p>'
    '<h3>Transfer</h3><p>MAS 2103 and MAS 3105 are different numbers, so the state numbering system does not make them '
    'automatic equivalents. Before you take MAS 2103 to meet a university&rsquo;s linear algebra requirement, check '
    'whether that university accepts it for ' + c('MAS3105') + ' (or MAS 3114 at UF). Central Florida&rsquo;s 4-credit '
    'version is the closest to the 4-credit university courses.</p>' +
    ai('Computer algebra and AI tools row-reduce and diagonalise instantly; the course tests whether you know what the '
       'result means and when it is wrong. Use them to check hand work, and learn to spot an eigenvector that fails Av '
       '= &lambda;v.'))
write('MAS2103', {'title': 'Linear Algebra', 'html_content': html, 'credits': 3, 'contact_hours': 45,
                  'prerequisites': 'Varies: MAC 2311 Calculus I at most colleges (grade C at EFSC, SPC, FAU; MAC 2233 also '
                                   'accepted at FAU and PBSC); MAC 2312 Calculus II at FAMU and CF; precalculus (MAC 1114 '
                                   'and MAC 1140, or MAC 1147, grade C) at Broward.', 'version': '1.0',
                  'offering_notes': {
                      'summary': 'Nine public institutions; eight at 3 credits, College of Central Florida at 4. No '
                                 'contact hours published.', 'hours_source': 'derived', 'derived_contact_hours': 45,
                      'derivation': 'Florida convention: 45 hours for a 3-credit lecture (60 for CF’s 4 credits).',
                      'offerings': [off(code, n, t, cr, nt) for (code, n, t, cr, nt) in ROWS_2103]}})

# ================================================================ MAS4156
html = (
    '<h2>Course Description</h2>' +
    note('Two universities carry MAS4156 in the state course record: the University of North Florida, which lists it in '
         'its 2026&ndash;27 catalogue, and the University of Florida, whose 2026&ndash;27 catalogue no longer shows it. '
         'Both at 3 credits.', 'Two institutions.') +
    '<p>UNF&rsquo;s description: &ldquo;This course covers vector fields, curl, gradient, divergence, line and surface '
    'integrals, Green&rsquo;s theorem, Stokes&rsquo; theorem, the divergence theorem, and physical applications.&rdquo; '
    'Prerequisite MAC 2313 (Calculus III). UF&rsquo;s record adds a review of vector algebra, lines, planes and space '
    'curves, and volume integrals; it said credit is given for only one of MAS 4156 and the graduate MAS 5157.</p>'
    '<p><strong>Vector analysis</strong> takes the last chapters of Calculus III further: the calculus of vector fields '
    'that underlies electromagnetism, fluid mechanics and heat transfer. UNF puts (GM) before the title, its mark for a '
    'Gordon Rule mathematics course.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From the course descriptions:</p>' + li([
        'Compute the gradient, divergence and curl and interpret them physically.',
        'Evaluate line integrals and surface integrals.',
        'State and apply Green&rsquo;s theorem, Stokes&rsquo; theorem and the divergence theorem.',
        'Apply vector analysis to physical problems.',
    ]) + '<h3>Optional Outcomes</h3>' + li([
        'Describe space curves with arc length, curvature and torsion (UF&rsquo;s record).',
        'Use curvilinear coordinates (cylindrical and spherical).',
        'Identify conservative fields and find potentials.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Vector fields', 'Gradient, divergence and curl', 'Line and surface integrals', 'Green&rsquo;s theorem',
        'Stokes&rsquo; theorem', 'The divergence theorem', 'Physical applications']) +
    '<h3>Optional Topics</h3>' + li(['Vector algebra, lines, planes and space curves', 'Volume integrals',
                                     'Curvilinear coordinates', 'Conservative fields']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        a(OCW_1802, 'MIT OpenCourseWare 18.02SC Multivariable Calculus') + ': its last units cover line integrals, '
        'surface integrals and the theorems of Green, Stokes and Gauss (free).']) +
    '<h2>Career Pathways</h2>' + ul([MATHEM, ELECENG, MECHENG,
                                     'Physics and engineering graduate study, where field theory starts here.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(UNF_MATH, 'UNF Department of Mathematics and Statistics') + '.',
        a(UF_MATH, 'UF mathematics course list') + ' (2026&ndash;27; MAS 4156 is not on it).',
        'In Florida: ' + c('MAC2313') + ' Calculus III, the prerequisite, which introduces the same theorems.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['University of North Florida', '(GM) Vector Analysis', '3', 'not published'],
            ['University of Florida', 'Introduction to Vector Analysis (not in the 2026&ndash;27 catalogue)', '3',
             'not published']]) +
    '<p>3 credits at both; 45 contact hours derived (' + H45 + ').</p>'
    '<h3>Gordon Rule</h3><p>The (GM) mark at UNF identifies a Gordon Rule mathematics course; ask UNF how it counts '
    'toward your requirements and what minimum grade applies.</p>' +
    ai('A computer algebra system evaluates a surface integral in seconds; the hard part is setting it up, with the right '
       'parametrisation and orientation. Check any AI-produced set-up against the theorem before trusting the number.'))
write('MAS4156', {'title': 'Vector Analysis', 'html_content': html, 'credits': 3, 'contact_hours': 45,
                  'prerequisites': 'MAC 2313 Calculus III (UNF).', 'version': '1.0',
                  'offering_notes': {
                      'summary': 'UNF and UF, both 3 credits; UF’s 2026-27 catalogue no longer lists it.',
                      'hours_source': 'derived', 'derived_contact_hours': 45,
                      'derivation': 'Florida convention: 45 hours for a 3-credit lecture.',
                      'offerings': [off('UNF', 'University of North Florida', '(GM) Vector Analysis', 3,
                                        'Prerequisite MAC 2313.'),
                                    off('UF', 'University of Florida', 'Introduction to Vector Analysis', 3,
                                        'Not in the 2026-27 catalogue.')]}})

# ================================================================ MAS5331
html = (
    '<h2>Course Description</h2>' +
    box('Only <em>Florida State University</em> carries MAS5331, and FSU&rsquo;s own bulletin lists the course as '
        '<strong>inactive</strong>, as is its sequel MAS5332 Algebraic Structures II. The state record still shows the '
        'number. This guide says what the course was and where FSU teaches the subject now.', 'Retired course.') +
    '<p>FSU&rsquo;s description: &ldquo;This course is an intensive study of the structure of one or more of the following '
    'algebraic systems: groups, rings, fields.&rdquo; It was a 3-credit graduate course in abstract algebra.</p>'
    '<p>FSU&rsquo;s active graduate algebra courses are <strong>MAS 5311 Abstract Algebra I</strong> and <strong>MAS 5312 '
    'Abstract Algebra II</strong>: groups and group mappings, direct products, rings and ring mappings, extensions of '
    'rings and fields, factorisation, Galois theory and the structure of fields.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From the description:</p>' + li([
        'Analyse the structure of groups, rings or fields at graduate level.']) +
    '<h3>Optional Outcomes</h3><p>What a graduate algebra course of this kind commonly covered:</p>' + li([
        'Apply the isomorphism theorems and the Sylow theorems.', 'Classify finitely generated abelian groups.',
        'Work with ideals, quotient rings and polynomial rings.', 'Describe field extensions.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li(['Groups', 'Rings', 'Fields']) +
    '<h3>Optional Topics</h3>' + li(['Group actions and Sylow theory', 'Ideals and factorisation', 'Field extensions and '
                                     'Galois theory']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        a(OCW_18703, 'MIT OpenCourseWare 18.703 Modern Algebra') + ' (undergraduate groups, rings and fields; free).']) +
    '<h2>Career Pathways</h2>' + ul([MATHPROF, MATHEM]) +
    '<h2>Where to Learn More</h2>' + ul([
        a(FSU_BUL, 'FSU&rsquo;s bulletin') + ': search MAS 5311 and MAS 5312, the active graduate algebra courses; ' +
        a(FSU_MATH, 'FSU Department of Mathematics') + '.',
        'In Florida: the undergraduate courses before it, ' + c('MAS4301') + ' Abstract Algebra I and ' + c('MAS3301') +
        ' Abstract Algebra; at the graduate level, ' + c('MAS6333') + ' Commutative Algebra (FAU).']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Florida State University', 'Algebraic Structures I (inactive)', '3', 'not published']]) +
    '<p>3 credits; 45 contact hours derived (' + H45 + '). No prerequisite is on record; graduate standing and an '
    'undergraduate abstract algebra course would have been expected.</p>'
    '<h3>Transfer</h3><p>A transcript that shows MAS 5331 is graduate algebra credit; a graduate programme will compare '
    'it with its own first-year algebra course. Keep the syllabus if you have it.</p>')
write('MAS5331', {'title': 'Algebraic Structures I', 'html_content': html, 'credits': 3, 'contact_hours': 45,
                  'prerequisites': 'None on record (graduate course). Retired: inactive at FSU, the only carrier. Take MAS '
                                   '5311 Abstract Algebra I at FSU instead.', 'version': '1.0',
                  'offering_notes': {
                      'summary': 'One institution, 3 credits; inactive in FSU’s bulletin.',
                      'hours_source': 'derived', 'derived_contact_hours': 45,
                      'derivation': 'Florida convention: 45 hours for a 3-credit lecture.',
                      'offerings': [off('FSU', 'Florida State University', 'Algebraic Structures I', 3,
                                        'Inactive in FSU’s bulletin.')]}})

# ================================================================ MAS6333
html = (
    '<h2>Course Description</h2>' +
    note('Only Florida Atlantic University carries MAS6333 in Florida&rsquo;s public universities. FAU publishes its '
         'description, prerequisites and 3 credits.') +
    '<p>FAU&rsquo;s description: &ldquo;An introduction to commutative rings. Topics include ideals, modules, rings and '
    'modules of fractions, integral dependence and valuations and chain conditions (Noetherian and Artinian '
    'rings).&rdquo; Prerequisites: graduate standing, and MAS 5311 and MAS 5312 (Introductory Abstract Algebra 1 and 2) '
    'with a grade of C or better.</p>'
    '<p><strong>Commutative algebra</strong> is the algebra beneath algebraic geometry and algebraic number theory. The '
    'course record names the classic text, Atiyah and Macdonald, <em>Introduction to Commutative Algebra</em>, whose '
    'chapters match the topic list. It is a doctoral-level course in FAU&rsquo;s mathematics programme.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From the course record:</p>' + li([
        'Work with ideals of commutative rings: prime and maximal ideals, radicals and quotients.',
        'Work with modules, exact sequences and tensor products.',
        'Form rings and modules of fractions (localisation).',
        'Apply integral dependence and valuations.',
        'Apply chain conditions: Noetherian and Artinian rings and modules.',
        'Be prepared for advanced courses in abstract algebra.',
    ]) + '<h3>Optional Outcomes</h3><p>What a course on this text commonly adds:</p>' + li([
        'Prove the Hilbert basis theorem and the Nullstellensatz.', 'Use primary decomposition.',
        'Describe Dedekind domains and discrete valuation rings.', 'Define the dimension of a ring.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Ideals', 'Modules', 'Rings and modules of fractions', 'Integral dependence', 'Valuations',
        'Noetherian and Artinian rings']) +
    '<h3>Optional Topics</h3>' + li(['Primary decomposition', 'Hilbert&rsquo;s basis theorem and Nullstellensatz',
                                     'Dedekind domains', 'Dimension theory']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Atiyah, M. F., and Macdonald, I. G., <em>Introduction to Commutative Algebra</em> (named in the course record).',
        a(OCW_18705, 'MIT OpenCourseWare 18.705 Commutative Algebra') + ' (graduate; free readings and assignments).']) +
    '<h2>Career Pathways</h2>' + ul([MATHPROF, MATHEM,
                                     'Research in algebraic geometry, number theory and coding theory.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(FAU_MATH, 'FAU Department of Mathematical Sciences') + '.',
        'In Florida: the undergraduate algebra before it, ' + c('MAS4301') + ' and ' + c('MAS3301') + '.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Florida Atlantic University', 'Commutative Algebra', '3', 'not published']]) +
    '<p>3 credits; 45 contact hours derived (' + H45 + '). Graduate students only.</p>'
    '<h3>Workload</h3><p>A proof course at doctoral level: expect weekly problem sets that take longer than the lectures.</p>')
write('MAS6333', {'title': 'Commutative Algebra', 'html_content': html, 'credits': 3, 'contact_hours': 45,
                  'prerequisites': 'Graduate standing; MAS 5311 and MAS 5312 (Introductory Abstract Algebra 1 and 2) with '
                                   'a minimum grade of C. Florida Atlantic University only.', 'version': '1.0',
                  'offering_notes': {
                      'summary': 'One institution, 3 credits; no contact hours published.', 'hours_source': 'derived',
                      'derived_contact_hours': 45, 'derivation': 'Florida convention: 45 hours for a 3-credit lecture.',
                      'offerings': [off('FAU', 'Florida Atlantic University', 'Commutative Algebra', 3,
                                        'Graduate standing; MAS 5311 and MAS 5312, grade C.')]}})

# ================================================================ MAS2930
html = (
    '<h2>Course Description</h2>' +
    box('MAS2930 is a <strong>special topics</strong> number: its subject changes from one offering to the next. Only '
        '<em>the University of Central Florida</em> carries it in the state course record, at variable credit, and it does '
        'not appear in UCF&rsquo;s current catalogue course list. This guide explains how a course of this kind works; '
        'it cannot say what a given section teaches.', 'Variable-content course.') +
    '<p>In Florida&rsquo;s numbering system the digits <strong>930</strong> mark a special topics course: a department '
    'uses the number to teach a subject that has no regular course of its own, often for one term, and the topic appears '
    'in the section title on the schedule and on the transcript. The prefix MAS means algebraic structures, and the 2 '
    'makes it lower division.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3>' + li([
        'Meet the outcomes the instructor sets out in that section&rsquo;s syllabus, which depend on the topic.']) +
    '<h3>Optional Outcomes</h3><p>Lower-division algebra topics a department commonly offers this way:</p>' + li([
        'Use matrices and linear algebra in an applied setting.', 'Explore number theory or cryptography.',
        'Use computational tools for algebra.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li(['Set by the department for each offering']) +
    '<h2>How the Course Works</h2>' + ul([
        '<strong>Credit</strong> is set for each section (the record says variable). Check the hours on the schedule.',
        '<strong>Enrolment</strong> is through the regular schedule when a section is offered; some sections need the '
        'department&rsquo;s permission.',
        '<strong>Repeats:</strong> special topics numbers can usually be repeated when the topic differs; ask how many '
        'credits count toward your degree.',
        '<strong>Excess hours:</strong> credits beyond what a degree needs can count toward Florida&rsquo;s excess-hour '
        'surcharge; plan with an adviser.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(UCF_CAT, 'UCF&rsquo;s catalogues') + ' and its class schedule, for any section offered.',
        'In Florida: the regular courses in this subject, ' + c('MAS2103') + ' Linear Algebra and ' + c('MAS3105') +
        ' Linear Algebra.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['University of Central Florida', 'Special Topics', 'variable', 'not published']]) +
    '<p>The site needs a single figure, so this guide shows 3 credits and 45 contact hours (15 per credit); a section may '
    'carry fewer or more.</p>'
    '<h3>Transfer</h3><p>A special topics course transfers by its content, not its number. Keep the syllabus and the '
    'section title; a receiving institution may count it as an elective.</p>')
write('MAS2930', {'title': 'Special Topics in Algebra', 'html_content': html, 'credits': 3, 'contact_hours': 45,
                  'prerequisites': 'Set for each section by the department. Variable credit; University of Central Florida '
                                   'only, not in its current catalogue list.', 'version': '1.0',
                  'offering_notes': {
                      'summary': 'One institution, variable credit; special topics.', 'hours_source': 'derived',
                      'derived_contact_hours': 45,
                      'derivation': '15 contact hours per credit, shown at 3 credits; a section may differ.',
                      'offerings': [off('UCF', 'University of Central Florida', 'Special Topics', None,
                                        'Variable credit, set per section.')]}})

# ================================================================ MAS4115
html = (
    '<h2>Course Description</h2>' +
    note('Only the University of Florida carries MAS4115 in Florida&rsquo;s public universities. UF publishes its '
         'description, prerequisites and 3 credits.') +
    '<p>UF&rsquo;s description: &ldquo;A second course in linear algebra, focusing on topics that are the most essential '
    'for data science. Introduces theory and numerical methods required for large data-sets and machine learning. Topics '
    'include LU, QR, and singular-value decompositions; conditioning and stability; the DFT and filters; deep learning; '
    'fully connected and convolutional nets.&rdquo; Prerequisite: (MAS 3114 or MAS 4105) and MAC 2313 (' +
    a(UF_4115, 'UF catalogue') + ').</p>'
    '<p>UF lists it in the Data Science B.S. and tags it Build-AI, UF&rsquo;s attribute for courses in its AI '
    'curriculum. The course record names Gilbert Strang&rsquo;s <em>Linear Algebra and Learning from Data</em> and work '
    'in MATLAB.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From the course record:</p>' + li([
        'Perform linear algebra computations by hand and in MATLAB.',
        'Prove the existence of the standard matrix decompositions (LU, QR, SVD) and use them to analyse data and solve '
        'linear problems.',
        'Write routines that avoid common numerical error, based on conditioning and stability.',
        'Derive and implement the discrete Fourier transform, convolution, filtering and one-step convolutional nets.',
        'Build simple feedforward neural networks with loss functions and stochastic gradient descent.',
    ]) + '<h3>Optional Outcomes</h3>' + li([
        'Use principal component analysis and low-rank approximation.', 'Solve least squares problems at scale.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'LU, QR and singular value decompositions', 'Conditioning and stability', 'The discrete Fourier transform and '
        'filters', 'Deep learning: fully connected and convolutional networks', 'Gradient descent']) +
    '<h3>Optional Topics</h3>' + li(['Principal component analysis', 'Low-rank approximation', 'Randomised linear '
                                     'algebra']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Strang, <em>Linear Algebra and Learning from Data</em> (Wellesley-Cambridge, 2019), named in the course record.',
        a(OCW_18065, 'MIT OpenCourseWare 18.065 Matrix Methods in Data Analysis, Signal Processing, and Machine '
          'Learning') + ': Strang&rsquo;s own course on the same book (free video lectures).',
        'MATLAB (or Python with NumPy).']) +
    '<h2>Career Pathways</h2>' + ul([DATASCI, STATIST, ORA]) +
    '<h2>Where to Learn More</h2>' + ul([
        a(UF_4115, 'UF catalogue entry for MAS 4115') + '.',
        'In Florida: the first linear algebra courses before it, ' + c('MAS3105') + ' and ' + c('MAS2103') + '.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['University of Florida', 'Linear Algebra for Data Science', '3', 'not published']]) +
    '<p>3 credits; 45 contact hours derived (' + H45 + ').</p>' +
    ai('This course builds the mathematics inside machine learning, so AI is its subject. Code assistants will write a '
       'gradient-descent loop or an SVD call; the course asks you to know why it converges or fails, and to test it on a '
       'problem whose answer you already know.'))
write('MAS4115', {'title': 'Linear Algebra for Data Science', 'html_content': html, 'credits': 3, 'contact_hours': 45,
                  'prerequisites': '(MAS 3114 or MAS 4105) and MAC 2313. University of Florida only.', 'version': '1.0',
                  'offering_notes': {
                      'summary': 'One institution, 3 credits; no contact hours published.', 'hours_source': 'derived',
                      'derived_contact_hours': 45, 'derivation': 'Florida convention: 45 hours for a 3-credit lecture.',
                      'offerings': [off('UF', 'University of Florida', 'Linear Algebra for Data Science', 3,
                                        'Prerequisite (MAS 3114 or MAS 4105) and MAC 2313.')]}})

# ================================================================ ETD2340
ROWS_2340 = [
    ('CC', 'Chipola College', 'AutoCAD Level 2', 3, None, 'ETD 1320 (recommended corequisite) or permission.'),
    ('FSWSC', 'Florida SouthWestern State College', 'Advanced Computer Aided Drafting', 3, None, 'ETD 1320.'),
    ('IRSC', 'Indian River State College', 'AutoCAD Level II', 3, None, 'ETD 1320.'),
    ('PHSC', 'Pasco-Hernando State College', 'Computer Aided Drafting II', 3, 45, 'ETD 2320; lab fee.'),
    ('PESC', 'Pensacola State College', 'Computer Drafting', 3, None, 'EGN 1123 or permission (as recorded).'),
    ('TSC', 'Tallahassee State College', 'Advanced CAD', 3, None, 'ETD 1320 or consent of the divisional dean.'),
]
html = (
    '<h2>Course Description</h2>'
    '<p><strong>ETD2340</strong> is the second course in computer-aided drafting, after a first AutoCAD course (' +
    c('ETD1320') + ' or ' + c('ETD2320') + '). Six Florida state colleges carry it, all at 3 credits and all with '
    'AutoCAD. Most push into advanced 2D productivity and <strong>3D modelling and rendering</strong>: Indian River '
    '&ldquo;highlighted 3D drawings and renderings using intermediate-level techniques&rdquo;; Pasco-Hernando &ldquo;blocks, '
    'attributes, customizing of AutoCAD, the generation of 3-D drawings and models&rdquo; (' + a(PH_2340, 'Pasco-Hernando, '
    'ETD 2340') + '); Chipola &ldquo;advanced level technical drawings and &hellip; industrial type 3D models&rdquo; across '
    'mechanical, architectural and civil work (' + a(CC_2340, 'Chipola, ETD2340') + ').</p>'
    '<p>⚠ <strong>Pensacola State is the exception.</strong> Its record describes a second drafting course &ldquo;intended '
    'for the drafting student&rdquo; that covers its first course in greater detail &ldquo;while omitting the 3D/design '
    'aspect&rdquo;. Florida SouthWestern&rsquo;s and Tallahassee State&rsquo;s state records are old (Tallahassee&rsquo;s '
    'names AutoCAD 2004); check their current syllabi.</p>'
    '<p>The same course with the laboratory written into the number is ' + c('ETD2340C') + ' (Palm Beach State, Daytona '
    'State, Eastern Florida).</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>Common to the colleges&rsquo; course records:</p>' + li([
        'Draw efficiently with advanced AutoCAD drawing and editing commands.',
        'Create blocks with dynamic attributes and extract their data to tables.',
        'Set up layouts, viewports and plot styles and print to scale.',
        'Use drawing standards and import and export drawing files and raster images.',
    ]) + '<h3>Optional Outcomes</h3><p>Named by most, not all, colleges:</p>' + li([
        'Build 3D wireframe, surface and solid models and use a user coordinate system (Chipola, Indian River, '
        'Pasco-Hernando, Florida SouthWestern).',
        'Render 3D models with lighting, materials and textures (Chipola, Indian River, Florida SouthWestern).',
        'Customise AutoCAD (Pasco-Hernando).',
        'Create 3D plans for residential and commercial buildings (Florida SouthWestern).']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Advanced drawing and editing', 'Blocks, attributes and data extraction', 'Layouts, viewports and plot styles',
        'Drawing standards', 'File exchange and raster images']) +
    '<h3>Optional Topics</h3>' + li(['3D wireframe, surface and solid modelling', 'Rendering, lighting and materials',
                                     'Customisation', 'Architectural and civil applications']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'AutoCAD (Autodesk, free education licence for students).',
        'Chipola names Omura, <em>Mastering AutoCAD</em> (Wiley); check the current edition.',
        a(ADDA, 'American Design Drafting Association (ADDA)') + ': drafter certification and resources.']) +
    '<h2>Career Pathways</h2>' + ul([MECHDR, ARCHDR,
                                     'CAD technicians in Florida&rsquo;s engineering, construction, aerospace and marine '
                                     'firms.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([[n, t, str(cr), str(h) if h else 'not published'] for (_, n, t, cr, h, _) in ROWS_2340]) +
    '<p>All six carry it at 3 credits. Only Pasco-Hernando publishes hours: 45 class hours. 45 contact hours is used for '
    'the others too (' + H45 + '), though drafting is lab work in practice.</p>'
    '<h3>Prerequisites differ</h3><p>ETD 1320 at most colleges; ETD 2320 at Pasco-Hernando; Pensacola&rsquo;s record '
    'names EGN 1123.</p>'
    '<h3>Transfer</h3><p>ETD 2340 and ETD 2340C are the same subject; the C records a laboratory. An A.S. course; credit '
    'toward a B.A.S. is decided by the receiving college.</p>' +
    ai('AutoCAD now includes AI-assisted features and chatbots can write AutoLISP routines. A drawing is a legal and '
       'technical document: check every dimension and every generated routine before it goes on a sheet.'))
write('ETD2340', {'title': 'Computer Aided Drafting II', 'html_content': html, 'credits': 3, 'contact_hours': 45,
                  'prerequisites': 'A first AutoCAD course: ETD 1320 at most colleges (or permission); ETD 2320 at '
                                   'Pasco-Hernando; Pensacola State’s record names EGN 1123.', 'version': '1.0',
                  'offering_notes': {
                      'summary': 'Six state colleges, all 3 credits; Pasco-Hernando publishes 45 class hours.',
                      'hours_source': 'mixed', 'derived_contact_hours': 45,
                      'derivation': 'Florida convention: 45 hours for a 3-credit lecture, matching Pasco-Hernando.',
                      'offerings': [off(code, n, t, cr, nt, h) for (code, n, t, cr, h, nt) in ROWS_2340]}})
