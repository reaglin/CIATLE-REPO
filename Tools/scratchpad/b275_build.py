# -*- coding: utf-8 -*-
"""Batch 275: ETI1720C, ETI1700, ETI2420, EIN4451, ETI1100, ETI1117, ETI2110C, ETI2111C, ETI3173C, ETI1180C
(scheduled request check).

    python scratchpad/b275_build.py      (run from Tools/)

Sources read 2026-12-02:
  SCNS flat file (b270_look.py): ETI1720C CF 3 (eff. 2008-04-04); ETI1700 NFC 3 (eff. 2017-07-01); ETI2420 VC 3
      (eff. 2019-08-01); EIN4451 FIU 3 (2007), USF 3 (2022, "Statistical Methods of Lean Six Sigma"), UF 3 (2023);
      ETI1100 SPC 3 (2019-09-10); ETI1117 CF 3 (2006); ETI2110C FAMU 3 and ETI2111C FAMU 4 (both 1991-09-01);
      ETI3173C SFC 3 (eff. 2026-07-27); ETI1180C KU (Keiser, private) 4 (2024-11-18). No public twin carries
      ETI1180 or ETI1180C.
  docs/All_StatewideInventory.xlsx (b271_inv.py): descriptions, prerequisites, outcomes and texts.
  CampusAnswers mirror of the CF and Santa Fe catalogues (campusanswers.org/cf/courses/eti1720c, eti1117;
      /santafe/courses/eti3173c): current descriptions, 3 credits / 3 hours each, CF programmes, SF prerequisites
      MAC1105 and STA2023. The catalogues' own course pages render only their titles to a script.
  Santa Fe programme pages 5250 (Industrial Biotechnology B.A.S., no longer accepting applications, teach-out)
      and 3621 (Biotechnology Laboratory Technology A.S.).
  Valencia 2026-27 ETI page: ETI 2420 Manufacturing Materials and Processes, 3 cr, 3 contact, 0 lab.
  SPC courses.spcollege.edu/description/ETI-1100/expopup: description, no credits or hours shown.
  NFC 2026-27 catalogue PDF: ETI 1700 not found in its readable text (b260_pdf.py).
  UF catalog.ufl.edu/UGRD/courses/industrial_and_systems_engineering/ (EIN 4451) and the Fall 2025 syllabus.
  Links and O*NET (b274_links.py): OSHA 1910 and outreach; BCSP; USF SCORE; ASQ CQT, CQI, CSSGB, CRE; NIST/SEMATECH
      handbook ch. 6; MIT OCW 2.854, 2.830J, 3.091; eCFR 21 CFR 820 and 211; ICH quality guidelines; lean.org.
      O*NET 2025 medians, 2025-35 outlooks as quoted below.
"""
import sys

sys.path.insert(0, 'scratchpad')
from b262_common import li, ul, a, c, write, table  # noqa: E402

ON = 'https://www.onetonline.org/link/summary/'
OSHA1910 = 'https://www.osha.gov/laws-regs/regulations/standardnumber/1910'
OUTREACH = 'https://www.osha.gov/training/outreach'
BCSP = 'https://www.bcsp.org/'
USF_SCORE = 'https://www.usfsafetyflorida.com/'
ASQ = 'https://www.asq.org/cert/'
NIST_SPC = 'https://www.itl.nist.gov/div898/handbook/pmc/pmc.htm'
MIT_MFGSYS = 'https://ocw.mit.edu/courses/2-854-introduction-to-manufacturing-systems-fall-2016/'
MIT_CTRL = 'https://ocw.mit.edu/courses/2-830j-control-of-manufacturing-processes-sma-6303-spring-2008/'
MIT_MAT = 'https://ocw.mit.edu/courses/3-091-introduction-to-solid-state-chemistry-fall-2018/'
CFR820 = 'https://www.ecfr.gov/current/title-21/chapter-I/subchapter-H/part-820'
CFR211 = 'https://www.ecfr.gov/current/title-21/chapter-I/subchapter-C/part-211'
ICH = 'https://www.ich.org/page/quality-guidelines'
LEI = 'https://www.lean.org/'
CF_CAT = 'https://catalog.cf.edu/'
NFC_CAT = 'https://www.nfc.edu/admissions/catalog-and-schedule/index.php'
VC_ETI = 'https://catalog.valenciacollege.edu/coursedescriptions/coursesoffered/eti/'
SPC_1100 = 'https://courses.spcollege.edu/description/ETI-1100/expopup'
UF_ISE = 'https://catalog.ufl.edu/UGRD/courses/industrial_and_systems_engineering/'
SF_3173 = 'https://catalog.sfcollege.edu/preview_course_nopop.php?catoid=28&coid=29643'
SF_BAS = 'https://www.sfcollege.edu/academics/programs/5250.html'
SF_AS = 'https://www.sfcollege.edu/academics/programs/3621.html'
FAMU_CAT = 'https://catalog.famu.edu/'


def onet(soc, name, text):
    return '%s (O*NET %s): %s' % (name, a(ON + soc, soc[:7] if soc.endswith('.00') else soc), text)


def note(text, title='One college.'):
    return '<div class="alert alert-info"><strong>%s</strong> %s</div>' % (title, text)


def box(text, title='Limited information.'):
    return '<div class="alert alert-warning"><strong>%s</strong> %s</div>' % (title, text)


def ai(text):
    return '<h2>AI Integration (Optional)</h2><p>' + text + ' Follow your instructor&rsquo;s policy on AI use.</p>'


def otable(rows):
    return table(['Institution', 'Its title', 'Credits', 'Contact hours'], rows)


SAFETY_SPEC = onet('19-5011.00', 'Occupational health and safety specialists', 'median $90,150 (2025); much faster than '
                   'average growth (7% or more) to 2035. Usually a bachelor&rsquo;s degree.')
SAFETY_TECH = onet('19-5012.00', 'Occupational health and safety technicians', 'median $61,560 (2025); much faster '
                   'than average growth (7% or more) to 2035.')
SAFETY_ENG = onet('17-2111.00', 'Health and safety engineers', 'median $115,160 (2025); faster than average growth '
                  '(5&ndash;6%) to 2035.')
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
MECH = onet('49-9041.00', 'Industrial machinery mechanics', 'median $64,520 (2025); much faster than average growth '
            '(7% or more) to 2035.')
