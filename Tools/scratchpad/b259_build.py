# -*- coding: utf-8 -*-
"""Batch 259: five requested guides (PCB3703, BSC1005, PHY2060, PHY2061, PHY3101).

    python scratchpad/b259_build.py      (run from Tools/)

Sources (read 2026-11-29):
  catalog.ufl.edu/UGRD/courses/physics/                        UF PHY 2060, 2061, 3063, 3101, 3513 (b259_fetch.py)
  cloud.usf.edu/academic-programs/details/prefix/PHY/code/...  USF PHY 2060, 2061, 3101
  ucf.kuali.co (b259_ucf.py)                                   UCF PHY 3101, PHY 2048, PHY 2049, BSC 1005
  Coursedog caches (b259_cache.py)                             FIU PCB 3703/3704/3703L; FAU PCB 3703/3704/3703L,
                                                               BSC 1005/1005L; FSCJ and NWFSC BSC 1005/1005L;
                                                               FSU PHY 3101
  SCNS flat file (b259_base.py)                                carriers, titles and credits
  Outside links checked by fetching each page (OpenStax, MIT OCW).
"""
import io
import json

UF_PHY = 'https://catalog.ufl.edu/UGRD/courses/physics/'
USF = 'https://cloud.usf.edu/academic-programs/details/prefix/%s/code/%s'


def li(items):
    return '<ul class="list-group list-group-flush">%s</ul>' % ''.join(
        '<li class="list-group-item">%s</li>' % i for i in items)


def ul(items):
    return '<ul>%s</ul>' % ''.join('<li>%s</li>' % i for i in items)


def table(head, rows):
    return ('<table class="table table-sm table-bordered"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (
        ''.join('<th>%s</th>' % h for h in head),
        ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows)))


def write(cid, guide):
    with io.open('drafts/%s_guide.json' % cid, 'w', encoding='utf-8') as f:
        json.dump(guide, f, ensure_ascii=False, indent=2)
    print(cid, len(guide['html_content']), len(guide['prerequisites'] or ''))


def off(inst, name, title, credits, note=''):
    return {'institution': inst, 'institution_name': name, 'title': title, 'credits': credits,
            'contact_hours': None, 'note': note}


