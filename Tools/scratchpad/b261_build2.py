# -*- coding: utf-8 -*-
"""Batch 261, part 2: requested guides PHY1053, PHY1054, PHY1053L, PHY1054L, PHY3101L.

    python scratchpad/b261_build2.py      (run from Tools/)

Sources (read 2026-11-30, b261_fetch.py):
  seminolestate.edu/catalog/courses/phy1053, phy1054, phy1053l, phy1054l    Seminole State (2026-27)
  irsc.smartcatalogiq.com/en/2025-2026/catalog/courses/phy-physics/1000/phy-1053, -1054, -1053l, -1054l
  pensacolastate.smartcatalogiq.com/en/2025-2026/catalog/courses/phy-physics/1000/phy-1053, ...
  phsc.smartcatalogiq.com/en/2024-2025/catalog-and-student-handbook/courses/phy-physics/1000/phy-1053, ...
  North Florida College 2026-27 catalogue PDF (scratchpad/b249/nfc_catalog.pdf, p. 252-253): hours a week
  SPC 2024-25 catalogue PDF (scratchpad/b260dl/spc.pdf): programme sheets pair PHY 1053 with PHY 1048L
  catalog.floridapoly.edu/preview_course_nopop.php?catoid=26&coid=13942   Florida Poly PHY 3101L (earlier edition)
  www.unf.edu/catalog/programs/ug/coas/COAS-BSAPHY.html                    UNF Physics B.S.
  catalog.famu.edu/preview_degree_planner.php?catoid=11&poid=3460          FAMU Physics B.S. planner
  SCNS flat file: carriers, credits, statewide titles (PHY X053 marked GE CORE).
  Outside links read: OpenStax College Physics 2e; PhET; MIT OCW 8.13-14 Junior Lab.
"""
import io
import json

SSC = 'https://www.seminolestate.edu/catalog/courses/%s'
IRSC = 'https://irsc.smartcatalogiq.com/en/2025-2026/catalog/courses/phy-physics/1000/%s'
PESC = 'https://pensacolastate.smartcatalogiq.com/en/2025-2026/catalog/courses/phy-physics/1000/%s'
PHSC = 'https://phsc.smartcatalogiq.com/en/2024-2025/catalog-and-student-handbook/courses/phy-physics/1000/%s'
FLPOLY = 'https://catalog.floridapoly.edu/preview_course_nopop.php?catoid=26&coid=13942'
UNF = 'https://www.unf.edu/catalog/programs/ug/coas/COAS-BSAPHY.html'
FAMU = 'https://catalog.famu.edu/preview_degree_planner.php?catoid=11&poid=3460&returnto=935'
OSX = 'https://openstax.org/books/college-physics-2e/pages/preface'
PHET = 'https://phet.colorado.edu/'
JLAB = 'https://ocw.mit.edu/courses/8-13-14-experimental-physics-i-ii-junior-lab-fall-2016-spring-2017/'


def li(items):
    return '<ul class="list-group list-group-flush">%s</ul>' % ''.join(
        '<li class="list-group-item">%s</li>' % i for i in items)


def ul(items):
    return '<ul>%s</ul>' % ''.join('<li>%s</li>' % i for i in items)


def table(head, rows):
    return ('<table class="table table-sm table-bordered"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (
        ''.join('<th>%s</th>' % h for h in head),
        ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows)))


def a(href, text):
    return '<a href="%s">%s</a>' % (href, text)


def c(cid, text=None):
    return a('/courses/%s' % cid, text or cid)


def write(cid, guide):
    with io.open('drafts/%s_guide.json' % cid, 'w', encoding='utf-8') as f:
        json.dump(guide, f, ensure_ascii=False, indent=2)
    print(cid, len(guide['html_content']), len(guide['prerequisites'] or ''))


def off(inst, name, title, credits, note='', hours=None):
    return {'institution': inst, 'institution_name': name, 'title': title, 'credits': credits,
            'contact_hours': hours, 'note': note}


STATE_DESC = ('&ldquo;This course is the first in a two-part series intended for non-physics majors, offering an '
              'algebra and trigonometry approach to topics such as kinematics, dynamics, energy, momentum, rotational '
              'motion, fluid dynamics, oscillatory motion, and waves. The course fosters analytical and critical '
              'thinking skills to promote a scientific understanding of the real world.&rdquo;')

WHICH = (
    '<h3>Algebra-based or calculus-based: choose before you enrol</h3>'
    '<p>Florida has two introductory physics sequences. The algebra-based one (' + c('PHY1053') + '/' +
    c('PHY1054') + ', also numbered ' + c('PHY2053') + '/' + c('PHY2054') + ' and, with the laboratory built in, ' +
    c('PHY1053C') + '/' + c('PHY1054C') + ') serves the health professions, the life sciences, architecture and '
    'technology programmes. Engineering, physics and most physical-science majors need the calculus-based ' +
    c('PHY2048') + '/' + c('PHY2049') + ' instead, and the algebra-based courses do not substitute for them. Check the '
    'state&rsquo;s common prerequisites for your intended major, and the admission requirements of any '
    'professional school, before choosing.</p>'
    '<h3>Numbering</h3>'
    '<p>Under Florida&rsquo;s Statewide Course Numbering System, courses with the same prefix and the same last three '
    'digits are equivalent, whatever the first digit: PHY1053 at a college and PHY2053 at a university are the same '
    'course for transfer. A C suffix (PHY1053C) combines the lecture and its laboratory in one course; an L suffix is '
    'the laboratory on its own.</p>')

