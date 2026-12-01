# -*- coding: utf-8 -*-
"""Batch 263: MAC2281 / MAC2282 / MAC2283 Engineering Calculus I-III (FIU, USF).

    python scratchpad/b263_mac.py      (run from Tools/)

Sources (read 2026-12-01):
  SCNS statewide (sw_MAC.csv): ENGINEERING CALCULUS I/II/III; descriptions, prerequisites, "no credit" clauses;
    MAC2282 and MAC2283 flagged common prerequisites. Flat file: MAC2281 FIU only; MAC2282/2283 FIU and USF, 4 cr.
  FIU catalog.fiu.edu/courses/0368371 (2281), 0368031 (2282), 0368041 (2283), 0316641 (2311);
    case.fiu.edu/mathstat/_assets/ug_mathematics_and_statistics_2023-2024.pdf (MAC2283 prerequisite);
    faculty.fiu.edu/~teboul/mac2282-sum19.html (Thomas 14e), faculty.fiu.edu/~tachimt/MAC2282-SYLLABUS.html (Briggs 3e).
  USF cloud.usf.edu/academic-programs/details/prefix/MAC/code/2281, 2282, 2283, 2311, 2313;
    usf.edu/engineering/student-services/new-students/new-transfer-students.aspx (MAC X281 or X311; MAC X282 or X312);
    usf.edu/arts-sciences/departments/mathematics-statistics/undergraduate/course-offerings.aspx.
  cec.fiu.edu/admissions/undergraduate-calculus-requirements/ (FIU engineering: place into MAC 2311 or higher).
  Outside: MIT OCW 18.01SC, 18.02SC; OpenStax Calculus preface.
"""
import sys

sys.path.insert(0, 'scratchpad')
from b263_common import li, ul, table, a, c, write, off  # noqa: E402

FIU81 = 'https://catalog.fiu.edu/courses/0368371'
FIU82 = 'https://catalog.fiu.edu/courses/0368031'
FIU83 = 'https://catalog.fiu.edu/courses/0368041'
USF = 'https://cloud.usf.edu/academic-programs/details/prefix/MAC/code/%s'
USF_ENG = 'https://www.usf.edu/engineering/student-services/new-students/new-transfer-students.aspx'
USF_OFF = 'https://www.usf.edu/arts-sciences/departments/mathematics-statistics/undergraduate/course-offerings.aspx'
FIU_CEC = 'https://cec.fiu.edu/admissions/undergraduate-calculus-requirements/'
FIU_S19 = 'https://faculty.fiu.edu/~teboul/mac2282-sum19.html'
FIU_S21 = 'https://faculty.fiu.edu/~tachimt/MAC2282-SYLLABUS.html'
OCW1 = 'https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/'
OCW2 = 'https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/'
OSX = 'https://openstax.org/books/calculus-volume-1/pages/preface'

TWO_SEQ = (
    '<h3>&#9888; Two sequences, one requirement</h3>'
    '<p>Florida has two calculus sequences under different numbers: the standard ' + c('MAC2311') + ' / ' +
    c('MAC2312') + ' / ' + c('MAC2313') + ' and the engineering sequence MAC2281 / MAC2282 / MAC2283. Only '
    'FIU and USF teach the engineering numbers. Both schools accept either sequence in each other&rsquo;s '
    'prerequisite chains (Calculus II at both schools takes MAC 2281 <em>or</em> MAC 2311), and USF&rsquo;s '
    'engineering college asks transfer applicants for Calculus I as &ldquo;MAC X281 or MAC X311&rdquo; and '
    'Calculus II as &ldquo;MAC X282 or MAC X312&rdquo; (' + a(USF_ENG, 'USF Engineering, transfer students') +
    '). The statewide record carries &ldquo;no credit&rdquo; clauses so the same material is not counted twice: '
    'you cannot earn credit for both MAC2282 and MAC2312, or both MAC2283 and MAC2313.</p>'
    '<p>&#9888; <strong>Do not switch sequences in mid-stream without asking.</strong> The topics are cut at '
    'different points (below), so moving from one sequence to the other after the first or second course can '
    'leave a gap or a repeat. The statewide record&rsquo;s own transfer line guarantees transfer only &ldquo;to '
    'an institution offering the same course&rdquo;, and only FIU and USF offer these numbers; at any other '
    'university, ask the mathematics or engineering department how it will place you.</p>')

