# -*- coding: utf-8 -*-
"""Batch 305: draft for APK3004.
    python scratchpad/b305/g.py   (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import lo, off, table, write  # noqa: E402

CONV = "Florida's convention of 15 contact hours per credit for a lecture course."
FIU = 'https://catalog.fiu.edu/courses/0266151'
UWF = 'https://catalog.uwf.edu/search/?P=APK%202000'
TAMU = 'https://catalog.tamu.edu/search/?P=KINE%20213'
PAG = 'https://odphp.health.gov/our-work/nutrition-physical-activity/physical-activity-guidelines/current-guidelines'
HP = 'https://odphp.health.gov/healthypeople'
OSAP = 'https://openstax.org/books/anatomy-and-physiology-2e/pages/1-introduction'
NATA = 'https://www.nata.org/about/athletic-training'
FLAT = 'https://floridasathletictraining.gov/'

html = '''<h2>Course Description</h2>
<div class="alert alert-info"><strong>One public carrier.</strong> Only <em>Florida International University</em> offers APK3004 among
Florida's public colleges and universities. FIU publishes a description, learning outcomes and a textbook for it, and this guide is built
from those. Other universities teach the same kind of course under other numbers (see <em>Where to Learn More</em>).</div>
<p><strong>APK3004 Introduction to Kinesiology</strong> is FIU's <strong>first course in the discipline of kinesiology</strong>, the study of
human movement and physical activity. FIU's catalogue describes it as <em>"an introduction to the discipline of kinesiology"</em> that
<em>"provides an overview of exercise physiology, sport and exercise psychology, biomechanics, motor behavior, and other related topics."</em>
It is a 3-credit lecture course, typically offered in fall, spring and summer, filed under Teaching &amp; Learning in FIU's College of Arts,
Sciences &amp; Education. FIU's catalogue lists no prerequisite.</p>
''' + table([('FIU', 'Introduction to Kinesiology', '3', 'not published; one lecture component, no laboratory')]) + '''
<p>It is a <strong>survey and orientation course</strong>: it shows the student what the field contains (physical education, exercise
science and sport studies, and the subdisciplines inside them), what fitness and physical activity mean for health, and what careers the
field leads to. The detailed science comes later, in courses such as exercise physiology, biomechanics and motor development.</p>
<h3>Two meanings of "Kinesiology" as a course title</h3>
<p>The statewide (SCNS) title for APK3004 is just <em>Kinesiology</em>. As a single course title, <em>Kinesiology</em> has traditionally meant
<strong>structural kinesiology</strong>: the muscles, bones and joints and how they produce movement, usually with an anatomy prerequisite.
Some private Florida colleges use APK3004 for that course. FIU's course is something else: an <strong>introduction to the whole
discipline</strong>, with no prerequisite. In Florida's public universities the structural course is taught under other numbers, such as
<a href="/courses/PET3310">PET3310</a> Kinesiology at UNF (prerequisite anatomy and physiology). A quick test: if the syllabus spends most of
the term on muscle origins and insertions, joint actions and movement analysis, it is structural kinesiology; if it surveys the subdisciplines,
fitness, health policy and careers, it is the introduction FIU teaches.</p>
''' + lo(
    ['Describe the fields of physical education, exercise science and sport studies, and how professionals in each improve the quality of life of the people they serve (FIU outcome 1).',
     'Name the five components of health-related physical fitness (cardiorespiratory endurance, muscular strength, muscular endurance, flexibility and body composition) and explain why each matters (FIU outcome 2).',
     'Explain the role of federal initiatives, the Physical Activity Guidelines for Americans and the Healthy People objectives, in helping people live healthier lives (FIU outcome 3).',
     'Describe cognitive, affective and psychomotor development and how physical educators, exercise scientists and sport professionals contribute to each (FIU outcome 4).',
     'Explain what makes kinesiology an academic discipline, and how the exercise and sport sciences draw on the knowledge, research methods and scientific foundations of older fields (FIU outcomes 5 and 6).',
     'Describe the characteristics of a profession and apply them to careers in physical education, exercise science and sport (FIU outcome 7).'],
    ['Explain, at an introductory level, what each subdiscipline studies: exercise physiology, biomechanics, motor behaviour (learning, control and development), sport and exercise psychology, and sport sociology, history and philosophy (commonly covered; FIU\'s description names the first four).',
     'Read a short research article in the field and say what question it asked and how (commonly covered in introductory kinesiology courses).',
     'Plan a route through a degree toward a chosen career, including the certifications and graduate programmes it needs (commonly covered).'],
    ['Kinesiology as a discipline: its definition, history and structure; physical education, exercise science and sport studies.',
     'Health-related physical fitness and its five components; physical activity and health.',
     'Federal physical activity guidance: the Physical Activity Guidelines for Americans and the Healthy People objectives.',
     'Cognitive, affective and psychomotor domains of development.',
     'The subdisciplines named in FIU\'s description: exercise physiology, sport and exercise psychology, biomechanics, motor behaviour.',
     'Characteristics of a profession; careers in teaching, fitness, sport and health.'],
    ['Sport sociology, history and philosophy.',
     'Adapted physical activity and physical activity across the lifespan.',
     'Sport management and the business of sport and fitness.',
     'Professional certifications and organisations in fitness, strength and conditioning, athletic training and physical education.',
     'Research methods and evidence in kinesiology.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>FIU's statewide course record names Lumpkin, <em>Introduction to Physical Education, Exercise Science, and Sport Studies</em> (McGraw
Hill; the 2014 or 2017 edition). Buy the edition your instructor names.</li>
<li>⚠ FIU's outcomes name the 2008 Physical Activity Guidelines and Healthy People 2020. Both have since been replaced: read the
<a href="''' + PAG + '''">Physical Activity Guidelines for Americans, 2nd edition</a> (2018) and <a href="''' + HP + '''">Healthy
People 2030</a> (U.S. Department of Health and Human Services).</li>
<li>For the anatomy that later courses assume: OpenStax <a href="''' + OSAP + '''"><em>Anatomy and Physiology 2e</em></a> (free).</li>
</ul>
<h2>Career Pathways</h2>
<p>An introductory course does not prepare anyone for a job by itself; it is where a kinesiology student chooses a direction. The common
directions, several of which need a graduate degree or a licence:</p>
<ul>
<li>Fitness and personal training (O*NET <a href="https://www.onetonline.org/link/summary/39-9031.00">39-9031.00 Exercise Trainers and Group
Fitness Instructors</a>): usually a professional certification rather than a degree.</li>
<li>Exercise physiology and cardiac or pulmonary rehabilitation (O*NET <a href="https://www.onetonline.org/link/summary/29-1128.00">29-1128.00
Exercise Physiologists</a>).</li>
<li>Coaching (O*NET <a href="https://www.onetonline.org/link/summary/27-2022.00">27-2022.00 Coaches and Scouts</a>) and physical education
teaching (which needs Florida educator certification).</li>
<li>Athletic training (O*NET <a href="https://www.onetonline.org/link/summary/29-9091.00">29-9091.00 Athletic Trainers</a>): athletic trainers
<a href="''' + NATA + '''">must graduate from an accredited master's programme</a> (NATA), and Florida licenses them through the
<a href="''' + FLAT + '''">Florida Board of Athletic Training</a>.</li>
<li>Physical therapy (O*NET <a href="https://www.onetonline.org/link/summary/29-1123.00">29-1123.00 Physical Therapists</a>): a kinesiology
or exercise science degree is a common route into a Doctor of Physical Therapy programme.</li>
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>FIU's own page: <a href="''' + FIU + '''">FIU catalogue entry for APK3004</a>.</li>
<li>The same kind of course in Florida under other numbers: <a href="/courses/APK2000">APK2000</a> Introduction to Exercise Science at UWF,
whose <a href="''' + UWF + '''">catalogue description</a> is almost word for word FIU's, with sport nutrition and career paths added (3
credits); <a href="/courses/PET3102">PET3102</a> Introduction to Health and Exercise Science (FAU, FSU);
<a href="/courses/PET2000">PET2000</a> and <a href="/courses/PET2000C">PET2000C</a> Introduction to Physical Education; and
<a href="/courses/PET1303">PET1303</a> Foundations of Exercise Science. For the structural meaning of "Kinesiology", see
<a href="/courses/PET3310">PET3310</a> (UNF).</li>
<li>FIU's next courses in the subjects the introduction surveys: <a href="/courses/APK3110">APK3110</a> Exercise Physiology I,
<a href="/courses/APK4200">APK4200</a> Motor Development, <a href="/courses/APK4400">APK4400</a> Sport Psychology and
<a href="/courses/APK4050">APK4050</a> Research and Evaluation in Kinesiology.</li>
<li>A similar course outside Florida (a similar course, not an equivalent for transfer): Texas A&amp;M University
<a href="''' + TAMU + '''">KINE 213 Foundations of Kinesiology</a> (3 credits; history, principles, objectives and current concepts of
kinesiology).</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and hours</h3>
<p>FIU carries APK3004 at <strong>3 credits</strong>, one lecture component and no laboratory. FIU publishes no contact-hour figure; the guide's
45 is derived from ''' + CONV + '''</p>
<h3>Position and prerequisites</h3>
<p>FIU lists no prerequisite and no corequisite. As a 3000-level course it counts as upper-division credit, but it is pitched as a first
course in the major, and later kinesiology courses build on it. Students heading into the science side of the field will also need anatomy and
physiology (<a href="/courses/BSC2085">BSC2085</a>/<a href="/courses/BSC2086">BSC2086</a> or their lecture-and-laboratory forms), chemistry
and, often, physics and statistics.</p>
<h3>Transfer</h3>
<p>Because FIU is the only public carrier, a student transferring in from another Florida college will usually have taken the introduction
under a different number (APK2000, PET3102, PET2000 or similar), and a student leaving FIU carries a number other universities do not use for
this course. Carry the syllabus and ask the receiving department whether the course substitutes. ⚠ A receiving programme that uses
<em>Kinesiology</em> to mean the structural course (anatomy and movement analysis) should not accept FIU's survey for it, and the transcript
title alone will not show the difference.</p>
<h2>AI Integration (Optional)</h2>
<p>AI assistants are useful for exploring a new field: they can explain a term, compare careers and summarise what a subdiscipline studies.
Two cautions fit this course in particular. First, models trained mostly on older text often repeat superseded guidance (the 2008 activity
guidelines, Healthy People 2020) as if it were current, which is the same error the course's own outcomes are exposed to; check every figure
against the current federal page. Second, career requirements such as degrees, certifications and Florida licences change, and a model will
state them confidently whether or not they are current; confirm them with the certifying body or the Florida board. Follow your instructor's
policy on AI-assisted work.</p>'''

write('APK3004', 'APK3004: Introduction to Kinesiology', html, 3, 45,
      'None listed at FIU, the only Florida public institution that offers APK3004; it is a first course in the kinesiology major. Note the '
      'statewide title is just "Kinesiology", which elsewhere can mean structural kinesiology (muscles, joints and movement analysis, usually '
      'after anatomy and physiology). FIU\'s course is a survey of the discipline instead, so a programme that requires structural kinesiology '
      'may not accept it. Students transferring in may have taken the same introduction as APK2000 (UWF), PET3102 (FAU, FSU) or PET2000.',
      dict(summary='Only FIU offers APK3004 among Florida public institutions, at 3 credits (one lecture component, no lab). FIU publishes no '
                   'contact hours.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('FIU', 'Florida International University', 'Introduction to Kinesiology', 3, None,
                          'Teaching & Learning, College of Arts, Sciences & Education. No prerequisite listed. Typically offered fall, spring '
                          'and summer. Text: Lumpkin, Introduction to Physical Education, Exercise Science, and Sport Studies.')]))
