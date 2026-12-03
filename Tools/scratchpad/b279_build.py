# -*- coding: utf-8 -*-
"""Batch 279: write drafts/ETD2372_guide.json (Additive Manufacturing II, DSC and CF).

    python scratchpad/b279_build.py      (run from Tools/)

Sources: the statewide inventory rows for ETD 2372 and ETD 2372C (scratchpad/b271_inv.py), the SCNS flat file
(carriers.py), Gulf Coast's ETD page and VCCS MEC 122 (both fetched 2026-12-03). O*NET figures as in ETD2371 (b272).
"""
import io
import json

H = []
a = H.append
a('<h2>Course Description</h2>')
a('<p><strong>ETD2372</strong> is the second additive manufacturing (3D printing) course at two Florida public colleges, '
  'each 3 credits: Daytona State College (<em>Additive Manufacturing II</em>) and the College of Central Florida '
  '(<em>Rapid Prototyping Level II</em>). It follows <a href="/courses/ETD2371">ETD2371</a>, the first course, at both. '
  'The two colleges describe it differently, so this guide gives each its own emphasis.</p>')
a('<p><strong>Daytona State</strong> treats it as a product development course: it &ldquo;examines the key elements of '
  'product development from the concept through design to production&rdquo;, including &ldquo;the theory of rapid '
  'prototyping&rdquo;, &ldquo;process building, sustainability, and innovation theories&rdquo;, and &ldquo;engineering parts '
  'inspection and reverse engineering processes employing 3 dimensional (3D) printing, scanning, and coordinate '
  'measuring&rdquo;. Students design a part for direct digital manufacturing from a set of product specifications, print '
  'it, and present it with its documentation.</p>')
a('<p><strong>Central Florida</strong> treats it as a project course: the student &ldquo;will continue to develop elements '
  'of creative thinking and problem solving used in the design process, including the techniques and methods used to '
  'construct prototypes and models&rdquo;, expanding their knowledge of &ldquo;computer simulation, modeling, and rapid '
  'prototyping&rdquo;. Its outcomes add reverse engineering technologies and a capstone original design and product.</p>')
a('<p>Five other colleges teach the second course as <a href="/courses/ETD2372C">ETD2372C</a> (Gulf Coast, Northwest '
  'Florida State, Palm Beach State, St. Petersburg and Valencia), with the laboratory written into the number. Both '
  'readings above appear there too: Northwest Florida State uses Central Florida&rsquo;s description word for word, and '
  'St. Petersburg adds reverse engineering and failure prevention.</p>')
a('<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><ul class="list-group list-group-flush">')
for t in ['Apply additive manufacturing design considerations (orientation, supports, tolerances, material limits) to a part.',
          'Design a part or product from a set of specifications and produce a physical prototype with appropriate materials and printers.',
          'Use 3D scanning and related tools for reverse engineering an existing part.',
          'Complete a prototype project from concept to finished part, with documentation, and present it.']:
    a('<li class="list-group-item">%s</li>' % t)
a('</ul><h3>Optional Outcomes</h3><ul class="list-group list-group-flush">')
for t in ['Inspect printed parts against their specifications, including with a coordinate measuring machine (Daytona State).',
          'Discuss product development, sustainability and innovation theory as they apply to a new product (Daytona State).',
          'Use computer simulation in developing a model (Central Florida).',
          'Create a capstone original design and product, and demonstrate employability skills (Central Florida).']:
    a('<li class="list-group-item">%s</li>' % t)
a('</ul>')
a('<h2>Major Topics</h2><h3>Required Topics</h3><ul class="list-group list-group-flush">')
for t in ['Rapid prototyping theory and the stages of product development', 'Design for additive manufacturing',
          'Materials and printer selection for a prototype', '3D scanning and reverse engineering',
          'Project documentation and presentation']:
    a('<li class="list-group-item">%s</li>' % t)
a('</ul><h3>Optional Topics</h3><ul class="list-group list-group-flush">')
for t in ['Parts inspection and coordinate measuring (Daytona State)', 'Sustainability and innovation theory (Daytona State)',
          'Computer simulation and modelling (Central Florida)', 'Direct digital manufacturing of end-use parts']:
    a('<li class="list-group-item">%s</li>' % t)
a('</ul>')
a('<h2>Resources &amp; Tools</h2><ul>'
  '<li>The solid modelling package the college teaches (SolidWorks or Inventor) and a slicer.</li>'
  '<li>Material-extrusion (FDM) printers, and at some colleges resin printers; a 3D scanner.</li>'
  '<li>At Daytona State, inspection equipment including a coordinate measuring machine.</li>'
  '<li>The ISO/ASTM 52900 standard defines the terms and the seven process categories used across the field.</li></ul>')
