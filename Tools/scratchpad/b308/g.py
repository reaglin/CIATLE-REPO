# -*- coding: utf-8 -*-
"""Batch 308: drafts for EDF3604, DEP2001, EDF4782.
    python scratchpad/b308/g.py   (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import lo, off, table, write  # noqa: E402

CONV = "Florida's convention of 15 contact hours per credit for a lecture course."
# Institution pages (each fetched 2026-12-17)
UF3604 = 'https://catalog.ufl.edu/search/?P=EDF%203604'
GCSC_DEP = 'https://www.gulfcoast.edu/catalog/current/courses/dep/index.html'
PESC_DEP = 'https://pensacolastate.smartcatalogiq.com/en/2025-2026/catalog/courses/dep-developmental-psychology/2000/dep-2001'
# Florida law and open materials (each fetched 2026-12-17)
FEAP = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-5-065'
PPC = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-10-081'
S1012795 = 'https://www.flsenate.gov/Laws/Statutes/2026/1012.795'
S402305 = 'https://www.flsenate.gov/Laws/Statutes/2026/402.305'
FTCE = 'https://www.fl.nesinc.com/'
DCF = 'https://www.myflfamilies.com/services/abuse/abuse-hotline'
FERPA = 'https://studentprivacy.ed.gov/ferpa'
CDA = 'https://www.cdacouncil.org/en/'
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
                 + onet('25-2031.00', 'Secondary School Teachers, Except Special and Career/Technical Education', 'High school teaching ')
                 + onet('25-2052.00', 'Special Education Teachers, Kindergarten and Elementary School', 'Exceptional student education ')
                 + onet('25-9031.00', 'Instructional Coordinators', 'Curriculum and instructional coordination ')
                 + '</ul>\n')

FEAP_LI = ('<li><a href="' + FEAP + '">Rule 6A-5.065, Florida Administrative Code: the Florida Educator Accomplished Practices '
           '(FEAPs)</a>, the standards Florida teacher-preparation courses are written against.</li>\n'
           '<li><a href="' + FTCE + '">Florida Teacher Certification Examinations (FTCE)</a>: the official testing site, including the '
           'Professional Education test.</li>\n')

REPORT = ('Chapter 39 of the Florida Statutes makes teachers and child care workers mandatory reporters: known or suspected child abuse, '
          'neglect or abandonment is reported to the <a href="' + DCF + '">Florida Abuse Hotline</a>, 1-800-96-ABUSE (1-800-962-2873), 24 '
          'hours a day; call 911 if a child is in immediate danger.')


def ai(lead, extra, law=True):
    return ('<h2>AI Integration (Optional)</h2>\n<p>' + lead + ' ' + extra
            + (' Florida education law and rules change often, and a model trained on older text will state an out-of-date rule '
               'confidently; check every requirement against the statute, the State Board rule or your advisor.' if law else '')
            + ' Never put a real child\'s name, behaviour or records into an AI tool, and follow your instructor\'s policy on AI-assisted '
            'work.</p>')


# ---------------------------------------------------------------------------------------------------------------- EDF3604
h = '''<h2>Course Description</h2>
<p><strong>EDF3604 Social Foundations of Education</strong> (statewide title <em>Foundations of Education</em>) is an upper-division course
on schools as social institutions: what society asks of its schools, how social structures and values shape what schools do, and the
enduring arguments about both. Two Florida public universities carry it, both at 3 credits: the <strong>University of Florida</strong>
(<em>Social Foundations of Education</em>) and the <strong>University of South Florida</strong> (<em>Schools and Society</em>).</p>
<ul>
<li><strong>University of Florida</strong>: <em>"Educative effects of social structures and social values and the issues involved in
appraising these effects, including the resulting social demands upon schools."</em> Prerequisite: sophomore standing or higher. UF marks it
as satisfying <strong>6,000 words of the writing requirement</strong>, and lists it among the specialization courses of its B.A. in
Education Sciences (tracks including Educational Psychology and Research, Schools, Society, and Policy, and Counseling and Human
Services).</li>
<li><strong>University of South Florida</strong>: students <em>"will be introduced to issues that affect students, schools, and
education. They will learn to identify, describe, and explain various educational perspectives. They will also learn to evaluate the context
within which schools function."</em> USF's record requires upper-class standing and lists four outcomes: models of how classrooms and
schools operate as organisations, the significance of enduring issues in education, educational perspectives, and sustained writing.</li>
</ul>
<p>Both universities describe a sociology-of-education course with a large writing component. Readings named in USF's record include Arum
and Beattie, <em>The Structure of Schooling: Readings in the Sociology of Education</em>; Spring, <em>American Education</em>; and Tozer,
Violas and Senese, <em>School and Society</em>.</p>
''' + lo(
    ['Explain how social structures (class, race and ethnicity, gender, language, family and community) affect schooling and educational '
     'outcomes.',
     'Identify, describe and compare major perspectives on the purposes of education in a democratic society.',
     'Explain how classrooms and schools operate as organisations, and the context of policy, funding and governance within which they '
     'function.',
     'Evaluate enduring issues in education (equity, access, accountability, the curriculum, school choice) using evidence.',
     'Write a sustained, evidence-based argument about an issue in education.'],
    ['Trace the historical roots of present-day debates about American schooling.',
     'Relate social-foundations questions to a Florida classroom, school district or education policy.',
     'Use primary readings in the sociology and philosophy of education.'],
    ['Purposes of schooling: democratic, economic and social aims.',
     'Sociology of education: stratification, social mobility and the school as an institution.',
     'Schools as organisations; teachers\' work and professional roles.',
     'Diversity and equity: race, class, gender, language, disability.',
     'Governance, funding and policy: federal, state and local roles.'],
    ['Historical foundations of American education.',
     'Philosophical perspectives on education.',
     'School reform movements, accountability and choice.',
     'Global and comparative perspectives.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Texts named in USF's record: Arum and Beattie, <em>The Structure of Schooling</em>; Schultz (ed.), <em>Sources: Notable Selections in
Education</em>; Spring, <em>American Education</em>; Tozer, Violas and Senese, <em>School and Society</em>. These are old editions in the
record; buy the edition your instructor names.</li>
''' + FEAP_LI + '''</ul>
''' + TEACH_CAREERS.replace('</ul>\n', onet('25-1081.00', 'Education Teachers, Postsecondary', 'Graduate study and university teaching in '
                                            'education ') + '</ul>\n') + '''<h2>Where to Learn More</h2>
<ul>
<li>UF's catalogue entry: <a href="''' + UF3604 + '''">EDF 3604 Social Foundations of Education</a>.</li>
<li>The same ground in Florida under other numbers: <a href="/courses/EDF3609">EDF3609</a> Social and Historical Foundations of Education
(UF, Valencia), <a href="/courses/EDF4604">EDF4604</a> (FIU, St. Petersburg), <a href="/courses/EDF3514">EDF3514</a> History of Education in
the United States (UF, USF), and the lower-division introduction <a href="/courses/EDF2005">EDF2005</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + table([('University of Florida (UF)', 'Social Foundations of Education', '3', 'sophomore standing or higher; 6,000-word writing '
              'requirement'),
             ('University of South Florida (USF)', 'Schools and Society', '3', 'upper-class standing')],
            head=('Institution', 'Its title', 'Credits', 'Prerequisite and notes')) + '''
<p>Both carry EDF3604 at <strong>3 credits</strong>; neither publishes contact hours, so the guide's 45 is derived from ''' + CONV + '''
Florida International University once carried the number (<em>Schooling in America</em>); FIU's record is inactive.</p>
<h3>Writing</h3>
<p>Expect to write a good deal. UF counts the course toward the university writing requirement (6,000 words), and USF's outcomes include
"sustained writing". Plan the papers from the first week.</p>
<h3>Not a teacher-preparation course on its own</h3>
<p>EDF3604 is an education-studies course. It suits students of education policy, counselling and human services, and future teachers, but
it does not lead to educator certification by itself. Teacher-preparation programmes in Florida set their own foundations requirement; if
you mean to use this course for one, check the programme's list before you register.</p>
''' + ai('AI assistants can summarise a reading, explain a sociological theory and suggest counter-arguments to test your own.',
         'Questions about schools and society are contested, and a model tends to give one confident framing and to invent citations; read '
         'the primary sources, check every reference, and make the argument your own. The writing requirement exists to build that skill.')

write('EDF3604', 'EDF3604: Social Foundations of Education', h, 3, 45,
      'University of Florida: sophomore standing or higher (the course counts 6,000 words toward UF\'s writing requirement). University of '
      'South Florida (titled "Schools and Society"): upper-class standing. Both carry it at 3 credits. An education-studies course, not '
      'teacher preparation by itself; check a programme\'s requirement list before using it for one.',
      dict(summary='2 Florida public universities carry EDF3604, both at 3 credits; neither publishes hours. FIU\'s old record is inactive.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('UF', 'University of Florida', 'Social Foundations of Education', 3, None,
                          'Sophomore standing or higher; 6,000 words of the writing requirement; B.A. in Education Sciences specialization.'),
                      off('USF', 'University of South Florida', 'Schools and Society', 3, None,
                          'Upper-class standing; sociology of education readings.')]))

# ---------------------------------------------------------------------------------------------------------------- DEP2001
DEP_ROWS = [
    ('Florida Gateway College (FGC)', 'Child Development', 'prenatal through the late teens',
     'reading and writing readiness (ENC 0025 and REA 0017, or ENC 0027C, with a C, or placement)'),
    ('Florida International University (FIU)', 'Psychology of Infancy and Childhood', 'infancy and childhood',
     'none listed; fall, spring and summer'),
    ('Gulf Coast State College (GCSC)', 'Infant and Child Psychology', 'prenatal through early childhood',
     'none listed; fall and spring; 3 lecture hours'),
    ('Pensacola State College (PESC)', 'Child Development', 'conception through adolescence',
     'none; fall, spring, summer; part of the 120 training hours for the FCCPC or CDA'),
]

h = '''<h2>Course Description</h2>
<p><strong>DEP2001 Child Development</strong> (statewide title <em>Basic Developmental Psychology: Infancy and Childhood</em>) is a
lower-division course on how children grow: physical, cognitive, language, emotional and social development, and the theories and research
that explain it. Four Florida public institutions carry it, all at 3 credits: Florida Gateway College, Florida International University,
Gulf Coast State College and Pensacola State College.</p>
<p>FIU's description is the shortest statement of the subject: <em>"An introduction to human development focusing on infancy and childhood.
Particular attention will be devoted to intellectual, personality, and social development. Consideration will be given to both theoretical
and empirical perspectives."</em></p>
<h3>Which ages: it depends on the college</h3>
<p>⚠ The four carriers cover different spans under the same number. Gulf Coast's <em>Infant and Child Psychology</em> runs from the prenatal
period <strong>through early childhood</strong>; FIU's covers infancy and childhood; Pensacola State's runs <strong>from conception through
adolescence</strong>; and Florida Gateway's runs from the prenatal period <strong>through the late teens</strong>, with emphasis on how
changing social norms affect healthy and maladaptive development. If you need adolescence for a later course or programme, check the
syllabus.</p>
<h3>Two audiences</h3>
<p>At Pensacola State the course also serves early childhood education: it examines <em>"the role of adults in promoting optimum
development of children"</em> and <em>"fulfills a portion of the required 120 hours of training for the Florida Child Care Professional
Credential (FCCPC) or a National Child Development Associate (CDA)."</em> An older Pensacola State course record adds 10 hours of service
learning or observation in an early childhood setting. Elsewhere the course is taught as developmental psychology for psychology, education
and health students.</p>
<h3>The same subject under three numbers</h3>
<p>⚠ Florida teaches introductory child psychology under three numbers, and no public institution carries more than one of them:
<strong>DEP2001</strong> (4 institutions), <a href="/courses/DEP2002">DEP2002</a> Child Psychology (8) and
<a href="/courses/DEP2102">DEP2102</a> Child Growth and Development (4). A programme that names one number does not automatically accept
another, so keep your syllabus if you transfer. <a href="/courses/DEP2004">DEP2004</a> Human Growth and Development (30 institutions) is a
different course: it covers the whole lifespan, not childhood alone.</p>
''' + lo(
    ['Compare the major theories of child development (for example Piaget, Vygotsky, Erikson, behavioural and social learning, attachment '
     'and ecological systems theory).',
     'Describe physical and motor, cognitive, language, emotional and social development from the prenatal period through childhood.',
     'Explain genetic and environmental influences on development, including prenatal influences and the birth process.',
     'Explain how family, culture, socioeconomic status, gender and ability shape development.',
     'Describe the research methods used to study children, and distinguish theory from empirical evidence.'],
    ['Describe development in adolescence (Florida Gateway, Pensacola State).',
     'Identify developmentally appropriate environments and behaviour guidance for young children, and design a quality early childhood '
     'setting (Pensacola State).',
     'Discuss the challenges associated with poverty, disability, and abuse and neglect, and select resources for children and families '
     '(Pensacola State).',
     'Explain how changing societal norms affect healthy and maladaptive development (Florida Gateway).',
     'Relate theory to observation of children in an early childhood setting (Pensacola State).'],
    ['Theories and research methods in child development.',
     'Heredity, prenatal development and birth.',
     'Infancy and toddlerhood: physical, motor, perceptual and cognitive growth; attachment.',
     'Early childhood: language, play, self-concept, emotional regulation.',
     'Middle childhood: cognitive development, schooling, peers, moral development.',
     'Family, culture, socioeconomic context and diversity.'],
    ['Adolescence: puberty, identity and social relationships (where the college\'s span reaches it).',
     'Early childhood education: environments, guidance and the role of adults.',
     'Children with disabilities and special needs.',
     'Racial identity and gender development.',
     'Child abuse and neglect, and the duty to report.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>A text named in a college record: Martorell, <em>Child</em>, 3rd edition (McGraw-Hill, 2023; Pensacola State). Buy the edition your
instructor names.</li>
<li>Free texts: Paris, Ricardo, Rymond and Johnson, <a href="''' + LT + '''"><em>Child Growth and Development</em></a> (LibreTexts);
OpenStax, <a href="''' + OSP + '''"><em>Psychology 2e</em>, chapter 9, Lifespan Development</a>.</li>
<li><a href="''' + HCDC + '''">Harvard Center on the Developing Child</a>: free research summaries on early brain development, stress and
executive function.</li>
</ul>
<h2>Career Pathways</h2>
<p>The course is a common early requirement in psychology, education, early childhood and health programmes. On its own it qualifies no one
for a job, but at Pensacola State it counts toward the training hours for an early childhood staff credential.</p>
<ul>
''' + (onet('25-2011.00', 'Preschool Teachers, Except Special Education', 'Preschool teaching ')
       + onet('39-9011.00', 'Childcare Workers', 'Child care ')
       + onet('11-9031.00', 'Education and Childcare Administrators, Preschool and Daycare', 'Child care centre direction ')
       + onet('25-2021.00', 'Elementary School Teachers, Except Special Education', 'Elementary teaching, after a bachelor\'s degree ')
       + onet('21-1021.00', 'Child, Family, and School Social Workers', 'Child and family social work, after further study ')) + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>College pages: <a href="''' + PESC_DEP + '''">Pensacola State College, DEP 2001</a>; <a href="''' + GCSC_DEP + '''">Gulf Coast State
College, developmental psychology courses</a>.</li>
<li>The same subject in Florida under other numbers: <a href="/courses/DEP2002">DEP2002</a>, <a href="/courses/DEP2102">DEP2102</a>; the
lifespan course <a href="/courses/DEP2004">DEP2004</a>.</li>
<li>Early childhood credentials: <a href="''' + CDA + '''">Council for Professional Recognition (the CDA credential)</a>;
<a href="''' + S402305 + '''">section 402.305, Florida Statutes</a> (licensed child care facilities: for every 20 children, one staff member
must hold a CDA, a child care professional credential, or an equivalent).</li>
</ul>
<h2>Special Information</h2>
<h3>Credits, span and prerequisites by institution</h3>
''' + table(DEP_ROWS, head=('Institution', 'Its title', 'Ages covered', 'Prerequisite and notes')) + '''
<p>All four carry DEP2001 at <strong>3 credits</strong>. Gulf Coast lists 3 lecture hours a week; no carrier publishes a term total, so the
guide's 45 contact hours are derived from ''' + CONV + '''</p>
<h3>Observation hours and screening</h3>
<p>Where the course includes observation or service learning in a child care or school setting, the setting will usually require
<strong>background screening</strong> first (Florida screens child care personnel at level 2 under chapter 435), and clearance takes time, so
ask in the first week. Keep children's names out of your notes and assignments. ''' + REPORT + '''</p>
''' + ai('AI assistants can explain a developmental theory, compare two theorists and suggest what to look for in an observation.',
         'They also state developmental "milestones" as fixed ages when real children vary widely, and they repeat popular claims research '
         'has not supported; check against your text and a reliable source.', law=False)

write('DEP2001', 'DEP2001: Child Development', h, 3, 45,
      'Florida Gateway: reading and writing readiness (ENC 0025 and REA 0017, or ENC 0027C, grade C, or placement). FIU, Gulf Coast and '
      'Pensacola State: none listed. All four at 3 credits. ⚠ The span differs: Gulf Coast ends at early childhood, Pensacola State and '
      'Florida Gateway run through adolescence. ⚠ The same subject is DEP2002 or DEP2102 at other colleges; keep the syllabus if you '
      'transfer. Observation hours, where required, need background screening first.',
      dict(summary='4 Florida public institutions carry DEP2001, all at 3 credits; Gulf Coast lists 3 lecture hours a week. The age span '
                   'covered differs by college.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off(c, r[0].split(' (')[0], r[1], 3, None, 'Covers ' + r[2] + '. Prerequisite: ' + r[3] + '.')
                      for c, r in zip(['FGC', 'FIU', 'GCSC', 'PESC'], DEP_ROWS)]))

# ---------------------------------------------------------------------------------------------------------------- EDF4782
h = '''<h2>Course Description</h2>
<p><strong>EDF4782 Education Law, Policy, and Social Justice Issues</strong> (statewide title <em>Ethics and Law</em>) is an upper-division
course on the law that governs schools and teachers: court cases, statutes, rules and policies, and the ethical standards of the profession.
Two Florida public institutions carry it: <strong>Florida International University</strong> at 3 credits and <strong>Florida SouthWestern
State College</strong>, as <em>Ethics and Law</em>, at <strong>2 credits</strong>.</p>
<h3>Florida International University</h3>
<p>FIU's course <em>"reviews significant educational laws, court cases and policies that effect teaching and learning in today's
schools."</em> FIU's record lists no prerequisite, offers it in the fall term only, and marks it a <strong>Global Learning</strong> course.
Its outcomes: identify court cases on student and teacher rights in a real school setting; describe the political issues that influence
public education at the federal, state and local levels; explain how education policies affect schools, teachers and students; explain the
function of law in society and in schools; and relate the political, social and legal structures of schools. Its topic list runs from forms
of law and the courts, through student rights and discipline, student records (FERPA), equal educational opportunity, the rights of students
with special needs, teachers' constitutional rights, employment, dismissal and due process, and collective bargaining, to school liability,
the history of education policy, testing and accountability, and social justice and the right to a quality education. The text named is
Nathan Essex, <em>The 200 Most Frequently Asked Legal Questions for Educators</em>.</p>
<h3>Florida SouthWestern State College</h3>
<p>FSW's course <em>"examines public and private school law and ethical issues as they affect teachers' rights and legal responsibilities to
students, including an examination of students' legal rights and the ethical parameters of education. State, federal, and case law and policy
affecting school district management, educators, parents, and students are reviewed."</em> It is open to students admitted to FSW's
Bachelor of Science in Education programme (or with the dean's permission). Its outline adds two Florida-specific items: the
<strong>Individuals with Disabilities Education Act (IDEA)</strong> and the <strong>Florida META Consent Decree</strong> (<em>LULAC et al. v. the
Florida DOE</em>, 1990, as the college's record names it), which governs how English language learners are identified, placed and assessed. Critical tasks are a
policy review project, an IDEA and English-learner exercise, and a review of Florida's principles of professional conduct.</p>
''' + lo(
    ['Explain the sources of education law (constitutions, statutes, rules, court decisions) and the roles of federal, state and local '
     'government in education.',
     'Identify the leading court cases on student rights (speech, search, discipline, due process) and teacher rights and duties.',
     'Explain the law on student records and privacy (FERPA) and on students with disabilities (IDEA and Section 504).',
     'Apply Florida\'s Principles of Professional Conduct for the Education Profession (Rule 6A-10.081) to classroom situations.',
     'Analyse how national, state and local policies affect schools, teachers and students.'],
    ['Examine equal educational opportunity, social justice and education as a constitutional right (FIU).',
     'Explain the Florida META Consent Decree and its requirements for English language learners (FSW).',
     'Explain teacher employment law: contracts, dismissal and due process, discrimination and collective bargaining (FIU).',
     'Develop a legal framework for classroom practice in a K-12 setting (FSW).'],
    ['Forms of law; the courts and how to read a judicial decision.',
     'State authority over education: the Legislature, the State Board and the Department of Education.',
     'Student rights and restrictions; student discipline.',
     'Student records and FERPA; liability and negligence.',
     'Students with disabilities: IDEA and Section 504.',
     'Teachers\' constitutional rights; professional ethics and conduct in Florida.'],
    ['Equal educational opportunity: race, gender and language.',
     'English language learners and the META Consent Decree.',
     'Teacher employment, dismissal and collective bargaining.',
     'Testing and accountability policy; school attendance and instructional programmes.',
     'Social justice issues in public education.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Text named in FIU's record: Nathan Essex, <em>The 200 Most Frequently Asked Legal Questions for Educators</em>. Buy the edition your
instructor names.</li>
<li><a href="''' + PPC + '''">Rule 6A-10.081, Florida Administrative Code: Principles of Professional Conduct for the Education Profession in
Florida</a>.</li>
<li><a href="''' + S1012795 + '''">Section 1012.795, Florida Statutes</a>: the Education Practices Commission's authority to discipline
educators, up to revoking a certificate.</li>
<li><a href="''' + FERPA + '''">FERPA</a> (U.S. Department of Education, Protecting Student Privacy).</li>
''' + FEAP_LI + '''</ul>
''' + TEACH_CAREERS.replace('</ul>\n', onet('11-9032.00', 'Education Administrators, Kindergarten through Secondary',
                                            'School administration, after teaching experience and a master\'s degree ') + '</ul>\n') + '''<h2>Where to Learn More</h2>
<ul>
<li>The same ground in Florida under other numbers: <a href="/courses/EDF4603">EDF4603</a> (seven institutions, including UCF, Daytona State
and St. Johns River: ethical, legal and safety issues), the lower-division <a href="/courses/EDF2720">EDF2720</a> Children in Schools:
Legal, Ethical and Safety Concerns, and <a href="/courses/EDF4604">EDF4604</a> (FIU's social foundations course).</li>
<li>Florida law: <a href="''' + PPC + '''">Rule 6A-10.081</a>; <a href="''' + S1012795 + '''">section 1012.795, Florida Statutes</a>.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + table([('Florida International University (FIU)', 'Education Law, Policy, and Social Justice Issues', '3',
              'none listed; fall term only; Global Learning'),
             ('Florida SouthWestern State College (FSW)', 'Ethics and Law', '⚠ 2',
              'admission to FSW\'s B.S. in Education, or the dean\'s permission')],
            head=('Institution', 'Its title', 'Credits', 'Prerequisite and notes')) + '''
<p>⚠ The two carriers differ by a credit: <strong>FIU 3, FSW 2</strong>. Neither publishes contact hours; by ''' + CONV + ''' that is 45 hours
at FIU (the guide's figure) and 30 at FSW. A student moving from FSW to a programme that requires a 3-credit course may be a credit short;
check with the receiving programme.</p>
<h3>Old rule numbers</h3>
<p>⚠ FSW's course record cites Florida's code of ethics and principles of professional conduct by their old numbers, <em>6B-1.001</em> and
<em>6B-1.006</em>. The current rule is <strong>Rule 6A-10.081</strong>, whose history notes it was "formerly 6B-1.006", and it has been
amended several times since 2016. Older handouts and websites still use the 6B numbers; quote the current rule.</p>
<h3>Why it matters to a teacher</h3>
<p>Breaking the Principles of Professional Conduct can cost an educator the certificate: the Education Practices Commission may suspend or
revoke it (section 1012.795). The rule includes duties such as reporting known violations and self-reporting certain arrests. ''' + REPORT + '''</p>
''' + ai('AI assistants can summarise a court case, explain a statute and draft a policy comparison.',
         'They also invent cases and citations, mix up federal and state law, and miss recent amendments; check every case in a reliable '
         'reporter and every rule in its current official text. Nothing a tool writes is legal advice.')

write('EDF4782', 'EDF4782: Education Law, Policy, and Social Justice Issues', h, 3, 45,
      'FIU (3 credits): none listed; fall term only. Florida SouthWestern ("Ethics and Law", 2 credits): admission to its B.S. in '
      'Education, or the dean\'s permission. ⚠ The credit differs (FIU 3, FSW 2); check with a receiving programme that needs 3. FSW\'s '
      'record cites the old ethics rule numbers (6B-1.001, 6B-1.006); the current rule is 6A-10.081.',
      dict(summary='2 Florida public institutions carry EDF4782: FIU at 3 credits and Florida SouthWestern at 2. Neither publishes hours.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV + ' FSW\'s 2 credits would be 30 hours.',
           offerings=[off('FIU', 'Florida International University', 'Education Law, Policy, and Social Justice Issues', 3, None,
                          'No prerequisite listed; fall term only; Global Learning course.'),
                      off('FSWSC', 'Florida SouthWestern State College', 'Ethics and Law', 2, None,
                          'Admission to the B.S. in Education or the dean\'s permission; IDEA and the META Consent Decree.')]))