SPLIT = table(['Topic', 'Standard sequence (MAC2311&ndash;2313)', 'Engineering sequence at FIU',
               'Engineering sequence at USF'], [
    ['Limits, derivatives, applications', 'Calculus I', 'MAC2281', 'MAC2281'],
    ['Integrals and techniques of integration', 'Calculus I&ndash;II', 'MAC2282', 'MAC2281&ndash;2282'],
    ['Sequences and series, Taylor series', 'Calculus II', 'MAC2282', 'MAC2282'],
    ['Polar coordinates', 'Calculus II', 'MAC2282', 'MAC2283'],
    ['Vectors, functions of several variables, multiple integrals', 'Calculus III', 'MAC2283', 'MAC2283'],
    ['Line integrals; Green, Stokes and Divergence theorems', 'Calculus III', 'MAC2283',
     'MAC2283 &ldquo;if time permits&rdquo;'],
])

GORDON = (
    '<h3>Gordon Rule and general education</h3>'
    '<p>USF marks MAC2281 as a Gordon Rule computation course, and FIU counts MAC2281 and MAC2282 toward its '
    'core mathematics requirement. A Gordon Rule course counts only with a grade of C or higher; the '
    'prerequisite chain itself also requires a C at each step.</p>')

FOUR = (
    '<h3>Four credits, about 60 hours</h3>'
    '<p>Both schools carry each course at 4 credits. Neither publishes contact hours; the guide uses 60, the '
    'Florida convention for a 4-credit lecture and the figure the site&rsquo;s ' + c('MAC2311') + ' guide uses. '
    'FIU sections have included a weekly lab session with a teaching assistant (' + a(FIU_S21, 'a 2021 FIU '
    'syllabus') + '). Expect 10&ndash;12 hours a week of work outside class.</p>')

RES_COMMON = [
    'Textbooks named in FIU syllabi: Thomas, <em>Calculus: Early Transcendentals</em> (14th ed., Pearson, with '
    'MyLab Math) in ' + a(FIU_S19, 'a 2019 syllabus') + '; Briggs, Cochran, Gillett and Schulz, <em>Calculus: '
    'Early Transcendentals</em> (3rd ed.) in ' + a(FIU_S21, 'a 2021 syllabus') + '. Check the current '
    'section&rsquo;s syllabus.',
    'Online homework (MyLab Math or WebAssign, depending on the section).',
    'A graphing calculator, or Desmos and GeoGebra; computer algebra (MATLAB, Python with SymPy, or Wolfram '
    'Alpha) for checking work where the instructor allows it.',
    a(OSX, 'OpenStax <em>Calculus</em>, Volumes 1&ndash;3') + ' (free; CC BY-NC-SA).',
]

CAREERS = ul([
    'These courses are the mathematics foundation of every engineering degree at FIU and USF: civil, '
    'mechanical, electrical, computer, industrial, chemical, biomedical and environmental engineering.',
    'Engineers (SOC 17-2000 family) and engineering technicians use calculus-based modelling throughout the '
    'later courses: statics, dynamics, circuits, fluids, heat transfer, signals and controls.',
    'Florida employers of FIU and USF engineers include FPL and TECO Energy, the Florida Department of '
    'Transportation and its consultants, aerospace and defence firms (Lockheed Martin, L3Harris, Raytheon), '
    'Jabil in St. Petersburg, and the Tampa and Miami health-technology sectors.',
])

LEARN = lambda extra: ul([  # noqa: E731
    'The institutions&rsquo; own pages: ' + extra,
    'The standard sequence on this site: ' + c('MAC2311', 'MAC2311 Calculus I') + ', ' +
    c('MAC2312', 'MAC2312 Calculus II') + ', ' + c('MAC2313', 'MAC2313 Calculus III') + '.',
    'Free open materials: ' + a(OCW1, 'MIT OpenCourseWare 18.01SC Single Variable Calculus') +
    ' (lectures, recitations, problem sets and exams with solutions) and ' +
    a(OCW2, 'MIT OpenCourseWare 18.02SC Multivariable Calculus') +
    ' (vectors, partial derivatives, Lagrange multipliers, and the Green, Divergence and Stokes theorems); ' +
    a(OSX, 'OpenStax <em>Calculus</em>') + ', three free volumes covering the whole sequence.',
])

