# -*- coding: utf-8 -*-
"""Batch 262: CHM1045 and CHM1046 General Chemistry I and II (lecture forms).

    python scratchpad/b262_chm.py      (run from Tools/)

Sources read 2026-12-01 (research pass):
  palmbeachstate.smartcatalogiq.com .../chm-chemistry/1000/chm1045 and chm1046 (2026-27)
  pensacolastate.smartcatalogiq.com/en/2025-2026/.../chm-chemistry/1000/chm-1045 and chm-1046
  irsc.smartcatalogiq.com/en/2025-2026/.../chm-chemistry/1000/chm-1045 and chm-1046
  www.mdc.edu/asa/documents/competencies/pdf/CHM1045 ... and CHM1046 ... (Fall 2025)
  www.gulfcoast.edu/catalog/current/courses/chm/index.pdf (2026-27)
  www.chipola.edu/chm1045c/CHM-1045C.pdf (2023-24) and chipola.edu/archived-course-syllabi/chm1046
  catalog.fiu.edu/courses/0128861 and 0128941; academic-guide.fsu.edu/academic-map/Chemistry
  Rule 6A-14.0303 F.A.C. (Cornell LII): CHM X045 is a natural-science GE core option.
  SCNS flat file (cached): 16 public carriers each; REVIEW_QUEUE item 107 (two numbering families).
"""
import sys

sys.path.insert(0, 'scratchpad')
from b262_common import li, ul, table, a, c, write, off, GE_RULE, OSX_CHEM  # noqa: E402

PBSC = 'https://palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/chm-chemistry/1000/%s'
PESC = 'https://pensacolastate.smartcatalogiq.com/en/2025-2026/catalog/courses/chm-chemistry/1000/%s'
IRSC = 'https://irsc.smartcatalogiq.com/en/2025-2026/catalog/courses/chm-chemistry/1000/%s'
MDC1 = ('https://www.mdc.edu/asa/documents/competencies/pdf/'
        'CHM1045%20General%20Chemistry%20and%20Qualitative%20Analysis.pdf')
MDC2 = 'https://www.mdc.edu/asa/documents/competencies/pdf/CHM1046%20General%20Chemistry%20and%20Quality%20Analysis.pdf'
GCSC = 'https://www.gulfcoast.edu/catalog/current/courses/chm/index.pdf'
CHIP1 = 'https://www.chipola.edu/chm1045c/CHM-1045C.pdf'
CHIP2 = 'https://chipola.edu/archived-course-syllabi/chm1046'
FIU1 = 'https://catalog.fiu.edu/courses/0128861'
FIU2 = 'https://catalog.fiu.edu/courses/0128941'
FSU_MAP = 'https://academic-guide.fsu.edu/academic-map/Chemistry'

STATE_DESC = ('&ldquo;This course is designed for students pursuing careers in the sciences or who need a more '
              'rigorous presentation of chemical concepts than is offered in an introductory course&rdquo;')

FAMILIES = (
    '<h3>&#9888; Florida numbers general chemistry two ways, and no institution uses both</h3>'
    '<p>This is the most useful thing on this page for a student who is transferring, dual-enrolled or looking the '
    'course up in a catalogue. Florida&rsquo;s public colleges and universities divide almost evenly between two '
    'numbers for the same sequence:</p>' +
    table(['Family', 'Who uses it'], [
        [c('CHM1045') + ' / ' + c('CHM1046') + ' (or the integrated ' + c('CHM1045C') + ' / ' + c('CHM1046C') + ')',
         'Broward, Chipola, Daytona State, Eastern Florida State, Florida A&amp;M, Florida Gulf Coast, Florida Keys, '
         'Florida State, FIU, Gulf Coast, Indian River State, Miami Dade, North Florida, Northwest Florida State, Palm '
         'Beach State, Pensacola State, Polk State, St. Johns River State, Tallahassee State and Valencia'],
        [c('CHM2045') + ' / ' + c('CHM2046') + ' (or ' + c('CHM2045C') + ' / ' + c('CHM2046C') + ')',
         'Central Florida, FAU, Florida Gateway, Florida Polytechnic, FSCJ, Florida SouthWestern, Hillsborough, '
         'Lake-Sumter, New College, Pasco-Hernando, State College of Florida, Santa Fe, South Florida State, St. '
         'Petersburg, Seminole State, UCF, UF, UNF, USF and UWF'],
    ]) +
    '<p><strong>It is one course.</strong> Under the Statewide Course Numbering System the first digit is not part of '
    'the equivalence: courses with the same prefix and the same last three digits are the same course, so CHM1045 at '
    'one school and CHM2045 at another transfer as each other. The state rule on the general education core writes '
    'the course as &ldquo;CHM X045&rdquo; for this reason (' + a(GE_RULE, 'Rule 6A-14.0303, F.A.C.') + '). The trap '
    'is practical: the other number simply does not exist at your school, so a student searching a catalogue or a '
    'degree audit for it finds nothing. Look up which family your institution uses first.</p>')

