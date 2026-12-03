# -*- coding: utf-8 -*-
"""Batch 276: ESI3221, ESI4230, ETI2626, ETI2610C, ETI1181, ETI1181C, EIN4170, EIN4173, ETI2170, ETI1121
(scheduled request check).

    python scratchpad/b276_build.py      (run from Tools/)

Sources read 2026-12-03:
  SCNS flat file (b270_look.py): ESI3221 FIU 3 (eff. 2007-08-02); ESI4230 FLPOLY 3 (eff. 2026-08-17); ETI2626 SPC 3
      (2019-03-19); ETI2610C BC 4 (2019-08-01); ETI2610 SCFMS, SPC, CF 3; ETI1181 HC 2 (2000-08-23); ETI1181C PSC 3
      (2024-08-05); EIN4170 FIU 3 (2007); EIN4173 USF 3 (2013-12-01); ETI2170 SFC 3 (2026-07-27); ETI1121 FSCJ 3 (2022).
  docs/All_StatewideInventory.xlsx (b271_inv.py): descriptions, prerequisites, outcomes, topics, texts.
  FIU Coursedog cache (b276_cache.py): EIN 3331 Quality Control = ESI3221's description, inactive, "last term offered
      Summer term 2010"; EIN 4220 Intro to TQM = EIN4170's description, active 2026-08-01 (catalog.fiu.edu/courses/0319521,
      read); EIN 3235 is now ESI 3215; EIN 5226C and EIN 5332 graduate quality courses active.
  Broward 2026-27 ETI page and Lean Six Sigma Green technical certificate page: ETI2610C 4 cr, 64 h (32 lecture, 32 lab),
      pre/coreq ETI1622 grade C; certificate ETI1622 + ETI2610C + ETI2623C = 12 cr.
  CampusAnswers mirror: Polk ETI1181C 2 lecture + 2 lab hours, 3 cr, Engineering Technology (Advanced Manufacturing) A.S.;
      Santa Fe ETI2170 3 cr / 3 hours, Biotechnology Laboratory Technology A.S. and Chemical Technology A.S.
  FSCJ catalog.fscj.edu/courses/1218791: ETI 1121 3 cr, 3 contact hours (lecture), Associate in Science; Coursedog
      condition "Must be admitted to Aviation Maintenance Management (A.S.)".
  SPC courses.spcollege.edu/description/ETI-2626/expopup: description; credits blank.
  Hillsborough 2026-27 catalogue PDF (b260_pdf.py): no ETI 1181; ETI 1110 Introduction to Quality in its programmes.
  Florida Poly: no description found (web search; Acalog returns 202 empty).
  Links read: ASQ CQIA, CSSGB, CSSBB, CQE, CMQ/OE, CRE; ASNT; nde-ed.org; NIST/SEMATECH ch. 6 and 8; NIST Baldrige;
      UMD ENRE447; eCFR 21 CFR 211 and 820; ICH; O*NET 49-3011 (2025 median $79,870; 5-6% to 2035).
"""
import sys

sys.path.insert(0, 'scratchpad')
from b262_common import li, ul, a, c, write, table  # noqa: E402

ON = 'https://www.onetonline.org/link/summary/'
ASQ = 'https://www.asq.org/cert/'
NIST_SPC = 'https://www.itl.nist.gov/div898/handbook/pmc/pmc.htm'
NIST_REL = 'https://www.itl.nist.gov/div898/handbook/apr/apr.htm'
BALDRIGE = 'https://www.nist.gov/baldrige'
MIT_MFGSYS = 'https://ocw.mit.edu/courses/2-854-introduction-to-manufacturing-systems-fall-2016/'
MIT_CTRL = 'https://ocw.mit.edu/courses/2-830j-control-of-manufacturing-processes-sma-6303-spring-2008/'
UMD447 = 'https://me.umd.edu/course-schedule/course/ENRE447'
CFR820 = 'https://www.ecfr.gov/current/title-21/chapter-I/subchapter-H/part-820'
CFR211 = 'https://www.ecfr.gov/current/title-21/chapter-I/subchapter-C/part-211'
ICH = 'https://www.ich.org/page/quality-guidelines'
LEI = 'https://www.lean.org/'
ASNT = 'https://www.asnt.org/'
NDEED = 'https://www.nde-ed.org/'
FIU_CAT = 'https://catalog.fiu.edu/'
FIU_4220 = 'https://catalog.fiu.edu/courses/0319521'
BC_ETI = 'https://catalog.broward.edu/course-descriptions/eti/'
BC_CERT = 'https://catalog.broward.edu/technical-certificates/lean-six-sigma-green/'
SPC_2626 = 'https://courses.spcollege.edu/description/ETI-2626/expopup'
HC_CAT = 'https://www.hcfl.edu/doc/2026-2027-hc-catalog'
POLK_CAT = 'https://catalog.polk.edu/'
SF_AS = 'https://www.sfcollege.edu/academics/programs/3621.html'
FSCJ_1121 = 'https://catalog.fscj.edu/courses/1218791'


def onet(soc, name, text):
    return '%s (O*NET %s): %s' % (name, a(ON + soc, soc[:7] if soc.endswith('.00') else soc), text)


def note(text, title='One institution.'):
    return '<div class="alert alert-info"><strong>%s</strong> %s</div>' % (title, text)


def box(text, title='Limited information.'):
    return '<div class="alert alert-warning"><strong>%s</strong> %s</div>' % (title, text)


def ai(text):
    return '<h2>AI Integration (Optional)</h2><p>' + text + ' Follow your instructor&rsquo;s policy on AI use.</p>'


