# -*- coding: utf-8 -*-
"""Batch 265: MAT0018, MAT0028, MAT0022, the developmental mathematics courses (the bare ids).

    python scratchpad/b265_dev.py      (run from Tools/)

Sources (read 2026-12-01):
  SCNS flat file (b265_dump.py / b265_base.py): MAT0018 13 public carriers (9 at 3 cr, 4 at 4); MAT0028 17 (10 at 3,
    7 at 4); MAT0022 15 (SFSC 3, 7 at 4, 6 at 5, NWFSC 6). Statewide titles DEVELOPMENTAL MATHEMATICS I / II / COMBINED.
    SCNS statewide report for MAT still 403, so no statewide description.
  FSCJ catalogue (Coursedog cache and catalog.fscj.edu/courses/1136421, 1136491, 1208801): MAT0018 Basic Mathematics
    4 cr, 60 contact hours; MAT0028 Elementary Algebra 4 cr, 60 h, prereq MAT0018 with C or placement; MAT0022 Essentials
    in Mathematics I and II 5 cr, 75 h; all "does not apply toward the associate degree"; SB 1720 exemption note.
  NWFSC catalogue (catalog.nwfsc.edu/courses/MAT0022, MAT0028): MAT0022 6 cr, prepares for MAC 1105C, STA 2023, MGF 1130,
    no calculators, C required, PERT 50-95; MAT0028 4 college-prep credits, PERT 96-113 or MAT0018 with C.
  Seminole State (seminolestate.edu/catalog/courses/mat0022): 4 cr, combination of Developmental Mathematics I and II.
  Statutes: s. 1008.02(1) definition and four strategies; s. 1008.30(3)(a) exemption. Rule 6A-10.0315 (flrules.org,
    effective 7/8/2025; PERT math 114 in the version before).
  Open: OpenStax Prealgebra 2e and Elementary Algebra 2e prefaces (CC BY-NC-SA 4.0).
"""
import sys

sys.path.insert(0, 'scratchpad')
from b263_common import li, ul, table, a, c, write, off  # noqa: E402

NAMES = {
    'BC': 'Broward College', 'CC': 'Chipola College', 'CFK': 'The College of the Florida Keys',
    'DSC': 'Daytona State College', 'EFSC': 'Eastern Florida State College', 'FAMU': 'Florida A&amp;M University',
    'FGC': 'Florida Gateway College', 'FSCJ': 'Florida State College at Jacksonville',
    'FSWSC': 'Florida SouthWestern State College', 'HC': 'Hillsborough College', 'IRSC': 'Indian River State College',
    'MDC': 'Miami Dade College', 'NFC': 'North Florida College', 'NWFSC': 'Northwest Florida State College',
    'PBSC': 'Palm Beach State College', 'PESC': 'Pensacola State College', 'PHSC': 'Pasco-Hernando State College',
    'PSC': 'Polk State College', 'SCFMS': 'State College of Florida, Manatee-Sarasota', 'SFC': 'Santa Fe College',
    'SFSC': 'South Florida State College', 'SJRSC': 'St. Johns River State College', 'SPC': 'St. Petersburg College',
    'SSCF': 'Seminole State College of Florida', 'TSC': 'Tallahassee State College',
}

S1008_02 = 'http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1008/Sections/1008.02.html'
S1008_30 = 'http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1008/Sections/1008.30.html'
FLRULE = 'https://www.flrules.org/gateway/ruleNo.asp?id=6A-10.0315'
FSCJ18 = 'https://catalog.fscj.edu/courses/1136421'
FSCJ28 = 'https://catalog.fscj.edu/courses/1136491'
FSCJ22 = 'https://catalog.fscj.edu/courses/1208801'
NWF22 = 'https://catalog.nwfsc.edu/courses/MAT0022'
NWF28 = 'https://catalog.nwfsc.edu/courses/MAT0028'
SSC22 = 'https://www.seminolestate.edu/catalog/courses/mat0022'
OSX_PRE = 'https://openstax.org/books/prealgebra-2e/pages/preface'
OSX_EL = 'https://openstax.org/books/elementary-algebra-2e/pages/preface'
OSX_IA = 'https://openstax.org/books/intermediate-algebra-2e/pages/preface'
LAMAR = 'https://tutorial.math.lamar.edu/Classes/Alg/Alg.aspx'

