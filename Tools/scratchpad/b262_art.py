# -*- coding: utf-8 -*-
"""Batch 262: ART1704C Figurative Sculpture (Santa Fe) and ART6932C Special Topics (FAU, UF).

    python scratchpad/b262_art.py      (run from Tools/)

Sources read 2026-12-01 (research pass):
  SCNS flat file (crslist.txt): ART1704C SFC only, 3.0 cr, statewide FIGURE SCULPTURE I, effective 2018-01-02;
    SFC also ART1701C Sculpture (with SPC); ART2701C (17 carriers) and ART2702C (8) not carried by SFC;
    ART2704C Ceramic Figure Sculpture (UF). ART6932C: FAU 4.0 SPECIAL TOPICS (since 1999); UF 3 CRITIQUE SEMINAR
    (approved 2026-05-13, effective 2026-06-01). FAU also ART6932 (no suffix).
  catalog.sfcollege.edu: course and search pages blocked to scripts (202/403). UF catalogues refused connections.
  FAU Coursedog course data (scratchpad/coursedog.py find fau ART6932C; fau_courses.json): title Special Topics
    Graphic Design, 4 credits, studio, prerequisite admission to M.F.A. or permission, repeatable (99 units).
  sfcollege.edu/academics/cte/finearts/contact.html (Art Studio A.A. under Fine Arts and Entertainment Technology)
  fau.edu/artsandletters/areas-of-study/art/ (MFA Studio Art, MFA Graphic Design)
  arts.ufl.edu .../master-of-fine-arts-in-art (60 credits, weekly seminars incl. critique, Spring review)
  arts-sciences.buffalo.edu/art/graduate/mfa-studio-art/mfa-curriculum.html (critique groups)
  Outside courses: sinclair.edu ART 1133; bmcc.catalog.cuny.edu/courses/1521241; catalog.nhti.edu/node/1398;
    catalog.usu.edu/courses/ART4630. Getty Bronze Guidelines (open, CC BY-NC).
"""
import sys

sys.path.insert(0, 'scratchpad')
from b262_common import li, ul, table, a, c, write, off  # noqa: E402

SF_CONTACT = 'https://www.sfcollege.edu/academics/cte/finearts/contact.html'
SINCLAIR = 'https://www.sinclair.edu/course/params/subject/ART/courseNo/1133'
BMCC = 'https://bmcc.catalog.cuny.edu/courses/1521241'
NHTI = 'https://catalog.nhti.edu/node/1398'
USU = 'https://catalog.usu.edu/courses/ART4630'
GETTY = 'https://www.getty.edu/publications/bronze-guidelines/'
FAU_ART = 'https://www.fau.edu/artsandletters/areas-of-study/art/'
UF_MFA = ('https://arts.ufl.edu/programs-schools/school-of-art-art-history/programs-applying/art/'
          'master-of-fine-arts-in-art')
UB_MFA = 'https://arts-sciences.buffalo.edu/art/graduate/mfa-studio-art/mfa-curriculum.html'