PHYS_AI = (
    '<h2>AI Integration (Optional)</h2>'
    '<p>General-purpose AI assistants are useful here for explaining a concept another way, checking units, or '
    'walking through a worked example you have already attempted. They are unreliable at the part the course '
    'grades: they drop signs and vector components, mix up radians and degrees, and give a confident answer to the '
    'wrong problem. Draw the diagram and set up the equations yourself, and check any AI answer against units, '
    'limiting cases and the textbook. Free simulations such as ' + a(PHET, 'PhET') + ' are a better aid to intuition. '
    'Use of AI on graded work follows your instructor&rsquo;s policy.</p>')

LAB_AI = (
    '<h2>AI Integration (Optional)</h2>'
    '<p>An AI assistant can help you set up a spreadsheet, check an uncertainty calculation or tidy the wording of a '
    'report. It cannot take your data, and it will happily invent plausible numbers, &ldquo;expected&rdquo; values '
    'and conclusions that your measurements do not support. A lab report must report what you measured. Use of AI '
    'on lab reports follows your instructor&rsquo;s policy.</p>')

# ---------------------------------------------------------------------------------------------------- PHY1053
phy1053 = (
    '<h2>Course Description</h2>'
    '<p><strong>PHY1053 General Physics I</strong> is the first semester of Florida&rsquo;s algebra-based '
    '(non-calculus) introductory physics sequence, the lecture without its laboratory. Seven Florida College System '
    'institutions offer it under this number, all at 3 credits. It is on the state&rsquo;s <strong>General Education '
    'core</strong> list for the natural sciences, and Seminole State, Indian River, Pensacola State, Pasco-Hernando '
    'and North Florida all publish the same statewide description:</p>'
    '<blockquote><em>' + STATE_DESC + '</em></blockquote>'
    '<p>Expect measurement and units; vectors; motion in one and two dimensions; Newton&rsquo;s laws and their '
    'applications; work, energy and power; momentum and collisions; rotational motion and equilibrium; fluids; '
    'oscillations and waves. Some colleges add heat and thermodynamics in this semester; North Florida College&rsquo;s '
    'laboratory, for example, includes heat and thermodynamics, and Pasco-Hernando&rsquo;s lists heat and sound.</p>'
    '<p>The laboratory is a separate 1-credit course, ' + c('PHY1053L') + ', usually a corequisite. '
    'St. Petersburg College has no PHY1053L; its programme sheets pair PHY 1053 with the laboratory PHY 1048L.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>A student who completes PHY1053 should be able to:</p>' + li([
        'Use SI units, dimensional analysis and significant figures correctly.',
        'Resolve vectors into components and add them graphically and with trigonometry.',
        'Solve problems in one- and two-dimensional kinematics, including free fall and projectile motion.',
        'Apply Newton&rsquo;s laws using free-body diagrams, including friction, tension, inclines and uniform '
        'circular motion.',
        'Apply the work&ndash;energy theorem and conservation of energy, and calculate power.',
        'Apply impulse and conservation of momentum to collisions.',
        'Solve problems in rotational kinematics and dynamics (torque, moment of inertia, angular momentum) and '
        'static equilibrium.',
        'Apply pressure, Pascal&rsquo;s and Archimedes&rsquo; principles, continuity and Bernoulli&rsquo;s equation '
        'to fluids.',
        'Describe simple harmonic motion, wave properties and sound.',
        'Reason from physical principles to explain everyday phenomena (the statewide description&rsquo;s '
        '&ldquo;scientific understanding of the real world&rdquo;).',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>Covered at some colleges or in some sections:</p>' + li([
        'Apply Newton&rsquo;s law of gravitation to orbits.',
        'Describe elasticity: stress, strain and elastic moduli.',
        'Describe temperature, thermal expansion, heat transfer and calorimetry, and apply the first and second laws '
        'of thermodynamics.',
        'Apply mechanics to the human body and medical contexts (biomechanics, blood flow, ultrasound).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Measurement, units and vectors',
        'Kinematics in one and two dimensions',
        'Newton&rsquo;s laws and their applications',
        'Work, energy and power',
        'Momentum and collisions',
        'Rotational motion and static equilibrium',
        'Fluid statics and fluid dynamics',
        'Oscillations, waves and sound',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'Gravitation', 'Elasticity', 'Heat and thermodynamics', 'Physics of the human body']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        a(OSX, 'OpenStax <em>College Physics 2e</em>') + ', a free, peer-reviewed algebra-based textbook that '
        'covers this sequence.',
        'Commercial texts used for the sequence include Serway and Vuille, <em>College Physics</em>, and Cutnell and '
        'Johnson, <em>Physics</em>; check your section&rsquo;s listing, and whether an online homework code is '
        'required.',
        a(PHET, 'PhET Interactive Simulations') + ' (University of Colorado Boulder), free simulations of forces, '
        'energy, collisions and waves.',
        'A scientific calculator; many instructors do not allow graphing calculators in examinations.',
    ]) +
    '<h2>Career Pathways</h2>'
    '<p>The algebra-based sequence is a prerequisite or recommended course for many health and science '
    'programmes, among them:</p>' + ul([
        'Physicians, dentists, pharmacists and veterinarians (pre-professional study)',
        'Physical therapists and occupational therapists',
        'Radiologic technologists, sonographers and nuclear medicine technologists',
        'Architects and engineering and science technicians',
        'Secondary school science teachers',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'Catalogue entries: ' + a(SSC % 'phy1053', 'Seminole State') + ', ' + a(IRSC % 'phy-1053', 'Indian River') +
        ', ' + a(PESC % 'phy-1053', 'Pensacola State') + ', ' + a(PHSC % 'phy-1053', 'Pasco-Hernando') + '.',
        'The same course under other numbers: ' + c('PHY2053') + ' and, with the laboratory built in, ' +
        c('PHY1053C') + '. The next semester is ' + c('PHY1054') + '.',
        'Free open material: ' + a(OSX, 'OpenStax College Physics 2e') + ' and ' + a(PHET, 'PhET') + '.',
    ]) +
    '<h2>Special Information</h2>' + WHICH +
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Prerequisite (as published)'], [
        ['Indian River State College', 'College Physics I', '3', 'MAC 1114, MAC 1147 or MAC 2311 (C or higher); '
                                                                 'corequisite PHY 1053L'],
        ['North Florida College', 'General Physics I', '3', 'MAC 1114 or equivalent (C); corequisite PHY 1053L'],
        ['Pasco-Hernando State College', 'General Physics I', '3', 'MAC 1147 or MAC 1114 (C); corequisite '
                                                                   'PHY 1053L'],
        ['Pensacola State College', 'General Physics I', '3', 'MAC 1114, MAC 1147, PHY 1020 or PHY 1025; '
                                                              'corequisite PHY 1053L'],
        ['St. Johns River State College', 'General Physics I (also an Honors section)', '3', 'see catalogue'],
        ['St. Petersburg College', 'General Physics I', '3', 'see catalogue; lab is PHY 1048L'],
        ['Seminole State College of Florida', 'General Physics I', '3', 'MTB 1329 (C), or MAC 1114 or higher as a '
                                                                        'pre- or corequisite'],
    ]) +
    '<p><strong>All seven carry it at 3 credits.</strong> Pasco-Hernando publishes 45 class hours and North Florida 3 '
    'lecture hours a week; the guide uses 45.</p>' + PHYS_AI
)
write('PHY1053', {
    'title': 'General Physics I',
    'html_content': phy1053,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'Trigonometry or precalculus, commonly MAC 1114 or MAC 1147 with a grade of C or higher (IRSC, PHSC, NFC, '
        'Pensacola; Pensacola also accepts PHY 1020 or PHY 1025; Seminole State accepts MTB 1329 or MAC 1114 as a '
        'pre- or corequisite). Laboratory PHY 1053L is usually a corequisite (SPC uses PHY 1048L). Algebra-based: '
        'not a substitute for PHY 2048 in engineering or physics majors.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Seven Florida colleges, all at 3 credits; GE core; same course as PHY2053.',
        'hours_source': 'published',
        'derivation': 'Pasco-Hernando publishes 45 class hours; North Florida College 3 lecture hours a week.',
        'offerings': [
            off('IRSC', 'Indian River State College', 'College Physics I', 3, 'Corequisite PHY 1053L.'),
            off('NFC', 'North Florida College', 'General Physics I', 3, '3 lecture hours a week.', 45),
            off('PHSC', 'Pasco-Hernando State College', 'General Physics I', 3, '45 class hours.', 45),
            off('PESC', 'Pensacola State College', 'General Physics I', 3, 'Fall, spring, summer.'),
            off('SJRSC', 'St. Johns River State College', 'General Physics I', 3, 'Also an Honors section.'),
            off('SPC', 'St. Petersburg College', 'General Physics I', 3, 'Paired with PHY 1048L.'),
            off('SSCF', 'Seminole State College of Florida', 'General Physics I', 3, 'Offered as needed.'),
        ],
    },
})