AI = (
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI assistants and computer algebra systems can differentiate, integrate and sum series instantly, and an AI '
    'tutor can explain a step a second way. That is exactly why exams are taken without them: the course is '
    'teaching the reasoning, and later engineering courses assume it. Use AI to check an answer or to generate '
    'practice problems, not to produce homework you hand in; AI tools still make sign errors and skip conditions '
    '(convergence, domains, constants of integration). Follow the instructor&rsquo;s policy.</p>')

# ---------------------------------------------------------------- MAC2281
mac2281 = (
    '<h2>Course Description</h2>'
    '<p><strong>MAC2281 Engineering Calculus I</strong> is the first course of the engineering calculus sequence: '
    'limits, derivatives and their applications, taught with engineering examples. The statewide description is '
    '&ldquo;differentiation, limits, differentials, extremes, indefinite integral&rdquo;; FIU&rsquo;s reads '
    '&ldquo;limits, techniques of differentiation, graphs, optimization, applications relevant in engineering '
    'settings&rdquo; (' + a(FIU81, 'FIU catalog') + '), and USF&rsquo;s repeats the statewide wording (' +
    a(USF % '2281', 'USF catalog') + ').</p>'
    '<p>Two Florida universities teach it, both at 4 credits: <strong>Florida International University</strong> '
    '(<em>Calc I for Engineering</em>) and the <strong>University of South Florida</strong> (<em>Engineering '
    'Calculus I</em>). The statewide course file lists only FIU, but USF&rsquo;s catalogue carries the number. '
    'It covers the same ground as ' + c('MAC2311') + ' Calculus I, and the statewide record says there is '
    '&ldquo;no credit for mathematics majors or for students with credit in MAC 2233 or MAC 2243 or MAC '
    '2311&rdquo;. Students at the state colleges take MAC2311 instead.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Evaluate limits graphically, numerically and algebraically, and use them to decide continuity.',
        'Define the derivative as a limit and interpret it as a rate of change and as the slope of a tangent line.',
        'Differentiate polynomial, rational, trigonometric, exponential and logarithmic functions using the '
        'product, quotient and chain rules and implicit differentiation.',
        'Use derivatives to sketch graphs: increasing and decreasing intervals, extrema, concavity and inflection.',
        'Solve optimization and related-rates problems set in engineering contexts.',
        'Use differentials and linear approximation to estimate change and error.',
        'Find antiderivatives (indefinite integrals) of basic functions.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Apply L&rsquo;H&ocirc;pital&rsquo;s rule and Newton&rsquo;s method.',
        'Introduce the definite integral, Riemann sums and the Fundamental Theorem (at FIU these open MAC2282).',
        'Check derivative calculations with a computer algebra system or a numerical method.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Limits and continuity', 'The derivative and differentiation rules',
        'Derivatives of trigonometric, exponential and logarithmic functions', 'Implicit differentiation',
        'Related rates', 'Curve sketching and extreme values', 'Optimization', 'Differentials and linear '
        'approximation', 'Antiderivatives']) +
    '<h3>Optional Topics</h3>' + li([
        'L&rsquo;H&ocirc;pital&rsquo;s rule', 'Newton&rsquo;s method', 'Riemann sums and the definite integral',
        'Inverse trigonometric functions']) +
    '<h2>Resources &amp; Tools</h2>' + ul(RES_COMMON) +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Where to Learn More</h2>' + LEARN(
        a(FIU81, 'FIU MAC 2281') + '; ' + a(USF % '2281', 'USF MAC 2281') + '; ' +
        a(FIU_CEC, 'FIU College of Engineering calculus requirements') + '; ' + a(USF_OFF, 'USF mathematics '
                                                                                         'course offerings') + '.') +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Contact hours'], [
        ['Florida International University', 'Calc I for Engineering', '4', 'not published'],
        ['University of South Florida', 'Engineering Calculus I', '4',
         'not published (not in the statewide course file)'],
    ]) +
    '<p>Both carry it at 4 credits.</p>' + FOUR +
    '<h3>Prerequisites and placement</h3>'
    '<p>FIU: a C or better in MAC 1147 (Precalculus Algebra and Trigonometry), or in both MAC 1140 and MAC 1114, or '
    'an appropriate placement score. USF: MAC 1147 with a C or better, or SAT Math 670, ACT Math 29, CPT 90, or '
    'a USF precalculus-and-trigonometry placement score of 12; USF adds that &ldquo;knowledge of trigonometry&rdquo; '
    'is expected. &#9888; FIU&rsquo;s College of Engineering states its placement requirement in terms of MAC 2311 '
    '(students &ldquo;must place into MAC 2311 (Calculus I) or higher&rdquo;, ' + a(FIU_CEC, 'FIU CEC') +
    '); ask an FIU engineering adviser which Calculus I your plan of study uses.</p>' +
    TWO_SEQ + SPLIT + GORDON +
    '<h3>Dual enrolment</h3>'
    '<p>The statewide record allows dual enrolment and counts it as an elective for high-school credit.</p>' + AI)

