# -*- coding: utf-8 -*-
"""Batch 262: MUT1111 Music Theory I, MUT1112 Music Theory II, MUT1241 Sight Singing and Ear Training I.

    python scratchpad/b262_mut.py      (run from Tools/)

Sources read 2026-12-01 (research pass):
  cloud.usf.edu/academic-programs/details/prefix/MUT/code/1111, 1112, 1241 (USF)
  palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/mut-music/1000/mut1111, mut1112, mut1241l
  irsc.smartcatalogiq.com/en/current/catalog/courses/mut-music/1000/mut-1111, mut-1112, mut-1241
  catalog.nwfsc.edu/courses/MUT1111, MUT1112, MUT1241
  www.gulfcoast.edu/catalog/current/courses/mut/index.html
  www.seminolestate.edu/catalog/courses/mut1111 and mut1241 (2 credits and 1)
  www.mdc.edu/asa/documents/competencies/pdf/MUT1111 Theory 1.pdf, MUT1112 Theory 2.pdf,
    MUT1241 Sight Singing and Ear Training 1 Year.pdf (Fall 2025)
  catalog.fiu.edu/courses/0245401; hcfl.edu Music AA pathway (MUT 1111 3 cr + MUT 1241L 1 cr)
  academic-guide.fsu.edu/program-guide/Music Education (General) (common prerequisites MUT X111 ... X247)
  dlss.flvc.org/purpose-of-the-common-prerequisites-manual
  daytonastate.smartcatalogiq.com ... mut1241c (DSC uses MUT1121C/1122C/1241C)
  open.umn.edu/opentextbooks/textbooks/open-music-theory; musictheory.net/lessons; teoria.com
  SCNS flat file (cached): MUT1111 26 carriers (HC 4, UF 2, rest 3); MUT1112 25; MUT1241 18 at 1 credit.
  catalog.ufl.edu and catalog.uwf.edu refused connections; Broward, FGCU, Valencia, EFSC catalogues blocked.
"""
import sys

sys.path.insert(0, 'scratchpad')
from b262_common import li, ul, table, a, c, write, off  # noqa: E402

USF = 'https://cloud.usf.edu/academic-programs/details/prefix/MUT/code/%s'
PBSC = 'https://palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/mut-music/1000/%s'
IRSC = 'https://irsc.smartcatalogiq.com/en/current/catalog/courses/mut-music/1000/%s'
NWF = 'https://catalog.nwfsc.edu/courses/%s'
GCSC = 'https://www.gulfcoast.edu/catalog/current/courses/mut/index.html'
SSC = 'https://www.seminolestate.edu/catalog/courses/%s'
MDC1 = 'https://www.mdc.edu/asa/documents/competencies/pdf/MUT1111%20Theory%201.pdf'
MDC2 = 'https://www.mdc.edu/asa/documents/competencies/pdf/MUT1112%20Theory%202.pdf'
MDC3 = ('https://www.mdc.edu/asa/documents/competencies/pdf/'
        'MUT1241%20Sight%20Singing%20and%20Ear%20Training%201%20Year.pdf')
FIU = 'https://catalog.fiu.edu/courses/0245401'
HC = 'https://www.hcfl.edu/academics/subjects/performing-arts/music-aa-pathway'
FSU_PG = 'https://academic-guide.fsu.edu/program-guide/Music%20Education%20(General)'
FLVC = 'https://dlss.flvc.org/purpose-of-the-common-prerequisites-manual'
DSC = ('https://daytonastate.smartcatalogiq.com/en/2025-2026/college-catalog/course-descriptions/'
       'mut-music-theory/1000/mut1241c')
OMT = 'https://open.umn.edu/opentextbooks/textbooks/open-music-theory'
MTN = 'https://www.musictheory.net/lessons'
TEORIA = 'https://www.teoria.com/'