# ---------------------------------------------------------------------------------------------------- PHY1054
phy1054 = (
    '<h2>Course Description</h2>'
    '<p><strong>PHY1054 General Physics II</strong> is the second semester of Florida&rsquo;s algebra-based '
    '(non-calculus) introductory physics sequence, the lecture without its laboratory. The same seven Florida '
    'College System institutions that offer ' + c('PHY1053') + ' offer it, all at 3 credits. Its subject is '
    '<strong>electricity, magnetism, light and modern physics</strong>:</p>' + ul([
        '<strong>Pasco-Hernando:</strong> &ldquo;a non-calculus general physics course intended for those students '
        'not majoring in engineering or the physical sciences. Subject matter includes electricity, magnetism, '
        'light, and selected topics in modern physics&rdquo; (' + a(PHSC % 'phy-1054', 'catalogue') + ').',
        '<strong>Pensacola State:</strong> &ldquo;magnetism, electricity, light, and the elements of modern '
        'physics&rdquo; (' + a(PESC % 'phy-1054', 'catalogue') + ').',
        '<strong>North Florida College:</strong> electricity, magnetism, ac and dc circuits, radiation, optics, '
        'special relativity and basic quantum mechanics (2026&ndash;27 catalogue).',
    ]) +
    '<p>Indian River&rsquo;s 2025&ndash;26 catalogue entry (' + a(IRSC % 'phy-1054', 'IRSC') + ') prints a '
    'description of mechanics, heat and sound under PHY 1054, while its PHY 1054L lab lists charge, fields, '
    'circuits, electromagnetism, optics, electrons, photons, atoms and nuclei; the lab&rsquo;s topics are the usual '
    'second-semester content, so ask the department if in doubt. Seminole State publishes a title and credits '
    'only. The statewide title is <em>General Physics II</em>, the second of a two-semester sequence; unlike PHY1053 '
    'it is not on the General Education core list.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>A student who completes PHY1054 should be able to:</p>' + li([
        'Apply Coulomb&rsquo;s law and the concepts of electric field and electric potential to static charges.',
        'Describe capacitance and calculate the energy stored in a capacitor.',
        'Analyse direct-current circuits with Ohm&rsquo;s law, series and parallel combinations and Kirchhoff&rsquo;s '
        'rules, including power and RC circuits.',
        'Describe magnetic fields and forces on moving charges and currents, and the fields made by currents.',
        'Apply Faraday&rsquo;s and Lenz&rsquo;s laws to electromagnetic induction, generators and transformers.',
        'Describe alternating-current circuits and electromagnetic waves.',
        'Apply the laws of reflection and refraction to mirrors and lenses, and describe image formation.',
        'Describe interference and diffraction of light.',
        'Describe selected topics in modern physics: photons and the photoelectric effect, atomic structure and '
        'spectra, nuclear physics and radioactivity.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>Covered at some colleges or in some sections:</p>' + li([
        'Describe special relativity (time dilation, length contraction, mass&ndash;energy).',
        'Describe the basic ideas of quantum mechanics (wave&ndash;particle duality, uncertainty).',
        'Describe optical instruments: the eye, magnifiers, microscopes and telescopes.',
        'Describe medical uses of electricity, magnetism and radiation (ECG, MRI, imaging, dosimetry).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Electric charge, force and field', 'Electric potential and capacitance', 'Current, resistance and DC '
        'circuits', 'Magnetism', 'Electromagnetic induction and AC circuits', 'Electromagnetic waves',
        'Geometric optics', 'Wave optics', 'Modern physics: atoms, photons and nuclei',
    ]) +
    '<h3>Optional Topics</h3>' + li(['Special relativity', 'Introductory quantum mechanics', 'Optical instruments',
                                     'Medical physics applications']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        a(OSX, 'OpenStax <em>College Physics 2e</em>') + ', free; its later chapters cover this semester.',
        a(PHET, 'PhET Interactive Simulations') + ', including circuit construction, charges and fields, Faraday&rsquo;s '
        'law and the photoelectric effect.',
        'A scientific calculator.',
    ]) +
    '<h2>Career Pathways</h2>'
    '<p>As for ' + c('PHY1053') + ': the two-semester sequence is required or recommended for pre-medical, '
    'pre-dental, pharmacy, physical therapy and other health programmes, and for imaging professions where '
    'electricity, magnetism and radiation matter directly (radiologic technologists, MRI technologists, '
    'sonographers).</p>'
    '<h2>Where to Learn More</h2>' + ul([
        'Catalogue entries: ' + a(PHSC % 'phy-1054', 'Pasco-Hernando') + ', ' + a(PESC % 'phy-1054', 'Pensacola State') +
        ', ' + a(IRSC % 'phy-1054', 'Indian River') + ', ' + a(SSC % 'phy1054', 'Seminole State') + '.',
        'The same course under other numbers: ' + c('PHY2054') + ' and, with the laboratory built in, ' +
        c('PHY1054C') + '. The laboratory is ' + c('PHY1054L') + '.',
        'Free open material: ' + a(OSX, 'OpenStax College Physics 2e') + ' and ' + a(PHET, 'PhET') + '.',
    ]) +
    '<h2>Special Information</h2>' + WHICH +
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Prerequisite (as published)'], [
        ['Indian River State College', 'College Physics II', '3', 'PHY 1053, PHY 1053L, and MAC 1114, MAC 1147 or '
                                                                  'MAC 2311 (C); corequisite PHY 1054L'],
        ['North Florida College', 'General Physics II', '3', 'PHY 1053 (C)'],
        ['Pasco-Hernando State College', 'General Physics II', '3', 'MAC 1147 or MAC 1114, PHY 1053 and PHY 1053L '
                                                                    '(C); corequisite PHY 1054L'],
        ['Pensacola State College', 'General Physics II', '3', 'PHY 1053 (C); corequisite PHY 1054L; spring'],
        ['St. Johns River State College', 'General Physics II (also an Honors section)', '3', 'see catalogue'],
        ['St. Petersburg College', 'General Physics II', '3', 'see catalogue'],
        ['Seminole State College of Florida', 'General Physics II', '3', 'not published'],
    ]) +
    '<p><strong>All seven carry it at 3 credits.</strong> North Florida College publishes 3 lecture hours a week; the '
    'guide uses 45.</p>' + PHYS_AI
)
write('PHY1054', {
    'title': 'General Physics II',
    'html_content': phy1054,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'PHY 1053 with a grade of C or higher (IRSC and PHSC also require PHY 1053L and MAC 1114 or MAC 1147); '
        'laboratory PHY 1054L is usually a corequisite. Algebra-based: not a substitute for PHY 2049 in engineering '
        'or physics majors.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Seven Florida colleges, all at 3 credits; same course as PHY2054.',
        'hours_source': 'published',
        'derivation': 'North Florida College publishes 3 lecture hours a week (45 over 15 weeks).',
        'offerings': [
            off('IRSC', 'Indian River State College', 'College Physics II', 3,
                'Catalogue description prints mechanics topics; the lab lists the usual second-semester content.'),
            off('NFC', 'North Florida College', 'General Physics II', 3, '3 lecture hours a week.', 45),
            off('PHSC', 'Pasco-Hernando State College', 'General Physics II', 3, ''),
            off('PESC', 'Pensacola State College', 'General Physics II', 3, 'Spring.'),
            off('SJRSC', 'St. Johns River State College', 'General Physics II', 3, 'Also an Honors section.'),
            off('SPC', 'St. Petersburg College', 'General Physics II', 3, ''),
            off('SSCF', 'Seminole State College of Florida', 'General Physics II', 3, 'No description published.'),
        ],
    },
})