MACHINIST = onet('51-4041.00', 'Machinists', 'median $58,750 (2025); slower than average growth (1&ndash;2%) to 2035.')
MATENG = onet('17-2131.00', 'Materials engineers', 'median $112,860 (2025); much faster than average growth (7% or more) '
              'to 2035; a bachelor&rsquo;s degree in engineering.')
BIOTECH = onet('19-4021.00', 'Biological technicians', 'median $57,510 (2025); much faster than average growth (7% or '
               'more) to 2035.')
REGAFF = onet('13-1041.07', 'Regulatory affairs specialists', 'median $80,730 (2025); average growth (3&ndash;4%) to '
              '2035.')

SAFETY_TWINS = ('Industrial safety is taught in Florida under several numbers: ' + c('ETI1701') + ' Industrial Safety '
                '(the most widely offered), ' + c('ETI1710') + ' Occupational Safety, ' + c('ETI1700') + ' (North Florida '
                'College) and ' + c('ETI1720C') + ' (College of Central Florida).')
QA_TWINS = ('Introductory quality courses in Florida: ' + c('ETI1110') + ' and ' + c('ETI2110') + ' Introduction to '
            'Quality Assurance, ' + c('ETI1110C') + ', ' + c('ETI1172') + ' (biotechnology quality systems), ' +
            c('ETI1117') + ' Introduction to Quality Control, ' + c('ETI1100') + ' Statistical Process Control and ' +
            c('ETI1622') + ' Concepts of Lean and Six Sigma.')
H45 = ('3 credits of lecture, 45 contact hours over a 15-week term')

# ================================================================ ETI1720C
html = (
    '<h2>Course Description</h2>' +
    note('Only the College of Central Florida (CF, Ocala) carries ETI1720C in Florida&rsquo;s public colleges and '
         'universities. The same subject is taught elsewhere as ' + c('ETI1701') + ' and ' + c('ETI1710') + '.') +
    '<p>CF&rsquo;s catalogue describes the course this way: &ldquo;This course addresses topics in industrial safety to '
    'improve worker safety awareness knowledge through use of the 29 CFR 1910 (General Industry Regulations) and '
    'Occupational Safety and Health Act websites. Upon completing this course, a worker will be able to recognize '
    'safety hazards, recommend strategies for compliance and cite provisions in 29 CFR. Additionally, this course will '
    'provide the necessary foundation to enter the area of analysis and design of safety programs in industry.&rdquo;</p>'
    '<p>It is a regulations-first course: students learn to find their way through OSHA&rsquo;s general industry '
    'standards and use them to judge real workplaces. CF places it in its Engineering Technology Support Specialist and '
    'Mechatronics college credit certificates. CF lists it at 3 credits and 3 hours a week; despite the '
    '<code>C</code> in the number, no separate laboratory hours are listed.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From CF&rsquo;s description and its statewide course record:'
    '</p>' + li([
        'Recognise safety hazards in an industrial workplace and take or recommend corrective action.',
        'Locate and cite the provisions of 29 CFR 1910 that apply to a hazard.',
        'Recommend strategies for compliance with the Occupational Safety and Health Act.',
        'Give accurate information about Florida&rsquo;s workers&rsquo; compensation law.',
        'Recommend procedures that prevent an unsafe condition or violation from recurring.',
        'Describe how a safety programme for an industrial site is analysed and designed.',
    ]) + '<h3>Optional Outcomes</h3><p>What a course of this kind commonly adds; check the syllabus:</p>' + li([
        'Select personal protective equipment from a hazard assessment.',
        'Explain lockout/tagout, machine guarding, confined-space and hazard-communication requirements.',
        'Investigate an incident and write it up for the OSHA 300 log.',
        'Earn an OSHA 10-hour general industry card, where the instructor is an authorised outreach trainer.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'The Occupational Safety and Health Act and OSHA', 'Navigating 29 CFR 1910, the general industry standards',
        'Hazard recognition and corrective action', 'Compliance strategies and inspections',
        'Florida workers&rsquo; compensation', 'Analysis and design of an industrial safety programme']) +
    '<h3>Optional Topics</h3>' + li([
        'Walking and working surfaces; exits and emergency plans', 'Hazard communication and safety data sheets',
        'Lockout/tagout and machine guarding', 'Electrical safety', 'Personal protective equipment',
        'Recordkeeping and incident investigation']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'CF&rsquo;s statewide record lists J. J. Keller&rsquo;s <em>Official OSHA Safety Handbook</em> (ISBN '
        '1-59042-078-0); check the bookstore for the current edition.',
        a(OSHA1910, 'OSHA&rsquo;s 29 CFR 1910 general industry standards') + ', the course&rsquo;s main reference.',
        'OSHA&rsquo;s ' + a(OUTREACH, 'Outreach Training Program') + ' (the 10- and 30-hour cards).',
    ]) +
    '<h2>Career Pathways</h2>' + ul([SAFETY_TECH, SAFETY_SPEC, IETECH, MECH,
                                     'In Marion County and Central Florida: distribution centres along I-75, '
                                     'manufacturing plants and utilities expect technicians to work under OSHA rules '
                                     'and often to serve on safety committees.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(CF_CAT, 'CF&rsquo;s college catalogue') + ' (search ETI1720C).',
        'In Florida: ' + SAFETY_TWINS,
        'Free help in Florida: ' + a(USF_SCORE, 'the University of South Florida&rsquo;s occupational safety and health '
                                              'programmes') + ', which include an OSHA Training Institute Education '
        'Center.',
        'Professional certification later on: the ' + a(BCSP, 'Board of Certified Safety Professionals') +
        ' (Occupational Hygiene and Safety Technician, Associate Safety Professional).',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['College of Central Florida', 'Industrial Safety', '3', '3 a week (45 a term)']]) +
    '<p>CF lists 3 credits and 3 hours a week, 45 hours over a 15-week term. No prerequisite is listed.</p>'
    '<h3>Transfer</h3><p>An occupational (A.S. and certificate) course. Because the number is CF&rsquo;s alone, another '
    'college will compare it with its own ' + c('ETI1701') + ' or ' + c('ETI1710') + ' by content; keep the '
    'syllabus.</p>' +
    ai('A chatbot can point you toward the right part of 29 CFR 1910, but it can also quote a paragraph number that '
       'does not exist or a rule that has changed. Always confirm the citation on OSHA&rsquo;s own site before you put '
       'it in a report.'))