PACKAGING = (
    '<h3>Lecture plus laboratory, or one combined course</h3>'
    '<p>CHM1045 and CHM1046 are the 3-credit lectures. Their laboratories are separate 1-credit courses, ' +
    c('CHM1045L') + ' and ' + c('CHM1046L') + ', and every carrier whose catalogue was read lists the laboratory as a '
    'corequisite. Daytona State, Northwest Florida State, Polk State and Valencia teach the combined 4-credit ' +
    c('CHM1045C') + '/' + c('CHM1046C') + ' instead. Lecture plus laboratory completes exactly as the combined course '
    'does, and both transfer. The one thing to get right is registration: where the course is split, enrol in both '
    'halves. Palm Beach State adds that a student may not withdraw from the lecture and stay in the laboratory, and '
    'FIU that concurrent registration in both is required.</p>')

CHEM_AI = (
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI assistants are good at explaining a concept a second way (why a buffer resists a change in pH, what an '
    'equilibrium constant means), at generating practice problems, and at checking the steps of a stoichiometry '
    'calculation you have already done. They are unreliable at exactly what general chemistry grades: they slip on '
    'significant figures, unit conversions and signs, balance equations wrongly with confidence, and will produce a '
    'plausible but wrong Lewis structure or oxidation state. Treat an AI answer as a claim to check with dimensional '
    'analysis and your textbook. Online homework and examinations are usually closed to AI; follow your '
    'instructor&rsquo;s policy, and remember that the laboratory reports must report your own data.</p>')

RESOURCES = ul([
    a(OSX_CHEM, 'OpenStax <em>Chemistry 2e</em>') + ', a free, peer-reviewed textbook that covers both semesters and '
    'is used for zero-cost sections at several Florida colleges (Chipola&rsquo;s syllabus says no textbook purchase is '
    'required).',
    'Commercial texts in wide use: Brown, LeMay et al., <em>Chemistry: The Central Science</em>; Tro, '
    '<em>Chemistry: A Molecular Approach</em>; Zumdahl, <em>Chemistry</em>; Silberberg, <em>Chemistry</em>. Online '
    'homework (Mastering, ALEKS, Sapling, OWL) is often a separate purchase.',
    'A scientific (non-graphing) calculator; many instructors bar graphing calculators and phones in examinations.',
    'A periodic table and a table of constants of the kind your instructor allows in examinations.',
])

CAREERS = ul([
    'Engineering: required by every ABET-accredited engineering programme in Florida as part of the state common '
    'prerequisites; chemical, environmental, materials and biomedical engineering lean on it hardest.',
    'Chemists, biochemists and materials scientists (SOC 19-2031, 19-1021, 19-2032); chemical and laboratory '
    'technicians (19-4031, 19-4021).',
    'Health professions: medicine, dentistry, pharmacy, veterinary medicine and physician assistant programmes '
    'require the two-semester majors sequence with laboratory; many nursing and allied-health programmes accept a '
    'one-term chemistry instead, so check the programme&rsquo;s list.',
    'Environmental science, geology, marine science and agricultural science.',
    'Secondary science teaching (chemistry and physical science certification).',
])

# ---------------------------------------------------------------------------------------------------- CHM1045
chm1045 = (
    '<h2>Course Description</h2>'
    '<p><strong>CHM1045 General Chemistry I</strong> is the first semester of the majors-level general chemistry '
    'sequence, the lecture without its laboratory. Sixteen Florida public institutions carry it under this number. '
    'The statewide description, printed by Pensacola State, Indian River, Palm Beach State, Miami Dade, Gulf Coast '
    'and FIU, says it is ' + STATE_DESC + ', and goes on to atomic theory, electronic and molecular structure, '
    'measurement, stoichiometry, bonding, periodicity and the properties of gases.</p>'
    '<p>It is the same course as ' + c('CHM2045') + ', which the other half of Florida&rsquo;s institutions use '
    '(see Special Information). It is on the state&rsquo;s General Education core list for the natural sciences '
    '(&ldquo;CHM X045 General Chemistry I&rdquo;, ' + a(GE_RULE, 'Rule 6A-14.0303') + '), and Pensacola State notes '
    'that it meets the A.A. General Education Core natural science (physical science) requirement.</p>'
    '<p>Miami Dade&rsquo;s course competencies (' + a(MDC1, 'Fall 2025') + ') give a fair picture of what the '
    'semester covers everywhere: units and measurement; matter; the periodic table; electronic structure; bonding, '
    'including VSEPR, valence bond and molecular orbital theory; compositional and reaction stoichiometry; solutions; '
    'nomenclature; reactions, including net ionic and redox equations; gases; acids and bases; and thermochemistry '
    'with Hess&rsquo;s law. The continuation is ' + c('CHM1046') + '.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>A student who completes CHM1045 should be able to:</p>' + li([
        'Use SI units, dimensional analysis and significant figures correctly in calculation.',
        'Name inorganic compounds and write formulas from names.',
        'Carry out compositional and reaction stoichiometry, including empirical formulas, limiting reactant and '
        'percent yield.',
        'Write balanced molecular, complete ionic and net ionic equations for precipitation, acid&ndash;base and '
        'redox reactions, and assign oxidation numbers.',
        'Calculate solution concentrations and carry out dilution and titration stoichiometry.',
        'Describe electronic structure (quantum numbers, orbitals, electron configurations) and relate it to '
        'periodic trends.',
        'Draw Lewis structures and predict molecular geometry and polarity with VSEPR theory; describe '
        'hybridisation.',
        'Apply the gas laws, the ideal gas equation and kinetic molecular theory.',
        'Apply thermochemistry: enthalpy, calorimetry and Hess&rsquo;s law.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>Covered at some institutions or by some instructors:</p>' + li([
        'Describe molecular orbital theory for diatomic molecules (listed in Miami Dade&rsquo;s competencies).',
        'Describe intermolecular forces and the properties of liquids and solids (Chipola places liquids and solids '
        'in the first semester; most colleges place them in the second).',
        'Introduce acid&ndash;base definitions and pH ahead of the equilibrium treatment in CHM1046.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Matter, measurement, units and significant figures',
        'Atoms, molecules and ions; nomenclature',
        'The mole, stoichiometry and chemical formulas',
        'Reactions in aqueous solution: precipitation, acid&ndash;base and redox',
        'Solution concentration and titration',
        'Thermochemistry',
        'Electronic structure of atoms and periodic properties',
        'Chemical bonding, Lewis structures, VSEPR and hybridisation',
        'Gases',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'Molecular orbital theory', 'Intermolecular forces, liquids and solids', 'Introductory acids and bases']) +
    '<h2>Resources &amp; Tools</h2>' + RESOURCES +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'Catalogue entries: ' + a(PBSC % 'chm1045', 'Palm Beach State') + ', ' + a(PESC % 'chm-1045', 'Pensacola State') +
        ', ' + a(IRSC % 'chm-1045', 'Indian River') + ', ' + a(FIU1, 'FIU') + ', ' + a(GCSC, 'Gulf Coast (PDF)') +
        '; Miami Dade&rsquo;s ' + a(MDC1, 'course competencies') + '.',
        'The same course under other numbers: ' + c('CHM2045') + ' and the integrated ' + c('CHM1045C') + ' and ' +
        c('CHM2045C') + '. Its laboratory is ' + c('CHM1045L') + '; the next semester is ' + c('CHM1046') + '.',
        'Free open material: ' + a(OSX_CHEM, 'OpenStax Chemistry 2e') + '.',
    ]) +
    '<h2>Special Information</h2>' + FAMILIES + PACKAGING +
    '<h3>Prerequisites differ by institution</h3>'
    '<p>There is no statewide prerequisite. What the carriers publish ranges from a mathematics placement to a '
    'preparatory chemistry course:</p>' +
    table(['Institution', 'Title', 'Credits', 'Prerequisite and corequisite (as published)'], [
        ['Palm Beach State College', 'General Chemistry 1 (AA)', '3', 'Corequisites CHM1045L and MAC1105 (C or '
                                                                      'higher) &mdash; college algebra alongside, not '
                                                                      'before'],
        ['Pensacola State College', 'General Chemistry I', '3', 'Math placement or MAT 1033 (C or better); '
                                                                'corequisite CHM 1045L'],
        ['Indian River State College', 'General Chemistry I', '3', 'MAT 1033 (C or higher) or placement; '
                                                                   'corequisite CHM 1045L'],
        ['Miami Dade College', 'General Chemistry and Qualitative Analysis', '3', 'CHM1025 or a passing score on the '
                                                                                   'chemistry placement (CART) exam, '
                                                                                   'and MAC1105; corequisite CHM1045L'],
        ['Gulf Coast State College', 'General Chemistry', '3', 'CHM1025 (C) or its exemption exam, and MAC1105; '
                                                               'corequisites CHM1045L and MAC1140; 3 hours a week'],
        ['Chipola College', 'General Chemistry I', '4', 'MAC 1140 eligibility; CHM 1030 or one credit of high '
                                                        'school chemistry preferred. Its 2023&ndash;24 syllabus is for '
                                                        'a CHM 1045C with three hours of lecture and two of laboratory '
                                                        'a week, which is why the state records 4 credits'],
        ['FIU', 'General Chemistry I', '3', 'concurrent registration in lecture and laboratory required'],
        ['Florida State University', 'General Chemistry I', '3', 'its chemistry map pairs the lecture with its lab '
                                                                  'and expects C&minus; or better in each, with '
                                                                  'MAC1105 in the same term'],
    ]) +
    '<p><strong>Fifteen of the sixteen carry it at 3 credits; Chipola at 4.</strong> The others (Broward, Eastern '
    'Florida State, Florida A&amp;M, Florida Gulf Coast, Florida Keys, North Florida, St. Johns River State and '
    'Tallahassee State) also carry it at 3. Gulf Coast publishes 3 hours a week; the guide uses 45 contact hours.</p>'
    '<p>&#9888; If you have not taken chemistry in high school, check whether your college expects a preparatory '
    'course first (' + c('CHM1025') + ' at Miami Dade and Gulf Coast). Students who skip it without the background '
    'are the ones who most often repeat this course.</p>'
    '<h3>General education and dual enrolment</h3>'
    '<p>CHM1045 is a General Education core option in the natural sciences, so it satisfies that core area at any '
    'Florida public institution. Whether a programme&rsquo;s &ldquo;science with laboratory&rdquo; requirement is met '
    'is a programme rule: take the laboratory. SCNS records <strong>elective</strong> high-school credit for the first '
    'semester of this sequence and <strong>science</strong> credit for the second, so a dual-enrolled student should '
    'confirm with the school counsellor which requirement it fills.</p>'
    '<h3>Workload</h3>'
    '<p>General chemistry is a demanding course and one of the most repeated in the state. Plan 6&ndash;10 hours a '
    'week outside class, most of it working problems. The algebra must be fluent before the term starts: unit '
    'conversions, scientific notation, logarithms (needed in the second semester) and rearranging equations.</p>' +
    CHEM_AI
)
write('CHM1045', {
    'title': 'General Chemistry I',
    'html_content': chm1045,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'No statewide prerequisite. Carriers require college algebra (MAC1105) before or alongside, or a math '
        'placement or MAT 1033 (Pensacola State, Indian River); Miami Dade and Gulf Coast also require CHM1025 or a '
        'chemistry placement exam. The 1-credit laboratory CHM1045L is a corequisite everywhere the catalogue was '
        'read: enrol in both. Same course as CHM2045 (Florida uses both numbers; no school uses both). Majors-level: '
        'not the one-term general-education chemistry.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Sixteen Florida public institutions; 3 credits at fifteen, 4 at Chipola (lab included). Same '
                   'course as CHM2045. GE core (CHM X045).',
        'hours_source': 'mixed',
        'derived_contact_hours': 45,
        'derivation': 'Gulf Coast publishes 3 hours a week; 45 for a 3-credit lecture.',
        'offerings': [
            off('BC', 'Broward College', 'General Chemistry I', 3),
            off('CC', 'Chipola College', 'General Chemistry I', 4,
                'Syllabus (2023-24) is CHM 1045C: 3 lecture + 2 laboratory hours a week.'),
            off('CFK', 'The College of the Florida Keys', 'General Chemistry I', 3),
            off('EFSC', 'Eastern Florida State College', 'General Chemistry 1', 3),
            off('FAMU', 'Florida A&M University', 'General Chemistry I', 3),
            off('FGCU', 'Florida Gulf Coast University', 'General Chemistry I', 3),
            off('FIU', 'Florida International University', 'General Chemistry I', 3,
                'Concurrent registration in lecture and laboratory required.'),
            off('FSU', 'Florida State University', 'General Chemistry I', 3, 'C- or better expected in the major map.'),
            off('GCSC', 'Gulf Coast State College', 'General Chemistry', 3,
                'Prereq CHM1025 or exemption exam and MAC1105; coreq CHM1045L and MAC1140.', 45),
            off('IRSC', 'Indian River State College', 'General Chemistry I', 3, 'Prereq MAT 1033 or placement.'),
            off('MDC', 'Miami Dade College', 'General Chemistry and Qualitative Analysis', 3,
                'Prereq CHM1025 or CART exam, and MAC1105.'),
            off('NFC', 'North Florida College', 'General Chemistry I', 3),
            off('PBSC', 'Palm Beach State College', 'General Chemistry 1', 3, 'MAC1105 is a corequisite.'),
            off('PESC', 'Pensacola State College', 'General Chemistry I', 3, 'Fall, spring, summer.'),
            off('SJRSC', 'St. Johns River State College', 'General Chemistry I', 3),
            off('TSC', 'Tallahassee State College', 'General Chemistry I', 3),
        ],
    },
})

