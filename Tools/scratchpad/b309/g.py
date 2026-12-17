# -*- coding: utf-8 -*-
"""Batch 309: drafts for EME2040, EDG2940, RED2010, TSL2084, EDG2000.
    python scratchpad/b309/g.py   (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import lo, off, table, write  # noqa: E402

CONV = "Florida's convention of 15 contact hours per credit for a lecture course."
# Institution pages (each fetched 2026-12-17)
SSC = 'https://www.seminolestate.edu/catalog/courses/'
VC_EME = 'https://catalog.valenciacollege.edu/coursedescriptions/coursesoffered/eme/'
VC_EDG = 'https://catalog.valenciacollege.edu/coursedescriptions/coursesoffered/edg/'
EFSC_EDG = 'https://catalog.easternflorida.edu/course-descriptions-information/edg/'
UF_EME = 'https://catalog.ufl.edu/search/?P=EME%202040'
# Florida law and open materials (each fetched 2026-12-17, or read in batches 305-308)
FEAP = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-5-065'
PPC = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-10-081'
R6053 = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-6-053'
R60907 = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-6-0907'
R40244 = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-4-0244'
S1001215 = 'https://www.flsenate.gov/Laws/Statutes/2026/1001.215'
S100404 = 'https://www.flsenate.gov/Laws/Statutes/2026/1004.04'
S101232 = 'https://www.flsenate.gov/Laws/Statutes/2026/1012.32'
FTCE = 'https://www.fl.nesinc.com/'
DCF = 'https://www.myflfamilies.com/services/abuse/abuse-hotline'
FERPA = 'https://studentprivacy.ed.gov/ferpa'
ISTE = 'https://iste.org/standards/educators'
CSE = 'https://www.commonsense.org/education/digital-citizenship'
ETB = 'https://edtechbooks.org/'
RR = 'https://www.readingrockets.org/'
CC = 'https://www.colorincolorado.org/'


def onet(code, name, note=''):
    return ('<li>%s(O*NET <a href="https://www.onetonline.org/link/summary/%s">%s %s</a>)</li>\n'
            % (note, code, code, name))


CERT = ('<p>No single course qualifies anyone to teach. Florida educator certification needs a bachelor\'s degree, passing scores on '
        'the <a href="' + FTCE + '">Florida Teacher Certification Examinations</a> and, for a professional certificate, a state-approved '
        'preparation route.</p>\n')
T_ELEM = onet('25-2021.00', 'Elementary School Teachers, Except Special Education', 'Elementary teaching ')
T_SEC = onet('25-2031.00', 'Secondary School Teachers, Except Special and Career/Technical Education', 'Middle and high school teaching ')
T_PRE = onet('25-2011.00', 'Preschool Teachers, Except Special Education', 'Preschool and VPK teaching ')
T_AIDE = onet('25-9042.00', 'Teaching Assistants, Preschool, Elementary, Middle, and Secondary School', 'Paraprofessional work, a common '
              'first job in a school ')
T_IC = onet('25-9031.00', 'Instructional Coordinators', 'Curriculum, instructional technology and coaching roles, after teaching '
            'experience ')
FEAP_LI = ('<li><a href="' + FEAP + '">Rule 6A-5.065, Florida Administrative Code: the Florida Educator Accomplished Practices '
           '(FEAPs)</a>, the standards Florida teacher-preparation courses are written against.</li>\n')
REPORT = ('Chapter 39 of the Florida Statutes makes school personnel mandatory reporters: known or suspected child abuse, neglect or '
          'abandonment is reported to the <a href="' + DCF + '">Florida Abuse Hotline</a>, 1-800-96-ABUSE (1-800-962-2873), 24 hours a '
          'day; call 911 if a child is in immediate danger.')


def ai(lead, extra):
    return ('<h2>AI Integration (Optional)</h2>\n<p>' + lead + ' ' + extra
            + ' Never put a real student\'s name, work, grades or records into an AI tool (student records are protected by '
              '<a href="' + FERPA + '">FERPA</a>), and follow your instructor\'s policy on AI-assisted work.</p>')


# ---------------------------------------------------------------------------------------------------------------- EME2040
EME = [  # code, name, its title, prerequisite note
    ('BC', 'Broward College', 'Introduction to Education Technology', 'none listed; overview of the FEAPs and Florida standards'),
    ('CC', 'Chipola College', 'Introduction to Technology for Educators', 'none listed'),
    ('CF', 'College of Central Florida', 'Introduction to Technology for Educators',
     'none listed; "a prerequisite for students majoring in education in the State University System"'),
    ('EFSC', 'Eastern Florida State College', 'Introduction to Technology for Educators',
     'none listed; for education majors; universal design and assistive technology'),
    ('FAMU', 'Florida A&amp;M University', 'Introduction to Technology for Educators', 'none listed'),
    ('FAU', 'Florida Atlantic University', 'Introduction to Technology for Educators', 'none listed; assessed against the FEAPs'),
    ('FGC', 'Florida Gateway College', 'Introduction to Technology for Educators',
     'reading readiness (REA 0017 or ENC 0027C, grade C) or placement'),
    ('FGCU', 'Florida Gulf Coast University', 'Introduction to Technology for Educators', 'none listed; a sociotechnical perspective'),
    ('FIU', 'Florida International University', 'Introduction to Educational Technology',
     'none listed; students build websites and digital resources; Global Learning'),
    ('FSU', 'Florida State University', 'Introduction to Educational Technology',
     'none listed; outcomes tagged to FSU\'s digital literacy (DIGLIT) designation'),
    ('FSWSC', 'Florida SouthWestern State College', 'Introduction to Technology for Educators', 'none listed'),
    ('GCSC', 'Gulf Coast State College', 'Technology for Teachers', 'reading and mathematics readiness'),
    ('HC', 'Hillsborough College', 'Introduction to Technology for Educators',
     'EDF 1005 and college-level reading and writing'),
    ('IRSC', 'Indian River State College', 'Introduction to Technology for Educators', 'none listed'),
    ('LSSC', 'Lake-Sumter State College', 'Technology for Educators',
     'EDF 2005 and CGS 1100, or the instructor\'s permission'),
    ('MDC', 'Miami Dade College', 'Creativity, Innovation, and Technology for the 21st Century Learner', 'none listed'),
    ('NFC', 'North Florida College', 'Introduction to Technology for Educators', 'CGS 1100C'),
    ('PBSC', 'Palm Beach State College', 'Introduction to Technology for Educators', 'none listed'),
    ('PESC', 'Pensacola State College', 'Introduction to Technology for Educators', 'none listed'),
    ('PHSC', 'Pasco-Hernando State College', 'Introduction to Technology for Educators',
     'reading and writing readiness (grade C) or placement'),
    ('PSC', 'Polk State College', 'Introduction to Educational Technology', 'none listed'),
    ('SCFMS', 'State College of Florida, Manatee-Sarasota', 'Introduction to Technology for Educators',
     'none listed; FEAPs, Florida standards and national technology standards'),
    ('SFC', 'Santa Fe College', 'Introduction to Educational Technology', 'ENC 1101'),
    ('SFSC', 'South Florida State College', 'Introduction to Technology for Educators',
     'EDF 1005 or the instructor\'s approval'),
    ('SJRSC', 'St. Johns River State College', 'Introduction to Technology for Educators',
     'none listed; names AI applications and a classroom technology plan'),
    ('SPC', 'St. Petersburg College', 'Introduction to Educational Technology', 'none listed; fair use and copyright'),
    ('SSCF', 'Seminole State College of Florida', 'Introduction to Technology for Educators',
     'none listed; fall, spring and summer'),
    ('TSC', 'Tallahassee State College', 'Introduction to Educational Technology',
     '⚠ 12 or more semester hours with an overall GPA of 2.5'),
    ('UCF', 'University of Central Florida', 'Introduction to Technology for Educators', 'none listed'),
    ('UF', 'University of Florida', 'Introduction to Educational Technology',
     'none listed; a critical-tracking course for UF\'s B.A. in Education Sciences'),
    ('UNF', 'University of North Florida', 'Introduction to Educational Technology for Learning Professionals', 'none listed'),
    ('USF', 'University of South Florida', 'Technology for Leading and Learning',
     'none listed; described partly as a social and behavioural science course'),
    ('UWF', 'University of West Florida', 'Introduction to Emerging Technology',
     '⚠ broader: technology in organisational as well as educational settings'),
    ('VC', 'Valencia College', 'Teaching with Technology', 'none listed; 3 contact hours a week'),
]

h = '''<h2>Course Description</h2>
<p><strong>EME2040 Introduction to Technology for Educators</strong> is the lower-division course in which future teachers learn to choose,
use and evaluate technology for teaching and learning: productivity and presentation tools, multimedia, the web and learning management
systems, educational software, assistive technology, and the legal and ethical rules that govern technology in a classroom. It is one of the
most widely carried education courses in Florida: <strong>34 public colleges and universities</strong> offer it, every one at
<strong>3 credits</strong>.</p>
<p>The description most carriers share (Seminole State, Florida SouthWestern, Hillsborough, Palm Beach State, Chipola, North Florida and
others use nearly the same words) reads: <em>"application of instructional design principles for the use of technology to enhance the
quality of teaching and learning in the classroom. The course includes hands-on experience with educational media, emerging technologies
and hardware, software and peripherals for the personal computer as well as data-driven decision-making processes. Identification of
appropriate software for classroom applications, classroom procedures for integrating technologies with emphasis on legal and ethical use
and effective instructional strategies…"</em> Seminole State adds that students get an overview of the Florida Educator Accomplished
Practices and the national educational technology standards.</p>
<h3>Why most future teachers take it</h3>
<p>EME2040 is one of the courses Florida's university teacher-education programmes expect a transfer student to bring with them. Valencia
calls it <em>"generally required as a prerequisite for state university teacher education programs in Florida"</em>; the College of Central
Florida says it <em>"is a prerequisite for students majoring in education in the State University System"</em>; and the University of
Florida lists it among the critical-tracking courses for its B.A. in Education Sciences, alongside <a href="/courses/EDF1005">EDF1005</a>
and <a href="/courses/EDF2085">EDF2085</a> or EEX 2000. Requirements change, so check the receiving programme's current list.</p>
<h3>The same number, different centres of gravity</h3>
<p>All 34 carriers teach educational technology, but the emphasis varies. Older descriptions (UF, Valencia) still read as a computer
productivity course (word processing, spreadsheets, databases, e-mail); newer ones centre on technology integration models, data-driven
decisions, universal design and, at St. Johns River, <strong>artificial intelligence applications</strong> and a classroom technology plan.
Miami Dade frames it around creativity and innovation, FIU has students build websites and digital resources, FGCU takes a sociotechnical
view of technology's effect on society, and ⚠ UWF's <em>Introduction to Emerging Technology</em> covers technology <em>"in an
organizational environment"</em> as well as in schools.</p>
''' + lo(
    ['Use productivity, presentation, multimedia and communication tools to prepare instruction and to communicate with students, families '
     'and colleagues.',
     'Evaluate educational software, websites and digital resources for accuracy, accessibility and fit with a learning objective.',
     'Plan a lesson or unit that integrates technology purposefully, using an integration model or instructional design principles.',
     'Explain the legal and ethical rules for technology in schools: copyright and fair use, student privacy (FERPA), acceptable use and '
     'digital citizenship.',
     'Describe how technology, including assistive technology and universal design, can support diverse learners.'],
    ['Use a learning management system and online assessment tools (St. Johns River, several state colleges).',
     'Use classroom data to inform instructional decisions (the shared state-college description).',
     'Evaluate artificial intelligence applications for teaching and learning (St. Johns River).',
     'Build a website or portfolio of digital resources (FIU, several colleges).',
     'Analyse technology\'s effect on society from a sociotechnical perspective (FGCU) or in organisational settings (UWF).'],
    ['Technology in education: its roles, history and current trends.',
     'Productivity and presentation software; multimedia and digital media design.',
     'The internet, research and evaluating online information.',
     'Technology integration and instructional design for lessons.',
     'Assistive technology, accessibility and universal design.',
     'Legal, ethical and social issues: copyright, fair use, privacy, safety, digital citizenship.'],
    ['Learning management systems, online and blended teaching.',
     'Data-driven decision making and digital assessment.',
     'Artificial intelligence in teaching and learning.',
     'Mobile apps, interactive media and emerging technologies.',
     'Standards: the FEAPs, Florida\'s student standards and the ISTE Standards for Educators.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>A text in current use: <em>Integrating Educational Technology into Teaching</em> (Pearson; author listed as Hughes), Seminole
State's assigned text for spring 2027. Buy the edition your instructor names.</li>
<li><a href="''' + ISTE + '''">ISTE Standards for Educators</a>: seven roles (Learner, Leader, Citizen, Collaborator, Designer,
Facilitator, Analyst), the national standards several Florida carriers name.</li>
''' + FEAP_LI + '''<li><a href="''' + CSE + '''">Common Sense Education</a>: a free digital literacy and citizenship curriculum for
K-12 classrooms.</li>
<li><a href="''' + ETB + '''">EdTech Books</a>: free, openly licensed books on educational technology and instructional design.</li>
<li><a href="''' + FERPA + '''">FERPA</a> (U.S. Department of Education, Protecting Student Privacy).</li>
</ul>
<h2>Career Pathways</h2>
''' + CERT + '''<ul>
''' + T_ELEM + T_SEC + T_AIDE + onet('25-9031.00', 'Instructional Coordinators', 'Instructional technology, technology coaching and '
                                     'curriculum roles, after teaching experience; O*NET lists "Instructional Technologist" among its job '
                                     'titles ') + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Catalogue entries: <a href="''' + SSC + '''eme2040">Seminole State, EME2040</a>; <a href="''' + VC_EME + '''">Valencia College,
EME courses</a>; <a href="''' + UF_EME + '''">University of Florida, EME 2040</a>.</li>
<li>The other courses Florida teacher-education programmes commonly expect first: <a href="/courses/EDF1005">EDF1005</a> or
<a href="/courses/EDF2005">EDF2005</a> Introduction to the Teaching Profession, and <a href="/courses/EDF2085">EDF2085</a> Introduction to
Diversity for Educators.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + table([(n + ' (' + c + ')', t, '3', p) for c, n, t, p in EME],
            head=('Institution', 'Its title', 'Credits', 'Prerequisite and notes')) + '''
<p>All 34 public carriers list EME2040 at <strong>3 credits</strong>. Valencia publishes 3 contact hours a week; no carrier publishes a term
total, so the guide's 45 contact hours are derived from ''' + CONV + '''</p>
<h3>Prerequisites differ</h3>
<p>Most carriers list none, but ⚠ some set a real gate: Tallahassee State asks for 12 semester hours and a 2.5 GPA; Hillsborough and South
Florida State ask for EDF 1005; Lake-Sumter asks for EDF 2005 and CGS 1100; North Florida asks for CGS 1100C; Santa Fe asks for ENC 1101.
Lake-Sumter adds that basic computer skills should be in place before the course. Check your own catalogue.</p>
<h3>Transfer</h3>
<p>The number and credit are the same everywhere, so EME2040 transfers cleanly between Florida public institutions. The content is
uneven, though: a student who took a productivity-centred section may meet learning management systems, data and AI for the first time in
a later methods course.</p>
''' + ai('Generative AI is now part of the subject of this course, not just a tool for doing its assignments: teachers use it to draft '
         'lesson plans, quizzes, rubrics, differentiated texts and parent letters, and St. Johns River already names AI applications in its '
         'description.',
         'The course is the place to learn to judge that output: AI tools invent facts and sources, misjudge reading levels, reproduce bias '
         'and can produce material that does not match Florida\'s standards. Check every generated resource before a student sees it, '
         'follow your district\'s approved-tool list, and remember that many AI services have age limits and data terms that matter for '
         'children.')

write('EME2040', 'EME2040: Introduction to Technology for Educators', h, 3, 45,
      'Most of the 34 carriers list none. ⚠ Some gate it: Tallahassee State (12 semester hours, 2.5 GPA), Hillsborough and South Florida '
      'State (EDF 1005), Lake-Sumter (EDF 2005 and CGS 1100), North Florida (CGS 1100C), Santa Fe (ENC 1101); several colleges ask for '
      'reading or writing readiness. All carry it at 3 credits. Commonly expected by Florida university teacher-education programmes '
      'before transfer; check the receiving programme\'s current list.',
      dict(summary='34 Florida public institutions carry EME2040, all at 3 credits; Valencia lists 3 contact hours a week. Emphasis varies '
                   'from computer productivity to technology integration, data and AI.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off(c, n.replace('&amp;', '&'), t, 3, None, p[0].upper() + p[1:] + '.') for c, n, t, p in EME]))

# ---------------------------------------------------------------------------------------------------------------- EDG2940
EDG40 = [
    ('Eastern Florida State College (EFSC)', 'Experiential Learning in Education', '3',
     'EDF 1005, grade C; a mandatory 45-hour field experience in elementary classrooms; lab fee'),
    ('Florida State College at Jacksonville (FSCJ)', 'Observing and Recording Child Behavior', '⚠ 6',
     '165 contact hours; placement in a classroom up to VPK; work-based learning; new from fall 2026'),
    ('Seminole State College of Florida (SSCF)', 'Principles of Teaching Practicum', '3',
     '⚠ only for students in the Lyman Academy of Teaching and Learning (dual enrollment); spring'),
    ('University of Central Florida (UCF)', 'Experiential Learning in Education', '3', 'EDF 2005'),
    ('Valencia College (VC)', 'Experiential Learning in Education', '3', 'EDF 2005; 3 contact hours a week listed'),
]

h = '''<h2>Course Description</h2>
<div class="alert alert-warning"><strong>A field-experience course.</strong> EDG2940 sits under the statewide heading
<em>Internships/Practicums/Clinical Practice</em>. Most of the work happens in a school or early learning classroom, so what you do
depends on the institution and the placement. This guide explains how the course works at each carrier; check your own syllabus for the
details.</div>
<p><strong>EDG2940 Experiential Learning in Education</strong> is a lower-division field course for students considering teaching: time
in real classrooms, observing and then assisting a teacher, with structured reflection that ties what you see to what you are learning.
Five Florida public institutions carry the number, and they use it for three different things.</p>
<h3>Eastern Florida State, UCF and Valencia: a field course for future teachers</h3>
<p>All three title it <em>Experiential Learning in Education</em> at 3 credits and share the core description: <em>"Students will learn
about the field of education through a variety of field experiences. Course experiences will rely heavily on students' engagement in these
targeted field experience placements and their structured reflections."</em> UCF and Valencia require <a href="/courses/EDF2005">EDF2005</a>
first; Eastern Florida requires <a href="/courses/EDF1005">EDF1005</a> with a C and says students <em>"will transition from participating as
an observer to taking a role of a professional educator"</em>, with <em>"most of the scheduled class time"</em> spent on a <strong>mandatory
45-hour field experience</strong> in elementary classrooms. Eastern Florida's outcomes cover classroom procedures and rules, professional
behaviour with students and staff, classroom management, a safe classroom community, and teaching a lesson. Valencia's topics follow the
Florida Educator Accomplished Practices: lesson planning, the learning environment, instructional delivery, assessment, continuous
improvement, and professional responsibility and ethics.</p>
<h3>Florida State College at Jacksonville: observing young children (6 credits)</h3>
<p>⚠ FSCJ uses the number for a different course, <em>Observing and Recording Child Behavior</em>, at <strong>6 credits and 165 contact
hours</strong>, effective from fall 2026. It requires a placement <em>"in a young childhood classroom up to VPK"</em> and a portfolio of
running records covering play, creativity, mathematics, science, language arts, art, music and self-esteem. Its outcomes include anecdotal
records, running records, time and event sampling, frequency counts, rating scales and checklists; typical and atypical development from
infancy to the primary years; and Florida's code of ethics. The text named is Nilsen, <em>Week by Week: Plans for Documenting Children's
Development</em>.</p>
<h3>Seminole State: a practicum for its high-school teaching academy</h3>
<p>Seminole State's <em>Principles of Teaching Practicum</em> is a dual-enrollment course for students in the Lyman Academy of Teaching and
Learning, who work with a volunteer mentor teacher in an elementary, middle or high school and submit a portfolio. Its record states that
<em>"no academy student may be left alone with students."</em> Other students cannot register for it.</p>
''' + lo(
    ['Observe classroom instruction and describe the teaching strategies, routines and management techniques in use.',
     'Reflect in writing on field experiences, connecting observation to coursework.',
     'Model professional, ethical behaviour with students, teachers, staff and families, following Florida\'s Principles of Professional '
     'Conduct.',
     'Plan and, where the placement allows, deliver a short lesson or activity under a teacher\'s supervision.',
     'Explain how classroom rules, procedures and a safe classroom community prevent problem behaviour.'],
    ['Record children\'s behaviour objectively with running records, anecdotal records, time and event sampling, checklists and rating '
     'scales, and use them to plan (FSCJ).',
     'Describe developmental milestones from infancy through the primary years, and typical and atypical development (FSCJ).',
     'Create classroom procedures and a behaviour plan for a chosen grade level (Eastern Florida).',
     'Differentiate instruction and link activities to clear learning goals with a mentor teacher (Seminole State).'],
    ['The teacher\'s role and the school as a workplace.',
     'Observation: what to look for and how to record it.',
     'Classroom routines, rules and management.',
     'Professional conduct, confidentiality and the Florida code of ethics.',
     'Reflection and the field-experience log or portfolio.'],
    ['Lesson planning and delivery under supervision (the FEAPs).',
     'Assessment and using observation to plan.',
     'Child development from infancy to the primary years (FSCJ).',
     'Health, safety and emergency procedures (Seminole State).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Texts named in college records: Nilsen, <em>Week by Week: Plans for Documenting Children's Development</em> (FSCJ); Marzano, <em>The
Art and Science of Teaching</em> (Seminole State). Buy the edition your instructor names.</li>
''' + FEAP_LI + '''<li><a href="''' + PPC + '''">Rule 6A-10.081: Principles of Professional Conduct for the Education Profession in
Florida</a>, the standard every carrier asks field students to follow.</li>
<li><a href="''' + FERPA + '''">FERPA</a>: the federal law protecting the student records you may see in a placement.</li>
</ul>
<h2>Career Pathways</h2>
''' + CERT + '''<ul>
''' + T_ELEM + T_PRE + T_AIDE + onet('39-9011.00', 'Childcare Workers', 'Child care and early learning ') + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Catalogue entries: <a href="''' + EFSC_EDG + '''">Eastern Florida State, EDG courses</a>; <a href="''' + VC_EDG + '''">Valencia
College, EDG courses</a>; <a href="''' + SSC + '''edg2940">Seminole State, EDG2940</a>.</li>
<li>The courses that usually come first: <a href="/courses/EDF2005">EDF2005</a> or <a href="/courses/EDF1005">EDF1005</a> Introduction to
the Teaching Profession; the career course <a href="/courses/EDG2000">EDG2000</a>.</li>
<li><a href="''' + S100404 + '''">Section 1004.04, Florida Statutes</a>: Florida's rules for state-approved teacher preparation, including
preservice field experience.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + table(EDG40, head=('Institution', 'Its title', 'Credits', 'Prerequisite and notes')) + '''
<p>⚠ Four carriers list <strong>3 credits</strong>; <strong>FSCJ lists 6</strong> (165 contact hours). The guide's 45 contact hours are for
the 3-credit form, derived from ''' + CONV + ''' Eastern Florida's 45-hour field requirement is the one published hour figure among the
3-credit carriers; expect field hours on top of any class meetings elsewhere.</p>
<h3>Three courses under one number</h3>
<p>⚠ The statewide title is a heading for field courses, not a description, so the number does not tell a receiving institution what you
did. A 6-credit early childhood observation course at FSCJ and a 3-credit elementary field course at Valencia share it. Keep the syllabus
and your field log; if you transfer, ask whether the course counts as an elective, toward a field-experience requirement, or not at
all.</p>
<h3>Before the placement: screening and conduct</h3>
<p>Schools and early learning centres screen anyone placed with children, usually with a fingerprint background check
(<a href="''' + S101232 + '''">section 1012.32, Florida Statutes</a>, sets screening for school personnel), and clearance takes time:
<strong>start it in the first week</strong>. Ask whether you also need a district badge, a tuberculosis test or a placement agreement.
Keep children's names and records out of your notes and assignments. ''' + REPORT + '''</p>
''' + ai('AI assistants can help you plan what to look for in an observation, turn rough notes into a clear reflection and suggest '
         'classroom routines to try.',
         'They cannot observe for you: a reflection or running record must describe what you actually saw, and a generated one is both '
         'inaccurate and an integrity violation. Generated "milestones" and behaviour advice are often stated as fixed rules when children '
         'vary; check them against your text and your cooperating teacher.')

write('EDG2940', 'EDG2940: Experiential Learning in Education', h, 3, 45,
      'UCF and Valencia: EDF 2005. Eastern Florida: EDF 1005, grade C (45-hour field experience). FSCJ (titled "Observing and Recording '
      'Child Behavior", 6 credits, 165 hours): qualify for its entry course; placement in a classroom up to VPK. Seminole State: only '
      'students in its Lyman Academy (dual enrollment). ⚠ Field placements need background screening first; start it in week one.',
      dict(summary='5 Florida public institutions carry EDG2940: EFSC, UCF, Valencia and Seminole State at 3 credits; FSCJ at 6 credits '
                   '(165 contact hours). Three different courses share the number.',
           hours_source='mixed', derived_contact_hours=45,
           derivation=CONV + ' FSCJ publishes 165 contact hours for its 6-credit course; Eastern Florida requires 45 field hours.',
           offerings=[off('EFSC', 'Eastern Florida State College', 'Experiential Learning in Education', 3, None,
                          'EDF 1005 with a C; mandatory 45-hour elementary field experience; lab fee.'),
                      off('FSCJ', 'Florida State College at Jacksonville', 'Observing and Recording Child Behavior', 6, 165,
                          'Placement in a classroom up to VPK; running-record portfolio; effective 2026-08-26.'),
                      off('SSCF', 'Seminole State College of Florida', 'Principles of Teaching Practicum', 3, None,
                          'Lyman Academy of Teaching and Learning students only (dual enrollment); mentor teacher; portfolio.'),
                      off('UCF', 'University of Central Florida', 'Experiential Learning in Education', 3, None, 'Prerequisite EDF 2005.'),
                      off('VC', 'Valencia College', 'Experiential Learning in Education', 3, None,
                          'Prerequisite EDF 2005; topics follow the FEAPs.')]))

# ---------------------------------------------------------------------------------------------------------------- RED2010
RED = [
    ('College of Central Florida (CF)', 'Foundations of Reading', 'none listed',
     'reading methods; text Reutzel and Cooter, <em>Teaching Children to Read</em>'),
    ('Indian River State College (IRSC)', 'Introduction to Reading Language Arts', 'EDF 2005, ENC 1101 and ENC 1102 (C or higher), '
     'before or with it', 'PK-6 literacy content: language structure, vocabulary, conventions, reading literature and information'),
    ('Santa Fe College (SFC)', 'Reading and Language Arts in the Early Childhood…', 'none listed',
     '⚠ early childhood language and literacy; modelled on Head Start\'s <em>Heads Up! Reading</em>'),
    ('Seminole State College of Florida (SSCF)', 'Foundations of Reading', 'none listed',
     'science of reading; the six components; dyslexia; fall, spring, summer'),
]

h = '''<h2>Course Description</h2>
<p><strong>RED2010 Foundations of Reading</strong> (statewide title <em>Intro to Reading Language Arts</em>) is a lower-division course on
how children learn to read and write and how teachers teach and assess it. Four Florida state colleges carry it, all at <strong>3
credits</strong>: the College of Central Florida and Seminole State (both <em>Foundations of Reading</em>), Indian River State
(<em>Introduction to Reading Language Arts</em>) and Santa Fe (an early childhood reading and language arts course).</p>
<h3>Seminole State and Central Florida: a beginning reading-methods course</h3>
<p>Seminole State's current description is the fullest: the course gives <em>"preservice and in-service teachers … a foundational
understanding of the science of reading and the use of evidence-based, explicit, systematic, and sequential approaches to literacy
instruction. Students learn how reading develops; how to teach oral language, phonological and phonemic awareness, phonics/decoding,
vocabulary, fluency, and comprehension; and how to assess and monitor reading."</em> It adds recognising reading difficulties and choosing
<em>"targeted, multisensory interventions, including those for students with characteristics of dyslexia."</em> Central Florida describes an
<em>"introductory reading methods course"</em> on the principles, procedures and research-based practices for teaching and assessing
reading.</p>
<h3>Indian River: literacy content knowledge for PK-6</h3>
<p>Indian River's course explores <em>"how to teach conceptually and developmentally appropriate literacy content for all students at the
PK-6 grade level"</em>: reading, writing, grammar and mechanics. Its outcomes are mostly the teacher's own command of the content (language
structure, vocabulary, standard English conventions, reading literary and informational text), and the text named is an FTCE General
Knowledge test guide.</p>
<h3>Santa Fe: early childhood language and literacy</h3>
<p>⚠ Santa Fe's course is <em>"a study of early childhood language arts, including language and literacy development, appropriate
curriculum and expectations, connections between speaking, writing and reading, and activities to support language arts development"</em>,
modelled on the National Head Start Association's <em>Heads Up! Reading</em>. It serves preschool and early learning students more than
future K-6 teachers.</p>
''' + lo(
    ['Explain how reading develops, and describe the components of reading Florida names: oral language, phonological awareness, phonics, '
     'fluency, vocabulary and comprehension.',
     'Describe explicit, systematic instruction in each component, from phonemic awareness and decoding to comprehension.',
     'Describe the four kinds of reading assessment (screening, progress monitoring, diagnostic and summative) and how results guide '
     'instruction.',
     'Identify approaches for diverse learners, including English language learners and students with disabilities.',
     'Describe a literacy-rich classroom environment.'],
    ['Recognise common reading difficulties, including characteristics of dyslexia, and select multisensory interventions (Seminole '
     'State).',
     'Teach reading through the content areas (Central Florida, Seminole State).',
     'Demonstrate command of language structure, vocabulary and standard English conventions for teaching PK-6 (Indian River).',
     'Plan language and literacy activities for young children that connect speaking, writing and reading (Santa Fe).'],
    ['How children learn to read: the science of reading.',
     'Oral language and phonological and phonemic awareness.',
     'Phonics and decoding; fluency.',
     'Vocabulary and comprehension.',
     'Reading assessment and progress monitoring.',
     'Differentiation and support for struggling readers.'],
    ['Dyslexia and multisensory intervention.',
     'Reading in the content areas.',
     'Writing, grammar and mechanics (Indian River).',
     'Emergent literacy in early childhood (Santa Fe).',
     'Classroom management for literacy instruction.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Texts named in college records: Reutzel and Cooter, <em>Teaching Children to Read: The Teacher Makes the Difference</em> (Central
Florida, Seminole State); an FTCE General Knowledge guide (Indian River). Buy the edition your instructor names.</li>
<li><a href="''' + R6053 + '''">Rule 6A-6.053, Florida Administrative Code</a>: district reading plans, which set out Florida's
"Formula for Reading Success": six components of reading, four types of assessment and three tiers of instruction.</li>
<li><a href="''' + S1001215 + '''">Section 1001.215, Florida Statutes</a> (Just Read, Florida!).</li>
<li><a href="''' + RR + '''">Reading Rockets</a>: free articles and videos on teaching reading, including phonics and dyslexia.</li>
</ul>
<h2>Career Pathways</h2>
''' + CERT + '''<ul>
''' + T_ELEM + T_PRE + T_AIDE + onet('25-9031.00', 'Instructional Coordinators', 'Reading coach and literacy specialist roles, after '
                                     'teaching experience and further credentials ') + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Catalogue entry: <a href="''' + SSC + '''red2010">Seminole State, RED2010 Foundations of Reading</a>.</li>
<li>The same subject in Florida at upper division: <a href="/courses/RED3310">RED3310</a> (UCF, UNF, UWF) and
<a href="/courses/RED4012">RED4012</a> Foundations of Literacy (Florida SouthWestern).</li>
<li>Florida's reading framework: <a href="''' + R6053 + '''">Rule 6A-6.053</a>; <a href="''' + S1001215 + '''">section 1001.215</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + table([(a, b, '3', c + '; ' + d) for a, b, c, d in RED], head=('Institution', 'Its title', 'Credits', 'Prerequisite and notes')) + '''
<p>All four carry RED2010 at <strong>3 credits</strong>; none publishes contact hours, so the guide's 45 is derived from ''' + CONV + '''</p>
<h3>Florida law shapes this course</h3>
<p>Florida requires evidence-based reading instruction. Rule 6A-6.053 names <strong>six</strong> components of reading, adding oral language
to the familiar five, and section 1001.215 says that reading instruction and intervention for foundational skills <em>"may not include
strategies that employ the three-cueing system model of reading or visual memory as a basis for teaching word reading."</em> ⚠ Older
course outlines and texts may list five elements or teach cueing; Seminole State's current description follows the six components and the
science of reading. Judge a section by its assigned text and reading list, not only its title.</p>
<h3>Different courses under one number</h3>
<p>⚠ The four carriers teach three kinds of course: reading methods (Central Florida, Seminole State), literacy content for PK-6 (Indian
River) and early childhood language arts (Santa Fe). A receiving programme that expects a reading-methods course may not count the other two
the same way; keep the syllabus. The course does not by itself meet the reading competencies required for Florida certification or the
Reading Endorsement.</p>
''' + ai('AI assistants can generate decodable word lists, comprehension questions and practice passages, and explain a reading concept '
         'in plain words.',
         'They also produce passages at the wrong level, invent research, and repeat approaches Florida no longer permits, such as cueing '
         'from pictures to guess words, because so much older text teaches them. Check generated material against the six components and '
         'your instructor\'s sources.')

write('RED2010', 'RED2010: Foundations of Reading', h, 3, 45,
      'Indian River: EDF 2005, ENC 1101 and ENC 1102 (C or higher), before or with it. Central Florida, Santa Fe and Seminole State: none '
      'listed. All four at 3 credits. ⚠ Three kinds of course share the number: reading methods (CF, Seminole State), PK-6 literacy content '
      '(Indian River) and early childhood language arts (Santa Fe); keep the syllabus if you transfer.',
      dict(summary='4 Florida state colleges carry RED2010, all at 3 credits; none publishes hours. Methods (CF, SSCF), PK-6 content (IRSC) '
                   'and early childhood (SFC) versions.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off(c, a.split(' (')[0], b.rstrip('…'), 3, None, 'Prerequisite: ' + p + '.')
                      for c, (a, b, p, _) in zip(['CF', 'IRSC', 'SFC', 'SSCF'], RED)]))

# ---------------------------------------------------------------------------------------------------------------- TSL2084
h = '''<h2>Course Description</h2>
<p><strong>TSL2084 Introduction to ESOL Principles and Practices</strong> is a lower-division course on teaching English to speakers of
other languages (ESOL) in the K-12 classroom: who English learners are, how a second language is acquired, the program models and policies
that serve them, and the strategies, accommodations and assessments that help them learn. Two Florida state colleges carry it, both at
<strong>3 credits</strong> and under the same title: the <strong>College of Central Florida</strong> and <strong>Seminole State College of
Florida</strong>.</p>
<ul>
<li><strong>Seminole State</strong>: <em>"designed to introduce students to the issues, principles and practices of teaching English to
speakers of other languages. It provides the foundation of knowledge necessary to meet the instructional needs of English learners and
students from various backgrounds. Topics include effective teaching strategies, differentiated instruction, assessment strategies and
techniques to accommodate the needs of English learners."</em> It is offered in fall and spring and is <em>"designed for pre-service and
in-service teachers or individuals currently holding a teaching certificate."</em></li>
<li><strong>College of Central Florida</strong>: an <em>"overview of English to Speakers of Other Languages (ESOL) principles and practices
to educators"</em>, giving the foundation to meet the needs of students from varied backgrounds in the K-12 classroom, with instructional
strategies, differentiated instruction, accommodations and assessment.</li>
</ul>
<p>The two colleges list almost the same eleven outcomes and the same text, Peregoy and Boyle, <em>Reading, Writing, and Learning in
ESL</em>, so the course is well defined despite having only two carriers.</p>
''' + lo(
    ['Describe the diversity of English learners in the K-12 classroom and ways to get to know them and their families.',
     'Describe how culture and community demographics affect teaching and learning.',
     'Describe policy trends affecting English learner education and the program models that serve English learners.',
     'Describe the components of language and the theories of second language acquisition and development.',
     'Describe the components of literacy and how English learners develop reading and writing at different proficiency levels.',
     'Identify instructional strategies, differentiation and accommodations for English learners.',
     'Identify assessment strategies suited to English learners.'],
    ['Relate federal and Florida requirements for English learners to classroom practice.',
     'Adapt a lesson in a content area for English learners at two proficiency levels.',
     'Plan communication with families who speak languages other than English.'],
    ['English learners in Florida schools: who they are, and getting to know them.',
     'Culture, cross-cultural communication and the classroom.',
     'Policy and program models for English learners.',
     'Components of language; second language acquisition.',
     'Literacy development in a second language.',
     'Instructional strategies, differentiation and accommodations.',
     'Assessment of English learners.'],
    ['Applied linguistics basics: phonology, morphology, syntax, pragmatics.',
     'Teaching academic language in content areas.',
     'Working with families and communities.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Text named by both colleges: Peregoy and Boyle, <em>Reading, Writing, and Learning in ESL: A Resource Book for Teaching K-12 English
Learners</em> (Pearson; Seminole State assigns the 8th edition for spring 2027). Buy the edition your instructor names.</li>
<li><a href="''' + CC + '''">Colorín Colorado</a>: a free bilingual site for educators and families of English language learners.</li>
<li><a href="''' + R40244 + '''">Rule 6A-4.0244</a>: the Florida ESOL Endorsement, and <a href="''' + R60907 + '''">Rule 6A-6.0907</a>:
ESOL training for teachers of English learners.</li>
''' + FEAP_LI + '''</ul>
<h2>Career Pathways</h2>
''' + CERT + '''<ul>
''' + T_ELEM + T_SEC + onet('25-3011.00', 'Adult Basic Education, Adult Secondary Education, and English as a Second Language Instructors',
                            'Teaching English as a second language to adults ') + T_AIDE + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Catalogue entry: <a href="''' + SSC + '''tsl2084">Seminole State, TSL2084</a>.</li>
<li>Related Florida courses: <a href="/courses/TSL4080">TSL4080</a> ESOL Methods, Curriculum, and Assessment (seven institutions,
including UCF, USF and FSU), the upper-division course many teacher-education programmes use; and <a href="/courses/EDF2085">EDF2085</a>
Introduction to Diversity for Educators.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits by institution</h3>
''' + table([('College of Central Florida (CF)', 'Introduction to ESOL Principles and Practices', '3', 'none listed'),
             ('Seminole State College of Florida (SSCF)', 'Introduction to ESOL Principles and Practices', '3',
              'none listed; fall and spring')],
            head=('Institution', 'Its title', 'Credits', 'Prerequisite and notes')) + '''
<p>Both carry TSL2084 at <strong>3 credits</strong>; neither publishes contact hours, so the guide's 45 is derived from ''' + CONV + '''</p>
<h3>ESOL requirements for Florida teachers</h3>
<p>Florida requires ESOL training of teachers who have English learners in their classes, and the amount depends on what they teach. Rule
6A-6.0907 sets <em>"at least sixty points of inservice training or three semester hours of college credit"</em> for teachers of
mathematics, science, social studies or computer literacy, and eighteen points or three semester hours for most other subjects, in areas
such as ESOL methods, curriculum and materials, cross-cultural communication, or testing and evaluation. The ESOL Endorsement (Rule
6A-4.0244) needs <strong>15 semester hours</strong> covering five areas: methods, curriculum and materials, cross-cultural communication,
applied linguistics, and testing and evaluation. ⚠ Whether TSL2084 counts toward either depends on the district or the certification
office's reading of the course; ask before relying on it. Teacher-education programmes usually build ESOL into upper-division courses such as
TSL4080.</p>
''' + ai('AI assistants and translation tools can simplify a text, produce a glossary, draft a bilingual note home and suggest scaffolds for '
         'a lesson.',
         'They also mistranslate, flatten cultural meaning, misjudge a learner\'s proficiency level and can make text simpler at the cost '
         'of the academic language the student needs to learn. A machine translation is not a substitute for a qualified interpreter in a '
         'meeting about a child\'s placement. Check generated material with a fluent speaker where you can.')

write('TSL2084', 'TSL2084: Introduction to ESOL Principles and Practices', h, 3, 45,
      'None listed at either carrier (College of Central Florida, Seminole State); both at 3 credits. Designed for pre-service and in-service '
      'teachers. ⚠ Whether it counts toward Florida\'s ESOL training requirement or the ESOL Endorsement is decided by the district or '
      'certification office; ask first.',
      dict(summary='2 Florida state colleges carry TSL2084 (CF, SSCF), both at 3 credits under the same title; neither publishes hours.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('CF', 'College of Central Florida', 'Introduction to ESOL Principles and Practices', 3, None,
                          'No prerequisite listed; text Peregoy and Boyle.'),
                      off('SSCF', 'Seminole State College of Florida', 'Introduction to ESOL Principles and Practices', 3, None,
                          'No prerequisite listed; fall and spring; for pre-service and in-service teachers.')]))

# ---------------------------------------------------------------------------------------------------------------- EDG2000
h = '''<h2>Course Description</h2>
<p><strong>EDG2000</strong> (statewide title <em>Teaching as a Career</em>) is a lower-division, 3-credit career-planning course. Three
Florida public institutions carry it, and ⚠ they use it for two kinds of course:</p>
<ul>
<li><strong>Valencia College</strong> (<em>Exploring Careers in Education</em>) and the <strong>University of Central Florida</strong>
(<em>Careers in K-12 Education</em>): <em>"Students will explore a variety of careers within the field of K-12 education. Course
experiences will introduce students to career and life planning theories and concepts and how to apply these to their own lives."</em></li>
<li><strong>University of North Florida</strong> (<em>Career Planning and Professional Success</em>): a general career-development course
with no education focus: <em>"self-assessment activities (looking at skills, interests, values, and personality characteristics as they
relate to career choice), career decision-making, career exploration, and introducing the necessary employability skills (i.e. resume
writing, networking, interviewing, and job search)"</em>, focused on helping undergraduates <em>"explore multiple career options, make
important career decisions, and … implement their career plans."</em></li>
</ul>
<p>Both kinds share the core of career development: knowing yourself, exploring options, deciding and acting on the decision. Valencia and
UCF apply it to careers in schools (teaching, and the many other roles in education); UNF applies it to any major and career.</p>
''' + lo(
    ['Assess and articulate your own skills, interests, values and personality characteristics as they relate to career choice.',
     'Apply career and life planning theories and concepts to your own decisions.',
     'Research career options and the education, credentials and requirements each needs.',
     'Make and record a career and education plan.'],
    ['Describe the range of careers in K-12 education and the routes into them, including teaching, support and leadership roles '
     '(Valencia, UCF).',
     'Construct a professional resume and a cover letter (UNF).',
     'Demonstrate interviewing skills in a practice interview (UNF).',
     'Research at least two academic majors and two career options in depth (UNF).',
     'Present a career topic as part of a team (UNF).'],
    ['Self-assessment: skills, interests, values, personality and strengths.',
     'Career and life planning theories.',
     'Career exploration and research.',
     'Decision making and setting a career pathway.',
     'Job search readiness.'],
    ['Careers within education and how Florida certifies teachers (Valencia, UCF).',
     'Resumes, cover letters and networking (UNF).',
     'Interviewing (UNF).',
     'Choosing a major (UNF).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://www.onetonline.org/">O*NET OnLine</a>: the U.S. Department of Labor's database of occupations, with tasks, skills,
education and outlook for each, the usual research tool in career-planning courses.</li>
<li><a href="''' + FTCE + '''">Florida Teacher Certification Examinations</a>: the tests a Florida teacher must pass, for students
exploring teaching.</li>
''' + FEAP_LI + '''</ul>
<h2>Career Pathways</h2>
<p>A career-planning course does not lead to a particular job; its purpose is to help you choose one. For students in the education version,
the common destinations are:</p>
<ul>
''' + T_ELEM + T_SEC + T_PRE + T_AIDE + onet('21-1012.00', 'Educational, Guidance, and Career Counselors and Advisors',
                                             'School counselling and career advising, after a master\'s degree ') + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Catalogue entry: <a href="''' + VC_EDG + '''">Valencia College, EDG courses</a> (EDG 2000 Exploring Careers in Education).</li>
<li>The general career-planning course most Florida colleges use: <a href="/courses/SLS1301">SLS1301</a> (14 public institutions).</li>
<li>The introductory education course that usually comes with it: <a href="/courses/EDF2005">EDF2005</a> or
<a href="/courses/EDF1005">EDF1005</a> Introduction to the Teaching Profession; and the field course <a href="/courses/EDG2940">EDG2940</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits by institution</h3>
''' + table([('University of Central Florida (UCF)', 'Careers in K-12 Education', '3', 'careers in K-12 education'),
             ('University of North Florida (UNF)', 'Career Planning and Professional Success', '3',
              '⚠ general career planning, any major'),
             ('Valencia College (VC)', 'Exploring Careers in Education', '3', 'careers in education; 3 contact hours a week')],
            head=('Institution', 'Its title', 'Credits', 'Focus')) + '''
<p>All three carry EDG2000 at <strong>3 credits</strong>; Valencia lists 3 contact hours a week, and the guide's 45 is derived from
''' + CONV + ''' None lists a prerequisite.</p>
<h3>Two courses under one number</h3>
<p>⚠ A student who took UNF's general career course and one who took Valencia's or UCF's education-careers course have the same number on
their transcripts but did different work. The number transfers as 3 credits; whether a teacher-education programme accepts either one as
an education elective is its decision. If you are choosing between UNF's EDG2000 and a general course such as SLS1301 elsewhere, the content is
close.</p>
''' + ai('AI assistants can suggest careers that fit a list of interests, draft a resume or cover letter and play an interviewer for '
         'practice.',
         'They also invent salary figures, outdated requirements and job titles that do not exist; check every fact in O*NET or with the '
         'employer, and write the final resume in your own words, since employers and interviewers expect you to stand behind it.')

write('EDG2000', 'EDG2000: Exploring Careers in Education / Career Planning and Professional Success', h, 3, 45,
      'None listed at any carrier. All three carry it at 3 credits. ⚠ Two kinds of course share the number: Valencia ("Exploring Careers in '
      'Education") and UCF ("Careers in K-12 Education") explore careers in education; UNF ("Career Planning and Professional Success") is '
      'general career planning for any major.',
      dict(summary='3 Florida public institutions carry EDG2000, all at 3 credits; Valencia lists 3 contact hours a week. UCF and Valencia '
                   'teach education careers; UNF general career planning.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('UCF', 'University of Central Florida', 'Careers in K-12 Education', 3, None,
                          'Careers within K-12 education; career and life planning theory.'),
                      off('UNF', 'University of North Florida', 'Career Planning and Professional Success', 3, None,
                          'General career development for any major: self-assessment, resume, interviewing.'),
                      off('VC', 'Valencia College', 'Exploring Careers in Education', 3, None,
                          '3 contact hours a week; careers in education; job search readiness.')]))