# ---------------------------------------------------------------------------------------------------- labs
def lab(cid, n, lecture, topics_pub, req, opt, rtop, otop, rows, prereq):
    nfc = rows['NFC']
    html = (
        '<h2>Course Description</h2>'
        '<p><strong>' + cid + ' General Physics ' + n + ' Laboratory</strong> is the 1-credit laboratory that goes '
        'with ' + c(lecture) + ', the ' + ('first' if n == 'I' else 'second') + ' semester of Florida&rsquo;s '
        'algebra-based physics sequence. Six Florida College System institutions offer it, all at 1 credit, usually '
        'taken alongside the lecture. What the colleges publish about it:</p>' + ul(topics_pub) +
        '<p>' + ('The state marks it General Education core, as it does PHY1053. ' if n == 'I' else '') +
        'Seminole State describes its ' + cid + ' as &ldquo;the same laboratory as contained in PHY ' +
        lecture[3:] + 'C&rdquo;, offered for students taking an Advanced Placement physics lecture as dual '
        'enrolment.</p>'
        '<h2>Learning Outcomes</h2>'
        '<h3>Required Outcomes</h3>'
        '<p>A student who completes ' + cid + ' should be able to:</p>' + li(req + [
            'Record measurements with their units and uncertainty, and distinguish accuracy from precision.',
            'Graph data, fit a straight line and interpret its slope and intercept physically.',
            'Compare a measured result with a predicted value using percent error or difference, and discuss sources '
            'of error.',
            'Write a laboratory report in a standard scientific format.',
            'Follow laboratory safety procedures.',
        ]) +
        '<h3>Optional Outcomes</h3>'
        '<p>Depending on the college and its laboratory manual:</p>' + li(opt + [
            'Collect data with computer-interfaced sensors (motion, force, voltage, light) and analyse it in software.',
            'Design and carry out a guided-inquiry experiment.',
        ]) +
        '<h2>Major Topics</h2>'
        '<h3>Required Topics</h3>' + li(['Measurement, uncertainty and graphing'] + rtop + ['Laboratory reports']) +
        '<h3>Optional Topics</h3>' + li(otop + ['Computer-based data acquisition']) +
        '<h2>Resources &amp; Tools</h2>' + ul([
            'The college&rsquo;s own laboratory manual, which sets the experiments.',
            'A spreadsheet for tables, graphs and linear fits.',
            a(PHET, 'PhET Interactive Simulations') + ' for preparing an experiment before the session.',
            a(OSX, 'OpenStax <em>College Physics 2e</em>') + ' for the theory behind each experiment.',
        ]) +
        '<h2>Career Pathways</h2>'
        '<p>The same as for the lecture (' + c(lecture) + '). Health and pre-professional programmes that require '
        'physics usually require it <em>with laboratory</em>, so check that the laboratory is part of what you '
        'take.</p>'
        '<h2>Where to Learn More</h2>' + ul([
            'Catalogue entries: ' + a(IRSC % rows['IRSC_slug'], 'Indian River') + ', ' +
            a(PESC % rows['PESC_slug'], 'Pensacola State') + ', ' + a(PHSC % rows['PHSC_slug'], 'Pasco-Hernando') +
            ', ' + a(SSC % rows['SSC_slug'], 'Seminole State') + '.',
            'The same laboratory under other numbers: ' + c(rows['univ']) + ', and the combined lecture-and-laboratory '
            + c(rows['comb']) + '.',
        ]) +
        '<h2>Special Information</h2>'
        '<h3>Offering Notes</h3>' +
        table(['Institution', 'Title', 'Credits', 'Requisites (as published)'], rows['table']) +
        '<p><strong>All six carry it at 1 credit.</strong> North Florida College publishes ' + nfc + '; the guide uses '
        '30 contact hours (2 hours a week over a 15-week term). Lab fees apply at most colleges.</p>'
        '<p>St. Petersburg College, which offers the lecture, has no ' + cid + '; its programme sheets use PHY 10' +
        ('48L' if n == 'I' else '49L') + ' as the laboratory.</p>' + LAB_AI
    )
    return html


