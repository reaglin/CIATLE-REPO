# -*- coding: utf-8 -*-
"""Batch 268: ETI1172 Introduction to Quality Assurance (Miami Dade College only).

    python scratchpad/b268_build.py      (run from Tools/)

Sources read 2026-12-02:
  www.mdc.edu/asa/documents/competencies/pdf/ETI1172%20Introduction%20to%20Quality%20Assurance.pdf
      (description and four competencies, updated Fall 2025; scratchpad/b268/eti1172.pdf)
  www3.mdc.edu/academics/programs/csg/AS_Biotechnology_csg.pdf  (Biotechnology A.S. 22027, 61 cr, effective Fall 2024:
      ETI 1172 in semester 6 with no pre/co-requisites listed; leads to the CCC in Biotechnology and the BS Biological
      Sciences - Biotechnology Concentration)
  www.mdc.edu/biotechnology/  (BS Biological Sciences - Biotechnology page)
  SCNS flat file (b267_look.py): ETI1172 MDC only, 3 cr, statewide title INTRODUCTION TO QUALITY ASSURANCE; ETI1110/
      ETI1110C/ETI2110 statewide PRINCIPLES OF QUALITY ASSURANCE (manufacturing quality) at many colleges.
  Outside links fetched and read (b267_grep.py): FDA CGMP regulations page, FDA Overview of Device Regulation (QMSR
      effective 2026-02-02, ISO 13485 by reference), FDA The Drug Development Process, USPTO Patent Basics, RAPS RAC,
      ASQ CQA (lists CPGP and CMDA), NOVA BIO 165 course description page.
      Not used: eCFR part 58 (blocks automated requests), Citrus BIOT 125 (TLS failure), ACC catalogue search (404).
"""
import sys

sys.path.insert(0, 'scratchpad')
from b262_common import li, ul, a, c, write, off  # noqa: E402

COMP = ('https://www.mdc.edu/asa/documents/competencies/pdf/'
        'ETI1172%20Introduction%20to%20Quality%20Assurance.pdf')
CSG = 'https://www3.mdc.edu/academics/programs/csg/AS_Biotechnology_csg.pdf'
BS = 'https://www.mdc.edu/biotechnology/'
CGMP = ('https://www.fda.gov/drugs/pharmaceutical-quality-resources/'
        'current-good-manufacturing-practice-cgmp-regulations')
DEV = ('https://www.fda.gov/medical-devices/device-advice-comprehensive-regulatory-assistance/'
       'overview-device-regulation')
DDP = 'https://www.fda.gov/patients/learn-about-drug-and-device-approvals/drug-development-process'
USPTO = 'https://www.uspto.gov/patents/basics'
RAC = 'https://www.raps.org/rac-credential'
CQA = 'https://www.asq.org/cert/quality-auditor'
NOVA = 'https://novaonline.nvcc.edu/Canvas_template/BIO/BIO165/Course-Prerequisites-Descriptions.htm'

html = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>Miami Dade College</em> offers '
    'ETI1172 in Florida&rsquo;s public colleges and universities. It publishes a short description and four course '
    'competencies. This guide sets out what the record shows and what a course of this kind commonly covers. Check '
    'the college&rsquo;s syllabus before relying on it.</div>'
    '<p><strong>ETI1172 Introduction to Quality Assurance</strong> (3 credits) is a course in Miami Dade College&rsquo;s '
    '<strong>Biotechnology A.S.</strong> (programme 22027, 61 credits), taken in the last semester alongside '
    'Microbiology and cell-culture methods (' + a(CSG, 'course sequence guide, effective Fall 2024') + '). In the '
    'college&rsquo;s words (' + a(COMP, 'course competencies, updated Fall 2025') + '):</p>'
    '<blockquote>&ldquo;This course describes the role and aspects of quality systems and Regulatory affairs in research '
    'laboratories, regulated companies, and firms that comply with voluntary standards. Topics include stages in '
    'development and submission of drugs and medical devices, patents legislation, and quality systems such as auditing, '
    'standard procedures, good manufacturing and laboratory practices.&rdquo;</blockquote>'
    '<h3>Not the manufacturing quality course</h3>'
    '<p>The title is shared with a different subject. About two dozen Florida institutions teach <em>Introduction to Quality '
    'Assurance</em> as ' + c('ETI1110') + ', ' + c('ETI1110C') + ' or ' + c('ETI2110') + ' (statewide <em>Principles of '
    'Quality Assurance</em>): quality in manufacturing, with statistical process control, sampling and inspection. '
    'ETI1172 is the <strong>life-sciences</strong> course: FDA regulation of drugs and medical devices, good manufacturing '
    'and laboratory practice, standard operating procedures, audits and regulatory submissions. Its statewide record is '
    'its own (<em>Introduction to Quality Assurance</em>), not the manufacturing one. A student should not expect one to '
    'stand in for the other.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>Miami Dade&rsquo;s four competencies, as the college states them:</p>'
    + li([
        '<strong>Foundations of regulatory affairs:</strong> analyse the role of regulatory bodies in drug and medical '
        'device approval; evaluate the effect of quality systems on compliance and product safety; interpret legislation '
        'on patents and intellectual property in the healthcare sector.',
        '<strong>Quality management in the laboratory:</strong> develop standard operating procedures (SOPs); conduct '
        'audits of compliance with good manufacturing practices (GMP); implement corrective actions from quality '
        'assessment findings.',
        '<strong>Development and submission:</strong> map the regulatory submission pathways for different kinds of '
        'medical products; identify the milestones in product development and the regulatory requirements at each; '
        'critique case studies of successful and failed submissions.',
        '<strong>Taking part in quality systems:</strong> collaborate on quality-improvement work in regulated settings; '
        'lead training on quality assurance and regulatory compliance; lead discussions of good practice in research and '
        'development.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>What a course of this kind commonly adds; whether Miami Dade does is for its syllabus to say.</p>'
    + li([
        'Distinguish quality assurance from quality control, and good laboratory practice (GLP) from GMP and good clinical '
        'practice (GCP).',
        'Write and review controlled documents and batch or laboratory records to good documentation practice '
        '(&ldquo;ALCOA&rdquo;: attributable, legible, contemporaneous, original, accurate).',
        'Explain change control, deviations and CAPA (corrective and preventive action), and validation of equipment, '
        'methods and processes.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>'
    + li([
        'Quality systems and regulatory affairs in research laboratories, FDA-regulated companies and firms following '
        'voluntary standards',
        'Stages of drug development and submission (discovery, preclinical, clinical, review, post-market) and of '
        'medical device classification and submission',
        'Patents and intellectual property in the healthcare and biotechnology sector',
        'Good manufacturing practice (GMP) and good laboratory practice (GLP)',
        'Standard operating procedures',
        'Auditing and corrective action',
    ]) +
    '<h3>Optional Topics</h3>'
    + li([
        'The regulations by number: 21 CFR parts 210&ndash;211 (drug CGMP), part 58 (GLP), part 820 (device quality '
        'system, now the Quality Management System Regulation built on ISO 13485), part 11 (electronic records)',
        'Voluntary standards: the ISO 9001 and ISO 13485 families, ICH quality guidelines',
        'Data integrity and document control',
        'Validation, change control, deviations and CAPA',
        'Inspections and FDA Form 483 observations',
    ]) +
    '<h2>Resources &amp; Tools</h2>'
    + ul([
        'FDA&rsquo;s own pages are the primary text for the regulations: ' + a(CGMP, 'Current Good Manufacturing '
        'Practice (CGMP) Regulations') + ', ' + a(DEV, 'Overview of Device Regulation') + ' and ' + a(DDP, 'The Drug '
        'Development Process') + '.',
        a(USPTO, 'USPTO Patent Basics') + ' for the patent part of the course.',
        'Copies of real SOPs, batch records and audit checklists; the course&rsquo;s competencies ask students to write '
        'and use them.',
    ]) +
    '<h2>Career Pathways</h2>'
    + ul([
        'Biological technicians (SOC 19-4021) and chemical technicians (SOC 19-4031) in biotechnology, pharmaceutical '
        'and medical device laboratories, the jobs Miami Dade&rsquo;s Biotechnology A.S. prepares for, where GMP and SOPs '
        'are daily work.',
        'Quality control and quality assurance associates, document control specialists and validation technicians in '
        'FDA-regulated manufacturing.',
        'Entry routes toward regulatory affairs specialist roles, usually after a bachelor&rsquo;s degree and experience.',
        'South Florida has medical device, pharmaceutical and life-sciences employers; check current openings for '
        'specific titles.',
    ]) +
    '<h2>Where to Learn More</h2>'
    '<h3>Miami Dade College</h3>'
    + ul([
        a(COMP, 'ETI1172 course competencies') + ' (description and competencies, updated Fall 2025).',
        a(CSG, 'Biotechnology A.S. course sequence guide') + ' (where the course sits in the programme).',
        a(BS, 'Biological Sciences &ndash; Biotechnology B.S.') + ', the bachelor&rsquo;s the A.S. leads to.',
    ]) +
    '<h3>In Florida under other numbers</h3>'
    + ul([
        c('ETI1110C') + ' and ' + c('ETI1110') + ' Introduction to Quality Assurance: the manufacturing quality course '
        '(different subject; see above).',
    ]) +
    '<h3>Similar courses outside Florida</h3>'
    + ul([
        a(NOVA, 'Northern Virginia Community College, BIO 165') + ': an introduction to the regulations and quality '
        'procedures of the biotechnology industry, &ldquo;the principles and practices used on a day-to-day basis in '
        'regulatory affairs and quality systems.&rdquo; A similar course, not an equivalent for transfer.',
    ]) +
    '<h3>Professional bodies</h3>'
    + ul([
        a(RAC, 'RAPS Regulatory Affairs Certification (RAC)') + ', the regulatory profession&rsquo;s credential '
        '(drugs or devices).',
        a(CQA, 'ASQ Certified Quality Auditor') + '; the same page lists ASQ&rsquo;s Pharmaceutical GMP Professional '
        '(CPGP) and Medical Device Auditor (CMDA). These need work experience; the course is a first step, not '
        'preparation for the exam on its own.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Position in the curriculum</h3>'
    '<p>Miami Dade lists no prerequisite or corequisite for ETI1172. In the full-time sequence it comes in the sixth '
    'semester, after Biotechnology Methods and Applications 1 and 2 (BSC 2426/2427 with labs), Intro to Bioscience '
    'Manufacturing (ETI 1040/1040L) and the Bioscience Internship (BSC 2943L), so students arrive having worked in a '
    'laboratory to SOPs. The A.S. also leads to a College Credit Certificate in Biotechnology and to Miami Dade&rsquo;s '
    'B.S. in Biological Sciences, Biotechnology Concentration.</p>'
    '<h3>Transfer</h3>'
    '<p>ETI1172 is an elective-level, career course. No other Florida public institution carries the number, so credit '
    'elsewhere is a matter for the receiving school; send the competencies document with any request.</p>'
    '<h3>The regulations change</h3>'
    '<p>FDA&rsquo;s device quality rule changed on 2 February 2026, when the Quality Management System Regulation, '
    'incorporating ISO 13485:2016, replaced the old Quality System Regulation in 21 CFR part 820. Older textbooks and '
    'slides still describe the earlier rule.</p>'
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI assistants can draft an SOP outline or summarise a guidance document, but regulated work requires that every '
    'controlled document be checked against the current regulation and approved by a person; citations to regulations '
    'and guidance that an assistant produces must be checked at the source. Data-integrity rules apply to any record an '
    'AI tool touches. Follow your instructor&rsquo;s policy.</p>'
)

write('ETI1172', {
    'title': 'Introduction to Quality Assurance (Biotechnology: Quality Systems and Regulatory Affairs)',
    'html_content': html,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': None,
    'version': '1.0',
    'offering_notes': {
        'summary': 'Only Miami Dade College carries ETI1172, at 3 credits, in its Biotechnology A.S.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': 'Florida convention: 45 hours for a 3-credit lecture; no laboratory is listed.',
        'offerings': [
            off('MDC', 'Miami Dade College', 'Introduction to Quality Assurance', 3,
                'Biotechnology A.S., semester 6; no prerequisites listed.'),
        ],
    },
})
