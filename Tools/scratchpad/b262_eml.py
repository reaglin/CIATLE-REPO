# -*- coding: utf-8 -*-
"""Batch 262: EML5086 Ballistics II (UWF), limited information.

    python scratchpad/b262_eml.py      (run from Tools/)

Sources:
  SCNS flat file (crslist.txt line 141723): EML5086 BALLISTICS II, UWF, 3 cr, approved 2026-03-18, effective
    2026-08-17. EML4083 INTRODUCTION TO EXTERIOR BALLISTICS (UWF, 3 cr, effective 2024-08-19) is the only other
    ballistics course in the file. EML4083 guide (batch 89, from the UWF eml.pdf): prerequisites EEL4834, MAP2302.
  catalog.uwf.edu refused connections all day 2026-12-01 (curl and the research pass), so EML5086's own entry was not read.
  Read 2026-12-01 (research pass): uwf.edu .../mechanical-engineering/faculty/dr-john-david-stutz.html (teaches EML4990
    Introduction to Ballistics; research in exterior ballistics); uwf.edu/programs/hmcse/engineering-ms/ (MS in
    Engineering, Emerald Coast campus, Eglin AFB among employers); nps.smartcatalogiq.com PH4857;
    online.nps.edu SE3113 and PC3800; cranfield.ac.uk short course Ballistics; ballistics.org.
"""
import sys

sys.path.insert(0, 'scratchpad')
from b262_common import li, ul, table, a, c, write, off  # noqa: E402

STUTZ = 'https://uwf.edu/hmcse/departments/mechanical-engineering/faculty/dr-john-david-stutz.html'
UWF_MS = 'https://uwf.edu/programs/hmcse/engineering-ms/'
UWF_ME = 'https://uwf.edu/hmcse/departments/mechanical-engineering/'
UWF_PDF = 'https://catalog.uwf.edu/courseinformation/courses/eml/eml.pdf'
NPS_PH4857 = 'https://nps.smartcatalogiq.com/en/current/academic-catalog/courses/ph/4000/ph4857'
NPS_SE3113 = 'https://online.nps.edu/-/se3113-combat-systems-engineering-ii-conventional-weapons'
NPS_PC3800 = 'https://online.nps.edu/-/pc3800-survey-of-weapons-and-their-effects'
CRANFIELD = 'https://www.cranfield.ac.uk/courses/short/defence-and-security/ballistics'
IBS = 'https://ballistics.org/'