phy1053l = lab(
    'PHY1053L', 'I', 'PHY1053',
    ['<strong>Indian River:</strong> &ldquo;lab experiments in areas of physics which include kinematics, dynamics '
     'and statics, momentum and energy, and rotation&rdquo; (' + a(IRSC % 'phy-1053l', 'catalogue') + ').',
     '<strong>North Florida College:</strong> scientific method, motion, velocity, acceleration, forces, work and '
     'energy, linear momentum, rotational motion, angular momentum, harmonic motion, waves, fluid mechanics, heat and '
     'thermodynamics; one two-hour session a week.',
     '<strong>Pasco-Hernando:</strong> &ldquo;mechanics, heat and sound&rdquo; (' + a(PHSC % 'phy-1053l', 'catalogue') +
     '). <strong>Pensacola State:</strong> &ldquo;designed to illustrate the laws and principles presented in PHY '
     '1053&rdquo;. <strong>Seminole State:</strong> mechanics, harmonic motion and sound.'],
    ['Measure motion and determine velocity and acceleration, including free fall and projectile motion.',
     'Test Newton&rsquo;s second law and measure friction.',
     'Test conservation of energy and of momentum in collisions.',
     'Investigate rotation and static equilibrium (torque).',
     'Investigate simple harmonic motion with a pendulum or mass on a spring.'],
    ['Investigate waves and sound (standing waves, resonance).',
     'Investigate fluids (density, buoyancy).',
     'Investigate heat (specific heat, calorimetry).'],
    ['Kinematics experiments', 'Forces and Newton&rsquo;s laws', 'Work, energy and momentum', 'Rotation and torque',
     'Oscillations'],
    ['Waves and sound', 'Fluids', 'Heat and calorimetry'],
    {'NFC': 'one two-hour session a week', 'IRSC_slug': 'phy-1053l', 'PESC_slug': 'phy-1053l',
     'PHSC_slug': 'phy-1053l', 'SSC_slug': 'phy1053l', 'univ': 'PHY2053L', 'comb': 'PHY1053C',
     'table': [
         ['Indian River State College', 'College Physics I Lab', '1', 'MAC 1114, MAC 1147 or MAC 2311 (C); '
                                                                    'corequisite PHY 1053; $50 lab fee'],
         ['North Florida College', 'General Physics I Lab', '1', 'PHY 1053 as a pre- or corequisite (C)'],
         ['Pasco-Hernando State College', 'General Physics I Laboratory', '1', 'MAC 1147 or MAC 1114 (C); '
                                                                               'corequisite PHY 1053'],
         ['Pensacola State College', 'General Physics I Lab', '1', 'corequisite PHY 1053'],
         ['St. Johns River State College', 'Laboratory for General Physics I (also an Honors section)', '1',
          'see catalogue'],
         ['Seminole State College of Florida', 'General Physics Laboratory', '1', 'MAT 1033 or higher; for students '
                                                                                  'in an AP physics lecture; fall'],
     ]},
    None)
