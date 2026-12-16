# -*- coding: utf-8 -*-
"""Batch 303: draft for EIN4333.
    python scratchpad/b303/g.py   (from Tools/)"""
import sys

sys.path.insert(0, 'scratchpad/b296')
from common import lo, off, table, write  # noqa: E402

CONV = "Florida's convention of 15 contact hours per credit for a lecture course."
HANDBOOK = 'https://eng.famu.fsu.edu/sites/default/files/pdfs/ime/IME-Advising-Handbook-Revision-04-23-21.pdf'
USF_INV = 'https://cloud.usf.edu/academic-programs/details/prefix/EIN/code/4333'

html = '''<h2>Course Description</h2>
<p><strong>EIN4333</strong> is Florida's number for the senior industrial engineering course on <strong>production planning and
control</strong>: forecasting demand, deciding how much to make and when, controlling inventory, planning materials with MRP, and
scheduling the work. The statewide (SCNS) title is <em>Production Control</em>. Every carrier offers it at 3 credits, but each university
gives it its own title, so the name on your schedule depends on where you study:</p>
''' + table([('FAMU and FSU (the joint FAMU-FSU College of Engineering)', 'Design of Integrated Production Systems and Facilities Layout', '3',
              '3 a week (FSU)'),
             ('UCF', 'Production and Distribution Systems', '3', 'not published'),
             ('USF', 'Production Control', '3', 'not published'),
             ('Florida Poly', 'Production and Operations Planning', '3', 'not published'),
             ('FIU', 'Productivity Planning (inactive at FIU; see below)', '3', '—')]) + '''
<p><strong>What the universities publish</strong> agrees closely, whatever the title:</p>
<ul>
<li><strong>FSU</strong> (for the FAMU-FSU college): <em>"basic functions: demand forecasting, process planning, master scheduling,
expediting, and quality control. Inventory control. Formation of systems from those basic functions. Case studies and design exercises
with computer implementation."</em></li>
<li><strong>UCF</strong>: <em>"Decision policies in manufacturing and logistics systems including forecasting, production planning,
operations scheduling, deterministic and stochastic inventory control and project scheduling."</em> Offered in spring.</li>
<li><strong>USF</strong>: <em>"Planning and control of production systems. Includes: forecasting and inventory control models,
scheduling and sequencing, MRP, CPM/PERT, and resource requirements."</em></li>
<li><strong>Florida Poly</strong> (its Fall 2026 syllabus): <em>"analytical planning of production and service operations. Topics
include demand forecasting using machine learning, inventory planning, materials requirement planning, and operations scheduling using
optimization techniques."</em> Florida Poly added the course in August 2025.</li>
</ul>
<h3>The FAMU-FSU title also names facilities layout</h3>
<p>The FAMU-FSU college calls the course <em>Design of Integrated Production Systems and Facilities Layout</em> ("I.P.S." on its
advising sheets), and it is a <strong>required</strong> course in that college's B.S. in Industrial Engineering. Its published description
covers only the production-control functions above, so how much facility layout the course includes is set by the instructor; the
prerequisite <strong>EGN 2123</strong> Computer Graphics for Engineers suggests drawn layouts. Elsewhere in Florida, facility layout has
courses of its own (see <em>Where to Learn More</em>). If you take EIN4333 at FAMU or FSU, expect some layout and material-flow design; if
you take it elsewhere, do not expect any.</p>
<h3>FIU</h3>
<p>The state record still lists FIU as a carrier, under the 1990 title <em>Productivity Planning</em>, but FIU's own catalogue marks the
course inactive since a 2004 clean-up. FIU teaches this subject as <a href="/courses/EIN4334">EIN4334</a> Production Planning and Control
(production systems, demand forecasting, capacity planning, master production planning, MRP, shop floor control and assembly line
balancing).</p>
''' + lo(
    ['Forecast demand with time-series methods (moving averages, exponential smoothing, trend and seasonal models) and measure forecast error.',
     'Build an aggregate production plan and a master production schedule that balance demand, capacity and cost.',
     'Determine order quantities and reorder points with deterministic and probabilistic inventory models.',
     'Carry out material requirements planning (MRP): explode a bill of materials, net requirements against inventory, and offset by lead time.',
     'Schedule and sequence jobs on machines with standard rules and algorithms, and judge a schedule by makespan, flow time and lateness.',
     'Combine these functions into a production planning and control system and assess it with computer tools.'],
    ['Plan and schedule projects with CPM and PERT (USF and UCF name project scheduling).',
     'Use optimisation models (linear and integer programming) for planning and scheduling decisions (Florida Poly; the operations research prerequisite at UCF and USF).',
     'Forecast with machine-learning methods (Florida Poly).',
     'Design a facility layout and material flow for a production system (FAMU-FSU).',
     'Extend planning decisions to distribution: where stock is held and how it moves (UCF\'s "production and distribution").',
     'Compare push (MRP) and pull (just-in-time, kanban) control and relate them to lean production.'],
    ['Production systems and the planning hierarchy: long-, medium- and short-range decisions.',
     'Demand forecasting and forecast error.',
     'Aggregate planning and master production scheduling.',
     'Inventory control: economic order quantity and its variants, reorder points, safety stock, and stochastic models.',
     'Material requirements planning (MRP) and lot sizing.',
     'Operations scheduling and sequencing.'],
    ['Capacity planning and resource requirements.',
     'Project scheduling: CPM and PERT.',
     'Shop-floor control and expediting.',
     'Just-in-time, kanban and lean production control.',
     'Facility layout, material handling and assembly line balancing (FAMU-FSU; FIU\'s EIN4334).',
     'Enterprise resource planning (ERP) systems and planning software.',
     'Supply chain and distribution planning.']) + '''
<h2>Resources &amp; Tools</h2>
<ul>
<li>No carrier publishes a textbook in its catalogue. Courses of this kind commonly use an operations or production planning text
(Nahmias and Olsen, <em>Production and Operations Analysis</em>, and Hopp and Spearman, <em>Factory Physics</em>, are long-standing
choices); buy the edition your instructor names.</li>
<li>Spreadsheets (Excel with Solver) for forecasting, inventory and MRP calculations; some sections add optimisation software or Python.</li>
<li>Your operations research notes: UCF and USF require the deterministic operations research course first, and the FAMU-FSU college
requires its equivalent.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
<li>Industrial engineering (O*NET <a href="https://www.onetonline.org/link/summary/17-2112.00">17-2112.00 Industrial Engineers</a>):
production planning, scheduling and capacity work in manufacturing.</li>
<li>Production and operations management (O*NET <a href="https://www.onetonline.org/link/summary/11-3051.00">11-3051.00 Industrial
Production Managers</a>), usually after some years as an engineer.</li>
<li>Logistics and supply chain (O*NET <a href="https://www.onetonline.org/link/summary/13-1081.00">13-1081.00 Logisticians</a>),
especially for UCF's production-and-distribution version.</li>
<li>Florida employers that plan production at scale include aerospace and defence manufacturers on the Space Coast and in Central Florida,
medical device and electronics makers, food and beverage plants, and the large distribution centres along the I-4 corridor.</li>
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>The carriers' own pages: <a href="''' + USF_INV + '''">USF's course inventory entry for EIN 4333</a>, and the
<a href="''' + HANDBOOK + '''">FAMU-FSU Industrial and Manufacturing Engineering advising handbook</a> (2021), which lists EIN 4333 as a
required course and gives its prerequisites.</li>
<li>The same subject in Florida under other numbers: <a href="/courses/EIN4334">EIN4334</a> Production Planning and Control (FIU),
<a href="/courses/EIN5336">EIN5336</a> Production Control (graduate), <a href="/courses/EIN3344">EIN3344</a> Production: Inventory Systems.
Facility layout: <a href="/courses/EIN4360">EIN4360</a> (UF <em>Facility Planning and Material Handling</em>, UCF <em>Facilities Planning
and Work Design</em>, Florida Poly <em>Work Design and Facility Layout</em>) and <a href="/courses/EIN3365">EIN3365</a> Facilities Planning
and Materials Handling. Related: <a href="/courses/EIN4451">EIN4451</a> Lean Production Systems.</li>
<li>Free open material: MIT OpenCourseWare <a href="https://ocw.mit.edu/courses/2-854-introduction-to-manufacturing-systems-fall-2016/">2.854
Introduction to Manufacturing Systems</a> (inventory and queuing models, factory planning and scheduling, bottlenecks, buffer and batch
sizing) and <a href="https://ocw.mit.edu/courses/15-760b-introduction-to-operations-management-spring-2004/">15.760B Introduction to
Operations Management</a> (planning and control of manufacturing and service operations); both are graduate courses, so use them for
depth.</li>
<li>The <a href="https://www.iise.org/">Institute of Industrial and Systems Engineers</a> (IISE), the profession's society, and
<a href="https://www.ascm.org/">ASCM</a>, the supply chain association that awards the CPIM (Certified in Planning and Inventory
Management) credential.</li>
</ul>
<h2>Special Information</h2>
<h3>Credits and hours</h3>
<p>All carriers offer EIN4333 at <strong>3 credits</strong>. FSU's catalogue record gives 3 contact hours a week; no other carrier publishes
contact hours. The guide's 45 is derived from ''' + CONV + '''</p>
<h3>Prerequisites and position</h3>
''' + table([('FAMU-FSU', 'EGN 2123 Computer Graphics for Engineers; EGN 3613 Principles of Engineering Economy; ESI 3312 Operations Research I: '
              'Deterministic (2021 handbook)'),
             ('UCF', 'ESI 4312 Deterministic Methods for Operations Research, minimum grade C'),
             ('USF', 'ESI 4312, minimum grade C, and EGN 3443 or EGN 2440 (probability and statistics), minimum grade C'),
             ('Florida Poly', 'not found in a readable source; check the catalogue')], head=('Carrier', 'Prerequisites')) + '''
<p>It is a senior course in an industrial engineering degree, taken after operations research and statistics. At the FAMU-FSU college it is
required; check whether it is required or an elective in your own programme.</p>
<h3>Transfer</h3>
<p>The number transfers between Florida public universities as one course, but the titles differ, so carry the syllabus. A student moving
to or from FAMU-FSU should check facility layout separately: FAMU-FSU covers some of it in this course, while UF, UCF and Florida Poly
teach it in EIN4360. A student moving from FIU will have the subject as EIN4334, not EIN4333.</p>
<h3>FE exam</h3>
<p>NCEES offers the Fundamentals of Engineering (FE) exam in an Industrial and Systems discipline, the first step toward a professional
engineer licence in Florida. Production planning, inventory and scheduling are core industrial engineering material; check the current
NCEES specification for the exact topics.</p>
<h2>AI Integration (Optional)</h2>
<p>Forecasting is where AI most visibly meets this course: Florida Poly's version teaches demand forecasting with machine learning, and
commercial planning software now ships with machine-learning forecasts. A model is only as good as the demand history it learned from and
can be confidently wrong when demand shifts, so measure its error against a simple method before trusting it. AI assistants can also set
up a spreadsheet model or explain an MRP table, but check every number by hand on a small case, and follow your instructor's policy on
AI-assisted work.</p>'''

