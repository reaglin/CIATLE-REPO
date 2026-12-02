# -*- coding: utf-8 -*-
"""Batch 269: ETI1110, ETI1622, ETI2622, ETI1622C, EIN4172 (quality and lean; requested for QualityAssurance+).

    python scratchpad/b269_build.py      (run from Tools/)

Sources read 2026-12-02:
  SCNS flat file (b267_look.py): ETI1110 16 FCS carriers, all 3 cr, statewide PRINCIPLES OF QUALITY ASSURANCE;
      ETI1110C (LSSC, PSC) and ETI2110 (EFSC, GCSC, NWFSC, PBSC) share that record. ETI1622 12 carriers, Broward 4 cr,
      the rest 3; ETI2622 CC, GCSC, PHSC 3 cr; ETI1622C PESC, PSC 3 cr; all on statewide INTRODUCTION TO LEAN
      MANUFACTURING. EIN4172 FAMU, FSU, USF 3 cr, statewide ISO 9000/14000.
  Daytona State ETI1110 (smartcatalogiq 2025-2026) - description, 3 cr, Summer/Fall.
  FSCJ ETI1110 (Coursedog cache) - description, prerequisite None.
  Gulf Coast ETI catalogue page - ETI 2110 (and 2110H) and ETI 2622 descriptions, 3 lecture hours.
  NWFSC ETI 2110 Total Quality Tools (cache).
  MDC ETI1622 competencies PDF (Fall 2025): description, six competencies.
  Hillsborough Lean Manufacturing CCC page; SPC Lean Six Sigma Green Belt Certificate page; Pensacola State ETI 1622C
      (smartcatalogiq 2024-25) and its Lean Manufacturing CCC page; Chipola ETI 2622 syllabus (2023-24);
      PHSC ETI 2622 2025-26 entry (description is a production-and-inventory-control text: not quoted).
  USF IMSE undergraduate electives PDF (EIN 4172 description); FAMU-FSU IE advising manual (2021): EIN 4172 one of the
      IE electives, earlier run as EIN 4936.
  Outside: BLS OOH quality control inspectors and industrial engineering technicians; ASQ CQIA, CQT, CQA, CSSYB (curl,
      read); MSSC CPT; FloridaMakes Yellow Belt; NIST/SEMATECH e-Handbook; MIT OCW 16.660J; NVCC IND 123; NHTI MFET210C;
      Sinclair ISE 2360; LRQA on the ISO 9001 revision.
  Not used (did not load): iso.org, catalog.broward.edu, catalog.valenciacollege.edu, catalog.usf.edu, catalog.famu.edu,
      Polk catalogue.
"""
import sys

sys.path.insert(0, 'scratchpad')
from b262_common import li, ul, a, c, write, off, table  # noqa: E402

DSC = ('https://daytonastate.smartcatalogiq.com/en/2025-2026/college-catalog/course-descriptions/'
       'eti-engineering-tech-indust/1000/eti1110/')
GCSC = 'https://www.gulfcoast.edu/catalog/current/courses/eti/index.html'
HC = 'https://www.hcfl.edu/academics/subjects/architecture-and-building-trades/lean-manufacturing-ccc'
MDC = 'https://www.mdc.edu/asa/documents/competencies/pdf/ETI1622%20Concepts%20of%20Lean%20and%20Six%20Sigma.pdf'
SPC = ('https://www.spcollege.edu/future-students/degrees-training/engineering-manufacturing-and-building-arts/'
       'engineering-and-manufacturing/lean-six-sigma-green-belt-certificate')
PESC = ('https://pensacolastate.smartcatalogiq.com/en/2024-2025/catalog/courses/'
        'eti-engineering-technology-industrial/1000/eti-1622c')
PESC_CCT = 'https://pensacolastate.edu/academic-programs/lean-ct/'
CHIP = 'https://www.chipola.edu/archived-course-syllabi/eti2622/ETI-2622.pdf'
PHSC = ('https://phsc.smartcatalogiq.com/en/2025-2026/catalog-and-student-handbook/courses/'
        'eti-engineering-technology-industrial/2000/eti-2622')
POLK = 'https://www.polk.edu/engineering-technology/industry-certifications'
USF = 'https://www.usf.edu/engineering/imse/documents/undergraduate-electives.pdf'
FF = ('https://eng.famu.fsu.edu/sites/g/files/upcbnu1751/files/pdfs/ime/'
      'IME-Advising-Handbook-Revision-04-23-21.pdf')
BLS_QC = 'https://www.bls.gov/ooh/production/quality-control-inspectors.htm'
BLS_IET = 'https://www.bls.gov/ooh/architecture-and-engineering/industrial-engineering-technicians.htm'
CQIA = 'https://www.asq.org/cert/quality-improvement-associate'
CQT = 'https://www.asq.org/cert/quality-technician'
CQA = 'https://www.asq.org/cert/quality-auditor'
CSSYB = 'https://www.asq.org/cert/six-sigma-yellow-belt'
MSSC = 'https://www.msscusa.org/certification/production-certification-cpt/'
FMK = 'https://www.floridamakes.com/service-offerings/workforce-development-mfg/sixsigma'
NIST = 'https://www.itl.nist.gov/div898/handbook/'
OCW = 'https://ocw.mit.edu/courses/16-660j-introduction-to-lean-six-sigma-methods-january-iap-2012/'
NVCC = 'https://www.nvcc.edu/courses/ind/ind123.html'
NHTI = 'https://catalog.nhti.edu/node/1193'
SINC = 'https://www.sinclair.edu/course/params/subject/ISE/courseNo/2360/'
LRQA = 'https://www.lrqa.com/en-us/latest-news/iso-9001-revision-update-publication-date-confirmed/'