write('PHY1053L', {
    'title': 'General Physics I Laboratory',
    'html_content': phy1053l,
    'credits': 1,
    'contact_hours': 30,
    'prerequisites': (
        'PHY 1053 as a corequisite (or pre- or corequisite) at most colleges; IRSC and PHSC also require MAC 1114 or '
        'MAC 1147 with a C. Seminole State offers it for dual-enrolment students in an AP physics lecture (MAT 1033 '
        'or higher).'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Six Florida colleges, all at 1 credit.',
        'hours_source': 'published',
        'derivation': 'North Florida College publishes one two-hour session a week (30 over 15 weeks).',
        'offerings': [
            off('IRSC', 'Indian River State College', 'College Physics I Lab', 1, 'Lab fee $50.'),
            off('NFC', 'North Florida College', 'General Physics I Lab', 1, 'One two-hour session a week.', 30),
            off('PHSC', 'Pasco-Hernando State College', 'General Physics I Laboratory', 1, 'Lab fee.'),
            off('PESC', 'Pensacola State College', 'General Physics I Lab', 1, 'Lab fee.'),
            off('SJRSC', 'St. Johns River State College', 'Laboratory for General Physics I', 1, 'Also Honors.'),
            off('SSCF', 'Seminole State College of Florida', 'General Physics Laboratory', 1,
                'For AP physics dual-enrolment students; fall.'),
        ],
    },
})