OFF = {
    'MAT0018': [('CFK', 'Developmental Mathematics I', 3), ('EFSC', 'Developmental Mathematics 1', 3),
                ('FAMU', 'Developmental Mathematics I', 3), ('FGC', 'Arithmetic with Algebra', 3),
                ('FSCJ', 'Basic Mathematics', 4), ('FSWSC', 'Mathematics for College Success in Liberal Arts', 4),
                ('HC', 'Developmental Mathematics I', 3), ('IRSC', 'Developmental Math I', 3),
                ('PESC', 'Developmental Mathematics I', 3), ('PSC', 'Developmental Mathematics I', 3),
                ('SCFMS', 'Developmental Mathematics I', 3), ('SFC', 'Developmental Mathematics I', 4),
                ('TSC', 'Foundations of College Mathematics I', 4)],
    'MAT0028': [('CFK', 'Developmental Mathematics II', 3), ('EFSC', 'Developmental Mathematics 2', 3),
                ('FAMU', 'Developmental Mathematics II', 3), ('FGC', 'Elementary Algebra', 3),
                ('FSCJ', 'Elementary Algebra', 4), ('FSWSC', 'Developmental Mathematics II', 3),
                ('HC', 'Beginning Algebra', 3), ('IRSC', 'Developmental Math II', 3),
                ('MDC', 'Developmental Mathematics II', 4), ('NWFSC', 'Developmental Mathematics II', 4),
                ('PESC', 'Developmental Mathematics II', 3), ('PHSC', 'Introductory Algebra', 4),
                ('PSC', 'Developmental Mathematics II', 3), ('SCFMS', 'Developmental Mathematics II', 3),
                ('SFC', 'Developmental Mathematics II', 3), ('SPC', 'Developmental Mathematics II', 4),
                ('TSC', 'Foundations of College Mathematics II', 4)],
    'MAT0022': [('BC', 'Developmental Mathematics', 4), ('CC', 'Developmental Mathematics - Combined', 4),
                ('DSC', 'Integrated Arithmetic and Algebra', 5), ('EFSC', 'Developmental Mathematics Combined', 5),
                ('FSCJ', 'Essentials in Mathematics I and II', 5), ('HC', 'Integrated Arithmetic &amp; Algebra', 5),
                ('NFC', 'Developmental Math Combined', 4), ('NWFSC', 'Developmental Mathematics Combined', 6),
                ('PBSC', 'Developmental Algebra', 4), ('SFC', 'Integrated Arithmetic and Algebra', 4),
                ('SFSC', 'Compressed Developmental Mathematics I', 3), ('SJRSC', 'Developmental Mathematics Combined', 4),
                ('SPC', 'Developmental Mathematics', 5), ('SSCF', 'Developmental Mathematics Combined', 4),
                ('TSC', 'Foundations of College Mathematics I and II, Combined', 5)],
}
FSCJ_HOURS = {'MAT0018': 60, 'MAT0028': 60, 'MAT0022': 75}


def credit_table(cid):
    by = {}
    for code, _t, cr in OFF[cid]:
        by.setdefault(cr, []).append(NAMES[code])
    rows = [['%d (%d institution%s)' % (cr, len(v), '' if len(v) == 1 else 's'), ', '.join(v)]
            for cr, v in sorted(by.items())]
    return table(['Credits', 'Institutions'], rows)


def title_table(cid):
    return table(['Institution', 'Its title', 'Credits'],
                 [[NAMES[code], t, str(cr)] for code, t, cr in OFF[cid]])


