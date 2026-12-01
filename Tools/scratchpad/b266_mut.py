# -*- coding: utf-8 -*-
"""Batch 266: MUT1242 Sight Singing and Ear Training II.

    python scratchpad/b266_mut.py      (run from Tools/)

Sources read 2026-12-01 (research pass):
  cloud.usf.edu/academic-programs/details/prefix/MUT/code/1242 (USF, Aural Skills II, permit, coreq MUT 1112 or 1212)
  palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/mut-music/1000/mut1242l
  catalog.nwfsc.edu/courses/MUT1242 (same text as its MUT1241)
  www.gulfcoast.edu/catalog/current/courses/mut/index.html (1 credit, 2 lecture hours)
  www.mdc.edu/asa/documents/competencies/pdf/MUT1242 Sight Singing and Ear Training 2 Year.pdf (Fall 2025, 1-2 cr)
  daytonastate.smartcatalogiq.com/en/2026-2027/.../mut-music-theory/1000/mut1242c (new in 2026-2027)
  IRSC and Seminole State: no MUT1242 page (404).
  SCNS flat file (cached): MUT1242 17 public carriers, MUT1242L 5 (FSU in both).
"""
import sys

sys.path.insert(0, 'scratchpad')
from b262_common import li, ul, table, a, c, write, off  # noqa: E402

USF = 'https://cloud.usf.edu/academic-programs/details/prefix/MUT/code/1242'
PBSC = 'https://palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/mut-music/1000/mut1242l'
NWF = 'https://catalog.nwfsc.edu/courses/MUT1242'
GCSC = 'https://www.gulfcoast.edu/catalog/current/courses/mut/index.html'
MDC = ('https://www.mdc.edu/asa/documents/competencies/pdf/'
       'MUT1242%20Sight%20Singing%20and%20Ear%20Training%202%20Year.pdf')
DSC = ('https://daytonastate.smartcatalogiq.com/en/2026-2027/college-catalog/course-descriptions/'
       'mut-music-theory/1000/mut1242c')
FSU_PG = 'https://academic-guide.fsu.edu/program-guide/Music%20Education%20(General)'
FLVC = 'https://dlss.flvc.org/purpose-of-the-common-prerequisites-manual'
OMT = 'https://open.umn.edu/opentextbooks/textbooks/open-music-theory'
MTN = 'https://www.musictheory.net/lessons'
TEORIA = 'https://www.teoria.com/'

CAREERS = ul([
    'Musicians, singers, music directors and composers (SOC 27-2042, 27-2041).',
    'Music teachers: K&ndash;12 music education (Florida certification in music, K&ndash;12) and postsecondary '
    'music teachers (25-1121).',
    'Audio and recording work, music ministry, arranging and music for media.',
    'Every music baccalaureate in Florida (performance, education, composition, music business, music therapy) '
    'builds on this sequence.',
])