write('ETI1720C', {'title': 'Industrial Safety', 'html_content': html, 'credits': 3, 'contact_hours': 45,
                   'prerequisites': 'None listed. College of Central Florida only. 3 credits, 3 hours a week.',
                   'version': '1.0'})

# ================================================================ ETI1700
html = (
    '<h2>Course Description</h2>' +
    box('Only <em>North Florida College</em> (Madison) carries ETI1700 in Florida&rsquo;s public colleges and '
        'universities, and the course could not be found in the readable text of its 2026&ndash;27 catalogue. The '
        'description and outcomes below come from North Florida&rsquo;s statewide course record. Check with the college '
        'that the course is being taught, and read its syllabus, before relying on the rest.') +
    '<p>North Florida&rsquo;s record describes the course as one that &ldquo;focuses on the theories and principles of '
    'occupational safety and health, in a practical and useful real world job-related setting. Major topics include '
    'Occupational Safety and Health Administration (OSHA) compliance, safety standards, code enforcement, ergonomics '
    'and mechanical hazards, industrial hygiene, radiation, noise, emergencies and environmental safety.&rdquo;</p>'
    '<p>That description is the one several Florida colleges (Chipola and Daytona State among them) use for ' + c('ETI1701') + ' Industrial '
    'Safety, and the outcomes follow the safety standards that manufacturing technician credentials test. In practice '
    'it is the same course under a different number.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From North Florida&rsquo;s statewide course record:</p>' + li([
        'Communicate new or revised safety procedures and keep co-workers up to date on safety guidelines.',
        'Select, put on and maintain the right personal protective equipment, and follow posted safety rules.',
        'Follow the safety laws and regulations that apply, including OSHA&rsquo;s.',
        'Keep the work area clean and safe; report unsafe conditions; locate exits and alarms; use the right '
        'fire-fighting procedure.',
        'Recognise when a machine or process should be stopped to investigate or correct a hazard.',
        'Explain regulatory fines and the requirement for corrective action.',
        'Follow the rules for incident investigation and reporting.',
        'Identify, handle, monitor and measure hazardous materials safely.',
    ]) + '<h3>Optional Outcomes</h3><p>What a course of this kind commonly adds; check the syllabus:</p>' + li([
        'Apply lockout/tagout to isolate a machine before work.',
        'Use safety data sheets and labels under hazard communication.',
        'Earn an OSHA 10-hour general industry card, where the instructor is an authorised outreach trainer.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'OSHA compliance, standards and code enforcement', 'Personal protective equipment', 'Ergonomics and mechanical '
        'hazards', 'Industrial hygiene, radiation and noise', 'Fire and emergencies', 'Environmental safety and '
        'hazardous materials', 'Incident investigation and reporting']) +
    '<h3>Optional Topics</h3>' + li(['Electrical hazards', 'Lockout/tagout', 'Walking and working surfaces, falls and '
                                     'lifting']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'No text is listed in the record; check the college bookstore.',
        a(OSHA1910, 'OSHA&rsquo;s 29 CFR 1910 general industry standards') + '.',
        'OSHA&rsquo;s ' + a(OUTREACH, 'Outreach Training Program') + '.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([SAFETY_TECH, MECH, IETECH,
                                     'In North Florida&rsquo;s rural counties: timber and wood products, food '
                                     'processing, utilities and state facilities employ workers who must meet OSHA '
                                     'rules; a safety course is a common first step for production and maintenance '
                                     'work.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(NFC_CAT, 'North Florida College&rsquo;s catalogue and schedule') + '.',
        'In Florida: ' + SAFETY_TWINS + ' The ' + c('ETI1701') + ' guide describes the widely taught version in more '
        'detail.',
        'Free help in Florida: ' + a(USF_SCORE, 'the University of South Florida&rsquo;s occupational safety and health '
                                              'programmes') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['North Florida College', 'Industrial Safety', '3', 'not published (45 derived)']]) +
    '<p>North Florida&rsquo;s record gives 3 credits. No hours are published; a 3-credit lecture course is normally 45 '
    'contact hours. No prerequisite is listed.</p>' +
    ai('AI tools can explain a safety rule in plain words or quiz you on hazard symbols. They do not replace the '
       'employer&rsquo;s procedure or the standard itself; when the two disagree, the written procedure and OSHA win.'))
write('ETI1700', {'title': 'Industrial Safety', 'html_content': html, 'credits': 3, 'contact_hours': 45,
                  'prerequisites': 'None listed. North Florida College only; not found in its 2026-27 catalogue, so '
                                   'confirm the course is offered. 3 credits; hours not published (45 derived).',
                  'version': '1.0'})