phy1054l = lab(
    'PHY1054L', 'II', 'PHY1054',
    ['<strong>Indian River:</strong> &ldquo;electric charge, fields and circuits; electromagnetism, applied '
     'electricity; geometrical, wave, and applied optics; electrons and photons; atoms, and nuclei&rdquo; (' +
     a(IRSC % 'phy-1054l', 'catalogue') + ').',
     '<strong>North Florida College:</strong> gas laws, fluid statics and dynamics, electricity and magnetism, AC and '
     'DC circuits, optics and nuclear physics; one two-hour session a week.',
     '<strong>Pasco-Hernando:</strong> &ldquo;electricity, magnetism, optics and modern physics&rdquo; (' +
     a(PHSC % 'phy-1054l', 'catalogue') + '). <strong>Pensacola State:</strong> &ldquo;designed to illustrate the '
     'laws and principles presented in PHY 1054&rdquo;. <strong>Seminole State:</strong> electricity, magnetism, '
     'optics and heat.'],
    ['Map electric fields or equipotential lines.',
     'Build DC circuits and test Ohm&rsquo;s law and Kirchhoff&rsquo;s rules with a multimeter.',
     'Measure the charging and discharging of a capacitor (RC circuits).',
     'Investigate magnetic fields and electromagnetic induction.',
     'Test the law of reflection, Snell&rsquo;s law and the thin-lens equation.'],
    ['Measure wavelength with a diffraction grating or double slit.',
     'Observe atomic spectra or the photoelectric effect.',
     'Measure radioactivity and its attenuation.',
     'Use an oscilloscope to observe alternating signals.'],
    ['Electric fields and potential', 'DC circuits and meters', 'RC circuits', 'Magnetism and induction',
     'Geometric optics'],
    ['Wave optics', 'Atomic spectra and photons', 'Radioactivity', 'AC signals and the oscilloscope'],
    {'NFC': 'one two-hour session a week', 'IRSC_slug': 'phy-1054l', 'PESC_slug': 'phy-1054l',
     'PHSC_slug': 'phy-1054l', 'SSC_slug': 'phy1054l', 'univ': 'PHY2054L', 'comb': 'PHY1054C',
     'table': [
         ['Indian River State College', 'College Physics II Lab', '1', 'PHY 1053, PHY 1053L, and MAC 1114, MAC 1147 '
                                                                     'or MAC 2311 (C); corequisite PHY 1054; $50 lab '
                                                                     'fee'],
         ['North Florida College', 'General Physics II Lab', '1', 'PHY 1054 as a pre- or corequisite (C)'],
         ['Pasco-Hernando State College', 'General Physics II Laboratory', '1', 'MAC 1147 or MAC 1114, PHY 1053 and '
                                                                                'PHY 1053L (C); corequisite PHY 1054'],
         ['Pensacola State College', 'General Physics II Lab', '1', 'PHY 1053L (C); corequisite PHY 1054; spring'],
         ['St. Johns River State College', 'Laboratory for General Physics II (also an Honors section)', '1',
          'see catalogue'],
         ['Seminole State College of Florida', 'General Physics Laboratory', '1', 'MAT 1033 or higher; for students '
                                                                                  'in an AP physics lecture; spring'],
     ]},
    None)
write('PHY1054L', {
    'title': 'General Physics II Laboratory',
    'html_content': phy1054l,
    'credits': 1,
    'contact_hours': 30,
    'prerequisites': (
        'PHY 1053L (and usually PHY 1053) with a grade of C or higher; PHY 1054 as a corequisite at most colleges. '
        'Seminole State offers it for dual-enrolment students in an AP physics lecture (MAT 1033 or higher).'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Six Florida colleges, all at 1 credit.',
        'hours_source': 'published',
        'derivation': 'North Florida College publishes one two-hour session a week (30 over 15 weeks).',
        'offerings': [
            off('IRSC', 'Indian River State College', 'College Physics II Lab', 1, 'Lab fee $50.'),
            off('NFC', 'North Florida College', 'General Physics II Lab', 1, 'One two-hour session a week.', 30),
            off('PHSC', 'Pasco-Hernando State College', 'General Physics II Laboratory', 1, 'Lab fee.'),
            off('PESC', 'Pensacola State College', 'General Physics II Lab', 1, 'Spring; lab fee.'),
            off('SJRSC', 'St. Johns River State College', 'Laboratory for General Physics II', 1, 'Also Honors.'),
            off('SSCF', 'Seminole State College of Florida', 'General Physics Laboratory', 1,
                'For AP physics dual-enrolment students; spring.'),
        ],
    },
})