html = (
    '<h2>Course Description</h2>'
    '<p><strong>MUT1242 Sight Singing and Ear Training II</strong> is the second semester of aural skills for music '
    'majors, continuing ' + c('MUT1241') + ': singing written music at sight, and writing down music that is heard. '
    'Seventeen Florida public institutions carry it under this number at 1 credit, and five number it '
    '<strong>MUT1242L</strong> (Florida State uses both); titles include <em>Aural Skills II</em> (FGCU, USF), <em>Aural Theory II</em> (St. '
    'Petersburg, UNF) and <em>Ear Training II</em> (Polk State). It is taken alongside written theory, ' +
    c('MUT1112') + ', which is a corequisite at every college that publishes one. In the carriers&rsquo; words:</p>' +
    ul([
        '<strong>Palm Beach State</strong> (MUT1242L): &ldquo;new elements for the alto and tenor clefs, the '
        'subdivided beat in simple and compound meters, diatonic seventh chords, and diatonic chord progressions '
        'involving I (i), IV (iv), V, ii6 (ii 6) and vi (VI). Students will learn to read (sing) and write (by aural '
        'dictation) pitch and rhythm together.&rdquo; (' + a(PBSC, 'catalogue') + ')',
        '<strong>USF:</strong> &ldquo;aural recognition and vocal realization of materials used in music '
        'composition. Includes rhythmic, melodic and harmonic dictation, and sight singing.&rdquo; (' +
        a(USF, 'catalogue') + ')',
        '<strong>Daytona State</strong> (MUT1242C, new in its 2026&ndash;2027 catalogue): &ldquo;Continuation of '
        'MUT1241C: Sight singing, ear training, harmonic, and form analysis and intermediate dictation.&rdquo; (' +
        a(DSC, 'catalogue') + ')',
    ]) +
    '<p>Miami Dade&rsquo;s competencies (' + a(MDC, 'Fall 2025') + ') show most clearly what the second semester '
    'adds: <strong>chromaticism</strong>. Students sing diatonic melodies &ldquo;with a secondary function using '
    'chromatic solf&egrave;ge syllables&rdquo; (movable do), sing secondary dominants in root position and inversion, '
    'transcribe two-voice harmony (soprano and bass) in major and minor keys, and identify compound intervals, '
    'inverted seventh chords and progressions using secondary dominants and secondary diminished sevenths, writing '
    'Roman numerals. How far into chromatic material the semester goes varies: Palm Beach State stays with diatonic '
    'progressions and adds the C clefs, while Miami Dade reaches secondary function. Northwest Florida State and Gulf '
    'Coast publish the same brief description for both semesters (' + a(NWF, 'NWFSC') + ', ' + a(GCSC, 'Gulf Coast') +
    '). The sequence continues in ' + c('MUT2246') + '.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>A student who completes MUT1242 should be able to:</p>' + li([
        'Sight-sing diatonic melodies in major and minor keys, with leaps through the tonic and dominant chords, '
        'using the solf&egrave;ge or number system the college teaches.',
        'Perform rhythms with subdivided beats, dots, ties, triplets and duplets in simple and compound meters.',
        'Take melodic dictation of longer diatonic phrases in major and minor keys.',
        'Take harmonic dictation of diatonic progressions, writing the bass line and Roman numerals.',
        'Identify by ear intervals, triad qualities and inversions, and diatonic seventh chords.',
        'Identify cadences and common diatonic progressions by ear.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>Placed in this semester at some colleges and later at others:</p>' + li([
        'Sing and hear secondary dominants and secondary diminished seventh chords, using chromatic solf&egrave;ge '
        '(Miami Dade).',
        'Transcribe two-voice (soprano and bass) dictation (Miami Dade).',
        'Read and sing in alto and tenor clefs (Palm Beach State).',
        'Identify compound intervals and inverted seventh chords (Miami Dade).',
        'Identify simple forms by ear (Daytona State).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Diatonic sight singing in major and minor', 'Subdivided beats and compound meter', 'Melodic dictation',
        'Harmonic dictation: bass line and Roman numerals', 'Diatonic seventh chords by ear',
        'Cadences and diatonic progressions',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'Secondary dominants and chromatic solf&egrave;ge', 'Two-voice dictation', 'C clefs',
        'Compound intervals', 'Form by ear',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'A sight-singing anthology (Ottman and Rogers, <em>Music for Sight Singing</em>, is widely used) and a '
        'dictation workbook, as the syllabus specifies; most colleges keep the books from the first semester.',
        a(TEORIA, 'teor&iacute;a') + ' and ' + a('https://www.musictheory.net/exercises', 'musictheory.net exercises') +
        ', free interval, chord and dictation drills.',
        a(OMT, 'Open Music Theory') + ', a free textbook for the written theory this course goes with.',
        'A keyboard or piano app for checking pitches while practising.',
    ]) +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'Catalogue entries: ' + a(USF, 'USF') + ', ' + a(PBSC, 'Palm Beach State (MUT1242L)') + ', ' +
        a(NWF, 'Northwest Florida State') + ', ' + a(GCSC, 'Gulf Coast') + ', ' + a(DSC, 'Daytona State (MUT1242C)') +
        '; Miami Dade&rsquo;s ' + a(MDC, 'competencies') + '.',
        'The sequence: ' + c('MUT1241') + ' before it, ' + c('MUT2246') + ' after it; written theory ' + c('MUT1112') +
        ' alongside.',
        'Free practice: ' + a(TEORIA, 'teor&iacute;a') + ', ' + a(MTN, 'musictheory.net') + '.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Prerequisites and corequisites</h3>' +
    table(['Institution', 'Prerequisite', 'Corequisite'], [
        ['Palm Beach State College', 'MUT1241L (C or higher)', 'MUT1112'],
        ['University of South Florida', 'MUT 1241 (C&minus; or better); permit required', 'MUT 1112 or MUT 1212'],
        ['Northwest Florida State College', 'MUT 1241', 'MUT 1112'],
        ['Gulf Coast State College', 'MUT1241 or permission of instructor', 'MUT1112'],
        ['Miami Dade College', 'MUT 1241', 'MUT 1111, MUT 1112'],
        ['Daytona State College (MUT1242C)', 'MUT1241C', 'MUT1112C'],
    ]) +
    '<h3>The core sequence and the common prerequisites</h3>'
    '<p>Florida&rsquo;s music degrees share a four-semester core of written theory (' + c('MUT1111') + ', ' +
    c('MUT1112') + ', ' + c('MUT2116') + ', ' + c('MUT2117') + ') each taken with its aural skills course (' +
    c('MUT1241') + ', MUT1242, ' + c('MUT2246') + ', ' + c('MUT2247') + '). These are the state&rsquo;s common '
    'prerequisites for the music baccalaureates: Florida State&rsquo;s programme guide lists &ldquo;MUT X241, X242 '
    '(1, 1) Sight singing I, II&rdquo; among them (' + a(FSU_PG, 'FSU') + '), and common prerequisites apply at every '
    'Florida public institution (' + a(FLVC, 'Common Prerequisites Manual') + '). Because the sequence runs one course '
    'a semester, a student who transfers without it is a year behind in both theory and ear training. &#9888; '
    'Admission to a university music programme also requires an audition, and many schools test aural skills of '
    'transfer students for placement; credit does not guarantee placement.</p>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Number and title', 'Credits', 'Hours'], [
        ['Gulf Coast State College', 'MUT1242 Ear Training and Sight Singing II', '1', '2 lecture hours a week'],
        ['Miami Dade College', 'MUT1242 Sight Singing and Ear Training', 'not stated in the statewide record',
         'its competencies list 1&ndash;2 credits'],
        ['Daytona State College', 'MUT1242C Sightsinging and Ear Training II (2026&ndash;2027 catalogue)', '1',
         'one-hour class and one-hour online laboratory'],
        ['Florida State, Hillsborough, Palm Beach State, Pensacola State, University of Florida',
         'MUT1242L (Florida State carries both MUT1242 and MUT1242L)', '1', '&mdash;'],
        ['the other carriers of MUT1242', 'Broward, Chipola, College of Central Florida, Eastern Florida State, '
                                          'Florida A&amp;M, FAU, FGCU, FSCJ, Florida SouthWestern, Northwest Florida '
                                          'State, Polk State, St. Petersburg, UNF, USF', '1', '&mdash;'],
    ]) +
    '<p>MUT1242 and MUT1242L are the same course filed two ways; register for whichever your college lists. Gulf '
    'Coast publishes 2 hours a week for its 1 credit; the guide uses 30 contact hours. Indian River and Seminole State '
    'list a first aural skills course but no MUT1242 in their current catalogues. Most of the work is daily practice '
    'outside class.</p>'
    '<h2>AI Integration (Optional)</h2>'
    '<p>Ear training is built by practice, and the useful technology is drill software with immediate feedback (the '
    'free sites above, or the programs your college licenses). General AI chat assistants add little here: they '
    'cannot hear you sing, and dictation and sight-singing are assessed live. Use them, if at all, to explain a '
    'concept such as a secondary dominant; follow your instructor&rsquo;s policy.</p>'
)