write('MAC2281', {
    'title': 'Engineering Calculus I',
    'html_content': mac2281,
    'credits': 4,
    'contact_hours': 60,
    'prerequisites': (
        'FIU: C or better in MAC 1147, or in both MAC 1140 and MAC 1114, or an appropriate placement score. '
        'USF: MAC 1147 (minimum C), or SAT Math 670, ACT Math 29, CPT 90, or USF precalculus-and-trigonometry '
        'placement 12; knowledge of trigonometry expected. No credit for students with credit in MAC 2311 '
        '(statewide record).'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'FIU and USF, both 4 credits. The statewide course file lists only FIU; USF\'s catalogue carries '
                   'MAC 2281 as Engineering Calculus I. Neither publishes contact hours.',
        'hours_source': 'derived', 'derived_contact_hours': 60,
        'derivation': 'Florida convention for a 4-credit lecture (matches the MAC2311 guide).',
        'offerings': [
            off('FIU', 'Florida International University', 'Calc I for Engineering', 4,
                'Counts toward FIU core mathematics (UCC Mathematics Group One).'),
            off('USF', 'University of South Florida', 'Engineering Calculus I', 4,
                'Gordon Rule computation. Not listed for USF in the statewide course file.'),
        ],
    },
})

# ---------------------------------------------------------------- MAC2282
mac2282 = (
    '<h2>Course Description</h2>'
    '<p><strong>MAC2282 Engineering Calculus II</strong> is the second course of the engineering calculus '
    'sequence: integration and its applications, and infinite series. The statewide description is &ldquo;definite '
    'integral, trigonometric functions, log, exponential, series, applications&rdquo;, and USF prints the same (' +
    a(USF % '2282', 'USF catalog') + '). FIU&rsquo;s description is fuller: &ldquo;Fundamental Theorem of calculus, '
    'techniques of integration, volumes, surface area, convergence of series, Taylor series, polar coordinates, '
    'applications relevant in engineering&rdquo; (' + a(FIU82, 'FIU catalog') + ').</p>'
    '<p>Two Florida universities teach it, both at 4 credits: <strong>Florida International University</strong> '
    '(<em>Calculus II for Engineering</em>) and the <strong>University of South Florida</strong> (<em>Engineering '
    'Calculus II</em>). It is the engineering counterpart of ' + c('MAC2312') + ' Calculus II, and the statewide '
    'record says there is &ldquo;no credit for students with credit in MAC 2242 or MAC 2312&rdquo;. The statewide '
    'record also flags MAC2282 as a <strong>common prerequisite</strong>: it can stand where a degree&rsquo;s '
    'state-approved prerequisite list asks for Calculus II.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'State and apply the Fundamental Theorem of Calculus, and evaluate definite integrals.',
        'Integrate by substitution and by parts, and integrate trigonometric, exponential and logarithmic '
        'functions.',
        'Use integrals to find areas, volumes and other quantities in engineering applications.',
        'Determine whether sequences and infinite series converge, using the standard tests.',
        'Represent functions by power series and Taylor and Maclaurin series, and use them to approximate.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Integrate with trigonometric substitution and partial fractions, and evaluate improper integrals (FIU '
        'lists techniques of integration; at USF more of this sits in MAC2283).',
        'Compute surface areas, arc length, work and centres of mass.',
        'Work with polar and parametric curves (FIU; USF places polar coordinates in MAC2283).',
        'Use numerical integration and check results with software.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Riemann sums, the definite integral and the Fundamental Theorem', 'Substitution and integration by parts',
        'Integrals of trigonometric, exponential and logarithmic functions', 'Areas and volumes',
        'Sequences and series; convergence tests', 'Power series; Taylor and Maclaurin series']) +
    '<h3>Optional Topics</h3>' + li([
        'Trigonometric substitution and partial fractions', 'Improper integrals', 'Arc length and surface area',
        'Work, moments and centres of mass', 'Polar coordinates and parametric curves', 'Numerical integration']) +
    '<h2>Resources &amp; Tools</h2>' + ul(RES_COMMON) +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Where to Learn More</h2>' + LEARN(
        a(FIU82, 'FIU MAC 2282') + '; ' + a(USF % '2282', 'USF MAC 2282') + '; ' +
        a(USF_ENG, 'USF Engineering transfer requirements') + '.') +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Contact hours'], [
        ['Florida International University', 'Calculus II for Engineering', '4', 'not published'],
        ['University of South Florida', 'Engineering Calculus II', '4', 'not published'],
    ]) +
    '<p>Both carry it at 4 credits.</p>' + FOUR +
    '<h3>Prerequisites</h3>'
    '<p>FIU: a C or better in Calculus I (MAC 2281 or MAC 2311). USF: MAC 2281 or MAC 2311, minimum grade C. '
    'Either Calculus I opens it at both schools.</p>' +
    TWO_SEQ + SPLIT +
    '<h3>Transfer into engineering</h3>'
    '<p>USF&rsquo;s College of Engineering lists Calculus II as &ldquo;MAC X282 or MAC X312 or equivalent&rdquo; '
    'among its transfer requirements, and sets grade and attempt rules on its prerequisite courses (at least one '
    'at B or better, no more than two attempts, a withdrawal counting as an attempt) (' + a(USF_ENG, 'USF') +
    '). Read the current page before you apply.</p>' + AI)