eml5086 = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>the University of West '
    'Florida</em> offers EML5086 in Florida&rsquo;s public colleges and universities. It is a new course (in the '
    'statewide record from August 2026), and its catalogue description could not be read for this guide. This guide '
    'sets out what the record shows and what a course of this kind commonly covers. Check UWF&rsquo;s catalogue and '
    'syllabus before relying on it.</div>'
    '<p><strong>EML5086 Ballistics II</strong> is a 3-credit graduate course in UWF&rsquo;s mechanical engineering '
    'prefix. The statewide record shows it approved in March 2026 and effective in August 2026. Its title says it '
    'follows a first ballistics course, and the only other ballistics course in Florida&rsquo;s statewide record is '
    'UWF&rsquo;s ' + c('EML4083') + ' <em>Introduction to Exterior Ballistics</em>: the forces and moments on '
    'projectiles in flight, vacuum, point-mass and NATO 4DOF trajectory models, trajectory simulation and '
    'experimental techniques, with prerequisites of a programming course (EEL4834) and differential equations '
    '(MAP2302). Whether EML4083 is the formal prerequisite of EML5086 is not confirmed here; ask the department.</p>'
    '<p>UWF&rsquo;s ballistics teaching is led by mechanical engineering faculty whose research is in exterior '
    'ballistics, including modelling of hypersonic projectiles and ultra-low-drag projectiles and experimental '
    'methods for ballistic measurement (' + a(STUTZ, 'faculty page') + '). UWF teaches mechanical engineering in '
    'Pensacola and at its Emerald Coast campus in Fort Walton Beach, near Eglin Air Force Base (' +
    a(UWF_ME, 'department') + ').</p>'
    '<p>A second graduate course in ballistics commonly goes further than an introduction in one or more of these '
    'directions: six-degree-of-freedom flight dynamics and stability; aerodynamic coefficients from range and radar '
    'data; transonic, supersonic and hypersonic flight; guided projectiles; and, in courses that cover the whole '
    'field, interior ballistics (propellant burning inside the gun) and terminal ballistics (penetration and '
    'effects).</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>From the title and the record, a student who completes EML5086 should be able to:</p>' + li([
        'Apply the physics and engineering models of ballistics at a graduate level, beyond an introductory course.',
        'Formulate and solve ballistic models numerically, and judge the fidelity a problem needs.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>What a second graduate ballistics course commonly covers; check the syllabus:</p>' + li([
        'Formulate and solve six-degree-of-freedom projectile equations of motion, and analyse gyroscopic and '
        'dynamic stability.',
        'Estimate aerodynamic coefficients and fit them to range, radar or simulation data.',
        'Model flight in transonic, supersonic and hypersonic regimes.',
        'Describe guidance and control of guided projectiles.',
        'Describe interior ballistics (propellant combustion and projectile motion in the bore) and terminal '
        'ballistics (penetration, blast and fragmentation).',
        'Plan and analyse ballistic measurements.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li(['Graduate-level ballistic modelling', 'Numerical simulation of projectile '
                                                                            'motion']) +
    '<h3>Optional Topics</h3>' + li([
        'Six-degree-of-freedom flight dynamics', 'Aerodynamic coefficient estimation', 'High-speed and hypersonic '
        'flight', 'Guided projectiles', 'Interior ballistics', 'Terminal ballistics', 'Ballistic measurement']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Programming for simulation (MATLAB or Python, or another language the instructor names): ' + c('EML4083') +
        ' already requires programming.',
        'Ordinary differential equations and numerical integration, at the level of MAP2302 and beyond.',
        'Standard references are published by the professional and defence communities; the instructor&rsquo;s '
        'reading list is the guide.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Aerospace and mechanical engineers in weapons, munitions and flight-test work (SOC 17-2011, 17-2141), '
        'including the Air Force Research Laboratory Munitions Directorate and test organisations at Eglin Air Force '
        'Base, and defence contractors in Northwest Florida; UWF&rsquo;s M.S. in Engineering names Eglin, Air Force '
        'Research Labs and BAE Systems among its graduates&rsquo; employers (' + a(UWF_MS, 'programme page') + ').',
        'Engineers in sporting arms and ammunition, and in forensic and test laboratories.',
        '&#9888; Much of this work requires a U.S. security clearance and is subject to export control.',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'UWF: ' + a(UWF_PDF, 'EML course descriptions (PDF)') + ', ' + a(UWF_ME, 'Department of Mechanical '
                                                                               'Engineering') + ', ' +
        a(UWF_MS, 'M.S. in Engineering') + '.',
        'In Florida: ' + c('EML4083') + ' <em>Introduction to Exterior Ballistics</em>, the undergraduate course at '
        'UWF.',
        'Similar courses outside Florida (similar courses, not equivalents for transfer): Naval Postgraduate School ' +
        a(NPS_PH4857, 'PH4857 Terminal Ballistics and Shock Physics') + ' (armour penetration, shock and blast); ' +
        a(NPS_SE3113, 'SE3113 Combat Systems Engineering II') + ' (internal and external ballistics and the four '
        'aerodynamic forces on a projectile); ' + a(NPS_PC3800, 'PC3800 Survey of Weapons and their Effects') +
        ' (interior, exterior and terminal ballistics); ' + a(CRANFIELD, 'Cranfield University&rsquo;s ten-day '
                                                                          'ballistics course') +
        ' (internal, intermediate, external and terminal ballistics, for practising engineers).',
        'The profession: ' + a(IBS, 'International Ballistics Society') + ', which runs the International Symposium '
        'on Ballistics (held in Jacksonville in 2025) with introductory tutorials.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Contact hours'], [
        ['University of West Florida', 'Ballistics II', '3', 'not published in what could be read'],
    ]) +
    '<p>The guide uses 45 contact hours, the Florida convention for a 3-credit lecture.</p>'
    '<h3>A graduate course</h3>'
    '<p>A 5000-level course is open to graduate students and, at most universities, to advanced undergraduates with '
    'permission. Ask UWF whether undergraduates may take it, and whether it counts toward a graduate degree if taken '
    'as an undergraduate.</p>'
    '<h3>&#9888; Export control</h3>'
    '<p>Ballistics data and software can be controlled under U.S. export rules (ITAR and EAR). In a university '
    'course this can mean restricted datasets, limits on what some students may access, and a real risk in posting '
    'project code or data to a public repository. Follow the instructor&rsquo;s rules on what may be shared.</p>'
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI coding assistants can speed up writing and debugging a trajectory simulation, and can explain a derivation '
    'a second way. They also produce plausible equations of motion with sign errors, wrong reference frames or '
    'inconsistent units, so every simulation must be verified against analytical limiting cases and published data. '
    'Do not paste controlled data or code into an outside AI service. Follow the instructor&rsquo;s policy.</p>'
)
write('EML5086', {
    'title': 'Ballistics II',
    'html_content': eml5086,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'Not read: UWF\'s catalogue could not be reached. The title implies a first ballistics course; UWF\'s '
        'EML4083 Introduction to Exterior Ballistics (prerequisites programming EEL4834 and differential equations '
        'MAP2302) is the likely one. Graduate level: undergraduates usually need permission. Confirm with UWF.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'University of West Florida only, 3 credits, graduate; new in the statewide record from August 2026.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': 'Florida convention for a 3-credit lecture.',
        'offerings': [off('UWF', 'University of West Florida', 'Ballistics II', 3,
                          'Approved March 2026, effective August 2026; description not read.')],
    },
})
