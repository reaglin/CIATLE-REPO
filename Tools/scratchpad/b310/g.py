# -*- coding: utf-8 -*-
"""Batch 310: drafts for DEP2302, EEX4094, EEX3294, EEX3754, EEX4024.
    python scratchpad/b310/g.py   (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import lo, off, table, write  # noqa: E402

CONV = "Florida's convention of 15 contact hours per credit for a lecture course."
# Florida law and open materials (each fetched and read 2026-12-18, or in batch 309 where marked)
R_AUT = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-4-01796'
R_SPD = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-4-01793'
R_ESE = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-4-01795'
R_ELIG = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-6-03023'
S100357 = 'https://www.flsenate.gov/Laws/Statutes/2026/1003.57'
ADA = 'https://www.ada.gov/'
UDL = 'https://udlguidelines.cast.org/'
FND = 'https://fndusa.org/'
L988 = 'https://988lifeline.org/'
FEAP = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-5-065'  # batch 309
PPC = 'https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-6A-10-081'  # batch 308/309
FERPA = 'https://studentprivacy.ed.gov/ferpa'  # batch 308/309
DCF = 'https://www.myflfamilies.com/services/abuse/abuse-hotline'  # batch 309
FTCE = 'https://www.fl.nesinc.com/'  # batch 309


def onet(code, name, note=''):
    return ('<li>%s(O*NET <a href="https://www.onetonline.org/link/summary/%s">%s %s</a>)</li>\n'
            % (note, code, code, name))


def c(cid, label=None):
    return '<a href="/courses/%s">%s</a>' % (cid, label or cid)


SPED_E = onet('25-2052.00', 'Special Education Teachers, Kindergarten and Elementary School', 'Special education teaching, elementary ')
SPED_S = onet('25-2058.00', 'Special Education Teachers, Secondary School', 'Special education teaching, secondary ')
AIDE = onet('25-9042.00', 'Teaching Assistants, Preschool, Elementary, Middle, and Secondary School, Except Special Education',
            'Paraprofessional work, a common first job in a school ')
HSA = onet('21-1093.00', 'Social and Human Service Assistants', 'Disability services and community agency work ')
CERT = ('<p>No single course qualifies anyone to teach. Florida educator certification needs a bachelor\'s degree, passing scores on the '
        '<a href="' + FTCE + '">Florida Teacher Certification Examinations</a> and, for a professional certificate, a state-approved '
        'preparation route.</p>\n')
REPORT = ('Chapter 39 of the Florida Statutes makes school personnel mandatory reporters: known or suspected child abuse, neglect or '
          'abandonment is reported to the <a href="' + DCF + '">Florida Abuse Hotline</a>, 1-800-96-ABUSE (1-800-962-2873), 24 hours a day; '
          'call 911 if a child is in immediate danger.')
SCREEN = ('⚠ A field placement in a school usually needs a district background screening (fingerprinting) before the first visit; start it '
          'in the first week, because clearance takes time.')


def ai(text):
    return ('<h2>AI Integration (Optional)</h2>\n<p>' + text + ' Never put a real student\'s name, records, evaluation or IEP into an AI '
            'tool (student records are protected by <a href="' + FERPA + '">FERPA</a>), and follow your instructor\'s policy on AI-assisted '
            'work.</p>')


# ---------------------------------------------------------------------------------------------------------------- DEP2302
DEP = [
    ('BC', 'Broward College', 'Developmental Psych II: Adolescent &amp; Young Adult', 'eligibility for ENC 1101'),
    ('FSCJ', 'Florida State College at Jacksonville', 'Adolescent Psychology',
     'placement into ENC 1101; 45 contact hours published; text Santrock, <em>Adolescence</em>'),
    ('FSWSC', 'Florida SouthWestern State College', 'Adolescent Psychology', 'PSY 2012'),
    ('PHSC', 'Pasco-Hernando State College', 'Adolescent Psychology', 'PSY 1012 (the older number for general psychology)'),
    ('SJRSC', 'St. Johns River State College', 'Adolescent Psychology', 'PSY 2012 or DEP 2004, grade C or higher'),
]
h = '''<h2>Course Description</h2>
<p><strong>DEP2302 Adolescent Psychology</strong> is a lower-division psychology course on development from the onset of puberty to early
adulthood: physical, cognitive, social, emotional and moral change, and the families, peers, schools, cultures and workplaces in which it
happens. The statewide title is <em>Introduction to the Psychology of Adolescence</em>. <strong>Five Florida public colleges</strong> carry it,
all at <strong>3 credits</strong>: Broward, Florida State College at Jacksonville, Florida SouthWestern, Pasco-Hernando and St. Johns River.</p>
<p>FSCJ's description is typical: <em>"the study of adolescent development in the physical, cognitive and psychosocial areas, as well as the
contexts within which adolescent development takes place. This course will also address some of the problems adolescents face during this
developmental period."</em> St. Johns River adds <em>"suggested applications for parents, teachers, counselors, nurses, and social workers"</em>,
and Broward, which titles it <em>Developmental Psych II: Adolescent &amp; Young Adult</em>, stresses research on characteristic problems and
adjustments.</p>
<h3>Who takes it</h3>
<p>Future middle and high school teachers, counsellors, nurses and social workers, and psychology students. Teacher-education programmes
often accept a development course here; a programme preparing secondary teachers may prefer this one to a child or lifespan course, so read
the receiving programme's list.</p>
''' + lo(
    ['Describe the physical changes of puberty and adolescence and the interaction of heredity and environment in them.',
     'Explain cognitive development in adolescence using Piaget\'s and Vygotsky\'s theories and information processing.',
     'Describe identity, self-concept, self-esteem, gender, sexuality and emotional development during adolescence.',
     'Explain how families, peers, schools, culture and work shape adolescent development.',
     'Describe common adolescent problems (substance use, delinquency, depression and other disorders), with prevention, intervention and '
     'resilience.',
     'Compare the major theories of adolescent development and the research methods used to study it.'],
    ['Trace the history of adolescence as an idea and contrast historical and contemporary views (FSCJ).',
     'Explain moral, religious and spiritual development and values (FSCJ; Kohlberg\'s levels at Pasco-Hernando).',
     'Describe the transition to early adulthood (Broward\'s adolescent and young adult framing).',
     'Apply findings to work as a teacher, counsellor, nurse or social worker (St. Johns River).'],
    ['Adolescence in history and today; developmental processes and issues.',
     'Theories: psychoanalytic, cognitive, behavioural and social cognitive, ecological; research methods.',
     'Puberty, the growth spurt and the developing brain.',
     'Cognitive development and social cognition.',
     'The self, identity, gender, sexuality and emotional development.',
     'Families, peers, schools, culture, and vocational choice.',
     'Problems, disorders, prevention, intervention and resilience.'],
    ['Moral, religious and spiritual development.',
     'Young adulthood (Broward).',
     'Media, technology and adolescents.',
     'Achievement, work and money management.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>A text in current use: John Santrock, <em>Adolescence</em> (McGraw-Hill), named by FSCJ. Buy the edition your instructor names.</li>
<li><a href="''' + L988 + '''">988 Suicide &amp; Crisis Lifeline</a>: call or text 988 for free, confidential support. The course covers
depression, substance use and suicide risk, and anyone, a student in the course or an adolescent they work with, can use it.</li>
</ul>
<h2>Career Pathways</h2>
<p>The course is a foundation for careers working with young people; each needs further study.</p>
<ul>
''' + onet('25-2031.00', 'Secondary School Teachers, Except Special and Career/Technical Education', 'Middle and high school teaching ') \
    + onet('21-1012.00', 'Educational, Guidance, and Career Counselors and Advisors', 'School counselling, after a master\'s degree ') \
    + HSA + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The same subject at universities, at upper-division level: ''' + c('DEP3305') + ''' Psychology of Adolescence (FIU, Florida State) and
''' + c('DEP4305') + ''' Adolescent Psychology (FAU, FGCU, UF, UWF).</li>
<li>Related development courses: ''' + c('DEP2004') + ''' Human Growth and Development (the lifespan course, 30 public carriers) and the
child courses ''' + c('DEP2001') + ''', ''' + c('DEP2002') + ''' and ''' + c('DEP2102') + '''.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + table([(n + ' (' + k + ')', t, '3', p) for k, n, t, p in DEP], head=('Institution', 'Its title', 'Credits', 'Prerequisite and notes')) + '''
<p>All five carry DEP2302 at <strong>3 credits</strong>. FSCJ publishes <strong>45 contact hours</strong>; that matches ''' + CONV + '''</p>
<h3>⚠ Three numbers for one subject, split by level</h3>
<p>Florida's colleges teach adolescent psychology as DEP2302 (lower division); the universities teach it as ''' + c('DEP3305') + ''' (FIU,
Florida State) or ''' + c('DEP4305') + ''' (FAU, FGCU, UF, UWF), both upper division. No institution carries more than one of the three. A
2000-level course cannot supply upper-division hours toward a Florida bachelor's degree, so a student who takes DEP2302 and transfers may
still be asked to take the university course. If a university programme lists DEP 3305 or DEP 4305, ask the department in writing whether
DEP2302 will count before relying on it.</p>
<h3>Prerequisites differ</h3>
<p>Florida SouthWestern and St. Johns River require general psychology (PSY 2012; St. Johns River also accepts DEP 2004, grade C);
Pasco-Hernando lists PSY 1012; Broward and FSCJ ask only for readiness for ENC 1101.</p>
''' + ai('AI tools can summarise developmental theories and draft study questions, but they tend to present adolescence as a set of '
         'stereotypes ("teenagers are moody and reckless") that the research in this course qualifies, and they may cite studies that do '
         'not exist. Check claims against your textbook. If you work with adolescents, do not ask an AI tool to judge a real young person\'s '
         'mental health; refer concerns to a counsellor or 988.')

write('DEP2302', 'DEP2302: Adolescent Psychology', h, 3, 45,
      'Varies: PSY 2012 (Florida SouthWestern); PSY 2012 or DEP 2004 with a C (St. Johns River); PSY 1012 (Pasco-Hernando); readiness for '
      'ENC 1101 (Broward, FSCJ). All five carry it at 3 credits. ⚠ Universities teach the subject as DEP 3305 or DEP 4305 (upper '
      'division); ask the receiving department whether DEP2302 counts before relying on it.',
      dict(summary='Five Florida public colleges carry DEP2302, all at 3 credits; FSCJ publishes 45 contact hours. Universities use DEP3305 '
                   'and DEP4305 for the subject.',
           hours_source='mixed', derived_contact_hours=45, derivation=CONV,
           offerings=[off(k, n.replace('&amp;', '&'), t.replace('&amp;', '&'), 3, 45 if k == 'FSCJ' else None,
                          p.replace('<em>', '').replace('</em>', '')[0].upper() + p.replace('<em>', '').replace('</em>', '')[1:] + '.')
                      for k, n, t, p in DEP]))

# ---------------------------------------------------------------------------------------------------------------- EEX4094
AUT = [
    ('FIU', 'Florida International University', 'Autism: Nature and Needs',
     'none listed; written to the state requirement for nature of autism and a 20-hour field experience'),
    ('IRSC', 'Indian River State College', 'Educating Students with Autism', 'administrative approval; field experience required'),
    ('LSSC', 'Lake-Sumter State College', '(no description in the statewide record)', 'check the college catalogue'),
    ('MDC', 'Miami Dade College', 'Nature and Needs of Students with Autism Spectrum Disorders',
     'record lists a B.S. in ESE plus experience with varying exceptionalities; 6 clinical hours'),
    ('SPC', 'St. Petersburg College', 'Nature and Diagnostic Assessment of Autism', 'only for students in its autism programme'),
]
h = '''<h2>Course Description</h2>
<p><strong>EEX4094 Nature and Needs of Students with Autism Spectrum Disorders</strong> is an upper-division special education course on
autism spectrum disorder (ASD): its characteristics, causes and prevalence, how it is identified and assessed, and the evidence-based
instruction, communication supports, behaviour supports and teamwork with families that help autistic students learn. <strong>Five Florida
public institutions</strong> carry it, all at <strong>3 credits</strong>: FIU, Indian River State, Lake-Sumter State, Miami Dade and St.
Petersburg.</p>
<p>FIU states the course's purpose plainly: it is <em>"designed to meet the following state requirements related to the education of students
with ASD: Nature of autism and Field-based experience with students with autism (20 hours)."</em> Those are the first and last areas of
Florida's <a href="''' + R_AUT + '''">Endorsement in Autism</a> (Rule 6A-4.01796), twelve semester hours added to a certificate in an
exceptional student education area: nature of ASD; assistive technology and augmentative communication; behaviour management and positive
behaviour supports; assessment and diagnosis; and field-based experience.</p>
<h3>Emphasis differs</h3>
<p>FIU, Miami Dade and Indian River teach it as an education course: characteristics, assessment, IEPs, classroom structure and visual
supports, discrete trial instruction, communication and social skills, assistive technology and families. ⚠ St. Petersburg's version,
<em>Nature and Diagnostic Assessment of Autism</em>, adds the history of ASD and the assessment and diagnosis of autism, which other colleges
teach separately in ''' + c('EEX4232') + ''' (Indian River, Miami Dade).</p>
''' + lo(
    ['Describe the characteristics of autism spectrum disorder, including social communication and restricted or repetitive behaviour, and '
     'how they vary between individuals.',
     'Summarise current knowledge of the causes and prevalence of ASD, including myths the research does not support.',
     'Explain how ASD is identified and evaluated for exceptional student education in Florida, and the role of the IEP team.',
     'Select evidence-based strategies for communication, social skills, behaviour and academic learning, including structured teaching and '
     'visual supports.',
     'Plan positive behaviour supports based on the function of a behaviour.',
     'Describe ways to collaborate with families, general education teachers and other professionals across settings.'],
    ['Complete supervised field hours with autistic students (FIU: 20 hours; Miami Dade: 6 clinical hours; Indian River).',
     'Identify the principles and components of discrete trial instruction (FIU).',
     'Evaluate assistive technology and augmentative and alternative communication devices (Miami Dade).',
     'Compare assessment instruments used in diagnosis, with their strengths and limits (Indian River, St. Petersburg).',
     'Plan for transition to adult life, employment and community services (Miami Dade).'],
    ['Autism spectrum disorder: definition, characteristics, history.',
     'Causes, prevalence and myths.',
     'Identification, evaluation and eligibility; the IEP.',
     'Communication and social development.',
     'Behaviour: function, positive behaviour supports and classroom management.',
     'Evidence-based instruction: structured teaching, visual supports, environmental arrangements.',
     'Working with families and professionals.'],
    ['Discrete trial instruction and applied behaviour analysis.',
     'Assistive technology and augmentative and alternative communication.',
     'Diagnostic assessment instruments.',
     'Universal design and inclusion in general education settings.',
     'Transition and lifespan supports.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Texts named in college records (older editions are listed; buy what your instructor names): Scheuermann, <em>Autism: Teaching Makes a
Difference</em> (Indian River); Buron and Wolfberg (eds.), <em>Learners on the Autism Spectrum: Preparing Highly Qualified Educators</em> (St.
Petersburg).</li>
<li><a href="''' + R_ELIG + '''">Rule 6A-6.03023</a>: Florida's definition of autism spectrum disorder for exceptional student education, and
what an eligibility evaluation must include.</li>
<li><a href="''' + R_AUT + '''">Rule 6A-4.01796</a>: the Endorsement in Autism.</li>
<li><a href="''' + UDL + '''">CAST Universal Design for Learning Guidelines</a>.</li>
<li><a href="''' + FND + '''">Family Network on Disabilities</a>: a Florida family organisation with special education resources and social
stories, in English, Spanish, Russian and Haitian Creole.</li>
</ul>
<h2>Career Pathways</h2>
''' + CERT + '''<ul>
''' + SPED_E + SPED_S + AIDE + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Related Florida courses: ''' + c('EEX4232') + ''' Assessment and Diagnosis of Autism Spectrum Disorders (Indian River, Miami Dade);
''' + c('EEX3094') + ''' Nature and Needs of the Autism Spectrum Disorder Student (Broward); the graduate version EEX 5095 (FIU, Florida
State).</li>
<li>Introductory courses that usually come first: ''' + c('EEX2010') + ''' Introduction to Exceptional Learners and
''' + c('EEX2000') + '''.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + table([(n + ' (' + k + ')', t, '3', p) for k, n, t, p in AUT], head=('Institution', 'Its title', 'Credits', 'Prerequisite and notes')) + '''
<p>All five carry EEX4094 at <strong>3 credits</strong>. No carrier publishes a term total of contact hours, so the guide's 45 are derived
from ''' + CONV + ''' Field hours are on top of class time where a carrier requires them.</p>
<h3>The endorsement and the Severe or Profound route</h3>
<p>Besides the Endorsement in Autism, Florida's <a href="''' + R_SPD + '''">Severe or Profound Disabilities endorsement</a> (Rule
6A-4.01793) can be completed with six semester hours on autism: a course on the nature of the disorder and intervention strategies, and three
semester hours of supervised field experience. Check which endorsement your programme is preparing you for, and keep your syllabus and field
log for the certification office.</p>
<h3>Restricted enrolment</h3>
<p>⚠ Several carriers limit the course: St. Petersburg to its autism programme, Indian River by administrative approval, and Miami Dade's
record to students with a B.S. in exceptional student education and experience. Ask the department before planning on it.</p>
<h3>Field experience</h3>
<p>''' + SCREEN + ''' Keep what you learn about students confidential (FERPA), follow the <a href="''' + PPC + '''">Principles of Professional
Conduct</a>, and know that ''' + REPORT + '''</p>
<h3>Language</h3>
<p>Older texts and records speak of "pervasive developmental disorders" and separate diagnoses such as Asperger\'s disorder; current usage is
a single autism spectrum disorder, and many autistic people prefer identity-first language ("autistic student"). Use the terms your
instructor and the families you work with prefer.</p>
''' + ai('AI tools can explain terms and suggest visual schedules or social narratives, but asked about "a student with autism" they tend to '
         'give a generic list of traits and strategies, the category-based answer this course teaches you to replace with individual '
         'assessment of one student. They also repeat claims about causes and treatments that the research does not support. Check every '
         'suggestion against evidence-based practice and the student\'s IEP.')

write('EEX4094', 'EEX4094: Nature and Needs of Students with Autism Spectrum Disorders', h, 3, 45,
      'Varies: none listed (FIU); administrative approval (Indian River); St. Petersburg admits only students in its autism programme; Miami '
      'Dade\'s record lists a B.S. in exceptional student education and experience. Usually follows an introduction to exceptional '
      'learners. All five carry it at 3 credits. Field hours are required at FIU (20), Miami Dade (6) and Indian River: ⚠ start the '
      'district background screening in week one.',
      dict(summary='Five Florida public institutions carry EEX4094, all at 3 credits; it covers the nature-of-autism and field-experience '
                   'areas of Florida\'s Endorsement in Autism (Rule 6A-4.01796).',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off(k, n, t if not t.startswith('(') else None, 3, None, p[0].upper() + p[1:] + '.') for k, n, t, p in AUT]))

# ---------------------------------------------------------------------------------------------------------------- EEX3294
DIF = [
    ('CC', 'Chipola College', 'Differentiated Instruction for the Inclusive Classroom',
     'not stated in the record; field placement in an inclusion classroom'),
    ('FGC', 'Florida Gateway College', 'Differentiated Instruction', 'not stated in the record; ESOL infused'),
    ('PSC', 'Polk State College', 'Differentiated Instruction for the Inclusive Classroom',
     'admission to the B.S. in Elementary Education; field placement in a grade 4-6 classroom; ESOL standards'),
]
h = '''<h2>Course Description</h2>
<p><strong>EEX3294 Differentiated Instruction for the Inclusive Classroom</strong> prepares future teachers to plan and teach so that every
student in a mixed classroom, including students with disabilities, gifted students and English language learners, can reach the same
standards. It is an upper-division course in the bachelor's degrees in education that some Florida colleges award. <strong>Three Florida
public colleges</strong> carry it, all at <strong>3 credits</strong>: Chipola, Florida Gateway and Polk State.</p>
<p>Polk State's description: <em>"an overview of the inclusive classroom. Emphasis is on the use of instructional methods that meet the
academic needs of all learners, including research-based models of differentiation and strategies appropriate for inclusive learning
environments. The focus is on lesson plan creation, state standard integration, instructional delivery, and learning assessments for use
with diverse populations."</em> Students also explore specific disabilities, the responsibilities of inclusion teachers, and modifying
curricula and accommodating individual needs. Florida Gateway's version, <em>Differentiated Instruction</em>, centres on tiered instruction
and scaffolding, with response to intervention (RTI) and multi-tiered systems of support (MTSS), and is ESOL infused.</p>
<p>Because only three colleges carry it, the guide hedges: the shared core is differentiation, accommodations and inclusion; the extras
differ by college.</p>
''' + lo(
    ['Define differentiated instruction and plan lessons that vary content, process and product to meet individual needs within state '
     'standards.',
     'Describe the characteristics of students with high- and low-incidence disabilities, gifted students and students at risk.',
     'Select accommodations and modifications and explain the difference between them.',
     'Use assessment, including multiple ways for students to show learning, to plan and adjust instruction.',
     'Describe collaboration among general and special education teachers, paraprofessionals and families.',
     'Explain the legal basis for inclusion and the models of service delivery for students with disabilities.'],
    ['Explain the purposes and procedures of RTI and MTSS (Florida Gateway).',
     'Apply Florida\'s ESOL performance standards to plan for English language learners (Polk State; Florida Gateway is ESOL infused).',
     'Design learning centres, cooperative learning groups and activities for multiple intelligences (Chipola).',
     'Use positive behaviour supports in an inclusive classroom (Chipola, Polk State).',
     'Complete a field placement in an inclusion classroom (Chipola; Polk State in grades 4 to 6).'],
    ['Inclusion: foundations, rights and service delivery models.',
     'Characteristics of diverse learners and students with exceptionalities.',
     'Differentiating content, process, product and assessment.',
     'Accommodations and modifications.',
     'Lesson planning with Florida standards.',
     'Classroom management in an inclusive classroom.',
     'Working with families and colleagues.'],
    ['Tiered instruction, scaffolding, RTI and MTSS.',
     'ESOL standards and English language learners.',
     'Gifted and talented students and higher-level thinking.',
     'Learning styles and multiple intelligences, and the debate over them.',
     'Cooperative learning and learning centres.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>A text named in Chipola's record: Smith, Polloway, Patton and Dowdy, <em>Teaching Students with Special Needs in Inclusive Settings</em>
(Pearson). Polk State lists texts in its syllabus. Buy the edition your instructor names.</li>
<li><a href="''' + UDL + '''">CAST Universal Design for Learning Guidelines</a>: planning lessons for variability from the start, which
complements differentiation.</li>
''' + '<li><a href="' + FEAP + '''">Rule 6A-5.065: the Florida Educator Accomplished Practices</a>, the standards Florida teacher-preparation
courses are written against.</li>
<li><a href="''' + S100357 + '''">Section 1003.57, Florida Statutes</a>: exceptional student instruction, including the terms for a student's
instructional setting (a "regular class" is one where the student spends 80 percent or more of the week with non-disabled peers).</li>
</ul>
<h2>Career Pathways</h2>
''' + CERT + '''<ul>
''' + onet('25-2021.00', 'Elementary School Teachers, Except Special Education', 'Elementary teaching ') + SPED_E + AIDE + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The same subject under other numbers: ''' + c('EEX4294') + ''' Differentiated Instruction (Miami Dade, St. Petersburg, UF);
''' + c('EEX4486') + ''' (Broward, Florida State); ''' + c('EEX3084') + ''' (Valencia). Check which number your programme names.</li>
<li>Courses that usually come first: ''' + c('EEX2010') + ''' Introduction to Exceptional Learners and ''' + c('EDF2085') + '''
Teaching Diverse Populations.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and prerequisites by institution</h3>
''' + table([(n + ' (' + k + ')', t, '3', p) for k, n, t, p in DIF], head=('Institution', 'Its title', 'Credits', 'Prerequisite and notes')) + '''
<p>All three carry EEX3294 at <strong>3 credits</strong>. None publishes a term total of contact hours, so the guide's 45 are derived from
''' + CONV + ''' Field hours are on top of class time.</p>
<h3>Position in the programme</h3>
<p>All three carriers are state colleges that award a bachelor's degree in education, and the course sits in that programme; Polk State
requires admission to its B.S. in Elementary Education. ⚠ Differentiation is taught under at least four numbers in Florida (EEX3294,
EEX4294, EEX4486, EEX3084), so a transfer student should send the syllabus and ask whether the receiving programme will accept it as its
own course.</p>
<h3>Field experience</h3>
<p>''' + SCREEN + ''' Keep student information confidential (FERPA) and know that ''' + REPORT + '''</p>
<h3>A note on learning styles</h3>
<p>Some older course materials teach matching instruction to "learning styles". Research has not supported that matching improves learning;
differentiating by readiness, interest and the student's actual needs, with good assessment, is the evidence-based core of the course.</p>
''' + ai('AI tools can quickly draft tiered versions of a reading passage, alternative assignments and lesson-plan scaffolds, which is '
         'exactly the work this course teaches. Check what they produce: generated texts often miss the reading level asked for, drift from '
         'the Florida standard, or water down content instead of scaffolding it, and accommodations must come from the student\'s IEP or 504 '
         'plan, not from a tool.')

write('EEX3294', 'EEX3294: Differentiated Instruction for the Inclusive Classroom', h, 3, 45,
      'Polk State requires admission to its B.S. in Elementary Education; Chipola and Florida Gateway state no prerequisite in the statewide '
      'record, but the course sits in their education bachelor\'s programmes. All three carry it at 3 credits. Field placement at Chipola '
      'and Polk State (grades 4-6): ⚠ start the district background screening in week one.',
      dict(summary='Three Florida public colleges carry EEX3294, all at 3 credits, inside their bachelor\'s programmes in education.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off(k, n, t, 3, None, p[0].upper() + p[1:] + '.') for k, n, t, p in DIF]))

# ---------------------------------------------------------------------------------------------------------------- EEX3754
h = '''<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Two courses under one number.</strong> Only two Florida public universities carry EEX3754, and they
teach different things at different credits: UNF's <em>Impact of Disabilities on Families, Schools, and Communities</em> (3 credits) and
FAU's <em>Building Family, Community and School Partnerships</em> (2 credits, early care and education majors only). This guide covers
both; check which one your institution teaches.</div>
<p><strong>EEX3754</strong> sits in the special education prefix, and the statewide title, <em>Family Focused Involvement in Early
Childhood</em>, names family partnerships. Both carriers study the family, but from different ends.</p>
<h3>UNF: Impact of Disabilities on Families, Schools, and Communities (3 credits)</h3>
<p>One of three electives in UNF's <strong>Disability Services minor</strong>, taken after UNF's introduction to disabilities course. UNF's
record: students <em>"will identify and investigate the positive and challenging impacts that a disability has on individuals with
disabilities, their families and friends, their educational pursuits, and their inclusion in communities. Students will complete interviews
with individuals and their stakeholders to uncover strengths, obstacles, hopes for the future"</em>. Learners produce a plan to remove a
barrier for one person and a database of resources. The text named is Marini and Stebnicki, <em>The Psychological and Social Impact of
Illness and Disability</em> (Springer). It reaches beyond school age to adults and communities.</p>
<h3>FAU: Building Family, Community and School Partnerships (2 credits)</h3>
<p>A course in FAU's early care and education bachelor's programme (B.E.C.E. majors only), which <em>"focuses on the skills necessary to
create positive working relationships with families. Different approaches, methods and materials using research-based developmentally
appropriate practices are covered."</em> Its outcomes cover health and safety in early learning settings, family and community involvement
among diverse families, family systems theory, the rights of children and families related to disabilities, and sensitivity to diverse
families.</p>
''' + lo(
    ['Describe how a disability can affect a person, their family and their access to school and community life, including strengths as well '
     'as challenges.',
     'Explain family systems and how family circumstances shape a child\'s development and learning.',
     'Identify the rights and responsibilities of children, families and schools where a disability is involved.',
     'Select strategies for building respectful partnerships with diverse families.'],
    ['Interview a person with a disability and their family or supporters, and report what they say about strengths, obstacles and hopes '
     '(UNF).',
     'Develop a plan to remove a barrier to inclusion for one person (UNF).',
     'Build a database of resources for people with disabilities and their families (UNF).',
     'Plan family and community involvement in an early learning programme, with health and safety practices (FAU).'],
    ['Family systems and family diversity.',
     'The impact of disability across the life course.',
     'Rights of children and families; schools\' responsibilities.',
     'Partnerships with families: communication and involvement.',
     'Community resources and inclusion.'],
    ['Psychological and social adjustment to illness and disability (UNF).',
     'Barriers in higher education, employment and community organisations (UNF).',
     'Developmentally appropriate practice and early learning settings (FAU).',
     'Health and safety of young children (FAU).']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>Texts named in the records (older editions; buy what your instructor names): Marini and Stebnicki, <em>The Psychological and Social
Impact of Illness and Disability</em> (UNF); Berger, <em>Parents as Partners in Education</em> (FAU).</li>
<li><a href="''' + FND + '''">Family Network on Disabilities</a>: a Florida family organisation with special education and health-care
resources in English, Spanish, Russian and Haitian Creole.</li>
<li><a href="''' + ADA + '''">ADA.gov</a>: the U.S. Department of Justice's site on the Americans with Disabilities Act.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + HSA + onet('25-2011.00', 'Preschool Teachers, Except Special Education', 'Early care and education (FAU\'s version) ') + SPED_E + '''</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Family courses under other numbers: ''' + c('EEX3751') + ''' Enhancing Family Involvement in Education (USF); ''' + c('EEX2758') + '''
(Seminole State); ''' + c('EEX3401') + ''' Special Needs of Children and Families (State College of Florida).</li>
<li>UNF's companion elective in the same minor: ''' + c('EEX4024') + ''' Disability Laws and Policies.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits by institution</h3>
''' + table([('University of North Florida (UNF)', 'Impact of Disabilities on Families, Schools, and Communities', '3',
              'UNF\'s introduction to disabilities course; Disability Services minor elective'),
             ('Florida Atlantic University (FAU)', 'Building Family, Community and School Partnerships', '⚠ 2',
              'B.E.C.E. majors only; 2 contact hours a week listed')],
            head=('Institution', 'Its title', 'Credits', 'Prerequisite and notes')) + '''
<p>⚠ The credits differ: UNF <strong>3</strong>, FAU <strong>2</strong>. This guide lists 3 credits and 45 contact hours for the UNF
course (45 derived from ''' + CONV + '''); FAU's 2 contact hours a week come to about 30 in a 15-week term.</p>
<h3>Transfer</h3>
<p>⚠ The two courses share a number but not a subject or a credit value, and a credit evaluator matching on the number alone cannot tell
them apart. Keep your syllabus. Neither is likely to be needed for transfer: each sits in its own university's programme.</p>
''' + ai('AI tools can help organise interview notes or a resource list, but they cannot tell you what a family\'s life with disability is '
         'like; the point of UNF\'s interviews is to hear it from the people themselves. Never put an interviewee\'s identifying details or '
         'health information into an AI tool, and check every resource it suggests: generated lists often include agencies, phone numbers '
         'and links that do not exist.')

write('EEX3754', 'EEX3754: Impact of Disabilities on Families, Schools, and Communities', h, 3, 45,
      'Two courses share the number. UNF (3 credits): Impact of Disabilities on Families, Schools, and Communities, an elective in the '
      'Disability Services minor, after UNF\'s introduction to disabilities course. FAU (2 credits): Building Family, Community and School '
      'Partnerships, early care and education (B.E.C.E.) majors only.',
      dict(summary='Two Florida public universities carry EEX3754 for different courses: UNF at 3 credits (disability and families) and FAU at '
                   '2 credits (family partnerships in early care and education).',
           hours_source='derived', derived_contact_hours=45, derivation=CONV + ' FAU lists 2 contact hours a week.',
           offerings=[off('UNF', 'University of North Florida', 'Impact of Disabilities on Families, Schools, and Communities', 3, None,
                          'Disability Services minor elective; prerequisite UNF\'s introduction to disabilities course.'),
                      off('FAU', 'Florida Atlantic University', 'Building Family, Community and School Partnerships', 2, None,
                          'B.E.C.E. majors only; 2 contact hours a week listed.')]))

# ---------------------------------------------------------------------------------------------------------------- EEX4024
h = '''<h2>Course Description</h2>
<p><strong>EEX4024 Disability Laws and Policies</strong> is an upper-division course on the laws, regulations and court decisions that
govern the education and rights of people with disabilities. <strong>Two Florida public institutions</strong> carry it, both at
<strong>3 credits</strong>, and they aim it at different audiences, so the guide hedges and names each.</p>
<h3>Miami Dade College: Legal Issues of Working with Students with Exceptionalities</h3>
<p>A course for future special education teachers, matching the statewide title. Miami Dade's record: <em>"The student will learn about the
history, governing legislation, and current status of special education in the US. Through case analyses and simulations, the student will
correlate and evaluate P-12 classroom and administrative practices and issues with current legislation and mandates."</em> Its competencies
trace the history of special education and its case law, Florida statutes on evaluation, identification and placement, the IEP and its
team, MTSS, functional behaviour assessment and behaviour plans, accommodations and modifications, grading, diploma options and transition,
over-representation of some groups in disability categories, teachers' legal duties, and self-advocacy.</p>
<h3>UNF: Disability Laws and Policies</h3>
<p>One of three electives in UNF's <strong>Disability Services minor</strong>, after UNF's introduction to disabilities course, and wider
than school: <em>"laws and policies that directly and indirectly impact persons with disabilities. Students will investigate case studies and
analyze them to uncover the implications for individuals with disabilities, caretakers, families, school personnel, higher education
personnel, and agency personnel."</em> Learners design and present a programme that teaches people with disabilities about their rights and
responsibilities. The text named is Weber, <em>Understanding Disability Law</em> (LexisNexis).</p>
''' + lo(
    ['Identify the major federal disability and civil rights laws (the Individuals with Disabilities Education Act, Section 504 of the '
     'Rehabilitation Act and the Americans with Disabilities Act) and what each requires.',
     'Explain how case law shaped the right to a free appropriate public education in the least restrictive environment.',
     'Describe the rights of students with disabilities and their families, including evaluation, the IEP and procedural safeguards.',
     'Analyse a case study to identify the legal obligations of schools, colleges or agencies.',
     'Explain self-advocacy and self-determination for people with disabilities.'],
    ['Apply Florida statutes and rules on evaluation, eligibility and placement, MTSS, diploma options and transition (Miami Dade).',
     'Describe the roles of IEP and behaviour-plan team members and the legal limits on discipline (Miami Dade).',
     'Distinguish malfeasance, misfeasance and nonfeasance by teachers and administrators (Miami Dade).',
     'Explain rights in higher education, employment and public services under Section 504 and the ADA (UNF).',
     'Design a programme that teaches people with disabilities their rights (UNF).'],
    ['History of special education and disability rights.',
     'IDEA: FAPE, least restrictive environment, evaluation, the IEP, procedural safeguards.',
     'Section 504 and the ADA.',
     'Landmark court decisions.',
     'Families\' rights and the school team.',
     'Self-advocacy and self-determination.'],
    ['Florida exceptional student education statutes and rules.',
     'Discipline, functional behaviour assessment and behaviour intervention plans.',
     'Over-representation of groups in disability categories.',
     'Accommodations in college, the workplace and public services.',
     'Grading, diploma options and transition planning.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>A text named in UNF's record: Mark C. Weber, <em>Understanding Disability Law</em> (LexisNexis). Buy the edition your instructor
names.</li>
<li><a href="''' + ADA + '''">ADA.gov</a>: the U.S. Department of Justice's site on the Americans with Disabilities Act.</li>
<li><a href="''' + S100357 + '''">Section 1003.57, Florida Statutes</a>: exceptional student instruction in Florida.</li>
<li><a href="''' + R_ELIG + '''">Rule 6A-6.03023</a>, one of Florida's exceptional student education eligibility rules (autism spectrum
disorder), as an example of how state rules define eligibility and evaluation.</li>
<li><a href="''' + PPC + '''">Rule 6A-10.081</a>: Principles of Professional Conduct for the Education Profession in Florida.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
''' + SPED_E + SPED_S + HSA + '''</ul>
<p>Teaching requires Florida certification; this course is one part of the preparation.</p>
<h2>Where to Learn More</h2>
<ul>
<li>The same subject under other numbers: ''' + c('EEX4520') + ''' Disabilities: Legal Aspects and Policies (UF); ''' + c('EEX3520') + '''
Legal and Ethical Considerations in Exceptional Student Education (Lake-Sumter).</li>
<li>UNF's companion elective in the same minor: ''' + c('EEX3754') + ''' Impact of Disabilities on Families, Schools, and Communities.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits by institution</h3>
''' + table([('Miami Dade College (MDC)', 'Legal Issues of Working with Students with Exceptionalities', '3',
              'for future special education teachers; P-12 school law'),
             ('University of North Florida (UNF)', 'Disability Laws and Policies', '3',
              'UNF\'s introduction to disabilities course; Disability Services minor elective; school, college and agency law')],
            head=('Institution', 'Its title', 'Credits', 'Prerequisite and notes')) + '''
<p>Both carry EEX4024 at <strong>3 credits</strong>. Neither publishes a term total of contact hours, so the guide's 45 are derived from
''' + CONV + '''</p>
<h3>Which version?</h3>
<p>A test: if the syllabus centres on IEPs, Florida eligibility rules and classroom practice, it is the teacher-preparation version (Miami
Dade); if it spans college, employment and agency settings with case studies of adults, it is the disability services version (UNF).</p>
<h3>Not legal advice</h3>
<p>The course teaches what the law says and how it has been applied; it does not prepare anyone to give legal advice. Laws, rules and their
numbering change: check the current version of any statute or rule before relying on it.</p>
''' + ai('AI tools can summarise a statute or a court decision, but they misstate holdings, invent cases and mix up federal and Florida '
         'requirements, and their training may predate recent amendments. Read the source itself (the statute, the rule or the decision) '
         'before citing it.')

write('EEX4024', 'EEX4024: Disability Laws and Policies', h, 3, 45,
      'UNF: its introduction to disabilities course (an elective in the Disability Services minor). Miami Dade: none stated in the statewide '
      'record; written for future special education teachers. Both carry it at 3 credits.',
      dict(summary='Two Florida public institutions carry EEX4024 at 3 credits: Miami Dade for future special education teachers (P-12 law) '
                   'and UNF for its Disability Services minor (school, college and agency law).',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('MDC', 'Miami Dade College', 'Legal Issues of Working with Students with Exceptionalities', 3, None,
                          'For future special education teachers; P-12 school law.'),
                      off('UNF', 'University of North Florida', 'Disability Laws and Policies', 3, None,
                          'Disability Services minor elective; prerequisite UNF\'s introduction to disabilities course.')]))