# ================================================================ ETI2420
html = (
    '<h2>Course Description</h2>' +
    note('Only Valencia College carries ETI2420 in Florida&rsquo;s public colleges and universities. Valencia&rsquo;s '
         'catalogue titles it <em>Manufacturing Materials and Processes</em>; the statewide record reads '
         '<em>Manufacturing Processes and Materials</em>. They are the same course. Other colleges teach the subject as '
         + c('ETI1420') + ' and ' + c('ETI1420C') + '.') +
    '<p>Valencia&rsquo;s 2026&ndash;27 catalogue describes it this way: &ldquo;This course provides coverage of the '
    'characteristics, fundamentals, and manufacturing properties of materials, including metal alloys, polymers, '
    'ceramics, and composites. Metal casting, shaping, and forming processes are covered along with the machines needed '
    'for manufacturing.&rdquo;</p>'
    '<p>It is a survey for manufacturing technicians: what each family of materials is like, why a designer chooses one, '
    'and the processes and machines that turn it into parts. It is lecture only (3 class hours, no laboratory) and has '
    'no prerequisite listed.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From Valencia&rsquo;s description:</p>' + li([
        'Describe the characteristics and manufacturing properties of metal alloys, polymers, ceramics and composites.',
        'Relate a material&rsquo;s properties to how it can be processed and where it is used.',
        'Explain metal casting processes.',
        'Explain shaping and forming processes for metals and other materials.',
        'Identify the machines used for each process.',
    ]) + '<h3>Optional Outcomes</h3><p>What a course of this kind commonly adds; check the syllabus:</p>' + li([
        'Read a stress&ndash;strain curve and define strength, hardness, ductility and toughness.',
        'Describe heat treatment and how it changes a steel.',
        'Compare material removal (machining), joining (welding) and additive manufacturing with casting and forming.',
        'Choose a material and process for a simple part on cost, quantity and performance.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Material properties and how they are tested', 'Metals and alloys, ferrous and non-ferrous', 'Polymers',
        'Ceramics', 'Composites', 'Casting', 'Shaping and forming (rolling, forging, extrusion, drawing, sheet metal)',
        'Manufacturing machines']) +
    '<h3>Optional Topics</h3>' + li(['Heat treatment', 'Machining', 'Joining', 'Additive manufacturing',
                                     'Material and process selection']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'A manufacturing processes text such as Kalpakjian and Schmid, <em>Manufacturing Engineering and '
        'Technology</em>, or Groover, <em>Fundamentals of Modern Manufacturing</em>; check Valencia&rsquo;s bookstore.',
        'Free and deeper: ' + a(MIT_MAT, 'MIT OpenCourseWare 3.091 Introduction to Solid-State Chemistry') + ' (why '
        'materials behave as they do).',
    ]) +
    '<h2>Career Pathways</h2>' + ul([IETECH, MACHINIST, INSPECT, MATENG,
                                     'In Central Florida: aerospace and defence suppliers, simulation hardware, '
                                     'medical-device makers and the Osceola semiconductor cluster all hire technicians '
                                     'who understand materials and processes.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(VC_ETI, 'Valencia&rsquo;s ETI course descriptions') + ' (ETI 2420 is listed there).',
        'In Florida: ' + c('ETI1420') + ' and ' + c('ETI1420C') + ' Manufacturing Processes and Materials; ' +
        c('ETI2411') + ' Manufacturing Process; ' + c('EIN3390') + ' Manufacturing Processes (university level).',
        'Free and open: ' + a(MIT_MFGSYS, 'MIT OpenCourseWare 2.854 Introduction to Manufacturing Systems') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Valencia College', 'Manufacturing Materials and Processes', '3', '3 class a week, no lab (45 a term)']]) +
    '<p>Valencia lists 3 contact hours and no laboratory, 45 hours over a 15-week term. No prerequisite.</p>' +
    ai('A chatbot can explain why aluminium is hard to weld or compare sand casting with die casting. It will also '
       'state property values with false precision; take numbers from a data sheet or handbook, not from the chat.'))
write('ETI2420', {'title': 'Manufacturing Processes and Materials', 'html_content': html, 'credits': 3,
                  'contact_hours': 45,
                  'prerequisites': 'None listed. Valencia College only (titled Manufacturing Materials and Processes). '
                                   '3 class hours a week, no laboratory.',
                  'version': '1.0'})

# ================================================================ EIN4451
html = (
    '<h2>Course Description</h2>' +
    '<div class="alert alert-info"><strong>Two subjects under one number.</strong> Three Florida universities carry '
    'EIN4451. The University of Florida and Florida International University teach <em>Lean Production Systems</em>, '
    'an industrial engineering course in designing and controlling lean manufacturing systems. The University of South '
    'Florida teaches <em>Statistical Methods of Lean Six Sigma</em>, which centres on Six Sigma&rsquo;s DMAIC method '
    'and its statistical tools. This guide covers both; check which one your university teaches.</div>'
    '<h3>Lean Production Systems (UF, FIU)</h3>'
    '<p>UF&rsquo;s catalogue: &ldquo;Design of flow line, cellular and flexible manufacturing systems. Design and '
    'control of lean manufacturing systems. Continuous improvement, small lot production, setup-time reduction, '
    'equipment improvement and maintenance. Principles and control of push and pull manufacturing systems. Production '
    'planning and operations scheduling.&rdquo; FIU&rsquo;s record says much the same and adds Six Sigma. Both '
    'universities teach it as a quantitative course: students model, analyse and optimise production systems, and '
    'both list Askin and Goldberg&rsquo;s <em>Design and Analysis of Lean Production Systems</em>.</p>'
    '<h3>Statistical Methods of Lean Six Sigma (USF)</h3>'
    '<p>USF&rsquo;s record: &ldquo;The course introduces the field of Lean and Six Sigma and emphasizes the statistical '
    'tools used by them. The class delves in detail into the tools and methodologies that comprise the field and '
    'establishes their impact on the continuous improvements of business and organizational processes.&rdquo; Its '
    'topics run from the Toyota Production System and value stream mapping through the seven basic quality tools, '
    'FMEA, process capability and the theory of constraints to change management and case studies.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>Common to all three versions:</p>' + li([
        'Explain the principles of lean production and how they differ from mass production.',
        'Identify the types of waste and the lean tools used to remove them.',
        'Map a value stream and find improvement opportunities in it.',
        'Explain continuous improvement and Six Sigma.',
    ]) + '<h3>Optional Outcomes</h3><p>Lean Production Systems (UF, FIU):</p>' + li([
        'Design flow-line, cellular and flexible manufacturing systems.',
        'Analyse small-lot production and set-up time reduction quantitatively.',
        'Model and control push and pull (kanban) systems.',
        'Formulate aggregate production planning and scheduling problems, including linear and mixed-integer models, '
        'and explain MRP and MRP II.',
    ]) + '<p>Statistical Methods of Lean Six Sigma (USF):</p>' + li([
        'Apply the DMAIC process to an improvement project.',
        'Use the seven basic quality tools, cause-and-effect matrices and FMEA.',
        'Calculate and interpret process capability.',
        'Apply statistical tools to evaluate proposed solutions.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'History of manufacturing and of the Toyota Production System', 'Lean principles and waste',
        'Value stream mapping', 'Continuous improvement and Six Sigma']) +
    '<h3>Optional Topics</h3><p>UF and FIU:</p>' + li([
        'Flow lines, group technology, cellular and flexible manufacturing', 'Small-lot production and set-up time '
        'reduction', 'Pull control: kanban; push systems', 'Equipment improvement and maintenance',
        'Aggregate production planning; MRP, MRP II and ERP', 'Operations scheduling']) + '<p>USF:</p>' + li([
        'DMAIC', 'The seven basic quality tools', 'Theory of constraints', 'Quality function deployment',
        'FMEA and the five whys', 'Process capability', 'Lean management systems and change management']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'UF and FIU: Askin and Goldberg, <em>Design and Analysis of Lean Production Systems</em> (Wiley). UF sections '
        'have also used Womack, Jones and Roos, <em>The Machine That Changed the World</em>.',
        'USF: Pande, Neuman and Cavanagh, <em>The Six Sigma Way</em> (McGraw-Hill, ISBN 978-0-07-149732-9).',
        'Software: a spreadsheet and a linear-programming solver; a statistics package for the USF version.',
        'The ' + a(LEI, 'Lean Enterprise Institute') + ' publishes free introductions to lean thinking.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([IE, MFGENG, QCMGR,
                                     'ASQ&rsquo;s ' + a(ASQ + 'six-sigma-green-belt', 'Six Sigma Green Belt') +
                                     ' certification is the usual next credential for engineers who lead improvement '
                                     'projects.',
                                     'In Florida: aerospace, medical devices, health systems, distribution and theme '
                                     'parks all employ industrial engineers in continuous-improvement roles.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(UF_ISE, 'UF&rsquo;s industrial and systems engineering course list') + ' (EIN 4451 with its prerequisites).',
        'In Florida: ' + c('ETI1622') + ' Concepts of Lean and Six Sigma is the technician-level course; ' +
        c('ESI3312') + ' is UF&rsquo;s operations research prerequisite.',
        'Free and open: ' + a(MIT_MFGSYS, 'MIT OpenCourseWare 2.854 Introduction to Manufacturing Systems') +
        ' (queues, inventory and factory planning) and the ' + a(NIST_SPC, 'NIST/SEMATECH handbook on process '
                                                                         'monitoring and control') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['University of Florida', 'Lean Production Systems', '3', '45'],
            ['Florida International University', 'Lean Production Systems', '3', '45'],
            ['University of South Florida', 'Statistical Methods of Lean Six Sigma', '3', '45']]) +
    '<p>All three carry it at 3 credits of lecture, 45 contact hours over a semester.</p>'
    '<h3>Prerequisites</h3><ul><li><strong>UF:</strong> ESI 3312 Operations Research I and ESI 3215C Data Analysis '
    'for Industrial Applications, each with a C (UF&rsquo;s Fall 2025 syllabus also accepts STA 4321 for the '
    'statistics course).</li><li><strong>FIU:</strong> its statewide record lists ESI 3321 and EIN 3235; check '
    'FIU&rsquo;s catalogue for the current wording.</li><li><strong>USF:</strong> none listed.</li></ul>'
    '<h3>Transfer</h3><p>Because the two subjects share a number, a student moving between USF and UF or FIU should '
    'expect the receiving department to compare syllabi rather than accept the number on sight.</p>' +
    ai('AI tools can build a first value stream map from a process description or check a capability calculation. They '
       'cannot see the shop floor, and lean depends on going to see. Use them for the arithmetic and the write-up; '
       'gather the data yourself.'))
