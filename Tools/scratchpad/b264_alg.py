# -*- coding: utf-8 -*-
"""Batch 264: MAC1105 College Algebra and MAT1033 Intermediate Algebra (the bare ids; see REVIEW_QUEUE 106).

    python scratchpad/b264_alg.py      (run from Tools/)

Sources (read 2026-12-01):
  SCNS statewide (sw_MAC.csv) MAC X105 College Algebra (GE CORE): description and five student learning outcomes.
  Flat file: MAC1105 37 public carriers, all 3 cr (UF "Basic College Algebra"); MAT1033 31 public carriers, 21 at 3 cr and
    10 at 4 cr (CFK, DSC, FGC, FSCJ, FSWSC, HC, NWFSC, PHSC, SCFMS, SSCF).
  Rules (law.cornell.edu): 6A-14.0303 (math core options; 2024-25 list MAC X105, MAC X311, MGF X130, STA X023);
    6A-10.030 (six hours at the level of college algebra or higher, C or better); 6A-10.0315 (exemptions; one
    college-ready mathematics cut score set, e.g. PERT 114, ACT 19; amended again 7/8/2025).
  Catalogues: FSCJ (cache) MAC1105 45 contact hours; MAT1033 4 cr, 4 lecture hours, A.A. elective. FAU (cache) MAC1105
    prereq and "College-Level Computation Skills". Gulf Coast gulfcoast.edu/catalog/current/courses/mat|mac (3 lecture hours;
    MAT1033 elective credit only). Seminole State seminolestate.edu/catalog/courses/mat1033, mac1105. UNF course cache
    (MAT1033 not gen ed; MAC1105/MAC1105C credit for one only; MAC1105 meets the Gordon Rule). Palm Beach State MAT1033C
    (4 cr, 50 minutes guided practice). NWF State MAT1033A. Pasco-Hernando and Daytona State MAT1033 (4 cr).
  Outside: OpenStax College Algebra 2e and Intermediate Algebra 2e prefaces (CC BY-NC-SA 4.0); Paul's Online Notes Algebra;
    Grayson College MATH 1314; CUNY York College MATH 102.
"""
import sys

sys.path.insert(0, 'scratchpad')
from b263_common import li, ul, table, a, c, write, off  # noqa: E402

R_CORE = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-14-0303'
R_COMP = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-10-030'
R_PLACE = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-10-0315'
FLRULE = 'https://www.flrules.org/gateway/ruleNo.asp?id=6A-10.0315'
SSC_MAC = 'https://www.seminolestate.edu/catalog/courses/mac1105'
SSC_MAT = 'https://www.seminolestate.edu/catalog/courses/mat1033'
GC_MAC = 'https://www.gulfcoast.edu/catalog/current/courses/mac/index.html'
GC_MAT = 'https://www.gulfcoast.edu/catalog/current/courses/mat/index.html'
FSCJ_MAT = 'https://catalog.fscj.edu/courses/1136581'
PBSC_MAT = 'https://palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/mat-mathematics/1000/mat1033c'
NWF_MAT = 'https://catalog.nwfsc.edu/courses/MAT1033A'
OSX_CA = 'https://openstax.org/books/college-algebra-2e/pages/preface'
OSX_IA = 'https://openstax.org/books/intermediate-algebra-2e/pages/preface'
LAMAR = 'https://tutorial.math.lamar.edu/Classes/Alg/Alg.aspx'
GRAYSON = 'https://catalog.grayson.edu/2026-2027/courses/math/math-1314.php'
YORK = 'https://york-undergraduate.catalog.cuny.edu/courses/1074611'