def otable(rows):
    return table(['Institution', 'Its title', 'Credits', 'Contact hours'], rows)


IETECH = onet('17-3026.00', 'Industrial engineering technologists and technicians', 'median $66,120 (2025); average '
              'growth (3&ndash;4%) to 2035.')
INSPECT = onet('51-9061.00', 'Inspectors, testers, sorters, samplers and weighers', 'median $48,570 (2025); average '
               'growth (3&ndash;4%) to 2035.')
QCA = onet('19-4099.01', 'Quality control analysts', 'median $62,280 (2025); average growth (3&ndash;4%) to 2035.')
QCMGR = onet('11-3051.01', 'Quality control systems managers', 'median $126,060 (2025); average growth (3&ndash;4%) to '
             '2035; experience and usually a degree first.')
IE = onet('17-2112.00', 'Industrial engineers', 'median $102,440 (2025); much faster than average growth (7% or more) '
          'to 2035.')
MFGENG = onet('17-2112.03', 'Manufacturing engineers', 'median $102,440 (2025); much faster than average growth (7% or '
              'more) to 2035.')
BIOTECH = onet('19-4021.00', 'Biological technicians', 'median $57,510 (2025); much faster than average growth (7% or '
               'more) to 2035.')
REGAFF = onet('13-1041.07', 'Regulatory affairs specialists', 'median $80,730 (2025); average growth (3&ndash;4%) to '
              '2035.')
AMT = onet('49-3011.00', 'Aircraft mechanics and service technicians', 'median $79,870 (2025); faster than average '
           'growth (5&ndash;6%) to 2035, about 11,400 openings a year nationally.')

H45 = '3 credits of lecture, 45 contact hours over a 15-week term'
SIX_TWINS = ('Six Sigma in Florida&rsquo;s colleges: ' + c('ETI1622') + ' Concepts of Lean and Six Sigma (twelve '
             'colleges), ' + c('ETI2610') + ' Principles of Six Sigma (College of Central Florida, State College of '
             'Florida, St. Petersburg), ' + c('ETI2610C') + ' (Broward, with a laboratory), ' + c('ETI2623') + ' and ' +
             c('ETI2623C') + ' Tools for Lean Manufacturing, ' + c('ETI1628') + ' (team coaching) and ' +
             c('ETI2626') + ' (St. Petersburg&rsquo;s capstone project).')
QA_TWINS = ('Introductory quality courses in Florida: ' + c('ETI1110') + ' Introduction to Quality Assurance (sixteen '
            'colleges), ' + c('ETI1100') + ' Statistical Process Control, ' + c('ETI1622') + ' Concepts of Lean and '
            'Six Sigma, and ' + c('ETI1181C') + ' (Polk State).')
UNI_Q = ('Quality at Florida&rsquo;s universities: ' + c('ESI4234') + ' Quality Control and Reliability Engineering '
         '(FAMU, Florida State; Quality Engineering at UCF), ' + c('EIN4451') + ' Lean Production Systems (UF, FIU, '
         'USF), ' + c('EIN4173') + ' Quality Management Systems (USF), ' + c('EIN4170') + ' Introduction to TQM (FIU) and '
         'FIU&rsquo;s graduate ' + c('EIN5226C') + ' Total Quality Management for Engineers.')

# ================================================================ ESI3221
html = (
    '<h2>Course Description</h2>' +
    box('Only <em>Florida International University</em> carries ESI3221 in Florida&rsquo;s public colleges and '
        'universities, and FIU&rsquo;s own catalogue shows the course as <strong>inactive, last offered in the summer '
        'term of 2010</strong>. The state course record has not been withdrawn, so the number still appears. This guide '
        'says what the course was and where the subject is taught now.', 'Retired course.') +
    '<p>FIU&rsquo;s description, the same in the state record and in its catalogue: &ldquo;Modern concepts for managing '
    'the quality function of industry to maximize customer satisfaction at minimum quality cost. The economics of '
    'quality, process control, organization, quality improvement, and vendor quality.&rdquo; FIU&rsquo;s catalogue files '
    'that description under its own number EIN&nbsp;3331 <em>Quality Control</em>, inactivated after an SCNS review; the '
    'statewide number is ESI3221. The prerequisite on record is EIN&nbsp;3235, FIU&rsquo;s old number for '
    'Evaluation of Engineering Data I, now ' + c('ESI3215') + '.</p>'
    '<p>It was a 3-credit junior-level industrial engineering course: the quality function seen as a manager would '
    'see it, resting on the statistics of the data course before it.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From the description:</p>' + li([
        'Explain how a quality function is organised to maximise customer satisfaction at minimum quality cost.',
        'Analyse the economics of quality: prevention, appraisal and failure costs.',
        'Apply statistical process control to an industrial process.',
        'Plan a quality improvement effort.',
        'Describe how supplier (vendor) quality is managed.',
    ]) + '<h3>Optional Outcomes</h3><p>What a course of this kind commonly covered:</p>' + li([
        'Design acceptance sampling plans.', 'Calculate process capability indices.',
        'Describe ISO 9001 quality management systems.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Managing the quality function', 'Cost of quality', 'Process control', 'Quality organisation',
        'Quality improvement', 'Vendor quality']) +
    '<h3>Optional Topics</h3>' + li(['Control charts and capability', 'Acceptance sampling', 'Quality standards']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        a(NIST_SPC, 'NIST/SEMATECH e-Handbook, chapter 6: process or product monitoring and control') + ' (free).',
        a(MIT_CTRL, 'MIT OpenCourseWare 2.830J Control of Manufacturing Processes') + ' (free).']) +
    '<h2>Career Pathways</h2>' + ul([IE, QCMGR, QCA]) +
    '<h2>Where to Learn More</h2>' + ul([
        a(FIU_CAT, 'FIU&rsquo;s catalogue') + ': its current quality courses are the graduate ' + c('EIN5226C') +
        ' Total Quality Management for Engineers and EIN&nbsp;5332 Quality Engineering, and the undergraduate '
        'EIN&nbsp;4220 Introduction to TQM (state number ' + c('EIN4170') + ').',
        'The undergraduate course that replaces this subject elsewhere in Florida: ' + c('ESI4234') + ' Quality Control '
        'and Reliability Engineering (FAMU, Florida State) or Quality Engineering (UCF).',
        'In Florida: ' + UNI_Q,
        'Certification: ' + a(ASQ + 'quality-engineer', 'ASQ Certified Quality Engineer') + '.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Florida International University', 'Quality Control (inactive since 2010)', '3', 'not published']]) +
    '<p>3 credits; 45 contact hours derived (' + H45 + ').</p>'
    '<h3>Transfer</h3><p>A transcript from before 2010 may show this course as EIN&nbsp;3331 or ESI&nbsp;3221. A receiving '
    'programme will usually compare it with ' + c('ESI4234') + '; keep the syllabus if you have it.</p>' +
    ai('A chatbot can explain a control chart or a cost-of-quality model quickly, but it will happily invent the numbers '
       'that go into one. Use it to check your reasoning, never as the source of your data.'))