write('EIN4451', {'title': 'Lean Production Systems', 'html_content': html, 'credits': 3, 'contact_hours': 45,
                  'prerequisites': 'Varies. UF: ESI 3312 and ESI 3215C, each with a C. FIU: ESI 3321 and EIN 3235 per '
                                   'its statewide record. USF (Statistical Methods of Lean Six Sigma): none listed.',
                  'version': '1.0'})

# ================================================================ ETI1100
html = (
    '<h2>Course Description</h2>' +
    note('Only St. Petersburg College (SPC) carries ETI1100 in Florida&rsquo;s public colleges and universities. Other '
         'colleges teach statistical process control inside their quality courses, such as ' + c('ETI1110') + ' and ' +
         c('ETI2110') + '.') +
    '<p>SPC&rsquo;s course description: &ldquo;This course will present students with the theories and methods of modern '
    'quality control techniques. Students will be introduced to the importance of Statistical Process Controls (SPC) in '
    'controlling and improving the production process and emphasis is placed on the practical knowledge of using '
    'statistical methods for analysis. Topics will include process capability, control charts, acceptance sampling, '
    'principles and theories of process improvement.&rdquo;</p>'
    '<p>Statistical process control is how a plant tells normal variation from a process that has changed: samples are '
    'measured, plotted on control charts and compared with limits calculated from the process itself. The course is '
    'practical rather than mathematical, and no prerequisite is listed.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>SPC&rsquo;s outcomes, from its statewide course record:</p>' +
    li([
        'Explain the philosophy and basic concepts of quality improvement.',
        'Illustrate the methods of statistical process control.',
        'Interpret control charts.',
    ]) + '<h3>Optional Outcomes</h3><p>What the description&rsquo;s topics imply; check the syllabus:</p>' + li([
        'Construct X-bar and R, individuals, p and c charts and calculate their limits.',
        'Recognise out-of-control signals using standard run rules.',
        'Calculate Cp and Cpk and explain what they say about a process.',
        'Choose a single sampling plan and explain producer&rsquo;s and consumer&rsquo;s risk.',
        'Use Pareto charts, histograms and cause-and-effect diagrams to direct improvement.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Quality improvement philosophy', 'Variation: common and special causes', 'Control charts for variables and '
        'attributes', 'Process capability', 'Acceptance sampling', 'Principles and theories of process improvement']) +
    '<h3>Optional Topics</h3>' + li(['Measurement system analysis', 'The seven basic quality tools', 'Six Sigma and '
                                     'DMAIC']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'No text is listed in SPC&rsquo;s record; check the bookstore.',
        'Free and authoritative: the ' + a(NIST_SPC, 'NIST/SEMATECH e-Handbook, chapter 6, Process or Product '
                                                       'Monitoring and Control') + ' (control charts, capability, '
        'acceptance sampling).',
        'A spreadsheet or statistics package for charting.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([INSPECT, QCA, IETECH,
                                     'ASQ&rsquo;s ' + a(ASQ + 'quality-technician', 'Certified Quality Technician') +
                                     ' and ' + a(ASQ + 'quality-inspector', 'Certified Quality Inspector') +
                                     ' examinations both test control charts and capability.',
                                     'In the Tampa Bay area: medical-device, aerospace and electronics manufacturers '
                                     'run SPC on their production lines.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(SPC_1100, 'SPC&rsquo;s course description for ETI 1100') + '.',
        'In Florida: ' + QA_TWINS,
        'Free and deeper: ' + a(MIT_CTRL, 'MIT OpenCourseWare 2.830J Control of Manufacturing Processes') +
        ' (graduate level).',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['St. Petersburg College', 'Statistical Process Control', '3', 'not published (45 derived)']]) +
    '<p>SPC&rsquo;s record gives 3 credits; its course page does not show hours. A 3-credit lecture course is normally '
    '45 contact hours. No prerequisite is listed, but comfort with basic algebra and averages helps.</p>' +
    ai('AI tools and spreadsheets will draw a control chart in seconds. The skill this course teaches is deciding '
       'whether a point means anything and what to do about it; let the software do the plotting and do the judging '
       'yourself.'))