write('MAC2282', {
    'title': 'Engineering Calculus II',
    'html_content': mac2282,
    'credits': 4,
    'contact_hours': 60,
    'prerequisites': (
        'Calculus I with a C or better: MAC 2281 or MAC 2311 (FIU and USF). No credit for students with credit in '
        'MAC 2242 or MAC 2312 (statewide record).'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'FIU and USF, both 4 credits. Neither publishes contact hours.',
        'hours_source': 'derived', 'derived_contact_hours': 60,
        'derivation': 'Florida convention for a 4-credit lecture (matches the MAC2312 guide).',
        'offerings': [
            off('FIU', 'Florida International University', 'Calculus II for Engineering', 4,
                'Includes polar coordinates; counts toward FIU core mathematics (UCC Mathematics Group Two).'),
            off('USF', 'University of South Florida', 'Engineering Calculus II', 4,
                'No credit with MAC 2242 or MAC 2312.'),
        ],
    },
})

# ---------------------------------------------------------------- MAC2283
mac2283 = (
    '<h2>Course Description</h2>'
    '<p><strong>MAC2283 Engineering Calculus III</strong> is the third course of the engineering calculus '
    'sequence. &#9888; <strong>The statewide description and the two universities describe different '
    'courses.</strong> The statewide record reads &ldquo;techniques of integration, numerical methods, analytic '
    'geometry, polar coordinates, vector algebra, applications&rdquo;, an older division of the material. Both '
    'universities now teach multivariable calculus under the number:</p>' + ul([
        '<strong>FIU</strong> (<em>Calc III for Engineering</em>): &ldquo;vector valued functions, rectangular, '
        'cylindrical, spherical coordinates, differential and integral calculus for functions of several '
        'variables. Green, Divergence, and Stokes Theorems&rdquo; (' + a(FIU83, 'FIU catalog') + ').',
        '<strong>USF</strong> (<em>Engineering Calculus III</em>): vector algebra, vector-valued functions, analytic '
        'geometry in space, polar, cylindrical and spherical coordinates, quadric surfaces, functions of several '
        'variables, partial derivatives, optimization and multiple integrals, with line integrals &ldquo;if time '
        'permits&rdquo; (' + a(USF % '2283', 'USF catalog') + ').',
    ]) +
    '<p>It is the engineering counterpart of ' + c('MAC2313') + ' Calculus III; there is no credit for both, and '
    'USF&rsquo;s MAC 2313 says the same from its side. The statewide record flags MAC2283 as a <strong>common '
    'prerequisite</strong>. Both schools carry it at 4 credits.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Perform vector algebra (dot and cross products) and describe lines, planes and surfaces in space.',
        'Differentiate and integrate vector-valued functions, and describe motion along a curve.',
        'Work in rectangular, cylindrical and spherical coordinates.',
        'Compute partial derivatives, gradients and directional derivatives, and use them in linear '
        'approximation.',
        'Find and classify extrema of functions of several variables, including constrained optimization.',
        'Set up and evaluate double and triple integrals, and apply them to area, volume, mass and centroids.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Evaluate line and surface integrals, and apply Green&rsquo;s, Stokes&rsquo; and the Divergence theorems '
        '(required at FIU; optional at USF).',
        'Use Lagrange multipliers.',
        'Visualise surfaces and vector fields with software.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Vectors in two and three dimensions', 'Lines, planes and quadric surfaces', 'Vector-valued functions',
        'Polar, cylindrical and spherical coordinates', 'Functions of several variables; partial derivatives',
        'Gradient and directional derivatives', 'Extrema of functions of several variables', 'Double and triple '
        'integrals']) +
    '<h3>Optional Topics</h3>' + li([
        'Vector fields and line integrals', 'Surface integrals', 'Green&rsquo;s theorem', 'Stokes&rsquo; '
        'theorem', 'The Divergence theorem', 'Lagrange multipliers', 'Change of variables in multiple integrals']) +
    '<h2>Resources &amp; Tools</h2>' + ul(RES_COMMON + [
        '3D graphing (GeoGebra 3D, CalcPlot3D, or MATLAB/Python plotting) for surfaces and vector fields.']) +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Where to Learn More</h2>' + LEARN(
        a(FIU83, 'FIU MAC 2283') + '; ' + a(USF % '2283', 'USF MAC 2283') + '; ' + a(USF % '2313', 'USF MAC 2313') +
        ' (the standard Calculus III, with its &ldquo;no credit&rdquo; clause).') +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Contact hours'], [
        ['Florida International University', 'Calc III for Engineering', '4', 'not published'],
        ['University of South Florida', 'Engineering Calculus III', '4', 'not published'],
    ]) +
    '<p>Both carry it at 4 credits.</p>' + FOUR +
    '<h3>Prerequisites</h3>'
    '<p>USF: MAC 2282 or MAC 2312, minimum grade C. FIU: a C or better in Calculus II (MAC 2282 or MAC 2312) or '
    'equivalent (FIU&rsquo;s 2023&ndash;24 mathematics catalogue; the live course page shows none).</p>'
    '<h3>&#9888; Vector calculus: check before you move on</h3>'
    '<p>Later engineering courses (electromagnetics, fluid mechanics, heat transfer) use line and surface '
    'integrals and the Green, Stokes and Divergence theorems. FIU&rsquo;s MAC2283 requires them; USF&rsquo;s '
    'makes line integrals optional. A student whose section stopped at multiple integrals should cover the rest '
    'before those courses (MIT OCW 18.02SC, below, is a free way to do it).</p>' +
    TWO_SEQ + SPLIT + AI)

write('MAC2283', {
    'title': 'Engineering Calculus III',
    'html_content': mac2283,
    'credits': 4,
    'contact_hours': 60,
    'prerequisites': (
        'Calculus II with a C or better: MAC 2282 or MAC 2312 (USF; FIU\'s 2023-24 catalogue adds "or '
        'equivalent"). No credit for students with credit in MAC 2313 (statewide record).'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'FIU and USF, both 4 credits. Both teach multivariable calculus under this number; the '
                   'statewide description is an older division of the material. Neither publishes contact hours.',
        'hours_source': 'derived', 'derived_contact_hours': 60,
        'derivation': 'Florida convention for a 4-credit lecture (matches the MAC2313 guide).',
        'offerings': [
            off('FIU', 'Florida International University', 'Calc III for Engineering', 4,
                'Includes Green, Divergence and Stokes theorems.'),
            off('USF', 'University of South Florida', 'Engineering Calculus III', 4,
                'Line integrals if time permits. No credit with MAC 2313.'),
        ],
    },
})