write('ESI3221', {'title': 'Quality Control', 'html_content': html, 'credits': 3, 'contact_hours': 45,
                  'prerequisites': 'EIN 3235 Evaluation of Engineering Data I (now ESI 3215) on record. Retired: FIU, '
                                   'the only carrier, last offered it in summer 2010. Take ESI 4234 or EIN 4220 instead.',
                  'version': '1.0'})

# ================================================================ ESI4230
html = (
    '<h2>Course Description</h2>' +
    box('Only <em>Florida Polytechnic University</em> offers ESI4230 in Florida&rsquo;s public colleges and '
        'universities. The course record took effect in August 2026 and publishes only a title and credits (3); no '
        'description or syllabus could be found. This guide sets out what the record shows and what a course of this '
        'kind commonly covers. Check Florida Poly&rsquo;s syllabus before relying on it.') +
    '<p><strong>Reliability engineering</strong> is the study of how and when things fail: the probability that a '
    'component or system performs its function for a stated time under stated conditions, and how designs, tests and '
    'maintenance raise it. At universities it is usually a senior industrial or mechanical engineering elective built on '
    'probability and statistics.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>What the title makes certain:</p>' + li([
        'Define reliability, failure rate, mean time to failure and availability.',
        'Model the life of components with probability distributions.',
        'Estimate the reliability of a system from the reliability of its parts.',
    ]) + '<h3>Optional Outcomes</h3><p>What a course of this kind commonly covers:</p>' + li([
        'Fit exponential, Weibull and lognormal models to life data, including censored data.',
        'Analyse series, parallel, standby and k-out-of-n systems.',
        'Plan accelerated life tests.',
        'Carry out a failure modes and effects analysis (FMEA) and a fault tree analysis.',
        'Choose a preventive maintenance interval from a reliability model.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Reliability definitions and measures', 'Life distributions', 'System reliability']) +
    '<h3>Optional Topics</h3>' + li([
        'Weibull analysis and probability plotting', 'Censored data', 'Accelerated life testing', 'FMEA and fault trees',
        'Repairable systems and availability', 'Maintenance optimisation']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        a(NIST_REL, 'NIST/SEMATECH e-Handbook, chapter 8: assessing product reliability') + ' (free).',
        'Statistical software such as Minitab, JMP, R or Python for life-data analysis.']) +
    '<h2>Career Pathways</h2>' + ul([
        IE, MFGENG, QCMGR, 'Reliability engineers in Florida work in aerospace and defence (Space Coast, Orlando), '
        'electric utilities and electronics manufacturing; ASQ&rsquo;s Certified Reliability Engineer is the usual '
        'credential.']) +
    '<h2>Where to Learn More</h2>' + ul([
        'Florida Poly&rsquo;s catalogue (catalog.floridapoly.edu); search ESI 4230.',
        'In Florida: ' + c('ESI4234') + ' Quality Control and Reliability Engineering (FAMU, Florida State) covers '
        'reliability alongside quality control.',
        a(UMD447, 'University of Maryland ENRE447 Fundamentals of Reliability Engineering') + ': a similar course, not an '
        'equivalent for transfer.',
        a(ASQ + 'reliability-engineer', 'ASQ Certified Reliability Engineer (CRE)') + '.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Florida Polytechnic University', 'Reliability Engineering', '3', 'not published']]) +
    '<p>3 credits; 45 contact hours derived (' + H45 + '). New in 2026&ndash;27; no prerequisite is published. Expect '
    'probability and statistics first.</p>' +
    ai('Reliability calculations are easy to get subtly wrong: a chatbot may treat censored units as failures or mix up '
       'the Weibull parameters. Check every result against the formula and the data.'))
write('ESI4230', {'title': 'Reliability Engineering', 'html_content': html, 'credits': 3, 'contact_hours': 45,
                  'prerequisites': 'None published. Florida Polytechnic University only, new in 2026. Expect probability '
                                   'and statistics first.', 'version': '1.0'})

