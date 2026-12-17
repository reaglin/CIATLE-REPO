# -*- coding: utf-8 -*-
"""Batch 305: drafts for EDF2130, EDF3132, EDF3122, EDF3115 (child and adolescent development for educators).
    python scratchpad/b305/g_dev.py   (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import lo, off, table, write  # noqa: E402

CONV = "Florida's convention of 15 contact hours per credit for a lecture course."

# Institution pages (each fetched and read 2026-12-17)
VC = 'https://catalog.valenciacollege.edu/coursedescriptions/coursesoffered/edf/'
EFSC = 'https://catalog.easternflorida.edu/course-descriptions-information/edf/'
SSCF = 'https://www.seminolestate.edu/catalog/courses/edf2130'
MDC2130 = 'https://www.mdc.edu/asa/documents/competencies/pdf/EDF2130%20Human%20Development%20and%20Learning%20for%20Educators.pdf'
MDC3115 = 'https://www.mdc.edu/asa/documents/competencies/pdf/EDF3115%20Child%20Development%20for%20ECE%20Teachers.pdf'
UCFK6 = 'https://www.ucf.edu/degree/elementary-education-bs/k-6-certification/'
UF3132 = 'https://catalog.ufl.edu/search/?P=EDF%203132'
UF3122 = 'https://catalog.ufl.edu/search/?P=EDF%203122'
UF3115 = 'https://catalog.ufl.edu/search/?P=EDF%203115'
UFEYC = 'https://catalog.ufl.edu/UGRD/colleges-schools/UGEDU/EYC_BAE_UFO/'
USF3132 = 'https://cloud.usf.edu/academic-programs/details/prefix/EDF/code/3132'
USF3122 = 'https://cloud.usf.edu/academic-programs/details/prefix/EDF/code/3122'
FGCU3132 = 'https://catalog.fgcu.edu/search/?P=EDF%203132'
# Outside Florida (a similar course, not an equivalent for transfer)
TAMU = 'https://catalog.tamu.edu/search/?P=EPSY%20320'
UW320 = 'https://guide.wisc.edu/search/?P=ED%20PSYCH%20320'
UW321 = 'https://guide.wisc.edu/search/?P=ED%20PSYCH%20321'
# Florida and open materials
FEAP = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-5-065'
FTCE = 'https://www.fl.nesinc.com/'
DCF = 'https://www.myflfamilies.com/services/abuse/abuse-hotline'
LT = ('https://socialsci.libretexts.org/Bookshelves/Early_Childhood_Education/General_Child_Development/'
      'Child_Growth_and_Development_(Paris_Ricardo_Rymond_and_Johnson)')
OSP = 'https://openstax.org/books/psychology-2e/pages/9-introduction'
HCDC = 'https://developingchild.harvard.edu/'


def onet(code, name, note=''):
    return ('<li>%s(O*NET <a href="https://www.onetonline.org/link/summary/%s">%s %s</a>)</li>\n'
            % (note, code, code, name))


SET = ('<p><strong>One of a set.</strong> Florida teaches child and adolescent development for future teachers under four closely '
       'related numbers, and this site has a guide for each: <a href="/courses/EDF2130">EDF2130</a> (lower division, infancy through '
       'adolescence), <a href="/courses/EDF3132">EDF3132</a> (upper division; adolescence at UF and FGCU, infancy through adolescence at '
       'USF), <a href="/courses/EDF3122">EDF3122</a> (upper division; the young child at UF, child development and learning at USF) and '
       '<a href="/courses/EDF3115">EDF3115</a> (upper division at two state colleges; birth to eight at Miami Dade, ages 5 to 12 at '
       'Florida Gateway).</p>\n')

FEAP_P = ('<p>Florida\'s core standards for teachers, the <a href="' + FEAP + '">Florida Educator Accomplished Practices</a> (Rule '
          '6A-5.065), open the first practice, instructional design and lesson planning, with the words <em>"Applying concepts from human '
          'development and learning theories"</em>. That is the job this course prepares a future teacher to do.</p>\n')

FIELD = ('<h3>Field hours, background screening and reporting</h3>\n'
         '<p>⚠ Where a section places you in a school or child-care setting, expect the school or district to require <strong>Level 2 '
         '(fingerprint) background screening</strong> before your first visit. Clearance takes time, so <strong>start it in the first week '
         'of term</strong>; students who leave it late run out of term before they can log their hours. While you are there, what you see '
         'and write about children is confidential: leave names out of journals and assignments (FERPA protects student records). '
         'Chapter 39 of the Florida Statutes makes reporting mandatory, and teachers are among the reporters it names: known or '
         'suspected child abuse, neglect or abandonment is reported to the <a href="' + DCF + '">Florida Abuse Hotline</a>, 1-800-96-ABUSE (1-800-962-2873), '
         '24 hours a day; call 911 if a child is in immediate danger. Tell your supervising teacher as well, and follow the school\'s '
         'procedure.</p>\n')

CERT = ('<li>Florida teachers are certified by the Florida Department of Education, and the certification exams (the '
        '<a href="' + FTCE + '">FTCE</a>) include a Professional Education Test (083) as well as subject-area tests.</li>\n')

OPEN = ('<li>Free texts: <a href="' + LT + '"><em>Child Growth and Development</em></a> by Paris, Ricardo, Rymond and Johnson (College of the '
        'Canyons, on LibreTexts; CC BY), which runs from conception through adolescence; and the lifespan development chapter of OpenStax '
        '<a href="' + OSP + '"><em>Psychology 2e</em></a>.</li>\n'
        '<li>The <a href="' + HCDC + '">Center on the Developing Child at Harvard University</a>: free short explanations of brain '
        'architecture, "serve and return" interaction and toxic stress.</li>\n')


def ai(extra):
    return ('<h2>AI Integration (Optional)</h2>\n<p>AI assistants can explain a theory, compare two theorists and suggest activities for an '
            'age group. They are weakest exactly where this course asks the most of you. A model gives the textbook norm: the stage, the '
            'age, the milestone. The course teaches that children reach milestones at different rates, and that a teacher has to look at '
            'the child in front of them, not the average. ' + extra + ' Models trained on older text also repeat dated terms (for example '
            '"limited English proficiency" where Florida schools now speak of English language learners) and ideas research has not '
            'supported, such as matching teaching to a student\'s "learning style". Check claims against your text. Never put a real '
            'child\'s name, behaviour or records from a field placement into an AI tool, and follow your instructor\'s policy on '
            'AI-assisted work.</p>')


# ---------------------------------------------------------------------------------------------------------------- EDF2130
h = '''<h2>Course Description</h2>
<p><strong>EDF2130 Child and Adolescent Development for Educators</strong> is a lower-division course for future teachers on how children
grow and change from infancy through adolescence, and what that means in a classroom. The statewide description, used word for word by
UCF and Valencia, is <em>"Critical examination of developmental stages and characteristics of individuals from infancy through
adolescence with application to learners in educational settings."</em> Six Florida public institutions carry it, all at 3 credits:</p>
''' + table([('Eastern Florida State College (EFSC)', 'Child and Adolescent Development for Educators', '3',
              'not published; includes a mandated 15-hour field experience'),
             ('Florida A&amp;M University (FAMU)', 'Child &amp; Adolescent Development for Educators', '3', 'not published'),
             ('Miami Dade College (MDC)', '<strong>Human Development and Learning for Educators</strong>', '3', 'not published'),
             ('Seminole State College of Florida', 'Children and Adolescent Development for Educators', '3', 'not published'),
             ('University of Central Florida (UCF)', 'Child and Adolescent Development for Educators', '3',
              'not published; no lab or field hours in the catalogue'),
             ('Valencia College', 'Child and Adolescent Development for Educators', '3', '3 a week, no lab (Valencia catalogue)')]) + '''
<p>The course is the same everywhere in substance. Two variations are worth knowing. <strong>Miami Dade</strong> titles it <em>Human
Development and Learning for Educators</em> and adds learning theory, educational neuroscience, social and emotional learning,
exceptionalities and trauma-informed practice; MDC states that the course <em>"will satisfy the requirement for a course in child and
adolescent development for teacher certification."</em> <strong>Eastern Florida</strong> requires ENC 1101 first and builds a 15-hour field
experience into the course.</p>
''' + FEAP_P + SET + lo(
    ['Describe physical, cognitive, language and psychosocial development from infancy through adolescence, and the individual differences '
     'within each age group (UCF, Valencia, Seminole State, FAMU, EFSC).',
     'Explain and compare the major theories of development: biological, psychoanalytic and psychosocial, behavioural, cognitive-developmental '
     '(stage), information-processing, sociocultural, contextual and moral-development theories (UCF, Valencia, Seminole State).',
     'Describe how culture, family, beliefs, values, gender and community shape development (all six carriers).',
     'Distinguish typical from atypical development, including language development and the needs of English language learners (all six '
     'carriers; older outcomes say "students with limited English proficiency").',
     'Recognise the signs of child abuse and neglect, substance abuse and severe emotional distress, and know the teacher\'s duty to report '
     '(UCF, Valencia, Seminole State).',
     'Apply developmental principles to teaching: choose teacher-centred and learner-centred approaches that suit the age and the individual '
     '(UCF, Valencia, Seminole State, MDC).'],
    ['Describe research methods in developmental science and use structured observation (FAMU).',
     'Write field journals and reports analysing the development seen during a 15-hour field experience (EFSC).',
     'Explain learning theories, brain development and educational neuroscience, sleep, social and emotional learning, bullying prevention '
     'and trauma-informed care (MDC).',
     'Describe exceptionalities such as ADHD, autism, Down syndrome and giftedness, and the laws that govern exceptional student education '
     '(MDC; EFSC covers accommodations for exceptional students).',
     'Compare family structures and school settings and their effect on development and learning (EFSC).'],
    ['Studying development: continuity and change, nature and nurture, research methods.',
     'Prenatal development, infancy and early childhood (an overview).',
     'Middle childhood and adolescence: physical growth and puberty, cognition, identity and peer relationships.',
     'Theories: Piaget, Vygotsky, Erikson, Bronfenbrenner\'s ecological systems, behavioural and information-processing views, Kohlberg and '
     'moral development.',
     'Language and literacy development; English language learners.',
     'Culture, family, gender and community.',
     'Typical and atypical development; students with disabilities and gifted students.',
     'Child abuse and neglect, substance use and emotional distress: signs and the duty to report.',
     'Developmentally appropriate teaching.'],
    ['Field observation and service-learning in schools (EFSC; UCF\'s statewide syllabus).',
     'Educational neuroscience, sleep, social and emotional learning, trauma-informed care (MDC).',
     'Exceptional student education law and practice (MDC).',
     'Peer relationships and moral-development programmes in schools (EFSC).',
     'Technology and development (MDC, FAMU).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>The statewide records name two textbooks: Meece, <em>Child and Adolescent Development for Educators</em> (McGraw Hill), and McDevitt
and Ormrod, <em>Child Development and Education</em> (Pearson; Seminole State's record names a custom edition). The editions named are
old; buy the edition your instructor lists.</li>
''' + OPEN + '''<li>For the teaching standards the course correlates to: <a href="''' + FEAP + '''">Florida Educator Accomplished Practices,
Rule 6A-5.065</a>.</li>
</ul>
<h2>Career Pathways</h2>
<p>This is an early course in teacher preparation. It leads, with a bachelor's degree and certification, to:</p>
<ul>
''' + onet('25-2021.00', 'Elementary School Teachers, Except Special Education', 'Elementary teaching ') + onet(
    '25-2022.00', 'Middle School Teachers, Except Special and Career/Technical Education', 'Middle school teaching ') + onet(
    '25-2031.00', 'Secondary School Teachers, Except Special and Career/Technical Education', 'High school teaching ') + onet(
    '25-2052.00', 'Special Education Teachers, Kindergarten and Elementary School', 'Special education ') + onet(
    '25-9042.00', 'Teaching Assistants, Preschool, Elementary, Middle, and Secondary School, Except Special Education',
    'Paraprofessional work while studying ') + CERT + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Institution pages: <a href="''' + VC + '''">Valencia EDF courses</a>; <a href="''' + EFSC + '''">Eastern Florida EDF courses</a>;
<a href="''' + SSCF + '''">Seminole State EDF2130</a>; <a href="''' + MDC2130 + '''">Miami Dade's course competencies for EDF2130</a> (PDF);
UCF's <a href="''' + UCFK6 + '''">Elementary Education (K-6 Certification) degree page</a>, which places EDF 2130 in the first year.</li>
<li>The upper-division courses in the same family: <a href="/courses/EDF3132">EDF3132</a>, <a href="/courses/EDF3122">EDF3122</a> and
<a href="/courses/EDF3115">EDF3115</a>; also <a href="/courses/EDF3214">EDF3214</a> Human Development and Learning (USF and several
state colleges with teaching degrees) and <a href="/courses/EDF3135">EDF3135</a> The Adolescent Learner (FAMU, UF).</li>
<li>Lower-division development courses under other numbers: <a href="/courses/EDF2110">EDF2110</a> and <a href="/courses/EDF2116">EDF2116</a>
Human Growth and Development, and the psychology department's <a href="/courses/DEP2004">DEP2004</a> Human Growth and Development (a
lifespan course carried by 30 public institutions).</li>
<li>Teacher-education companions: <a href="/courses/EDF2005">EDF2005</a> and <a href="/courses/EDF1005">EDF1005</a> Introduction to the
Teaching Profession, <a href="/courses/EDF2085">EDF2085</a> (diversity), <a href="/courses/EME2040">EME2040</a> (technology for educators)
and <a href="/courses/EDF2720">EDF2720</a> Children in Schools: Legal, Ethical and Safety Concerns.</li>
<li>A similar course outside Florida (a similar course, not an equivalent for transfer): Texas A&amp;M University
<a href="''' + TAMU + '''">EPSY 320 Child Development</a> (3 credits; development of the child from infancy to adolescence and what it
means for success in school).</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and hours</h3>
<p><strong>All six carriers give EDF2130 3 credits.</strong> Valencia lists 3 contact hours a week and no lab; the others publish no
contact-hour figure. The guide's 45 is derived from ''' + CONV + ''' Eastern Florida's 15-hour field experience is part of the course,
not extra credit.</p>
<h3>Prerequisites and position</h3>
<p>Eastern Florida requires ENC 1101 (Composition I) with a C or higher. FAMU, Miami Dade and Seminole State list none, and UCF's and
Valencia's catalogues show none. It is usually taken in the first or second year, alongside Introduction to the Teaching Profession.</p>
''' + FIELD + '''<h3>Transfer</h3>
<p>EDF2130 is a <strong>2000-level</strong> course, and the same subject is taught at <strong>3000 level</strong> at the universities that
do not carry EDF2130 (EDF3132 at USF; EDF3214 at USF and several state colleges). ⚠ A 2000-level course cannot supply upper-division hours
toward a Florida bachelor's degree, and SCNS equivalence does not cross numbers. So before relying on EDF2130 to replace a university's
3000-level development course, <strong>get a written answer from the receiving education department</strong>.</p>
<p>What the catalogues show: at <strong>UCF</strong>, the Elementary Education (K-6 Certification) programme's one common programme
prerequisite is EDF 2005, Introduction to the Teaching Profession; EDF 2130 is one of eleven courses from which students complete four before
admission, with a C- or better, and UCF notes that an equivalent state-college course may be substituted. At <strong>UF</strong>, the early
childhood major asks instead for EDF 2110 Human Growth and Development or DEP 3053 Developmental Psychology. So EDF2130 is a common
teacher-education course, not a universal one: check the plan for the programme you will transfer into.</p>
''' + ai('A model asked "what are 12-year-olds like?" gives one confident answer, while the course\'s observation work is about seeing the '
         'range in a real class.')

write('EDF2130', 'EDF2130: Child and Adolescent Development for Educators', h, 3, 45,
      'EFSC: ENC 1101 with a C or higher. FAMU, MDC and Seminole State list none; UCF and Valencia show none. A first- or second-year course '
      'in teacher preparation. FIELD HOURS: EFSC requires a 15-hour field experience in a school, and other sections may include '
      'observation. Expect Level 2 (fingerprint) background screening before you enter a classroom: start it in week one. Transfer: this '
      'is 2000-level; universities that teach the subject at 3000 level (EDF3132, EDF3214) may not count it as upper-division credit, so '
      'get a written answer from the receiving department.',
      dict(summary='Six public carriers, all at 3 credits. Valencia lists 3 contact hours a week, no lab; the others publish none.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('EFSC', 'Eastern Florida State College', 'Child and Adolescent Development for Educators', 3, None,
                          'Prerequisite ENC 1101 (C or higher). Mandated 15-hour field experience; correlated to the FEAPs.'),
                      off('FAMU', 'Florida A&M University', 'Child & Adolescent Development for Educators', 3, None,
                          'No prerequisite (statewide inventory). Outcomes include research methods and observation skills.'),
                      off('MDC', 'Miami Dade College', 'Human Development and Learning for Educators', 3, None,
                          'No prerequisite. Adds learning theory, neuroscience, SEL, exceptionalities; MDC says it satisfies the child and '
                          'adolescent development requirement for teacher certification.'),
                      off('SSCF', 'Seminole State College of Florida', 'Children and Adolescent Development for Educators', 3, None,
                          'No prerequisite. Fall, spring and summer.'),
                      off('UCF', 'University of Central Florida', 'Child and Adolescent Development for Educators', 3, None,
                          'No prerequisite. Fall, spring, summer. One of 11 admission-course options for Elementary Education K-6.'),
                      off('VC', 'Valencia College', 'Child and Adolescent Development for Educators', 3, None,
                          'Catalogue: 3 credits, 3 contact hours a week, 0 lab. No prerequisite shown.')]))

# ---------------------------------------------------------------------------------------------------------------- EDF3132
h = '''<h2>Course Description</h2>
<div class="alert alert-warning"><strong>One number, two scopes.</strong> The statewide title of EDF3132 is <em>Pre and Early Adolescent
Development</em>, and UF and FGCU teach it that way: a course on adolescence for future middle and high school teachers. <strong>USF</strong>
uses the same number for <em>Child and Adolescent Development</em>, covering infancy through adolescence. Check which one your syllabus is
before you rely on it for transfer or for a programme requirement.</div>
<p><strong>EDF3132</strong> is an upper-division education course on development, taught by three state universities, all at 3 credits:</p>
''' + table([('Florida Gulf Coast University (FGCU)', 'Adolescent Growth &amp; Dev', '3', 'not published'),
             ('University of Florida (UF)', 'The Young Adolescent', '3', 'not published; includes required service-learning in grades 6-12'),
             ('University of South Florida (USF)', 'Child and Adolescent Development', '3', 'not published')]) + '''
<ul>
<li><strong>UF, <em>The Young Adolescent</em></strong>: <em>"Introduces application of developmental and educational psychology to contexts
of young adolescents between the ages of ten and fifteen. Service-learning component in a 6th-12th grade educational setting is required in
order to apply course content."</em> Prerequisite: sophomore standing or higher.</li>
<li><strong>FGCU, <em>Adolescent Growth &amp; Development</em></strong>: <em>"Examines patterns of cognitive and behavioral development in
adolescence with emphasis on applications for instruction, classroom management, and student support in secondary school settings."</em>
It sits in Block 1 of FGCU's secondary education B.A. programmes (biology, mathematics, social science). No prerequisite listed; FGCU's
record says the course uses open educational resources.</li>
<li><strong>USF, <em>Child and Adolescent Development</em></strong>: <em>"critically examines developmental stages and characteristics of
individuals from infancy through adolescence with application to learners in educational settings."</em> It adds the needs of English
language learners and students with varying abilities, classroom management, effective instruction and using data for instructional
decisions. No prerequisite listed.</li>
</ul>
<p><strong>A quick test:</strong> if the syllabus starts with puberty, identity and the middle-school years and the field work is in grades
6-12, it is the adolescence course (UF, FGCU). If it starts with prenatal development and infancy and runs through the school years, it is
USF's whole-childhood course, which matches the lower-division <a href="/courses/EDF2130">EDF2130</a> in scope.</p>
''' + FEAP_P + SET + lo(
    ['Explain major theories of development and learning, such as Piaget\'s and Vygotsky\'s and the information-processing view, and what '
     'they mean for planning instruction (FGCU: adolescent cognitive development; USF: constructivist and information-processing '
     'perspectives; UF: developmental and educational psychology).',
     'Describe the cognitive and behavioural development of adolescents and how it shows up in school (UF, FGCU; USF within its wider '
     'span).',
     'Apply developmental principles to create learning environments that support engagement, motivation and classroom management (FGCU, '
     'USF).',
     'Explain how students\' backgrounds, prior experience, language and community shape their learning, and adapt instruction for it '
     '(FGCU, USF).',
     'Distinguish typical from atypical development and adjust teaching for students with disabilities and English language learners '
     '(USF; FGCU\'s "developmental variation").'],
    ['Complete a service-learning placement in a grade 6-12 setting and apply course content to it (UF).',
     'Differentiate the characteristics of middle school and high school learners (FGCU).',
     'Describe development from infancy through early childhood as the base for later learning (USF).',
     'Explain metacognition, problem solving, critical thinking and creativity, and behavioural and motivational theories (USF).',
     'Identify developmentally appropriate reading and literacy strategies, and plan activities for students at different levels of English '
     'proficiency (USF).',
     'Use data to make instructional decisions (USF).'],
    ['Development in adolescence: cognitive and behavioural change.',
     'Theories of cognitive development and learning: Piaget, Vygotsky, information processing.',
     'Motivation and engagement in middle and high school.',
     'Family, culture, community and language in development.',
     'Individual differences: disabilities, giftedness, English language learners.',
     'Classroom environments and management that fit the age group.'],
    ['Service-learning in grades 6-12 (UF).',
     'Infancy and early and middle childhood (USF).',
     'First and second language acquisition (USF).',
     'Middle school versus high school learners (FGCU).',
     'Puberty, brain development, identity and peer relationships (commonly covered in adolescence courses).',
     'Risk behaviour, mental health and student support in secondary schools (commonly covered; FGCU names student support).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>FGCU's record says the course uses open educational resources; USF's lists its text as to be decided. Use the text your instructor
names.</li>
''' + OPEN + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + onet('25-2022.00', 'Middle School Teachers, Except Special and Career/Technical Education', 'Middle school teaching ') + onet(
    '25-2031.00', 'Secondary School Teachers, Except Special and Career/Technical Education', 'High school teaching ') + onet(
    '25-2021.00', 'Elementary School Teachers, Except Special Education', 'Elementary teaching, for USF\'s whole-childhood version ') + CERT + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Institution pages: <a href="''' + UF3132 + '''">UF catalogue entry</a>; <a href="''' + FGCU3132 + '''">FGCU catalogue entry</a> (with the
secondary education programmes that use it); <a href="''' + USF3132 + '''">USF course inventory entry</a>.</li>
<li>The same family in Florida: <a href="/courses/EDF2130">EDF2130</a> (lower division, infancy through adolescence),
<a href="/courses/EDF3135">EDF3135</a> The Adolescent Learner (FAMU, UF), <a href="/courses/EDF3214">EDF3214</a> Human Development and
Learning, and the childhood courses <a href="/courses/EDF3122">EDF3122</a> and <a href="/courses/EDF3115">EDF3115</a>.</li>
<li>Similar courses outside Florida (a similar course, not an equivalent for transfer): University of Wisconsin-Madison
<a href="''' + UW321 + '''">ED PSYCH 321 Human Development in Adolescence</a> (the adolescence version); Texas A&amp;M
<a href="''' + TAMU + '''">EPSY 320 Child Development</a> (infancy to adolescence, like USF's).</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and hours</h3>
<p><strong>FGCU, UF and USF all carry EDF3132 at 3 credits.</strong> None publishes contact hours; the guide's 45 is derived from ''' + CONV + '''
UF's service-learning hours are part of the course.</p>
<h3>Prerequisites and position</h3>
<p>UF: sophomore standing or higher. FGCU and USF list none. At FGCU it is a Block 1 course in the secondary education B.A.s.</p>
''' + FIELD + '''<h3>Transfer</h3>
<p>All three carriers are universities, so the course is upper-division credit. Because the scopes differ, a student moving between them
should send the syllabus, not just the course number: UF's and FGCU's adolescence course does not cover early childhood, and USF's
whole-childhood course gives adolescence less time. A student who took <a href="/courses/EDF2130">EDF2130</a> at a state college has met
much of USF's content at lower-division level; ask the department in writing whether it counts, since a 2000-level course cannot supply
upper-division hours.</p>
''' + ai('Adolescence is where the stereotypes are strongest: a model will describe "teenagers" in one voice, while the course asks you to '
         'see how background, community and language make each student different.')

write('EDF3132', 'EDF3132: Child and Adolescent Development', h, 3, 45,
      'UF: sophomore standing or higher. FGCU and USF list none; FGCU places it in Block 1 of its secondary education B.A.s. SCOPE '
      'DIFFERS: UF (The Young Adolescent, ages 10-15) and FGCU (Adolescent Growth & Development) teach adolescence; USF teaches infancy '
      'through adolescence. FIELD HOURS: UF requires service-learning in a grade 6-12 setting. Expect Level 2 (fingerprint) background '
      'screening before entering a school: start it in week one.',
      dict(summary='Three public carriers (FGCU, UF, USF), all at 3 credits. None publishes contact hours.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('FGCU', 'Florida Gulf Coast University', 'Adolescent Growth & Dev', 3, None,
                          'No prerequisite. Adolescence in secondary settings; Block 1 of secondary education B.A.s. Uses OER.'),
                      off('UF', 'University of Florida', 'The Young Adolescent', 3, None,
                          'Sophomore standing. Ages 10-15; service-learning in grades 6-12 required.'),
                      off('USF', 'University of South Florida', 'Child and Adolescent Development', 3, None,
                          'No prerequisite. Infancy through adolescence, ELLs, classroom management, data use.')]))

# ---------------------------------------------------------------------------------------------------------------- EDF3122
h = '''<h2>Course Description</h2>
<div class="alert alert-warning"><strong>One number, two emphases.</strong> The statewide title of EDF3122 is <em>The Young Child</em>, and
UF teaches it that way, for its early childhood major. <strong>USF</strong> uses the number for <em>Learning and the Developing Child</em>,
child development through the lens of educational psychology, required in its physical education programme. Both are about children's
development, but the age focus and the audience differ.</div>
<p><strong>EDF3122</strong> is an upper-division course carried by two state universities, both at 3 credits:</p>
''' + table([('University of Florida (UF)', 'The Young Child', '3', 'not published; includes observation and participation in nursery '
              'school and kindergarten'),
             ('University of South Florida (USF)', 'Learning and the Developing Child', '3', 'not published')]) + '''
<ul>
<li><strong>UF, <em>The Young Child</em></strong>: <em>"Studies growth and development during infancy and early childhood. Laboratory
includes observation and participation in nursery school and kindergarten."</em> Prerequisite: the Early Childhood Education (age 3 to
grade 3) major. In UF Online's plan it is taken in semester five, alongside an early childhood practicum.</li>
<li><strong>USF, <em>Learning and the Developing Child</em></strong>: <em>"an introductory course designed to acquaint students with the
major theories and research in child development from the perspectives of educational psychology"</em>, covering physical, cognitive and
social-emotional development and its relation to learning, with classroom management and effective instruction. USF calls it <em>"a
required part of the undergraduate program in physical education (PE)"</em> and restricts it to College of Education majors.</li>
</ul>
<p><strong>A quick test:</strong> if the course spends its time on infants, toddlers and preschoolers and sends you to observe in a nursery
school or kindergarten, it is UF's. If it teaches learning theories, reinforcement and classroom instruction for school-age children, it is
USF's.</p>
''' + FEAP_P + SET + lo(
    ['Describe children\'s physical, cognitive, language, social and emotional development and how the domains interact (UF, USF).',
     'Explain the major theories of child development and learning, and apply them to a case, classroom or school setting (UF, USF).',
     'Identify individual differences among children and what they mean for teaching (UF, USF).',
     'Describe how language develops, including second-language acquisition in young children (UF: language in the primary years; USF: young '
     'children\'s versus adults\' second-language acquisition).'],
    ['Describe and contrast development across five domains, and the perceptual abilities of preschool and primary-age children (UF).',
     'Observe and take part in nursery school and kindergarten classrooms (UF).',
     'Discuss methods and ethics in studying children (USF).',
     'Explain why new learning must be meaningful to be remembered, and why reinforcing appropriate behaviour works better than punishing '
     'undesirable behaviour (USF).',
     'Identify which instructional methods work best for which learners, and apply reflection and research findings to practice (USF).'],
    ['Development in infancy and early childhood: physical and motor, perceptual, cognitive, language, social and emotional.',
     'Theories of development and learning: Piaget, Vygotsky, Erikson, behavioural and information-processing views.',
     'Language acquisition, first and second language.',
     'Individual differences and their implications for teaching.'],
    ['Observation and participation in nursery school and kindergarten (UF).',
     'Educational psychology: memory and meaningful learning, reinforcement, motivation, classroom management (USF).',
     'Research methods and ethics in child study (USF).',
     'Development and learning for physical education teachers (USF).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + OPEN + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + onet('25-2011.00', 'Preschool Teachers, Except Special Education', 'Preschool teaching ') + onet(
    '25-2012.00', 'Kindergarten Teachers, Except Special Education', 'Kindergarten teaching ') + onet(
    '25-2021.00', 'Elementary School Teachers, Except Special Education', 'Primary-grade teaching ') + onet(
    '25-2031.00', 'Secondary School Teachers, Except Special and Career/Technical Education',
    'Physical education teaching, for USF\'s PE students ') + CERT + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Institution pages: <a href="''' + UF3122 + '''">UF catalogue entry</a> and UF's <a href="''' + UFEYC + '''">Early Childhood Education
(UF Online) plan</a>; <a href="''' + USF3122 + '''">USF course inventory entry</a>.</li>
<li>Other early-childhood development courses in Florida: <a href="/courses/EDF3115">EDF3115</a> (Miami Dade, birth to eight),
<a href="/courses/CHD1220">CHD1220</a> Child Development for Teachers of Young Children (nine state colleges),
<a href="/courses/DEP2102">DEP2102</a> Child Growth and Development, <a href="/courses/DEP3103">DEP3103</a> Child Development (FSU, UWF),
<a href="/courses/EDF4112">EDF4112</a> Child Growth and Development (FGCU) and <a href="/courses/EDF4124">EDF4124</a> Child Growth and
Learning (Polk State, USF).</li>
<li>The rest of the set: <a href="/courses/EDF2130">EDF2130</a> and <a href="/courses/EDF3132">EDF3132</a>.</li>
<li>A similar course outside Florida (a similar course, not an equivalent for transfer): University of Wisconsin-Madison
<a href="''' + UW320 + '''">ED PSYCH 320 Human Development in Infancy and Childhood</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and hours</h3>
<p><strong>UF and USF both carry EDF3122 at 3 credits.</strong> Neither publishes contact hours; the guide's 45 is derived from ''' + CONV + '''
UF's observation and participation is described as the course's laboratory, within the 3 credits.</p>
<h3>Prerequisites and position</h3>
<p>UF: admission to the Early Childhood Education major. USF: College of Education majors only. Neither course is open to students outside
its programme, so it is rarely taken as an elective.</p>
''' + FIELD + '''<h3>Transfer</h3>
<p>Because the two universities teach different emphases under one number, a student moving between them should send the syllabus. A
student coming from a state college with <a href="/courses/CHD1220">CHD1220</a> or <a href="/courses/EDF2130">EDF2130</a> has met related
content at lower-division level; that does not supply upper-division hours, so ask the department in writing whether anything is waived.</p>
''' + ai('Early childhood is full of milestone charts, and a model will recite them as if every child met them on schedule; the course\'s '
         'observation work is about seeing real variation.')

write('EDF3122', 'EDF3122: Learning and the Developing Child', h, 3, 45,
      'UF (The Young Child): admission to the Early Childhood Education major. USF (Learning and the Developing Child): College of '
      'Education majors only; required in its physical education programme. EMPHASIS DIFFERS: UF covers infancy and early childhood; USF '
      'teaches child development with educational psychology for school-age learners. FIELD HOURS: UF includes observation and participation '
      'in nursery school and kindergarten. Expect Level 2 (fingerprint) background screening before entering a classroom: start it in '
      'week one.',
      dict(summary='Two public carriers (UF, USF), both at 3 credits. Neither publishes contact hours.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('UF', 'University of Florida', 'The Young Child', 3, None,
                          'Prerequisite: Early Childhood Education major. Infancy and early childhood; lab observation in nursery school '
                          'and kindergarten.'),
                      off('USF', 'University of South Florida', 'Learning and the Developing Child', 3, None,
                          'College of Education majors only; required for the PE programme. Educational psychology emphasis.')]))

# ---------------------------------------------------------------------------------------------------------------- EDF3115
h = '''<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Two carriers, two age ranges.</strong> Both public carriers of EDF3115 are state colleges teaching it
in their bachelor's programmes, and both describe typical and atypical development, developmental and learning theories, brain research
and attachment. But <strong>Miami Dade</strong> covers <strong>fertilization through age eight</strong>, for early childhood teachers, and
<strong>Florida Gateway</strong> covers <strong>children aged 5 to 12</strong>, for elementary teacher candidates. The two overlap only from
five to eight.</div>
<p><strong>EDF3115</strong> (statewide title <em>Child Development and Teaching</em>) is an upper-division child development course for
future teachers. Both carriers give it 3 credits:</p>
''' + table([('Florida Gateway College (FGC)', 'Child Development and Teaching', '3', 'not published'),
             ('Miami Dade College (MDC)', 'Child Development for ECE Teachers', '3', 'not published')]) + '''
<ul>
<li><strong>Miami Dade</strong>: <em>"an overview of human life from fertilization through eight years of age"</em>, examining the
prenatal, infancy and early childhood periods, typical and atypical development, developmental and learning theories, brain research,
attachment and relationships. The statewide record lists EEC 1000 (Introduction to Early Childhood Education) as the prerequisite.</li>
<li><strong>Florida Gateway</strong>: human development with emphasis on <em>"children aged 5 to 12 years"</em>; teacher candidates
examine typical and atypical development, developmental and learning theories, and research on reading acquisition, brain development,
attachment and relationships, <em>"to inform effective teaching practices."</em></li>
</ul>
<p><strong>A quick test:</strong> if the course begins with genetics, prenatal development and birth, it is Miami Dade's early childhood
version. If it begins with the school-age child and reading acquisition, it is Florida Gateway's elementary version.</p>
<p>⚠ UF's catalogue also lists an EDF 3115, <em>Child Development for Inclusive Education</em> (development of children with disabilities and
gifted children in general education classrooms; sophomore standing), but the current statewide course record does not show UF as a carrier.
Ask UF whether it is still taught.</p>
''' + FEAP_P + SET + lo(
    ['Explain the major theories of development and learning (MDC, FGC), and the research behind them (MDC: research methods; FGC: '
     'current research on reading, the brain and attachment).',
     'Describe development across domains (physical, cognitive, language, social and emotional) for the age range the course covers (MDC, '
     'FGC).',
     'Distinguish typical from atypical development, and explain that children develop and learn at different rates (MDC, FGC).',
     'Explain how brain development, attachment and early relationships shape learning (MDC, FGC).',
     'Explain how the social and physical environment, family and culture affect development and learning (MDC, FGC).'],
    ['Analyse heredity and environment, prenatal development and birth, and bonding (MDC).',
     'Describe physical growth, health, nutrition, sleep and common childhood health conditions (MDC).',
     'Describe moral development, including prosocial and antisocial behaviour (MDC).',
     'Explain how instructional settings, grouping, curriculum and home-school connections affect English language learners (MDC).',
     'Identify factors that affect young children\'s mental health, and the effect of language delays on development and behaviour (FGC).',
     'Apply developmental theory to support academic access and opportunity for all students (FGC).'],
    ['The science of child development: theories and research methods.',
     'Cognitive development and intelligence; information processing; language and thinking.',
     'Social and emotional development: temperament, attachment, self-concept, emotional regulation.',
     'Brain development.',
     'Typical and atypical development; varying rates of development.',
     'Family, culture and environment.'],
    ['Genetics, prenatal development, birth and infancy (MDC).',
     'Physical development, health, nutrition and sleep (MDC).',
     'Moral and spiritual development (MDC).',
     'English language learners (MDC).',
     'Reading acquisition and the school-age child (FGC).',
     'Mental health and language delays (FGC).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
''' + OPEN + '''</ul>
<h2>Career Pathways</h2>
<ul>
''' + onet('25-2011.00', 'Preschool Teachers, Except Special Education', 'Preschool teaching ') + onet(
    '25-2012.00', 'Kindergarten Teachers, Except Special Education', 'Kindergarten teaching ') + onet(
    '25-2021.00', 'Elementary School Teachers, Except Special Education', 'Elementary teaching ') + onet(
    '39-9011.00', 'Childcare Workers', 'Child care ') + onet(
    '11-9031.00', 'Education and Childcare Administrators, Preschool and Daycare', 'Running a preschool or child-care centre, after '
    'experience ') + CERT + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Institution pages: <a href="''' + MDC3115 + '''">Miami Dade's course competencies for EDF3115</a> (PDF);
<a href="''' + UF3115 + '''">UF's catalogue entry for EDF 3115</a> (the inclusive-education version).</li>
<li>Related courses in Florida: <a href="/courses/EEC1000">EEC1000</a> Introduction to Early Childhood Education (MDC's prerequisite);
<a href="/courses/CHD1220">CHD1220</a> Child Development for Teachers of Young Children (nine state colleges, including Florida Gateway);
<a href="/courses/EDF3122">EDF3122</a> (UF's <em>The Young Child</em>); <a href="/courses/EDF4124">EDF4124</a> Child Growth and Learning
(Polk State, USF); <a href="/courses/EDF4112">EDF4112</a> (FGCU); <a href="/courses/EDF3214">EDF3214</a> Human Development and Learning;
and the lower-division <a href="/courses/EDF2130">EDF2130</a>.</li>
<li>A similar course outside Florida (a similar course, not an equivalent for transfer): University of Wisconsin-Madison
<a href="''' + UW320 + '''">ED PSYCH 320 Human Development in Infancy and Childhood</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and hours</h3>
<p><strong>Florida Gateway and Miami Dade both carry EDF3115 at 3 credits.</strong> Neither publishes contact hours; the guide's 45 is
derived from ''' + CONV + '''</p>
<h3>Prerequisites and position</h3>
<p>Miami Dade: EEC 1000, according to the statewide course record. Florida Gateway's record shows no prerequisite; it is written for
teacher candidates. Both are 3000-level courses at state colleges that award bachelor's degrees in education, a reminder that a state
college can teach upper-division courses.</p>
<p>Neither carrier's description mentions field hours. If your section includes classroom observation, expect Level 2 (fingerprint)
background screening first; start it in the first week. Suspected abuse or neglect is reported to the <a href="''' + DCF + '''">Florida
Abuse Hotline</a>, 1-800-96-ABUSE.</p>
<h3>Transfer</h3>
<p>Because the two carriers cover different age ranges, send the syllabus, not just the number. A student moving from Florida Gateway's
5-to-12 course into an early childhood (birth to eight) programme may be missing infancy and prenatal development, and a student moving the
other way may be missing the upper-elementary years.</p>
''' + ai('Young children\'s development is easy to over-generalise: a model will say what "a four-year-old" does, while the course stresses '
         'varying rates and atypical development.')

write('EDF3115', 'EDF3115: Child Development for ECE Teachers', h, 3, 45,
      'MDC (Child Development for ECE Teachers): EEC 1000, per the statewide course record. Florida Gateway (Child Development and '
      'Teaching): none shown; written for teacher candidates. AGE RANGE DIFFERS: MDC covers fertilization through age eight (early '
      'childhood); Florida Gateway covers ages 5 to 12 (elementary). Send the syllabus on transfer. If a section includes classroom '
      'observation, start Level 2 (fingerprint) background screening in week one.',
      dict(summary='Two public carriers (FGC, MDC), both state colleges, both at 3 credits. Neither publishes contact hours.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('FGC', 'Florida Gateway College', 'Child Development and Teaching', 3, None,
                          'Children aged 5 to 12; teacher candidates; reading acquisition, brain development, attachment.'),
                      off('MDC', 'Miami Dade College', 'Child Development for ECE Teachers', 3, None,
                          'Prerequisite EEC 1000 (statewide record). Fertilization through age eight.')]))
