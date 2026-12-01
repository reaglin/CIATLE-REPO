# -*- coding: utf-8 -*-
"""Batch 262: BSC1085 and BSC1086 Anatomy and Physiology I and II (lecture forms).

    python scratchpad/b262_bsc.py      (run from Tools/)

Sources read 2026-12-01 (research pass) unless noted:
  phsc.smartcatalogiq.com/en/2026-2027/catalog-and-student-handbook/courses/bsc-biological-sciences/1000/bsc-1085
    (and bsc-1085l, bsc-1086, bsc-1086l); PHSC Nursing (RN) Generic AS programme page (prog-desc/as/as-ngt)
  UWF bsc.pdf (scratchpad/uwf_bsc.pdf, the 2026-09-15 copy; catalog.uwf.edu refused connections on 2026-12-01)
  uwf.edu .../school-of-nursing/for-students/scholarships/common-prerequisites/ (RN to BSN prerequisites)
  www.cfk.edu/academics/academic-departments/allied-health-and-nursing/as-nursing (CFK AS Nursing)
  Rule 6A-14.0303 F.A.C.: BSC X085 is a natural-science GE core option.
  OpenStax Anatomy and Physiology 2e (CMS API: two-semester A&P; CC BY-NC-SA).
  SCNS flat file (cached): three public carriers each, all 3 credits. Twins: BSC2085/2086 (20+), BSC1085C, APK2100C.
"""
import sys

sys.path.insert(0, 'scratchpad')
from b262_common import li, ul, table, a, c, write, off, GE_RULE  # noqa: E402

PHSC = ('https://phsc.smartcatalogiq.com/en/2026-2027/catalog-and-student-handbook/courses/'
        'bsc-biological-sciences/1000/%s')
PHSC_RN = 'https://phsc.smartcatalogiq.com/en/2026-2027/catalog-and-student-handbook/prog-desc/as/as-ngt'
UWF_PDF = 'https://catalog.uwf.edu/courseinformation/courses/bsc/bsc.pdf'
UWF_RN = ('https://uwf.edu/ukcoh/departments/school-of-nursing/for-students/scholarships/'
          'common-prerequisites/')
CFK_RN = 'https://www.cfk.edu/academics/academic-departments/allied-health-and-nursing/as-nursing'
OSX_AP = 'https://openstax.org/details/books/anatomy-and-physiology-2e'

NUMBERS = (
    '<h3>&#9888; The numbers: 1085, 2085, the C form and APK</h3>'
    '<p>Only three Florida public institutions use the 1000-level numbers. Most use ' + c('BSC2085') + '/' +
    c('BSC2086') + ' (about twenty institutions, with ' + c('BSC2085L') + '/' + c('BSC2086L') + ' laboratories) or '
    'the integrated 4-credit ' + c('BSC2085C') + '/' + c('BSC2086C') + '; a few teach the subject as ' +
    c('APK2100C') + '/' + c('APK2105C') + '.</p>' + ul([
        '<strong>1085 and 2085 are one course in the numbering system.</strong> Under the Statewide Course Numbering '
        'System courses with the same prefix and the same last three digits are equivalent whatever the first digit, '
        'and the state&rsquo;s general education rule lists the course as &ldquo;BSC X085&rdquo; (' +
        a(GE_RULE, 'Rule 6A-14.0303, F.A.C.') + '). &#9888; Even so, a health programme&rsquo;s admission sheet '
        'often names one number literally. If your target programme lists BSC2085/2086, ask it to confirm in '
        'writing that it accepts BSC1085/1086 before you rely on them.',
        '<strong>Lecture plus laboratory equals the integrated course.</strong> BSC1085 + BSC1085L completes as '
        'BSC1085C or BSC2085C does; only the packaging differs.',
        '<strong>APK is a different prefix.</strong> Credit articulates, but a requirement stated by course number '
        'may not accept it without a written substitution.',
    ]))

LAB = (
    '<h3>&#9888; Take the laboratory, even where it is optional</h3>'
    '<p>The three carriers handle the laboratory differently. Pasco-Hernando makes ' + c('{lab}') + ' a corequisite. '
    'The University of West Florida describes it as an <strong>optional</strong> laboratory and says of the lecture '
    '&ldquo;Lab optional.&rdquo; The College of the Florida Keys lists lecture and laboratory side by side in its '
    'nursing curriculum. Almost every nursing and allied-health programme asks for anatomy and physiology '
    '<em>with laboratory</em>, and UWF&rsquo;s own RN-to-BSN prerequisite list names the lecture and the laboratory '
    'together. A student who takes the lecture alone because the laboratory is optional is likely to find at '
    'application time that the prerequisite is not met.</p>')