write('ETI1100', {'title': 'Statistical Process Control', 'html_content': html, 'credits': 3, 'contact_hours': 45,
                  'prerequisites': 'None listed. St. Petersburg College only. 3 credits; hours not published (45 '
                                   'derived).',
                  'version': '1.0'})

# ================================================================ ETI1117
html = (
    '<h2>Course Description</h2>' +
    note('Only the College of Central Florida (CF, Ocala) carries ETI1117 in Florida&rsquo;s public colleges and '
         'universities.') +
    '<p>CF&rsquo;s catalogue describes it this way: &ldquo;This course will provide a fundamental, yet comprehensive, '
    'state-of-the-art exploration of quality control and continuous improvement &mdash; covering not only the principles '
    'and practices but also the tools and techniques used in day-to-day quality operations. It presents tools and '
    'techniques of statistical process control, benchmarking, Quality Function Deployment, experimental design, '
    'Taguchi&rsquo;s quality engineering, activity-based costing, and quality strategic planning. It also presents '
    'sufficient theory to ensure a solid understanding of basic concepts, and it reduces mathematical techniques to '
    'simple mathematics or reduces them in the form of tables and charts.&rdquo;</p>'
    '<p>CF places it in its Supply Chain Management A.S. and its Engineering Technology Support Specialist certificate. '
    'An older statewide record described a different emphasis (quality and reliability programmes, manufacturing '
    'processes, welding, machining and inspection); the catalogue description above is the current one.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From CF&rsquo;s description:</p>' + li([
        'Explain the principles and practices of quality control and continuous improvement.',
        'Apply statistical process control tools to day-to-day quality operations.',
        'Describe benchmarking and quality function deployment.',
        'Explain the purpose of experimental design and Taguchi&rsquo;s quality engineering.',
        'Describe activity-based costing and the cost of quality.',
        'Explain quality strategic planning.',
    ]) + '<h3>Optional Outcomes</h3><p>What a course of this kind commonly adds; check the syllabus:</p>' + li([
        'Use the seven basic quality tools.',
        'Explain the ISO 9001 quality management standard.',
        'Compare the approaches of Deming, Juran and Crosby.',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Quality control and continuous improvement', 'Statistical process control', 'Benchmarking',
        'Quality function deployment', 'Experimental design', 'Taguchi methods', 'Activity-based costing',
        'Quality strategic planning']) +
    '<h3>Optional Topics</h3>' + li(['ISO 9001', 'Supplier quality', 'Quality leaders and their philosophies']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'No text is listed; check CF&rsquo;s bookstore.',
        'Free: the ' + a(NIST_SPC, 'NIST/SEMATECH e-Handbook, chapter 6') + ' for control charts and capability.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([INSPECT, QCA, IETECH,
                                     'ASQ&rsquo;s ' + a(ASQ + 'quality-technician', 'Certified Quality Technician') +
                                     ' is a natural next credential.',
                                     'In Marion County: the distribution and manufacturing employers along I-75 need '
                                     'quality and supply-chain staff who can read process data.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(CF_CAT, 'CF&rsquo;s college catalogue') + ' (search ETI1117).',
        'In Florida: ' + QA_TWINS,
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['College of Central Florida', 'Introduction to Quality Control', '3', '3 a week (45 a term)']]) +
    '<p>CF lists 3 credits and 3 hours a week, 45 hours over a 15-week term. No prerequisite is listed.</p>' +
    ai('A chatbot can explain what a Taguchi loss function is or set up a simple experiment. It cannot tell you whether '
       'your data are any good; check how they were collected before trusting any analysis of them.'))
write('ETI1117', {'title': 'Introduction to Quality Control', 'html_content': html, 'credits': 3, 'contact_hours': 45,
                  'prerequisites': 'None listed. College of Central Florida only. 3 credits, 3 hours a week.',
                  'version': '1.0'})

# ================================================================ ETI2110C / ETI2111C (FAMU)
FAMU_BOX = ('Only <em>Florida A&amp;M University</em> (FAMU) carries {id} in Florida&rsquo;s public colleges and '
            'universities. Its statewide record has listed the number since 1991 with only a title and credits, and it '
            'carries a 2005 note that the course was not then in FAMU&rsquo;s catalogue. No description, syllabus or '
            'recent offering could be found. This guide sets out what the record shows and what a course of this kind '
            'commonly covers. Ask FAMU whether it is still taught before relying on it.')