write('MUT1242', {
    'title': 'Sight Singing and Ear Training II',
    'html_content': html,
    'credits': 1,
    'contact_hours': 30,
    'prerequisites': (
        'MUT1241 Sight Singing and Ear Training I (Palm Beach State: C or higher; USF: C- or better, permit '
        'required; Gulf Coast: or permission of instructor). Music Theory II (MUT1112) is a corequisite at every '
        'college that publishes one (USF also accepts MUT 1212). A state common prerequisite for music degrees.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Seventeen Florida public institutions carry MUT1242 and five MUT1242L (Florida State both), all '
                   'at 1 credit where stated; Daytona State adds MUT1242C in 2026-2027.',
        'hours_source': 'mixed',
        'derived_contact_hours': 30,
        'derivation': 'Gulf Coast publishes 2 lecture hours a week for 1 credit.',
        'offerings': [
            off('BC', 'Broward College', 'Ear Training & Sight Singing II', 1),
            off('CC', 'Chipola College', 'Sight Singing and Ear Training II', 1),
            off('CF', 'College of Central Florida', 'Sightsinging and Eartraining II', 1),
            off('EFSC', 'Eastern Florida State College', 'Sight-Singing and Aural Skills 2', 1),
            off('FAMU', 'Florida A&M University', 'Sight Singing and Ear Training II', 1),
            off('FAU', 'Florida Atlantic University', 'Sight Singing and Ear Training 2', 1),
            off('FGCU', 'Florida Gulf Coast University', 'Aural Skills II', 1),
            off('FSCJ', 'Florida State College at Jacksonville', 'Sight Singing/Ear Training II', 1),
            off('FSU', 'Florida State University', 'Sight Singing and Ear Training', 1, 'Also carries MUT1242L.'),
            off('FSWSC', 'Florida SouthWestern State College', 'Sight Singing & Ear Training II', 1),
            off('GCSC', 'Gulf Coast State College', 'Ear Training and Sight Singing II', 1, '2 lecture hours a week.',
                30),
            off('MDC', 'Miami Dade College', 'Sight Singing and Ear Training', None,
                'Credit not in the statewide record; competencies list 1-2 credits.'),
            off('NWFSC', 'Northwest Florida State College', 'Ear Training and Sight Singing 2', 1),
            off('PSC', 'Polk State College', 'Ear Training II', 1),
            off('SPC', 'St. Petersburg College', 'Aural Theory II', 1),
            off('UNF', 'University of North Florida', 'Aural Theory II', 1),
            off('USF', 'University of South Florida', 'Aural Skills II', 1, 'Permit required.'),
        ],
    },
})