SEQUENCE = (
    '<h3>The core sequence and the common prerequisites</h3>'
    '<p>Florida&rsquo;s music degrees share a four-semester core: written theory ' + c('MUT1111') + ', ' +
    c('MUT1112') + ', ' + c('MUT2116') + ' and ' + c('MUT2117') + ', each taken with its sight singing and ear '
    'training course, ' + c('MUT1241') + ', ' + c('MUT1242') + ', ' + c('MUT2246') + ' and ' + c('MUT2247') + '. '
    'These are the state&rsquo;s <strong>common prerequisites</strong> for the music baccalaureates: Florida '
    'State&rsquo;s programme guide, for example, lists &ldquo;MUT X111, X112 (3, 3) Basic Theory I, II; MUT X116, '
    'X117 (3, 3) Basic Theory III, IV; MUT X241, X242 (1, 1) Sight singing I, II; MUT X246, X247 (1, 1) Sight '
    'singing III, IV&rdquo;, with ensemble, applied music and piano proficiency (' + a(FSU_PG, 'FSU') + '). Common '
    'prerequisites apply at every Florida public institution, to native and transfer students alike (' +
    a(FLVC, 'Common Prerequisites Manual') + '). A student planning to transfer as a music major should complete '
    'them before transfer; arriving without them puts the student a year behind, because the sequence runs one '
    'course a semester.</p>'
    '<p>&#9888; Admission to a university music programme also requires an audition, and many schools give their '
    'own theory placement examination to transfer students; credit for the courses does not guarantee placement.</p>')

MUSIC_AI = (
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI assistants can explain a voice-leading rule or a chord function a second way and can generate practice '
    'drills. They are unreliable at the work itself: asked to write or check four-part harmony they routinely '
    'produce parallel fifths and octaves, wrong doublings and mislabelled inversions, and they cannot hear. Notation '
    'software with playback, and your own ears at the piano, are the better check. Using AI to complete '
    'part-writing or analysis assignments defeats their purpose; follow your instructor&rsquo;s policy.</p>')

THEORY_RES = ul([
    a(OMT, 'Open Music Theory') + ' (version 2), a free, openly licensed textbook and workbook covering the whole '
    'core theory sequence, from fundamentals through diatonic and chromatic harmony to form.',
    a(MTN, 'musictheory.net') + ', free lessons and drills (notes, keys, intervals, chords), and ' +
    a(TEORIA, 'teor&iacute;a') + ', tutorials and ear-training exercises.',
    'Commercial texts in wide use include Kostka, Payne and Alm&eacute;n, <em>Tonal Harmony</em>; Clendinning and '
    'Marvin, <em>The Musician&rsquo;s Guide to Theory and Analysis</em>; and Laitz, <em>The Complete Musician</em>.',
    'Staff paper and pencil, a keyboard to play what you write, and notation software (MuseScore is free).',
])

CAREERS = ul([
    'Musicians, singers, music directors and composers (SOC 27-2042, 27-2041).',
    'Music teachers: K&ndash;12 music education (Florida certification in music, K&ndash;12) and postsecondary '
    'music teachers (25-1121).',
    'Audio and recording work, music ministry, arranging and music for media.',
    'Every music baccalaureate in Florida (performance, education, composition, music business, music therapy) '
    'builds on this sequence.',
])