def famu(cid, title, credits, hours, part):
    second = part == 2
    body = (
        '<h2>Course Description</h2>' + box(FAMU_BOX.format(id=cid)) +
        '<p>The record names it <em>' + title + '</em>, ' + str(credits) + ' credits, with the <code>C</code> suffix '
        'that marks a combined lecture and laboratory course. ' +
        ('It is the second half of a pair with ' + c('ETI2110C') + ' Quality Assurance I, and would follow it.'
         if second else 'It is the first half of a pair with ' + c('ETI2111C') + ' Quality Assurance II.') +
        '</p>'
        '<p>For a student who wants this subject today, the live Florida courses below teach it.</p>'
        '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>Only what the title makes certain:</p>' + li(
            ['Explain the principles of quality assurance in manufacturing.'] +
            (['Build on the methods of Quality Assurance I with more advanced quality techniques.'] if second else
             ['Distinguish quality assurance from quality control and inspection.'])) +
        '<h3>Optional Outcomes</h3><p>What a course of this title commonly covers; nothing here comes from FAMU:</p>' +
        li(['Apply control charts and process capability to production data.',
            'Plan and carry out inspection with measuring instruments.',
            'Use the seven basic quality tools.'] +
           (['Design a simple experiment and interpret it.', 'Apply acceptance sampling plans.',
             'Describe reliability testing and quality management systems such as ISO 9001.'] if second else
            ['Explain the cost of quality and the approaches of Deming, Juran and Crosby.'])) +
        '<h2>Major Topics</h2><h3>Optional Topics</h3><p>Commonly covered in a course of this title:</p>' + li(
            (['Statistical process control in depth', 'Acceptance sampling', 'Design of experiments', 'Reliability',
              'Quality management systems and auditing'] if second else
             ['Quality concepts and history', 'Inspection and metrology', 'Basic statistics for quality',
              'Control charts', 'The seven basic quality tools'])) +
        '<h2>Career Pathways</h2>' + ul([INSPECT, QCA, IETECH]) +
        '<h2>Where to Learn More</h2>' + ul([
            a(FAMU_CAT, 'FAMU&rsquo;s general catalogue') + ' (search the ETI prefix).',
            'In Florida: ' + QA_TWINS,
            'Free and authoritative: the ' + a(NIST_SPC, 'NIST/SEMATECH e-Handbook, chapter 6') + '.',
            'Certification: ASQ&rsquo;s ' + a(ASQ + 'quality-technician', 'Certified Quality Technician') + '.',
        ]) +
        '<h2>Special Information</h2><h3>Offering Notes</h3>' +
        otable([['Florida A&amp;M University', title, str(credits), 'not published (%d derived)' % hours]]) +
        '<p>No hours are published. Florida&rsquo;s convention for a <code>C</code> course is about 20 contact hours a '
        'credit, so ' + str(hours) + ' hours is used here.</p>')
    write(cid, {'title': title, 'html_content': body, 'credits': credits, 'contact_hours': hours,
                'prerequisites': ('ETI 2110C (Quality Assurance I), presumed from the numbering; none is recorded. '
                                  if second else 'None recorded. ') +
                                 'Florida A&M University only; no description or recent offering found, so confirm '
                                 'with FAMU that it is taught.',
                'version': '1.0'})


famu('ETI2110C', 'Quality Assurance I', 3, 60, 1)
famu('ETI2111C', 'Quality Assurance II', 4, 80, 2)

# ================================================================ ETI3173C
html = (
    '<h2>Course Description</h2>' +
    note('Only Santa Fe College (Gainesville) carries ETI3173C in Florida&rsquo;s public colleges and universities. It '
         'was given this number for 2026&ndash;27 (effective July 2026). It is an upper-division course in Santa '
         'Fe&rsquo;s Industrial Biotechnology B.A.S., which Santa Fe says is no longer accepting new applications and '
         'is being taught out for current students. Check with Santa Fe before planning on it.', 'One college, a '
         'closing programme.') +
    '<p>Despite &ldquo;manufacturing&rdquo; in the title, this is a <strong>biotechnology regulatory and quality</strong> '
    'course, not a factory quality-control course. Santa Fe&rsquo;s catalogue: &ldquo;This course will examine the '
    'development of biotechnology products. This course will cover the principles of quality assurance with applications '
    'to international regulatory affairs used in biotechnology including the medical diagnostic, biopharmaceutical and '
    'medical device sectors. Course work will include topics in basic principles of industry, quality, regulatory '
    'affairs, major departmental functions, international regulatory agencies, harmonization, current good '
    'manufacturing, laboratory and clinical practices, audits, inspections, regulatory submissions, post-approval '
    'surveillance, globalization, international trade, and appropriate documentation.&rdquo;</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>From Santa Fe&rsquo;s statewide course record:</p>' + li([
        'Relate biotechnology protocols to industrial requirements and regulations.',
        'Identify the major areas of biotechnology operations and the phases of a product development project.',
        'Create a target product profile and a product development plan.',
        'Compare the U.S. Food and Drug Administration with regulatory agencies of other countries.',
        'Outline the investigational new drug (IND) process and the contents of a BLA, an NDA and the Common Technical '
        'Document.',
        'Explain how medical devices are classified and the premarket approval process.',
        'Explain how adverse drug events are reported.',
        'Discuss the quality system regulation and current good manufacturing, laboratory and clinical practices.',
        'Compare quality control with quality assurance; read a certificate of analysis and a stability protocol.',
        'Explain how deviations are handled, root cause analysis, and corrective and preventive action (CAPA).',
    ]) + '<h3>Optional Outcomes</h3><p>Commonly added; check the syllabus:</p>' + li([
        'Write a standard operating procedure and a batch record entry to good documentation practice.',
        'Explain process validation and equipment qualification (IQ, OQ, PQ).',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Biotechnology operations and product development', 'Regulatory authorities and international harmonisation',
        'Gaining marketing approval: IND, BLA, NDA, CTD, device classes and PMA', 'Post-approval surveillance and '
        'adverse events', 'Quality system regulation; cGMP, cGLP and cGCP', 'Quality control: certificates of '
        'analysis, stability, deviations', 'Root cause analysis and CAPA', 'Audits, inspections and documentation']) +
    '<h3>Optional Topics</h3>' + li(['Validation and qualification', 'Globalisation and international trade']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Santa Fe&rsquo;s listed text: Sheets, <em>Fundamentals of Biologicals Regulation: Vaccines and Biotechnology '
        'Medicines</em> (Academic Press, 2017, ISBN 978-0128092903).',
        'The regulations themselves: ' + a(CFR211, '21 CFR 211, cGMP for finished pharmaceuticals') + ' and ' +
        a(CFR820, '21 CFR 820, the Quality Management System Regulation for devices') + '.',
        a(ICH, 'ICH quality guidelines') + ' (stability, validation, quality risk management).',
    ]) +
    '<h2>Career Pathways</h2>' + ul([BIOTECH, QCA, REGAFF,
                                     'In Florida: Alachua&rsquo;s biotechnology companies (around the UF Innovate '
                                     'Sid Martin Biotech incubator) and the state&rsquo;s medical-device makers hire '
                                     'quality and regulatory staff.']) +
    '<h2>Where to Learn More</h2>' + ul([
        a(SF_3173, 'Santa Fe&rsquo;s catalogue entry for ETI 3173C') + ' and the ' + a(SF_BAS, 'Industrial '
                                                                                         'Biotechnology B.A.S. page') +
        ' (with its teach-out notice).',
        'In Florida: ' + c('ETI1172') + ' covers biotechnology quality systems and regulatory affairs at the A.S. '
        'level; Santa Fe&rsquo;s ' + a(SF_AS, 'Biotechnology Laboratory Technology A.S.') + ' continues.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Santa Fe College', 'Applied Manufacturing Quality Assurance and Quality Control', '3',
             '3 a week (45 a term)']]) +
    '<p>Santa Fe lists 3 credits and 3 hours a week; despite the <code>C</code>, no separate laboratory hours are '
    'shown.</p><h3>Prerequisites</h3><p>Santa Fe&rsquo;s catalogue lists ' + c('MAC1105') + ' and ' + c('STA2023') +
    '; its statewide record also names ' + c('BSC2427C') + ' Biotechnology Methods II and ' + c('MAC2233') +
    '. Confirm with the programme.</p>' +
    ai('Regulated industries control how AI may touch records: anything that becomes part of a batch record or a '
       'submission must be traceable and verified. A chatbot can explain what the CTD contains; it must never be the '
       'source of a regulatory statement you sign.'))