# ================================================================ ETI2626
html = (
    '<h2>Course Description</h2>' +
    note('Only St. Petersburg College carries ETI2626 in Florida&rsquo;s public colleges and universities. St. '
         'Petersburg publishes its description but not its credits or hours; the state record lists 3 credits.') +
    '<p>St. Petersburg&rsquo;s description: &ldquo;The student will develop a suitable Six Sigma project by utilizing the '
    'Six Sigma methodologies. A specific problem or set of problems will be identified and solved using the Six Sigma '
    'methods of improvement to deploy on the project. This course will emphasize the different phases of the project to '
    'include design, verification, and implementation. The completion of this project requires a written report and a '
    'formal presentation of the Six Sigma process.&rdquo;</p>'
    '<p>It is the project course that follows Six Sigma instruction: at St. Petersburg, ' + c('ETI1622') + ' Intro to '
    'Lean Six Sigma, ' + c('ETI2610') + ' Six Sigma Methodology and Tools and ' + c('ETI2623') + ' Lean Systems. A '
    'student who completes a real project is in a stronger position for a Green or Black Belt certification, most of '
    'which ask for one.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From the state course record:</p>' + li([
        'Carry out the design phase of a Six Sigma project.',
        'Carry out the verification phase.',
        'Carry out the implementation phase.',
        'Close out the project, with a written report and a formal presentation.',
    ]) + '<h3>Optional Outcomes</h3><p>What a capstone of this kind commonly asks for:</p>' + li([
        'Write a project charter with a problem statement, scope, metrics and financial benefit.',
        'Validate a measurement system before collecting data.',
        'Use hypothesis tests, regression or a designed experiment to confirm root causes.',
        'Hand a control plan to the process owner.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Selecting and scoping a project', 'Design, verification and implementation phases', 'Project close-out',
        'Written report and presentation']) +
    '<h3>Optional Topics</h3>' + li(['DMAIC and DMADV (design for Six Sigma)', 'Project management of an improvement '
                                     'project', 'Stakeholders and change management']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'The state record names Pyzdek, <em>The Six Sigma Handbook</em> (McGraw Hill) and Lowenthal, <em>Six Sigma '
        'Project Management</em> (ASQ Quality Press); check the current list.',
        'Statistical software (Minitab or similar) for the analysis.',
        a(NIST_SPC, 'NIST/SEMATECH e-Handbook') + ' (free).']) +
    '<h2>Career Pathways</h2>' + ul([IETECH, QCA, QCMGR,
                                     'Process improvement roles in Tampa Bay&rsquo;s manufacturing, health systems '
                                     'and financial services firms, which run Lean Six Sigma programmes.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(SPC_2626, 'St. Petersburg College&rsquo;s course description') + '.',
        'In Florida: ' + SIX_TWINS,
        a(ASQ + 'six-sigma-green-belt', 'ASQ Six Sigma Green Belt') + ' and ' +
        a(ASQ + 'six-sigma-black-belt', 'Black Belt') + ' certifications.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['St. Petersburg College', 'Six Sigma Capstone Project', '3', 'not published']]) +
    '<p>3 credits; 45 contact hours derived (' + H45 + '). The state record lists no prerequisite, but the project '
    'assumes the Six Sigma tools are already known; take it after ETI 2610.</p>'
    '<h3>Transfer</h3><p>An occupational course; no other public college carries the number. Keep the report: it is the '
    'evidence of project work a certifying body or employer will ask about.</p>' +
    ai('AI tools help draft a charter, clean data and polish slides. The project itself has to be real: your data, '
       'your analysis and your results. Say in the report where AI was used.'))
write('ETI2626', {'title': 'Six Sigma Capstone Project', 'html_content': html, 'credits': 3, 'contact_hours': 45,
                  'prerequisites': 'None listed; take it after Six Sigma tools (ETI 2610). St. Petersburg College only.',
                  'version': '1.0'})

# ================================================================ ETI2610C
html = (
    '<h2>Course Description</h2>' +
    note('Only Broward College carries ETI2610C, the laboratory form of Principles of Six Sigma. The lecture form ' +
         c('ETI2610') + ' is taught at the College of Central Florida, State College of Florida and St. Petersburg.') +
    '<p>Broward&rsquo;s catalogue: &ldquo;This course provides students with an introduction to the basic principles and '
    'theories of Six Sigma as used in the continual improvement process. The course examines the tools most common to '
    'six sigma projects and how and when to use them. Course coverage focuses on measurement methods, data collection, '
    'data integrity, and graphical methods of presenting findings.&rdquo;</p>'
    '<p>Broward runs it at 4 credits, 64 contact hours (32 lecture, 32 laboratory), with ' + c('ETI1622') + ' Concepts '
    'of Lean and Six Sigma (grade C) before or alongside it. It is the second of three courses in Broward&rsquo;s '
    '12-credit Lean Six Sigma Green technical certificate (' + c('ETI1622') + ', ETI2610C, ' + c('ETI2623C') + ').</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From Broward&rsquo;s state course record:</p>' + li([
        'Explain organisational process management and measures.',
        'Apply team management in an improvement project.',
        'Apply the key elements of the Define phase.',
        'Apply the key elements of the Measure phase.',
        'Demonstrate the key elements of the Analyze phase.',
        'Demonstrate the key elements of the Improve phase.',
        'Apply the key elements of the Control phase.',
    ]) + '<h3>Optional Outcomes</h3>' + li([
        'Run a measurement system analysis (gauge R&amp;R) in the laboratory.',
        'Prepare for the ASQ Certified Six Sigma Green Belt examination.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Six Sigma principles and the DMAIC model', 'Measurement methods and data collection', 'Data integrity',
        'Graphical presentation of findings', 'Teams in improvement projects']) +
    '<h3>Optional Topics</h3>' + li(['Process capability', 'Hypothesis tests and regression', 'Control charts and '
                                     'control plans', 'FMEA']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Statistical software (Minitab or similar), used in the laboratory hours.',
        a(NIST_SPC, 'NIST/SEMATECH e-Handbook, chapter 6') + ' (free).',
        a(LEI, 'Lean Enterprise Institute') + '.']) +
    '<h2>Career Pathways</h2>' + ul([IETECH, QCA, INSPECT,
                                     'South Florida&rsquo;s manufacturers, hospitals, airlines and logistics firms use '
                                     'Green Belts to run improvement projects.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(BC_ETI, 'Broward&rsquo;s ETI course descriptions') + ' and ' + a(BC_CERT, 'its Lean Six Sigma Green '
                                                                            'certificate') + '.',
        'In Florida: ' + SIX_TWINS,
        a(ASQ + 'six-sigma-green-belt', 'ASQ Six Sigma Green Belt') + '.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Broward College', 'Principles of Six Sigma', '4', '64 (32 lecture, 32 laboratory)']]) +
    '<p>The lecture form ' + c('ETI2610') + ' is 3 credits at all three colleges that carry it. Broward&rsquo;s course is '
    'the same subject with a laboratory added, so it carries a fourth credit.</p>'
    '<h3>Transfer</h3><p>An occupational course. Another college will usually match it to its own ETI 2610; the extra '
    'credit may count only as an elective.</p>' +
    ai('A chatbot can choose a statistical test and explain the output, but it cannot tell whether your measurements are '
       'any good. The Measure phase is the part to do with your own hands.'))
