# -*- coding: utf-8 -*-
"""Batch 268: ESI4221C Industrial Quality Control (UF, UNF) and ESI4234 Quality Control and Reliability Engineering
(FAMU-FSU College of Engineering, UCF). Both requested during the run.

    python scratchpad/b268_build2.py      (run from Tools/)

Sources read 2026-12-02:
  catalog.ufl.edu/UGRD/courses/industrial_and_systems_engineering/  (ESI 4221C, ESI 3215C, EIN 4912/4913 corequisite)
  webappsapi.unf.edu catalogue API, cached scratchpad/unf_courses_2026-2027.json (b250_unf.py): ESI 4221C, EMA 4502
  www.unf.edu/catalog/programs/ug/ccec/CCEC-BSCADM.html  (Advanced Manufacturing Engineering B.S., 2026-27)
  ucf.kuali.co 2026-2027 undergraduate catalogue (b267_ucf.py): ESI 4234 Quality Engineering, ESI 4221
  FSU Coursedog cache scratchpad/fsu_courses.json (coursedog.py find fsu ESI4234): description, contact hours 3,
      published outcomes (customFields.ttXjp), CIP 14.3501
  eng.famu.fsu.edu/ime/undergraduate/courses  (ESI 4234, prerequisite EGN 3443; ESI 4523 requires ESI 4234)
  SCNS flat file (b267_look.py): ESI4221C UF + UNF (3 cr); ESI4234 FAMU, FSU (3 cr) and UCF (3 cr, "Quality Engineering");
      statewide titles QUALITY CONTROL (ESI4221/4221C) and QUALITY CONTROL AND RELIABILITY ENGINEERING (ESI4234)
  Outside links fetched and read (b267_grep.py): NIST/SEMATECH e-Handbook chapters 6 (pmc) and 8 (apr), ASQ CQE, ASQ CRE.
"""
import sys

sys.path.insert(0, 'scratchpad')
from b262_common import li, ul, table, a, c, write, off  # noqa: E402

UF = 'https://catalog.ufl.edu/UGRD/courses/industrial_and_systems_engineering/'
UNF_AME = 'https://www.unf.edu/catalog/programs/ug/ccec/CCEC-BSCADM.html'
UNF_CAT = 'https://www.unf.edu/catalog/courses/?level=ug'
IME = 'https://eng.famu.fsu.edu/ime/undergraduate/courses'
NIST_PMC = 'https://www.itl.nist.gov/div898/handbook/pmc/pmc.htm'
NIST_APR = 'https://www.itl.nist.gov/div898/handbook/apr/apr.htm'
CQE = 'https://www.asq.org/cert/quality-engineer'
CRE = 'https://www.asq.org/cert/reliability-engineer'

CAREERS = ul([
    'Industrial engineers (SOC 17-2112) and quality engineers in manufacturing, aerospace, medical devices and '
    'electronics, where control charts, capability studies and sampling plans are daily work.',
    'Reliability engineers and manufacturing engineers who design tests, analyse failure data and set maintenance '
    'policy.',
    'Florida has a large aerospace, defence and medical-device manufacturing base (Space Coast, Central Florida, the '
    'Tampa Bay and Jacksonville areas); check current openings for the specific titles.',
])

RES = ul([
    'A statistical quality control text such as Montgomery, <em>Introduction to Statistical Quality Control</em> '
    '(Wiley), is the usual choice; reliability may come from a separate text or the instructor&rsquo;s notes.',
    'NIST/SEMATECH <em>e-Handbook of Statistical Methods</em>, free: ' + a(NIST_PMC, 'chapter 6, Process or Product '
    'Monitoring and Control') + ' and ' + a(NIST_APR, 'chapter 8, Assessing Product Reliability') + '.',
    'Statistical software: Minitab, JMP, R or Python (statsmodels, SciPy), or a spreadsheet for small examples.',
])