AP_AI = (
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI assistants are useful in this course for explaining a physiological mechanism a second way, building '
    'self-quizzes and flashcards for the large vocabulary, and checking your own summary of a process against the '
    'textbook. They are unreliable on the specific facts the examinations test: innervations, attachments, blood '
    'supply, hormone sources and targets are exactly where they make confident mistakes. They also cannot identify a '
    'structure on a model in front of you, which is what the laboratory practical asks. Check every AI-supplied fact '
    'against the textbook, and follow your instructor&rsquo;s policy on AI for graded work.</p>')

RESOURCES = ul([
    a(OSX_AP, 'OpenStax <em>Anatomy and Physiology 2e</em>') + ', free and written to the scope of a two-semester '
    'A&amp;P course (its licence is Creative Commons Attribution-NonCommercial-ShareAlike).',
    'Commercial texts in wide use: Marieb and Hoehn, <em>Human Anatomy &amp; Physiology</em>; Saladin, '
    '<em>Anatomy &amp; Physiology</em>; Tortora and Derrickson, <em>Principles of Anatomy and Physiology</em>. Check '
    'the edition and any online homework code your section requires.',
    '3D anatomy applications (Visible Body, Complete Anatomy) where the college licenses them, and spaced-repetition '
    'flashcards for terminology.',
])

CAREERS = ul([
    'Registered nurse (SOC 29-1141) and licensed practical nurse (29-2061): Pasco-Hernando requires BSC1085 and '
    'BSC1085L before admission to its nursing A.S.; the College of the Florida Keys builds the whole sequence into '
    'its nursing A.S.; UWF lists both semesters with laboratories among the common prerequisites for its RN-to-BSN.',
    'Radiologic technologist (29-2034), respiratory therapist (29-1126), dental hygienist (29-1292), surgical '
    'technologist (29-2055), paramedic (29-2043), physical and occupational therapist assistants (31-2021, 31-2011).',
    'Exercise science, athletic training and fitness careers.',
    'Pre-professional study for medicine, dentistry, pharmacy, physician assistant, physical and occupational '
    'therapy: check each programme&rsquo;s list, since some ask for majors-level biology and upper-division anatomy '
    'and physiology instead.',
])