# ---------------------------------------------------------------------------------------------------- PHY3101L
phy3101l = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-warning"><strong>Limited information.</strong> Three Florida public universities offer '
    'PHY3101L, and only one of them, Florida Polytechnic University, publishes a description of it; the other two '
    'list it in their physics degree plans. This guide sets out what the record shows and what a course of this '
    'kind commonly covers. Check the university&rsquo;s syllabus before relying on it.</div>'
    '<p><strong>PHY3101L Modern Physics Laboratory</strong> is the laboratory that goes with ' + c('PHY3101') +
    ' (statewide title <em>Elements of Modern Physics</em>), taken by physics majors in the junior year after the '
    'calculus-based introductory sequence. Florida Polytechnic University describes it as follows (' +
    a(FLPOLY, 'catalogue, earlier edition') + '):</p>'
    '<blockquote><em>&ldquo;This course studies experiments that explore radiation and the atomic nature of matter '
    'including the photoelectric effect, atomic emission and absorption spectroscopy, the Franck-Hertz experiment, '
    'electron spin resonance and nuclear radiation.&rdquo;</em> Prerequisites: none. Corequisite: PHY 3101 '
    'Introduction to Modern Physics.</blockquote>'
    '<p>The University of North Florida lists it in its Physics B.S. as <em>Modern Physics Lab</em>, 1 credit, with '
    'PHY 3101 as a corequisite (' + a(UNF, 'UNF catalogue') + '); it is a prerequisite there for the Advanced Physics '
    'Laboratory. Florida A&amp;M University&rsquo;s Physics B.S. plan lists <em>Modern Physics Laboratory</em> at 1 '
    'credit (' + a(FAMU, 'FAMU degree plan') + ').</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>From Florida Poly&rsquo;s description, a student who completes PHY3101L should be able to:</p>' + li([
        'Carry out experiments on the quantum nature of light and matter, and relate the results to the theory '
        'taught in PHY3101.',
        'Measure the photoelectric effect and determine Planck&rsquo;s constant and a work function from the data.',
        'Measure atomic emission and absorption spectra and relate the lines to atomic energy levels.',
        'Carry out the Franck&ndash;Hertz experiment and interpret it as evidence of quantised energy levels.',
        'Observe electron spin resonance and relate it to the magnetic moment of the electron.',
        'Detect and measure nuclear radiation, with counting statistics and safe handling of sources.',
        'Analyse data with its uncertainty and report the results in writing.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>Other experiments commonly found in modern physics laboratories; not named by Florida Poly, UNF or '
    'FAMU:</p>' + li([
        'Measure the charge-to-mass ratio of the electron (e/m).',
        'Carry out Millikan&rsquo;s oil-drop experiment.',
        'Observe electron diffraction.',
        'Measure the speed of light or the Zeeman effect.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Photoelectric effect', 'Atomic emission and absorption spectroscopy', 'Franck&ndash;Hertz experiment',
        'Electron spin resonance', 'Nuclear radiation and counting statistics', 'Data analysis and reports']) +
    '<h3>Optional Topics</h3>' + li(['e/m of the electron', 'Millikan oil drop', 'Electron diffraction',
                                     'Zeeman effect']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'The university&rsquo;s laboratory manual and the PHY3101 textbook.',
        'Software for fitting data with uncertainties (a spreadsheet, Python or similar).',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Physicists and physical-science researchers (graduate study; SOC 19-2012)',
        'Medical and health physicists, and radiation safety work',
        'Engineers and technicians in optics, photonics, semiconductors and instrumentation',
        'Secondary school physics teachers',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'Florida Poly&rsquo;s ' + a(FLPOLY, 'PHY 3101L entry') + ', UNF&rsquo;s ' + a(UNF, 'Physics B.S.') +
        ' and FAMU&rsquo;s ' + a(FAMU, 'Physics B.S. plan') + '.',
        'The lecture: ' + c('PHY3101') + '.',
        'Free open material: MIT OpenCourseWare ' + a(JLAB, '8.13&ndash;8.14 Experimental Physics I and II (Junior '
        'Lab)') + ', experiments on the discoveries of modern physics, mostly atomic and nuclear. It goes further '
        'than PHY3101L; a similar course, not an equivalent for transfer.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Requisites'], [
        ['Florida A&amp;M University', 'Modern Physics -- Laboratory', '1', 'taken with PHY 3101'],
        ['Florida Polytechnic University', 'Modern Physics Laboratory',
         '1 in the state record; 2 in the catalogue edition this site read', 'corequisite PHY 3101'],
        ['University of North Florida', 'Modern Physics Laboratory', '1', 'corequisite PHY 3101'],
    ]) +
    '<p><strong>FAMU and UNF carry it at 1 credit, and the state record gives Florida Poly 1 credit too</strong>, but '
    'the Florida Poly catalogue entry this site could read (an earlier edition) says 2 credits. Check Florida '
    'Poly&rsquo;s current catalogue. No university publishes contact hours; the 45 shown follow this site&rsquo;s '
    'convention for a 1-credit upper-division laboratory (one three-hour session a week).</p>' + LAB_AI
)
write('PHY3101L', {
    'title': 'Modern Physics Laboratory',
    'html_content': phy3101l,
    'credits': 1,
    'contact_hours': 45,
    'prerequisites': (
        'Corequisite PHY 3101 (Modern Physics) at all three carriers, which itself follows the calculus-based '
        'sequence PHY 2048/2049 and calculus. Florida Poly lists no other prerequisite.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'FAMU, Florida Poly and UNF; 1 credit in the state record (Florida Poly\'s catalogue edition read '
                   'says 2).',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': 'Site convention for a 1-credit upper-division laboratory: one three-hour session a week.',
        'offerings': [
            off('FAMU', 'Florida A&M University', 'Modern Physics -- Laboratory', 1, 'Physics B.S.'),
            off('FLPOLY', 'Florida Polytechnic University', 'Modern Physics Laboratory', 1,
                'Catalogue edition read gives 2 credits.'),
            off('UNF', 'University of North Florida', 'Modern Physics Laboratory', 1, 'Corequisite PHY 3101.'),
        ],
    },
})