write('ETI2610C', {'title': 'Principles of Six Sigma', 'html_content': html, 'credits': 4, 'contact_hours': 64,
                   'prerequisites': 'ETI 1622 Concepts of Lean and Six Sigma, grade C, before or alongside. Broward '
                                    'College only; 4 credits, 64 hours with laboratory.', 'version': '1.0'})

# ================================================================ ETI1181 / ETI1181C shared
Q_CONTENT_REQ = [
    'Explain why quality is measured and controlled.',
    'Describe total quality management (TQM): management commitment, employee empowerment, fact-based decisions, '
    'continuous improvement and customer focus.',
    'Describe ISO standards for quality (ISO 9001) and environmental (ISO 14001) management systems.',
    'Use basic statistical process control.',
]

# ================================================================ ETI1181
html = (
    '<h2>Course Description</h2>' +
    box('Only <em>Hillsborough College</em> (Tampa) carries ETI1181 in Florida&rsquo;s public colleges and '
        'universities, on a state record dating from 2000, and the course does not appear in its 2026&ndash;27 '
        'catalogue. The description below is the state record&rsquo;s. Check with the college that the course is still '
        'taught before relying on it.') +
    '<p>Hillsborough&rsquo;s record: &ldquo;Provides the basic concepts and protocols of modern quality systems found in '
    'advanced manufacturing facilities. Topics include relevant total quality management (TQM) and the International '
    'Standards Organization (ISO) standards for system quality and environmental quality management such as control, '
    'statistical process control, manufacturing methodologies.&rdquo; It is a 2-credit course.</p>'
    '<p>Hillsborough&rsquo;s current engineering technology programmes teach quality through ' + c('ETI1110') +
    ' Introduction to Quality instead. Polk State teaches the same subject as ' + c('ETI1181C') + ', a 3-credit course '
    'with a laboratory that adds workplace communication and leadership.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From the description:</p>' + li(Q_CONTENT_REQ) +
    '<h3>Optional Outcomes</h3><p>What a course of this kind commonly covers:</p>' + li([
        'Take part in a team quality improvement.', 'Write a corrective action for a nonconformity.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Modern quality systems in advanced manufacturing', 'Total quality management', 'ISO quality and environmental '
        'management standards', 'Process control and statistical process control']) +
    '<h2>Resources &amp; Tools</h2>' + ul([a(NIST_SPC, 'NIST/SEMATECH e-Handbook, chapter 6') + ' (free).']) +
    '<h2>Career Pathways</h2>' + ul([INSPECT, IETECH]) +
    '<h2>Where to Learn More</h2>' + ul([
        a(HC_CAT, 'Hillsborough College&rsquo;s 2026&ndash;27 catalogue') + ' (PDF).',
        'In Florida: ' + QA_TWINS,
        a(ASQ + 'quality-improvement-associate', 'ASQ Certified Quality Improvement Associate (CQIA)') + '.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Hillsborough College', 'Quality Systems and Work Place Dynamics', '2', 'not published']]) +
    '<p>2 credits; 30 contact hours derived (2 credits of lecture over 15 weeks). Not in the 2026&ndash;27 '
    'catalogue.</p>')
write('ETI1181', {'title': 'Quality Systems and Workplace Dynamics', 'html_content': html, 'credits': 2,
                  'contact_hours': 30,
                  'prerequisites': 'None listed. Hillsborough College only (2 credits); not in its 2026-27 catalogue. '
                                   'See ETI 1110 or Polk State\'s ETI 1181C.', 'version': '1.0'})