NAMES = {
    'BC': 'Broward College', 'CC': 'Chipola College', 'CF': 'College of Central Florida',
    'CFK': 'The College of the Florida Keys', 'DSC': 'Daytona State College', 'EFSC': 'Eastern Florida State College',
    'FAMU': 'Florida A&amp;M University', 'FAU': 'Florida Atlantic University', 'FGC': 'Florida Gateway College',
    'FGCU': 'Florida Gulf Coast University', 'FIU': 'Florida International University',
    'FSCJ': 'Florida State College at Jacksonville', 'FSU': 'Florida State University',
    'FSWSC': 'Florida SouthWestern State College', 'GCSC': 'Gulf Coast State College', 'HC': 'Hillsborough College',
    'IRSC': 'Indian River State College', 'LSSC': 'Lake-Sumter State College', 'MDC': 'Miami Dade College',
    'NFC': 'North Florida College', 'NWFSC': 'Northwest Florida State College', 'PBSC': 'Palm Beach State College',
    'PESC': 'Pensacola State College', 'PHSC': 'Pasco-Hernando State College', 'PSC': 'Polk State College',
    'SCFMS': 'State College of Florida, Manatee-Sarasota', 'SFC': 'Santa Fe College',
    'SFSC': 'South Florida State College', 'SJRSC': 'St. Johns River State College', 'SPC': 'St. Petersburg College',
    'SSCF': 'Seminole State College of Florida', 'TSC': 'Tallahassee State College', 'UF': 'University of Florida',
    'UNF': 'University of North Florida', 'USF': 'University of South Florida', 'UWF': 'University of West Florida',
    'VC': 'Valencia College',
}
MAC_CARRIERS = ('BC CC CF CFK DSC EFSC FAMU FAU FGC FGCU FIU FSCJ FSU FSWSC GCSC HC IRSC LSSC MDC NFC NWFSC PBSC PESC '
                'PHSC PSC SCFMS SFC SFSC SJRSC SPC SSCF TSC UF UNF USF UWF VC').split()
MAT_CARRIERS = ('CC CF CFK DSC EFSC FAMU FAU FGC FGCU FIU FSCJ FSWSC GCSC HC IRSC LSSC MDC NFC NWFSC PESC PHSC PSC SCFMS '
                'SFC SFSC SJRSC SPC SSCF TSC UNF USF').split()
MAT_FOUR = set('CFK DSC FGC FSCJ FSWSC HC NWFSC PHSC SCFMS SSCF'.split())


def names(codes):
    return ', '.join(NAMES[x] for x in codes)


AI_MATH = (
    '<h2>AI Integration (Optional)</h2>'
    '<p>Photo-solving apps and AI assistants will solve almost any algebra exercise and show steps, and the steps are '
    'not always right: they drop a solution when dividing by a variable, keep an extraneous root, or ignore a domain '
    'restriction. Used well, they are a patient tutor: ask why a step works, have it generate practice problems, check '
    'your own answer. Used to do the homework, they leave you unable to pass proctored exams, which carry most of the '
    'grade. Follow your instructor&rsquo;s policy on online homework.</p>')