# ---------------------------------------------------------------------------------------------------- PCB3703
pcb = (
    '<h2>Course Description</h2>'
    '<p><strong>PCB3703 Human Physiology I</strong> is the first half of a two-semester, upper-division human '
    'physiology sequence for science majors; the statewide title is <em>Human Physiology I (Sci Majors)</em>. '
    'Two Florida public universities carry it, Florida International University and Florida Atlantic University, '
    'both at 3 credits with a separate 1-credit laboratory, <a href="/courses/PCB3703L">PCB3703L</a>, and both '
    'continue it in <a href="/courses/PCB3704">PCB3704 Human Physiology II</a>.</p>'
    '<p>The two universities describe it differently:</p>'
    '<ul><li><strong>FIU</strong> (<em>Human Physiology I</em>): <em>"Basic facts and concepts relating to the '
    'physiology of cells and nervous, muscular, and cardiovascular systems, with emphasis on regulatory mechanisms '
    'and abnormal physiology."</em></li>'
    '<li><strong>FAU</strong> (<em>Human Morphology and Function 1</em>): <em>"Normal structure and physiology of '
    'the human skeletal, muscle, and nervous systems. Lecture format. Designed for the preprofessional student '
    'planning admission into a graduate clinical program."</em></li></ul>'
    '<p>So both cover nerve and muscle. FAU adds structure (anatomy) and the skeleton; FIU adds cell physiology and '
    'the cardiovascular system, and stresses regulation and disease. This is not the lower-division '
    '<a href="/courses/BSC2085">BSC2085 Anatomy and Physiology I</a> taken for nursing and allied-health '
    'admission: it is a 3000-level course built on majors biology and chemistry, and at FAU on organic chemistry '
    'as well.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Explain homeostasis and negative and positive feedback, and use them to describe how a body system is '
        'regulated.',
        'Describe membrane transport, the resting membrane potential and how ion channels produce graded and action '
        'potentials.',
        'Explain synaptic transmission and the organisation of the central, peripheral and autonomic nervous '
        'systems, including sensory and motor pathways.',
        'Explain how skeletal muscle contracts (excitation&ndash;contraction coupling, the sliding-filament '
        'mechanism, motor units) and compare skeletal, cardiac and smooth muscle.',
        'Interpret physiological data, such as recordings, graphs and experimental results, and draw conclusions '
        'from them.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>These depend on which university teaches the course.</p>' + li([
        '<strong>FIU:</strong> describe the cardiovascular system (cardiac cycle, electrical activity of the heart, '
        'blood pressure and its control) and relate abnormal physiology to disease.',
        '<strong>FIU:</strong> describe cell physiology: cell signalling, receptors and second messengers.',
        '<strong>FAU:</strong> relate the structure of bone, muscle and nervous tissue to their function, and '
        'describe bone growth, remodelling and joints.',
        'Apply the concepts to clinical cases of the kind used in preparation for graduate health programmes.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Homeostasis and control systems.',
        'Membrane physiology: transport, membrane potential, electrical signalling.',
        'Neurophysiology: neurons, synapses, the central nervous system, sensory and motor systems, the autonomic '
        'nervous system.',
        'Muscle physiology: skeletal, cardiac and smooth muscle.',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'Cardiovascular physiology (FIU&rsquo;s first semester; FAU&rsquo;s second).',
        'Cell physiology and signalling (FIU).',
        'The skeletal system and the gross and microscopic structure of muscle and nervous tissue (FAU).',
        'Pathophysiology examples (FIU&rsquo;s emphasis on abnormal physiology).',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'An upper-division human physiology text, for example Silverthorn, <em>Human Physiology: An Integrated '
        'Approach</em>, or Widmaier, Raff and Strang, <em>Vander&rsquo;s Human Physiology</em>. Check the '
        'syllabus for the assigned text.',
        'The laboratory course PCB3703L, where recordings (nerve, muscle, ECG) and physiology software are used.',
        'The American Physiological Society (APS), which publishes free teaching resources and journals.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'The usual route is graduate or professional school: physicians (SOC 29-1210 family), physician assistants '
        '(29-1071), physical therapists (29-1123), occupational therapists (29-1122), dentists, pharmacists and '
        'chiropractors. FAU says the course is designed for students planning admission to a graduate clinical '
        'programme.',
        'Laboratory and research roles in biomedical science (medical scientists, 19-1042, usually after graduate '
        'study); exercise science and clinical research.',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'On this site: <a href="/courses/PCB3703L">PCB3703L</a> (the laboratory), <a href="/courses/PCB3704">'
        'PCB3704 Human Physiology II</a>, and the lower-division <a href="/courses/BSC2085">BSC2085 Anatomy and '
        'Physiology I</a> and <a href="/courses/APK2100C">APK2100C</a>.',
        'OpenStax <a href="https://openstax.org/details/books/anatomy-and-physiology-2e"><em>Anatomy and '
        'Physiology 2e</em></a> (free), useful as a review of the systems before an upper-division course.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['University', 'Title', 'Credits', 'Laboratory', 'Continues in'], [
        ['FIU', 'Human Physiology I', '3 (FIU catalogue; the state record shows it as variable credit)',
         'PCB3703L, 1 credit', 'PCB3704 Human Physiology II'],
        ['FAU', 'Human Morphology and Function 1 (honors section also)', '3', 'PCB3703L, 1 credit, corequisite',
         'PCB3704 Human Morphology and Function 2'],
    ]) +
    '<p><strong>Both carry the lecture at 3 credits.</strong> Neither publishes contact hours; the 45 shown are '
    'derived from Florida&rsquo;s convention of 15 per credit for a lecture course.</p>'
    '<h3>The two universities split the body systems differently</h3>' +
    table(['', 'FIU', 'FAU'], [
        ['Human Physiology I (PCB3703)', 'cells, nervous, muscular, cardiovascular',
         'skeletal, muscle, nervous (structure and physiology)'],
        ['Human Physiology II (PCB3704)', 'respiratory, gastrointestinal, excretory, endocrine, reproductive',
         'cardiovascular, renal, respiratory, gastrointestinal, endocrine, reproductive'],
    ]) +
    '<p>A student who takes PCB3703 at one university and PCB3704 at the other can miss the cardiovascular system '
    '(FAU I then FIU II) or cover it twice (FIU I then FAU II). Take both halves at the same university where you '
    'can; if not, send the receiving department both syllabi.</p>'
    '<h3>Prerequisites</h3>'
    '<p><strong>FAU:</strong> BSC 1010, 1010L, 1011 and 1011L (majors biology with labs) and CHM 2210 and 2211 '
    '(Organic Chemistry I and II); a minimum grade of C for the honors section; PCB 3703L is a corequisite. '
    '<strong>FIU</strong> does not state prerequisites in the record read for this guide; expect majors biology '
    'and general chemistry, and check FIU&rsquo;s catalogue.</p>'
    '<h3>The laboratory</h3>'
    '<p>PCB3703 is lecture only. At FAU the laboratory PCB3703L must be taken at the same time. Many health '
    'programmes that ask for physiology want a course <em>with</em> laboratory, so take PCB3703L as well.</p>'
    '<h3>Health-programme prerequisites</h3>'
    '<p>Medical, physician-assistant, physical-therapy and similar programmes set their own prerequisite lists. '
    'Some name a two-semester anatomy and physiology sequence (BSC2085/BSC2086 or the APK forms), some name '
    'upper-division physiology, and some accept either. Read each target programme&rsquo;s list literally before '
    'choosing.</p>'
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI tools explain mechanisms fluently and can quiz you on pathways, which suits a course of this kind. They '
    'also state plausible but wrong details, such as the wrong ion for a phase of the action potential or a '
    'reversed feedback loop. Check what a tool tells you against the text, draw the mechanism yourself, and follow '
    'the instructor&rsquo;s policy on AI use.</p>'
)
write('PCB3703', {
    'title': 'Human Physiology I',
    'html_content': pcb,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'FAU: BSC 1010, 1010L, 1011, 1011L and CHM 2210, 2211 (Organic Chemistry I and II), minimum C for the '
        'honors section; PCB 3703L laboratory as a corequisite. FIU: majors biology and chemistry expected; check '
        'its catalogue. Lecture only: take the 1-credit laboratory PCB3703L as well. FIU and FAU divide the body '
        'systems between PCB3703 and PCB3704 differently (FIU puts the cardiovascular system in I, FAU in II), so '
        'take both halves at the same university where possible.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'FIU and FAU carry PCB3703 at 3 credits, each with a 1-credit laboratory PCB3703L and a second '
                   'half PCB3704.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "Florida's convention of 15 contact hours per credit; neither university publishes a figure.",
        'offerings': [
            off('FIU', 'Florida International University', 'Human Physiology I', 3,
                'Cells, nervous, muscular and cardiovascular systems. The state record shows variable credit; FIU '
                'lists 3.'),
            off('FAU', 'Florida Atlantic University', 'Human Morphology and Function 1', 3,
                'Skeletal, muscle and nervous systems. Prerequisites include Organic Chemistry I and II; PCB 3703L '
                'corequisite.'),
        ],
    },
})