# ================================================================ ETI1181C
html = (
    '<h2>Course Description</h2>' +
    note('Only Polk State College carries ETI1181C in Florida&rsquo;s public colleges and universities. '
         'Hillsborough&rsquo;s 2-credit ' + c('ETI1181') + ' is the older lecture form.') +
    '<p>Polk&rsquo;s catalogue: &ldquo;This course includes Total Quality Management (TQM) and the International Standards '
    'Organization (ISO) standards for system quality and environmental quality management; this includes items such as '
    'controls, statistical process control, and manufacturing methodologies. This course prepares students for an '
    'assessment leading to the American Society for Quality (ASQ) Certified Quality Improvement Associate (CQIA) '
    'designation.&rdquo;</p>'
    '<p>The second half of the title is real: Polk&rsquo;s course outline gives time to communication, reading verbal '
    'and nonverbal cues, influence, company culture, leadership and emotional intelligence, alongside TQM and ISO '
    'certification. It is 3 credits with 2 lecture and 2 laboratory hours a week (60 a term), in Polk&rsquo;s Engineering '
    'Technology A.S. (Advanced Manufacturing specialization).</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From Polk&rsquo;s state course record:</p>' + li([
        'Explain the importance of measuring and controlling quality.',
        'Contribute to the management of quality.',
        'Measure product and process quality.',
        'Take part in quality assessment and quality improvement.',
        'Start corrective action for nonconforming products or processes.',
        'Apply continuous improvement techniques.',
        'Solve basic quality control problems.',
    ]) + '<h3>Optional Outcomes</h3>' + li([
        'Pass the ASQ CQIA examination.',
        'Use communication and influence skills to move an improvement forward in a team.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Communication, influence and reading verbal and nonverbal cues',
        'Building a positive work environment through TQM: management commitment, empowerment, fact-based decisions, '
        'continuous improvement, customer focus',
        'Obtaining ISO certification: procedures, monitoring, records, defect checks, review, continual improvement',
        'Company culture, leadership, political savvy and emotional intelligence',
        'Statistical process control and manufacturing methodologies']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        a(ASQ + 'quality-improvement-associate', 'ASQ&rsquo;s CQIA page') + ' and its body of knowledge.',
        a(NIST_SPC, 'NIST/SEMATECH e-Handbook, chapter 6') + ' (free).']) +
    '<h2>Career Pathways</h2>' + ul([IETECH, INSPECT, QCA,
                                     'Polk County&rsquo;s manufacturers and distribution centres along I-4 hire '
                                     'technicians who can work in quality and improvement teams.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(POLK_CAT, 'Polk State&rsquo;s catalogue') + ' (search ETI 1181C).',
        'In Florida: ' + QA_TWINS]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Polk State College', 'Quality Systems and Workplace Dynamics', '3', '60 (2 lecture + 2 laboratory a '
                                                                                 'week)']]) +
    '<p>Prerequisite: completion of the Engineering Technology core, or the programme director&rsquo;s permission.</p>'
    '<h3>Transfer</h3><p>An occupational A.S. course. Elsewhere it is likely to be matched to ' + c('ETI1110') +
    '; keep the syllabus.</p>' +
    ai('AI tools can draft an ISO procedure or a corrective action, but auditors check what is actually done, not what is '
       'written. Use them as a first draft, then check every step against the process.'))
write('ETI1181C', {'title': 'Quality Systems and Workplace Dynamics', 'html_content': html, 'credits': 3,
                   'contact_hours': 60,
                   'prerequisites': 'Completion of the Engineering Technology core requirements or permission of the '
                                    'program director. Polk State College only.', 'version': '1.0'})

# ================================================================ EIN4170
html = (
    '<h2>Course Description</h2>' +
    box('Only <em>Florida International University</em> offers EIN4170 in Florida&rsquo;s public colleges and '
        'universities, and it publishes a one-sentence description. ⚠ <strong>FIU&rsquo;s own catalogue lists the course '
        'as EIN&nbsp;4220 <em>Intro to TQM</em></strong>, with the same description; the state number is EIN4170. This '
        'guide sets out what the record shows and what a course of this kind commonly covers.') +
    '<p>FIU&rsquo;s description: &ldquo;Fundamentals of TQM and its historical development. Integration of QC and '
    'management tools, QFD, Bench-marking for scientific management.&rdquo; Prerequisite: permission of the advisor. 3 '
    'credits, in the Department of Systems and Management (College of Engineering and Computing).</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From the description:</p>' + li([
        'Explain the principles of total quality management (TQM) and how they developed.',
        'Combine quality control tools with management tools.',
        'Build a quality function deployment (QFD) matrix.',
        'Benchmark a process against others.',
    ]) + '<h3>Optional Outcomes</h3><p>What a course of this kind commonly covers:</p>' + li([
        'Compare the ideas of Deming, Juran and Crosby.',
        'Assess an organisation against the Baldrige criteria or ISO 9001.',
        'Use the seven basic quality tools and the seven management and planning tools.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'History and fundamentals of TQM', 'Quality control and management tools', 'Quality function deployment',
        'Benchmarking']) +
    '<h3>Optional Topics</h3>' + li(['Quality gurus', 'Baldrige and ISO 9001', 'Teams and leadership in TQM']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        a(BALDRIGE, 'NIST Baldrige Performance Excellence Program') + ' (free criteria).']) +
    '<h2>Career Pathways</h2>' + ul([IE, QCMGR, QCA]) +
    '<h2>Where to Learn More</h2>' + ul([
        a(FIU_4220, 'FIU&rsquo;s catalogue entry for EIN 4220 Intro to TQM') + '.',
        'In Florida: ' + UNI_Q,
        a(ASQ + 'manager-of-quality', 'ASQ Certified Manager of Quality/Organizational Excellence') + '.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Florida International University', 'Introduction to Total Quality Management (EIN 4220 in its '
                                                  'catalogue)', '3', 'not published']]) +
    '<p>3 credits; 45 contact hours derived (' + H45 + ').</p>'
    '<h3>Transfer</h3><p>Because FIU registers the course as EIN 4220 and the state lists it as EIN 4170, a transcript and '
    'a transfer evaluation may show different numbers for the same course. Keep the syllabus.</p>' +
    ai('A chatbot can lay out a QFD matrix quickly; the customer requirements in it have to come from real customers, '
       'not from the model.'))