# ---------------------------------------------------------------- MAC1105
mac1105 = (
    '<h2>Course Description</h2>'
    '<p><strong>MAC1105 College Algebra</strong> is the most widely carried mathematics course in Florida&rsquo;s public '
    'colleges and universities and one of the state&rsquo;s <strong>General Education core</strong> mathematics courses. '
    'Its statewide description, which every carrier now prints: &ldquo;In this course, students will develop problem solving '
    'skills, critical thinking, computational proficiency, and contextual fluency through the study of equations, '
    'functions, and their graphs. Emphasis will be placed on quadratic, exponential, and logarithmic functions. Topics will '
    'include solving equations and inequalities, definition and properties of a function, domain and range, '
    'transformations of graphs, operations on functions, composite and inverse functions, basic polynomial and rational '
    'functions, exponential and logarithmic functions, and applications.&rdquo;</p>'
    '<p><strong>Thirty-seven public institutions carry it, every one at 3 credits:</strong> ' + names(MAC_CARRIERS) +
    '. The University of Florida titles it <em>Basic College Algebra</em>; everyone else, <em>College Algebra</em>.</p>'
    '<p>It is a gateway: the usual prerequisite for trigonometry (' + c('MAC1114') + '), precalculus (' + c('MAC1140') +
    ', ' + c('MAC1147') + '), business calculus (' + c('MAC2233') + ') and, through them, Calculus I (' + c('MAC2311') +
    ').</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>The statewide student learning outcomes, the same at every institution:</p>' + li([
        'Solve an equation or an inequality using an appropriate technique.',
        'Define and describe functions, their properties, and graphs.',
        'Manipulate functions to simplify expressions and find new functions.',
        'Use transformations to write an equation for a function and to graph a function.',
        'Model and solve real-world problems using functions.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>Commonly added by individual institutions or textbooks (not part of the statewide list):</p>' + li([
        'Solve systems of linear equations in two or three variables, including with matrices.',
        'Work with complex numbers and complex zeros of polynomials.',
        'Fit linear, quadratic or exponential models to data with technology.',
        'Work with sequences and series or conic sections.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>'
    '<p>The topics the statewide description names:</p>' + li([
        'Solving equations and inequalities (linear, quadratic, rational, radical, absolute value)',
        'Definition and properties of a function; domain and range',
        'Transformations of graphs', 'Operations on functions; composite and inverse functions',
        'Quadratic functions', 'Basic polynomial and rational functions',
        'Exponential and logarithmic functions, and exponential and logarithmic equations',
        'Applications and modelling']) +
    '<h3>Optional Topics</h3>' + li(['Systems of equations and matrices', 'Complex numbers',
                                     'Regression with a graphing calculator or Desmos', 'Sequences and series',
                                     'Conic sections']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Textbook chosen by the department; common choices include Blitzer, Sullivan and Stewart&ndash;Redlin&ndash;Watson, '
        'and the free ' + a(OSX_CA, 'OpenStax <em>College Algebra 2e</em>') + ' (CC BY-NC-SA 4.0).',
        'An online homework system (Pearson MyLab Math, ALEKS, WebAssign or a publisher equivalent) is required in most '
        'sections.',
        'A graphing or scientific calculator as the syllabus specifies; Desmos is free and widely used.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'College Algebra is a requirement rather than a career: it opens the A.A. transfer degree and the mathematics '
        'that business, health science, engineering technology, education and STEM majors build on.',
        'Algebraic modelling (rates, growth and decay, break-even, dosage and concentration) is used daily in nursing and '
        'allied health, finance and accounting, construction and the skilled trades.',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'Institutions&rsquo; own pages: ' + a(SSC_MAC, 'Seminole State MAC 1105') + '; ' + a(GC_MAC, 'Gulf Coast State '
        'MAC courses') + '.',
        'The state rules: ' + a(R_CORE, 'Rule 6A-14.0303, General Education Core Course Options') + '; ' +
        a(R_COMP, 'Rule 6A-10.030, college-level communication and computation skills') + '; ' +
        a(R_PLACE, 'Rule 6A-10.0315, college readiness and placement') + '.',
        'Related numbers on this site: ' + c('MAT1033') + ' Intermediate Algebra (the course before), ' + c('MAC1105C') +
        ' (College Algebra with a recitation or support hour at some institutions), ' + c('MGF1130') + ' and ' +
        c('STA2023') + ' (the other core mathematics options).',
        'A similar course outside Florida (not an equivalent for transfer): ' + a(GRAYSON, 'Grayson College (Texas) MATH '
        '1314 College Algebra') + '.',
        'Free open materials: ' + a(OSX_CA, 'OpenStax <em>College Algebra 2e</em>') + '; ' +
        a(LAMAR, 'Paul&rsquo;s Online Notes: Algebra') + ' (worked notes on equations, functions, polynomials, exponentials '
        'and logarithms).',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>'
    '<p>All 37 public carriers list MAC1105 at <strong>3 credits</strong>. Florida State College at Jacksonville publishes '
    '<strong>45 contact hours</strong>, and Gulf Coast State lists 3 lecture hours a week; the guide uses 45.</p>'
    '<h3>General education and the computation requirement</h3>'
    '<p>Rule 6A-14.0303 lists College Algebra (MAC X105) among the general education core mathematics options. For '
    'students entering in 2024&ndash;25 or later the core options are MAC X105 College Algebra, MAC X311 Calculus I, MGF X130 '
    'Mathematical Thinking and STA X023 Statistical Methods (' + a(R_CORE, 'Rule 6A-14.0303') + '). Rule 6A-10.030 '
    'separately requires six semester hours of mathematics &ldquo;at the level of college algebra or higher&rdquo;, with a '
    'grade of C or higher counting as success, before the A.A. or entry to the upper division (' + a(R_COMP, 'Rule 6A-10.030') +
    '). Several catalogues still call this the Gordon Rule. <strong>Earn a C or better.</strong></p>'
    '<h3>Prerequisite and placement</h3>'
    '<p>Institutions admit students to MAC1105 with a C or better in ' + c('MAT1033') + ' Intermediate Algebra or a '
    'qualifying placement score (Seminole State, Gulf Coast, UNF and FAU all say so; FAU also accepts MGF 1130 or 1131). '
    'Rule 6A-10.0315 sets one statewide college-readiness score in mathematics (for example PERT 114 or ACT 19) and '
    'exempts students who entered ninth grade in a Florida public school in 2003&ndash;04 or later and earned a standard '
    'diploma, and active-duty service members; <strong>which course a ready student starts in is each college&rsquo;s '
    'decision</strong>, and some set a higher score for MAC1105 (Northwest Florida State asks for PERT 123). The rule was '
    'amended again in July 2025 (' + a(FLRULE, 'flrules.org') + '), so check the current scores with your college.</p>'
    '<h3>MAC1105 and MAC1105C</h3>'
    '<p>Some institutions also run ' + c('MAC1105C') + ', College Algebra with a recitation or support hour. It is the same '
    'course for general education; UNF, for example, allows credit for only one of the two. The site&rsquo;s older guide on '
    'MAC1105C describes the same subject.</p>'
    '<h3>Choosing the right core course</h3>'
    '<p>College Algebra is the right first course for anyone headed toward calculus, business calculus or most science. '
    'Students in majors that require neither may be better served by Mathematical Thinking or Statistical Methods; check '
    'the mathematics your intended degree requires before registering.</p>'
    '<h3>Workload</h3>'
    '<p>Expect 6&ndash;9 hours a week outside class, much of it on online homework, and proctored exams that carry most of '
    'the grade.</p>' + AI_MATH)

g1105 = {
    'title': 'College Algebra',
    'html_content': mac1105, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'MAT 1033 Intermediate Algebra with a C or better, or a qualifying placement score (each college sets '
                     'its own; some accept MGF 1130/1131). Students exempt under Rule 6A-10.0315 may be placed by the '
                     'college. A grade of C or better is needed for the computation requirement.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Thirty-seven public institutions, all at 3 credits. FSCJ publishes 45 contact hours.',
        'hours_source': 'published', 'derived_contact_hours': 45,
        'derivation': 'FSCJ publishes 45 contact hours; Gulf Coast lists 3 lecture hours a week.',
        'offerings': [off(x, NAMES[x].replace('&amp;', '&'), 'Basic College Algebra' if x == 'UF' else 'College Algebra', 3,
                          '', 45 if x == 'FSCJ' else None) for x in MAC_CARRIERS],
    },
}

# ---------------------------------------------------------------- MAT1033
three = [x for x in MAT_CARRIERS if x not in MAT_FOUR]
four = [x for x in MAT_CARRIERS if x in MAT_FOUR]
mat1033 = (
    '<h2>Course Description</h2>'
    '<p><strong>MAT1033 Intermediate Algebra</strong> is the algebra course that comes before College Algebra. It carries '
    'college credit, but <strong>elective credit only</strong>: it does not satisfy the general education mathematics '
    'requirement or the computation requirement anywhere in Florida&rsquo;s public system. FIU&rsquo;s one-line description '
    'states its purpose: it &ldquo;serves as preparation for entry level mathematics courses.&rdquo;</p>'
    '<p>Florida State College at Jacksonville lists the usual content: &ldquo;sets, linear equations and inequalities with '
    'applications, polynomials and factoring, rational expressions and equations with applications, exponents, roots and '
    'radicals, quadratic equations with applications, relations and functions, graphs and systems of linear equations and '
    'inequalities&rdquo; (' + a(FSCJ_MAT, 'FSCJ MAT 1033') + '). FAU&rsquo;s list adds scientific notation.</p>'
    '<p><strong>Thirty-one public institutions carry it</strong>, at two credit values (table below): 21 at 3 credits and 10 '
    'at 4.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Solve linear equations and inequalities, including compound and absolute-value inequalities, and write solutions '
        'in interval notation.',
        'Simplify expressions with integer and rational exponents and with radicals, and use scientific notation.',
        'Add, subtract, multiply, divide and factor polynomials.',
        'Simplify and combine rational expressions, and solve rational equations, checking for extraneous solutions.',
        'Solve quadratic equations by factoring, the square-root property, completing the square and the quadratic formula.',
        'Graph linear equations and inequalities, find slopes and write equations of lines.',
        'Solve systems of linear equations in two variables.',
        'Translate word problems into equations and interpret the answer.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Use function notation, and find the domain of simple functions.',
        'Solve radical equations and equations quadratic in form.',
        'Solve systems in three variables; work with variation.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Real numbers and sets', 'Linear equations and inequalities with applications', 'Exponents and scientific notation',
        'Polynomials and factoring', 'Rational expressions and equations', 'Roots, radicals and rational exponents',
        'Quadratic equations with applications', 'Graphs of linear equations and inequalities',
        'Systems of linear equations']) +
    '<h3>Optional Topics</h3>' + li(['Relations and functions', 'Variation', 'Three-variable systems',
                                     'Introduction to quadratic and other functions']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Textbook chosen by the department; many use a publisher text with an online homework system (MyLab Math, ALEKS, '
        'Hawkes). The free ' + a(OSX_IA, 'OpenStax <em>Intermediate Algebra 2e</em>') + ' (CC BY-NC-SA 4.0) covers the course.',
        'A scientific calculator; some sections allow a graphing calculator or Desmos.',
        'Every college runs a free mathematics tutoring centre. Use it early.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'MAT1033 is a step toward the mathematics a degree requires, most often ' + c('MAC1105') + ' College Algebra or '
        + c('MGF1130') + ' Mathematical Thinking.',
        'Some A.S. degrees and workforce certificates accept it as their mathematics; check the programme sheet.',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'Institutions&rsquo; own pages: ' + a(SSC_MAT, 'Seminole State MAT 1033') + '; ' + a(GC_MAT, 'Gulf Coast State MAT '
        'courses') + '; ' + a(FSCJ_MAT, 'FSCJ MAT 1033') + '; ' + a(PBSC_MAT, 'Palm Beach State MAT 1033C') + '; ' +
        a(NWF_MAT, 'Northwest Florida State MAT 1033A') + '.',
        'The state rules: ' + a(R_COMP, 'Rule 6A-10.030') + ' (the computation requirement starts at college algebra); ' +
        a(R_PLACE, 'Rule 6A-10.0315') + ' (placement and exemptions).',
        'Related numbers on this site: ' + c('MAC1105') + ' College Algebra (the next course), ' + c('MAT1033C') +
        ' (the same course with built-in practice at some colleges), the developmental courses ' + c('MAT0018') + ', ' +
        c('MAT0028') + ' and ' + c('MAT0022') + '.',
        'A similar course outside Florida (not an equivalent for transfer): ' + a(YORK, 'CUNY York College MATH 102') +
        ', which likewise &ldquo;may not be used to meet General Education Requirements.&rdquo;',
        'Free open materials: ' + a(OSX_IA, 'OpenStax <em>Intermediate Algebra 2e</em>') + '; ' +
        a(LAMAR, 'Paul&rsquo;s Online Notes: Algebra') + '.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes: 3 or 4 credits</h3>' + table(['Credits', 'Institutions'], [
        ['3 (21 institutions)', names(three)],
        ['4 (10 institutions)', names(four)],
    ]) +
    '<p>No catalogue states why some colleges add the fourth credit. What they publish suggests extra class time for '
    'practice: FSCJ lists 4 lecture hours (60 contact hours); Palm Beach State&rsquo;s MAT 1033C includes &ldquo;at least 50 '
    'minutes of in-class guided practice each week&rdquo;; Daytona State charges a lab fee. Gulf Coast State lists 3 lecture '
    'hours. The guide uses 45 contact hours for the 3-credit form; the 4-credit form is about 60. The extra credit is '
    'still elective credit, and Florida&rsquo;s excess-hours rules count it.</p>'
    '<h3>&#9888; Elective credit only</h3>'
    '<p>Gulf Coast State: &ldquo;Intermediate Algebra receives college credit, but only elective credit, and cannot be used to '
    'satisfy the math requirements for the Associate in Arts degree.&rdquo; UNF: it &ldquo;cannot be used towards satisfying '
    'the General Education requirement in mathematics&rdquo; and cannot substitute for College Algebra. Northwest Florida '
    'State: it &ldquo;does not meet College-Level Communications and Computation Skills requirements.&rdquo; That follows from '
    'Rule 6A-10.030, which counts only mathematics &ldquo;at the level of college algebra or higher.&rdquo;</p>'
    '<h3>Prerequisite, placement and the exemption</h3>'
    '<p>Colleges admit students with a C or better in a developmental algebra course (' + c('MAT0022') + ', ' + c('MAT0028') +
    ' or MAT 0057, depending on the college) or a placement score. Under Rule 6A-10.0315, students who entered ninth grade '
    'in a Florida public school in 2003&ndash;04 or later and earned a standard diploma, and active-duty service members, '
    'are exempt from placement testing and developmental courses, and may enrol in MAT1033 directly. A student who meets '
    'the college-ready score may be able to skip MAT1033 and start in a core course; ask, because the elective credits '
    'cost time and money.</p>'
    '<h3>What comes next</h3>'
    '<p>A C or better in MAT1033 is the usual prerequisite for ' + c('MAC1105') + ' College Algebra (Seminole State, Gulf '
    'Coast, UNF) and, at UNF, for ' + c('MGF1130') + ' Mathematical Thinking. Pasco-Hernando warns that it does not by '
    'itself admit a student to Statistical Methods (' + c('STA2023') + ') without that course&rsquo;s own prerequisites.</p>'
    '<h3>Workload</h3>'
    '<p>Expect 6&ndash;9 hours a week outside class. The skills here (factoring, rational expressions, exponents, the '
    'quadratic formula) are used in every later mathematics and science course, so aim for mastery, not a bare pass.</p>' +
    AI_MATH)

g1033 = {
    'title': 'Intermediate Algebra',
    'html_content': mat1033, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'A C or better in a developmental algebra course (MAT 0022, MAT 0028 or MAT 0057, by college) or a '
                     'placement score; students exempt under Rule 6A-10.0315 may enrol directly. Elective credit only: it '
                     'does not meet general education or computation requirements. 3 credits at 21 colleges, 4 at 10.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Thirty-one public institutions: 21 at 3 credits, 10 at 4. FSCJ publishes 4 lecture hours (60 contact '
                   'hours) for its 4-credit form.',
        'hours_source': 'mixed', 'derived_contact_hours': 45,
        'derivation': '45 for the 3-credit form by convention (Gulf Coast lists 3 lecture hours); FSCJ publishes 60 for 4.',
        'offerings': [off(x, NAMES[x].replace('&amp;', '&'), 'Intermediate Algebra', 4 if x in MAT_FOUR else 3, '',
                          60 if x == 'FSCJ' else None) for x in MAT_CARRIERS],
    },
}

write('MAC1105', g1105)
write('MAT1033', g1033)