CERTS = ('<p>ASQ&rsquo;s ' + a(CQE, 'Certified Quality Engineer (CQE)') + ' and ' + a(CRE, 'Certified Reliability '
         'Engineer (CRE)') + ' bodies of knowledge cover this material. Both require work experience as well as the '
         'exam; a degree shortens the requirement. The course is a foundation, not exam preparation on its own.</p>')

AI = ('<h2>AI Integration (Optional)</h2>'
      '<p>AI assistants can write R or Python for control charts, capability indices and reliability fits, and explain '
      'output. They are unreliable on the choices this course grades: which chart fits the data, estimating limits from '
      'the in-control phase rather than all the data, the right constants for subgroup size, and whether a capability '
      'index means anything for a process that is not in control. Check results by hand or in a second tool; follow '
      'your instructor&rsquo;s policy.</p>')

# ---------------------------------------------------------------------------------------------------- ESI4221C
q = (
    '<h2>Course Description</h2>'
    '<p><strong>ESI4221C</strong> is the industrial quality control course, with a laboratory, at two Florida public '
    'universities: the <strong>University of Florida</strong> (<em>Industrial Quality Control</em>) and the '
    '<strong>University of North Florida</strong> (<em>Quality Assurance and Quality Control</em>). Both carry it at '
    '3 credits. The statewide title is <em>Quality Control</em>; the same subject without the lab suffix is ' +
    c('ESI4221') + ' at Florida Polytechnic, UCF and USF, which has its own guide.</p>'
    '<p>UF (' + a(UF, 'catalogue') + '): &ldquo;Factors affecting variation in product quality; use of control charts '
    'to evaluate and control manufacturing processes. Techniques for acceptance and reliability testing. Laboratory '
    'exercises illustrate the operation and control of manufacturing processes and hazard function. Typical failure '
    'distributions, redundant systems, models of repair and maintenance.&rdquo;</p>'
    '<p>UNF (2026&ndash;2027 catalogue): &ldquo;This course introduces the concepts of quality assurance and quality '
    'control in manufacturing processes with observable output variation. The course topics include an introduction '
    'to design of experiment (DOE), a survey of factors affecting variation in product quality, the use of control '
    'charts to evaluate and control manufacturing processes, and a survey of techniques for acceptance and reliability '
    'testing. Physical exercises and simulation are used to illustrate the monitoring and control of manufacturing '
    'processes through the identification and measurement of output variation, analysis of failure distributions, and '
    'implementation of engineering controls.&rdquo;</p>'
    '<p>The two agree on the core (variation, control charts, acceptance sampling, reliability testing, a hands-on '
    'element). UF adds repair and maintenance models and redundant systems; UNF adds an introduction to design of '
    'experiments.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    + li([
        'Identify the factors that cause variation in product quality, and distinguish common-cause from '
        'special-cause variation.',
        'Construct and interpret control charts for variables and attributes data to evaluate and control a '
        'manufacturing process.',
        'Design and evaluate acceptance sampling plans and state the risks they carry for producer and consumer.',
        'Analyse failure data with typical failure distributions and the hazard function, and plan reliability tests.',
        'Measure process variation in laboratory or simulated exercises and interpret the results.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    + li([
        '<strong>UF:</strong> analyse redundant systems and models of repair and maintenance.',
        '<strong>UNF:</strong> plan and analyse a simple designed experiment; propose engineering controls from '
        'measured output variation.',
        'Assess process capability (Cp, Cpk) against specifications (commonly taught; not named in either description).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>'
    + li([
        'Sources of variation in product quality',
        'Control charts for variables (x&#772; and R, x&#772; and s, individuals) and attributes (p, np, c, u)',
        'Acceptance sampling and operating-characteristic curves',
        'Reliability: failure distributions (exponential, Weibull), hazard function, life testing',
        'Laboratory or simulation exercises on real process output',
    ]) +
    '<h3>Optional Topics</h3>'
    + li([
        'Redundant systems; repair and maintenance models (UF)',
        'Introduction to design of experiments (UNF)',
        'Process capability and measurement system analysis',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + RES +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Special Information</h2>'
    '<h3>Offerings</h3>'
    + table(['Institution', 'Title', 'Credits', 'Prerequisites', 'Programme'], [
        ['University of Florida', 'Industrial Quality Control', '3', 'ESI 3215C Data Analysis for Industrial '
         'Applications (C or better)', 'Industrial and Systems Engineering B.S.; a corequisite of the first '
         'Integrated Product and Process Design (senior design) course'],
        ['University of North Florida', 'Quality Assurance and Quality Control', '3', 'STA 3032 Probability and '
         'Statistics for Engineers and EMA 4502 Materials Characterization', 'Advanced Manufacturing Engineering B.S. '
         '(' + a(UNF_AME, 'programme page') + '), offered by the Mechanical Engineering department'],
    ]) +
    '<p>Neither university publishes the split between lecture and laboratory hours; the guide uses 45 contact hours, '
    'the Florida convention for 3 credits. Ask the department for the weekly schedule.</p>'
    '<h3>Course-code variations</h3>'
    '<p>The C suffix marks the integrated laboratory. ' + c('ESI4221') + ' (no lab) is the same statewide course at '
    'Florida Polytechnic and USF, but <strong>UCF uses ESI4221 for a different course</strong>, <em>Empirical Methods '
    'for Industrial Engineering</em>, and teaches quality control as ' + c('ESI4234') + ' <em>Quality Engineering</em>. '
    'A transfer student should compare syllabi rather than numbers.</p>'
    '<h3>Certification</h3>' + CERTS +
    AI
)
write('ESI4221C', {
    'title': 'Industrial Quality Control (Quality Assurance and Quality Control)',
    'html_content': q,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': ('UF: ESI 3215C Data Analysis for Industrial Applications, minimum grade C. UNF: STA 3032 '
                      'Probability and Statistics for Engineers and EMA 4502 Materials Characterization.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Two public universities carry ESI4221C, both at 3 credits with a laboratory.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': 'Florida convention: 45 hours for 3 credits; neither university publishes the lecture/lab split.',
        'offerings': [
            off('UF', 'University of Florida', 'Industrial Quality Control', 3,
                'Industrial and Systems Engineering; prerequisite ESI 3215C.'),
            off('UNF', 'University of North Florida', 'Quality Assurance and Quality Control', 3,
                'Advanced Manufacturing Engineering B.S.; prerequisites STA 3032 and EMA 4502.'),
        ],
    },
})

# ---------------------------------------------------------------------------------------------------- ESI4234
r = (
    '<h2>Course Description</h2>'
    '<p><strong>ESI4234</strong> (statewide <em>Quality Control and Reliability Engineering</em>, 3 credits) is the '
    'quality and reliability course in two industrial engineering programmes: the <strong>FAMU-FSU College of '
    'Engineering</strong>, where SCNS lists it under both Florida A&amp;M and Florida State, and the '
    '<strong>University of Central Florida</strong>, which titles it <em>Quality Engineering</em>.</p>'
    '<p>Florida State&rsquo;s bulletin: &ldquo;This course is an introduction to quality and reliability engineering. '
    'This course examines statistical quality control techniques, process capability analysis, design and analysis of '
    'experiments for quality and reliability improvement.&rdquo; The college&rsquo;s ' + a(IME, 'Industrial and '
    'Manufacturing Engineering course list') + ' adds &ldquo;engineering design for reliability, and computer '
    'integrated reliability engineering.&rdquo;</p>'
    '<p>UCF (2026&ndash;2027 catalogue): &ldquo;Basic concepts and techniques of quality control; applications of '
    'statistics in industrial research; design of quality assurance systems; reliability engineering.&rdquo; UCF offers '
    'it in the fall.</p>'
    '<p>Both teach statistical quality control and reliability; FAMU-FSU names process capability and designed '
    'experiments, UCF the design of quality assurance systems.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>Florida State publishes four outcomes for the course:</p>'
    + li([
        'Use statistical methods to model and analyse quality problems that frequently occur in industry.',
        'Plan and conduct retrospective process studies for both attributes and variables data.',
        'Design and implement online statistical process control charts to monitor industrial processes for change.',
        'Design and analyse experiments for process improvement.',
    ]) +
    '<p>Both carriers&rsquo; descriptions add:</p>'
    + li([
        'Apply the basic concepts of reliability engineering: failure distributions, system reliability and design for '
        'reliability.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    + li([
        '<strong>FAMU-FSU:</strong> assess process capability; use computer tools for reliability analysis.',
        '<strong>UCF:</strong> design a quality assurance system; apply statistics in industrial research.',
        'Design and evaluate acceptance sampling plans (commonly taught; not named in either description).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>'
    + li([
        'Statistical quality control: variation, rational subgroups, Phase I (retrospective) and Phase II (online) '
        'control charting',
        'Control charts for variables and attributes data',
        'Reliability engineering: life distributions, series and parallel systems, reliability testing',
        'Design and analysis of experiments for quality improvement',
    ]) +
    '<h3>Optional Topics</h3>'
    + li([
        'Process capability analysis (FAMU-FSU)',
        'Design of quality assurance systems (UCF)',
        'Acceptance sampling; CUSUM and EWMA charts; measurement system analysis',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + RES +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Special Information</h2>'
    '<h3>Offerings</h3>'
    + table(['Institution', 'Title', 'Credits', 'Prerequisite', 'Notes'], [
        ['FAMU-FSU College of Engineering (Florida A&amp;M and Florida State)', 'Quality Control and Reliability '
         'Engineering', '3', c('EGN3443', 'EGN 3443') + ' Statistical Topics in Engineering', 'Required before ' +
         c('ESI4523', 'ESI 4523') + ' Simulation of Industrial Engineering Systems; FSU records 3 contact hours a week'],
        ['University of Central Florida', 'Quality Engineering', '3', c('STA3032', 'STA 3032') + ' Probability and '
         'Statistics for Engineers, minimum C', 'Fall; no laboratory hours'],
    ]) +
    '<p>All three listings carry 3 credits as a lecture, 45 contact hours.</p>'
    '<h3>Course-code variations</h3>'
    '<p>UF and UNF teach the same subject as ' + c('ESI4221C') + ' (with a laboratory), and Florida Polytechnic and USF '
    'as ' + c('ESI4221') + '. At UCF, ESI4221 is a different course (<em>Empirical Methods for Industrial '
    'Engineering</em>), so UCF students take quality control here. A student transferring between these programmes '
    'should send the syllabus.</p>'
    '<h3>Certification</h3>' + CERTS +
    AI
)
write('ESI4234', {
    'title': 'Quality Control and Reliability Engineering (Quality Engineering)',
    'html_content': r,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': ('FAMU-FSU College of Engineering: EGN 3443 Statistical Topics in Engineering. UCF: STA 3032 '
                      'Probability and Statistics for Engineers, minimum grade C.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Three listings (FAMU and FSU through their joint College of Engineering, and UCF), all 3 credits.',
        'hours_source': 'published',
        'derived_contact_hours': 45,
        'derivation': 'FSU records 3 contact hours a week; UCF records 0 laboratory hours; 45 over a 15-week term.',
        'offerings': [
            off('FAMU', 'Florida A&M University', 'Quality Control and Reliability Engineering', 3,
                'FAMU-FSU College of Engineering, Industrial and Manufacturing Engineering.'),
            off('FSU', 'Florida State University', 'Quality Control and Reliability Engineering', 3,
                'FAMU-FSU College of Engineering; 3 contact hours a week.'),
            off('UCF', 'University of Central Florida', 'Quality Engineering', 3, 'Fall; prerequisite STA 3032.'),
        ],
    },
})