# ---------------------------------------------------------------------------------------------------- BSC1085
bsc1085 = (
    '<h2>Course Description</h2>'
    '<p><strong>BSC1085 Anatomy and Physiology I</strong> is the lecture half of the first semester of human anatomy '
    'and physiology, the course most nursing and allied-health programmes in Florida require before or soon after '
    'admission. Three Florida public institutions carry it under this number, all at 3 credits: Pasco-Hernando State '
    'College, the College of the Florida Keys and the University of West Florida. Pasco-Hernando and UWF print the '
    'same statewide description:</p>'
    '<blockquote><em>&ldquo;This course is the first part of a two-semester sequence in which students examine human '
    'anatomy and physiology through a systems approach based on the interaction between form and function, from the '
    'microscopic components of cells and tissues to the organismal level. Emphasis is placed on histology and the '
    'integumentary, skeletal, muscular, and nervous systems.&rdquo;</em> (' + a(PHSC % 'bsc-1085', 'Pasco-Hernando') +
    ', 2026&ndash;27; ' + a(UWF_PDF, 'UWF') + ')</blockquote>'
    '<p>UWF adds that it is &ldquo;designed for students with little or no previous anatomy or physiology '
    'experience&rdquo;, that the laboratory is optional, and that the course meets the general education requirement '
    'in natural sciences. The laboratory is ' + c('BSC1085L') + '; the second semester is ' + c('BSC1086') + '. The '
    'same course is far more widely carried as ' + c('BSC2085') + ' (see Special Information).</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>A student who completes BSC1085 should be able to:</p>' + li([
        'Use anatomical terminology: directional terms, planes, body cavities and regions.',
        'Describe the levels of organisation and explain homeostasis and feedback control.',
        'Apply the chemistry and cell biology that physiology rests on: membranes, transport and cellular '
        'metabolism in outline.',
        'Identify the four tissue types and their subtypes, and relate structure to location and function.',
        'Describe the structure and functions of the integumentary system.',
        'Describe bone tissue, bone growth and remodelling, the axial and appendicular skeleton, and the '
        'classification and movements of joints.',
        'Explain the structure of skeletal muscle and the mechanism of contraction, and name the major muscles and '
        'their actions.',
        'Explain the resting membrane potential, the action potential and synaptic transmission.',
        'Describe the organisation of the central and peripheral nervous systems, including the spinal cord, '
        'reflexes, the brain and the autonomic nervous system.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>Placement varies between colleges:</p>' + li([
        'Describe the special senses (in the first semester at some colleges; Pasco-Hernando places them in BSC1086).',
        'Compare cardiac and smooth muscle with skeletal muscle.',
        'Relate the systems studied to common disorders and clinical cases.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Organisation of the body, terminology and homeostasis',
        'Chemistry and cell biology for physiology',
        'Histology', 'The integumentary system', 'Bone tissue, the skeleton and articulations',
        'Muscle tissue and the muscular system', 'Nervous tissue and neurophysiology',
        'The central, peripheral and autonomic nervous systems',
    ]) +
    '<h3>Optional Topics</h3>' + li(['The special senses', 'Clinical correlations']) +
    '<h2>Resources &amp; Tools</h2>' + RESOURCES +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'Catalogue entries: ' + a(PHSC % 'bsc-1085', 'Pasco-Hernando BSC 1085') + '; ' + a(UWF_PDF, 'UWF BSC courses '
                                                                                                   '(PDF)') + '.',
        'Programme pages: ' + a(PHSC_RN, 'Pasco-Hernando nursing A.S.') + ', ' + a(CFK_RN, 'College of the Florida '
                                                                                         'Keys nursing A.S.') + ', ' +
        a(UWF_RN, 'UWF RN-to-BSN common prerequisites') + '.',
        'The same subject under other numbers: ' + c('BSC2085') + ', ' + c('BSC1085C') + ', ' + c('BSC2085C') +
        ' and ' + c('APK2100C') + '. The laboratory is ' + c('BSC1085L') + '.',
        'Free open material: ' + a(OSX_AP, 'OpenStax Anatomy and Physiology 2e') + '.',
    ]) +
    '<h2>Special Information</h2>' + NUMBERS + LAB.replace('{lab}', 'BSC1085L') +
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'What it publishes'], [
        ['Pasco-Hernando State College', 'Human Anatomy and Physiology I', '3', '45 class hours; grade of C or higher '
                                                                                'must be attained; corequisite BSC 1085L; '
                                                                                'reading and mathematics readiness plus '
                                                                                'high-school biology or chemistry (B or '
                                                                                'higher), or BSC 1005 or BSC 1020 (C or '
                                                                                'higher)'],
        ['University of West Florida', 'Anatomy and Physiology I', '3', 'no prerequisite; laboratory optional; may '
                                                                        'not be repeated for credit; meets the natural '
                                                                        'science general education requirement'],
        ['College of the Florida Keys', 'Anatomy and Physiology I', '3', 'in the nursing A.S. curriculum with BSC 1085L; '
                                                                         'catalogue entry not read'],
    ]) +
    '<p><strong>All three carry it at 3 credits.</strong> Pasco-Hernando publishes 45 class hours, the figure this '
    'guide uses.</p>'
    '<h3>Grades, repeats and admission</h3>'
    '<p>Health programmes rank applicants on these grades. Pasco-Hernando requires a C or higher in the course and '
    'a combined GPA of 2.5 in the prerequisites for nursing admission; the College of the Florida Keys asks for a '
    'cumulative GPA of 2.7 to apply to its nursing A.S. UWF says the course may not be repeated for credit. Many '
    'programmes also limit attempts and expect A&amp;P to be recent (often within five to seven years).</p>'
    '<h3>Workload</h3>'
    '<p>The vocabulary in the first weeks is closer to a language course than a science course. Plan 8&ndash;12 '
    'hours a week outside class, study a little every day rather than before examinations, and use the laboratory '
    'models actively.</p>' + AP_AI
)
write('BSC1085', {
    'title': 'Anatomy and Physiology I',
    'html_content': bsc1085,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'UWF lists none (designed for students with little or no A&P background). Pasco-Hernando requires reading and '
        'math readiness plus high-school biology or chemistry with a B or higher, or BSC 1005 or BSC 1020 with a C. '
        'Laboratory BSC1085L: a corequisite at Pasco-Hernando, optional at UWF, but health programmes expect A&P WITH '
        'laboratory, so take it. Same course as BSC2085 in the numbering system; if a programme names BSC2085, confirm '
        'it accepts BSC1085.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Three Florida public institutions, all at 3 credits. Same course as BSC2085 (about twenty '
                   'carriers). Laboratory BSC1085L is a corequisite at PHSC and optional at UWF.',
        'hours_source': 'published',
        'derivation': 'Pasco-Hernando publishes 45 class hours.',
        'offerings': [
            off('CFK', 'The College of the Florida Keys', 'Anatomy and Physiology I', 3,
                'In the nursing A.S. curriculum with BSC 1085L.'),
            off('PHSC', 'Pasco-Hernando State College', 'Human Anatomy and Physiology I', 3,
                'Grade of C or higher required; corequisite BSC 1085L.', 45),
            off('UWF', 'University of West Florida', 'Anatomy and Physiology I', 3,
                'Lab optional; may not be repeated; meets GE natural sciences.'),
        ],
    },
})