def offerings(cid):
    return [off(code, NAMES[code].replace('&amp;', '&'), t.replace('&amp;', '&'), cr, '',
                FSCJ_HOURS[cid] if code == 'FSCJ' else None) for code, t, cr in OFF[cid]]


# ---------------------------------------------------------------- shared blocks
CREDIT_NOTE = (
    '<h3>&#9888; College-preparatory credit, not degree credit</h3>'
    '<p>The 0 in the course number marks a <strong>developmental (college-preparatory)</strong> course. Its credits are '
    'real for registration, tuition and financial-aid enrolment status, but they <strong>do not count toward an A.A., '
    'A.S. or bachelor&rsquo;s degree and do not transfer</strong>. Florida State College at Jacksonville: the course '
    '&ldquo;does not apply toward the associates degree&rdquo;; Northwest Florida State: &ldquo;College preparatory credits may '
    'not be applied toward credits required for a degree.&rdquo; Federal aid generally covers a limited amount of remedial '
    'coursework, so ask the financial aid office before taking more than one developmental course.</p>')

EXEMPT = (
    '<h3>Who has to take it: the exemption</h3>'
    '<p>Since 2014, Florida law (' + a(S1008_30, 's. 1008.30(3)(a), F.S.') + ') says a student who entered ninth grade in '
    'a Florida public school in 2003&ndash;04 or later and earned a standard high school diploma, or who is an active-duty '
    'member of the armed services, is not required to take the placement test and <strong>is not required to enrol in '
    'developmental education</strong> at a Florida College System institution. Such a student may still choose this '
    'course, and many do when their mathematics is rusty. Students who are not exempt are placed by a test score; Rule '
    '6A-10.0315 sets the college-ready scores (it was last amended in July 2025, ' + a(FLRULE, 'flrules.org') +
    '; PERT mathematics 114 in the version before). A student below the score must be told of every developmental option '
    'the college offers and may choose among them.</p>'
    '<p>Florida defines developmental education and the four ways it may be delivered in ' + a(S1008_02, 's. 1008.02(1), '
    'F.S.') + ': modularized instruction targeted at specific gaps, compressed courses that speed progression, '
    'instruction contextualized to a meta-major, and corequisite instruction or tutoring taken alongside a credit course. '
    '<strong>Ask your college which of these it offers</strong>: a corequisite section of a college-level course can '
    'save a whole term.</p>')

AI_DEV = (
    '<h2>AI Integration (Optional)</h2>'
    '<p>Photo-solving apps and AI assistants will work almost any arithmetic or algebra exercise, with steps. That is the '
    'risk in a developmental course: the point is fluency you carry into the next course, and exams here are usually '
    'proctored and often without a calculator (Northwest Florida State bans calculators in MAT 0022). Use the tools as a '
    'tutor: ask why a step works, have them generate extra practice at your level, check your own finished answer. Follow '
    'your instructor&rsquo;s policy on online homework.</p>')

RES = ul([
    'Textbook chosen by the department, usually with an online homework system (Pearson MyLab Math, ALEKS, Hawkes '
    'Learning). Free alternatives: ' + a(OSX_PRE, 'OpenStax <em>Prealgebra 2e</em>') + ' and ' +
    a(OSX_EL, 'OpenStax <em>Elementary Algebra 2e</em>') + ' (both CC BY-NC-SA 4.0).',
    'Whether a calculator is allowed varies; some colleges allow none.',
    'Every college runs a free mathematics tutoring centre or lab, and developmental sections often require lab time.',
])

CAREER = ul([
    'A developmental course is a step, not a credential: it leads to ' + c('MAT1033') + ' Intermediate Algebra or '
    'directly to a college-level course (' + c('MAC1105') + ' College Algebra, ' + c('MGF1130') + ' Mathematical Thinking, '
    + c('STA2023') + ' Statistical Methods), and so to the degree.',
    'The skills it builds (fractions, percent, proportion, linear equations) are used daily in nursing dosage '
    'calculations, the skilled trades, retail and business.',
])