# ---------------------------------------------------------------------------------------------------- MUT1111
mut1111 = (
    '<h2>Course Description</h2>'
    '<p><strong>MUT1111 Music Theory I</strong> is the first semester of the written theory sequence that every '
    'music major in Florida takes. Twenty-six Florida public institutions carry it, nearly all at 3 credits. It '
    'starts from the materials of tonal music (scales, keys, intervals, triads and seventh chords, rhythm and meter) '
    'and moves into harmony and four-part writing in the style of the common-practice period. In the carriers&rsquo; '
    'words:</p>' + ul([
        '<strong>Palm Beach State:</strong> &ldquo;a study on music notation and harmony including major and minor '
        'scales, key signatures, triads, intervals, and rhythm. Students will learn to write four-part music, '
        'including primary chords in first inversion and cadences&rdquo; (' + a(PBSC % 'mut1111', 'catalogue') + ').',
        '<strong>Miami Dade:</strong> &ldquo;The techniques of writing four-part chord progressions using root '
        'position and inversions of the primary and secondary triads and the dominant and supertonic seventh; also, '
        'non-harmonic tones, melodic writing, and an introduction modulation&rdquo; (' + a(MDC1, 'competencies, Fall '
                                                                                                 '2025') + ').',
        '<strong>Northwest Florida State:</strong> basic musicianship, notation, rhythms, key signatures, intervals, '
        'scales, triads, seventh chords, &ldquo;polyphonic composition and elementary keyboard work&rdquo;, and tools '
        'for analysing music of the 17th and 18th centuries (' + a(NWF % 'MUT1111', 'catalogue') + ').',
        '<strong>USF:</strong> &ldquo;development of skills in perceiving and writing music through the use of '
        'aural and visual analysis and examples from all historical periods of music literature&rdquo; (' +
        a(USF % '1111', 'catalogue') + ').',
    ]) +
    '<p>How far into harmony the first semester goes varies: Miami Dade reaches secondary triads, seventh chords and '
    'an introduction to modulation, while Indian River describes an introduction to melody, harmony, rhythm and '
    'structure on &ldquo;simple, familiar musical literature&rdquo; (' + a(IRSC % 'mut-1111', 'catalogue') + '). It is '
    'taken alongside ' + c('MUT1241') + ' <em>Sight Singing and Ear Training I</em> and continues in ' + c('MUT1112') +
    '.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>A student who completes MUT1111 should be able to:</p>' + li([
        'Read and write pitch and rhythm in treble, bass and C clefs, in simple and compound meters.',
        'Write and identify major and minor scales and key signatures.',
        'Write and identify intervals, triads and seventh chords, in root position and inversion.',
        'Label chords with Roman numerals and figured-bass symbols in major and minor keys.',
        'Write four-part chord progressions with primary (and, at many colleges, secondary) triads, following the '
        'rules of voice leading and doubling.',
        'Identify and write the standard cadences: authentic, half, plagal and deceptive.',
        'Identify non-chord tones (passing, neighbour, suspension and others) in music.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>Placed in the first semester at some colleges and the second at others:</p>' + li([
        'Realise a figured bass and harmonise a melody.',
        'Use the dominant seventh and supertonic seventh in part-writing (Miami Dade).',
        'Introduce modulation.',
        'Write simple melodies and two-voice counterpoint, and play basic progressions at the keyboard '
        '(Northwest Florida State).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Notation, clefs, rhythm and meter', 'Scales, keys and key signatures', 'Intervals',
        'Triads and seventh chords', 'Roman numeral and figured-bass analysis', 'Four-part voice leading',
        'Cadences', 'Non-chord tones',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'Figured-bass realisation and melody harmonisation', 'Diatonic seventh chords', 'Introduction to modulation',
        'Counterpoint and keyboard harmony']) +
    '<h2>Resources &amp; Tools</h2>' + THEORY_RES +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'Catalogue entries: ' + a(PBSC % 'mut1111', 'Palm Beach State') + ', ' + a(IRSC % 'mut-1111', 'Indian River') +
        ', ' + a(NWF % 'MUT1111', 'Northwest Florida State') + ', ' + a(GCSC, 'Gulf Coast') + ', ' +
        a(USF % '1111', 'USF') + ', ' + a(FIU, 'FIU') + '; Miami Dade&rsquo;s ' + a(MDC1, 'competencies') + '.',
        'In Florida: the fundamentals course ' + c('MUT1001') + ' comes before it for students who do not pass the '
        'placement test; Daytona State teaches the sequence as ' + c('MUT1121C') + '/' + c('MUT1122C') + '.',
        'Free open material: ' + a(OMT, 'Open Music Theory') + ', ' + a(MTN, 'musictheory.net') + ', ' +
        a(TEORIA, 'teor&iacute;a') + '.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>&#9888; The placement test, and Fundamentals of Music</h3>'
    '<p>Most carriers expect a student to read music and know scales, keys and intervals before the first day, and '
    'test it. Palm Beach State gives a theory skill assessment on or before the first day and drops students who do '
    'not pass into ' + c('MUT1001') + ' <em>Fundamentals of Music</em>; Northwest Florida State requires MUT 1001 or '
    'the theory fundamentals exam; Miami Dade requires MUT 1001 or a passing placement score. USF requires a '
    'departmental permit. A student who has not studied theory before should expect to take MUT1001 first and plan '
    'for the extra semester.</p>'
    '<h3>Take the ear-training course with it</h3>'
    '<p>' + c('MUT1241') + ' is a corequisite at Palm Beach State, Northwest Florida State, Gulf Coast and Miami Dade; '
    'Seminole State recommends taking the two together. Written theory and ear training are two halves of one '
    'skill.</p>' + SEQUENCE +
    '<h3>Offering Notes</h3>' +
    table(['Credits', 'Institutions'], [
        ['3', 'Broward, Chipola, College of Central Florida, Eastern Florida State, FAU, FGCU, FIU, FSCJ, Florida '
              'State, Florida SouthWestern, Gulf Coast, Indian River State, Miami Dade, Northwest Florida State, Palm '
              'Beach State, Pensacola State, Polk State, State College of Florida, St. Johns River State, St. '
              'Petersburg, UNF, USF, UWF (titled <em>Freshman Theory</em>) and Valencia'],
        ['4', 'Hillsborough Community College in the statewide record. &#9888; Hillsborough&rsquo;s own Music A.A. '
              'pathway lists MUT 1111 at 3 credits with a separate 1-credit MUT 1241L, so ask which applies (' +
              a(HC, 'pathway') + ').'],
        ['2', 'University of Florida, which pairs it with a separate aural skills course. Seminole State&rsquo;s own '
              'catalogue also lists MUT 1111 at 2 credits (' + a(SSC % 'mut1111', 'catalogue') + ').'],
    ]) +
    '<p>Gulf Coast publishes 3 lecture hours a week; the guide uses 45 contact hours. A student moving between a '
    '2-credit and a 3-credit version transfers the course but may be a credit short or long against the degree; '
    'check the degree audit.</p>' + MUSIC_AI
)
write('MUT1111', {
    'title': 'Music Theory I',
    'html_content': mut1111,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'Usually a theory placement test or MUT1001 Fundamentals of Music: Palm Beach State tests on or before the '
        'first day and moves students who do not pass to MUT1001; Northwest Florida State and Miami Dade require '
        'MUT1001 or a passing placement score; USF requires a departmental permit. Sight Singing and Ear Training I '
        '(MUT1241) is a corequisite at most colleges. A state common prerequisite for music degrees.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Twenty-six Florida public institutions: 3 credits at twenty-four, 4 at Hillsborough (its pathway '
                   'shows 3 + a 1-credit lab), 2 at UF. Common prerequisite for music degrees.',
        'hours_source': 'mixed',
        'derived_contact_hours': 45,
        'derivation': 'Gulf Coast publishes 3 lecture hours a week; 45 for a 3-credit lecture.',
        'offerings': [
            off('BC', 'Broward College', 'Music Theory I', 3),
            off('CC', 'Chipola College', 'Music Theory I', 3),
            off('CF', 'College of Central Florida', 'Music Theory I', 3),
            off('EFSC', 'Eastern Florida State College', 'Music Theory 1', 3),
            off('FAU', 'Florida Atlantic University', 'Music Theory I', 3),
            off('FGCU', 'Florida Gulf Coast University', 'Music Theory I', 3),
            off('FIU', 'Florida International University', 'Music Theory I', 3),
            off('FSCJ', 'Florida State College at Jacksonville', 'Music Theory I', 3),
            off('FSU', 'Florida State University', 'Music Theory I', 3),
            off('FSWSC', 'Florida SouthWestern State College', 'Music Theory I', 3),
            off('GCSC', 'Gulf Coast State College', 'Music Theory', 3, 'Corequisite MUT1241; 3 lecture hours.', 45),
            off('HC', 'Hillsborough Community College', 'Theory I', 4,
                'Its Music A.A. pathway lists 3 credits plus MUT 1241L (1).'),
            off('IRSC', 'Indian River State College', 'Theory of Music I', 3),
            off('MDC', 'Miami Dade College', 'Theory 1', 3, 'Prereq MUT 1001 or placement; coreq MUT 1241.'),
            off('NWFSC', 'Northwest Florida State College', 'Music Theory 1', 3,
                'Prereq MUT 1001 or theory faculty approval and fundamentals exam; coreq MUT 1241.'),
            off('PBSC', 'Palm Beach State College', 'Music Theory I', 3, 'Skill assessment test; coreq MUT1241L.'),
            off('PESC', 'Pensacola State College', 'Music Theory', 3),
            off('PSC', 'Polk State College', 'Music Theory I', 3),
            off('SCFMS', 'State College of Florida, Manatee-Sarasota', 'Music Theory I', 3),
            off('SJRSC', 'St. Johns River State College', 'Music Theory I', 3),
            off('SPC', 'St. Petersburg College', 'Music Theory I', 3),
            off('UF', 'University of Florida', 'Music Theory 1', 2, 'Paired with a separate aural skills course.'),
            off('UNF', 'University of North Florida', 'Music Theory I', 3),
            off('USF', 'University of South Florida', 'Music Theory I', 3, 'Permit required.'),
            off('UWF', 'University of West Florida', 'Freshman Theory', 3),
            off('VC', 'Valencia College', 'Music Theory I', 3),
        ],
    },
})

# ---------------------------------------------------------------------------------------------------- MUT1112
mut1112 = (
    '<h2>Course Description</h2>'
    '<p><strong>MUT1112 Music Theory II</strong> is the second semester of the written theory sequence for music '
    'majors, continuing ' + c('MUT1111') + '. Twenty-five Florida public institutions carry it, nearly all at 3 '
    'credits. It completes diatonic harmony and begins chromatic harmony. In the carriers&rsquo; words:</p>' + ul([
        '<strong>Palm Beach State:</strong> &ldquo;secondary chords, chord inversions, proper usage of non-chord '
        'tones, and diatonic seventh chords. The student will learn to write music using figured bass and to '
        'harmonize melodies using the chords and harmonic practices studied&rdquo; (' + a(PBSC % 'mut1112', 'catalogue')
        + ').',
        '<strong>Miami Dade</strong> lists five competencies: phrase and period structure, diatonic seventh chords, '
        'secondary dominants, secondary diminished seventh chords, and common-chord modulation, each through analysis '
        'and four-part writing (' + a(MDC2, 'competencies, Fall 2025') + ').',
        '<strong>Northwest Florida State:</strong> musical structures, species counterpoint, chord structures, '
        'polyphonic composition and keyboard work, and analysis of music of the 17th and 18th centuries (' +
        a(NWF % 'MUT1112', 'catalogue') + ').',
    ]) +
    '<p>Because colleges divide the material between the two semesters differently (Miami Dade already reaches '
    'seventh chords and modulation in Theory I; Palm Beach State reaches them in Theory II), a student who changes '
    'school between them should compare syllabi. It is taken alongside ' + c('MUT1242') + ' <em>Sight Singing and '
    'Ear Training II</em> and continues in ' + c('MUT2116') + '.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>A student who completes MUT1112 should be able to:</p>' + li([
        'Write and analyse four-part progressions using all diatonic triads, in root position and inversion.',
        'Use diatonic seventh chords, including the dominant seventh, with correct preparation and resolution.',
        'Realise a figured bass and harmonise a melody in four parts.',
        'Identify and write non-chord tones correctly in context.',
        'Analyse phrase structure: phrases, cadences, periods (antecedent and consequent).',
        'Write and analyse secondary dominants and secondary leading-tone chords.',
        'Analyse and write common-chord modulation to closely related keys.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>At some colleges:</p>' + li([
        'Write species counterpoint (Northwest Florida State).',
        'Play progressions at the keyboard.',
        'Begin small forms (binary and ternary).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Diatonic triads in all positions', 'Diatonic seventh chords', 'Figured bass and melody harmonisation',
        'Non-chord tones', 'Phrase and period structure', 'Secondary dominants and leading-tone chords',
        'Modulation to closely related keys',
    ]) +
    '<h3>Optional Topics</h3>' + li(['Species counterpoint', 'Keyboard harmony', 'Small forms']) +
    '<h2>Resources &amp; Tools</h2>' + THEORY_RES +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'Catalogue entries: ' + a(PBSC % 'mut1112', 'Palm Beach State') + ', ' + a(IRSC % 'mut-1112', 'Indian River') +
        ', ' + a(NWF % 'MUT1112', 'Northwest Florida State') + ', ' + a(GCSC, 'Gulf Coast') + ', ' +
        a(USF % '1112', 'USF') + '; Miami Dade&rsquo;s ' + a(MDC2, 'competencies') + '.',
        'The sequence: ' + c('MUT1111') + ' before it, ' + c('MUT2116') + ' after it; ear training ' + c('MUT1242') +
        ' alongside.',
        'Free open material: ' + a(OMT, 'Open Music Theory') + ', ' + a(MTN, 'musictheory.net') + ', ' +
        a(TEORIA, 'teor&iacute;a') + '.',
    ]) +
    '<h2>Special Information</h2>' + SEQUENCE +
    '<h3>Prerequisites and corequisites</h3>' +
    table(['Institution', 'Prerequisite', 'Corequisite'], [
        ['Palm Beach State College', 'MUT1111 (C or higher) or equivalent', 'MUT1242L'],
        ['Indian River State College', 'MUT 1111 (C or higher)', '&mdash;'],
        ['Northwest Florida State College', 'MUT 1111', 'MUT 1242'],
        ['Gulf Coast State College', 'MUT1111 or permission of instructor', 'MUT1242'],
        ['Miami Dade College', 'MUT 1111 or a passing placement score', 'MUT 1242'],
        ['University of South Florida', 'MUT 1111 (C&minus; or better); permit required', '&mdash;'],
    ]) +
    '<h3>Offering Notes</h3>' +
    table(['Credits', 'Institutions'], [
        ['3', 'Broward, Chipola, College of Central Florida, Eastern Florida State, FAU, FGCU, FIU, FSCJ, Florida '
              'State, Florida SouthWestern, Gulf Coast, Indian River State, Miami Dade, Northwest Florida State, Palm '
              'Beach State, Pensacola State, Polk State, State College of Florida, St. Petersburg, UNF, USF, UWF '
              '(<em>Freshman Theory II</em>) and Valencia'],
        ['4', 'Hillsborough Community College in the statewide record; its own Music A.A. pathway lists MUT 1112 at 3 '
              'credits with a separate 1-credit MUT 1242L'],
        ['2', 'University of Florida'],
    ]) +
    '<p>St. Johns River State, which carries Theory I, does not carry Theory II under this number. Gulf Coast '
    'publishes 3 lecture hours a week; the guide uses 45 contact hours.</p>' + MUSIC_AI
)
write('MUT1112', {
    'title': 'Music Theory II',
    'html_content': mut1112,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'MUT1111 Music Theory I, commonly with a grade of C or higher (USF: C-, permit required; Gulf Coast: or '
        'permission; Miami Dade: or a passing placement score). Sight Singing and Ear Training II (MUT1242) is a '
        'corequisite at most colleges. A state common prerequisite for music degrees.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Twenty-five Florida public institutions: 3 credits at twenty-three, 4 at Hillsborough (its pathway '
                   'shows 3 + a 1-credit lab), 2 at UF.',
        'hours_source': 'mixed',
        'derived_contact_hours': 45,
        'derivation': 'Gulf Coast publishes 3 lecture hours a week; 45 for a 3-credit lecture.',
        'offerings': [
            off('BC', 'Broward College', 'Music Theory II', 3),
            off('CC', 'Chipola College', 'Music Theory II', 3),
            off('CF', 'College of Central Florida', 'Music Theory II', 3),
            off('EFSC', 'Eastern Florida State College', 'Music Theory 2', 3),
            off('FAU', 'Florida Atlantic University', 'Music Theory 2', 3),
            off('FGCU', 'Florida Gulf Coast University', 'Music Theory II', 3),
            off('FIU', 'Florida International University', 'Music Theory II', 3),
            off('FSCJ', 'Florida State College at Jacksonville', 'Music Theory II', 3),
            off('FSU', 'Florida State University', 'Music Theory II', 3),
            off('FSWSC', 'Florida SouthWestern State College', 'Music Theory II', 3),
            off('GCSC', 'Gulf Coast State College', 'Music Theory', 3, 'Coreq MUT1242; 3 lecture hours.', 45),
            off('HC', 'Hillsborough Community College', 'Theory II', 4,
                'Its Music A.A. pathway lists 3 credits plus MUT 1242L (1).'),
            off('IRSC', 'Indian River State College', 'Theory of Music II', 3),
            off('MDC', 'Miami Dade College', 'Theory 2', 3),
            off('NWFSC', 'Northwest Florida State College', 'Music Theory 2', 3),
            off('PBSC', 'Palm Beach State College', 'Music Theory 2', 3),
            off('PESC', 'Pensacola State College', 'Music Theory', 3),
            off('PSC', 'Polk State College', 'Music Theory II', 3),
            off('SCFMS', 'State College of Florida, Manatee-Sarasota', 'Music Theory II', 3),
            off('SPC', 'St. Petersburg College', 'Music Theory II', 3),
            off('UF', 'University of Florida', 'Music Theory 2', 2),
            off('UNF', 'University of North Florida', 'Music Theory II', 3),
            off('USF', 'University of South Florida', 'Music Theory II', 3),
            off('UWF', 'University of West Florida', 'Freshman Theory II', 3),
            off('VC', 'Valencia College', 'Music Theory II', 3),
        ],
    },
})