# ---------------------------------------------------------------------------------------------------- BSC1086
bsc1086 = (
    '<h2>Course Description</h2>'
    '<p><strong>BSC1086 Anatomy and Physiology II</strong> is the lecture half of the second semester of human '
    'anatomy and physiology, continuing ' + c('BSC1085') + '. Three Florida public institutions carry it under this '
    'number, all at 3 credits: Pasco-Hernando State College, the College of the Florida Keys and the University of '
    'West Florida. The systems it covers are the rest of the body:</p>' + ul([
        '<strong>Pasco-Hernando:</strong> &ldquo;A continuation of BSC 1085. Emphasis is on the structure and function '
        'of the special senses and the digestive, respiratory, cardiovascular, lymphatic, endocrine, reproductive, and '
        'urinary systems.&rdquo; (' + a(PHSC % 'bsc-1086', 'catalogue, 2026&ndash;27') + ')',
        '<strong>UWF:</strong> &ldquo;Continuation of Anatomy and Physiology I. Reviews basic anatomical/ physiological '
        'attributes of endocrine, cardiopulmonary, digestive, reproductive and immune systems.&rdquo; Laboratory '
        'optional; meets the natural science general education requirement (' + a(UWF_PDF, 'catalogue') + ').',
    ]) +
    '<p>UWF&rsquo;s description does not name the urinary system or fluid, electrolyte and acid&ndash;base balance, '
    'which Pasco-Hernando&rsquo;s and most A&amp;P II courses include; a UWF student heading for a health programme '
    'should check the syllabus. The laboratory is ' + c('BSC1086L') + '. The same course is far more widely carried as '
    + c('BSC2086') + '.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>A student who completes BSC1086 should be able to:</p>' + li([
        'Describe the endocrine glands, their hormones and the feedback loops that regulate them.',
        'Describe the composition and functions of blood, haemostasis and blood typing.',
        'Describe the anatomy of the heart, the cardiac cycle and its conduction system, and the regulation of '
        'cardiac output.',
        'Describe the structure of blood vessels, the major circulatory routes, and the regulation of blood pressure '
        'and flow.',
        'Describe the lymphatic system and innate and adaptive immunity.',
        'Describe the anatomy of the respiratory system, the mechanics of ventilation, gas exchange and transport, '
        'and the control of breathing.',
        'Describe the digestive tract and accessory organs, digestion and absorption, and outline nutrition and '
        'metabolism.',
        'Describe the male and female reproductive systems and their hormonal control.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>Included at most colleges but not named by every carrier:</p>' + li([
        'Describe the anatomy of the kidney, urine formation and its regulation (named by Pasco-Hernando, not by UWF).',
        'Explain fluid, electrolyte and acid&ndash;base balance.',
        'Describe the special senses (named in this semester by Pasco-Hernando).',
        'Outline pregnancy, development and inheritance.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'The endocrine system', 'Blood', 'The heart', 'Blood vessels and circulation',
        'The lymphatic system and immunity', 'The respiratory system', 'The digestive system and metabolism',
        'The reproductive systems',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'The urinary system', 'Fluid, electrolyte and acid&ndash;base balance', 'The special senses',
        'Development and inheritance']) +
    '<h2>Resources &amp; Tools</h2>' + RESOURCES +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'Catalogue entries: ' + a(PHSC % 'bsc-1086', 'Pasco-Hernando BSC 1086') + '; ' + a(UWF_PDF, 'UWF BSC courses '
                                                                                                   '(PDF)') + '.',
        'Programme pages: ' + a(PHSC_RN, 'Pasco-Hernando nursing A.S.') + ', ' + a(CFK_RN, 'College of the Florida '
                                                                                         'Keys nursing A.S.') + ', ' +
        a(UWF_RN, 'UWF RN-to-BSN common prerequisites') + '.',
        'The same subject under other numbers: ' + c('BSC2086') + ', ' + c('BSC1086C') + ', ' + c('BSC2086C') +
        ' and ' + c('APK2105C') + '. The laboratory is ' + c('BSC1086L') + '.',
        'Free open material: ' + a(OSX_AP, 'OpenStax Anatomy and Physiology 2e') + '.',
    ]) +
    '<h2>Special Information</h2>' + NUMBERS.replace('BSC1085C', 'BSC1086C') + LAB.replace('{lab}', 'BSC1086L') +
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'What it publishes'], [
        ['Pasco-Hernando State College', 'Human Anatomy and Physiology II', '3', '45 class hours; prerequisite BSC 1085 '
                                                                                 'and BSC 1085L (C or higher); '
                                                                                 'corequisite BSC 1086L; grade of C or '
                                                                                 'higher must be attained'],
        ['University of West Florida', 'Anatomy and Physiology II', '3', 'prerequisite BSC 1085/L; laboratory '
                                                                         'optional; may not be repeated for credit; '
                                                                         'meets the natural science general education '
                                                                         'requirement'],
        ['College of the Florida Keys', 'Anatomy &amp; Physiology II', '3', 'in the nursing A.S. curriculum with '
                                                                            'BSC 1086L; catalogue entry not read'],
    ]) +
    '<p><strong>All three carry it at 3 credits.</strong> Pasco-Hernando publishes 45 class hours, the figure this '
    'guide uses. At Pasco-Hernando BSC1086 is taken in the first session after admission to nursing; at the College '
    'of the Florida Keys it sits among the nursing A.S. natural science requirements.</p>'
    '<h3>Dual enrolment</h3>'
    '<p>The statewide record for BSC1086 is titled <em>Anatomy &amp; Physiology (2 of 2) (HS Maj.) No Prereq</em>, an '
    'older record than the first semester&rsquo;s. Dual-enrolled students should confirm with the school counsellor '
    'which high-school credit the two semesters earn, since the records for the two halves differ. The college credit '
    'is unaffected.</p>'
    '<h3>Workload</h3>'
    '<p>A&amp;P II is usually judged the harder semester: cardiovascular, respiratory and renal physiology are '
    'quantitative and build on each other. Plan 8&ndash;12 hours a week outside class.</p>' + AP_AI
)
write('BSC1086', {
    'title': 'Anatomy and Physiology II',
    'html_content': bsc1086,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'BSC1085 and its laboratory BSC1085L (Pasco-Hernando: both with a C or higher; UWF: BSC 1085/L). Laboratory '
        'BSC1086L: a corequisite at Pasco-Hernando, optional at UWF, but health programmes expect A&P WITH laboratory, '
        'so take it. Same course as BSC2086 in the numbering system; if a programme names BSC2086, confirm it accepts '
        'BSC1086.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Three Florida public institutions, all at 3 credits. Same course as BSC2086. Laboratory BSC1086L '
                   'is a corequisite at PHSC and optional at UWF.',
        'hours_source': 'published',
        'derivation': 'Pasco-Hernando publishes 45 class hours.',
        'offerings': [
            off('CFK', 'The College of the Florida Keys', 'Anatomy & Physiology II', 3,
                'In the nursing A.S. curriculum with BSC 1086L.'),
            off('PHSC', 'Pasco-Hernando State College', 'Human Anatomy & Physiology II', 3,
                'Prereq BSC 1085 and BSC 1085L (C); corequisite BSC 1086L.', 45),
            off('UWF', 'University of West Florida', 'Anatomy & Physiology II', 3,
                'Prereq BSC 1085/L; lab optional; may not be repeated.'),
        ],
    },
})
