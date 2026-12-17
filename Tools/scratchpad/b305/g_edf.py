# -*- coding: utf-8 -*-
"""Batch 305: drafts for EDF1030, EDF2051, EDF3210.
    python scratchpad/b305/g_edf.py   (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import lo, off, table, write  # noqa: E402

CONV = "Florida's convention of 15 contact hours per credit for a lecture course."
# Institution pages (each fetched 2026-12-17)
PBSC = 'https://palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/edf-education/1000/edf1030'
PHSC = ('https://phsc.smartcatalogiq.com/en/2026-2027/catalog-and-student-handbook/courses/'
        'edf-education-foundations-and-policy-studies/1000/edf-1030')
SSC = 'https://www.seminolestate.edu/catalog/courses/edf2051'
SSC_EPI = 'https://www.seminolestate.edu/education/epi'
VC_EDF = 'https://catalog.valenciacollege.edu/coursedescriptions/coursesoffered/edf/'
VC_EPI = 'https://catalog.valenciacollege.edu/teacherpreparationrecertification/'
VC_PROG = 'https://valenciacollege.edu/academics/programs/educator-preparation-institute/course-progression.php'
VC_HB = 'https://valenciacollege.edu/academics/programs/educator-preparation-institute/documents/epi-student-handbook-2026-2027.pdf'
UF = 'https://catalog.ufl.edu/search/?P=EDF%203210'
UF_SPEC = 'https://catalog.ufl.edu/UGRD/colleges-schools/UGEDU/EDS_BA/EDS_BA02/'
# Florida rules and statutes
FEAP = 'https://www.flrules.org/gateway/ruleNo.asp?id=6A-5.065'
FTCE = 'https://www.fl.nesinc.com/'
S1004 = 'https://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1004/Sections/1004.85.html'
S1012 = 'https://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1012/Sections/1012.32.html'
# Open material and an out-of-state comparison
LIBRE = 'https://socialsci.libretexts.org/Bookshelves/Education_and_Professional_Development/Educational_Psychology_(Seifert_and_Sutton)'
WISC = 'https://guide.wisc.edu/search/?P=ED%20PSYCH%20301'


def onet(code, name):
    return '<a href="https://www.onetonline.org/link/summary/%s">%s %s</a>' % (code, code, name)


O_ELEM = onet('25-2021.00', 'Elementary School Teachers, Except Special Education')
O_MID = onet('25-2022.00', 'Middle School Teachers, Except Special and Career/Technical Education')
O_SEC = onet('25-2031.00', 'Secondary School Teachers, Except Special and Career/Technical Education')
O_SPED = onet('25-2052.00', 'Special Education Teachers, Kindergarten and Elementary School')
O_TA = onet('25-9042.00', 'Teaching Assistants, Preschool, Elementary, Middle, and Secondary School, Except Special Education')
O_SUB = onet('25-3031.00', 'Substitute Teachers, Short-Term')
O_PSY = onet('19-3034.00', 'School Psychologists')
O_IC = onet('25-9031.00', 'Instructional Coordinators')

FL_CERT = ('<li><a href="' + FEAP + '">Rule 6A-5.065, Florida Administrative Code: the Florida Educator Accomplished Practices (FEAPs)</a>, '
           'the standards every Florida teacher-preparation course is written against. The rule page shows its latest amendment took effect '
           'August 25, 2026, so wording in older syllabi may differ.</li>\n'
           '<li><a href="' + FTCE + '">Florida Teacher Certification Examinations (FTCE)</a>: the official testing site, including the '
           'Professional Education Test that covers this material.</li>\n')

SCREEN_BODY = ('<p>⚠ <strong>Background screening.</strong> Florida law requires student teachers and people doing a field experience in a '
               'school district, lab school or charter school to undergo background screening, which means fingerprinting (<a href="' + S1012
               + '">section 1012.32, Florida Statutes</a>). Clearance takes time; start it in the first week. In a school you are also bound by '
               'FERPA (student records are confidential) and by Florida\'s mandatory reporting law (Chapter 39): suspected abuse or neglect is '
               'reported to the Florida Abuse Hotline, 1-800-96-ABUSE.</p>\n')

# ---------------------------------------------------------------- EDF1030
html = '''<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Limited information.</strong> Three Florida public colleges offer EDF1030: <em>Palm Beach State
College</em>, <em>Pasco-Hernando State College</em> and <em>State College of Florida, Manatee-Sarasota</em>. Each publishes a short description,
and only State College of Florida's statewide record lists outcomes. The three titles and descriptions differ in emphasis. This guide sets out
what the records show and what a first course in classroom management commonly covers. Check your college's syllabus before relying on it.</div>
<p><strong>EDF1030 Classroom Management</strong> is a lower-division course on how teachers set up and run a classroom so that students can
learn: rules and routines, the learning environment, student behaviour and how to respond to it. All three colleges carry it at 3 credits.</p>
''' + table([('Palm Beach State College', 'Behavior Management in the Classroom (AA)', '3', 'not published; 45 derived'),
             ('Pasco-Hernando State College', 'Classroom Management', '3', '<strong>45 class hours</strong> (published)'),
             ('State College of Florida', 'Effective Classroom Management', '3', 'not published; 45 derived')]) + '''
<h3>What each college says</h3>
<ul>
<li><strong>Palm Beach State</strong> (<a href="''' + PBSC + '''">catalogue entry</a>): <em>"a historical overview of classroom management theories
from basic behavior modification through current trends,"</em> taking <em>"an eclectic approach to understanding the varied models"</em> with
practical application to real classroom problems, for teachers <em>"in infant through secondary classrooms."</em> Its older statewide record
describes applied behaviour analysis and says the course serves teachers, counsellors and special educators seeking re-certification.</li>
<li><strong>Pasco-Hernando</strong> (<a href="''' + PHSC + '''">catalogue entry</a>): designed to give <em>"the prospective teacher"</em> the basic
principles and applications of classroom management, with a focus on <em>"student behavior, the learning environment and classroom culture,
family and the community, legal issues, and social, intellectual and economic awareness."</em> 45 class hours.</li>
<li><strong>State College of Florida</strong> (statewide course record): <em>"the basic principles of classroom management, establishing
effective rules, use of reward systems, program evaluation, and review of typical school problems/proven programs."</em> Its listed outcomes add
teacher effectiveness, questioning and feedback, time on task and the causes of student misconduct.</li>
</ul>
<p>⚠ None of the three catalogue entries names a degree or programme the course belongs to, and none lists a prerequisite. Palm Beach State
labels its title "(AA)"; ask an advisor how the course counts toward your own degree. Pasco-Hernando's Educator Preparation Institute uses its
own EPI-numbered courses, not EDF1030. State College of Florida's current online catalogue could not be read for this guide, so its row rests on
the statewide record.</p>
''' + lo(
    ['Explain the basic principles of classroom management and why a well-run classroom supports learning (all three colleges).',
     'Set up classroom rules, routines and procedures, and explain how to teach and reinforce them (all three).',
     'Describe common causes of student misbehaviour, in and out of school, and choose an appropriate response to a typical classroom problem (all three).',
     'Describe the learning environment, both physical and social, and how a teacher shapes it (all three).'],
    ['Compare the main models of classroom management, from behaviour modification to current approaches, and apply them to cases (Palm Beach State).',
     'Use applied behaviour analysis: define a target behaviour, reinforce, and record progress (Palm Beach State\'s statewide record).',
     'Work with families and the community, and describe the legal issues a teacher meets in managing a class (Pasco-Hernando).',
     'Use reward systems and evaluate a classroom management programme (State College of Florida).',
     'Use questioning, feedback and pacing to increase students\' time on task (State College of Florida).'],
    ['Classroom management: what it is and why it matters for learning.',
     'Rules, routines and procedures; the first days of school.',
     'Student behaviour: causes of misbehaviour, prevention and response.',
     'The physical and social learning environment; classroom culture.'],
    ['History and models of classroom management; behaviour modification and applied behaviour analysis (Palm Beach State).',
     'Family and community involvement; legal issues; social, intellectual and economic awareness (Pasco-Hernando).',
     'Reward systems, programme evaluation and proven programmes for typical school problems (State College of Florida).',
     'Teacher effectiveness, questioning, feedback and time on task (State College of Florida).',
     'Students with exceptionalities and students learning English (commonly covered).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>None of the three colleges publishes a required text in its catalogue entry; use the one your instructor names.</li>
''' + FL_CERT + '''</ul>
<h2>Career Pathways</h2>
<p>A first course in classroom management is useful to anyone who will lead a group of children. Teaching in a Florida public school needs a
bachelor's degree and Florida educator certification; the other roles below have different entry rules set by the school district.</p>
<ul>
<li>Teaching assistant or paraprofessional (O*NET ''' + O_TA + ''').</li>
<li>Substitute teaching (O*NET ''' + O_SUB + ''').</li>
<li>Elementary, middle and secondary teaching (O*NET ''' + O_ELEM + '''; ''' + O_MID + '''; ''' + O_SEC + ''').</li>
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The colleges' own pages: <a href="''' + PBSC + '''">Palm Beach State EDF1030</a>; <a href="''' + PHSC + '''">Pasco-Hernando EDF1030</a>.</li>
<li>The same subject in Florida under other numbers. Lower division: <a href="/courses/EDF2030">EDF2030</a> Effective Classroom Management,
<a href="/courses/EDG2413">EDG2413</a> Classroom and Behavior Management, <a href="/courses/EDG2301">EDG2301</a> Instructional Strategies and
Classroom Management, and <a href="/courses/EDF2250">EDF2250</a> Classroom Management for Substitute Teachers. Upper division (in bachelor's
teacher-education programmes): <a href="/courses/EDG4410">EDG4410</a> Classroom Management and Communication, <a href="/courses/EDF3251">EDF3251</a>
Classroom Management, <a href="/courses/EDG4419">EDG4419</a> Building Classroom Management and Discipline, <a href="/courses/EDG3410">EDG3410</a>
and <a href="/courses/EDF4603">EDF4603</a> Critical Issues in Classroom Management, Ethics, Law, and Safety.</li>
<li>Related first courses: <a href="/courses/EDF2005">EDF2005</a> Introduction to the Teaching Profession and <a href="/courses/EDP2002">EDP2002</a>
Educational Psychology.</li>
<li>A free open textbook with chapters on classroom management and the learning environment: Seifert and Sutton,
<a href="''' + LIBRE + '''"><em>Educational Psychology</em></a> (LibreTexts, CC BY).</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and hours</h3>
<p>All three colleges carry EDF1030 at <strong>3 credits</strong>. <strong>Pasco-Hernando publishes 45 class hours.</strong> Palm Beach State and
State College of Florida publish no hours; the guide's 45 for them is derived from ''' + CONV + '''</p>
<h3>Prerequisites and position</h3>
<p>None of the three lists a prerequisite. It is a first-year (1000-level) course. Pasco-Hernando's description is written for prospective
teachers; Palm Beach State's record also names practising teachers seeking re-certification. ⚠ The catalogues mention no field hours, but
instructors of courses like this often ask students to observe a classroom. If yours does, Florida's screening rule applies:</p>
''' + SCREEN_BODY + '''<h3>Transfer</h3>
<p>EDF1030 is lower-division credit and cannot supply the upper-division hours of a bachelor's degree. A bachelor's teacher-education programme
will usually require its own upper-division classroom management course (such as EDG4410 or EDF4603), and EDF1030 will not replace it. Within
the Florida College System, check whether the receiving college counts it toward an Associate in Arts or an Associate in Science; the three
colleges' titles differ, so carry the syllabus.</p>
<h2>AI Integration (Optional)</h2>
<p>AI assistants can draft a set of class rules, a routine for the first day, or a reward chart in seconds. That is a useful start, but a plan for
a real class depends on the students' ages, needs and school rules, which the tool does not know. A chatbot asked "what do I do about a student
who keeps disrupting class?" will give a confident general answer, which is exactly the habit this course works against: good classroom
management starts by finding out why that student behaves that way. Never enter a real student's name, behaviour record or disability into an AI
tool (FERPA), and follow your instructor's policy on AI-assisted work.</p>'''

write('EDF1030', 'EDF1030: Classroom Management', html, 3, 45,
      'None listed at any of the three Florida public carriers: Palm Beach State (titled Behavior Management in the Classroom), '
      'Pasco-Hernando and State College of Florida (Effective Classroom Management), all 3 credits. A first-year course for prospective or '
      'practising teachers. The catalogues list no field hours; if your section asks you to observe in a school, Florida requires background '
      'screening with fingerprints first, so start it in week one. Lower-division credit: it does not replace a bachelor\'s programme\'s '
      'upper-division classroom management course (e.g. EDG4410).',
      dict(summary='Three Florida public colleges carry EDF1030, all at 3 credits: Palm Beach State, Pasco-Hernando and State College of '
                   'Florida. Pasco-Hernando publishes 45 class hours; the others publish none.',
           hours_source='mixed', derived_contact_hours=45, derivation=CONV,
           offerings=[off('PBSC', 'Palm Beach State College', 'Behavior Management in the Classroom (AA)', 3, None,
                          'Historical overview of classroom management theories, behaviour modification to current trends; infant through '
                          'secondary. No prerequisite listed. In the 2026-2027 catalogue.'),
                      off('PHSC', 'Pasco-Hernando State College', 'Classroom Management', 3, 45,
                          'For prospective teachers; includes family and community and legal issues. 45 class hours published. No '
                          'prerequisite listed. In the 2026-2027 catalogue.'),
                      off('SCFMS', 'State College of Florida, Manatee-Sarasota', 'Effective Classroom Management', 3, None,
                          'Rules, reward systems, programme evaluation, typical school problems (statewide record). Current catalogue '
                          'could not be read.')]))

# ---------------------------------------------------------------- EDF2051
html = '''<h2>Course Description</h2>
<div class="alert alert-info"><strong>Two public carriers, two titles.</strong> <em>Seminole State College</em> (Learning Theory and Assessment)
and <em>Valencia College</em> (Teaching and Learning Theory) offer EDF2051. Both write it for people becoming teachers or already teaching,
and both publish a description; Seminole State's statewide record also lists outcomes and a textbook.</div>
<p><strong>EDF2051 Teaching and Learning Theory</strong> is an educational psychology course for teachers: how students develop, how they learn,
what motivates them, and how a teacher plans and checks learning on that basis. At both colleges it serves teacher certification rather than a
general degree.</p>
''' + table([('Seminole State College', 'Learning Theory and Assessment', '3', 'not published; 45 derived'),
             ('Valencia College', 'Teaching and Learning Theory', '3', '3 contact hours a week, no lab (published); 45 a term')]) + '''
<h3>What each college says</h3>
<ul>
<li><strong>Seminole State</strong> (<a href="''' + SSC + '''">catalogue entry</a>): the course <em>"examines a variety of learning theories and
assessment principles and how they apply to teaching and learning,"</em> with topics including <em>"educational psychology, human development,
intelligence, learning theories, motivation, learners with exceptionalities, assessment and standardized testing."</em> It is <em>"designed for
pre-service teachers and in-service teachers or individuals currently holding a temporary teaching certificate."</em> Typically offered fall,
spring and summer; the spring 2027 online section lists Slavin, <em>Educational Psychology</em> (Pearson, 14th edition). No prerequisite is
listed.</li>
<li><strong>Valencia</strong> (<a href="''' + VC_EDF + '''">catalogue entry</a>): <em>"Florida Educator Accomplished Practices-aligned knowledge and
skills for teachers and prospective teachers to examine a variety of teaching and learning theories with topics including educational psychology,
human development, curriculum, data uses, teaching and learning theories, motivation, and a variety of learners."</em> Prerequisite: admission to
the Educator Preparation Institute (EPI) or department approval.</li>
</ul>
<p><strong>Where it sits.</strong> At Valencia, EDF2051 is one of the eight courses in the <a href="''' + VC_EPI + '''">Educator Preparation
Institute</a>, a 24-credit programme for people with a bachelor's degree (minimum 2.5 GPA) in a field other than education who want Florida
teacher certification. Valencia's <a href="''' + VC_PROG + '''">course progression</a> places it in the first term, after EDG2413. Florida law
defines educator preparation institutes as competency-based certification programmes for non-education bachelor's degree holders
(<a href="''' + S1004 + '''">section 1004.85, Florida Statutes</a>). Seminole State's catalogue entry names its audience but not a programme;
Seminole State also runs an <a href="''' + SSC_EPI + '''">Educator Preparation Institute</a> for bachelor's degree holders.</p>
<p>⚠ <strong>The two titles differ in emphasis.</strong> Seminole State gives assessment, test writing and standardized test data a large share
of the course. Valencia instead adds curriculum and the use of data, and teaches assessment separately, in EDF3430 on the EPI's non-reading-endorsement track.</p>
''' + lo(
    ['Explain what educational psychology contributes to classroom teaching (both colleges).',
     'Describe the main theories of human development and apply them to the classroom (both).',
     'Compare behavioural, social, cognitive and constructivist learning theories and their implications for classroom practice (both).',
     'Define motivation and describe how a teacher can raise students\' motivation to learn (both).',
     'Plan instruction that meets the needs of learners who differ in development, ability and language, including students with exceptionalities (both).'],
    ['Define intelligence and describe the theories of it (Seminole State).',
     'Define self-regulation and identify ways to build it in students (Seminole State).',
     'Distinguish types of assessment by purpose; write fair tests and test items; interpret formal, informal and standardized test data (Seminole State).',
     'Analyse the purposes, uses and power of curriculum and of data (Valencia).',
     'Show self-efficacy in making instructional decisions, and design theoretically and developmentally appropriate instruction (Valencia).'],
    ['Educational psychology and the teacher.',
     'Human development: cognitive, social and emotional.',
     'Learning theories: behavioural, social, cognitive and constructivist.',
     'Motivation.',
     'A variety of learners, including students with exceptionalities.'],
    ['Intelligence; self-regulation; the effective learning environment (Seminole State).',
     'Assessment: purposes, test construction, standardized testing and the use of test data (Seminole State).',
     'Curriculum and the uses of data; alignment with the Florida Educator Accomplished Practices (Valencia).',
     'Students learning English (commonly covered in Florida teacher preparation).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Seminole State: Slavin, <em>Educational Psychology</em> (Pearson); the spring 2027 section lists the 14th edition, while the older statewide
record names the 12th. Buy the edition your instructor names.</li>
<li>Valencia's catalogue names no text; see the <a href="''' + VC_HB + '''">EPI Student Handbook 2026-2027</a> for programme rules.</li>
<li>A free open textbook: Seifert and Sutton, <a href="''' + LIBRE + '''"><em>Educational Psychology</em></a> (LibreTexts, CC BY), covering
learning theories, motivation, diversity and assessment.</li>
''' + FL_CERT + '''</ul>
<h2>Career Pathways</h2>
<p>For an EPI student, this course is one step toward a Florida Professional Certificate. The classroom roles it leads to:</p>
<ul>
<li>Elementary, middle and secondary teaching (O*NET ''' + O_ELEM + '''; ''' + O_MID + '''; ''' + O_SEC + ''').</li>
<li>Special education teaching, with further certification (O*NET ''' + O_SPED + ''').</li>
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The colleges' own pages: <a href="''' + SSC + '''">Seminole State EDF2051</a>; <a href="''' + VC_EDF + '''">Valencia EDF courses</a>;
<a href="''' + VC_EPI + '''">Valencia Teacher Preparation and Recertification</a>.</li>
<li>The same subject in Florida under other numbers: <a href="/courses/EDP2002">EDP2002</a> Educational Psychology (lower division, at many
state colleges); <a href="/courses/EDF3467">EDF3467</a> Learning Theory and Assessment (the same title as Seminole State's, upper division);
<a href="/courses/EDP3004">EDP3004</a> Educational Psychology and <a href="/courses/EDF3210">EDF3210</a> Psychology in Education (university
level); <a href="/courses/EDF3214">EDF3214</a> Human Development and Learning.</li>
<li>Valencia's other EPI courses on this site: <a href="/courses/EDG2413">EDG2413</a>, <a href="/courses/EDF2291">EDF2291</a> Instructional
Strategies and <a href="/courses/EDF3430">EDF3430</a> Measurement, Evaluation, and Assessment in Education.</li>
<li>A similar course outside Florida (a similar course, not an equivalent for transfer): University of Wisconsin-Madison
<a href="''' + WISC + '''">ED PSYCH 301 How People Learn</a> (3 credits; theories of learning, memory and intelligence, and their practical
application).</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and hours</h3>
<p>Both colleges carry EDF2051 at <strong>3 credits</strong>. <strong>Valencia publishes 3 contact hours a week and no laboratory</strong>, which is
45 a term; Seminole State publishes no hours, and the guide's 45 is derived from ''' + CONV + ''' Valencia runs EPI courses in 8-week sessions,
so the weekly load there is about double.</p>
<h3>Prerequisites and position</h3>
<p><strong>Seminole State:</strong> no prerequisite listed. <strong>Valencia:</strong> admission to the Educator Preparation Institute or department
approval. Valencia's EPI admits people with a bachelor's degree (minimum 2.5 GPA) from a regionally accredited institution, and its statewide
record also asks for a current Statement of Status of Eligibility from the Florida Department of Education.</p>
<p>⚠ <strong>Field hours.</strong> Valencia's <a href="''' + VC_HB + '''">EPI Student Handbook 2026-2027</a> lists a <strong>15-hour field
experience</strong> with EDF2051 for pre-service candidates, done in a public, private or charter school. Seminole State's catalogue entry
mentions none; ask your instructor.</p>
''' + SCREEN_BODY + '''<h3>Transfer</h3>
<p>EDF2051 is lower-division (2000-level) credit; it cannot supply upper-division hours toward a bachelor's degree. Its main value is inside a
certification route: completing an EPI satisfies the professional-preparation requirement on a Florida Statement of Status of Eligibility. A
student moving between the two colleges should carry the syllabus, because Seminole State's version includes assessment content that Valencia
teaches in a separate course.</p>
<h2>AI Integration (Optional)</h2>
<p>AI assistants are good at summarising learning theories and producing a quick lesson plan "based on Piaget" or "using constructivism". Two
cautions fit this course. First, models often repeat popular ideas that research does not support, such as teaching to "learning styles", with
the same confidence as sound findings; check claims against your textbook. Second, a generated lesson plan is written for an average student who
does not exist, while the course asks you to plan for the actual variety of learners in front of you. Never enter real students' names, scores
or records into an AI tool (FERPA), and follow your instructor's policy on AI-assisted work. The FTCE is taken without AI help.</p>'''

write('EDF2051', 'EDF2051: Teaching and Learning Theory', html, 3, 45,
      'Seminole State (Learning Theory and Assessment, 3 credits): none listed; written for pre-service and in-service teachers and holders '
      'of a temporary certificate. Valencia (3 credits): admission to the Educator Preparation Institute (bachelor\'s degree, minimum 2.5 GPA) '
      'or department approval. Valencia\'s EPI handbook attaches a 15-hour field experience in a school: Florida requires background screening '
      'with fingerprints before field work, so start it in week one. Lower-division credit; it does not supply upper-division hours.',
      dict(summary='Two Florida public colleges carry EDF2051, both at 3 credits: Seminole State (as Learning Theory and Assessment) and '
                   'Valencia. Valencia publishes 3 contact hours a week, no lab.',
           hours_source='mixed', derived_contact_hours=45, derivation=CONV,
           offerings=[off('SSCF', 'Seminole State College of Florida', 'Learning Theory and Assessment', 3, None,
                          'For pre-service and in-service teachers and temporary-certificate holders. No prerequisite listed. Typically '
                          'offered fall, spring, summer; spring 2027 section online. Text: Slavin, Educational Psychology.'),
                      off('VC', 'Valencia College', 'Teaching and Learning Theory', 3, 45,
                          'Educator Preparation Institute course. Prerequisite: EPI admission or department approval. 3 contact hours a '
                          'week, no lab. 15-hour field experience per the EPI handbook.')]))

# ---------------------------------------------------------------- EDF3210
html = '''<h2>Course Description</h2>
<div class="alert alert-info"><strong>Three public carriers, three titles.</strong> <em>Florida A&amp;M University</em> (Psychology in Education),
<em>Florida Atlantic University</em> (Applied Learning Theory) and the <em>University of Florida</em> (Educational Psychology) offer EDF3210. All
three apply psychology to teaching and learning, but UF's is a broad survey and FAU's is a narrower course inside teacher preparation.</div>
<p><strong>EDF3210 Psychology in Education</strong> is an upper-division course in educational psychology: how theories of learning,
development and motivation apply to teaching, and what they imply for planning, managing and assessing a class.</p>
''' + table([('Florida A&amp;M University', 'Psychology in Education', '3', 'not published; 45 derived'),
             ('Florida Atlantic University', 'Applied Learning Theory', '3', '3 lecture hours a week (catalogue record); 45 a term'),
             ('University of Florida', 'Educational Psychology', '3', 'not published; 45 derived')]) + '''
<h3>What each university says</h3>
<ul>
<li><strong>UF</strong> (<a href="''' + UF + '''">catalogue entry</a>): <em>"Introduces the application of psychology to the problems of education
in a variety of educational settings. Also examines the theoretical and applied aspects of learning, motivation, human development, personality,
and measurement and evaluation."</em> Prerequisite: sophomore standing or higher. It satisfies 6,000 words of UF's writing requirement. It is a
core course of UF's B.A. in Education Sciences, and of its <a href="''' + UF_SPEC + '''">Educational Psychology and Research</a> specialisation,
a degree aimed at careers and graduate school rather than teacher certification.</li>
<li><strong>FAU</strong> (statewide record and FAU's course record): <em>"Factors influencing the general and special learner and the learning
process. Implications of learning theories for curriculum, instruction and classroom management. Recent research as reflected in the knowledge
base and applied to the classroom."</em> FAU's statewide record ties its outcomes to the Florida Educator Accomplished Practices, which teacher
candidates demonstrate <em>"through observations, coursework and interactions with stakeholders,"</em> and names managing class behaviour,
adapting the environment, delivering lessons and using assessment tools. FAU's course record lists no prerequisite.</li>
<li><strong>FAMU</strong> (statewide record): <em>"Examination of various theories of psychology and learning applied to education; implications
of such theories for teaching/learning activities."</em> FAMU's current online catalogue could not be read for this guide.</li>
</ul>
<p>⚠ <strong>Same number, different scope.</strong> UF's course is a general educational psychology survey (personality and measurement
included) open to any student from the sophomore year. FAU's course is part of teacher preparation and is assessed against the Florida Educator
Accomplished Practices, with classroom management, lesson delivery and assessment among its outcomes. Read the syllabus to see which one you
are in.</p>
''' + lo(
    ['Explain how psychology applies to problems of teaching and learning in a variety of educational settings (all three).',
     'Compare the major theories of learning, including behavioural, cognitive, social and constructivist views, and state their implications for teaching (all three).',
     'Describe how learners differ, including students with exceptionalities, and what that means for instruction (FAU, UF).',
     'Apply what research says about learning to a classroom decision (FAU, UF).'],
    ['Explain theories of human development, motivation and personality as they bear on schooling (UF).',
     'Describe the basic principles of educational measurement and evaluation (UF).',
     'Write about educational psychology at length: UF counts the course toward 6,000 words of its writing requirement (UF).',
     'Apply learning theory to curriculum, instruction and classroom management, and demonstrate the related Florida Educator Accomplished Practices: managing behaviour, adapting the environment, delivering lessons, using assessment to monitor learning and working with families (FAU).'],
    ['Educational psychology: what it is and how it informs teaching.',
     'Learning theories and their classroom implications.',
     'Learner differences, including students with exceptionalities.',
     'Research on learning applied to the classroom.'],
    ['Human development, motivation and personality (UF).',
     'Measurement and evaluation (UF).',
     'Curriculum, instruction and classroom management in the light of learning theory; the Florida Educator Accomplished Practices (FAU).',
     'Students learning English: FAU\'s record says language-acquisition strategies are built into the course (FAU).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>None of the three publishes a required text in its course entry; use the one your instructor names.</li>
<li>A free open textbook: Seifert and Sutton, <a href="''' + LIBRE + '''"><em>Educational Psychology</em></a> (LibreTexts, CC BY).</li>
''' + FL_CERT + '''</ul>
<h2>Career Pathways</h2>
<ul>
<li>Teaching, for students in a teacher-preparation programme such as FAU\'s (O*NET ''' + O_ELEM + '''; ''' + O_SEC + ''').</li>
<li>School psychology, which needs a graduate degree and Florida certification or licensure (O*NET ''' + O_PSY + ''').</li>
<li>Instructional coordination and curriculum work, usually after teaching experience or a master's degree (O*NET ''' + O_IC + ''').</li>
<li>For UF Education Sciences graduates, UF describes the degree as preparing for a variety of careers and graduate school; it is not by itself a
route to teacher certification.</li>
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>UF's own pages: <a href="''' + UF + '''">UF catalogue entry for EDF 3210</a>; <a href="''' + UF_SPEC + '''">Education Sciences, Educational
Psychology and Research</a>.</li>
<li>The same subject in Florida under other numbers: <a href="/courses/EDP2002">EDP2002</a> Educational Psychology (lower division, at many state
colleges and FAMU); <a href="/courses/EDP3004">EDP3004</a> Educational Psychology (FIU); <a href="/courses/EDF3214">EDF3214</a> Human
Development and Learning; <a href="/courses/EDF3467">EDF3467</a> Learning Theory and Assessment; <a href="/courses/EDF2051">EDF2051</a> Teaching
and Learning Theory (Educator Preparation Institutes); <a href="/courses/EDF3112">EDF3112</a> Development in Education (UF).</li>
<li>A similar course outside Florida (a similar course, not an equivalent for transfer): University of Wisconsin-Madison
<a href="''' + WISC + '''">ED PSYCH 301 How People Learn</a> (3 credits).</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and hours</h3>
<p>All three universities carry EDF3210 at <strong>3 credits</strong>. FAU's course record shows 3 lecture hours a week; FAMU and UF publish no
hours. The guide's 45 is derived from ''' + CONV + '''</p>
<h3>Prerequisites and position</h3>
<p><strong>UF:</strong> sophomore standing or higher. <strong>FAU:</strong> none listed in its course record; it is taken within the teacher
education programme. <strong>FAMU:</strong> not confirmed (catalogue unavailable). An introductory psychology course is useful background at all
three.</p>
<p>⚠ FAU's outcomes are demonstrated partly through observations. If your section includes observation or field hours in a school:</p>
''' + SCREEN_BODY + '''<h3>Transfer</h3>
<p>EDF3210 is upper-division (3000-level) credit at all three. A student arriving with <a href="/courses/EDP2002">EDP2002</a> from a state college
has a lower-division course that may or may not be accepted in its place; ask the department. Because the titles differ (Educational Psychology at
UF, Applied Learning Theory at FAU), carry the syllabus: a teacher-preparation programme looking for FAU's FEAP-based outcomes may not accept UF's
survey, and the transcript number alone will not show the difference.</p>
<h2>AI Integration (Optional)</h2>
<p>Educational psychology is full of ideas that spread faster than the evidence: "learning styles", "left-brain and right-brain learners", and
fixed percentages for how much people remember from reading versus doing. AI models trained on the open web repeat these with the same
confidence as well-supported findings, which makes them a good test of what this course teaches: ask for the research behind a claim, then check
it. Use AI to explain a theory or quiz yourself, not to write analyses of real students; never enter students' names or records (FERPA), and
follow your instructor's policy on AI-assisted work.</p>'''

write('EDF3210', 'EDF3210: Psychology in Education', html, 3, 45,
      'UF (Educational Psychology): sophomore standing or higher. FAU (Applied Learning Theory): none listed; taken within teacher '
      'education, with outcomes tied to the Florida Educator Accomplished Practices and demonstrated partly through observations. FAMU '
      '(Psychology in Education): not confirmed. All 3 credits, upper division. If your section includes observation or field hours in a '
      'school, Florida requires background screening with fingerprints first, so start it in week one. Introductory psychology is useful '
      'background.',
      dict(summary='Three Florida public universities carry EDF3210, all at 3 credits: FAMU (Psychology in Education), FAU (Applied Learning '
                   'Theory) and UF (Educational Psychology). FAU\'s record shows 3 lecture hours a week; the others publish none.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('FAMU', 'Florida A&M University', 'Psychology in Education', 3, None,
                          'Theories of psychology and learning applied to education (statewide record). Current catalogue could not be '
                          'read.'),
                      off('FAU', 'Florida Atlantic University', 'Applied Learning Theory', 3, 45,
                          'Teacher preparation; FEAP-based outcomes including classroom management. No prerequisite in course record. '
                          'Active in FAU\'s course record.'),
                      off('UF', 'University of Florida', 'Educational Psychology', 3, None,
                          'Prerequisite sophomore standing. 6,000-word writing credit. Core course of the B.A. in Education Sciences.')]))