# ---------------------------------------------------------------------------------------------------- MUT1241
mut1241 = (
    '<h2>Course Description</h2>'
    '<p><strong>MUT1241 Sight Singing and Ear Training I</strong> is the first semester of aural skills for music '
    'majors: singing written music at sight, and writing down music that is heard. Eighteen Florida public '
    'institutions carry it at 1 credit, under several titles (<em>Aural Skills I</em> at FGCU and USF, <em>Aural '
    'Theory I</em> at St. Petersburg and UNF, <em>Ear Training I</em> at Polk State). It is taken alongside written '
    'theory, ' + c('MUT1111') + '. In the carriers&rsquo; words:</p>' + ul([
        '<strong>USF:</strong> &ldquo;Course designed to begin training in aural recognition and vocal realization of '
        'materials used in music composition. Includes rhythmic, melodic and harmonic dictation, and sight '
        'singing.&rdquo; (' + a(USF % '1241', 'catalogue') + ')',
        '<strong>Palm Beach State</strong> (numbered MUT1241L there): &ldquo;to sing and play notated music (both '
        'pitch and rhythm) as well as to notate music that the student hears (aural dictation). Melodies using the '
        'major and minor scales and intervals from the tonic and dominant triad will be studied.&rdquo; (' +
        a(PBSC % 'mut1241l', 'catalogue') + ')',
        '<strong>Northwest Florida State:</strong> simple and compound rhythms, intervals, major and minor scales, '
        'triads, and melodic and rhythmic dictation, using &ldquo;both rhythmic and tonal syllable systems&rdquo; (' +
        a(NWF % 'MUT1241', 'catalogue') + ').',
    ]) +
    '<p>Miami Dade&rsquo;s competencies (' + a(MDC3, 'Fall 2025') + ') are the most detailed: sight-singing '
    'four-measure diatonic melodies within an octave using movable-do solf&egrave;ge; singing triads in root position '
    'and inversion; performing rhythms from whole notes to sixteenths, with dots, ties, triplets and duplets, in '
    'simple and compound meters; transcribing four-measure melodies and rhythms; and recognising intervals, triads, '
    'root-position seventh chords, simple progressions and cadences by ear. The continuation is ' + c('MUT1242') +
    '.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>A student who completes MUT1241 should be able to:</p>' + li([
        'Sight-sing short diatonic melodies in major and minor keys, using the solf&egrave;ge or number system the '
        'college teaches.',
        'Perform rhythms in simple and compound meters accurately at sight, using a rhythm syllable system.',
        'Take melodic and rhythmic dictation of short diatonic phrases.',
        'Identify by ear simple intervals, melodic and harmonic, ascending and descending.',
        'Identify by ear the quality of triads, and their inversions.',
        'Identify by ear the standard cadences.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>At some colleges:</p>' + li([
        'Identify root-position seventh chords and simple progressions by Roman numeral (Miami Dade).',
        'Take harmonic dictation (USF).',
        'Play at the keyboard what is sung or heard (Palm Beach State pairs it with class piano).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Solf&egrave;ge or number systems for pitch', 'Rhythm syllables, simple and compound meter',
        'Diatonic sight singing', 'Melodic and rhythmic dictation', 'Interval and triad recognition', 'Cadences',
    ]) +
    '<h3>Optional Topics</h3>' + li(['Seventh chords and progressions by ear', 'Harmonic dictation',
                                     'Keyboard skills']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'A sight-singing anthology (Ottman and Rogers, <em>Music for Sight Singing</em>, is widely used) and a '
        'dictation workbook, as the syllabus specifies.',
        a(TEORIA, 'teor&iacute;a') + ' and ' + a('https://www.musictheory.net/exercises', 'musictheory.net '
                                                                                         'exercises') +
        ', free interval, chord and dictation drills.',
        a(OMT, 'Open Music Theory') + ', a free textbook for the written theory this course goes with.',
        'A keyboard or piano app for checking pitches while practising.',
    ]) +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'Catalogue entries: ' + a(USF % '1241', 'USF') + ', ' + a(PBSC % 'mut1241l', 'Palm Beach State (MUT1241L)') +
        ', ' + a(NWF % 'MUT1241', 'Northwest Florida State') + ', ' + a(GCSC, 'Gulf Coast') + ', ' +
        a(SSC % 'mut1241', 'Seminole State') + ', ' + a(IRSC % 'mut-1241', 'Indian River') + '; Miami Dade&rsquo;s ' +
        a(MDC3, 'competencies') + '.',
        'The same course under other numbers: Palm Beach State and Hillsborough number it MUT1241L; Daytona State '
        'teaches ' + c('MUT1241C') + ' with keyboard harmony and analysis built in (' + a(DSC, 'catalogue') + '). The '
        'next semester is ' + c('MUT1242') + '.',
        'Free practice: ' + a(TEORIA, 'teor&iacute;a') + ', ' + a(MTN, 'musictheory.net') + '.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Taken with written theory</h3>'
    '<p>MUT1111 is a corequisite at Northwest Florida State, Gulf Coast, Palm Beach State and Miami Dade (USF lists it '
    'as a co-prerequisite with a C&minus; or better), and the same placement test or ' + c('MUT1001') + ' applies '
    'where the college tests theory. &#9888; Indian River is an exception: its MUT 1241 lists its own aural courses, '
    'MUT 1221 and MUT 1222, as prerequisites, so check its sequence.</p>' +
    SEQUENCE.replace('a year behind', 'a year behind in both theory and ear training') +
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Hours'], [
        ['Gulf Coast State College', 'Ear Training and Sight Singing I', '1', '2 lecture hours a week'],
        ['Miami Dade College', 'Sightsinging and Ear Training', 'not stated in the statewide record', 'competencies '
                                                                                                      'list 1 credit '
                                                                                                      'and appear to '
                                                                                                      'show 2 hours'],
        ['Palm Beach State College', 'Ear Training &amp; Sight Singing I (as MUT1241L)', '1', '&mdash;'],
        ['Seminole State College', 'Sightsinging and Ear Training I', '1 (its catalogue)', 'fall'],
        ['the other carriers', 'Broward, Chipola, Central Florida, Eastern Florida State, Florida A&amp;M, FAU, FGCU, '
                               'FSCJ, Florida State, Florida SouthWestern, Indian River State, Northwest Florida State, '
                               'Polk State, St. Petersburg, UNF, USF', '1', '&mdash;'],
    ]) +
    '<p>Gulf Coast publishes 2 hours a week for its 1 credit; the guide uses 30 contact hours. Aural skills classes '
    'are small and drill-based; most of the work is daily practice outside class.</p>'
    '<h2>AI Integration (Optional)</h2>'
    '<p>Ear training is built by practice, and the useful technology is drill software with immediate feedback '
    '(the free sites above, or the programs your college licenses). General AI chat assistants add little here: they '
    'cannot hear you sing, and dictation and sight-singing are assessed live. Use them, if at all, to explain a '
    'concept; follow your instructor&rsquo;s policy.</p>'
)
write('MUT1241', {
    'title': 'Sight Singing and Ear Training I',
    'html_content': mut1241,
    'credits': 1,
    'contact_hours': 30,
    'prerequisites': (
        'Music Theory I (MUT1111) taken alongside it: a corequisite at most colleges (USF: co-prerequisite, C- or '
        'better, permit required). Where the college gives a theory placement test, the same test or MUT1001 '
        'applies. Indian River lists its own aural courses MUT 1221 and 1222 first. A state common prerequisite for '
        'music degrees.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Eighteen Florida public institutions at 1 credit (Miami Dade\'s credit not in the statewide '
                   'record), under several titles: Aural Skills I, Aural Theory I, Ear Training I.',
        'hours_source': 'mixed',
        'derived_contact_hours': 30,
        'derivation': 'Gulf Coast publishes 2 lecture hours a week for 1 credit.',
        'offerings': [
            off('BC', 'Broward College', 'Ear Training & Sight Singing I', 1),
            off('CC', 'Chipola College', 'Sight Singing and Ear Training I', 1),
            off('CF', 'College of Central Florida', 'Sightsinging and Eartraining I', 1),
            off('EFSC', 'Eastern Florida State College', 'Sight-Singing and Aural Skills 1', 1),
            off('FAMU', 'Florida A&M University', 'Sight Singing and Ear Training I', 1),
            off('FAU', 'Florida Atlantic University', 'Sight Singing and Ear Training I', 1),
            off('FGCU', 'Florida Gulf Coast University', 'Aural Skills I', 1),
            off('FSCJ', 'Florida State College at Jacksonville', 'Sight Singing/Ear Training I', 1),
            off('FSU', 'Florida State University', 'Sight Singing and Ear Training', 1),
            off('FSWSC', 'Florida SouthWestern State College', 'Sight Singing & Ear Training I', 1),
            off('GCSC', 'Gulf Coast State College', 'Ear Training and Sight Singing I', 1, '2 lecture hours a week.',
                30),
            off('IRSC', 'Indian River State College', 'Sightsinging and Ear Training I', 1,
                'Prerequisites MUT 1221, MUT 1222.'),
            off('MDC', 'Miami Dade College', 'Sightsinging and Ear Training', None,
                'Credit not in the statewide record; competencies list 1 credit.'),
            off('NWFSC', 'Northwest Florida State College', 'Ear Training and Sight Singing 1', 1),
            off('PSC', 'Polk State College', 'Ear Training I', 1),
            off('SPC', 'St. Petersburg College', 'Aural Theory I', 1),
            off('UNF', 'University of North Florida', 'Aural Theory I', 1),
            off('USF', 'University of South Florida', 'Aural Skills I', 1, 'Co-prerequisite MUT 1111; permit required.'),
        ],
    },
})