write('EIN4333', 'EIN4333: Production Planning and Control (Design of Integrated Production Systems and Facilities Layout)', html, 3, 45,
      'Varies by university. UCF: ESI 4312 (C or better). USF: ESI 4312 and EGN 3443 or EGN 2440 (each C or better). FAMU-FSU: EGN 2123, '
      'EGN 3613 and ESI 3312. Florida Poly: check its catalogue. In every case, a senior industrial engineering course taken after operations '
      'research and probability and statistics. The titles differ at each university, and FAMU-FSU adds facility layout; carry the syllabus '
      'when transferring. FIU teaches the subject as EIN4334.',
      dict(summary='All carriers offer it at 3 credits under different titles. FSU gives 3 contact hours a week; no other carrier publishes hours. '
                   'FIU is listed by SCNS but its catalogue shows the course inactive since 2004.',
           hours_source='derived', derived_contact_hours=45, derivation=CONV,
           offerings=[off('FAMU', 'Florida A&M University', 'Design of Integrated Production Systems and Facilities Layout', 3, None,
                          'Joint FAMU-FSU College of Engineering; required in the B.S. in Industrial Engineering.'),
                      off('FSU', 'Florida State University', 'Design of Integrated Production Systems and Facilities Layout', 3, None,
                          'Catalogue: 3 contact hours a week. Prerequisites EGN 2123, EGN 3613, ESI 3312 (2021 handbook).'),
                      off('UCF', 'University of Central Florida', 'Production and Distribution Systems', 3, None,
                          'Prerequisite ESI 4312, C or better. Spring.'),
                      off('USF', 'University of South Florida', 'Production Control', 3, None,
                          'Prerequisites ESI 4312 and EGN 3443 or EGN 2440, each C or better.'),
                      off('FLPOLY', 'Florida Polytechnic University', 'Production and Operations Planning', 3, None,
                          'Added August 2025; machine-learning forecasting and optimisation.'),
                      off('FIU', 'Florida International University', 'Productivity Planning', 3, None,
                          'Inactive in FIU\'s catalogue since 2004; FIU teaches the subject as EIN4334.')]))