NAMES = {
    'BC': 'Broward College', 'CC': 'Chipola College', 'CF': 'College of Central Florida',
    'CFK': 'The College of the Florida Keys', 'DSC': 'Daytona State College',
    'FSCJ': 'Florida State College at Jacksonville', 'GCSC': 'Gulf Coast State College', 'HC': 'Hillsborough College',
    'MDC': 'Miami Dade College', 'NFC': 'North Florida College', 'PESC': 'Pensacola State College',
    'PHSC': 'Pasco-Hernando State College', 'PSC': 'Polk State College',
    'SCFMS': 'State College of Florida, Manatee-Sarasota', 'SFC': 'Santa Fe College',
    'SFSC': 'South Florida State College', 'SJRSC': 'St. Johns River State College', 'SPC': 'St. Petersburg College',
    'SSCF': 'Seminole State College of Florida', 'TSC': 'Tallahassee State College', 'VC': 'Valencia College',
    'FAMU': 'Florida A&M University', 'FSU': 'Florida State University', 'USF': 'University of South Florida',
}


def offs(rows):
    return [off(k, NAMES[k], t, cr, n) for k, t, cr, n in rows]


def offer_table(rows):
    return table(['Institution', 'Its title', 'Credits'], [[NAMES[k], t, str(cr)] for k, t, cr, n in rows])


AI_QUAL = (
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI assistants can explain a control chart, draft a fishbone diagram or suggest causes for a defect, and '
    'statistics packages now offer AI help with capability studies. Two cautions belong to this subject. A model will '
    'readily produce a confident root cause from a short description; quality work exists to replace that kind of '
    'guess with data from the process, so treat any suggested cause as a hypothesis to test. And numbers matter: check '
    'every control limit, Cpk or DPMO a tool reports against the formula and the raw data. Follow your '
    'instructor&rsquo;s policy on AI use.</p>')

# ---------------------------------------------------------------- ETI1110
R1110 = [
    ('BC', 'Introduction to Quality Assurance', 3, ''), ('CC', 'Introduction to Quality Assurance', 3, ''),
    ('CFK', 'Introduction to Quality Assurance', 3, ''), ('DSC', 'Introduction to Quality Assurance', 3,
                                                         'Offered summer and fall.'),
    ('FSCJ', 'Introduction to Quality Assurance', 3, 'No prerequisite.'),
    ('HC', 'Introduction to Quality', 3, 'First semester of the Lean Manufacturing CCC.'),
    ('NFC', 'Introduction to Quality', 3, ''), ('PESC', 'Introduction to Quality Assurance', 3,
                                                'Part of the Lean Manufacturing CCC.'),
    ('PHSC', 'Introduction to Quality Assurance', 3, ''), ('SCFMS', 'Quality Assurance', 3, ''),
    ('SFSC', 'Introduction to Quality Assurance', 3, ''), ('SJRSC', 'Introduction to Quality Assurance', 3, ''),
    ('SPC', 'Introduction to Quality Assurance', 3, ''), ('SSCF', 'Introduction to Quality', 3, ''),
    ('TSC', 'Quality Assurance', 3, ''), ('VC', 'Introduction to Quality Assurance', 3, ''),
]