# ---------------------------------------------------------------------------------------------------- ART1704C
art1704c = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>Santa Fe College</em> offers '
    'ART1704C in Florida&rsquo;s public colleges and universities, and its course description could not be read for '
    'this guide: the statewide record gives the title, 3 credits and the date the course began. This guide sets out '
    'what the record shows and what a course of this kind commonly covers. Check Santa Fe&rsquo;s catalogue and '
    'syllabus before relying on it.</div>'
    '<p><strong>ART1704C Figurative Sculpture</strong> is a studio course in sculpting the human figure. The statewide '
    'title is <em>Figure Sculpture I</em>; Santa Fe College in Gainesville carries it at 3 credits and has offered it '
    'since January 2018. The C suffix marks a combined lecture-and-studio course. Santa Fe&rsquo;s art courses sit in '
    'its Fine Arts and Entertainment Technology department, which runs the Art Studio A.A. (' +
    a(SF_CONTACT, 'department page') + ').</p>'
    '<p>Santa Fe&rsquo;s other sculpture course is ' + c('ART1701C') + ' <em>Sculpture</em> (statewide '
    '<em>Sculpture I</em>), which it shares with St. Petersburg College. It does not use ' + c('ART2701C') + ' '
    '<em>Sculpture I</em> or ' + c('ART2702C') + ' <em>Sculpture II</em>, the numbers most Florida colleges use for '
    'beginning and intermediate sculpture. Courses of this title elsewhere follow a general introduction to '
    'sculpture, which suggests ART1701C comes first at Santa Fe; confirm the order and any prerequisite with the '
    'department.</p>'
    '<p>What a figurative sculpture course commonly covers, from courses of the same title outside Florida: modelling '
    'the head and the figure in clay from a live model, with attention to gesture, proportion and form; the anatomy '
    'of the figure as it bears on three-dimensional form; armatures; and often moulding and casting the finished '
    'study.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>From the title and the record, a student who completes ART1704C should be able to:</p>' + li([
        'Model the human figure in three dimensions from observation.',
        'Use the methods and tools of a sculpture studio safely.',
        'Discuss and evaluate figurative sculpture, their own and others&rsquo;, in critique.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>What a course of this kind commonly covers; check the syllabus:</p>' + li([
        'Build an armature and model a head or figure in clay from a live model.',
        'Capture gesture, proportion and mass, working from large forms to detail.',
        'Relate surface form to the skeleton and muscles beneath it.',
        'Make a waste mould or other mould of a clay study and cast it in plaster or another material.',
        'Place their work in the history of figurative sculpture, from classical to contemporary practice.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'The human figure as sculptural form', 'Studio methods, tools and safety', 'Critique']) +
    '<h3>Optional Topics</h3>' + li([
        'Armatures and modelling in clay', 'Working from the live model', 'Anatomy for sculptors',
        'Portrait head', 'Mould making and casting', 'History of figurative sculpture']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Studio materials: modelling clay, armature wire and stands, modelling tools; expect a materials or lab fee '
        '(NHTI in New Hampshire, for example, charges a fee to cover the cost of live models).',
        'Anatomy references for artists; check the reading list in the syllabus.',
        a(GETTY, 'Getty, <em>Guidelines for the Technical Examination of Bronze Sculpture</em>') + ', a free open '
        'publication explaining how bronze sculpture is made, including lost-wax casting step by step.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Fine artists, including sculptors (SOC 27-1013): most work is self-employed, and a studio art A.A. leads on '
        'to a B.F.A. or B.A. in studio art.',
        'Craft and fabrication work that uses figure skills: prop, model and theme-park sculpting, and foundry and '
        'mould-making work.',
        'Art teaching, with further study and certification.',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'Santa Fe College: ' + a(SF_CONTACT, 'Fine Arts and Entertainment Technology department') + ' (the Art Studio '
        'A.A.). Santa Fe&rsquo;s online catalogue is at catalog.sfcollege.edu.',
        'Florida sculpture courses under other numbers: ' + c('ART1701C') + ' (Santa Fe, St. Petersburg), ' +
        c('ART2701C') + ', ' + c('ART2702C') + ', and ' + c('ART2704C') + ' <em>Ceramic Figure Sculpture</em> at the '
        'University of Florida.',
        'Similar courses outside Florida (similar courses, not equivalents for transfer): ' +
        a(SINCLAIR, 'Sinclair College ART 1133 Figurative Sculpture') + ' (3 credits, six studio hours a week, the '
        'head and figure); ' + a(BMCC, 'BMCC (CUNY) ART 285 Figure Sculpture I') + ' (sculpting from life in clay: '
        'gesture, proportion, form); ' + a(NHTI, 'NHTI VRTS133C Introduction to Figural Sculpture') + ' (wire, wax, '
        'plaster and clay from a live model); ' + a(USU, 'Utah State ART 4630 Figure Study for Sculpture') + ' (upper '
        'division).',
        'Free open material: ' + a(GETTY, 'the Getty&rsquo;s bronze-sculpture guidelines') + '.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Contact hours'], [
        ['Santa Fe College', 'Figurative Sculpture', '3', 'not published in what could be read'],
    ]) +
    '<p>The guide uses 90 contact hours, the convention for a 3-credit studio art course meeting about six hours a '
    'week (Sinclair&rsquo;s figure sculpture course, for example, meets six studio hours a week). Santa Fe&rsquo;s '
    'own figure was not read, so check the schedule.</p>'
    '<h3>Transfer</h3>'
    '<p>Only Santa Fe carries this number, so no other Florida institution has a course that matches it '
    'automatically. A studio art programme receiving it will usually review a portfolio and may count it as a studio '
    'elective or as sculpture. Keep photographs of your finished work and the syllabus.</p>'
    '<h3>Working from the model</h3>'
    '<p>Figure courses commonly work from a nude or clothed live model. Studios have rules of conduct for model '
    'sessions; ask the instructor at the start of term if you have questions about them.</p>'
)
write('ART1704C', {
    'title': 'Figurative Sculpture',
    'html_content': art1704c,
    'credits': 3,
    'contact_hours': 90,
    'prerequisites': (
        'Not published in what could be read. Santa Fe College, the only carrier, also teaches ART1701C Sculpture, '
        'which courses of this kind usually follow; confirm the order and any prerequisite with Santa Fe. Expect a '
        'studio materials fee.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Santa Fe College only, 3 credits; statewide title Figure Sculpture I; offered since 2018.',
        'hours_source': 'derived',
        'derived_contact_hours': 90,
        'derivation': 'Studio convention: a 3-credit studio art course meets about six hours a week.',
        'offerings': [off('SFC', 'Santa Fe College', 'Figurative Sculpture', 3, 'Description not read.')],
    },
})

# ---------------------------------------------------------------------------------------------------- ART6932C
art6932c = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-warning"><strong>Variable content.</strong> ART6932C is a graduate number for special '
    'topics and seminars in studio art. It has no fixed syllabus: what is taught changes with the instructor and '
    'the term, and the two universities that carry it use it for different things. This guide explains how the '
    'course works rather than describing one syllabus.</div>'
    '<p>The statewide title is <em>Special Topics/Seminars</em>. Two Florida public universities carry ART6932C:</p>' +
    table(['University', 'Its title', 'Credits', 'What it is'], [
        ['Florida Atlantic University', 'Special Topics (course data: <em>Special Topics Graphic Design</em>)', '4',
         'A studio course, carried since 1999. Prerequisite: admission to the M.F.A. programme or permission of the '
         'instructor. Description: &ldquo;Investigation of current topics in the field of study with an emphasis on '
         'the development of advanced conceptual and theoretical skills.&rdquo; Repeatable for credit.'],
        ['University of Florida', 'Critique Seminar', '3',
         'A new course in the statewide record, effective June 2026. UF&rsquo;s catalogue entry could not be read '
         'for this guide.'],
    ]) +
    '<p>FAU also carries ' + c('ART6932') + ' without the C, a 4-credit design seminar for M.F.A. students. The C '
    'form marks a course with studio hours.</p>'
    '<p>Both universities run three-year, 60-credit Master of Fine Arts programmes: FAU offers an M.F.A. in Studio Art '
    'and an M.F.A. in Graphic Design (' + a(FAU_ART, 'FAU') + '); UF offers an M.F.A. in Art in which &ldquo;weekly '
    'graduate seminars address topics related to contemporary art, critical theory, critique, teaching pedagogy, and '
    'professional practices&rdquo;, with a formal review each spring (' + a(UF_MFA, 'UF') + ').</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>Whatever the topic, a graduate special-topics or critique course in studio art asks a student to:</p>' + li([
        'Develop a body of work, or a project, at a graduate level of independence.',
        'Articulate the concepts and theory behind their work, in speech and in writing.',
        'Give and receive critique: describe, analyse and evaluate work, their own and their peers&rsquo;.',
        'Place their work in contemporary art or design practice.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>Depending on the topic and the section:</p>' + li([
        'Master a technique, medium or design method that is the term&rsquo;s topic.',
        'Read and discuss critical theory and current writing on art or design.',
        'Prepare for the programme&rsquo;s review, exhibition or thesis.',
        'Develop professional practice: artist statement, portfolio, exhibition proposals, teaching.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'The topic announced for the section', 'Studio or design production', 'Group critique']) +
    '<h3>Optional Topics</h3>' + li([
        'Contemporary art and design theory', 'Professional practices', 'Preparation for reviews and the thesis '
                                                                         'exhibition']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'The section syllabus: for a variable-content course it is the only reliable statement of what will be '
        'taught, how it is graded and what materials are needed.',
        'The M.F.A. programme handbook, which says how special-topics credit counts toward the degree.',
        a(UB_MFA, 'University at Buffalo&rsquo;s M.F.A. curriculum') + ', an example from outside Florida of how a '
        'studio M.F.A. is built around regular critique groups.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'The M.F.A. is the terminal degree in studio art and design, and the usual qualification for teaching studio '
        'art or design at a college or university (postsecondary art teachers, SOC 25-1121).',
        'Fine artists (27-1013) and graphic designers and art directors (27-1024, 27-1011).',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'The programmes: ' + a(FAU_ART, 'FAU School of the Arts, art and design') + '; ' + a(UF_MFA, 'UF M.F.A. in '
                                                                                                   'Art') + '.',
        'Related numbers: ' + c('ART6932') + ' at FAU. Graduate studio courses at other Florida universities use '
        'their own numbers, and a special-topics number at one university is not matched by content at another.',
        'Outside Florida: ' + a(UB_MFA, 'University at Buffalo M.F.A. curriculum') + ' (a similar programme, not an '
        'equivalent for transfer).',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>How a special-topics number works</h3>'
    '<p>A special-topics number lets a department offer a course without approving a new permanent number each time. '
    'The transcript shows the number and usually the section title. Three things follow:</p>' + ul([
        '<strong>Read the section, not the number.</strong> ART6932C at FAU in one term and at UF in another can be '
        'entirely different courses.',
        '<strong>Repeats.</strong> FAU&rsquo;s record allows the course to be repeated for credit with different '
        'topics. Your programme decides how many special-topics credits count toward the degree; check the handbook.',
        '<strong>Transfer.</strong> Graduate credit transfers by petition, not by matching numbers. If you move '
        'between programmes, keep each section&rsquo;s syllabus and a record of the work.',
    ]) +
    '<h3>Who may enrol</h3>'
    '<p>FAU limits the course to students admitted to its M.F.A. programme, or by permission of the instructor. '
    'Expect the same at UF. A student outside the programme should contact the instructor before registering.</p>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Note'], [
        ['Florida Atlantic University', 'Special Topics', '4', 'repeatable; M.F.A. admission or permission'],
        ['University of Florida', 'Critique Seminar', '3', 'effective June 2026'],
    ]) +
    '<p>The two universities carry it at different credit values, 4 at FAU and 3 at UF; the guide records 4, the '
    'longer-standing record. Neither publishes contact hours; the guide uses 60, one hour a week per credit over 15 '
    'weeks at FAU&rsquo;s 4 credits, and graduate studio courses usually meet longer.</p>'
)
write('ART6932C', {
    'title': 'Special Topics in Studio Art (Graduate)',
    'html_content': art6932c,
    'credits': 4,
    'contact_hours': 60,
    'prerequisites': (
        'FAU: admission to the M.F.A. programme or permission of the instructor. UF (Critique Seminar): not read; '
        'expect M.F.A. standing. Variable content: read the section syllabus. Repeatable at FAU with different topics; '
        'the programme decides how many special-topics credits count.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Two universities, two uses: FAU Special Topics (4 credits, repeatable) and UF Critique Seminar '
                   '(3 credits, new in 2026).',
        'hours_source': 'derived',
        'derived_contact_hours': 60,
        'derivation': '15 hours per credit at FAU\'s 4 credits; studio sections often meet longer.',
        'offerings': [
            off('FAU', 'Florida Atlantic University', 'Special Topics', 4,
                'Course data title Special Topics Graphic Design; studio; repeatable.'),
            off('UF', 'University of Florida', 'Critique Seminar', 3, 'Effective June 2026; catalogue entry not read.'),
        ],
    },
})
