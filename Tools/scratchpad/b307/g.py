# -*- coding: utf-8 -*-
"""Batch 307: drafts for EDF3214, EDF4604, EDF3514, DEP2102, EDF2720.
    python scratchpad/b307/g.py   (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import lo, off, table, write  # noqa: E402

CONV = "Florida's convention of 15 contact hours per credit for a lecture course."
# Institution pages (each fetched 2026-12-17)
VC = 'https://catalog.valenciacollege.edu/coursedescriptions/coursesoffered/edf/'
SSC2720 = 'https://www.seminolestate.edu/catalog/courses/edf2720'
UF3514 = 'https://catalog.ufl.edu/search/?P=EDF%203514'
UF3604 = 'https://catalog.ufl.edu/search/?P=EDF%203604'
SPC_DEP = 'https://courses.spcollege.edu/description/DEP-2102/expopup'
SPC_3214 = 'https://courses.spcollege.edu/description/EDF-3214/expopup'
SPC_4604 = 'https://courses.spcollege.edu/description/EDF-4604/expopup'
CC_DEP = 'https://www.chipola.edu/archived-course-syllabi/dep2102/'
CC_3214 = 'https://www.chipola.edu/archived-course-syllabi/edf3214/'
# Florida law and open materials (each fetched 2026-12-17)
FEAP = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-5-065'
PPC = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-10-081'
FTCE = 'https://www.fl.nesinc.com/'
DCF = 'https://www.myflfamilies.com/services/abuse/abuse-hotline'
S1012 = 'https://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=1000-1099/1012/Sections/1012.32.html'
S1006 = 'https://www.flsenate.gov/Laws/Statutes/2026/1006.07'
S1002 = 'https://www.flsenate.gov/Laws/Statutes/2026/1002.22'
S1003 = 'https://www.flsenate.gov/Laws/Statutes/2026/1003.21'
FERPA = 'https://studentprivacy.ed.gov/ferpa'
LT = ('https://socialsci.libretexts.org/Bookshelves/Early_Childhood_Education/General_Child_Development/'
      'Child_Growth_and_Development_(Paris_Ricardo_Rymond_and_Johnson)')
OSP = 'https://openstax.org/books/psychology-2e/pages/9-introduction'
HCDC = 'https://developingchild.harvard.edu/'


def onet(code, name, note=''):
    return ('<li>%s(O*NET <a href="https://www.onetonline.org/link/summary/%s">%s %s</a>)</li>\n'
            % (note, code, code, name))


TEACH_CAREERS = ('<h2>Career Pathways</h2>\n<p>An education course does not qualify anyone to teach by itself. Florida educator '
                 'certification needs a bachelor\'s degree, passing scores on the Florida Teacher Certification Examinations and, for a '
                 'professional certificate, a state-approved preparation route.</p>\n<ul>\n'
                 + onet('25-2021.00', 'Elementary School Teachers, Except Special Education', 'Elementary teaching ')
                 + onet('25-2022.00', 'Middle School Teachers, Except Special and Career/Technical Education', 'Middle school teaching ')
                 + onet('25-2031.00', 'Secondary School Teachers, Except Special and Career/Technical Education', 'High school teaching ')
                 + onet('25-2052.00', 'Special Education Teachers, Kindergarten and Elementary School', 'Exceptional student education ')
                 + onet('25-9042.00', 'Teaching Assistants, Preschool, Elementary, Middle, and Secondary School, Except Special Education',
                        'Paraprofessional work while studying ')
                 + '</ul>\n')

FIELD = ('<h3>Field hours, background screening and reporting</h3>\n'
         '<p>⚠ Field hours in a school mean <strong>background screening first</strong>: Florida law requires people doing a field experience '
         'in a district, lab or charter school to be fingerprinted and screened (<a href="' + S1012 + '">section 1012.32, Florida '
         'Statutes</a>), and colleges note that the district may charge a fee. Clearance takes time, so <strong>start it in the first week of '
         'term</strong>. Keep children\'s names out of journals and assignments (FERPA protects student records). Chapter 39 of the Florida '
         'Statutes makes teachers mandatory reporters: known or suspected child abuse, neglect or abandonment is reported to the '
         '<a href="' + DCF + '">Florida Abuse Hotline</a>, 1-800-96-ABUSE (1-800-962-2873), 24 hours a day; call 911 if a child is in immediate '
         'danger. Tell your supervising teacher too.</p>\n')

FEAP_LI = ('<li><a href="' + FEAP + '">Rule 6A-5.065, Florida Administrative Code: the Florida Educator Accomplished Practices '
           '(FEAPs)</a>, the standards Florida teacher-preparation courses are written against.</li>\n'
           '<li><a href="' + FTCE + '">Florida Teacher Certification Examinations (FTCE)</a>: the official testing site, including the '
           'Professional Education test.</li>\n')

LSTYLE = ('Several college descriptions of this course still name <strong>"learning styles"</strong>. Know the idea, but know too that '
          'research has not supported the claim that matching teaching to a student\'s preferred style improves learning (the best-known '
          'review is Pashler, McDaniel, Rohrer and Bjork, 2008); current teacher preparation stresses evidence-based practices and '
          'differentiation by what a student knows and needs.')


def ai(lead, extra, law=True):
    return ('<h2>AI Integration (Optional)</h2>\n<p>' + lead + ' ' + extra
            + (' Florida education law and rules change often, and a model trained on older text will state an out-of-date rule '
               'confidently; check every requirement against the statute, the State Board rule or your advisor.' if law else '')
            + ' Never put a real child\'s name, behaviour or records into an AI tool, and follow your instructor\'s policy on AI-assisted '
            'work.</p>')


# ---------------------------------------------------------------------------------------------------------------- EDF3214
EDF3214_ROWS = [
    ('Chipola College (CC)', 'Human Development and Learning', 'PSY2012 or consent of the department',
     'Learning theories, intelligence and assessment, linked to classroom behaviour; text Santrock, <em>Educational Psychology</em>'),
    ('College of the Florida Keys (CFK)', 'Human Development and Learning', 'not in the record',
     'At least 15 hours of field experience; district background check'),
    ('Florida SouthWestern State (FSW)', 'Human Development and Learning',
     'PSY2012 or DEP2004, and admission to the B.S. in Education (or permission)', 'K-12; observation in a K-12 field experience'),
    ('Indian River State (IRSC)', 'Human Development and Learning', 'none',
     'At least 15 hours of school visits; background-check fee; K-12'),
    ('North Florida College (NFC)', 'Human Development and Learning/Child Development', 'not in the record', 'no description published'),
    ('Northwest Florida State (NWFSC)', 'Human Development and Learning',
     'upper-division standing; EDG3410C and EDG3343 listed with it', 'grade of C or better required; listed for summer'),
    ('State College of Florida (SCF)', 'Child/Adolescent Development &amp; Learning', 'not in the record', 'K-12 ages and stages'),
    ('St. Johns River State (SJR State)', 'Human Development and Learning', 'admission to the B.S. in Early Childhood Education',
     '⚠ early childhood: developmentally appropriate practice, early literacy, brain development'),
    ('St. Petersburg College (SPC)', 'Student Development &amp; Learning Principles K-12',
     'admission to an SPC education B.S. (ESE, Elementary, Educational Studies and others)', 'K-12; self-concept, motivation, intelligence, assessment'),
    ('University of South Florida (USF)', 'Human Development and Learning', 'not in the record',
     '⚠ adolescence: neurological, cognitive and social development of youth; second-language learning'),
]

h = '''<h2>Course Description</h2>
<p><strong>EDF3214 Human Development and Learning</strong> (statewide title <em>The Teaching and Learning Process</em>) is the
educational-psychology course of a Florida bachelor's degree in education: how students develop, how they learn, and what that means for a
teacher's decisions. Ten Florida public institutions carry it, all at 3 credits. Nine are state colleges that award their own bachelor's
degrees in education (Chipola, Florida Keys, Florida SouthWestern, Indian River, North Florida, Northwest Florida, State College of Florida,
St. Johns River, St. Petersburg); the tenth is the University of South Florida.</p>
<p>The common description, used almost word for word at Florida SouthWestern, State College of Florida and St. Petersburg, says the course
<em>"is designed to cover principles of learning, teacher candidate development, and their applications to learning/teaching situations.
Self-concept, motivation, views of intelligence, and assessment are examined with opportunities to analyze teaching/learning episodes and to
develop a repertoire of teaching approaches. Emphasis is placed on the interaction between the role of the teacher and the needs and
learning styles of students at various developmental ages and stages."</em> (Florida SouthWestern's wording.)</p>
<h3>Which ages: it depends on the programme</h3>
<p>Most carriers teach the course across K-12. Two point it at one age band: ⚠ <strong>St. Johns River</strong> teaches it inside its
early childhood B.S. (developmentally appropriate practice, early literacy, brain development, early childhood programme models), and
⚠ <strong>USF</strong> describes an overview of <em>"neurological, cognitive, and social-personality development during adolescence"</em>
with theories of learning, motivation and emotion. If you transfer, the topics you covered may lean toward a different age group from your
new programme's.</p>
<h3>Related numbers</h3>
<p>Florida teaches the same ground under several numbers: <a href="/courses/EDF3210">EDF3210</a> Psychology in Education (FAMU, FAU, UF),
<a href="/courses/EDF2130">EDF2130</a> Child and Adolescent Development for Educators (lower division), and
<a href="/courses/EDF3122">EDF3122</a> and <a href="/courses/EDF3132">EDF3132</a> (development by age band). They are separate courses;
a programme that names one does not automatically accept another, so keep the syllabus.</p>
''' + lo(
    ['Compare the major theories of human development (cognitive, social-emotional, moral and physical) and explain what each implies for '
     'teaching.',
     'Explain the principal theories of learning (behavioural, cognitive and information-processing, constructivist and social) and how '
     'memory, retrieval and transfer work.',
     'Explain motivation and self-concept and their effect on learning.',
     'Discuss views of intelligence and how intelligence and achievement are assessed.',
     'Analyse teaching and learning episodes or case studies and choose approaches that fit students\' developmental needs.',
     'Plan for differences among learners, including students with disabilities and English language learners.'],
    ['Write developmentally appropriate objectives and assessments from Florida\'s state academic standards (Indian River, Florida Keys).',
     'Recognise signs of child abuse, substance abuse and severe emotional distress, and know to whom to report them (Indian River, Florida '
     'Keys).',
     'Apply developmentally appropriate practice and early literacy development to early childhood settings (St. Johns River).',
     'Explain adolescent brain, cognitive and social development and second-language acquisition in adolescence (USF).',
     'Relate theory to behaviour observed in a 15-hour or longer school field experience (Indian River, Florida Keys, Florida '
     'SouthWestern).'],
    ['Theories of development: Piaget, Vygotsky, Erikson, Kohlberg, Bronfenbrenner; brain development.',
     'Theories of learning: behaviourism, cognitive and information-processing, constructivism, social cognitive theory.',
     'Motivation, self-concept and self-efficacy.',
     'Intelligence, individual differences and assessment.',
     'Classroom applications: managing learning environments, differentiation, the role of the teacher.'],
    ['Early childhood development and early literacy (where the course serves an early childhood degree).',
     'Adolescent development and second-language learning (USF).',
     'Disabilities and exceptionalities.',
     'Florida\'s state academic standards and the FEAPs.',
     'School observation hours.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Texts named in college records: Santrock, <em>Educational Psychology</em> (Chipola, 7th edition); Durwin and Reese-Weber,
<em>EdPsych Modules</em> (Indian River, 4th edition). Buy the edition your instructor names.</li>
''' + FEAP_LI + '''<li>A free text: Seifert and Sutton, <em>Educational Psychology</em>, on LibreTexts.</li>
</ul>
''' + TEACH_CAREERS + '''<h2>Where to Learn More</h2>
<ul>
<li>College pages: <a href="''' + SPC_3214 + '''">St. Petersburg College</a>, <a href="''' + CC_3214 + '''">Chipola College (archived
syllabus record)</a>.</li>
<li>Related Florida courses: <a href="/courses/EDF3210">EDF3210</a>, <a href="/courses/EDF2130">EDF2130</a>,
<a href="/courses/DEP2004">DEP2004</a> (human growth and development, often the prerequisite), <a href="/courses/PSY2012">PSY2012</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits, prerequisites and emphasis by institution</h3>
''' + table(EDF3214_ROWS, head=('Institution', 'Its title', 'Prerequisite', 'Notes')) + '''
<p>All ten carry EDF3214 at <strong>3 credits</strong>. Northwest Florida lists 3 contact hours a week; no other carrier publishes hours. The
guide's 45 contact hours are derived from ''' + CONV + ''' Field hours come on top.</p>
<h3>Admission comes first at most colleges</h3>
<p>⚠ At Florida SouthWestern, St. Johns River and St. Petersburg the course is open only to students admitted to the college's bachelor's
programme in education, and Northwest Florida requires upper-division standing. It is a junior-level course in those programmes, taken after
general psychology or human development (PSY2012 or DEP2004). St. Petersburg's course page marks the programmes it lists as
"(Historical)", so ask SPC which current programme uses the course.</p>
<h3>A note on "learning styles"</h3>
<p>''' + LSTYLE + '''</p>
''' + FIELD + ai('AI assistants can explain a theory, compare two theorists and suggest questions for a classroom observation.',
                 'They also repeat ideas research has not supported, "learning styles" among them, so check claims against your text.',
                 law=False)

write('EDF3214', 'EDF3214: Human Development and Learning', h, 3, 45,
      'Varies across the 10 Florida public carriers. Admission to the college\'s bachelor\'s programme in education at Florida SouthWestern '
      '(with PSY2012 or DEP2004), St. Johns River (early childhood B.S.) and St. Petersburg; upper-division standing at Northwest Florida '
      '(grade of C required); PSY2012 or consent at Chipola; none at Indian River. ⚠ Indian River and Florida Keys require at least 15 hours '
      'in schools, so start district background screening in the first week. ⚠ St. Johns River teaches it for early childhood and USF for '
      'adolescence; check which ages your programme needs.',
      dict(summary='10 Florida public institutions carry EDF3214, all at 3 credits; only Northwest Florida publishes hours (3 a week). '
                   'Nine are state colleges with education bachelor\'s degrees.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off(c, r[0].split(' (')[0], r[1].replace('&amp;', '&'), 3, None, r[2] + '.')
                      for c, r in zip(['CC', 'CFK', 'FSWSC', 'IRSC', 'NFC', 'NWFSC', 'SCFMS', 'SJRSC', 'SPC', 'USF'], EDF3214_ROWS)]))

# ---------------------------------------------------------------------------------------------------------------- EDF4604
h = '''<h2>Course Description</h2>
<p><strong>EDF4604</strong> (statewide title <em>Foundations of Education</em>) is an upper-division course on education's place in American
society. Two Florida public institutions carry it, both at 3 credits, and ⚠ <strong>they teach quite different courses under the
number</strong>.</p>
<h3>Florida International University: Cultural and Social Foundations of Education</h3>
<p>FIU's course <em>"examines the realities of teaching and learning in the U.S. in relation to effective school, teacher, and student
performance."</em> Its stated outcomes: students <em>compare pedagogical frameworks</em>, <em>investigate policies that impact
education</em> and <em>examine educational practices</em>. FIU lists no prerequisite, offers it fall, spring and summer, and marks it a
<strong>Global Learning</strong> course.</p>
<h3>St. Petersburg College: Education in America</h3>
<p>SPC's course <em>"will examine the role of education in American culture"</em> and prepares students for <em>"the events, opportunities,
and challenges they will confront as education professionals"</em> — with most of its outcomes on <strong>professional skills</strong>:
conflict resolution, interpersonal and intrapersonal communication, and soft skills (social and emotional intelligence, character traits,
career attributes). It is open only to students admitted to SPC's B.S. in Educational Studies and Community Leadership, which SPC's course
page marks "(Historical)".</p>
<p>So FIU's version is a social-foundations course (schools, policy and society), and SPC's is closer to a professional-development seminar
for people working in education. If you are moving between them, or using the course to meet a "foundations of education" requirement,
compare the syllabus with what the receiving programme expects.</p>
''' + lo(
    ['Explain the role of schooling in American society and culture.',
     'Analyse how social, cultural and economic conditions affect teaching, learning and school performance.',
     'Evaluate education policies and their effects on schools, teachers and students.',
     'Compare pedagogical frameworks and educational practices.'],
    ['Examine education issues from a global and comparative perspective (FIU, a Global Learning course).',
     'Apply conflict resolution and effective interpersonal communication in academic and professional settings (SPC).',
     'Assess the social and emotional competencies, character traits and attitudes employers in education look for (SPC).'],
    ['Purposes of schooling in the United States.',
     'Social and cultural foundations: class, race, language, family and community.',
     'Education policy and governance; accountability and school performance.',
     'Pedagogical frameworks and what makes schools, teachers and students effective.'],
    ['Global and comparative education (FIU).',
     'Conflict management, communication and professional soft skills (SPC).',
     'Career paths in education outside the classroom (SPC).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Textbooks are set by the instructor; neither college's record names one.</li>
''' + FEAP_LI + '''</ul>
''' + TEACH_CAREERS.replace('</ul>\n', onet('25-9031.00', 'Instructional Coordinators', 'Curriculum and instructional coordination ')
                            + onet('21-1093.00', 'Social and Human Service Assistants', 'Community education and youth programmes ')
                            + '</ul>\n') + '''<h2>Where to Learn More</h2>
<ul>
<li>College pages: <a href="''' + SPC_4604 + '''">St. Petersburg College, EDF4604</a>; FIU's course is in its undergraduate catalogue
(catalog.fiu.edu).</li>
<li>The same subject in Florida under other numbers: <a href="/courses/EDF3604">EDF3604</a> Social Foundations of Education (UF, USF; UF's
<a href="''' + UF3604 + '''">entry</a> describes <em>"educative effects of social structures and social values"</em>),
<a href="/courses/EDF3609">EDF3609</a> Social and Historical Foundations of Education (UF, Valencia), and the lower-division
<a href="/courses/EDF2005">EDF2005</a>/<a href="/courses/EDF1005">EDF1005</a> introductions.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and hours</h3>
''' + table([('Florida International University (FIU)', 'Cultural &amp; Social Foundations of Education', '3', 'none; Global Learning; fall, '
              'spring and summer'),
             ('St. Petersburg College (SPC)', 'Education in America', '3', 'admission to SPC\'s Educational Studies and Community '
              'Leadership B.S.')], head=('Institution', 'Its title', 'Credits', 'Prerequisite and notes')) + '''
<p>Both carry EDF4604 at <strong>3 credits</strong>; neither publishes contact hours, so the guide's 45 is derived from ''' + CONV + '''</p>
<h3>Transfer</h3>
<p>⚠ The two versions share a number but little content. A transfer evaluator matching on the number will accept one for the other; a
programme that needs a social-foundations course (school, society and policy) may find SPC's version thin on that, and a programme that
expects SPC's professional-skills outcomes will not find them in FIU's. Keep your syllabus.</p>
''' + ai('AI assistants can summarise a policy debate, a court case or a body of research on schools.',
         'Policy topics are contested, and a model tends to give one confident framing; read the primary sources and the evidence on more '
         'than one side.')

write('EDF4604', 'EDF4604: Cultural and Social Foundations of Education', h, 3, 45,
      'FIU: none. St. Petersburg College: admission to its Educational Studies and Community Leadership B.S. (the course page marks the '
      'programme "Historical"; ask SPC). ⚠ The two carriers teach different courses under this number: FIU a social-foundations course '
      '(schools, policy and society; Global Learning) and SPC "Education in America", mostly professional communication and soft skills. '
      'Keep the syllabus if you transfer or use it to meet a foundations requirement.',
      dict(summary='2 Florida public institutions carry EDF4604, both at 3 credits; neither publishes hours. They teach different courses.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('FIU', 'Florida International University', 'Cultural & Social Foundations of Education', 3, None,
                          'No prerequisite; Global Learning course; fall, spring and summer.'),
                      off('SPC', 'St. Petersburg College', 'Education in America', 3, None,
                          'Admission to the Educational Studies and Community Leadership B.S.; professional and soft skills.')]))

# ---------------------------------------------------------------------------------------------------------------- EDF3514
h = '''<h2>Course Description</h2>
<p><strong>EDF3514 History of Education in the United States</strong> (statewide title <em>U S History of Education</em>) traces American
schooling from the colonial period to recent reform. Two Florida public universities carry it, both at 3 credits.</p>
<ul>
<li><strong>University of Florida</strong>: <em>"Development of American schools and major problems in American education. Emphasizes the
relationships among the schools, intellectual movements, and social institutions."</em> Prerequisite: sophomore standing. It is one of the
specialization courses in UF's B.A. in Education Sciences (Schools, Society, and Policy).</li>
<li><strong>University of South Florida</strong>: how <em>"historic global economic and social changes shaped educational goals and
institutions, and in what manner cultural conflict shaped the present,"</em> from 1600 to the present, with no prerequisite. USF's outline
runs from pre-colonial education and early contact among cultures, through colonial and revolutionary schooling, the common-school reforms,
education in the post-Civil War South and the nineteenth-century Southwest, the growth of secondary and higher education, progressive
reform, the Depression to the Cold War, civil rights, and recent reforms.</li>
</ul>
<p>The two descriptions agree on the subject, so this guide treats them as one course with different emphases: UF on ideas and institutions,
USF on economic and cultural conflict and equal opportunity.</p>
''' + lo(
    ['Describe the major periods in the development of American schooling, from the colonial era to recent reform.',
     'Explain how schools have related to intellectual movements, the economy and other social institutions in each period.',
     'Analyse historical controversies over the purposes of schooling and over equal educational opportunity.',
     'Explain the history of segregation, desegregation and civil rights in American education.',
     'Use historical evidence to frame questions about current debates in education.'],
    ['Describe the history of education among Native American, African American and Mexican American communities and debates over language '
     'policy (USF).',
     'Read primary sources from the history of American education and write a historical argument.',
     'Explain the history of childhood and the family alongside the history of schools (USF).'],
    ['Colonial and early national schooling; the Revolution and education.',
     'The common-school movement.',
     'Education in the post-Civil War South; race and schooling.',
     'The growth of high schools and universities; progressive education.',
     'The Depression, the Cold War and federal involvement in education.',
     'Civil rights and desegregation; recent school reform.'],
    ['Pre-colonial education and early cultural contact (USF).',
     'Culture, language and schooling in the nineteenth-century Southwest (USF).',
     'Intellectual movements and their effect on schools (UF).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>USF's record names Joel Spring, <em>The American School: A Global Context</em> (McGraw-Hill; check for the current edition). UF's
textbook is set by the instructor.</li>
<li>Primary sources (Horace Mann's reports, court decisions such as <em>Brown v. Board of Education</em>) are widely available free
online; your instructor will name the ones the course uses.</li>
</ul>
''' + TEACH_CAREERS.replace('</ul>\n', onet('25-1081.00', 'Education Teachers, Postsecondary', 'Teaching and research in education '
                                             '(a doctorate) ')
                            + onet('25-9031.00', 'Instructional Coordinators', 'Curriculum and policy work ') + '</ul>\n') + '''<h2>Where to Learn More</h2>
<ul>
<li>UF's <a href="''' + UF3514 + '''">catalogue entry for EDF 3514</a>.</li>
<li>The same ground under other numbers: FIU teaches <em>Education in History</em> as EDF3521 (the American public school system from 1620
to the present, a University Core course); <a href="/courses/EDF3609">EDF3609</a> Social and Historical Foundations of Education (UF,
Valencia) and <a href="/courses/EDF3604">EDF3604</a> Social Foundations of Education (UF, USF) cover history more briefly.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and hours</h3>
''' + table([('University of Florida (UF)', 'History of Education in the United States', '3', 'sophomore standing'),
             ('University of South Florida (USF)', 'History of Education in the U.S.', '3', 'none')],
            head=('Institution', 'Its title', 'Credits', 'Prerequisite')) + '''
<p>Both carry EDF3514 at <strong>3 credits</strong>; neither publishes contact hours, so the guide's 45 is derived from ''' + CONV + '''</p>
<h3>Who takes it</h3>
<p>It is a history course as much as an education course: it suits education majors, students of education policy and anyone interested in
American social history. It has no field hours. Expect reading-heavy weeks and written work built on historical sources. Two universities is a
small footprint, so if you transfer, take the syllabus to show what it covered.</p>
''' + ai('AI assistants can summarise a period, a reform movement or a court case.',
         'They also invent quotations and citations, and they flatten historical debates; check every quotation and date against the source, '
         'and cite the source rather than the tool.', law=False)

write('EDF3514', 'EDF3514: History of Education in the United States', h, 3, 45,
      'UF: sophomore standing or higher. USF: none. Two Florida public carriers, both at 3 credits. Reading-heavy history course with written '
      'work on historical sources; no field hours. FIU teaches similar ground as EDF3521 (Education in History), a different number.',
      dict(summary='2 Florida public institutions carry EDF3514, both at 3 credits; neither publishes hours.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('UF', 'University of Florida', 'History of Education in the United States', 3, None,
                          'Sophomore standing; Education Sciences specialization course.'),
                      off('USF', 'University of South Florida', 'History of Education in the U.S.', 3, None,
                          'No prerequisite; 1600 to the present.')]))

# ---------------------------------------------------------------------------------------------------------------- DEP2102
DEP_ROWS = [('Chipola College (CC)', 'Child Psychology', 'not in the record',
             '⚠ preadolescent child only; text Rathus, <em>CDEV</em>'),
            ('Hillsborough College (HC)', 'Child Development', 'college-level reading and writing',
             'through adolescence; heredity, maturity and social determinants'),
            ('Palm Beach State College (PBSC)', 'Child Growth and Development', 'PSY2012',
             'mandatory observation of children, preschool to adolescence'),
            ('St. Petersburg College (SPC)', 'Child Development', 'PSY1012 (minimum grade of C)',
             'conception through adolescence; substantial writing requirement')]

h = '''<h2>Course Description</h2>
<p><strong>DEP2102</strong> (statewide title <em>Intro to Child Psychology</em>) is a lower-division course in the development of children.
Four Florida public colleges carry it, all at 3 credits: Chipola, Hillsborough, Palm Beach State and St. Petersburg.</p>
<p>St. Petersburg College describes it as <em>"an in-depth study of the development of children from conception through adolescence. It
includes the major theories, research methodology, genetic and environmental influences, and stages and domains of development.
Consideration is given to gender, cultural, and ethnic influences on development."</em> Palm Beach State stresses <em>"the emerging self of
the child"</em> and requires <strong>observation of children</strong> from preschool through adolescence.</p>
<h3>⚠ The same subject under two numbers: DEP2102 and DEP2002</h3>
<p><a href="/courses/DEP2002">DEP2002</a> Child Psychology is carried by eight other Florida public institutions (Broward, FSCJ, Lake-Sumter,
Pasco-Hernando, State College of Florida, Santa Fe, St. Johns River and UNF). <strong>No public institution carries both numbers</strong>, and
the descriptions cover the same ground. FSCJ's old DEP2102 record is inactive and FSCJ now teaches the subject as DEP2002. If a programme names
DEP2002 and you took DEP2102 (or the reverse), keep the syllabus and ask the advisor to confirm it counts.</p>
<h3>Where the age range ends</h3>
<p>Three carriers run through adolescence. ⚠ <strong>Chipola</strong> describes <em>"an objective study of the preadolescent child"</em>, with
<em>"special problems of child training in the family and of social adjustment at school"</em>, so adolescence may get little time there.</p>
<h3>Not the same as DEP2004</h3>
<p><a href="/courses/DEP2004">DEP2004</a> Human Growth and Development covers the whole lifespan and is carried by about 30 public
institutions. It is a different course; programmes that name one do not automatically accept the other.</p>
''' + lo(
    ['Compare the major theories of child development (for example Piaget, Vygotsky, Erikson, Freud, Bronfenbrenner, behavioural and '
     'information-processing approaches).',
     'Distinguish the research methods used to study children and evaluate findings.',
     'Explain how genetic and environmental influences interact in development.',
     'Describe prenatal development and birth.',
     'Describe physical, cognitive, language and socio-emotional development from infancy through childhood (and, at most carriers, '
     'adolescence).',
     'Explain gender, cultural and ethnic influences on development.'],
    ['Apply developmental concepts to observed children (Palm Beach State).',
     'Describe and evaluate contemporary birthing practices (Palm Beach State).',
     'Discuss child training in the family and social adjustment at school (Chipola).',
     'Write about development to the standard of a writing-intensive course (St. Petersburg).'],
    ['History of the field; theories and research methods.',
     'Heredity and environment; genetics.',
     'Prenatal development and birth.',
     'Infancy and toddlerhood; early childhood; middle childhood: physical, cognitive and psychosocial development.',
     'Gender, culture and ethnicity in development.'],
    ['Adolescence (brief or absent at Chipola).',
     'Observation of children.',
     'Family, parenting and school adjustment.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Textbooks vary; college records name Rathus, <em>CDEV: Child and Adolescent Development</em> (Chipola) and Papalia, Olds and Feldman,
<em>A Child's World</em> (Palm Beach State, an old edition). Buy the edition your instructor names.</li>
<li>Free texts: <a href="''' + LT + '''"><em>Child Growth and Development</em></a> by Paris, Ricardo, Rymond and Johnson (on LibreTexts),
conception through adolescence; and the lifespan chapter of OpenStax <a href="''' + OSP + '''"><em>Psychology 2e</em></a>.</li>
<li>The <a href="''' + HCDC + '''">Center on the Developing Child at Harvard University</a>: free explanations of brain development and
early experience.</li>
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
<li>College pages: <a href="''' + SPC_DEP + '''">St. Petersburg College, DEP 2102</a>; <a href="''' + CC_DEP + '''">Chipola College (archived
syllabus record)</a>.</li>
<li>Related Florida courses: <a href="/courses/DEP2002">DEP2002</a> (the same subject, other number), <a href="/courses/DEP2004">DEP2004</a>
(whole lifespan), <a href="/courses/EDF2130">EDF2130</a> (development for educators), <a href="/courses/PSY2012">PSY2012</a> (general
psychology).</li>
</ul>
<h2>Special Information</h2>
<h3>Credits, prerequisites and age range by institution</h3>
''' + table(DEP_ROWS, head=('Institution', 'Its title', 'Prerequisite', 'Notes')) + '''
<p>All four carry DEP2102 at <strong>3 credits</strong>. None publishes contact hours; the guide's 45 is derived from ''' + CONV + '''</p>
<h3>Prerequisites and writing</h3>
<p>⚠ Palm Beach State requires general psychology (PSY2012) and St. Petersburg requires PSY1012 with a C (SPC's number for general
psychology). St. Petersburg marks the course as having a substantial writing requirement. Check your own college before registering.</p>
<h3>Observing children</h3>
<p>Where the course requires observation (Palm Beach State), ask early whether the site needs a background check; schools and child-care
centres in Florida generally screen visitors who work with children, and clearance takes time. Keep children's names out of your notes.</p>
''' + ai('AI assistants can explain a theory and compare two theorists.',
         'A model gives the textbook norm: the stage, the age, the milestone. Children reach milestones at different rates, so check any claim '
         'about what is "normal" against your text, and remember that models repeat ideas research has not supported, such as teaching to a '
         'child\'s "learning style".', law=False)

write('DEP2102', 'DEP2102: Child Growth and Development', h, 3, 45,
      'Varies across the 4 Florida public carriers: PSY2012 at Palm Beach State; PSY1012 with a C at St. Petersburg (a writing-intensive '
      'course there); college-level reading and writing at Hillsborough. ⚠ The same subject is numbered DEP2002 at 8 other Florida public '
      'institutions (none carries both); keep the syllabus if a programme names the other number. ⚠ Not the same as DEP2004 (whole lifespan). '
      'Chipola covers the preadolescent child only. Palm Beach State requires observation of children.',
      dict(summary='4 Florida public institutions carry DEP2102, all at 3 credits; none publishes hours. Same subject as DEP2002 (8 other '
                   'public carriers).',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('CC', 'Chipola College', 'Child Psychology', 3, None, 'Preadolescent child only.'),
                      off('HC', 'Hillsborough College', 'Child Development', 3, None,
                          'College-level reading and writing; through adolescence.'),
                      off('PBSC', 'Palm Beach State College', 'Child Growth and Development', 3, None,
                          'PSY2012; mandatory observation of children.'),
                      off('SPC', 'St. Petersburg College', 'Child Development', 3, None,
                          'PSY1012 with a C; conception through adolescence; substantial writing requirement.')]))

# ---------------------------------------------------------------------------------------------------------------- EDF2720
h = '''<h2>Course Description</h2>
<p><strong>EDF2720 Children in Schools: Legal, Ethical and Safety Concerns</strong> is a lower-division education course that looks at
schools through the law, professional ethics and safety. Four Florida public institutions carry it, all at 3 credits: Eastern Florida State,
Seminole State, UCF and Valencia. UCF, Seminole State and Valencia share one description: <em>"This course will explore the role of education
in children's lives through the analysis of legal, ethical, and safety concerns."</em> Eastern Florida's adds that the course <em>"is
correlated to the Florida Educator Pre-Professional and Accomplished Practices and contains a mandated 15 hours direct field
experience/service learning component."</em></p>
<p>UCF's and Seminole State's course outlines list the same three strands:</p>
<ul>
<li><strong>School law</strong>: church and state; compulsory attendance and instructional programmes; the rights and responsibilities of
students, teachers and administrators; the rights of students with disabilities; desegregation; student records.</li>
<li><strong>Ethics</strong>: ethical theory, the Florida code of ethics for educators and the NEA code, and working out and defending one's
own position on ethical problems in schools.</li>
<li><strong>Safety</strong>: students at risk, emergency preparedness and response, hall-pass and visitor procedures, weapons prevention,
safe use of technology, victim support, and how schools work with law enforcement.</li>
</ul>
<p>UCF's outline also covers cultural differences and the barriers English language learners face.</p>
''' + lo(
    ['Explain the main areas of school law: church and state, compulsory attendance, the rights and responsibilities of students and '
     'teachers, students with disabilities, desegregation and student records.',
     'Apply the Principles of Professional Conduct for the Education Profession in Florida (Rule 6A-10.081, F.A.C.) to cases.',
     'Analyse ethical dilemmas in schools using ethical theories, and state and defend a personal position.',
     'Describe school safety practice: emergency and active-assailant drills, threat and risk responses, supervision and visitor procedures.',
     'Explain a teacher\'s duty to report suspected child abuse and neglect and how to do it in Florida.'],
    ['Identify social conditions that place children at risk and how schools and communities respond (UCF).',
     'Identify barriers to success for English language learners (UCF).',
     'Complete 15 hours of field experience or service learning and reflect on it (Eastern Florida).',
     'Compare the Florida code with the National Education Association code of ethics (UCF).'],
    ['Sources of school law: the U.S. and Florida constitutions, statutes, State Board rules, court decisions.',
     'Students\' rights: speech, search, discipline, due process; students with disabilities; English language learners.',
     'Teachers\' rights and responsibilities; the Florida Principles of Professional Conduct; certification discipline.',
     'Compulsory attendance; student records and privacy (FERPA and section 1002.22, F.S.).',
     'Desegregation and equal opportunity.',
     'School safety: emergency procedures, drills, at-risk students, mandatory reporting.'],
    ['Ethical theories and codes of ethics compared.',
     'Technology safeguards and online safety.',
     'Schools and law enforcement; victim support services.',
     'Field experience or service learning (Eastern Florida).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="''' + PPC + '''">Rule 6A-10.081, F.A.C.: Principles of Professional Conduct for the Education Profession in Florida</a>: the
rules a Florida educator can be disciplined under, including the duty to self-report certain arrests within 48 hours. The rule is amended
from time to time; read the current text.</li>
<li><a href="''' + S1006 + '''">Section 1006.07, F.S.</a>: district school board duties on student conduct and safety, including emergency
drills for fires, natural disasters, active assailant and hostage situations, and bomb threats.</li>
<li><a href="''' + S1002 + '''">Section 1002.22, F.S.</a> and the U.S. Department of Education's <a href="''' + FERPA + '''">FERPA pages</a>:
education records and the rights of parents and students.</li>
<li><a href="''' + S1003 + '''">Section 1003.21, F.S.</a>: compulsory school attendance.</li>
''' + FEAP_LI + '''<li>Textbooks vary; Seminole State's older outline names Nash, <em>Real World Ethics</em>, and Bosher, Kaminski and Vacca,
<em>The School Law Handbook</em>. Buy the edition your instructor names.</li>
</ul>
''' + TEACH_CAREERS + '''<h2>Where to Learn More</h2>
<ul>
<li>College pages: <a href="''' + SSC2720 + '''">Seminole State</a>, <a href="''' + VC + '''">Valencia (EDF course list)</a>.</li>
<li>The upper-division course on the same ground: <a href="/courses/EDF4603">EDF4603</a> Analysis and Application of Ethical, Legal and
Safety Issues in Schools (seven public carriers, including UCF). The usual companions in Florida's lower-division education courses:
<a href="/courses/EDF2005">EDF2005</a> and <a href="/courses/EDF2085">EDF2085</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and prerequisites</h3>
''' + table([('Eastern Florida State College (EFSC)', 'Children in Schools: Legal, Ethical, and Safety Concerns', '3',
              'none; 15 hours field experience or service learning'),
             ('Seminole State College of Florida', 'Children in Schools: Legal, Ethical and Safety Concerns', '3',
              'ENC1101 (or a non-degree TEACH plan); fall, spring and summer, online sections'),
             ('University of Central Florida (UCF)', 'Children in Schools: Legal, Ethical and Safety Concerns', '3',
              'EDF2005 or consent of instructor'),
             ('Valencia College', 'Children in Schools: Legal, Ethical, and Safety Concerns', '3', 'none listed; 3 contact hours a week')],
            head=('Institution', 'Its title', 'Credits', 'Prerequisite and notes')) + '''
<p>All four carry EDF2720 at <strong>3 credits</strong>. Valencia lists 3 contact hours a week (45 over a 15-week term), which matches ''' + CONV + '''</p>
<h3>Lower or upper division?</h3>
<p>UCF carries both this course and <a href="/courses/EDF4603">EDF4603</a>, which covers the same legal, ethical and safety ground at upper
division with more analysis. A 2000-level course cannot supply upper-division hours, so if a university programme names EDF4603, ask the
department in writing whether EDF2720 will count before relying on it.</p>
<h3>The law changes</h3>
<p>Florida education statutes and State Board rules are amended in most legislative sessions. Older textbooks and outlines can describe rules
that have since changed; use the current statute and rule text, linked above.</p>
''' + FIELD + ai('AI assistants can summarise a court case, explain a statute and set out the arguments on an ethical dilemma.',
                 'They also misstate holdings and invent case citations, which in a law course is the error that matters most; check every case '
                 'and statute against the source.')

write('EDF2720', 'EDF2720: Children in Schools: Legal, Ethical and Safety Concerns', h, 3, 45,
      'Varies across the 4 Florida public carriers: EDF2005 or consent of instructor at UCF; ENC1101 (or a non-degree TEACH plan) at Seminole '
      'State; none at Eastern Florida and Valencia. ⚠ Eastern Florida requires 15 hours of field experience or service learning: start '
      'district background screening in the first week. ⚠ UCF also carries EDF4603, the upper-division course on the same ground; if a '
      'university programme names EDF4603, ask in writing whether EDF2720 counts.',
      dict(summary='4 Florida public institutions carry EDF2720, all at 3 credits; Valencia lists 3 contact hours a week.',
           hours_source='mixed', derived_contact_hours=45, derivation=CONV + ' Valencia lists 3 contact hours a week.',
           offerings=[off('EFSC', 'Eastern Florida State College', 'Children in Schools: Legal, Ethical, and Safety Concerns', 3, None,
                          'No prerequisite; 15 hours field experience or service learning.'),
                      off('SSCF', 'Seminole State College of Florida', 'Children in Schools: Legal, Ethical and Safety Concerns', 3, None,
                          'ENC1101 or a non-degree TEACH plan.'),
                      off('UCF', 'University of Central Florida', 'Children in Schools: Legal, Ethical and Safety Concerns', 3, None,
                          'EDF2005 or consent of instructor.'),
                      off('VC', 'Valencia College', 'Children in Schools: Legal, Ethical, and Safety Concerns', 3, None,
                          '3 contact hours a week.')]))