def learn_more(cid, own):
    others = [x for x in ('MAT0018', 'MAT0028', 'MAT0022') if x != cid]
    return ('<h2>Where to Learn More</h2>' + ul([
        'Institutions&rsquo; own pages: ' + own + '.',
        'The law: ' + a(S1008_02, 's. 1008.02, F.S.') + ' (what developmental education is, and its four delivery forms); ' +
        a(S1008_30, 's. 1008.30, F.S.') + ' (placement and the exemption); ' + a(FLRULE, 'Rule 6A-10.0315') +
        ' (college-ready scores).',
        'Related numbers on this site: ' + ', '.join(c(x) for x in others) + '; ' + c(cid + 'C') + ' (an older guide on '
        'the C-suffixed form); ' + c('MAT1033') + ' Intermediate Algebra (the next course).',
        'Free open materials: ' + a(OSX_PRE, 'OpenStax <em>Prealgebra 2e</em>') + '; ' +
        a(OSX_EL, 'OpenStax <em>Elementary Algebra 2e</em>') + '; ' + a(LAMAR, 'Paul&rsquo;s Online Notes: Algebra') + '.',
    ]))


# ---------------------------------------------------------------- MAT0018
three18 = sum(1 for x in OFF['MAT0018'] if x[2] == 3)
mat0018 = (
    '<h2>Course Description</h2>'
    '<p><strong>MAT0018 Developmental Mathematics I</strong> is the first of Florida&rsquo;s two developmental mathematics '
    'courses: arithmetic and pre-algebra for students not yet ready for algebra. It is followed by ' + c('MAT0028') +
    ' Developmental Mathematics II; ' + c('MAT0022') + ' covers both in one term.</p>'
    '<p>Florida State College at Jacksonville&rsquo;s description (' + a(FSCJ18, 'FSCJ MAT 0018 Basic Mathematics') + '): '
    '&ldquo;This course is designed to help students develop the basic skills necessary for success in Elementary Algebra. '
    '&hellip; The major topics in the course are operations with numbers (whole numbers, integers, fractions, decimals and '
    'real numbers) and application topics (ratios and proportions, percents and geometry). An introduction to Algebra will '
    'also be discussed.&rdquo;</p>'
    '<p><strong>Thirteen public institutions carry it</strong>: twelve state colleges and Florida A&amp;M University, '
    '%d at 3 credits and %d at 4 (tables below). Most use the statewide title; a few use their own. Florida SouthWestern '
    'State&rsquo;s title, <em>Mathematics for College Success in Liberal Arts</em>, suggests a version aimed at the '
    'liberal-arts mathematics route; check its syllabus.</p>' % (three18, 13 - three18) +
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Add, subtract, multiply and divide whole numbers, integers, fractions and decimals, with and without a calculator '
        'as the course allows.',
        'Apply the order of operations and absolute value.',
        'Convert among fractions, decimals and percents, and solve percent problems.',
        'Set up and solve ratio and proportion problems.',
        'Find perimeter, area and volume of basic figures.',
        'Evaluate simple algebraic expressions and solve simple linear equations.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Read tables and graphs and compute mean, median and mode.',
        'Work with units of measurement and conversions.',
        'Use exponents, square roots and scientific notation.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li(['Whole numbers and integers', 'Fractions and mixed numbers', 'Decimals',
                                     'Ratio, rate and proportion', 'Percent and its applications', 'Introductory geometry',
                                     'Introduction to variables, expressions and equations']) +
    '<h3>Optional Topics</h3>' + li(['Basic statistics and graph reading', 'Measurement and units',
                                     'Exponents and square roots']) +
    '<h2>Resources &amp; Tools</h2>' + RES +
    '<h2>Career Pathways</h2>' + CAREER +
    learn_more('MAT0018', a(FSCJ18, 'FSCJ MAT 0018')) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' + credit_table('MAT0018') +
    '<p>Titles differ more than credits:</p>' + title_table('MAT0018') +
    '<p>Florida State College at Jacksonville publishes <strong>60 contact hours</strong> for its 4-credit form. No other '
    'carrier was found publishing hours; the guide uses 45 for the 3-credit form by the usual convention.</p>' +
    CREDIT_NOTE + EXEMPT +
    '<h3>What comes next</h3>'
    '<p>A C or better is the usual gate to ' + c('MAT0028') + ' (FSCJ and Northwest Florida State both say so). Some '
    'colleges let a student who does well move straight to the combined course or to Intermediate Algebra; ask.</p>'
    '<h3>Workload</h3>'
    '<p>Expect 4&ndash;6 hours a week outside class, mostly practice. The topics are familiar, so the danger is skipping '
    'the homework; fractions and percent are where most students lose marks.</p>' + AI_DEV)