write('ETI3173C', {'title': 'Applied Manufacturing Quality Assurance and Quality Control', 'html_content': html,
                   'credits': 3, 'contact_hours': 45,
                   'prerequisites': 'MAC 1105 and STA 2023 (Santa Fe catalogue); the statewide record also lists '
                                    'BSC 2427C and MAC 2233. Santa Fe College only, in the Industrial Biotechnology '
                                    'B.A.S., which is closed to new applicants (teach-out).',
                   'version': '1.0'})

# ================================================================ ETI1180C (Keiser, private only)
html = (
    '<h2>Course Description</h2>' +
    box('No public college or university in Florida offers ETI1180C. The only institution carrying the number is '
        '<em>Keiser University</em>, a private university, which describes it in one paragraph. This guide reports '
        'that description and points to the public Florida courses that teach reliability and failure analysis. Check '
        'Keiser&rsquo;s syllabus for anything about its own course.', 'No public carrier.') +
    '<p>Keiser&rsquo;s statewide record: &ldquo;Students will learn the fundamentals of root cause failure analyses as '
    'well as how things work by learning and understanding how things break applying engineering terminology, symbols, '
    'tools, and equipment in a diagnostics and repair approach. The course includes common related failure modes and '
    'mechanisms of complex systems across multiple engineering disciplines.&rdquo; It carries 4 credits and the '
    '<code>C</code> suffix of a lecture and laboratory course.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>Only what the description makes certain:</p>' + li([
        'Carry out a root cause failure analysis.',
        'Explain how a system works by examining how it fails.',
        'Use engineering terminology, symbols, tools and equipment to diagnose and repair.',
        'Identify common failure modes and mechanisms across engineering disciplines.',
    ]) + '<h3>Optional Outcomes</h3><p>What a course of this kind commonly covers; nothing here comes from Keiser:</p>' +
    li(['Build a failure mode and effects analysis (FMEA) and a fault tree.',
        'Use basic reliability measures: failure rate, MTBF and the bathtub curve.',
        'Recognise fatigue, wear, corrosion and overload in failed parts.']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'Root cause failure analysis', 'Failure modes and mechanisms in mechanical, electrical and other systems',
        'Diagnostic tools, symbols and equipment', 'A diagnose-and-repair approach']) +
    '<h3>Optional Topics</h3><p>Commonly covered; not from Keiser:</p>' + li([
        'FMEA and fault tree analysis', 'Reliability measures and the bathtub curve', 'Fracture, fatigue, wear and '
        'corrosion']) +
    '<h2>Career Pathways</h2>' + ul([MECH, IETECH, QCA,
                                     'ASQ&rsquo;s ' + a(ASQ + 'reliability-engineer', 'Certified Reliability '
                                                                                     'Engineer') + ' is the '
                                     'professional credential in the field.']) +
    '<h2>Where to Learn More</h2>' + ul([
        'Public Florida courses on the subject: ' + c('ETI4186') + ' Applied Reliability (bachelor&rsquo;s level) and ' +
        c('EML4234') + ' Engineering Failure Analysis (mechanical engineering).',
        'Related technician courses: ' + c('ETI1110') + ' Introduction to Quality Assurance and ' + c('ETI1622') +
        ' Concepts of Lean and Six Sigma (which teaches FMEA).',
        'Free: the ' + a(NIST_SPC, 'NIST/SEMATECH e-Handbook') + ' (its reliability chapter sits alongside the process '
        'monitoring chapter linked here).',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>' +
    otable([['Keiser University (private)', 'Reliability and Failure Analysis', '4', 'not published']]) +
    '<p>Credit at a private institution moves to a public one only by the receiving college&rsquo;s review. Keep the '
    'syllabus. The contact hours on this page (80) are the usual figure for a 4-credit lecture and laboratory course, '
    'not Keiser&rsquo;s.</p>')
write('ETI1180C', {'title': 'Reliability and Failure Analysis', 'html_content': html, 'credits': 4,
                   'contact_hours': 80,
                   'prerequisites': 'Not recorded. Offered only by Keiser University (private); no Florida public '
                                    'college carries ETI1180C. Hours not published (80 by the 4-credit C-course '
                                    'convention).',
                   'version': '1.0'})