# ---------------------------------------------------------------------------------------------------- CHM1046
chm1046 = (
    '<h2>Course Description</h2>'
    '<p><strong>CHM1046 General Chemistry II</strong> is the second semester of the majors-level general chemistry '
    'sequence, the lecture without its laboratory, and continues ' + c('CHM1045') + '. Sixteen Florida public '
    'institutions carry it under this number. The carriers agree on its core: thermodynamics, kinetics, equilibrium '
    'and electrochemistry. In their words:</p>' + ul([
        '<strong>Palm Beach State:</strong> &ldquo;solutions; thermodynamics; electrolytic solutions; rates of '
        'reactions and chemical kinetics; chemical equilibrium; electrochemistry; descriptive chemistry&rdquo; (' +
        a(PBSC % 'chm1046', 'catalogue') + ').',
        '<strong>Pensacola State:</strong> &ldquo;physical states of matter; the nature and physical properties of '
        'solutions, acids and bases; &hellip; kinetics; chemical equilibrium; thermodynamics; electrochemistry; '
        'coordination compounds; and nuclear chemistry&rdquo; (' + a(PESC % 'chm-1046', 'catalogue') + ').',
        '<strong>Miami Dade:</strong> &ldquo;thermodynamics, kinetics, solutions equilibria including acids, bases, '
        'and other ionic equilibria, and electrochemistry&rdquo; (' + a(MDC2, 'competencies, Fall 2025') + ').',
        '<strong>Gulf Coast</strong>, which titles it <em>General Chemistry and Qualitative Analysis</em>: solids, '
        'liquids, gases, colligative properties, kinetics, gaseous equilibria, nuclear chemistry, weak electrolyte '
        'and solubility equilibria, entropy, free energy and electrochemistry (' + a(GCSC, 'catalogue PDF') + ').',
    ]) +
    '<p>It is the same course as ' + c('CHM2046') + ' (see Special Information). It is not itself on the General '
    'Education core list, but the state rule counts a natural science course whose immediate prerequisite is a core '
    'option as completing the natural science core (' + a(GE_RULE, 'Rule 6A-14.0303') + '), so a student who '
    'finishes it has met that area.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>A student who completes CHM1046 should be able to:</p>' + li([
        'Relate intermolecular forces to the properties of liquids and solids, and read phase diagrams.',
        'Calculate solution concentrations and colligative properties.',
        'Determine rate laws from data, use integrated rate laws and half-lives, and relate rate to mechanism and '
        'activation energy.',
        'Write equilibrium expressions, calculate equilibrium constants and concentrations, and apply Le '
        'Ch&acirc;telier&rsquo;s principle.',
        'Apply acid&ndash;base equilibria: pH, weak acids and bases, salts, buffers and titration curves.',
        'Apply solubility equilibria (Ksp) and predict precipitation.',
        'Apply the laws of thermodynamics: entropy, Gibbs free energy and its relation to the equilibrium '
        'constant and spontaneity.',
        'Balance redox equations, analyse galvanic and electrolytic cells, and relate cell potential to free energy '
        'and concentration (the Nernst equation).',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>Covered at some institutions or by some instructors:</p>' + li([
        'Describe nuclear reactions, radioactive decay and its kinetics (Pensacola State, Chipola, Miami Dade).',
        'Describe coordination compounds and transition-metal chemistry (Pensacola State).',
        'Apply descriptive chemistry of the main-group elements (Palm Beach State).',
        'Carry out qualitative analysis of ions, where the title says so (Gulf Coast, Miami Dade); in practice the '
        'separation scheme is usually done in the laboratory course.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Intermolecular forces, liquids and solids', 'Solutions and colligative properties', 'Chemical kinetics',
        'Chemical equilibrium', 'Acids, bases and buffers', 'Solubility equilibria', 'Thermodynamics: entropy and '
        'free energy', 'Electrochemistry',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'Nuclear chemistry', 'Coordination compounds', 'Descriptive main-group chemistry',
        'Qualitative analysis']) +
    '<h2>Resources &amp; Tools</h2>' + RESOURCES +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'Catalogue entries: ' + a(PBSC % 'chm1046', 'Palm Beach State') + ', ' + a(PESC % 'chm-1046', 'Pensacola State') +
        ', ' + a(IRSC % 'chm-1046', 'Indian River') + ', ' + a(FIU2, 'FIU') + ', ' + a(CHIP2, 'Chipola') + ', ' +
        a(GCSC, 'Gulf Coast (PDF)') + '; Miami Dade&rsquo;s ' + a(MDC2, 'course competencies') + '.',
        'The same course under other numbers: ' + c('CHM2046') + ' and the integrated ' + c('CHM1046C') + ' and ' +
        c('CHM2046C') + '. Its laboratory is ' + c('CHM1046L') + '. The course after it for most science majors is '
        'organic chemistry, ' + c('CHM2210') + '.',
        'Free open material: ' + a(OSX_CHEM, 'OpenStax Chemistry 2e') + '.',
    ]) +
    '<h2>Special Information</h2>' + FAMILIES +
    '<p>&#9888; <strong>Finish the sequence at one institution if you can.</strong> The statewide record for the '
    'second course carries the title <em>General Chem II (Last Course in Sequence)</em>: the two semesters divide the '
    'topics differently at different schools (liquids, solids and solutions sit in the first semester at some and the '
    'second at others), so a student who changes school between them can miss a topic or repeat one. Santa Fe College '
    'shows the point: it uses ' + c('CHM2045') + ' for the first course and records CHM1046 as <em>General Chemistry '
    'III</em> at 4 credits, so read its catalogue before assuming a match.</p>' + PACKAGING +
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Prerequisite and corequisite (as published)'], [
        ['Palm Beach State College', 'General Chemistry 2 (AA)', '3', 'CHM1045 and CHM1045L, and MAC1105 (C or '
                                                                      'higher); corequisite CHM1046L'],
        ['Pensacola State College', 'General Chemistry II', '3', 'CHM 1045 (C or better); corequisite CHM 1046L'],
        ['Indian River State College', 'General Chemistry II', '3', 'CHM 1045 and CHM 1045L (C or higher); '
                                                                    'corequisite CHM 1046L'],
        ['Gulf Coast State College', 'General Chemistry and Qualitative Analysis', '3', 'MAC1140 and CHM1045 (C); '
                                                                                         'corequisite CHM1046L; 3 '
                                                                                         'hours a week; spring and '
                                                                                         'summer'],
        ['Chipola College', 'General Chemistry II', '4 (state record)', 'CHM 1045 (C or better); CHM 1046L taken '
                                                                         'concurrently. Its own course page lists 3 '
                                                                         'credit hours'],
        ['Florida State University', 'General Chemistry II', '3', 'its chemistry map expects C&minus; or better in '
                                                                   'CHM1045 and its lab'],
        ['Santa Fe College', 'General Chemistry III', '4', 'not read; first course is CHM2045'],
    ]) +
    '<p><strong>Fourteen of the sixteen carry it at 3 credits; the state records Chipola and Santa Fe at 4.</strong> '
    'Broward, Eastern Florida State, Florida A&amp;M, Florida Gulf Coast, FIU, Miami Dade, North Florida, St. Johns '
    'River State and Tallahassee State carry it at 3. The College of the Florida Keys carries CHM1045 but not '
    'CHM1046. Gulf Coast publishes 3 hours a week; the guide uses 45 contact hours.</p>'
    '<h3>Dual enrolment</h3>'
    '<p>SCNS records <strong>science</strong> high-school credit for this second semester (the first semester '
    'records elective credit). Confirm with the school counsellor.</p>'
    '<h3>Workload</h3>'
    '<p>Most students find the second semester harder than the first: equilibrium and acid&ndash;base problems '
    'build on each other and on logarithms. Plan 6&ndash;10 hours a week outside class. A grade of C or better in '
    'CHM1045 is the usual gate, and a weak C is a warning worth acting on before the term starts.</p>' + CHEM_AI
)
write('CHM1046', {
    'title': 'General Chemistry II',
    'html_content': chm1046,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'CHM1045 (or CHM2045) with a grade of C or better, usually with its laboratory CHM1045L; Palm Beach State '
        'also requires MAC1105 and Gulf Coast MAC1140. The 1-credit laboratory CHM1046L is a corequisite: enrol in '
        'both. Same course as CHM2046 (Florida uses both numbers; no school uses both). Finish the two semesters at '
        'one institution where you can, since schools divide the topics differently.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Sixteen Florida public institutions; 3 credits at fourteen, 4 recorded for Chipola and Santa Fe '
                   '(Santa Fe titles it General Chemistry III). Same course as CHM2046.',
        'hours_source': 'mixed',
        'derived_contact_hours': 45,
        'derivation': 'Gulf Coast publishes 3 hours a week; 45 for a 3-credit lecture.',
        'offerings': [
            off('BC', 'Broward College', 'General Chemistry II', 3),
            off('CC', 'Chipola College', 'General Chemistry II', 4, 'Chipola\'s own course page lists 3 credit hours.'),
            off('EFSC', 'Eastern Florida State College', 'General Chemistry 2', 3),
            off('FAMU', 'Florida A&M University', 'General Chemistry II', 3),
            off('FGCU', 'Florida Gulf Coast University', 'General Chemistry II', 3),
            off('FIU', 'Florida International University', 'General Chemistry II', 3),
            off('FSU', 'Florida State University', 'General Chemistry II', 3),
            off('GCSC', 'Gulf Coast State College', 'General Chemistry and Qualitative Analysis', 3,
                'Prereq MAC1140 and CHM1045 (C); spring and summer.', 45),
            off('IRSC', 'Indian River State College', 'General Chemistry II', 3),
            off('MDC', 'Miami Dade College', 'General Chemistry and Qualitative Analysis', 3),
            off('NFC', 'North Florida College', 'General Chemistry II', 3),
            off('PBSC', 'Palm Beach State College', 'General Chemistry 2', 3, 'Also requires MAC1105.'),
            off('PESC', 'Pensacola State College', 'General Chemistry II', 3),
            off('SFC', 'Santa Fe College', 'General Chemistry III', 4, 'Santa Fe uses CHM2045 for the first course.'),
            off('SJRSC', 'St. Johns River State College', 'General Chemistry II', 3),
            off('TSC', 'Tallahassee State College', 'General Chemistry II', 3),
        ],
    },
})