a('<h2>Career Pathways</h2><ul>'
  '<li>Mechanical drafters (O*NET <a href="https://www.onetonline.org/link/summary/17-3013.00">17-3013</a>): median $71,550 (2025); '
  'O*NET projects a decline (&minus;1% or lower) to 2035, so modelling and printing are best seen as tools for many technical jobs.</li>'
  '<li>Industrial engineering technicians (O*NET <a href="https://www.onetonline.org/link/summary/17-3026.00">17-3026</a>): median '
  '$66,120 (2025); prototyping, inspection and reverse engineering are part of the work.</li>'
  '<li>Prototyping and additive technicians in Florida aerospace, medical device and defence manufacturing.</li></ul>')
a('<h2>Where to Learn More</h2><ul>'
  '<li><a href="https://www.gulfcoast.edu/catalog/current/courses/etd/index.html">Gulf Coast State College, ETD courses</a> '
  '(ETD 2372C Advanced Rapid Prototyping, offered spring, with a lab fee).</li>'
  '<li>In Florida under other numbers: <a href="/courses/ETD2372C">ETD2372C</a> (five colleges); the first course, '
  '<a href="/courses/ETD2371">ETD2371</a> / <a href="/courses/ETD2371C">ETD2371C</a>.</li>'
  '<li>A similar first course, not an equivalent for transfer: <a href="https://courses.vccs.edu/courses/MEC122-3DPrintingforEngineeringDesign">'
  'Virginia&rsquo;s Community Colleges, MEC 122 3D Printing for Engineering Design</a>.</li></ul>')
a('<h2>Special Information</h2><h3>Offering Notes</h3>'
  '<p>Both carriers list it at 3 credits; neither publishes contact hours in the statewide record. 45 is the Florida '
  'convention for a 3-credit course without a C suffix.</p>'
  '<table class="table table-sm table-bordered"><thead><tr><th>Institution</th><th>Its title</th><th>Credits</th>'
  '<th>Prerequisites</th></tr></thead><tbody>'
  '<tr><td>Daytona State College</td><td>Additive Manufacturing II</td><td>3</td><td>ETD 2371, and ETD 2357C or ETD 2364C</td></tr>'
  '<tr><td>College of Central Florida</td><td>Rapid Prototyping Level II</td><td>3</td><td>none listed in the statewide record</td></tr>'
  '</tbody></table>'
  '<h3>Which version you are in</h3><p>If the syllabus lists inspection, coordinate measuring and product development '
  'theory, it is the Daytona State version; if it is built around simulation, model construction and a capstone design, '
  'it is the Central Florida version. Both end in a printed prototype.</p>'
  '<h3>Transfer</h3><p>ETD 2372 and ETD 2372C are the same course packaged differently; the C records a laboratory. '
  'Because the emphasis differs between colleges, a transfer student should bring the syllabus and a project.</p>')
a('<h2>AI Integration (Optional)</h2><p>Generative design tools in CAD packages can propose part shapes from loads and '
  'constraints, and scanning software increasingly uses AI to clean up meshes. A generated shape still has to be checked '
  'against the specification and printed; in a course built on inspection, measuring the printed part is the test. '
  'Follow your instructor&rsquo;s policy on AI use.</p>')

html = ''.join(H)
prereq = ('Set by each college. Daytona State: ETD 2371 (Additive Manufacturing I), and ETD 2357C or ETD 2364C. '
          'Central Florida lists none in the statewide record; it follows its ETD 2371 Rapid Prototyping Level I.')
g = {'title': 'Additive Manufacturing II (Rapid Prototyping II)', 'html_content': html, 'credits': 3,
     'contact_hours': 45, 'prerequisites': prereq, 'version': '1.0',
     'offering_notes': {
         'summary': 'Two colleges, both 3 credits. No college publishes contact hours.',
         'hours_source': 'derived', 'derived_contact_hours': 45,
         'derivation': 'Florida convention: 45 hours for a 3-credit course without a C suffix.',
         'offerings': [
             {'institution': 'DSC', 'institution_name': 'Daytona State College', 'title': 'Additive Manufacturing II',
              'credits': 3, 'contact_hours': None, 'note': 'ETD 2371, and ETD 2357C or ETD 2364C.'},
             {'institution': 'CF', 'institution_name': 'College of Central Florida', 'title': 'Rapid Prototyping Level II',
              'credits': 3, 'contact_hours': None, 'note': 'No prerequisite in the statewide record.'}]}}
with io.open('drafts/ETD2372_guide.json', 'w', encoding='utf-8') as f:
    json.dump(g, f, ensure_ascii=False, indent=2)
print(len(html), 'chars html;', len(prereq), 'chars prereq')