# ---------------------------------------------------------------------------------------------------- BSC1005
bsc_rows = [
    ['Broward College', 'General Biology for Non-Majors', '3'],
    ['Chipola College', 'General Biology', '3'],
    ['College of Central Florida', 'Introduction to Biology', '3'],
    ['The College of the Florida Keys', 'Survey of Biological Science', '3'],
    ['Daytona State College', 'Survey of Biological Science', '3'],
    ['Florida A&amp;M University', 'Biological Science', '3'],
    ['Florida Atlantic University', 'Life Science', '<strong>2</strong>'],
    ['Florida Gateway College', 'Biological Principles for Non-Majors', '3'],
    ['Florida Gulf Coast University', 'Biological Science', '3'],
    ['Florida State College at Jacksonville', 'Life in Its Biological Environment', '3'],
    ['Florida State University', 'General Biology for Non-Majors', '3'],
    ['Florida SouthWestern State College', 'Survey of Biology', '<strong>4</strong>'],
    ['Gulf Coast State College', 'General Biological Science', '3'],
    ['Hillsborough Community College', 'Biological Foundations I', '3'],
    ['Indian River State College', 'Life Science', '3'],
    ['Lake-Sumter State College', 'Introduction to Life Science', '3'],
    ['Miami Dade College', 'General Education Biology', '3'],
    ['Northwest Florida State College', 'General Biology', '3'],
    ['Palm Beach State College', 'Concepts in Biology', '3'],
    ['Pensacola State College', 'Introduction to Biology', '3'],
    ['Pasco-Hernando State College', 'Introduction to Biology', '3'],
    ['South Florida State College', 'Introducing Biology', '3'],
    ['St. Johns River State College', 'Introduction to Biology', '3'],
    ['Seminole State College', 'Concepts of Biology', '3'],
    ['Tallahassee State College', 'Intro to Biological Sciences', '3'],
    ['University of Central Florida', 'Biological Principles', '3'],
    ['University of North Florida', 'Principles of Biology', '3'],
    ['University of South Florida', 'Biological Principles for Non Majors', '3'],
    ['University of West Florida', 'General Biology for Non-Majors', '3'],
    ['Valencia College', 'Biological Science', '3'],
]
bsc = (
    '<h2>Course Description</h2>'
    '<p><strong>BSC1005</strong> is Florida&rsquo;s general-education biology course for students who are not '
    'majoring in a life science. The statewide title is <em>General Biology (GE Core)</em>: it is one of the '
    '<strong>state core general-education courses</strong> in the natural sciences, which every Florida public '
    'college and university accepts toward that requirement. <strong>Thirty Florida public institutions</strong> '
    'carry it, under many local titles (<em>Introduction to Biology</em>, <em>Biological Principles</em>, '
    '<em>Survey of Biological Science</em>, <em>Life Science</em>, &hellip;).</p>'
    '<p>Because it is a core course, the colleges share one description, which UCF, FAU, FSCJ and Northwest Florida '
    'State all print:</p>'
    '<blockquote class="blockquote"><p><em>"This course applies the scientific method to critically examine and '
    'explain the natural world including but not limited to cells, organisms, genetics, evolution, ecology, and '
    'behavior."</em></p></blockquote>'
    '<p>It is a lecture course with no laboratory. Most carriers offer a separate 1-credit laboratory, '
    '<a href="/courses/BSC1005L">BSC1005L</a>. It is <strong>not</strong> the first course of a biology major; '
    'majors and most pre-health students take <a href="/courses/BSC2010">BSC2010 General Biology I</a> instead '
    '(or BSC1010 at some institutions).</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>UCF publishes these four outcomes for the core course:</p>' + li([
        'Evaluate data with regard to validity.',
        'Read and interpret a variety of scientific data.',
        'Describe the natural world: cells, organisms, genetics, evolution, ecology and behaviour.',
        'Articulate and practise the scientific method.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>What colleges commonly add; the emphasis varies.</p>' + li([
        'Apply biology to personal and public decisions: health, nutrition, disease, genetic testing, '
        'biotechnology, conservation.',
        'Distinguish scientific evidence from opinion and misinformation in news and advertising.',
        'Relate biology to Florida&rsquo;s environment: the Everglades, springs, reefs, invasive species, '
        'sea-level rise.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'The scientific method: hypotheses, experiments, controls, data and conclusions.',
        'The chemistry of life and the cell: structure, membranes, energy (photosynthesis and respiration).',
        'Cell division and genetics: DNA, genes, inheritance, gene expression.',
        'Evolution and natural selection; the diversity of life.',
        'Ecology: populations, communities, ecosystems.',
        'Behaviour.',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'Human biology and health; microbes and disease.',
        'Biotechnology and its ethical questions.',
        'Conservation biology and human impact on ecosystems.',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Free texts: OpenStax <a href="https://openstax.org/details/books/concepts-biology"><em>Concepts of '
        'Biology</em></a>, written for a one-semester non-majors course. Many Florida colleges use it or a '
        'commercial non-majors text; check the syllabus.',
        'The laboratory BSC1005L, where offered, for hands-on work.',
    ]) +
    '<h2>Career Pathways</h2>'
    '<p>BSC1005 is a general-education course, not a career course. It meets the natural-science requirement for '
    'students in any programme. A student who later decides on a life-science or health career will usually need '
    'BSC2010 and its laboratory as well.</p>'
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>'
    '<p><strong>28 of the 30 carriers give it 3 credits.</strong> Florida Atlantic University gives it '
    '<strong>2</strong> (its 1-credit laboratory makes 3), and Florida SouthWestern State College records '
    '<strong>4</strong>. FSCJ publishes 45 contact hours for its 3-credit course; the guide uses 45.</p>' +
    table(['Institution', 'Title', 'Credits'], bsc_rows) +
    '<p>Credits as recorded in the Statewide Course Numbering System. Florida International University carried '
    'BSC1005 until 2020&ndash;21 and has since dropped it.</p>'
    '<h3>General education</h3>'
    '<p>Florida requires every associate in arts and baccalaureate student to take at least one state core course '
    'in each general-education area. BSC1005 is a core course in the natural sciences, so it counts at any Florida '
    'public institution. Natural-science credit beyond the core course is set by each institution, and some ask for '
    'a laboratory; take BSC1005L with it if your programme does.</p>'
    '<h3>Not for majors</h3>'
    '<p>BSC1005 does not substitute for BSC2010 (or BSC1010) in a biology, pre-medical, pre-pharmacy, nursing (BSN) '
    'or other science programme. Northwest Florida State says its laboratory is <em>"not recommended for Biology '
    'majors"</em>. If you may change to a science major, ask an adviser before taking it.</p>'
    '<h2>Where to Learn More</h2>' + ul([
        'OpenStax <a href="https://openstax.org/details/books/concepts-biology"><em>Concepts of Biology</em></a> '
        '(free, non-majors) and <a href="https://openstax.org/details/books/biology-2e"><em>Biology 2e</em></a> '
        '(free, majors level).',
        'On this site: <a href="/courses/BSC1005L">BSC1005L</a> (the laboratory) and '
        '<a href="/courses/BSC2010">BSC2010 General Biology I</a> (the majors course).',
    ]) +
    '<h2>AI Integration (Optional)</h2>'
    '<p>The course&rsquo;s outcomes are about judging evidence, which is also the skill AI output needs. A chatbot '
    'answer about a diet, a vaccine or a gene can sound authoritative and cite nothing, or cite a study that does '
    'not exist. Use the course&rsquo;s method on it: what is the claim, what evidence would support it, and can '
    'you find that evidence yourself? Follow the instructor&rsquo;s policy on AI use.</p>'
)
write('BSC1005', {
    'title': 'General Biology (General Education Core, Non-Majors)',
    'html_content': bsc,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'None at most institutions (FSCJ lists none). A state core general-education course in the natural '
        'sciences for non-majors. It has no laboratory: take BSC1005L as well where your programme requires a lab. '
        'It does not substitute for BSC2010 (or BSC1010) in a biology, pre-health or other science major. Credits: '
        '3 at most institutions, 2 at FAU (plus a 1-credit lab), 4 at Florida SouthWestern.'),
    'version': '1.0',
    'offering_notes': {
        'summary': '30 public carriers; 28 at 3 credits, FAU at 2, Florida SouthWestern at 4. A state core '
                   'general-education course.',
        'hours_source': 'mixed',
        'derived_contact_hours': 45,
        'derivation': 'FSCJ publishes 45 contact hours for its 3-credit course; the others publish none.',
        'offerings': [off(c, n.replace('&amp;', '&'), t, int(cr.replace('<strong>', '').replace('</strong>', '')))
                      for c, (n, t, cr) in zip(
                          ['BC', 'CC', 'CF', 'CFK', 'DSC', 'FAMU', 'FAU', 'FGC', 'FGCU', 'FSCJ', 'FSU', 'FSWSC',
                           'GCSC', 'HC', 'IRSC', 'LSSC', 'MDC', 'NWFSC', 'PBSC', 'PESC', 'PHSC', 'SFSC', 'SJRSC',
                           'SSCF', 'TSC', 'UCF', 'UNF', 'USF', 'UWF', 'VC'], bsc_rows)],
    },
})

# ---------------------------------------------------------------------------------------------------- PHY2060 / PHY2061
enriched_common_special = (
    '<h3>Enriched versus standard calculus-based physics</h3>'
    '<p>PHY2060 and PHY2061 are the <strong>enriched</strong> (honors-level) form of the standard calculus-based '
    'sequence <a href="/courses/PHY2048">PHY2048</a> and <a href="/courses/PHY2049">PHY2049</a>, carried by '
    'about twenty-five Florida institutions. Only the University of Florida and the University of South Florida '
    'carry the enriched numbers. Both universities treat the enriched course as an alternative to the standard '
    'one: USF accepts <em>PHY 2060 or PHY 2048</em> as the gate to PHY 2061, and UF accepts <em>PHY 2049 or PHY '
    '2061</em> for later physics courses. The numbers are different, though, so a programme elsewhere that names '
    'PHY2048/PHY2049 in a prerequisite may ask to see the syllabus. Keep it.</p>'
    '<h3>Is it for you?</h3>'
    '<p>Both universities write it for physics majors and others who want a deeper understanding. Expect more '
    'mathematics (UF runs it a calculus course ahead of the standard sequence), harder problems and a faster pace '
    'than PHY2048/2049. Engineering and pre-health students normally take the standard sequence.</p>'
    '<h3>General education</h3>'
    '<p>Both universities list the enriched courses as general-education natural or physical science.</p>'
)

p60 = (
    '<h2>Course Description</h2>'
    '<p><strong>PHY2060 Enriched General Physics I with Calculus</strong> is the first semester of an honors-level, '
    'calculus-based introductory physics sequence in mechanics. The statewide title is <em>General Physics Honors '
    'I</em>. Two Florida public universities carry it, the <strong>University of Florida</strong> (<em>Enriched '
    'Physics with Calculus 1</em>) and the <strong>University of South Florida</strong> (<em>Enriched General '
    'Physics I with Calculus</em>), both at 3 credits. It continues in <a href="/courses/PHY2061">PHY2061</a>.</p>'
    '<ul><li><strong>UF:</strong> <em>"First of the enriched sequence for physics majors and others wishing a '
    'deeper understanding of mechanics, kinematics, conservation laws, harmonic motion, central forces and special '
    'relativity."</em></li>'
    '<li><strong>USF:</strong> <em>"First semester of an enriched sequence of calculus based general physics '
    'designed for physics majors and other students seeking a deeper understanding of mechanics, kinematics, '
    'conservation laws, central forces, harmonic motion, and mechanical waves."</em></li></ul>'
    '<p>The two agree on the core of mechanics. UF adds special relativity; USF adds mechanical waves.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Describe motion in one, two and three dimensions with vectors and calculus.',
        'Apply Newton&rsquo;s laws to systems of particles, including friction, constraints and non-constant '
        'forces, setting up and solving the differential equations of motion.',
        'Use the conservation of energy, linear momentum and angular momentum to analyse collisions, rotation and '
        'systems of particles.',
        'Analyse simple and damped harmonic motion.',
        'Analyse motion under central forces, including gravitation and orbits.',
        'Examine and evaluate the scientific method and model construction, and use them to explain natural '
        'phenomena (both universities&rsquo; general-education outcome).',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        '<strong>UF:</strong> apply special relativity: time dilation, length contraction, Lorentz transformations, '
        'relativistic energy and momentum.',
        '<strong>USF:</strong> describe mechanical waves and their superposition.',
        'Rigid-body rotation, torque and moments of inertia at a depth beyond the standard course.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Kinematics with vectors and calculus.',
        'Newtonian dynamics.',
        'Work, energy and conservation laws.',
        'Momentum, collisions and systems of particles; rotation and angular momentum.',
        'Harmonic motion.',
        'Central forces and gravitation.',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'Special relativity (UF).',
        'Mechanical waves (USF).',
        'Non-inertial frames.',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Honors mechanics texts such as Kleppner and Kolenkow, <em>An Introduction to Mechanics</em>, or Morin, '
        '<em>Introduction to Classical Mechanics</em>; check the syllabus.',
        'OpenStax <a href="https://openstax.org/details/books/university-physics-volume-1"><em>University Physics '
        'Volume 1</em></a> (free) for the standard-level treatment.',
        'At USF, the laboratory <a href="/courses/PHY2048L">PHY2048L</a>, which must be taken with it.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Physicists and astronomers (SOC 19-2012, 19-2011), usually after graduate study; physics teachers.',
        'Engineering, computing, data science and finance, where physics graduates are hired for modelling and '
        'problem solving. Florida employers include the Space Coast aerospace industry, national laboratory '
        'partners such as the National High Magnetic Field Laboratory (Tallahassee and UF) and defence firms.',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        '<a href="' + UF_PHY + '">UF course descriptions, Physics</a> (PHY 2060, 2061 and the courses after them).',
        '<a href="' + USF % ('PHY', '2060') + '">USF&rsquo;s course record for PHY 2060</a>.',
        'On this site: <a href="/courses/PHY2048">PHY2048 General Physics with Calculus I</a> (the standard course) '
        'and <a href="/courses/PHY2061">PHY2061</a> (the second semester).',
        '<a href="https://ocw.mit.edu/courses/8-012-physics-i-classical-mechanics-fall-2008/">MIT OpenCourseWare '
        '8.012, Physics I: Classical Mechanics</a> (Fall 2008): free materials from MIT&rsquo;s more advanced '
        'first-year mechanics course, covering the same ground (kinematics, momentum, energy, angular momentum, '
        'gravity and planetary motion, moving frames, rigid bodies). A similar course, not an equivalent for '
        'transfer.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['University', 'Title', 'Credits', 'Mathematics', 'Laboratory'], [
        ['UF', 'Enriched Physics with Calculus 1', '3', 'MAC 2312 (Calculus II) as a corequisite',
         'not stated in the description'],
        ['USF', 'Enriched General Physics I with Calculus', '3', 'MAC 2311 or MAC 2281, minimum B&minus;',
         'PHY 2048L (minimum C&minus;) as a co-prerequisite'],
    ]) +
    '<p><strong>Both carry it at 3 credits.</strong> Neither publishes contact hours; the 45 shown are derived '
    'from Florida&rsquo;s convention of 15 per credit for a lecture course. UF also requires the student to be '
    'degree-seeking. USF asks for high-school physics or a previous college physics course.</p>' +
    enriched_common_special +
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI tools will solve textbook mechanics problems, and they make sign errors, drop a force or use the wrong '
    'moment of inertia while sounding confident. In an enriched course the point is the setup: the free-body '
    'diagram, the choice of system and the conserved quantity. Do that yourself, check units and limiting cases, '
    'and follow the instructor&rsquo;s policy.</p>'
)
write('PHY2060', {
    'title': 'Enriched General Physics I with Calculus (Honors Mechanics)',
    'html_content': p60,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'UF: degree-seeking students; MAC 2312 (Calculus II) as a corequisite. USF: MAC 2311 or MAC 2281, '
        'minimum B-; PHY 2048L laboratory (minimum C-) as a co-prerequisite; high-school physics or a previous '
        'college physics course. The honors form of PHY2048, carried only by UF and USF; both accept it in place of '
        'PHY2048, but another programme that names PHY2048 may ask to see the syllabus.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'UF and USF carry PHY2060 at 3 credits; it is the enriched form of PHY2048.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "Florida's convention of 15 contact hours per credit; neither university publishes a figure.",
        'offerings': [
            off('UF', 'University of Florida', 'Enriched Physics with Calculus 1', 3,
                'Includes special relativity. Corequisite MAC 2312.'),
            off('USF', 'University of South Florida', 'Enriched General Physics I with Calculus', 3,
                'Includes mechanical waves. Prerequisite MAC 2311 (B-); PHY 2048L co-prerequisite.'),
        ],
    },
})