g18 = {
    'title': 'Developmental Mathematics I',
    'html_content': mat0018, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'Placement by test score for students who are not exempt; students exempt under s. 1008.30, F.S. '
                     '(Florida standard diploma, ninth grade 2003-04 or later, or active duty) may choose it. '
                     'College-preparatory credit: does not count toward a degree. 3 credits at 9 colleges, 4 at 4.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Thirteen public institutions: nine at 3 credits, four at 4. FSCJ publishes 60 contact hours.',
        'hours_source': 'mixed', 'derived_contact_hours': 45,
        'derivation': '45 for the 3-credit form by convention; FSCJ publishes 60 for its 4-credit form.',
        'offerings': offerings('MAT0018'),
    },
}

# ---------------------------------------------------------------- MAT0028
three28 = sum(1 for x in OFF['MAT0028'] if x[2] == 3)
mat0028 = (
    '<h2>Course Description</h2>'
    '<p><strong>MAT0028 Developmental Mathematics II</strong> is elementary algebra, the second of Florida&rsquo;s two '
    'developmental mathematics courses and the last step before ' + c('MAT1033') + ' Intermediate Algebra or a '
    'college-level course.</p>'
    '<p>Northwest Florida State&rsquo;s description (' + a(NWF28, 'NWF State MAT 0028') + '): the course &ldquo;emphasizes '
    'concepts, techniques, and applications of the following topics: operations with real numbers, linear equations and '
    'inequalities in one variable, rational expressions, properties of exponents, polynomials, radical expressions, and '
    'graphs of lines.&rdquo; Florida State College at Jacksonville (' + a(FSCJ28, 'FSCJ MAT 0028 Elementary Algebra') +
    ') adds factoring and introductory applications and says it prepares students &ldquo;for success in MAT 1033, '
    'Intermediate Algebra.&rdquo;</p>'
    '<p><strong>Seventeen public institutions carry it</strong>, sixteen state colleges and Florida A&amp;M University: '
    '%d at 3 credits and %d at 4 (tables below).</p>' % (three28, 17 - three28) +
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Perform operations with real numbers and use their properties.',
        'Solve linear equations and inequalities in one variable, and solve word problems with them.',
        'Graph linear equations; find slope and intercepts.',
        'Apply the rules of exponents; add, subtract and multiply polynomials.',
        'Factor polynomials by common factors, grouping and trinomial methods.',
        'Simplify basic rational expressions and square-root radicals.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Solve systems of two linear equations.',
        'Solve quadratic equations by factoring.',
        'Use scientific notation.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li(['Real numbers and their properties', 'Linear equations and inequalities',
                                     'Applications and problem solving', 'Graphs of lines', 'Exponents and polynomials',
                                     'Factoring', 'Introduction to rational expressions',
                                     'Introduction to radicals (square roots)']) +
    '<h3>Optional Topics</h3>' + li(['Systems of linear equations', 'Quadratic equations by factoring',
                                     'Scientific notation']) +
    '<h2>Resources &amp; Tools</h2>' + RES +
    '<h2>Career Pathways</h2>' + CAREER +
    learn_more('MAT0028', a(NWF28, 'Northwest Florida State MAT 0028') + '; ' + a(FSCJ28, 'FSCJ MAT 0028')) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' + credit_table('MAT0028') +
    '<p>Titles: most use the statewide <em>Developmental Mathematics II</em>; Florida Gateway and FSCJ call it '
    '<em>Elementary Algebra</em>, Hillsborough <em>Beginning Algebra</em>, Pasco-Hernando <em>Introductory Algebra</em>, '
    'Tallahassee State <em>Foundations of College Mathematics II</em>.</p>'
    '<p>FSCJ publishes <strong>60 contact hours</strong> for its 4-credit form; Northwest Florida State lists 4 lecture '
    'hours. The guide uses 45 for the 3-credit form by the usual convention.</p>' +
    CREDIT_NOTE + EXEMPT +
    '<h3>Prerequisite and what comes next</h3>'
    '<p>Students enter with a C or better in ' + c('MAT0018') + ' or a placement score (Northwest Florida State: PERT '
    '96&ndash;113, or 114 and above by choice). A C or better leads to ' + c('MAT1033') + ' Intermediate Algebra. '
    '<strong>A grade of C is required</strong> at the colleges checked.</p>'
    '<h3>Workload</h3>'
    '<p>Expect 5&ndash;8 hours a week outside class. Factoring and rational expressions are where students most often '
    'stall, and they return in every later algebra course.</p>' + AI_DEV)

