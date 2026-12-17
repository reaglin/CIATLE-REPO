# -*- coding: utf-8 -*-
"""Batch 306: drafts for EDF2005, EDF2085, EDF3609, DEP2002, EEX2000.
    python scratchpad/b306/g.py   (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import lo, off, table, write  # noqa: E402

CONV = "Florida's convention of 15 contact hours per credit for a lecture course."
# Institution pages (each fetched 2026-12-17)
VC = 'https://catalog.valenciacollege.edu/coursedescriptions/coursesoffered/edf/'
VC_EPI = 'https://catalog.valenciacollege.edu/teacherpreparationrecertification/'
PBSC = 'https://palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/edf-education/2000/edf2005'
SSCF = 'https://www.seminolestate.edu/catalog/courses/edf2005'
UCFK6 = 'https://www.ucf.edu/degree/elementary-education-bs/k-6-certification/'
UF2085 = 'https://catalog.ufl.edu/search/?P=EDF%202085'
UF3609 = 'https://catalog.ufl.edu/search/?P=EDF%203609'
UFEEX = 'https://catalog.ufl.edu/search/?P=EEX%202000'
UF_EDS = 'https://catalog.ufl.edu/UGRD/colleges-schools/UGEDU/EDS_BA/EDS_BA02/'
UF_DIS = 'https://catalog.ufl.edu/UGRD/colleges-schools/UGEDU/DIS_UMN/'
MDC_EEX = 'https://www.mdc.edu/asa/documents/competencies/pdf/EEX2000%20Introduction%20to%20Exceptional%20Student%20Education.pdf'
MDC_1005 = 'https://www.mdc.edu/asa/documents/competencies/pdf/EDF1005%20Introduction%20to%20the%20Education%20Profession.pdf'
PHSC_DEP = ('https://phsc.smartcatalogiq.com/en/2026-2027/catalog-and-student-handbook/courses/dep-developmental-psychology/2000/'
            'dep-2002')
# Florida law and open materials
FEAP = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-5-065'
FTCE = 'https://www.fl.nesinc.com/'
DCF = 'https://www.myflfamilies.com/services/abuse/abuse-hotline'
S1004 = 'https://www.flsenate.gov/Laws/Statutes/2026/1004.04'
S1012 = 'https://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1012/Sections/1012.32.html'
CEC = 'https://exceptionalchildren.org/'
LT = ('https://socialsci.libretexts.org/Bookshelves/Early_Childhood_Education/General_Child_Development/'
      'Child_Growth_and_Development_(Paris_Ricardo_Rymond_and_Johnson)')
OSP = 'https://openstax.org/books/psychology-2e/pages/9-introduction'
HCDC = 'https://developingchild.harvard.edu/'


def onet(code, name, note=''):
    return ('<li>%s(O*NET <a href="https://www.onetonline.org/link/summary/%s">%s %s</a>)</li>\n'
            % (note, code, code, name))


TEACH_CAREERS = ('<h2>Career Pathways</h2>\n<p>An introductory education course does not qualify anyone to teach by itself. It is the first '
                 'step toward Florida educator certification, which needs a bachelor\'s degree, passing scores on the Florida Teacher '
                 'Certification Examinations and, for a professional certificate, a state-approved preparation route.</p>\n<ul>\n'
                 + onet('25-2021.00', 'Elementary School Teachers, Except Special Education', 'Elementary teaching ')
                 + onet('25-2022.00', 'Middle School Teachers, Except Special and Career/Technical Education', 'Middle school teaching ')
                 + onet('25-2031.00', 'Secondary School Teachers, Except Special and Career/Technical Education', 'High school teaching ')
                 + onet('25-2052.00', 'Special Education Teachers, Kindergarten and Elementary School', 'Exceptional student education ')
                 + onet('25-9042.00', 'Teaching Assistants, Preschool, Elementary, Middle, and Secondary School, Except Special Education',
                        'Paraprofessional and teaching-assistant work while studying ')
                 + '</ul>\n')

FIELD = ('<h3>Field hours, background screening and reporting</h3>\n'
         '<p>⚠ Field hours in a school mean <strong>background screening first</strong>: Florida law requires people doing a field experience '
         'in a district, lab or charter school to be fingerprinted and screened (<a href="' + S1012 + '">section 1012.32, Florida '
         'Statutes</a>). Clearance takes time, so <strong>start it in the first week of term</strong>; students who leave it late run out '
         'of term before they can log their hours. What you see in a classroom is confidential: keep children\'s names out of journals and '
         'assignments (FERPA protects student records). Chapter 39 of the Florida Statutes makes teachers mandatory reporters: known or '
         'suspected child abuse, neglect or abandonment is reported to the <a href="' + DCF + '">Florida Abuse Hotline</a>, 1-800-96-ABUSE '
         '(1-800-962-2873), 24 hours a day; call 911 if a child is in immediate danger. Tell your supervising teacher too.</p>\n')

FEAP_LI = ('<li><a href="' + FEAP + '">Rule 6A-5.065, Florida Administrative Code: the Florida Educator Accomplished Practices '
           '(FEAPs)</a>, the standards every Florida teacher-preparation course is written against.</li>\n'
           '<li><a href="' + FTCE + '">Florida Teacher Certification Examinations (FTCE)</a>: the official testing site, including the '
           'General Knowledge and Professional Education tests.</li>\n')


def ai(extra):
    return ('<h2>AI Integration (Optional)</h2>\n<p>AI assistants can explain a term, summarise a court case or a law, and suggest '
            'questions for a classroom observation. ' + extra + ' Florida education law and certification rules change often, and a model '
            'trained on older text will state an out-of-date rule confidently; check every requirement against the statute, the State Board '
            'rule or your college\'s advisor. Never put a real child\'s name, behaviour or records from a field placement into an AI tool, '
            'and follow your instructor\'s policy on AI-assisted work.</p>')


# ---------------------------------------------------------------------------------------------------------------- EDF2005
EDF2005_ROWS = [('College of Central Florida (CF)', 'Introduction to the Teaching Profession'),
                ('College of the Florida Keys (CFK)', 'Introduction to Education'),
                ('Florida Atlantic University (FAU)', 'Introduction to the Teaching Profession'),
                ('Florida Gulf Coast University (FGCU)', 'Intro to Teach Prof'),
                ('Florida SouthWestern State College (FSW)', 'Introduction to the Teaching Profession'),
                ('Indian River State College (IRSC)', 'Introduction to the Teaching Profession'),
                ('Lake-Sumter State College (LSSC)', 'Introduction to Education'),
                ('North Florida College (NFC)', 'Introduction to the Teaching Profession'),
                ('Palm Beach State College (PBSC)', 'Introduction to Teaching Profession'),
                ('St. Johns River State College (SJR State)', 'Introduction to the Teaching Profession'),
                ('Seminole State College of Florida', 'Introduction to the Education Profession'),
                ('University of Central Florida (UCF)', 'Introduction to the Teaching Profession'),
                ('University of South Florida (USF)', 'Introduction to Teaching Profession'),
                ('Valencia College', 'Introduction to the Teaching Profession')]

h = '''<h2>Course Description</h2>
<p><strong>EDF2005 Introduction to the Teaching Profession</strong> (statewide title <em>Introduction to the Education Profession</em>) is
the first course most Florida students take on the way to becoming a teacher. Fourteen Florida public colleges and universities carry it,
all at 3 credits. Several of them now publish the <strong>same description word for word</strong> (Valencia, Palm Beach State, Seminole
State, and FAU from August 2026):</p>
<blockquote><em>"This course provides an overview of Florida's educator certification pathways and career options in education in accordance
with Florida Statutes. Topics include: key educational philosophies; professional ethics; legal responsibilities, including mandatory
reporting for child abuse and neglect; the Florida Educator Accomplished Practices (FEAP); key instructional practices associated with
effective teaching of students with exceptionalities; Florida's state academic standards; and historical, legal and financial foundations of
the Florida education systems. Students will explore effective teaching strategies in classroom management, educational technology and the
foundations of all student learning needs. Includes a minimum of 15 hours of required clinical experience in a variety of school
settings."</em></blockquote>
<p>So the course is part orientation (how a person becomes a Florida teacher and what the job involves), part foundations (philosophy, history,
law and funding of Florida schools) and part first look at practice (exceptional students, standards, classroom management, technology), with
at least 15 hours in real schools.</p>
<h3>⚠ The same course under two numbers: EDF2005 and EDF1005</h3>
<p>Florida teaches this course under <strong>two numbers with the same statewide title</strong>. The 14 institutions above use EDF2005;
<a href="/courses/EDF1005">EDF1005</a> is carried by 24 others, including Miami Dade, FSCJ, St. Petersburg, Daytona State, FSU, UF, FIU, UNF,
UWF and FAMU. <strong>No public institution carries both.</strong> Miami Dade's EDF1005 uses the very same new description quoted above. The
content is the same course; only the number differs, and a transfer evaluator matching on the number alone may not see it. If your target
university names EDF1005 and you took EDF2005 (or the reverse), keep the syllabus and ask the education advisor to confirm it counts.</p>
''' + lo(
    ['Describe Florida\'s routes to educator certification (temporary and professional certificates, state-approved programmes, '
     'the FTCE examinations) and the career options in education.',
     'Compare the major educational philosophies and explain what each implies for how a classroom is run.',
     'Explain a teacher\'s legal and ethical duties, including the Code of Ethics and Principles of Professional Conduct for Florida educators '
     'and mandatory reporting of suspected child abuse and neglect.',
     'Identify the Florida Educator Accomplished Practices (FEAPs) and Florida\'s state academic standards, and explain how they shape '
     'lesson planning.',
     'Describe the historical, legal and financial foundations of Florida\'s public education system: governance at state, district and '
     'school level, how schools are funded, and the court cases and laws that shaped them.',
     'Identify key instructional practices for teaching students with exceptionalities in a general classroom.',
     'Complete at least 15 hours of observation or clinical experience in schools and reflect on it against the course content.'],
    ['Explain school choice in Florida (charter schools, scholarships and vouchers) and its effect on district funding (named in Miami '
     'Dade\'s competencies).',
     'Distinguish the explicit and the implicit curriculum, and describe the characteristics of effective schools (Miami Dade).',
     'Explain why teachers leave the profession and the role of induction and mentoring (Miami Dade).',
     'Begin a professional portfolio or a written philosophy of education (common in introductory education courses).'],
    ['Teaching as a profession; Florida certification pathways and the FTCE.',
     'Educational philosophies and their classroom implications.',
     'Ethics, the law and the teacher: mandatory reporting, student records, professional conduct.',
     'The FEAPs and Florida\'s state academic standards.',
     'History, governance and funding of Florida public education.',
     'Students with exceptionalities; classroom management; educational technology.',
     '15 or more hours of clinical experience in schools.'],
    ['School choice, scholarships and vouchers.',
     'Effective schools; the implicit curriculum.',
     'Teacher retention, induction and mentoring.',
     'Diversity and English language learners (taught in more depth in EDF2085).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + FEAP_LI + '''<li><a href="''' + S1004 + '''">Section 1004.04, Florida Statutes</a>: the law that governs state-approved teacher
preparation programmes, including the uniform core curricula built on the FEAPs and the field experience required before student
teaching.</li>
<li>Miami Dade College's <a href="''' + MDC_1005 + '''">competency list for the same course (EDF1005)</a>: a detailed public outline of what the
shared description covers.</li>
<li>Textbooks vary by college and section; buy the one your instructor names.</li>
</ul>
''' + TEACH_CAREERS + '''<h2>Where to Learn More</h2>
<ul>
<li>College pages: <a href="''' + VC + '''">Valencia</a>, <a href="''' + PBSC + '''">Palm Beach State</a>, <a href="''' + SSCF + '''">Seminole
State</a>; UCF's <a href="''' + UCFK6 + '''">Elementary Education K-6</a> plan places EDF2005 in the first fall term.</li>
<li>The same course under the other number: <a href="/courses/EDF1005">EDF1005</a>. The usual companions in Florida's lower-division
education core: <a href="/courses/EDF2085">EDF2085</a> (diversity for educators) and <a href="/courses/EME2040">EME2040</a> (technology for
educators).</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and hours</h3>
''' + table([(n, t, '3', 'not published (Valencia lists 3 contact hours a week)') for n, t in EDF2005_ROWS]) + '''
<p>All fourteen carry EDF2005 at <strong>3 credits</strong>. The guide's 45 contact hours are derived from ''' + CONV + ''' The 15 or more
clinical hours in schools come on top of class time.</p>
<h3>Position and transfer</h3>
<p>Take it early: it is a freshman-year course in teacher-education plans and is one of the lower-division education courses Florida
universities expect before admission to the major, usually alongside EDF2085 and EME2040. Most carriers list no prerequisite; check your own
college's entry, as some require college-level reading and writing placement.</p>
''' + FIELD + ai('Two cautions fit this course. Florida\'s certification routes are changed by the Legislature from time to time, and a model may '
                 'describe old ones. And a philosophy-of-education statement written by a tool reads like everyone else\'s; the assignment is meant '
                 'to show what you believe after your field hours.')

write('EDF2005', 'EDF2005: Introduction to the Teaching Profession', h, 3, 45,
      'None at most of the 14 Florida public institutions that carry EDF2005; some require college-level reading and writing placement, so '
      'check your college\'s entry. ⚠ Includes at least 15 hours of clinical experience in schools: Florida requires fingerprinting and '
      'background screening for school field experiences, so start it in the first week. ⚠ The same course is numbered EDF1005 at 24 other '
      'Florida public institutions (same statewide title, no institution carries both); if your target programme names the other number, '
      'keep the syllabus and ask the advisor to confirm it counts.',
      dict(summary='14 Florida public institutions carry EDF2005, all at 3 credits; none publishes contact hours (Valencia lists 3 a week). '
                   'Same course as EDF1005 (24 other public carriers).',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off(c, n.split(' (')[0], t, 3, None,
                          'Shared statewide description, 15+ clinical hours.' if c in ('VC', 'PBSC', 'SSCF', 'FAU') else '')
                      for c, (n, t) in zip(['CF', 'CFK', 'FAU', 'FGCU', 'FSWSC', 'IRSC', 'LSSC', 'NFC', 'PBSC', 'SJRSC', 'SSCF', 'UCF',
                                            'USF', 'VC'], EDF2005_ROWS)]))

# ---------------------------------------------------------------------------------------------------------------- EDF2085
h = '''<h2>Course Description</h2>
<p><strong>EDF2085 Teaching Diverse Populations</strong> (statewide title <em>Introduction to Diversity for Educators</em>) prepares future
teachers for classrooms whose students differ in culture, language, family background, ability and much else. It is one of the
lower-division courses Florida's teacher-education programmes expect before admission, and SCNS marks it as a common prerequisite. Seven
Florida public universities carry it, all at 3 credits, and every one requires <strong>field experience</strong>.</p>
<p>UCF, UNF and FAMU publish one shared description: <em>"Designed for the prospective educator, this course provides the opportunity to
explore issues of diversity, including an understanding of the influence of exceptionalities, culture, family, gender, sexual orientation,
socioeconomic status, religion, language of origin, ethnicity, and age upon the educational experience. Students will explore personal
attitudes toward diversity and exceptionalities. Students will be provided information on the Florida Educator Accomplished Practices,
Sunshine State Standards, and the Professional Educator Competencies."</em> UF's catalogue describes a <em>"survey of educational
demographics, foundations of prejudice, elements of culture, political and philosophical roots of diversity and commonality,
exceptionalities, and barriers to cultural understanding and diversity in the classroom."</em></p>
<h3>Two emphases: the classroom and the wider society</h3>
<p>Most carriers teach the course for the classroom: who Florida's students are, how differences affect learning, exceptionalities and
English language learners, and the teacher's own assumptions. Two universities frame it more widely. <strong>USF</strong> titles it
<em>Education, Diversity, and Global Society</em> and covers formal and informal education in a global society, with immigration, race,
gender, language, sexuality and ability. <strong>FSU</strong> describes cultural perspectives in the global community and diversity within
Florida's populations and school communities. A syllabus test: if most assignments are classroom cases, accommodations and lesson
adaptations, it is the classroom version; if they are readings on culture, migration and identity in society, it is the wider one. Both
carry the same number and count the same for transfer.</p>
''' + lo(
    ['Describe how culture, family, language of origin, socioeconomic status, religion, ethnicity, gender, age and exceptionality influence a '
     'student\'s experience of school.',
     'Examine one\'s own cultural assumptions and attitudes and how they could shape expectations of students.',
     'Describe the demographics of Florida and U.S. schools and their implications for teaching.',
     'Identify federal and state laws that protect students from discrimination, including laws on disability and on English language '
     'learners.',
     'Describe characteristics of students with exceptionalities and of English language learners, and typical classroom accommodations.',
     'Complete the required field experience with diverse populations of children and youth and reflect on it.'],
    ['Analyse the foundations of prejudice, stereotypes and discrimination and the barriers to cross-cultural understanding (UF, FSU).',
     'Relate global migration to local schools and communities: assimilation, acculturation and language discrimination (USF).',
     'Explain culturally responsive teaching and how to work with families and communities (commonly covered).',
     'Connect the course to the Florida Educator Accomplished Practices and the Professional Educator Competencies (UCF, UNF, FAMU).'],
    ['Dimensions of student diversity: culture, language, family, socioeconomic status, religion, ethnicity, gender, age, exceptionality.',
     'Personal values, assumptions and expectations.',
     'Demographics of Florida schools.',
     'Law and policy protecting students; students with exceptionalities; English language learners.',
     'Field experience with diverse populations.'],
    ['Prejudice, stereotypes and discrimination.',
     'Immigration and global society (USF).',
     'Family and community engagement.',
     'The FEAPs and Florida\'s standards.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + FEAP_LI + '''<li>Textbooks vary by university and section; buy the one your instructor names.</li>
</ul>
''' + TEACH_CAREERS + '''<h2>Where to Learn More</h2>
<ul>
<li>University pages: <a href="''' + UF2085 + '''">UF catalogue entry for EDF2085</a>; UF's <a href="''' + UF_EDS + '''">Educational Sciences
plan</a>, which lets EDF2085 or <a href="/courses/EEX2000">EEX2000</a> fill the same critical-tracking slot.</li>
<li>The usual companions in Florida's lower-division education core: <a href="/courses/EDF1005">EDF1005</a> or
<a href="/courses/EDF2005">EDF2005</a> (introduction to the teaching profession) and <a href="/courses/EME2040">EME2040</a> (technology for
educators). For exceptionalities in more depth: <a href="/courses/EEX2010">EEX2010</a> and <a href="/courses/EEX2000">EEX2000</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits, hours and field experience</h3>
''' + table([('Florida A&amp;M University (FAMU)', 'Introduction to Diversity for Educators w/Field Experiences', '3', 'not published; 15 field hours'),
             ('Florida International University (FIU)', 'Teaching Diverse Populations', '3', 'not published; field experience required'),
             ('Florida State University (FSU)', 'Teaching Diverse Populations', '3', 'not published'),
             ('University of Central Florida (UCF)', 'Introduction to Diversity for Educators', '3', 'not published; 15 field hours'),
             ('University of Florida (UF)', 'Teaching Diverse Populations', '3', 'not published; 30 field hours, 15 in a diverse setting'),
             ('University of North Florida (UNF)', 'Introduction to Diversity for Educators', '3', 'not published; 18 field hours'),
             ('University of South Florida (USF)', 'Education, Diversity, and Global Society', '3', 'not published')]) + '''
<p>All seven carry EDF2085 at <strong>3 credits</strong>; the guide's 45 contact hours are derived from ''' + CONV + ''' ⚠ The field hours
differ: <strong>15</strong> at UCF and FAMU, <strong>18</strong> at UNF, <strong>30 (15 in a diverse setting)</strong> at UF. UCF, UNF and
FAMU say the hours may not be done through film or the internet, so plan for real visits. The statewide inventory also shows older EDF2085
records at South Florida State and Tallahassee State; neither appears among the current SCNS offerings, so check with those colleges
before planning on them.</p>
<h3>Position and transfer</h3>
<p>Take it in the first two years, before applying to a teacher-education major. Most carriers list no prerequisite. UNF advises against taking
it in the same term as EDF1005. Because the number is the same at every carrier, the course transfers as itself between Florida public
institutions.</p>
''' + FIELD + ai('This course asks you to examine your own assumptions, and a tool cannot do that for you. Models also describe groups of students '
                 'by averages and stereotypes, which is exactly the habit the course teaches a teacher to drop: plan for the student in '
                 'front of you.')

write('EDF2085', 'EDF2085: Teaching Diverse Populations', h, 3, 45,
      'None listed at most of the seven Florida public universities that carry EDF2085 (FAMU, FIU, FSU, UCF, UF, UNF, USF). ⚠ Field experience '
      'is required at every carrier: 15 hours at UCF and FAMU, 18 at UNF, 30 (15 in a diverse setting) at UF, and not by film or internet. '
      'Florida requires fingerprinting and background screening for school field experiences, so start it in the first week. UNF advises '
      'not taking it in the same term as EDF1005. UF accepts EEX2000 in its place in one critical-tracking slot.',
      dict(summary='7 Florida public universities carry EDF2085, all at 3 credits; field hours differ (15 UCF/FAMU, 18 UNF, 30 UF).',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('FAMU', 'Florida A&M University', 'Introduction to Diversity for Educators w/Field Experiences', 3, None, '15 field hours.'),
                      off('FIU', 'Florida International University', 'Teaching Diverse Populations', 3, None, 'Field experience required.'),
                      off('FSU', 'Florida State University', 'Teaching Diverse Populations', 3, None, 'Global and Florida cultural perspectives.'),
                      off('UCF', 'University of Central Florida', 'Introduction to Diversity for Educators', 3, None, '15 field hours, not virtual.'),
                      off('UF', 'University of Florida', 'Teaching Diverse Populations', 3, None, '30 field hours, 15 in a diverse setting.'),
                      off('UNF', 'University of North Florida', 'Introduction to Diversity for Educators', 3, None, '18 field hours, not virtual.'),
                      off('USF', 'University of South Florida', 'Education, Diversity, and Global Society', 3, None, 'Global-society emphasis.')]))

# ---------------------------------------------------------------------------------------------------------------- EDF3609
h = '''<h2>Course Description</h2>
<div class="alert alert-info"><strong>Two public carriers, two audiences.</strong> Only the <em>University of Florida</em> and <em>Valencia
College</em> offer EDF3609 among Florida's public colleges and universities. Both publish a short description, and this guide is built from
those. Check your own syllabus before relying on the detail.</div>
<p><strong>EDF3609 Social and Historical Foundations of Education</strong> examines American schooling through sociology and history: what
schools are for, how they came to be organised as they are, and how they relate to the society around them. Both carriers offer it at 3
credits, but to different students:</p>
<ul>
<li><strong>UF</strong> (<em>Sociological and Historical Foundations of Education</em>): <em>"A sociological and historical analysis of
schooling in American society. Aims of education are examined in relation to social structures, institutions and values; subcultures; social
stratification; school law; and democracy and the sociology of the teaching profession."</em> Prerequisite: junior standing or department
permission. It is a specialization course in UF's Educational Sciences major.</li>
<li><strong>Valencia</strong> teaches it inside its <strong>Educator Preparation Institute</strong>, an alternative certification route for
people who already hold a bachelor's degree: <em>"This course provides Florida Educator Accomplished Practices-aligned knowledge and skills for
teachers and prospective teachers to examine education and American public schools through the lenses of sociology and history."</em>
Prerequisite: admission to the EPI or department approval.</li>
</ul>
''' + lo(
    ['Interpret the historical developments that shaped American public schooling and explain how they inform schools today (Valencia; '
     'UF\'s historical analysis).',
     'Examine the aims of education in relation to social structures, institutions and values, including social stratification (UF).',
     'Explain the legal framework of schooling and the legal remedies created to address challenges facing students and schools (UF school '
     'law; Valencia).',
     'Relate the ethical responsibilities of an educator to students, the public and the profession (Valencia; UF sociology of the teaching '
     'profession).'],
    ['Analyse the role and impact of assessment and accountability on learning (Valencia).',
     'Critique reform movements in education through sociological and historical lenses (Valencia).',
     'Discuss the relationship between schooling and democracy, and the place of subcultures in schools (UF).'],
    ['History of American public education.',
     'Sociology of schooling: aims, institutions, values, stratification.',
     'School law and legal remedies.',
     'The teaching profession and its ethics.'],
    ['Assessment and accountability.',
     'Reform movements.',
     'Schooling and democracy; subcultures.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + FEAP_LI + '''<li>Readings vary by institution and section; buy or borrow what your instructor names.</li>
</ul>
<h2>Career Pathways</h2>
<p>At Valencia the course is one step toward a Florida professional teaching certificate for career changers. At UF it is part of a non-certifying
Educational Sciences degree that leads to work in education settings outside the classroom or to graduate study.</p>
<ul>
''' + onet('25-2021.00', 'Elementary School Teachers, Except Special Education', 'Teaching, through Valencia\'s Educator Preparation Institute ') \
    + onet('25-2031.00', 'Secondary School Teachers, Except Special and Career/Technical Education', 'Secondary teaching ') \
    + onet('25-9031.00', 'Instructional Coordinators', 'Curriculum and instruction work, usually after a master\'s degree ') + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The institutions' own pages: <a href="''' + UF3609 + '''">UF catalogue entry</a>, <a href="''' + UF_EDS + '''">UF Educational Sciences plan</a>,
<a href="''' + VC + '''">Valencia EDF course list</a> and <a href="''' + VC_EPI + '''">Valencia teacher preparation</a>.</li>
<li>The same ground under other Florida numbers: <a href="/courses/EDF3604">EDF3604</a> Schools and Society (UF, USF), and the foundations
part of <a href="/courses/EDF1005">EDF1005</a>/<a href="/courses/EDF2005">EDF2005</a> (introduction to the teaching profession).</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and hours</h3>
''' + table([('University of Florida (UF)', 'Sociological and Historical Foundations of Education', '3', 'not published'),
             ('Valencia College', 'Social and Historical Foundations of Education', '3', 'not published (Valencia lists 3 contact hours a week)')]) + '''
<p>Both carry EDF3609 at <strong>3 credits</strong>; the guide's 45 contact hours are derived from ''' + CONV + '''</p>
<h3>Who can enrol</h3>
<p>⚠ The two carriers admit different students. UF requires junior standing or department permission. Valencia restricts it to its Educator
Preparation Institute, which admits people holding a bachelor's degree with at least a 2.5 GPA and a Statement of Status of Eligibility from
the Florida Department of Education. In Valencia's EPI the course is one of the prerequisites for the clinical field experience course
EDF3940 (60 hours in a PK-12 classroom).</p>
<h3>Transfer</h3>
<p>The number is the same at both, so it transfers as itself, but at a 3000 level it is upper-division credit. A Valencia EPI completer's
credit is meant for certification rather than for a degree; ask the receiving university how it will count.</p>
''' + ai('In a history and sociology course the risk is a confident summary that flattens a contested question or invents a court case or a '
         'date; check every case and law you cite against a primary or official source.')

write('EDF3609', 'EDF3609: Social and Historical Foundations of Education', h, 3, 45,
      'UF: junior standing or higher, or department permission. Valencia College: admission to its Educator Preparation Institute (a bachelor\'s '
      'degree with at least a 2.5 GPA and a Statement of Status of Eligibility from the Florida Department of Education) or department '
      'approval. These are the only two Florida public institutions that offer EDF3609, and they teach it to different students: a UF '
      'Educational Sciences course versus an alternative-certification course for career changers.',
      dict(summary='Only UF and Valencia offer EDF3609 among Florida public institutions, both at 3 credits; neither publishes contact hours '
                   '(Valencia lists 3 a week).',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('UF', 'University of Florida', 'Sociological and Historical Foundations of Education', 3, None,
                          'Junior standing or department permission. Educational Sciences specialization course.'),
                      off('VC', 'Valencia College', 'Social and Historical Foundations of Education', 3, None,
                          'Educator Preparation Institute only (alternative certification).')]))

# ---------------------------------------------------------------------------------------------------------------- DEP2002
DEP_ROWS = [('Broward College', 'Developmental Psychology I: Child Psychology', 'none', 'birth through adolescence; Gordon Rule writing'),
            ('Florida State College at Jacksonville (FSCJ)', 'Foundations of Child and Adolescent Psychology', 'PSY1012; ENC1101 placement',
             'conception through adolescence; publishes 45 contact hours'),
            ('Lake-Sumter State College (LSSC)', 'Psychology of Child Development', 'C or higher in PSY2012', 'birth through adolescence'),
            ('Pasco-Hernando State College (PHSC)', 'Child Psychology', 'PSY1012', 'birth to adolescence; Gordon Rule writing, C or higher'),
            ('State College of Florida (SCF)', 'Child Development', 'PSY2012, C or better', 'birth through adolescence'),
            ('Santa Fe College', 'Introduction to Child Psychology', 'not stated in the record', 'conception to puberty'),
            ('St. Johns River State College', 'Child Psychology', 'PSY2012 or DEP2004, C or higher', 'birth to middle childhood'),
            ('University of North Florida (UNF)', 'Foundations of Child and Adolescent Psychology', 'not stated in the record',
             'conception through adolescence; applied to teaching and parenting')]

h = '''<h2>Course Description</h2>
<p><strong>DEP2002 Child Psychology</strong> (statewide title <em>Introduction to Developmental Psychology through Adolescence</em>) is the
lower-division psychology course on how children develop, physically, cognitively, socially and emotionally, from conception or birth to
adolescence. Eight Florida public institutions carry it, all at 3 credits. It is taught by psychology departments, and future teachers,
nurses, early-childhood workers and parents all take it.</p>
<p>FSCJ's description is typical: <em>"This course examines the development from conception through adolescence within the
biological/physical, cognitive, and socioemotional domains. Principles of development, developmental theories, research methods, and the
influence of culture/diversity on development will also be studied."</em> UNF orients its version <em>"toward an applied understanding of
child and adolescent development and therefore application to teaching and/or parenting needs."</em></p>
<h3>Where the age range ends</h3>
<p>Most carriers run through adolescence. ⚠ <strong>St. Johns River State</strong> describes the course as birth to <strong>middle
childhood</strong>, and <strong>Santa Fe</strong> as conception to <strong>puberty</strong>, so adolescence may get little or no time there.
If a programme needs adolescent development (for example, middle or high school teaching), check the syllabus.</p>
<h3>Not the same as DEP2004</h3>
<p><a href="/courses/DEP2004">DEP2004</a> Human Growth and Development covers the <strong>whole lifespan</strong>, conception to death, and is far
more widely offered (about 30 public carriers). DEP2002 stops at adolescence and goes deeper into childhood. They are different courses, not two
numbers for one; programmes that name one do not automatically accept the other. Future teachers may instead be asked for
<a href="/courses/EDF2130">EDF2130</a> Child and Adolescent Development for Educators, which applies the same material to classrooms.</p>
''' + lo(
    ['Describe the major theories of child development (for example Piaget, Vygotsky, Erikson, Freud, Bronfenbrenner, behavioural and '
     'information-processing approaches) and compare what each explains.',
     'Explain how heredity and environment interact in development, including genetics and epigenetics.',
     'Describe prenatal development, birth and the newborn, including hazards during pregnancy.',
     'Describe physical, brain and motor development, cognitive and language development, and social, emotional and personality development '
     'through childhood (and, at most carriers, adolescence).',
     'Identify the research methods used to study children and evaluate research findings.',
     'Explain the influence of family, school, culture and diversity on development.'],
    ['Apply developmental theory and research to teaching and parenting (UNF).',
     'Distinguish typical development from development outside the usual norms (LSSC).',
     'Write about child development to Gordon Rule standards (Broward, PHSC).',
     'Explain moral development, gender development and theory of mind (FSCJ topic list).'],
    ['History of the field; theories and research methods.',
     'Genetics, conception, prenatal development and birth.',
     'Physical and brain development, health and nutrition, motor development.',
     'Cognitive development and language.',
     'Socioemotional development: attachment, self, family and peers.',
     'Culture and diversity in development.'],
    ['Adolescence (absent or brief where the course ends at middle childhood or puberty).',
     'Moral and gender development; theory of mind; intelligence.',
     'Applications to the classroom and to parenting.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Textbooks vary by college; records name Berger, <em>The Developing Person Through Childhood and Adolescence</em> (LSSC) and Papalia,
<em>A Child's World</em> (St. Johns River, an older edition). Buy the edition your instructor names.</li>
<li>Free texts: <a href="''' + LT + '''"><em>Child Growth and Development</em></a> by Paris, Ricardo, Rymond and Johnson (College of the
Canyons, on LibreTexts; CC BY), conception through adolescence; and the lifespan development chapter of OpenStax
<a href="''' + OSP + '''"><em>Psychology 2e</em></a>.</li>
<li>The <a href="''' + HCDC + '''">Center on the Developing Child at Harvard University</a>: short free explanations of brain development,
"serve and return" interaction and toxic stress.</li>
</ul>
<h2>Career Pathways</h2>
<p>An introductory course is a foundation, not a qualification. It supports work and further study in:</p>
<ul>
''' + onet('25-2011.00', 'Preschool Teachers, Except Special Education', 'Early childhood education ') \
    + onet('25-2021.00', 'Elementary School Teachers, Except Special Education', 'Elementary teaching ') \
    + onet('21-1021.00', 'Child, Family, and School Social Workers', 'Child and family social work ') \
    + onet('19-3034.00', 'School Psychologists', 'School psychology (a graduate degree) ') \
    + onet('39-9011.00', 'Childcare Workers', 'Child care ') + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>A college page: <a href="''' + PHSC_DEP + '''">Pasco-Hernando State College catalogue entry for DEP2002</a>.</li>
<li>Related Florida courses: <a href="/courses/DEP2004">DEP2004</a> (whole lifespan), <a href="/courses/EDF2130">EDF2130</a> (development for
educators), <a href="/courses/PSY2012">PSY2012</a> (general psychology, the usual prerequisite).</li>
</ul>
<h2>Special Information</h2>
<h3>Credits, prerequisites and age range by institution</h3>
''' + table(DEP_ROWS, head=('Institution', 'Its title', 'Prerequisite', 'Age range and notes')) + '''
<p>All eight carry DEP2002 at <strong>3 credits</strong>. FSCJ publishes <strong>45 contact hours</strong>; the others publish none, and 45 is
also ''' + CONV + '''</p>
<h3>Prerequisites</h3>
<p>⚠ Several colleges require general psychology first: PSY2012 (State College of Florida and Lake-Sumter with a C; St. Johns River accepts
PSY2012 or DEP2004, with a C) or PSY1012 (FSCJ and Pasco-Hernando, which use that number for general psychology). Broward lists none. Check
your own college before registering.</p>
<h3>Gordon Rule writing</h3>
<p>At Broward and Pasco-Hernando, DEP2002 is a Gordon Rule writing course and needs a grade of C or higher to count toward that requirement.
Expect substantial graded writing there.</p>
''' + ai('A model gives the textbook norm: the stage, the age, the milestone. Children reach milestones at different rates, so check any claim '
         'about what is "normal" against your text, and never describe a real child you know in an AI prompt.').replace(
    'AI assistants can explain a term, summarise a court case or a law, and suggest questions for a classroom observation.',
    'AI assistants can explain a theory and compare two theorists.').replace(
    ' Florida education law and certification rules change often, and a model trained on older text will state an out-of-date rule '
    'confidently; check every requirement against the statute, the State Board rule or your college\'s advisor.',
    ' Models trained on older text also repeat ideas research has not supported, such as teaching to a child\'s "learning style".').replace(
    'from a field placement ', '')

write('DEP2002', 'DEP2002: Child Psychology', h, 3, 45,
      'Varies. General psychology first at several of the 8 Florida public carriers: PSY2012 with a C at State College of Florida and '
      'Lake-Sumter; PSY2012 or DEP2004 with a C at St. Johns River; PSY1012 at FSCJ (with ENC1101 placement) and Pasco-Hernando. Broward lists '
      'none. ⚠ At Broward and Pasco-Hernando it is a Gordon Rule writing course (C or higher). ⚠ Not the same course as DEP2004 (whole '
      'lifespan). St. Johns River ends at middle childhood and Santa Fe at puberty, so check the syllabus if you need adolescence.',
      dict(summary='8 Florida public institutions carry DEP2002, all at 3 credits; FSCJ publishes 45 contact hours. Prerequisites and the end '
                   'of the age range differ.',
           hours_source='mixed', derived_contact_hours=45, derivation=CONV + ' FSCJ publishes 45.',
           offerings=[off('BC', 'Broward College', 'Developmental Psychology I: Child Psychology', 3, None, 'No prerequisite; Gordon Rule writing.'),
                      off('FSCJ', 'Florida State College at Jacksonville', 'Foundations of Child and Adolescent Psychology', 3, 45,
                          'PSY1012 and ENC1101 placement.'),
                      off('LSSC', 'Lake-Sumter State College', 'Psychology of Child Development', 3, None, 'C or higher in PSY2012.'),
                      off('PHSC', 'Pasco-Hernando State College', 'Child Psychology', 3, None, 'PSY1012; Gordon Rule writing, C or higher.'),
                      off('SCFMS', 'State College of Florida, Manatee-Sarasota', 'Child Development', 3, None, 'PSY2012 with a C or better.'),
                      off('SFC', 'Santa Fe College', 'Introduction to Child Psychology', 3, None, 'Conception to puberty.'),
                      off('SJRSC', 'St. Johns River State College', 'Child Psychology', 3, None,
                          'PSY2012 or DEP2004 with a C or higher; birth to middle childhood.'),
                      off('UNF', 'University of North Florida', 'Foundations of Child and Adolescent Psychology', 3, None,
                          'Applied to teaching and parenting.')]))

# ---------------------------------------------------------------------------------------------------------------- EEX2000
h = '''<h2>Course Description</h2>
<p><strong>EEX2000</strong> (statewide title <em>Orientation to Special Education</em>) is a lower-division introduction to disability and
exceptional student education. Three Florida public institutions carry it, all at 3 credits, and they teach it in two different ways.</p>
<h3>Two versions</h3>
<ul>
<li><strong>Exceptional student education for future teachers: Miami Dade College</strong> (<em>Introduction to Exceptional Student
Education</em>) and <strong>FSCJ</strong> (<em>Introduction to Exceptional Child Education</em>). Miami Dade: <em>"The student will learn about the
history, legal issues, and legislation related to exceptional student education in K–12. The student will learn about the differing types of
exceptionalities, supports, and accommodations provided for students with differing learning profiles from birth to adulthood."</em> FSCJ
surveys the categories: intellectual and learning disabilities, emotional and behavioural disorders, autism, communication disorders,
deafness and hearing loss, blindness and low vision, ADHD, health and physical impairments, low-incidence disabilities, and gifted and talented
students.</li>
<li><strong>Disability in everyday life: the University of Florida</strong> (<em>Impact of Disabilities: Home, Community and Workplace</em>):
<em>"How disabilities impact the lives of individuals who have disabling conditions and how the presence of individuals with disabilities
enhances diversity in a variety of settings. The impact of disabilities in home, community and work environments. Physical, cognitive and
emotional/behavioral disabilities are considered."</em> It belongs to UF's Disabilities in Society minor, which is open to students in every
college, and it is not a classroom-methods course.</li>
</ul>
<p>A syllabus test: if the course covers IEPs, eligibility, assessment and classroom accommodations, it is the teacher-preparation version; if
it covers living, working and taking part in the community with a disability, it is UF's.</p>
<h3>The more common number: EEX2010</h3>
<p>Most Florida colleges teach the introductory exceptional-education course as <a href="/courses/EEX2010">EEX2010</a> (18 public carriers,
including UCF, FIU, Valencia, Daytona State and St. Petersburg). No public institution carries both EEX2000 and EEX2010. The Miami Dade and FSCJ
versions cover much the same ground as EEX2010; if a programme names EEX2010, keep the syllabus and ask whether EEX2000 counts.</p>
''' + lo(
    ['Describe the major categories of exceptionality, including giftedness, and their characteristics.',
     'Explain how a disability can affect a person\'s learning, daily life and participation.',
     'Identify the main federal and state laws protecting students and people with disabilities (IDEA, Section 504, the ADA) and the rights '
     'they give.',
     'Describe supports, accommodations and the least restrictive environment.'],
    ['Describe the history and legal foundations of exceptional student education, including eligibility and classification (Miami Dade, '
     'FSCJ).',
     'Review the required parts of IEPs, family support plans, 504 plans and transition plans (Miami Dade).',
     'Explain the purposes of assessment and the research on disproportionate representation in exceptional student education (Miami Dade).',
     'Recognise the responsibilities of families and the importance of family involvement (FSCJ).',
     'Analyse the impact of disability in home, community and work settings, and disability as part of diversity (UF).'],
    ['Categories of exceptionality and their characteristics.',
     'Law and rights: IDEA, Section 504, the ADA.',
     'Supports, accommodations and inclusion.'],
    ['History of exceptional student education; eligibility; IEPs and transition plans; assessment (teacher-preparation version).',
     'Families and advocacy organisations.',
     'Disability at home, in the community and at work; employment (UF version).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Miami Dade College's <a href="''' + MDC_EEX + '''">EEX2000 competency list</a>: a detailed public outline of the teacher-preparation
version.</li>
<li>The <a href="''' + CEC + '''">Council for Exceptional Children</a>: the main professional association for special educators, with free topic
pages on IEPs, Universal Design for Learning and positive behaviour supports.</li>
''' + FEAP_LI + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + onet('25-2052.00', 'Special Education Teachers, Kindergarten and Elementary School', 'Exceptional student education teaching ') \
    + onet('25-9042.00', 'Teaching Assistants, Preschool, Elementary, Middle, and Secondary School, Except Special Education',
           'Paraprofessional work ') \
    + onet('21-1093.00', 'Social and Human Service Assistants', 'Disability services and human services ') \
    + onet('21-1015.00', 'Rehabilitation Counselors', 'Vocational rehabilitation (a master\'s degree) ') + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The institutions' own pages: <a href="''' + UFEEX + '''">UF catalogue entry</a> and the <a href="''' + UF_DIS + '''">UF Disabilities in Society
minor</a>; <a href="''' + MDC_EEX + '''">Miami Dade competencies</a>.</li>
<li>Related Florida courses: <a href="/courses/EEX2010">EEX2010</a> (the more common introduction), <a href="/courses/EDF2085">EDF2085</a>
(diversity for educators; UF lets EEX2000 or EDF2085 fill the same critical-tracking slot in its Educational Sciences major).</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and hours</h3>
''' + table([('Florida State College at Jacksonville (FSCJ)', 'Introduction to Exceptional Child Education', '3', 'not published'),
             ('Miami Dade College (MDC)', 'Introduction to Exceptional Student Education', '3', 'not published'),
             ('University of Florida (UF)', 'Impact of Disabilities: Home, Community and Workplace', '3', 'not published')]) + '''
<p>All three carry EEX2000 at <strong>3 credits</strong>; the guide's 45 contact hours are derived from ''' + CONV + '''</p>
<h3>Prerequisites and position</h3>
<p>Miami Dade requires <a href="/courses/EDF1005">EDF1005</a> (introduction to the education profession) first; FSCJ and UF list none. In UF's
<a href="''' + UF_EDS + '''">Educational Sciences plan</a> EEX2000 is an alternative to EDF2085 in one critical-tracking slot. ⚠ The UF version
is about disability in society, not about teaching; a teacher-education programme that wants an exceptional-education introduction may not
accept it in place of EEX2010.</p>
''' + ai('Models often describe a disability by its diagnostic label, which is the habit this course teaches you to replace with attention to '
         'the individual person and what they need. Use person-first or identity-first language as your instructor and the community you work '
         'with prefer, and check any legal claim (IDEA, Section 504, Florida rules) against an official source.')

write('EEX2000', 'EEX2000: Orientation to Special Education', h, 3, 45,
      'Miami Dade College: EDF1005 first. FSCJ and UF: none listed. These are the only three Florida public institutions that carry EEX2000, all '
      'at 3 credits. ⚠ UF teaches a different version (Impact of Disabilities: Home, Community and Workplace, in its Disabilities in Society '
      'minor) from the teacher-preparation version at Miami Dade and FSCJ. ⚠ Most Florida colleges number the introduction to exceptional '
      'education EEX2010; if your programme names EEX2010, ask whether EEX2000 counts.',
      dict(summary='Only FSCJ, Miami Dade and UF carry EEX2000 among Florida public institutions, all at 3 credits; none publishes contact hours.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('FSCJ', 'Florida State College at Jacksonville', 'Introduction to Exceptional Child Education', 3, None,
                          'Survey of exceptionality categories. No prerequisite.'),
                      off('MDC', 'Miami Dade College', 'Introduction to Exceptional Student Education', 3, None, 'Prerequisite EDF1005.'),
                      off('UF', 'University of Florida', 'Impact of Disabilities: Home, Community and Workplace', 3, None,
                          'Disabilities in Society minor; disability in daily life, not classroom methods.')]))