p61 = (
    '<h2>Course Description</h2>'
    '<p><strong>PHY2061 Enriched General Physics II with Calculus</strong> is the second semester of the '
    'honors-level, calculus-based introductory sequence that begins with <a href="/courses/PHY2060">PHY2060</a>. '
    'The statewide title is <em>Physics Honors 2</em>. Two Florida public universities carry it, the '
    '<strong>University of Florida</strong> and the <strong>University of South Florida</strong>, both at 3 '
    'credits. The two cover different ground:</p>'
    '<ul><li><strong>UF</strong> (<em>Enriched Physics with Calculus 2</em>): <em>"Electricity and magnetism, '
    'including electrostatics, Gauss&rsquo; law, potentials, vector analysis, Laplace&rsquo;s equation, conductors '
    'and insulators, circuits, magnetism, Maxwell&rsquo;s equations and EM fields in matter."</em></li>'
    '<li><strong>USF</strong> (<em>Enriched General Physics II with Calculus</em>): <em>"&hellip; a deeper '
    'understanding of thermodynamics, electricity, magnetism, electromagnetic fields and waves, circuits, and '
    'optics."</em></li></ul>'
    '<p>UF spends the whole semester on electromagnetism, using vector calculus. USF also covers thermodynamics '
    'and optics.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Calculate electric fields and potentials of charge distributions using Coulomb&rsquo;s law, Gauss&rsquo;s '
        'law and superposition.',
        'Analyse conductors, capacitors and dielectrics, and DC circuits.',
        'Calculate magnetic fields of currents (Biot&ndash;Savart and Amp&egrave;re&rsquo;s laws) and forces on '
        'charges and currents.',
        'Apply Faraday&rsquo;s law and inductance, and state Maxwell&rsquo;s equations and what they predict about '
        'electromagnetic waves.',
        'Examine and evaluate the scientific method and model construction, and use them to explain natural '
        'phenomena (both universities&rsquo; general-education outcome).',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        '<strong>UF:</strong> use vector analysis (divergence, curl, the theorems of Gauss and Stokes) and solve '
        'Laplace&rsquo;s equation for simple boundary problems; describe electric and magnetic fields in matter.',
        '<strong>USF:</strong> apply the laws of thermodynamics, heat engines and entropy.',
        '<strong>USF:</strong> analyse geometric and wave optics: reflection, refraction, interference, '
        'diffraction.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Electrostatics, Gauss&rsquo;s law, electric potential.',
        'Conductors, capacitance, dielectrics.',
        'Current and circuits.',
        'Magnetism and magnetic fields of currents.',
        'Induction, inductance and Maxwell&rsquo;s equations; electromagnetic waves.',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'Vector calculus and Laplace&rsquo;s equation; fields in matter (UF).',
        'Thermodynamics (USF).',
        'Optics (USF).',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Honors texts such as Purcell and Morin, <em>Electricity and Magnetism</em>; check the syllabus.',
        'OpenStax <a href="https://openstax.org/details/books/university-physics-volume-2"><em>University Physics '
        'Volume 2</em></a> (free; thermodynamics, electricity and magnetism) for the standard-level treatment.',
        'At USF, the laboratory <a href="/courses/PHY2049L">PHY2049L</a>, which must be taken with it.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Physicists and astronomers (SOC 19-2012, 19-2011), usually after graduate study; physics teachers.',
        'Electrical, optical and aerospace work; Florida has a photonics cluster around UCF&rsquo;s CREOL and the '
        'Orlando area, and the Space Coast aerospace industry.',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        '<a href="' + UF_PHY + '">UF course descriptions, Physics</a>.',
        '<a href="' + USF % ('PHY', '2061') + '">USF&rsquo;s course record for PHY 2061</a>.',
        'On this site: <a href="/courses/PHY2049">PHY2049 General Physics with Calculus II</a> (the standard course), '
        '<a href="/courses/PHY2060">PHY2060</a> (the first semester) and <a href="/courses/PHY3101">PHY3101 '
        'Modern Physics</a> (a usual next course).',
        'OpenStax <a href="https://openstax.org/details/books/university-physics-volume-2"><em>University Physics '
        'Volume 2</em></a> (free): thermodynamics, electricity and magnetism.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['University', 'Title', 'Credits', 'Prerequisites', 'Content'], [
        ['UF', 'Enriched Physics with Calculus 2', '3',
         'PHY 2060 or instructor permission; MAC 2313 (Calculus III) as a corequisite',
         'electricity and magnetism only'],
        ['USF', 'Enriched General Physics II with Calculus', '3',
         'MAC 2312 or MAC 2282 and PHY 2060 or PHY 2048 (each minimum B&minus;), PHY 2048L (minimum C&minus;); PHY '
         '2049L as a co-prerequisite',
         'thermodynamics, electricity and magnetism, optics'],
    ]) +
    '<p><strong>Both carry it at 3 credits.</strong> Neither publishes contact hours; the 45 shown are derived '
    'from Florida&rsquo;s convention of 15 per credit for a lecture course.</p>'
    '<h3>Moving between UF and USF</h3>'
    '<p>A UF student has not covered thermodynamics or optics in PHY2061; a USF student has covered less vector '
    'calculus and fields in matter. UF teaches thermodynamics later, in PHY 3513. Send a topic list with the '
    'transcript if you transfer mid-sequence.</p>' +
    enriched_common_special +
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI tools set up Gauss&rsquo;s-law and Amp&egrave;re&rsquo;s-law problems readily and often choose a '
    'surface or loop where the symmetry the method needs is not there, which gives a wrong answer that looks '
    'right. Check the symmetry argument and the limiting cases yourself, and follow the instructor&rsquo;s '
    'policy.</p>'
)
write('PHY2061', {
    'title': 'Enriched General Physics II with Calculus (Honors Electricity and Magnetism)',
    'html_content': p61,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'UF: PHY 2060 or instructor permission; MAC 2313 (Calculus III) as a corequisite. USF: MAC 2312 or MAC '
        '2282 and PHY 2060 or PHY 2048 (each minimum B-) and PHY 2048L (minimum C-); PHY 2049L laboratory as a '
        'co-prerequisite. The honors form of PHY2049, carried only by UF and USF. UF covers electricity and '
        'magnetism only; USF adds thermodynamics and optics.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'UF and USF carry PHY2061 at 3 credits; UF teaches electromagnetism only, USF adds '
                   'thermodynamics and optics.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "Florida's convention of 15 contact hours per credit; neither university publishes a figure.",
        'offerings': [
            off('UF', 'University of Florida', 'Enriched Physics with Calculus 2', 3,
                'Electricity and magnetism with vector analysis. Prerequisite PHY 2060; corequisite MAC 2313.'),
            off('USF', 'University of South Florida', 'Enriched General Physics II with Calculus', 3,
                'Thermodynamics, electricity and magnetism, optics. PHY 2049L co-prerequisite.'),
        ],
    },
})