write('EIN4170', {'title': 'Introduction to Total Quality Management', 'html_content': html, 'credits': 3,
                  'contact_hours': 45,
                  'prerequisites': 'Permission of the advisor. FIU only; FIU\'s catalogue lists it as EIN 4220.',
                  'version': '1.0'})

# ================================================================ EIN4173
html = (
    '<h2>Course Description</h2>' +
    note('Only the University of South Florida carries EIN4173 in Florida&rsquo;s public colleges and universities. '
         'Check that it is scheduled in the term you need.') +
    '<p>USF&rsquo;s description: &ldquo;This course presents the functions and responsibilities of the quality '
    'organization. Quality management systems concepts and tools for continuous improvement, including Baldrige '
    'criteria, ISO 9000, and 6-Sigma, are analyzed for sequence of use and application.&rdquo;</p>'
    '<p>It is a management-side course in industrial engineering: not how to run a control chart, but how a whole '
    'organisation is set up to deliver quality, and which system suits which organisation.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From USF&rsquo;s state course record:</p>' + li([
        'Assess the value of a quality management system by its effect on customers, employees and processes.',
        'Analyse an organisation and choose the most suitable quality management system for it.',
        'Design or improve a performance measurement system.',
        'Judge the strengths and weaknesses of a quality management system in different kinds of organisation, and '
        'make recommendations.',
    ]) + '<h3>Optional Outcomes</h3>' + li(['Prepare a Baldrige-style organisational profile.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Foundations of quality management', 'Customer, workforce and process focus',
        'Design for quality and product excellence', 'Measuring and controlling quality',
        'Process improvement and Six Sigma', 'The Baldrige framework', 'Strategy, measurement and knowledge management',
        'Leadership', 'Building and sustaining quality']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'The state record names Evans and Lindsay, <em>Managing for Quality and Performance Excellence</em> (Cengage, '
        '9th ed. 2012); check the current edition.',
        a(BALDRIGE, 'NIST Baldrige Performance Excellence Program') + ' (free criteria).']) +
    '<h2>Career Pathways</h2>' + ul([IE, QCMGR, QCA,
                                     'Tampa Bay&rsquo;s hospitals, defence contractors and manufacturers run ISO 9001, '
                                     'AS9100 and Baldrige-style programmes.']) +
    '<h2>Where to Learn More</h2>' + ul([
        'USF&rsquo;s catalogue (catalog.usf.edu); search EIN 4173.',
        'In Florida: ' + UNI_Q,
        a(ASQ + 'manager-of-quality', 'ASQ Certified Manager of Quality/Organizational Excellence') + '.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['University of South Florida', 'Quality Management Systems', '3', 'not published']]) +
    '<p>3 credits; 45 contact hours derived (' + H45 + '). No prerequisite on record.</p>' +
    ai('AI can summarise ISO 9001 or the Baldrige criteria, but it often paraphrases clauses wrongly. Quote the standard '
       'itself when it matters.'))
write('EIN4173', {'title': 'Quality Management Systems', 'html_content': html, 'credits': 3, 'contact_hours': 45,
                  'prerequisites': 'None on record. University of South Florida only.', 'version': '1.0'})

# ================================================================ ETI2170
html = (
    '<h2>Course Description</h2>' +
    note('Only Santa Fe College (Gainesville) carries ETI2170 in Florida&rsquo;s public colleges and universities. Its '
         'state record took effect in July 2026.') +
    '<p>Santa Fe&rsquo;s catalogue: &ldquo;This course will cover the principles of quality assurance with applications '
    'to regulatory affairs used in biotechnology and Nano biotechnology manufacturing. Course work will include topics in '
    'quality, regulatory affairs, ethics, current good manufacturing practices, audits, inspections, regulatory '
    'submissions, post-approval surveillance, globalization, international trade, and appropriate documentation. Using '
    'case studies from industry, the laboratory will detail typical biotechnology quality assurance procedures with the '
    'appropriate manufacturing documentation, focusing on labeling and product documentation.&rdquo;</p>'
    '<p>It is 3 credits and 3 hours a week, in Santa Fe&rsquo;s Biotechnology Laboratory Technology A.S. and Chemical '
    'Technology A.S. Despite the mention of a laboratory, no separate laboratory hours are listed.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From Santa Fe&rsquo;s state course record:</p>' + li([
        'Compare quality control with quality assurance, and identify the parts of a quality system.',
        'Describe the relationship between quality and current good manufacturing practice (cGMP), GLP and GCP.',
        'Compare inspection, audit and surveillance, and describe the levels of regulatory inspection.',
        'Record documentation that ensures a quality process.',
        'Describe a health product&rsquo;s life cycle from research to post-approval surveillance, and distinguish '
        'product types (drugs, biologics, devices, diagnostics, supplements and others).',
        'Compare regulatory systems in the United States, the EU, Canada, Australia and Japan.',
        'Describe the historical events behind current ethical rules, the role of an IRB, and informed consent.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Basic quality concepts: cGMP, GLP, GCP; documentation and labelling',
        'Introduction to regulatory affairs: product types, life cycle, agencies',
        'Global regulation', 'Ethics in product development, compliance and clinical testing',
        'Audits, inspections, submissions and post-approval surveillance']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        a(CFR211, '21 CFR 211, current good manufacturing practice for finished pharmaceuticals') + '.',
        a(CFR820, '21 CFR 820, the quality management system regulation for medical devices') + '.',
        a(ICH, 'ICH quality guidelines') + '.']) +
    '<h2>Career Pathways</h2>' + ul([BIOTECH, REGAFF, QCA,
                                     'Gainesville&rsquo;s biotechnology companies around UF and the Alachua '
                                     'incubators hire laboratory technicians who know GMP documentation.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(SF_AS, 'Santa Fe&rsquo;s Biotechnology Laboratory Technology A.S.') + '.',
        'In Florida: ' + c('ETI3173C') + ' (Santa Fe&rsquo;s upper-division quality course) and ' + c('ETI1172') +
        ' (Miami Dade&rsquo;s biotechnology quality systems).']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Santa Fe College', 'Quality Assurance and Regulatory Affairs', '3', '3 a week (45 a term)']]) +
    '<p>The state record names ETI 2110 in its requisites field; check Santa Fe&rsquo;s catalogue for the current '
    'requirement.</p>' +
    ai('Regulations change; a chatbot may quote a superseded rule, for example the device regulation before its 2026 '
       'alignment with ISO 13485. Check the eCFR.'))
write('ETI2170', {'title': 'Quality Assurance and Regulatory Affairs', 'html_content': html, 'credits': 3,
                  'contact_hours': 45,
                  'prerequisites': 'Check the catalogue (the state record names ETI 2110). Santa Fe College only; '
                                   'biotechnology and chemical technology A.S.', 'version': '1.0'})

# ================================================================ ETI1121
html = (
    '<h2>Course Description</h2>' +
    note('Only Florida State College at Jacksonville (FSCJ) carries ETI1121 in Florida&rsquo;s public colleges and '
         'universities, and only for students admitted to its Aviation Maintenance Management A.S.') +
    '<p>FSCJ&rsquo;s catalogue: &ldquo;This course is designed to acquaint students with five major nondestructive '
    'evaluation disciplines, including visual inspection: liquid penetrant, magnetic particle, ultrasound, eddy current '
    'and thermograph inspection. Additionally, students are introduced to NDT qualification and documentation '
    'standards.&rdquo;</p>'
    '<p><strong>Nondestructive testing (NDT)</strong> finds cracks, corrosion and flaws without damaging the part, which '
    'is how aircraft structures and engines are inspected in service. The course is a survey: it introduces the methods '
    'and how inspectors are qualified; it does not by itself qualify anyone to sign off an inspection.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From the description and FSCJ&rsquo;s state course '
    'record:</p>' + li([
        'Describe visual, liquid penetrant, magnetic particle, ultrasonic, eddy current and thermographic inspection, and '
        'what each can find.',
        'Explain the functions and qualification levels of NDT personnel.',
        'Identify NDT standards and documentation.',
        'Describe how NDT is applied to cracks, welds and corrosion.',
        'Relate NDT to quality control and quality assurance, and to its costs.',
    ]) + '<h3>Optional Outcomes</h3><p>What a course of this kind commonly adds:</p>' + li([
        'Carry out a liquid penetrant or magnetic particle inspection in a laboratory.',
        'Describe radiography, the method left out of the five.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3><p>FSCJ&rsquo;s outline, with hours:</p>' + li([
        'History of NDT (4)', 'NDT terms and methods (5)', 'The American Society for Nondestructive Testing (4)',
        'Functions of NDT personnel (4)', 'Personnel qualifications (4)', 'Testing standards and tools (6)',
        'Crack, weld and corrosion inspection (6)', 'Quality control and quality assurance (4)', 'Economic factors (4)',
        'Future technologies (4)']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        a(NDEED, 'NDE-Ed.org, the free NDT education resource') + '.',
        a(ASNT, 'American Society for Nondestructive Testing') + ' (personnel certification, SNT-TC-1A).']) +
    '<h2>Career Pathways</h2>' + ul([AMT, INSPECT,
                                     'Jacksonville&rsquo;s aircraft maintenance and repair employers, Naval Air '
                                     'Station Jacksonville&rsquo;s depot (Fleet Readiness Center Southeast) and Cecil '
                                     'Airport&rsquo;s MRO shops use NDT inspectors.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(FSCJ_1121, 'FSCJ&rsquo;s catalogue entry for ETI 1121') + '.',
        a(NDEED, 'NDE-Ed.org') + ' and ' + a(ASNT, 'ASNT') + '.']) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Florida State College at Jacksonville', 'Intro to Non-Destructive Testing (NDT)', '3',
             '3 a week (45 a term)']]) +
    '<p>Students must be admitted to the Aviation Maintenance Management A.S. NDT certification to Level I or II needs '
    'method-specific training hours and supervised experience under the employer&rsquo;s written practice; this course '
    'is an introduction to that path.</p>' +
    ai('A chatbot can explain how eddy current works, but it cannot read a signal from your part. Inspection decisions '
       'follow the written procedure and a qualified inspector.'))
write('ETI1121', {'title': 'Introduction to Non-Destructive Testing (NDT)', 'html_content': html, 'credits': 3,
                  'contact_hours': 45,
                  'prerequisites': 'Admission to FSCJ\'s Aviation Maintenance Management A.S. FSCJ only. 3 credits, '
                                   '3 hours a week.', 'version': '1.0'})