html = (
    '<h2>Course Description</h2>'
    '<p><strong>ETI1110 Introduction to Quality Assurance</strong> is the first quality course in Florida&rsquo;s '
    'Engineering Technology A.S. degree and its manufacturing certificates. Sixteen state colleges carry it, all at '
    '<strong>3 credits</strong> with no laboratory. Its statewide record is <em>Principles of Quality Assurance</em>, '
    'the same record the integrated ' + c('ETI1110C') + ' (Lake-Sumter and Polk) and the sophomore-numbered ' +
    c('ETI2110') + ' (Eastern Florida, Gulf Coast, Northwest Florida, Palm Beach) are filed under: one subject, filed '
    'three ways.</p>'
    '<p>Daytona State describes it this way (' + a(DSC, 'catalogue') + '):</p>'
    '<blockquote>&ldquo;This course defines the role of quality in an industrial environment. Topics include the use of '
    'quality management techniques and quality philosophies, process development, techniques used for evaluation, '
    'approaches used on continuous operations, methods used to control quality, and the International Organization for '
    'Standardization (ISO) series of standards. The responsibility of quality assurance during the engineering, '
    'manufacturing, and marketing of a product is also covered.&rdquo;</blockquote>'
    '<p>Gulf Coast uses almost the same words for ETI 2110 and adds &ldquo;the method of analyzing data through '
    'statistical process control (SPC) charts&rdquo; (' + a(GCSC, 'catalogue') + '). Florida State College at '
    'Jacksonville frames it as &ldquo;the tools and techniques utilized to measure, maintain and continuously improve '
    'quality&rdquo; in &ldquo;advanced manufacturing and service environments&rdquo;, covering quality management, '
    'systems, assurance and control, and total quality management tools.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    + li([
        'Explain what quality means in an industrial setting and the difference between quality assurance (preventing '
        'defects through the system) and quality control (finding them in the product).',
        'Describe the main quality philosophies (Deming, Juran, Crosby) and total quality management.',
        'Use the basic quality tools: check sheets, flowcharts, Pareto charts, cause-and-effect diagrams, histograms and '
        'scatter diagrams.',
        'Construct and read statistical process control charts and tell a process in control from one that is not.',
        'Explain the purpose and structure of the ISO 9000 family and what a quality management system requires.',
        'Describe the part quality assurance plays in engineering, manufacturing and marketing a product.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    + li([
        'Calculate process capability (Cp, Cpk) from process data.',
        'Describe acceptance sampling and inspection plans.',
        'Explain the cost of quality (prevention, appraisal, internal and external failure).',
        'Relate quality assurance to lean manufacturing and continuous improvement, the subject of ' + c('ETI1622') +
        '.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>'
    + li([
        'Definitions of quality; quality assurance and quality control',
        'Quality philosophies and total quality management',
        'Process development and continuous improvement (Plan-Do-Check-Act)',
        'The seven basic quality tools',
        'Statistical process control charts for variables and attributes',
        'The ISO 9000 series of standards',
        'Quality across the product life: design, manufacture, marketing',
    ]) +
    '<h3>Optional Topics</h3>'
    + li([
        'Process capability', 'Sampling plans and inspection', 'Cost of quality',
        'Failure mode and effects analysis (FMEA)', 'Quality audits',
    ]) +
    '<h2>Resources &amp; Tools</h2>'
    + ul([
        'A spreadsheet or statistics package for control charts and capability.',
        a(NIST, 'NIST/SEMATECH e-Handbook of Statistical Methods') + ', free, with chapters on process monitoring '
        'and capability.',
        'Basic measuring instruments (calipers, micrometers) where the college pairs the course with ' +
        c('ETM1010C') + ' Mechanical Measurement and Instrumentation.',
    ]) +
    '<h2>Career Pathways</h2>'
    + ul([
        'Quality control inspectors, testers and samplers (SOC 51-9061): ' + a(BLS_QC, 'BLS') + ' gives a median of '
        '$48,570 (May 2025), 3% growth for 2025&ndash;35, and a high school diploma as the entry education. A quality '
        'course is how a production worker moves into the role.',
        'Industrial engineering technologists and technicians (SOC 17-3026): ' + a(BLS_IET, 'BLS') + ' gives $66,120, '
        '3% growth, and an associate degree as the entry education, the Engineering Technology A.S. this course sits '
        'in.',
        'Quality technicians and auditors in Florida aerospace, medical device, electronics and food manufacturing.',
    ]) +
    '<h2>Where to Learn More</h2>'
    + ul([
        a(DSC, 'Daytona State College, ETI 1110') + ' (catalogue entry).',
        a(HC, 'Hillsborough College, Lean Manufacturing CCC') + ': ETI 1110 with ' + c('ETM1010C') + ' in the first '
        'semester, ' + c('ETI1622') + ' and ETI 1644 in the second; the credits apply to the Engineering Technology A.S.',
        a(PESC_CCT, 'Pensacola State College, Lean Manufacturing CCC') + ': ETI 1110, ETI 1622C, ETI 1701 and ETM '
        '1010.',
        'The same course under other numbers: ' + c('ETI1110C') + ' (with laboratory) and ' + c('ETI2110') + '. Not '
        'the same subject: ' + c('ETI1172') + ', Miami Dade&rsquo;s biotechnology quality and regulatory course.',
        'Next steps in the subject: ' + c('ETI2122') + ' Product Testing and Quality Control, ' + c('ETI1622') +
        ' Concepts of Lean and Six Sigma, and ' + c('ETI3116') + ' at baccalaureate level.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>'
    '<p>All sixteen carriers list it at 3 credits. None publishes a contact-hour figure in a page we could read; '
    '45 hours is the Florida convention for a 3-credit lecture, and Gulf Coast lists its ETI 2110 twin at 3 lecture '
    'hours a week.</p>'
    + offer_table(R1110) +
    '<h3>One subject, three numbers</h3>'
    '<p>ETI1110, ETI1110C and ETI2110 share one statewide record. Credit transfers across them as the same course; '
    'what a student needs to watch is a programme that names one number as a prerequisite. The C form adds laboratory '
    'hours (about 60 contact hours instead of 45). Read your target programme&rsquo;s prerequisite literally and ask '
    'the department if your transcript carries a different form.</p>'
    '<h3>Certificates</h3>'
    '<p>Several colleges build a 12-credit Lean Manufacturing College Credit Certificate around this course (Hillsborough '
    'and Pensacola State among them), so the credit counts toward a certificate and the A.S. at once. The course does '
    'not award an industry certification. Those that fit it: ' + a(CQIA, 'ASQ Certified Quality Improvement Associate') +
    ', which accepts &ldquo;an associate degree or two years of equivalent higher education&rdquo; in place of two '
    'years of work; ' + a(CQT, 'ASQ Certified Quality Technician') + ', which asks for four years of relevant work; and '
    'the quality portion of ' + a(MSSC, 'MSSC Certified Production Technician') + '.</p>'
    '<h3>Standards change</h3>'
    '<p>ISO 9001 was due for revision in 2026: ' + a(LRQA, 'LRQA') + ' reported publication expected on 16 September '
    '2026 with a three-year transition. Materials written for ISO 9001:2015 remain broadly right on principles; check '
    'which edition your course teaches.</p>'
    + AI_QUAL
)
write('ETI1110', {
    'title': 'Introduction to Quality Assurance',
    'html_content': html, 'credits': 3, 'contact_hours': 45,
    'prerequisites': ('None at Florida State College at Jacksonville; most carriers list none. Same statewide course '
                      'as ETI1110C (with laboratory) and ETI2110; a programme that names one number may need asking '
                      'about the others.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Sixteen state colleges carry ETI1110, all at 3 credits.',
        'hours_source': 'derived', 'derived_contact_hours': 45,
        'derivation': 'Florida convention: 45 hours for a 3-credit lecture; Gulf Coast lists 3 lecture hours for ETI 2110.',
        'offerings': offs(R1110),
    },
})

# ---------------------------------------------------------------- lean family shared text
LEAN_FAMILY = (
    '<h3>One subject, four numbers</h3>'
    '<p>Florida files its introductory lean course under one statewide record, <em>Introduction to Lean '
    'Manufacturing</em>, and colleges carry it four ways:</p>'
    + table(['Number', 'Carriers'], [
        [c('ETI1622'), 'Broward (4 cr), Central Florida, Hillsborough, Miami Dade, North Florida, State College of '
         'Florida, Santa Fe, South Florida State, St. Johns River, St. Petersburg, Tallahassee State, Valencia'],
        [c('ETI2622'), 'Chipola, Gulf Coast, Pasco-Hernando'],
        [c('ETI1622C'), 'Pensacola State, Polk State (with laboratory)'],
        [c('ETI2622C'), 'Florida State College at Jacksonville, Palm Beach State (with laboratory)'],
    ]) +
    '<p>All are lower-division, so credit moves between them as the same course. The 1000/2000 difference is each '
    'college&rsquo;s filing choice, not a difference in level that matters for transfer. Where a programme names one '
    'number as a prerequisite, ask about the others.</p>'
)

LEAN_CERTS = (
    '<h3>Certification</h3>'
    '<p>The course itself is not a certification; Gulf Coast says so in its description. It prepares for the entry '
    'credentials: ' + a(CSSYB, 'ASQ Certified Six Sigma Yellow Belt') + ', which &ldquo;has no experience or education '
    'requirements&rdquo;, and ' + a(CQIA, 'ASQ Certified Quality Improvement Associate') + ', where an associate degree '
    'or two years of higher education can stand in for work experience. St. Petersburg College builds a 12-credit Lean '
    'Six Sigma Green Belt Certificate and points graduates toward ASQ&rsquo;s Green Belt exam (' + a(SPC, 'programme '
    'page') + '). Polk State lists the SME/ASQ/Shingo Lean Bronze certification among its engineering technology '
    'credentials (' + a(POLK, 'industry certifications') + '). ' + a(FMK, 'FloridaMakes') + ', the state&rsquo;s '
    'manufacturing extension network, runs Yellow Belt training for employers.</p>'
)

LEAN_OUT = [
    'Explain the origins of lean in the Toyota Production System and the idea of value as the customer sees it.',
    'Identify the forms of waste in a manufacturing or service process and the tools that remove them: 5S, visual '
    'controls, pull, setup reduction, standard work.',
    'Draw and read a value stream map.',
    'Describe the Six Sigma DMAIC method (Define, Measure, Analyze, Improve, Control) and apply it to a simple problem.',
    'Use basic quality tools and data to find and verify the cause of a process problem.',
    'Describe continuous flow, kaizen and overall equipment effectiveness (OEE).',
]
LEAN_OPT = [
    'Calculate defects per million opportunities (DPMO) and the sigma level of a process.',
    'Describe the Six Sigma roles (Yellow, Green and Black Belt) and how a project team is organised.',
    'Use hypothesis tests, regression or ANOVA on process data (Miami Dade&rsquo;s competencies go this far).',
    'Describe design for Six Sigma (DMADV) and total productive maintenance (TPM).',
]
LEAN_TOP = [
    'Lean principles and the Toyota Production System', 'The forms of waste', '5S and visual workplace',
    'Value stream mapping', 'Continuous flow, pull and kanban', 'Kaizen and continuous improvement',
    'Overall equipment effectiveness', 'Six Sigma and DMAIC', 'Basic quality tools and control charts',
]
LEAN_OTOP = ['DPMO and sigma levels', 'Setup reduction (SMED)', 'Total productive maintenance',
             'Statistics for Six Sigma: distributions, hypothesis tests, regression', 'Design for Six Sigma (DMADV)',
             'Quality philosophies: Deming, Juran, Crosby; Baldrige and ISO 9000']
LEAN_RES = ul([
    a(OCW, 'MIT OpenCourseWare 16.660J, Introduction to Lean Six Sigma Methods') + ': free undergraduate materials, a '
    'third of the time on a hands-on simulation.',
    a(NIST, 'NIST/SEMATECH e-Handbook of Statistical Methods') + ' for the statistics of the Measure and Analyze '
    'phases.',
    'A spreadsheet or statistics package for Pareto charts, control charts and capability; simulation kits or games for '
    'flow and pull.',
])
LEAN_CAREER = ul([
    'Industrial engineering technologists and technicians (SOC 17-3026): ' + a(BLS_IET, 'BLS') + ' gives a median of '
    '$66,120, 3% growth for 2025&ndash;35, and an associate degree as entry education.',
    'Quality control inspectors (SOC 51-9061; ' + a(BLS_QC, 'BLS') + ': $48,570 median, high school entry), production '
    'leads and supervisors, for whom a Yellow or Green Belt is a common step up.',
    'Continuous-improvement and lean specialists in manufacturing, logistics, health care and government; Florida '
    'manufacturers can draw on ' + a(FMK, 'FloridaMakes') + ' for training.',
])
LEAN_OUTSIDE = ul([
    a(NHTI, 'NHTI, Concord&rsquo;s Community College, MFET210C Lean Manufacturing') + ' (3 credits): &ldquo;the concept '
    'of lean production applied to the manufacturing sector.&rdquo; A similar course, not an equivalent for transfer.',
    a(NVCC, 'Northern Virginia Community College, IND 123 Introduction to Lean Manufacturing and Six Sigma') +
    ' (1 credit): a short version of the same subject.',
])
AI_LEAN = (
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI tools can draft a project charter, suggest a fishbone diagram or summarise a value stream, and modern '
    'statistics packages offer AI help with the analysis. Lean and Six Sigma both rest on going to see the process '
    '(gemba) and measuring it; a suggestion made from a text description is a hypothesis, not a finding, and the '
    'Measure and Analyze phases exist to test it. Check every sigma level, DPMO or test result a tool reports. Follow '
    'your instructor&rsquo;s policy on AI use.</p>')

# ---------------------------------------------------------------- ETI1622
R1622 = [
    ('BC', 'Concepts of Lean and Six Sigma', 4, 'Carried at 4 credits; part of its Lean Six Sigma Green technical '
                                                 'certificate.'),
    ('CF', 'Concepts of Lean Manufacturing and Six Sigma', 3, ''),
    ('HC', 'Concepts of Lean and Six Sigma', 3, 'Second semester of the Lean Manufacturing CCC.'),
    ('MDC', 'Concepts of Lean and Six Sigma', 3, 'Six published competencies (Fall 2025).'),
    ('NFC', 'Concepts of Lean Manufacturing and Six Sigma', 3, ''),
    ('SCFMS', 'Introduction to Lean Manufacturing & Six Sigma', 3, ''),
    ('SFC', 'Concepts of Lean Manufacturing and Six Sigma', 3, ''),
    ('SFSC', 'Concepts of Lean and Six Sigma', 3, ''),
    ('SJRSC', 'Concepts of Lean and Six Sigma', 3, ''),
    ('SPC', 'Intro to Lean Six Sigma', 3, 'Lean Six Sigma Green Belt Certificate.'),
    ('TSC', 'Concepts of Lean Manufacturing and Six Sigma', 3, ''),
    ('VC', 'Concepts of Lean Manufacturing and Six Sigma', 3, ''),
]
html = (
    '<h2>Course Description</h2>'
    '<p><strong>ETI1622 Concepts of Lean and Six Sigma</strong> is the most widely carried lean course in Florida: '
    'twelve state colleges, eleven at 3 credits and Broward at 4. It follows ' + c('ETI1110') + ' in many Engineering '
    'Technology A.S. programmes and anchors short certificates in lean manufacturing and Six Sigma.</p>'
    '<p>Miami Dade&rsquo;s description (' + a(MDC, 'course competencies, updated Fall 2025') + '):</p>'
    '<blockquote>&ldquo;This course is designed for students who are preparing for careers in the manufacturing '
    'industry. Students will learn the basic concepts, frameworks, and techniques used in six sigma, including total '
    'quality philosophies, the calculation of six sigma and other vital statistics, tools of lean six sigma, and '
    'knowledge of various methodologies.&rdquo;</blockquote>'
    '<p>Miami Dade&rsquo;s six competencies run from quality philosophies (Deming, Juran, Crosby; Baldrige against ISO '
    '9000) through DPU, DPMO and tolerance limits, the lean tools (5S, visual controls, pull, SMED, TPM, source '
    'inspection), DMAIC and DMADV, and quality tools (fishbone, CAPA, control charts) to statistics: distributions, '
    'hypothesis tests, regression and ANOVA. Other colleges&rsquo; versions lean further toward the manufacturing '
    'side: cost reduction, continuous flow, kaizen, 5S, value stream mapping and overall equipment effectiveness.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3>' + li(LEAN_OUT) +
    '<h3>Optional Outcomes</h3>' + li(LEAN_OPT) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li(LEAN_TOP) +
    '<h3>Optional Topics</h3>' + li(LEAN_OTOP) +
    '<h2>Resources &amp; Tools</h2>' + LEAN_RES +
    '<h2>Career Pathways</h2>' + LEAN_CAREER +
    '<h2>Where to Learn More</h2>'
    '<h3>Florida colleges</h3>'
    + ul([
        a(MDC, 'Miami Dade College, ETI1622 competencies') + '.',
        a(HC, 'Hillsborough College, Lean Manufacturing CCC') + ' (12 credits: ETI 1110, ETM 1010C, ETI 1622, ETI '
        '1644; applies to the Engineering Technology A.S.).',
        a(SPC, 'St. Petersburg College, Lean Six Sigma Green Belt Certificate') + ' (12 credits).',
        'The same subject under other numbers: ' + c('ETI2622') + ', ' + c('ETI1622C') + ' and ' + c('ETI2622C') + '.',
    ]) +
    '<h3>Similar courses outside Florida</h3>' + LEAN_OUTSIDE +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>'
    '<p>Eleven carriers list 3 credits; <strong>Broward College lists 4</strong>. A student moving from Broward gains a '
    'credit against a 3-credit requirement; one moving to Broward may be a credit short in its certificate. Broward&rsquo;'
    's catalogue did not load for this guide, so its contact hours are not given here; ask the department. Elsewhere '
    'no carrier publishes contact hours in a page we could read; 45 is the convention for a 3-credit lecture.</p>'
    + offer_table(R1622) + LEAN_FAMILY +
    '<h3>Prerequisite</h3>'
    '<p>Miami Dade lists none. Several colleges place the course after ETI 1110 Introduction to Quality Assurance in '
    'their programmes; check your own catalogue.</p>'
    + LEAN_CERTS + AI_LEAN
)
write('ETI1622', {
    'title': 'Concepts of Lean and Six Sigma',
    'html_content': html, 'credits': 3, 'contact_hours': 45,
    'prerequisites': ('None at Miami Dade; some colleges place it after ETI1110 Introduction to Quality Assurance. '
                      'Broward carries it at 4 credits, the other eleven at 3. Same statewide course as ETI2622, '
                      'ETI1622C and ETI2622C.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Twelve state colleges carry ETI1622: Broward at 4 credits, the rest at 3.',
        'hours_source': 'derived', 'derived_contact_hours': 45,
        'derivation': 'Florida convention: 45 hours for a 3-credit lecture. Broward\'s 4-credit hours not read.',
        'offerings': offs(R1622),
    },
})

# ---------------------------------------------------------------- ETI2622
R2622 = [
    ('CC', 'Concepts of Lean Manufacturing and Six Sigma', 3, 'Prerequisite ETI 1110; hands-on labs (2023-24 '
                                                              'syllabus).'),
    ('GCSC', 'Concepts of Lean Six Sigma Manufacturing', 3, '3 lecture hours.'),
    ('PHSC', 'Concepts of Lean Six Sigma Manufacturing', 3, '45 class hours; prerequisites ETM 1010, ETI 1110, '
                                                             'ETI 1420.'),
]
html = (
    '<h2>Course Description</h2>'
    '<p><strong>ETI2622 Concepts of Lean Six Sigma Manufacturing</strong> is the sophomore-numbered form of '
    'Florida&rsquo;s introductory lean course, carried by Chipola, Gulf Coast and Pasco-Hernando State at 3 credits. '
    'Twelve other colleges teach the same statewide course as ' + c('ETI1622') + '.</p>'
    '<p>Gulf Coast (' + a(GCSC, 'catalogue') + '):</p>'
    '<blockquote>&ldquo;This course is an overview of lean Six Sigma initiatives. Students will learn the value of using '
    'data to identify and eliminate process problems. Various projects will require students to redefine roles and '
    'procedures within a group in order to continuously generate the results wanted. This course is not a '
    'certification course, but a summary of the components of a Lean Six Sigma program.&rdquo;</blockquote>'
    '<p>Chipola (' + a(CHIP, 'syllabus, 2023-24') + '):</p>'
    '<blockquote>&ldquo;This course provides the student with an introduction to the fundamentals of lean, based on the '
    'concepts in the Toyota production system model of business function operating systems. A comprehensive overview '
    'of the lean and six sigma methodologies including the Define, Measure, Analyze, Improve, and Control (DMAIC) '
    'process improvement paradigm will be presented.&rdquo;</blockquote>'
    '<p>Chipola&rsquo;s competencies add cost reduction, continuous flow, kaizen, the 5S&rsquo;s, value stream mapping, '
    'modular manufacturing and overall equipment effectiveness, taught with Summers&rsquo; <em>Lean Six Sigma</em> '
    '(11th edition) and Amatrol online resources in hands-on labs.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3>' + li(LEAN_OUT) +
    '<h3>Optional Outcomes</h3>' + li(LEAN_OPT[:2] + ['Work as a team on an improvement project, redefining roles and '
                                                     'procedures as the data directs (Gulf Coast).']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li(LEAN_TOP) +
    '<h3>Optional Topics</h3>' + li(LEAN_OTOP[:4] + ['Modular manufacturing']) +
    '<h2>Resources &amp; Tools</h2>'
    + ul(['Chipola uses D. C. S. Summers, <em>Lean Six Sigma: Process Improvement Tools and Techniques</em>, 11th '
          'edition, with Amatrol online resources.']) + LEAN_RES +
    '<h2>Career Pathways</h2>' + LEAN_CAREER +
    '<h2>Where to Learn More</h2>'
    + ul([
        a(GCSC, 'Gulf Coast State College, ETI catalogue') + '.',
        a(CHIP, 'Chipola College, ETI 2622 syllabus') + '.',
        a(PHSC, 'Pasco-Hernando State College, ETI 2622') + ': 3 credits, 45 class hours. ⚠ Its 2025-26 entry '
        'carries a description of production planning and inventory control (scheduling, MRP, capacity planning), not '
        'lean; earlier editions described lean. Ask the department which is taught.',
        'The same subject under other numbers: ' + c('ETI1622') + ', ' + c('ETI1622C') + ', ' + c('ETI2622C') + '.',
    ]) +
    '<h3>Similar courses outside Florida</h3>' + LEAN_OUTSIDE +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>'
    '<p>All three carriers list 3 credits. Pasco-Hernando states 45 class hours and Gulf Coast 3 lecture hours a week; '
    'Chipola runs hands-on competency labs inside the 3 credits.</p>'
    + offer_table(R2622) + LEAN_FAMILY +
    '<h3>Prerequisites</h3>'
    '<p>Chipola requires ETI 1110. Pasco-Hernando requires ETM 1010, ETI 1110 and ETI 1420. Gulf Coast lists none in '
    'its catalogue entry.</p>'
    + LEAN_CERTS + AI_LEAN
)
write('ETI2622', {
    'title': 'Concepts of Lean Six Sigma Manufacturing',
    'html_content': html, 'credits': 3, 'contact_hours': 45,
    'prerequisites': ('ETI1110 at Chipola; ETM1010, ETI1110 and ETI1420 at Pasco-Hernando; none listed at Gulf Coast. '
                      'Same statewide course as ETI1622, ETI1622C and ETI2622C.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Chipola, Gulf Coast and Pasco-Hernando carry ETI2622 at 3 credits.',
        'hours_source': 'published', 'derived_contact_hours': 45,
        'derivation': 'Pasco-Hernando publishes 45 class hours; Gulf Coast 3 lecture hours a week.',
        'offerings': offs(R2622),
    },
})

# ---------------------------------------------------------------- ETI1622C
R1622C = [
    ('PESC', 'Concepts of Lean Manufacturing and Six Sigma', 3, 'A.S. only; lab fee; Lean Manufacturing CCC.'),
    ('PSC', 'Concepts of Lean Manufacturing and Six Sigma', 3, 'Catalogue entry not read.'),
]
html = (
    '<h2>Course Description</h2>'
    '<p><strong>ETI1622C Concepts of Lean Manufacturing and Six Sigma</strong> is the laboratory form of Florida&rsquo;'
    's introductory lean course, carried by Pensacola State and Polk State at 3 credits. Most colleges teach the same '
    'statewide course as the lecture ' + c('ETI1622') + '.</p>'
    '<p>Pensacola State (' + a(PESC, 'catalogue, 2024-25') + '):</p>'
    '<blockquote>&ldquo;Introduces the fundamentals of LEAN techniques, based on the concepts in the Toyota Production '
    'System model of business function operating systems. A comprehensive overview of the LEAN and Six Sigma '
    'methodologies is presented, including the Define, Measure, Analyze, Improve, and Control (DMAIC) process '
    'improvement paradigm.&rdquo;</blockquote>'
    '<p>Pensacola marks it &ldquo;AS only&rdquo; and charges a lab fee. It is one of the four courses in the '
    'college&rsquo;s 12-credit Lean Manufacturing College Credit Certificate (' + a(PESC_CCT, 'programme page') + '), '
    'with ETI 1110, ETI 1701 and ETM 1010, all drawn from the Engineering Technology A.S. Polk State&rsquo;s '
    'catalogue entry could not be read for this guide.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3>' + li(LEAN_OUT + [
        'Carry out lean exercises in the laboratory: 5S of a work area, a flow or pull simulation, timing and mapping a '
        'process.']) +
    '<h3>Optional Outcomes</h3>' + li(LEAN_OPT[:2]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li(LEAN_TOP) +
    '<h3>Optional Topics</h3>' + li(LEAN_OTOP[:4]) +
    '<h2>Resources &amp; Tools</h2>' + LEAN_RES +
    '<h2>Career Pathways</h2>' + LEAN_CAREER +
    '<h2>Where to Learn More</h2>'
    + ul([
        a(PESC, 'Pensacola State College, ETI 1622C') + '.',
        a(PESC_CCT, 'Pensacola State College, Lean Manufacturing CCC') + '.',
        a(POLK, 'Polk State College, engineering technology industry certifications') + ' (lists SME/ASQ/Shingo Lean '
        'Bronze).',
        'The same subject under other numbers: ' + c('ETI1622') + ', ' + c('ETI2622') + ', ' + c('ETI2622C') + '.',
    ]) +
    '<h3>Similar courses outside Florida</h3>' + LEAN_OUTSIDE +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>'
    '<p>Both carriers list 3 credits. Neither publishes contact hours in a page we could read; 60 is the Florida '
    'convention for a 3-credit C course, against 45 for the lecture ETI1622. Pensacola listed it for fall and spring '
    'in 2023-24 and &ldquo;TBA&rdquo; in 2024-25, so check the schedule.</p>'
    + offer_table(R1622C) + LEAN_FAMILY +
    '<p>The C form and the lecture form are two packagings of one course: same outcomes, and credit transfers as the '
    'same course.</p>'
    + LEAN_CERTS + AI_LEAN
)
write('ETI1622C', {
    'title': 'Concepts of Lean Manufacturing and Six Sigma (with Laboratory)',
    'html_content': html, 'credits': 3, 'contact_hours': 60,
    'prerequisites': ('None published by Pensacola State (A.S. students only; lab fee). Same statewide course as '
                      'ETI1622, ETI2622 and ETI2622C.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Pensacola State and Polk State carry ETI1622C at 3 credits.',
        'hours_source': 'derived', 'derived_contact_hours': 60,
        'derivation': 'Florida convention: 60 hours for a 3-credit C course.',
        'offerings': offs(R1622C),
    },
})

# ---------------------------------------------------------------- EIN4172
R4172 = [
    ('FAMU', 'ISO 9000', 3, 'FAMU-FSU College of Engineering; one of the industrial engineering electives.'),
    ('FSU', 'Introduction to ISO 9000', 3, 'FAMU-FSU College of Engineering; earlier run as EIN 4936.'),
    ('USF', 'ISO 9000/14000', 3, 'IMSE undergraduate elective, offered summer; no prerequisite listed.'),
]
html = (
    '<h2>Course Description</h2>'
    '<p><strong>EIN4172 ISO 9000</strong> (statewide <em>ISO 9000/14000</em>) is an upper-division industrial '
    'engineering elective carried by three universities at 3 credits: the University of South Florida and the joint '
    'FAMU-FSU College of Engineering (filed by both Florida A&amp;M and Florida State).</p>'
    '<p>USF&rsquo;s description (' + a(USF, 'IMSE undergraduate electives') + '):</p>'
    '<blockquote>&ldquo;Analysis of ISO 9000 and ISO 14000 publications with a view towards Understanding the '
    'documentation process and auditing for registration purposes and the relationship to the quality systems and '
    'programs.&rdquo;</blockquote>'
    '<p>Florida State&rsquo;s course list describes its version as introducing &ldquo;the design and evaluation of '
    'quality management systems using ISO 9001.2015 as a framework.&rdquo; The two differ in reach: USF covers ISO '
    '14000 (environmental management) alongside ISO 9000, while the FAMU-FSU course, titled <em>ISO 9000</em> and '
    '<em>Introduction to ISO 9000</em>, centres on the quality standard. A student who needs ISO 14001 should check '
    'which version they are taking.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3>'
    + li([
        'Explain the structure of the ISO 9000 family: ISO 9000 (vocabulary), ISO 9001 (requirements), ISO 9004 '
        '(guidance), and how certification (registration) works.',
        'Interpret the requirements of ISO 9001 clause by clause: context, leadership, planning, support, operation, '
        'performance evaluation, improvement.',
        'Design the documented information a quality management system needs: policy, objectives, procedures, records.',
        'Plan and carry out an internal audit and report findings and nonconformities.',
        'Relate the quality management system to the organisation&rsquo;s quality programmes and improvement methods.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    + li([
        'Explain ISO 14001 environmental management systems and how they integrate with ISO 9001 (USF).',
        'Take the customer, supplier and auditor viewpoints on a quality requirement.',
        'Compare ISO 9001 with sector standards (AS9100 aerospace, ISO 13485 medical devices, IATF 16949 automotive) '
        'and with the Baldrige criteria.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>'
    + li([
        'Quality management principles and the process approach', 'ISO 9001 requirements',
        'Documentation and document control', 'Internal audits and the registration audit',
        'Nonconformity and corrective action', 'Management review and continual improvement',
    ]) +
    '<h3>Optional Topics</h3>'
    + li(['ISO 14000 family and environmental aspects', 'Integrated management systems',
          'Sector standards built on ISO 9001', 'Risk-based thinking']) +
    '<h2>Resources &amp; Tools</h2>'
    + ul(['The current ISO 9001 text, usually through the university library; the standard is sold, not free.',
          'Audit checklists and sample quality manuals; a real or simulated organisation to audit.']) +
    '<h2>Career Pathways</h2>'
    + ul([
        'Quality engineers and industrial engineers (SOC 17-2112) in manufacturing, where the management system is '
        'part of the job; Florida&rsquo;s aerospace and medical device makers work to AS9100 and ISO 13485, both '
        'built on ISO 9001.',
        'Internal and supplier auditors and quality managers. ' + a(CQA, 'ASQ Certified Quality Auditor') + ' asks for '
        'eight years of relevant work, three in a decision-making role; the course is a start, not the qualification.',
        'Environmental, health and safety specialists, where ISO 14001 applies.',
    ]) +
    '<h2>Where to Learn More</h2>'
    + ul([
        a(USF, 'University of South Florida, IMSE undergraduate electives') + ' (EIN 4172, and EIN 4173 Quality '
        'Management Systems: Baldrige, ISO 9000 and Six Sigma).',
        a(FF, 'FAMU-FSU College of Engineering, Industrial Engineering advising manual (2021)') + ' (EIN 4172 among '
        'the industrial engineering electives).',
        a(SINC, 'Sinclair College, ISE 2360 Quality Management Systems &amp; Auditing') + ' (3 credits, ISO 9001:2015 '
        'and audit planning): a similar course, not an equivalent for transfer.',
        a(LRQA, 'LRQA on the ISO 9001 revision') + '.',
        'Related Florida courses: ' + c('ESI4221C') + ' Industrial Quality Control, ' + c('ESI4234') + ' Quality '
        'Control and Reliability Engineering, and at the colleges ' + c('ETI1110') + '.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>'
    + offer_table(R4172) +
    '<p>All three carry it at 3 credits; 45 contact hours is the convention for a 3-credit lecture. At FAMU-FSU it is '
    'one choice among the industrial engineering electives (students take one from the list), taken late in the '
    'degree; it ran earlier as Selected Topics EIN 4936 <em>Introduction to ISO 9000</em>, so older transcripts may '
    'carry that number. At USF it is an IMSE elective offered in summer. Neither source lists a prerequisite; '
    'expect senior standing in the major.</p>'
    '<h3>Which edition</h3>'
    '<p>Florida State&rsquo;s description names ISO 9001:2015. ' + a(LRQA, 'LRQA') + ' reported the revised ISO 9001 '
    'expected on 16 September 2026, with a three-year transition, so courses will move to the new edition over the '
    'next few years. The principles carry over; clause numbering and emphasis may shift.</p>'
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI assistants can draft procedures, audit checklists and a first pass at a quality manual, and can explain a '
    'clause. They also quote standards inaccurately and mix editions. Every clause reference must be checked against '
    'the purchased text, and an auditor&rsquo;s finding must rest on objective evidence, not on generated text. Follow '
    'your instructor&rsquo;s policy on AI use.</p>'
)
write('EIN4172', {
    'title': 'ISO 9000 (Quality Management Systems)',
    'html_content': html, 'credits': 3, 'contact_hours': 45,
    'prerequisites': ('None listed by USF or the FAMU-FSU College of Engineering; an upper-division industrial '
                      'engineering elective, so expect standing in the major. USF\'s version also covers ISO 14000.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'FAMU, FSU (the joint FAMU-FSU College of Engineering) and USF carry EIN4172 at 3 credits.',
        'hours_source': 'derived', 'derived_contact_hours': 45,
        'derivation': 'Florida convention: 45 hours for a 3-credit lecture.',
        'offerings': offs(R4172),
    },
})