g28 = {
    'title': 'Developmental Mathematics II',
    'html_content': mat0028, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'MAT 0018 with a C or better, or placement by test score for students who are not exempt (e.g. '
                     'PERT 96-113 at Northwest Florida State); students exempt under s. 1008.30, F.S. may choose it. '
                     'College-preparatory credit: does not count toward a degree. 3 credits at 11 colleges, 4 at 6.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Seventeen public institutions: eleven at 3 credits, six at 4. FSCJ publishes 60 contact hours.',
        'hours_source': 'mixed', 'derived_contact_hours': 45,
        'derivation': '45 for the 3-credit form by convention; FSCJ publishes 60 for its 4-credit form.',
        'offerings': offerings('MAT0028'),
    },
}

# ---------------------------------------------------------------- MAT0022
mat0022 = (
    '<h2>Course Description</h2>'
    '<p><strong>MAT0022 Developmental Mathematics Combined</strong> covers ' + c('MAT0018') + ' (arithmetic and '
    'pre-algebra) and ' + c('MAT0028') + ' (elementary algebra) in a single term. It is the &ldquo;compressed&rdquo; form '
    'Florida law names among its developmental strategies (' + a(S1008_02, 's. 1008.02(1)(b), F.S.') + ').</p>'
    '<p>Florida State College at Jacksonville (' + a(FSCJ22, 'FSCJ MAT 0022') + '): it &ldquo;features accelerated '
    'coverage of topics from two separate courses, MAT0018 Basic Mathematics and MAT0028 Elementary Algebra, and is intended '
    'for students with more advanced experience and skills than would take MAT0018 but those still requiring some review of '
    'arithmetic.&rdquo; Northwest Florida State (' + a(NWF22, 'NWF State MAT 0022') + '): it is &ldquo;designed to satisfy the '
    'requirements of both MAT 0018 and MAT 0028 in one semester, and prepare students for MAC 1105C, STA 2023, and MGF '
    '1130.&rdquo; Seminole State (' + a(SSC22, 'Seminole State MAT0022') + '): &ldquo;a combination of competencies from '
    'Developmental Mathematics I and II.&rdquo;</p>'
    '<p><strong>Fifteen state colleges carry it, at four different credit values</strong> from 3 to 6 (table below). '
    'That range is the biggest practical difference between colleges: the same number can be a 3-credit or a 6-credit '
    'term load.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Compute with whole numbers, integers, fractions, decimals and percents, using order of operations and absolute '
        'value.',
        'Solve ratio, proportion, percent and basic geometry problems.',
        'Simplify and evaluate algebraic expressions; apply the rules of exponents.',
        'Solve linear equations and inequalities in one variable, including word problems.',
        'Add, subtract, multiply and factor polynomials.',
        'Graph linear equations in two variables.',
        'Simplify introductory rational expressions and square-root radicals.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Communicate algebraic reasoning orally and in writing (stated by Northwest Florida State).',
        'Solve systems of linear equations.',
        'Work problems without a calculator (required at Northwest Florida State).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li(['Operations with whole numbers, integers, fractions and decimals',
                                     'Real numbers and their properties', 'Ratio, proportion and percent',
                                     'Introductory geometry', 'Exponents and polynomials, including factoring',
                                     'Linear equations and inequalities', 'Graphing in two variables',
                                     'Introduction to rational expressions and radicals']) +
    '<h3>Optional Topics</h3>' + li(['Systems of linear equations', 'Scientific notation']) +
    '<h2>Resources &amp; Tools</h2>' + RES +
    '<h2>Career Pathways</h2>' + CAREER +
    learn_more('MAT0022', a(FSCJ22, 'FSCJ MAT 0022') + '; ' + a(NWF22, 'Northwest Florida State MAT 0022') + '; ' +
               a(SSC22, 'Seminole State MAT0022')) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes: 3 to 6 credits</h3>' + credit_table('MAT0022') + title_table('MAT0022') +
    '<p>FSCJ publishes <strong>75 contact hours</strong> for its 5-credit form; Northwest Florida State lists 6 lecture '
    'hours a week for 6 credits. The guide uses 60 contact hours for the most common 4-credit form, by the usual '
    'convention. South Florida State&rsquo;s 3-credit <em>Compressed Developmental Mathematics I</em> is the smallest; ask '
    'there whether it covers both halves or only part.</p>' +
    CREDIT_NOTE + EXEMPT +
    '<h3>Who it suits, and what comes next</h3>'
    '<p>The combined course moves twice as fast. It suits a student who knows some algebra but needs review (FSCJ&rsquo;s '
    'words above); a student with large gaps in fractions and percent may do better in ' + c('MAT0018') + ' first. '
    'Northwest Florida State places PERT scores of 50&ndash;95 here and requires a C to pass. Where it leads differs: FSCJ '
    'names ' + c('MAT1033') + ' Intermediate Algebra; Northwest Florida State names ' + c('MAC1105C') + ', ' +
    c('STA2023') + ' and ' + c('MGF1130') + ' directly.</p>'
    '<h3>Workload</h3>'
    '<p>Expect 6&ndash;10 hours a week outside class: two courses&rsquo; content in one term.</p>' + AI_DEV)

g22 = {
    'title': 'Developmental Mathematics Combined',
    'html_content': mat0022, 'credits': 4, 'contact_hours': 60,
    'prerequisites': 'Placement by test score for students who are not exempt (e.g. PERT 50-95 at Northwest Florida '
                     'State); students exempt under s. 1008.30, F.S. may choose it. Covers MAT 0018 and MAT 0028 in one '
                     'term. College-preparatory credit: does not count toward a degree. Credits vary: 3 at South '
                     'Florida State, 4 at seven colleges, 5 at six, 6 at Northwest Florida State.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Fifteen state colleges: SFSC 3 credits, seven at 4, six at 5, NWFSC 6. FSCJ publishes 75 contact '
                   'hours for 5 credits.',
        'hours_source': 'mixed', 'derived_contact_hours': 60,
        'derivation': '60 for the common 4-credit form by convention; FSCJ publishes 75 for 5 credits; NWFSC lists 6 '
                      'lecture hours a week.',
        'offerings': offerings('MAT0022'),
    },
}

write('MAT0018', g18)
write('MAT0028', g28)
write('MAT0022', g22)