# ---------------------------------------------------------------------------------------------------- PHY3101
p31_rows = [
    ['Daytona State College', 'Modern Physics', '3', 'not read'],
    ['Florida A&amp;M University', 'Modern Physics Lecture', '3', 'not read; laboratory PHY3101L'],
    ['Florida Gulf Coast University', 'Intro. to Modern Physics', '3', 'not read'],
    ['Florida Polytechnic University', 'Modern Physics', '3', 'not read; laboratory PHY3101L'],
    ['Florida State University', 'Intermediate Modern Physics', '3',
     'special relativity, quantum properties of light and matter, origins of the universe'],
    ['Miami Dade College', 'Modern Physics', '3', 'not read'],
    ['University of Central Florida', '<strong>General Physics Using Calculus III</strong>', '3',
     '<strong>thermodynamics, oscillations, modern physics</strong>; prerequisites MAC 2313 and PHY 2049C or PHY 2054'],
    ['University of Florida', 'Introduction to Modern Physics', '3',
     'modern and atomic physics, relativity, wave phenomena, the basis of quantum physics; prerequisite PHY 2049'],
    ['University of North Florida', 'Modern Physics', '3', 'not read; laboratory PHY3101L'],
    ['University of South Florida', 'Modern Physics I', '3',
     'special relativity, radiation and matter, particle&ndash;wave duality, atomic and X-ray spectra, the Bohr '
     'model, the Schr&ouml;dinger equation, solid-state physics; prerequisites MAC 2313 and PHY 2049 or 2061 '
     '(minimum C&minus;)'],
]
p31 = (
    '<h2>Course Description</h2>'
    '<p><strong>PHY3101 Modern Physics</strong> (statewide title <em>Elements of Modern Physics</em>) is the '
    'first course after the calculus-based introductory sequence <a href="/courses/PHY2048">PHY2048</a> and '
    '<a href="/courses/PHY2049">PHY2049</a> to cover the physics of the twentieth century: special relativity, '
    'the quantum nature of light and matter, atoms, and an introduction to quantum mechanics. '
    '<strong>Ten Florida public institutions</strong> carry it, all at 3 credits: eight universities and two state '
    'colleges with baccalaureate programmes (Daytona State and Miami Dade). Physics majors take it in the second '
    'or third year; engineering students, especially electrical and materials engineering, often take it too.</p>'
    '<p>The descriptions read for this guide agree on the core:</p>'
    '<ul><li><strong>USF</strong> (<em>Modern Physics I</em>): <em>"Special relativity. Interaction of radiation '
    'with matter. Particle-wave duality. Atomic and x-ray spectra and Bohr model of atom. Schrodinger wave '
    'equation. Introduction to solid state physics."</em></li>'
    '<li><strong>UF</strong> (<em>Introduction to Modern Physics</em>): <em>"Modern and atomic physics, relativity, '
    'wave phenomena and the basis of quantum physics."</em></li>'
    '<li><strong>FSU</strong> (<em>Intermediate Modern Physics</em>): <em>"special relativity, quantum properties '
    'of light and matter, and origins of the universe."</em></li></ul>'
    '<p><strong>UCF is different.</strong> It titles PHY3101 <em>General Physics Using Calculus III</em> and '
    'describes it as <em>"Thermodynamics, oscillations, modern physics"</em>: a third semester of introductory '
    'physics in which modern physics is one of three parts. See <em>Special Information</em>.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Apply special relativity: the postulates, time dilation, length contraction, the Lorentz transformation, '
        'relativistic momentum and energy.',
        'Explain the experimental evidence for the quantum nature of light (blackbody radiation, the photoelectric '
        'effect, Compton scattering) and of matter (electron diffraction, de Broglie waves).',
        'Use the Bohr model and atomic spectra (optical and X-ray) to describe the structure of atoms, and state '
        'its limits.',
        'Interpret the wave function, the uncertainty principle and the time-independent Schr&ouml;dinger '
        'equation, and solve it for simple one-dimensional potentials.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Describe the quantum-mechanical hydrogen atom, electron spin and the exclusion principle, and relate them '
        'to the periodic table.',
        'Introduce solid-state physics: band theory, metals and semiconductors (USF).',
        'Introduce nuclear and particle physics and cosmology (FSU&rsquo;s origins of the universe).',
        '<strong>UCF:</strong> apply the laws of thermodynamics and analyse oscillations, alongside a shorter '
        'treatment of the modern-physics topics.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Special relativity.',
        'The photon: blackbody radiation, photoelectric effect, X-rays, Compton scattering.',
        'Matter waves and particle&ndash;wave duality.',
        'The Bohr atom and atomic spectra.',
        'Introductory quantum mechanics: the Schr&ouml;dinger equation, the infinite and finite well, tunnelling, '
        'the harmonic oscillator.',
    ]) +
    '<h3>Optional Topics</h3>' + li([
        'The hydrogen atom, spin, many-electron atoms, molecules.',
        'Solid-state physics and semiconductors.',
        'Nuclear physics, particle physics, cosmology.',
        'Thermodynamics and oscillations (UCF).',
    ]) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Standard texts include Krane, <em>Modern Physics</em>; Serway, Moses and Moyer, <em>Modern Physics</em>; '
        'Tipler and Llewellyn, <em>Modern Physics</em>; Thornton and Rex, <em>Modern Physics for Scientists and '
        'Engineers</em>. Check the syllabus.',
        'OpenStax <a href="https://openstax.org/details/books/university-physics-volume-3"><em>University Physics '
        'Volume 3</em></a> (free).',
        'A modern-physics laboratory, <a href="/courses/PHY3101L">PHY3101L</a>, at FAMU, Florida Poly and UNF '
        '(photoelectric effect, electron diffraction, the speed of light, spectra).',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Physicists and astronomers (SOC 19-2012, 19-2011), usually after graduate study; physics teachers.',
        'Electrical and electronics engineering, semiconductor and photonics work, materials science, nuclear and '
        'medical physics. In Florida: the semiconductor industry around Osceola County&rsquo;s NeoCity, photonics '
        'around UCF&rsquo;s CREOL, the National High Magnetic Field Laboratory and the Space Coast.',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        '<a href="' + USF % ('PHY', '3101') + '">USF&rsquo;s course record for PHY 3101</a> and '
        '<a href="' + UF_PHY + '">UF course descriptions, Physics</a>.',
        'On this site: <a href="/courses/PHY3106">PHY3106 Modern Physics I</a>, which teaches the same subject '
        'under another number at FIU (and is a third introductory semester at UWF); <a href="/courses/PHY3101L">'
        'PHY3101L</a> (the laboratory); <a href="/courses/PHY3063">PHY3063 Enriched Modern Physics</a> (UF&rsquo;s '
        'majors version).',
        'OpenStax <a href="https://openstax.org/details/books/university-physics-volume-3"><em>University Physics '
        'Volume 3</em></a> (free): optics and modern physics.',
        '<a href="https://ocw.mit.edu/courses/8-033-relativity-fall-2006/">MIT OpenCourseWare 8.033, Relativity</a> '
        '(Fall 2006): free materials on special relativity, one part of this course, at greater depth. A similar '
        'course, not an equivalent for transfer.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>'
    '<p><strong>All ten carriers give it 3 credits.</strong> FSU publishes 3 contact hours a week (45 in a '
    'semester); the others publish none, and the guide uses 45.</p>' +
    table(['Institution', 'Title', 'Credits', 'What its catalogue says'], p31_rows) +
    '<h3>UCF: modern physics as a third introductory semester</h3>'
    '<p>UCF&rsquo;s PHY3101 combines thermodynamics, oscillations and modern physics, so it spends less time on '
    'modern physics than a course devoted to it. Its gate (Calculus III and second-semester physics) is the same '
    'as USF&rsquo;s. Two consequences:</p>'
    '<ul><li>A UCF student has covered thermodynamics that a USF or UF student has not; a USF student has '
    'probably gone further into the Schr&ouml;dinger equation and solid-state physics.</li>'
    '<li>The same number at another institution may be expected to carry the whole modern-physics course. If you '
    'transfer, send the receiving department a topic list, and ask in particular whether the course covered the '
    'Schr&ouml;dinger equation.</li></ul>'
    '<p>UWF does something similar with <a href="/courses/PHY3106">PHY3106</a>, which it titles '
    '<em>Calculus-Based Physics III</em>.</p>'
    '<h3>UF&rsquo;s two courses</h3>'
    '<p>UF carries both PHY3101 (prerequisite PHY 2049) and <a href="/courses/PHY3063">PHY3063 Enriched Modern '
    'Physics</a> (prerequisites PHY 2061 and differential equations), which also covers wave mechanics, solids, '
    'nuclear and particle physics and cosmology. Physics majors on UF&rsquo;s enriched track take PHY3063.</p>'
    '<h3>Prerequisites</h3>'
    '<p>Expect second-semester calculus-based physics (PHY2049 or the enriched PHY2061) and, at USF and UCF, '
    'Calculus III (MAC2313). Differential equations help and are required for UF&rsquo;s PHY3063. Algebra-based '
    'physics (PHY2053/2054) is not normally enough; UCF&rsquo;s list names PHY 2054, so check with UCF.</p>'
    '<h2>AI Integration (Optional)</h2>'
    '<p>Modern physics is where everyday intuition fails, and AI explanations often fall back on popular '
    'metaphors (the electron "orbiting", the observer "disturbing" a particle) that the course is meant to replace. '
    'Use a tool to check algebra or plot a wave function, but work the derivations yourself and compare any '
    'explanation with the text. Follow the instructor&rsquo;s policy.</p>'
)
write('PHY3101', {
    'title': 'Modern Physics (Elements of Modern Physics)',
    'html_content': p31,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'Calculus-based physics through PHY2049 (or the enriched PHY2061). USF: MAC 2313 and PHY 2049 or PHY 2061, '
        'minimum C-. UCF: MAC 2313 and PHY 2049C or PHY 2054. UF: PHY 2049 or equivalent. Other carriers set their '
        'own; check. Lecture only: FAMU, Florida Poly and UNF have a separate laboratory PHY3101L. At UCF this '
        'number is General Physics Using Calculus III (thermodynamics, oscillations and modern physics), so its '
        'modern-physics coverage is shorter than elsewhere.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Ten public carriers, all at 3 credits. UCF teaches it as a third introductory semester '
                   '(thermodynamics, oscillations, modern physics).',
        'hours_source': 'mixed',
        'derived_contact_hours': 45,
        'derivation': 'FSU publishes 3 contact hours a week (45 a semester); the others publish none.',
        'offerings': [off(c, n.replace('&amp;', '&'), t.replace('<strong>', '').replace('</strong>', ''), 3,
                          '' if w.startswith('not read') else w.replace('<strong>', '').replace('</strong>', '')
                          .replace('&ndash;', '-').replace('&ouml;', 'o').replace('&minus;', '-'))
                      for c, (n, t, cr, w) in zip(
                          ['DSC', 'FAMU', 'FGCU', 'FLPOLY', 'FSU', 'MDC', 'UCF', 'UF', 'UNF', 'USF'], p31_rows)],
    },
})
