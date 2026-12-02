# -*- coding: utf-8 -*-
"""Batch 272: ETI1701, ETD1320, ETD2371, ETI1843, ETS1511 (scheduled request check), and corrected republishes of
ETI1701C and ETI1843C (v1.1).

    python scratchpad/b272_build.py      (run from Tools/)

Sources read 2026-12-02:
  SCNS flat file (b270_look.py): ETI1701 21 public carriers, all 3 cr; ETI1701C LSSC, PSC 3 cr. ETD1320 BC, IRSC, FSWSC,
      CC, TSC 3 cr (FNU private); ETD1320C nine colleges. ETD2371 PSC, DSC, EFSC, CF 3 cr; ETD2371C six colleges.
      ETI1843 SFSC, CF, HC 3 cr; ETI1843C SJRSC 3, LSSC 2, SCFMS 3, DSC 3, SSCF 3 (Keiser 4, private). ETS1511 PHSC, NFC
      3 cr; ETS1511C FSCJ, PSC, SPC, TSC 3 cr.
  docs/All_StatewideInventory.xlsx (b271_inv.py): descriptions, prerequisites, outcomes and texts for every carrier.
  Pasco-Hernando 2026-27 smartcatalog: ETI 1701 (3 cr, 45 class hours, MSSC CPT safety module); ETS 1511 (3 cr,
      Mechanical Drives I + Electric Motor Control, 45 class hours, prereq EET 1084, lab fee).
  Gulf Coast catalogue: ETI page (ETI 1701, offered fall); ETD page (ETD 1320C 2 lecture + 2 lab; ETD 2371C, $58 lab
      fee, prereq ETD 1320C).
  Hillsborough 2026-27 catalogue PDF (b272_pdf.py): ETI 1701 p. 259, ETI 1843 p. 260, both 3 cr.
  O*NET (b272_onet.py): 19-5012 $61,560, 19-5011 $90,150, 17-3013 $71,550 (decline), 17-3011 $66,150, 49-2094
      $74,090, 47-2111 $63,190, 17-3026 $66,120 (2025 medians; 2025-35 outlooks).
  VCCS course pages: SAF 127, DRF 231, MEC 122, ELE 156, ELE 159. OSHA outreach, hazcom, electrical, 1910.147. MSSC CPT.
  Live twins (b272_twins.py): ETI1701C published as "Quality Assurance and Inspection" (wrong subject; both carriers
      teach Industrial Safety); ETI1843C at 4 cr / 80 h (Keiser's figure).
"""
import sys

sys.path.insert(0, 'scratchpad')
from b262_common import li, ul, a, c, write, off, table  # noqa: E402

GC_ETI = 'https://www.gulfcoast.edu/catalog/current/courses/eti/index.html'
GC_ETD = 'https://www.gulfcoast.edu/catalog/current/courses/etd/index.html'
PH = 'https://phsc.smartcatalogiq.com/en/2026-2027/catalog-and-student-handbook/courses/'
PH_1701 = PH + 'eti-engineering-technology-industrial/1000/eti-1701'
PH_1511 = PH + 'ets-engineering-technology-specialty/1000/ets-1511'
HC = 'https://www.hcfl.edu/doc/2026-2027-hc-catalog'
VCCS = 'https://courses.vccs.edu/courses/'
SAF127 = VCCS + 'SAF127-IndustrialSafety'
DRF231 = VCCS + 'DRF231-ComputerAidedDraftingI'
MEC122 = VCCS + 'MEC122-3DPrintingforEngineeringDesign'
ELE156 = VCCS + 'ELE156-ElectricalControlSystems'
ELE159 = VCCS + 'ELE159-ElectricalMotors'
OUTREACH = 'https://www.osha.gov/training/outreach'
HAZCOM = 'https://www.osha.gov/hazcom'
ELEC = 'https://www.osha.gov/electrical'
LOTO = 'https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147'
MSSC = 'https://www.msscusa.org/certification/production-certification-cpt/'
ON = 'https://www.onetonline.org/link/summary/'


def onet(soc, name, text):
    return '%s (O*NET %s): %s' % (name, a(ON + soc, soc[:7]), text)


def box(text, title='Limited information.'):
    return '<div class="alert alert-warning"><strong>%s</strong> %s</div>' % (title, text)


def ai(text):
    return '<h2>AI Integration (Optional)</h2><p>' + text + ' Follow your instructor&rsquo;s policy on AI use.</p>'


SAFETY_CAREERS = [
    onet('19-5012.00', 'Occupational health and safety technicians', 'collect data on work environments and help put '
         'safety programmes into practice. Median $61,560 (2025); growth to 2035 much faster than average (7% or more).'),
    onet('19-5011.00', 'Occupational health and safety specialists', 'the role a technician grows into, usually with a '
         'bachelor&rsquo;s degree. Median $90,150 (2025); growth much faster than average.'),
    'Every production, maintenance and quality job in a plant: the course is in Florida&rsquo;s engineering technology '
    'and industrial A.S. degrees because employers expect it of everyone on the floor, not only of safety staff.',
]
MOTOR_CAREERS = [
    onet('49-2094.00', 'Electrical and electronics repairers, commercial and industrial equipment', 'maintain motors, '
         'drives and controls. Median $74,090 (2025); little or no change in employment to 2035.'),
    onet('47-2111.00', 'Electricians', 'install and maintain motor circuits and controls; in Florida the trade is '
         'licensed through the Electrical Contractors&rsquo; Licensing Board. Median $63,190 (2025); growth much '
         'faster than average.'),
    onet('17-3024.01', 'Robotics and automation technicians', 'median $73,900 (2025) for the parent group of '
         'electro-mechanical and mechatronics technicians.'),
    'Maintenance and automation technicians in Florida manufacturing, water and wastewater plants, distribution '
    'centres and food processing.',
]
CAD_CAREERS = [
    onet('17-3013.00', 'Mechanical drafters', 'median $71,550 (2025); O*NET projects a decline (&minus;1% or lower) to '
         '2035, which is why CAD is now taught as a tool for many technical jobs rather than as a job in itself.'),
    onet('17-3011.00', 'Architectural and civil drafters', 'median $66,150 (2025); faster than average growth (5&ndash;6%).'),
    onet('17-3026.00', 'Industrial engineering technicians', 'median $66,120 (2025); drawings and models are daily work.'),
]


def offering_table(rows):
    return table(['Institution', 'Its title', 'Credits', 'Notes'], [[r[0], r[1], str(r[2]), r[3]] for r in rows])


# ================================================================ ETI1701
ETI1701_OFF = [
    ('BC', 'Broward College', 'Safety', 3, ''),
    ('CC', 'Chipola College', 'Industrial Safety', 3, 'MSSC CPT holders may receive articulated credit.'),
    ('CFK', 'The College of the Florida Keys', 'Industrial Safety', 3, ''),
    ('DSC', 'Daytona State College', 'Industrial Safety', 3, ''),
    ('EFSC', 'Eastern Florida State College', 'Industrial Safety', 3, 'Eleven units, 4&ndash;5 lecture hours each.'),
    ('GCSC', 'Gulf Coast State College', 'Industrial Safety', 3, 'Offered fall.'),
    ('HC', 'Hillsborough College', 'Industrial Safety', 3, ''),
    ('IRSC', 'Indian River State College', 'Industrial Safety', 3, 'Adds rigging, asbestos awareness, heat stress.'),
    ('MDC', 'Miami Dade College', 'Industrial Safety', 3, ''),
    ('NFC', 'North Florida College', 'Industrial Safety', 3, ''),
    ('PBSC', 'Palm Beach State College', 'Environmental Health &amp; Safety', 3, 'Supervisory and management emphasis.'),
    ('PESC', 'Pensacola State College', 'Industrial Safety', 3, 'Analysis and design of safety programmes.'),
    ('PHSC', 'Pasco-Hernando State College', 'Industrial Safety', 3, '45 class hours (published); MSSC CPT safety module.'),
    ('SCFMS', 'State College of Florida, Manatee-Sarasota', 'Industrial Safety', 3, ''),
    ('SFC', 'Santa Fe College', 'Industrial Safety: Worker and Product', 3, 'Includes 3M safety products.'),
    ('SFSC', 'South Florida State College', 'Industrial Safety (OSHA)', 3, 'Industrial facilities and construction sites.'),
    ('SJRSC', 'St. Johns River State College', 'Industrial Safety', 3, ''),
    ('SPC', 'St. Petersburg College', 'Industrial Safety', 3, ''),
    ('SSCF', 'Seminole State College of Florida', 'Safety for Engineering Technologists', 3, ''),
    ('TSC', 'Tallahassee State College', 'Industrial Safety', 3, ''),
    ('VC', 'Valencia College', 'Industrial Safety', 3, ''),
]
SAFETY_OUT = [
    'Explain the Occupational Safety and Health Act, OSHA standards, inspections, citations and employer and employee '
    'responsibilities.',
    'Identify mechanical, electrical, fire, fall, lifting, pressure and temperature hazards and the controls for each, '
    'including machine guarding and lockout/tagout.',
    'Read safety data sheets and labels under the Hazard Communication standard, and handle and dispose of hazardous '
    'materials correctly.',
    'Select, wear and maintain personal protective equipment for a task.',
    'Recognise ergonomic hazards and the repetitive-strain injuries they cause.',
    'Describe industrial hygiene: airborne contaminants, noise and vibration, confined spaces.',
    'Follow emergency action and fire prevention plans, and report incidents and unsafe conditions.',
]
SAFETY_OPT = [
    'Conduct a safety inspection and recommend corrections (Pasco-Hernando, Polk, Seminole State).',
    'Perform a preliminary hazard analysis or a failure mode and effects analysis (Eastern Florida).',
    'Explain product safety and liability (most colleges using the Goetsch text).',
    'Prepare for the safety module of the MSSC Certified Production Technician credential (Pasco-Hernando, Chipola, Polk, '
    'Lake-Sumter).',
    'Supervise a safety programme: training schedules, records, an SDS library (Palm Beach State, Pensacola State).',
    'Outline rigging, asbestos awareness and heat-stress precautions (Indian River).',
    'Relate environmental rules (Clean Air Act, hazardous waste, ISO 14000) to plant operations.',
]
SAFETY_TOP = ['The OSH Act, OSHA standards and enforcement', 'Accidents, their causes and costs',
              'Mechanical hazards, machine guarding, lockout/tagout', 'Electrical and fire hazards',
              'Falls, lifting and material handling', 'Hazard communication, SDS, hazardous materials',
              'Personal protective equipment', 'Ergonomics', 'Industrial hygiene, noise, confined spaces',
              'Emergency action and incident reporting']
SAFETY_OPTT = ['Product safety and liability', 'Hazard analysis and FMEA', 'Workers&rsquo; compensation',
               'Bloodborne pathogens', 'Environmental regulation and ISO 14000', 'Rigging and heat stress',
               'Safety programme management']
SAFETY_RES = [
    'The text most often filed with the state is David L. Goetsch, <em>Occupational Safety and Health for '
    'Technologists, Engineers, and Managers</em> (Pearson); Pensacola State lists the Keller safety handbooks.',
    a(OUTREACH, 'OSHA Outreach Training Program') + ' (the 10- and 30-hour general industry cards some courses include).',
    a(HAZCOM, 'OSHA Hazard Communication') + ', ' + a(LOTO, '29 CFR 1910.147 lockout/tagout') + ' and ' +
    a(ELEC, 'OSHA electrical safety') + '.',
    a(MSSC, 'MSSC Certified Production Technician') + ', whose safety module several colleges prepare students for.',
]

html = (
    '<h2>Course Description</h2>'
    '<p><strong>ETI1701 Industrial Safety</strong> is a 3-credit lecture course carried by 21 Florida public colleges, '
    'more than any other workplace-safety course in the state. It teaches the hazards of an industrial workplace and '
    'how they are controlled, organised around the federal Occupational Safety and Health Administration (OSHA) '
    'standards. Most colleges use the same description: &ldquo;the theories and principles of occupational safety and '
    'health in a practical and useful real world job related setting&rdquo;, covering OSHA compliance, safety '
    'standards, code enforcement, ergonomic, mechanical, electrical and fire hazards, falling and lifting, industrial '
    'hygiene, radiation, noise, emergencies and environmental safety (' + a(GC_ETI, 'Gulf Coast, ETI 1701') + ').</p>'
    '<p>A second group of colleges (Hillsborough, Pasco-Hernando, Chipola, Santa Fe, Seminole State) describes it in '
    'manufacturing terms, as &ldquo;the skills needed to create and maintain a safe and productive work environment as '
    'defined by OSHA regulations that are applicable to advanced manufacturing facilities&rdquo;, with hazardous '
    'materials emphasised, and Pasco-Hernando says it prepares students for the safety module of the MSSC Certified '
    'Production Technician exam (' + a(PH_1701, 'Pasco-Hernando, ETI 1701') + '). The subject is the same; the second '
    'group spends more time on the practical routines of a plant and less on accident theory and product liability.</p>'
    '<p>It is a first-year course in the Engineering Technology A.S. degree and in industrial, manufacturing and '
    'construction certificates, and has no course prerequisite at the colleges whose entries were read.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3>' + li(SAFETY_OUT) +
    '<h3>Optional Outcomes</h3>' + li(SAFETY_OPT) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li(SAFETY_TOP) + '<h3>Optional Topics</h3>' + li(SAFETY_OPTT) +
    '<h2>Resources &amp; Tools</h2>' + ul(SAFETY_RES) +
    '<h2>Career Pathways</h2>' + ul(SAFETY_CAREERS) +
    '<h2>Where to Learn More</h2>' + ul([
        a(GC_ETI, 'Gulf Coast State College, ETI 1701') + ', ' + a(PH_1701, 'Pasco-Hernando State College, ETI 1701') +
        ' and ' + a(HC, 'Hillsborough College&rsquo;s 2026&ndash;27 catalogue') + ' (course entry, p. 259).',
        'In Florida under other numbers: ' + c('ETI1701C') + ' (the same course with a laboratory, at Lake-Sumter and '
        'Polk State) and ' + c('ETI1710') + ' Occupational Safety (Northwest Florida State).',
        'A similar course, not an equivalent for transfer: ' + a(SAF127, 'Virginia&rsquo;s Community Colleges, SAF 127 '
        'Industrial Safety') + '.',
        a(OUTREACH, 'OSHA Outreach Training Program') + ', free information on the 10- and 30-hour cards.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>'
    '<p>All 21 carriers list ETI 1701 at 3 credits. Pasco-Hernando publishes 45 class hours, the Florida convention for '
    'a 3-credit lecture course; the others do not publish hours. Titles vary (Broward calls it <em>Safety</em>, Palm '
    'Beach State <em>Environmental Health &amp; Safety</em>, Seminole State <em>Safety for Engineering '
    'Technologists</em>), but the number is the same course.</p>' +
    offering_table([(o[0], o[2], o[3], o[4]) for o in ETI1701_OFF]) +
    '<h3>Certification</h3><p>The course is not itself a certification. Some sections include an OSHA 10-hour general '
    'industry card, and several colleges align it to the MSSC CPT safety module; Chipola gives articulated credit to '
    'students who already hold the MSSC CPT. Ask the college which, if any, its section includes.</p>'
    '<h3>Transfer</h3><p>Lake-Sumter and Polk State carry the same course as ' + c('ETI1701C') + ' (with a laboratory); '
    'the two numbers are the same subject. Most of the 21 colleges use ETI 1701 within an A.S. degree, so it counts '
    'toward the technical core rather than general education.</p>'
    + ai('An assistant can summarise an OSHA standard or draft a job hazard analysis. Check every citation against '
         'osha.gov: generated answers often quote superseded rules (MSDS instead of the 2012 SDS format) or give the '
         'construction rule where the general industry rule applies. A hazard analysis is only as good as the walk '
         'through the real work area.')
)
write('ETI1701', {
    'title': 'Industrial Safety', 'html_content': html, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'None at the colleges whose catalogue entries were read. Chipola gives articulated credit to '
                     'students who hold the MSSC Certified Production Technician credential. The same course with a '
                     'laboratory is ETI 1701C (Lake-Sumter, Polk State).',
    'version': '1.0',
    'offering_notes': {
        'summary': '21 Florida public colleges, all at 3 credits. Pasco-Hernando publishes 45 class hours.',
        'hours_source': 'mixed', 'derived_contact_hours': 45,
        'derivation': 'Pasco-Hernando publishes 45; Florida convention is 45 hours for a 3-credit lecture course.',
        'offerings': [off(o[0], o[1], o[2], o[3], o[4], 45 if o[0] == 'PHSC' else None) for o in ETI1701_OFF],
    },
})

# ================================================================ ETI1701C (v1.1, corrected)
html = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-info"><strong>Corrected December 2026.</strong> An earlier version of this page described '
    'a quality assurance course. Both colleges that carry ETI1701C teach Industrial Safety, and this page now says '
    'so.</div>'
    '<p><strong>ETI1701C Industrial Safety</strong> is a 3-credit course carried by Lake-Sumter State College and Polk '
    'State College. Both use the same description: it &ldquo;covers the historical aspects of industrial safety&rdquo;, '
    '&ldquo;reviews the Occupational Safety and Health Administration (OSHA) laws and regulations&rdquo; and '
    '&ldquo;prepares students for an assessment leading to the Manufacturing Skill Standards Council Certified '
    'Production Technician designation (MSSC-CPT)&rdquo;.</p>'
    '<p>It is the same subject as ' + c('ETI1701') + ' Industrial Safety, which 21 Florida colleges carry without the '
    'C suffix. Polk State&rsquo;s course content lists personal protective equipment, fire safety and emergency '
    'response, electrical, tool and equipment safety, lockout/tagout, bloodborne pathogens, hazardous materials, OSHA '
    'standards, safety inspections, hazard communication and ergonomics.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>Polk State&rsquo;s stated objectives:</p>' + li([
        'Describe and apply OSHA standards.',
        'Conduct safety inspections.',
        'Describe safety data sheet information and apply it appropriately.',
        'Know the history and principles of industrial safety.',
        'Identify the state and federal agencies that administer safety rules and regulations.',
        'Understand workers&rsquo; compensation and where and how to file a job-related injury.',
        'Identify safety violations at a local business or institution and recommend corrections.',
    ]) + '<h3>Optional Outcomes</h3>' + li(SAFETY_OUT[1:3] + SAFETY_OPT[3:4]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'History and principles of industrial safety', 'OSHA laws, standards and inspections',
        'Personal protective equipment', 'Fire safety and emergency response',
        'Electrical, tool and major equipment safety', 'Lockout/tagout', 'Bloodborne pathogens',
        'Handling and disposal of hazardous materials', 'Hazard communication and safety data sheets', 'Ergonomics',
        'Workers&rsquo; compensation']) +
    '<h3>Optional Topics</h3>' + li(['MSSC CPT safety module review', 'Industrial hygiene and noise',
                                     'Environmental regulation']) +
    '<h2>Resources &amp; Tools</h2>' + ul(SAFETY_RES[1:]) +
    '<h2>Career Pathways</h2>' + ul(SAFETY_CAREERS) +
    '<h2>Where to Learn More</h2>' + ul([
        'The lecture form at 21 colleges: ' + c('ETI1701') + ' Industrial Safety.',
        a(MSSC, 'MSSC Certified Production Technician') + ', the credential both colleges prepare for.',
        'A similar course, not an equivalent for transfer: ' + a(SAF127, 'Virginia&rsquo;s Community Colleges, SAF 127 '
        'Industrial Safety') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>'
    '<p>Both carriers list it at 3 credits; neither publishes contact hours. 60 is the Florida convention for a '
    '3-credit C course.</p>' + offering_table([
        ('Lake-Sumter State College', 'Industrial Safety', 3, 'No prerequisite listed.'),
        ('Polk State College', 'Industrial Safety', 3, 'Engineering Technology A.S.; MSSC-CPT preparation.')]) +
    '<h3>Transfer</h3><p>ETI 1701C and ETI 1701 are the same course in two packagings; a programme that names one '
    'should accept the other. Ask if a degree audit does not match them.</p>'
    + ai('An assistant can summarise an OSHA standard or explain a safety data sheet. Check every citation against '
         'osha.gov; generated answers often quote superseded rules or mix the construction and general industry '
         'standards.')
)
write('ETI1701C', {
    'title': 'Industrial Safety', 'html_content': html, 'credits': 3, 'contact_hours': 60,
    'prerequisites': 'None listed by Lake-Sumter or Polk State. The same course without a laboratory is ETI 1701 '
                     '(21 colleges).',
    'version': '1.1',
    'offering_notes': {
        'summary': 'Lake-Sumter and Polk State, both 3 credits.', 'hours_source': 'derived',
        'derived_contact_hours': 60, 'derivation': 'Florida convention: 60 hours for a 3-credit C course.',
        'offerings': [off('LSSC', 'Lake-Sumter State College', 'Industrial Safety', 3),
                      off('PSC', 'Polk State College', 'Industrial Safety', 3, 'MSSC-CPT preparation.')],
    },
})

# ================================================================ ETD1320
html = (
    '<h2>Course Description</h2>'
    '<p><strong>ETD1320</strong> is the first course in computer-aided drafting (CAD) at five Florida public colleges, '
    'each 3 credits: Broward (<em>Basic CAD</em>), Chipola and Indian River (<em>Introduction to AutoCAD</em>), '
    'Florida SouthWestern (<em>Computer Aided Drafting</em>) and Tallahassee State (<em>Introduction to CAD</em>). All '
    'five teach it on Autodesk AutoCAD. Indian River&rsquo;s description is typical: students &ldquo;explore AutoCAD '
    'software for 2-dimensional technical drawings&rdquo;, learning &ldquo;elementary procedures, use of menus and '
    'ribbons, and demonstration of drawing commands&rdquo;, with &ldquo;extensive hands-on practice&rdquo;.</p>'
    '<p>Nine other colleges teach the same course as ' + c('ETD1320C') + ', with the laboratory written into the '
    'number (Gulf Coast, for example, schedules 2 lecture and 2 lab hours a week: ' + a(GC_ETD, 'Gulf Coast, ETD') +
    '). Either way the work is done at a CAD workstation.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3>' + li([
        'Set up drawing files: units, limits, templates and layers.',
        'Create and edit drawings with the basic draw and modify commands.',
        'Use display and inquiry commands (zoom, pan, distance, area, properties).',
        'Annotate drawings with dimensions and text.',
        'Output drawings as scaled, plotted hard copy or PDF.',
        'Communicate clearly about basic drafting concepts.',
    ]) + '<h3>Optional Outcomes</h3>' + li([
        'Apply CAD to engineering and architectural drawings (Florida SouthWestern).',
        'Describe the history of CAD and the parts of a CAD workstation (Florida SouthWestern).',
        'Use blocks, attributes and productivity techniques.',
        'Create simple solids by extrusion and revolution (where a college reaches 3D).',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'The AutoCAD interface: ribbon, command line, file management', 'Units, limits, grid, snap and object snaps',
        'Drawing primitives: lines, circles, arcs, polylines', 'Editing: move, copy, trim, extend, offset, fillet, array',
        'Layers, linetypes and lineweights', 'Dimensioning and text', 'Layouts, scale and plotting']) +
    '<h3>Optional Topics</h3>' + li(['Blocks and attributes', 'Hatching and section views',
                                     'Introduction to 3D', 'Architectural versus mechanical drawing conventions']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Autodesk AutoCAD; Autodesk offers free educational licences to students.',
        'Chipola has filed <em>AutoCAD and AutoCAD LT Bible</em> (Finkelstein, Wiley); most colleges use a current '
        'AutoCAD textbook or tutorial set.',
        'A computer that can run AutoCAD, or access to the college&rsquo;s CAD lab.',
    ]) +
    '<h2>Career Pathways</h2>' + ul(CAD_CAREERS) +
    '<h2>Where to Learn More</h2>' + ul([
        a(GC_ETD, 'Gulf Coast State College, ETD courses') + ' (ETD 1320C, the same course with a laboratory).',
        'In Florida under other numbers: ' + c('ETD1320C') + ' Introduction to AutoCAD / CAD (nine colleges); the next '
        'course in the sequence is usually solid modelling, then ' + c('ETD2371') + ' or ' + c('ETD2371C') +
        ' 3D printing.',
        'A similar course, not an equivalent for transfer: ' + a(DRF231, 'Virginia&rsquo;s Community Colleges, DRF 231 '
        'Computer Aided Drafting I') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>'
    '<p>All five carriers list it at 3 credits; none publishes contact hours. 45 is the Florida convention for a '
    '3-credit course without a C suffix, but expect much of the time to be spent at the workstation.</p>' +
    offering_table([
        ('Broward College', 'Basic CAD', 3, 'No prerequisite listed.'),
        ('Chipola College', 'Introduction to AutoCAD', 3, 'Eligibility for MAC 1105.'),
        ('Florida SouthWestern State College', 'Computer Aided Drafting', 3, 'No prerequisite.'),
        ('Indian River State College', 'Introduction to AutoCAD', 3, 'MAT 1033 or higher.'),
        ('Tallahassee State College', 'Introduction to CAD', 3, 'Engineering drawing (EGN 1111C) or consent.'),
    ]) +
    '<h3>Transfer</h3><p>ETD 1320 and ETD 1320C are the same course; the C only records the laboratory. Lecture plus '
    'lab completes exactly as the combined form does. Broward&rsquo;s description still mentions DOS, which is long '
    'gone; the course itself is taught on a current AutoCAD.</p>'
    + ai('Recent AutoCAD releases include assistant features, and a general chatbot can explain a command or write an '
         'AutoLISP routine. Check generated commands in the release you are using (names and options change between '
         'versions), and check every dimension yourself: a drawing that looks right but is drawn off-scale fails in '
         'the shop.')
)
write('ETD1320', {
    'title': 'Introduction to CAD (AutoCAD)', 'html_content': html, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'Varies by college: none at Broward and Florida SouthWestern; eligibility for MAC 1105 at Chipola; '
                     'MAT 1033 or higher at Indian River; engineering drawing (EGN 1111C) or the dean\'s consent '
                     'at Tallahassee State.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Five colleges, all 3 credits, all on AutoCAD.', 'hours_source': 'derived',
        'derived_contact_hours': 45, 'derivation': 'Florida convention: 45 hours for a 3-credit course.',
        'offerings': [off('BC', 'Broward College', 'Basic CAD', 3),
                      off('CC', 'Chipola College', 'Introduction to AutoCAD', 3, 'Eligibility for MAC 1105.'),
                      off('FSWSC', 'Florida SouthWestern State College', 'Computer Aided Drafting', 3),
                      off('IRSC', 'Indian River State College', 'Introduction to AutoCAD', 3, 'MAT 1033 or higher.'),
                      off('TSC', 'Tallahassee State College', 'Introduction to CAD', 3, 'EGN 1111C or consent.')],
    },
})

# ================================================================ ETD2371
html = (
    '<h2>Course Description</h2>'
    '<p><strong>ETD2371</strong> is an introductory course in additive manufacturing (3D printing) at four Florida '
    'public colleges, each 3 credits: Polk State (<em>Additive Manufacturing</em>), Daytona State (<em>Additive '
    'Manufacturing I</em>), Eastern Florida (<em>Introduction to 3D Printing &amp; Rapid Prototyping</em>) and the '
    'College of Central Florida (<em>Rapid Prototyping Level I</em>). Polk State describes &ldquo;a comprehensive '
    'overview of prototyping and 3D-printing technology, including 3D-modeling software fundamentals, various '
    '3D-printer operations, materials selection, and design considerations for additive manufacturing&rdquo;, with '
    'hands-on projects; Eastern Florida adds printer hardware, slicing, finishing and troubleshooting.</p>'
    '<p>Students arrive already able to model in 3D: Polk State requires ETD 1320C and ETD 2364C, Eastern Florida one '
    'solid modelling course with a C or better, and Daytona State pairs it with SolidWorks II. Central Florida&rsquo;s '
    'version spends more of its time on the modelling itself. Six other colleges teach the subject as ' +
    c('ETD2371C') + ' (for example Gulf Coast&rsquo;s <em>Introduction to 3D Printing</em>, ' + a(GC_ETD, 'Gulf Coast, '
    'ETD') + ').</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3>' + li([
        'Describe the principles of additive manufacturing and how it differs from subtractive machining.',
        'Identify the main printer types (material extrusion, vat photopolymerisation, powder bed fusion and others), '
        'their materials and their industrial applications.',
        'Prepare a solid model for printing and export it as STL or OBJ.',
        'Slice a model, plan a print job and select material, temperatures, speeds and supports.',
        'Set up, operate and maintain a 3D printer, and troubleshoot failed prints.',
        'Produce and finish physical parts in hands-on projects.',
    ]) + '<h3>Optional Outcomes</h3>' + li([
        'Explain the cost and lead-time benefits of additive manufacturing (Daytona State).',
        'Select a printer for an application (Eastern Florida).',
        'Discuss ethical and societal questions raised by 3D printing (Polk State).',
        'Simulate a complete rapid-prototype project from sketch to rendered model (Central Florida).',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'History and principles of additive manufacturing and rapid prototyping', 'Printer types and processes',
        'Materials: filaments, resins, powders', 'Design for additive manufacturing: orientation, supports, tolerances',
        'STL/OBJ export and slicing software', 'Printer setup, operation and maintenance', 'Finishing and troubleshooting']) +
    '<h3>Optional Topics</h3>' + li(['3D scanning', 'Rendering and assembly animation', 'Cost estimating',
                                     'Ethics and intellectual property']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'A solid modelling package (SolidWorks, Inventor or Fusion, whichever the college teaches) and a slicer.',
        'Desktop material-extrusion (FDM) printers; some colleges also have resin printers.',
        'The ISO/ASTM 52900 standard defines the terms and the seven process categories used across the field.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        CAD_CAREERS[0], CAD_CAREERS[2],
        'Prototyping and additive technicians in Florida aerospace, medical device and defence manufacturing, where '
        'printed tooling, fixtures and parts are now common.',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        a(GC_ETD, 'Gulf Coast State College, ETD courses') + ' (ETD 2371C Introduction to 3D Printing).',
        'In Florida under other numbers: ' + c('ETD2371C') + ' (six colleges); the CAD course before it, ' +
        c('ETD1320') + ' / ' + c('ETD1320C') + '.',
        'A similar course, not an equivalent for transfer: ' + a(MEC122, 'Virginia&rsquo;s Community Colleges, MEC 122 '
        '3D Printing for Engineering Design') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>'
    '<p>All four carriers list it at 3 credits; none publishes contact hours. 45 is the Florida convention for a '
    '3-credit course without a C suffix.</p>' + offering_table([
        ('Polk State College', 'Additive Manufacturing', 3, 'Prerequisites ETD 1320C and ETD 2364C (ETD 2364C may be '
         'taken with it).'),
        ('Daytona State College', 'Additive Manufacturing I', 3, 'Taken with ETD 2368C SolidWorks II.'),
        ('Eastern Florida State College', 'Introduction to 3D Printing &amp; Rapid Prototyping', 3, 'One solid '
         'modelling course with a C or higher.'),
        ('College of Central Florida', 'Rapid Prototyping Level I', 3, 'Modelling emphasis.'),
    ]) +
    '<h3>Transfer</h3><p>ETD 2371 and ETD 2371C are the same subject; the C records a laboratory. Because each '
    'college sets a different modelling prerequisite, a transfer student should check that the receiving college '
    'counts their modelling course too.</p>'
    + ai('Generative design and AI-assisted modelling tools are arriving in CAD packages, and a chatbot can suggest '
         'slicer settings. Treat suggested settings as a starting point for your printer and material, and print a '
         'test piece; settings copied from another machine are a common cause of failed prints.')
)
write('ETD2371', {
    'title': 'Additive Manufacturing (3D Printing)', 'html_content': html, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'A solid modelling course, set by each college: ETD 1320C and ETD 2364C at Polk State; one solid '
                     'modelling course with a C or higher at Eastern Florida; taken with ETD 2368C SolidWorks II at '
                     'Daytona State. Central Florida lists none.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Four colleges, all 3 credits.', 'hours_source': 'derived', 'derived_contact_hours': 45,
        'derivation': 'Florida convention: 45 hours for a 3-credit course.',
        'offerings': [off('PSC', 'Polk State College', 'Additive Manufacturing', 3, 'ETD 1320C and ETD 2364C.'),
                      off('DSC', 'Daytona State College', 'Additive Manufacturing I', 3, 'With ETD 2368C.'),
                      off('EFSC', 'Eastern Florida State College', 'Introduction to 3D Printing & Rapid Prototyping',
                          3, 'One solid modelling course, grade C.'),
                      off('CF', 'College of Central Florida', 'Rapid Prototyping Level I', 3)],
    },
})

# ================================================================ Motors and controls: shared parts
MOTOR_OUT = [
    'Explain magnetism and electromagnetism and how they produce torque in a motor and voltage in a generator.',
    'Describe the construction and classes of DC motors (series, shunt, compound, permanent magnet).',
    'Describe single-phase and three-phase AC motors, induction and synchronous.',
    'Identify starters, contactors, relays, timers, overloads and switches in a motor control circuit.',
    'Read and draw ladder and wiring diagrams for starting, stopping, reversing and jogging a motor.',
    'Work safely on motor circuits, including lockout/tagout.',
]
MOTOR_OPT = [
    'Compare wound-field DC, brushless DC, stepper, induction and synchronous motor control, and PLC control '
    '(South Florida State, State College of Florida, St. Johns River).',
    'Set up and program a variable frequency drive (Lake-Sumter, FSCJ, North Florida).',
    'Apply NEMA motor design codes, enclosures and nameplate data, and the National Electrical Code (North Florida, '
    'St. Petersburg).',
    'Inspect, clean, lubricate and test motors, and select a replacement (North Florida, Polk State).',
]
MOTOR_TOP = ['Magnetism and electromagnetism', 'DC motors and generators', 'Single- and three-phase AC motors',
             'Control devices: contactors, starters, relays, timers, overloads', 'Ladder and wiring diagrams',
             'Start/stop, reversing and jogging circuits', 'Motor safety and lockout/tagout']
MOTOR_TOPT = ['Variable frequency drives and DC drives', 'Servo and stepper motors', 'NEMA ratings and the NEC',
              'PLC motor control', 'Troubleshooting with a meter']
MOTOR_RES = [
    'Frank Petruzella, <em>Electric Motors and Control Systems</em> (McGraw Hill), filed by Central Florida and '
    'Seminole State.',
    'Motor control trainers: motors, magnetic starters, push-buttons, timers and a variable frequency drive.',
    a(LOTO, '29 CFR 1910.147 (lockout/tagout)') + ' and ' + a(ELEC, 'OSHA electrical safety') + '.',
]

# ================================================================ ETI1843
html = (
    '<h2>Course Description</h2>'
    '<p><strong>ETI1843 Motors and Controls</strong> is a 3-credit course at three Florida public colleges: South '
    'Florida State, the College of Central Florida and Hillsborough. All three use the same description: it '
    '&ldquo;explores the theory and application of AC and DC motors. It covers how different types of motors operate '
    'and how electronic motor control systems are designed and can be used to improve efficiency in a wide range of '
    'applications&rdquo; (' + a(HC, 'Hillsborough catalogue') + ', p. 260).</p>'
    '<p>It sits in the second term of the Engineering Technology A.S., after an introduction to electricity and '
    'electronics (Central Florida requires EET 1084 Survey of Electronics) and alongside programmable logic '
    'controllers. Five more colleges teach the same course with a laboratory as ' + c('ETI1843C') + ', and four teach '
    'a course of the same title as ' + c('ETS1511') + ' / ' + c('ETS1511C') + '.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>South Florida State&rsquo;s stated outcomes cover the '
    'core:</p>' + li(MOTOR_OUT) + '<h3>Optional Outcomes</h3>' + li(MOTOR_OPT) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li(MOTOR_TOP) + '<h3>Optional Topics</h3>' + li(MOTOR_TOPT) +
    '<h2>Resources &amp; Tools</h2>' + ul(MOTOR_RES) +
    '<h2>Career Pathways</h2>' + ul(MOTOR_CAREERS) +
    '<h2>Where to Learn More</h2>' + ul([
        a(HC, 'Hillsborough College 2026&ndash;27 catalogue') + ' (ETI 1843, p. 260).',
        'In Florida under other numbers: ' + c('ETI1843C') + ' (five colleges, with laboratory), ' + c('ETS1511') +
        ' and ' + c('ETS1511C') + ' Motors and Controls.',
        'Similar courses, not equivalents for transfer: ' + a(ELE159, 'Virginia&rsquo;s Community Colleges, ELE 159 '
        'Electrical Motors') + ' and ' + a(ELE156, 'ELE 156 Electrical Control Systems') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>'
    '<p>All three carriers list it at 3 credits; none publishes contact hours. 45 is the Florida convention for a '
    '3-credit course without a C suffix.</p>' + offering_table([
        ('South Florida State College', 'Motors and Controls', 3, 'No prerequisite listed; e-book with open resources.'),
        ('College of Central Florida', 'Motors and Controls', 3, 'EET 1084 Survey of Electronics.'),
        ('Hillsborough College', 'Motors and Controls', 3, 'Engineering Technology A.S.'),
    ]) +
    '<h3>Transfer</h3><p>The same subject runs under three numbers in Florida: ETI 1843, ETI 1843C and the ETS 1511 '
    'pair. A programme that names one may accept another, but only if asked; keep the syllabus.</p>'
    + ai('An assistant can explain a ladder diagram or walk through a troubleshooting sequence. Never trust generated '
         'wiring for a real starter: check it against the device&rsquo;s wiring diagram and the drawing, and lock out '
         'the circuit before touching it.')
)
write('ETI1843', {
    'title': 'Motors and Controls', 'html_content': html, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'EET 1084 Survey of Electronics at the College of Central Florida; none listed at South Florida '
                     'State or Hillsborough, where it follows an introduction to electricity in the A.S. sequence.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Three colleges, all 3 credits.', 'hours_source': 'derived', 'derived_contact_hours': 45,
        'derivation': 'Florida convention: 45 hours for a 3-credit course.',
        'offerings': [off('SFSC', 'South Florida State College', 'Motors and Controls', 3),
                      off('CF', 'College of Central Florida', 'Motors and Controls', 3, 'EET 1084.'),
                      off('HC', 'Hillsborough College', 'Motors and Controls', 3)],
    },
})

# ================================================================ ETI1843C (v1.1, corrected)
html = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-info"><strong>Corrected December 2026.</strong> An earlier version of this page gave 4 '
    'credits and 80 contact hours. Those are a private college&rsquo;s figures; the Florida public colleges that carry '
    'ETI1843C list it at 3 credits (Lake-Sumter at 2).</div>'
    '<p><strong>ETI1843C Motors and Controls</strong> is an integrated lecture and laboratory course at five Florida '
    'public colleges. Most use the statewide description: it &ldquo;explores the theory and application of AC and DC '
    'motors&rdquo; and &ldquo;how electronic motor control systems are designed and can be used to improve '
    'efficiency&rdquo;. Lake-Sumter adds single-phase and three-phase motors, remote and local control, forward and '
    'reversing starters, DC drives and variable frequency drives, with &ldquo;wiring and troubleshooting exercises of '
    'electric three-phase motor control circuits&rdquo; in the laboratory. Daytona State&rsquo;s version leans toward '
    'the devices of automation: servo and stepping motors, solenoids, linear motors and actuators, and motor '
    'drives.</p>'
    '<p>The lecture form is ' + c('ETI1843') + ' (three colleges).</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3>' + li(MOTOR_OUT + [
        'Wire and troubleshoot three-phase motor control circuits in the laboratory.']) +
    '<h3>Optional Outcomes</h3>' + li(MOTOR_OPT + [
        'Select, install, maintain and troubleshoot motors and adjustable-speed drives (Daytona State).']) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li(MOTOR_TOP + ['Laboratory wiring and troubleshooting']) +
    '<h3>Optional Topics</h3>' + li(MOTOR_TOPT + ['Solenoids, linear motors and actuators']) +
    '<h2>Resources &amp; Tools</h2>' + ul(MOTOR_RES) +
    '<h2>Career Pathways</h2>' + ul(MOTOR_CAREERS) +
    '<h2>Where to Learn More</h2>' + ul([
        'In Florida under other numbers: ' + c('ETI1843') + ', ' + c('ETS1511') + ' and ' + c('ETS1511C') + '.',
        'Similar courses, not equivalents for transfer: ' + a(ELE159, 'Virginia&rsquo;s Community Colleges, ELE 159 '
        'Electrical Motors') + ' and ' + a(ELE156, 'ELE 156 Electrical Control Systems') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>'
    '<p>Four of the five colleges list it at 3 credits; Lake-Sumter lists 2. None publishes contact hours; 60 is the '
    'Florida convention for a 3-credit C course.</p>' + offering_table([
        ('St. Johns River State College', 'Motors and Controls', 3, 'EET 1084C with a C or higher.'),
        ('Lake-Sumter State College', 'Motors and Controls', 2, 'EET 1084C with a C or higher.'),
        ('State College of Florida, Manatee-Sarasota', 'Motors and Controls', 3, 'EET 1084C.'),
        ('Daytona State College', 'Motors and Controls', 3, 'EET 1021C and MAC 1105.'),
        ('Seminole State College of Florida', 'Motors and Controls', 3, 'EET 1015C; lab fee.'),
    ]) +
    '<h3>Transfer</h3><p>A Lake-Sumter student carries 2 credits where a programme elsewhere may expect 3; check the '
    'degree audit. ETI 1843 is the same subject without a laboratory.</p>'
    + ai('An assistant can explain a ladder diagram or a drive parameter. Check generated wiring against the '
         'device&rsquo;s own diagram, and lock out the circuit before touching it.')
)
write('ETI1843C', {
    'title': 'Motors and Controls', 'html_content': html, 'credits': 3, 'contact_hours': 60,
    'prerequisites': 'An introductory electricity or electronics course: EET 1084C (St. Johns River and Lake-Sumter '
                     'with a C or higher; State College of Florida), EET 1015C (Seminole State), or EET 1021C and MAC '
                     '1105 (Daytona State).',
    'version': '1.1',
    'offering_notes': {
        'summary': 'Five public colleges: four at 3 credits, Lake-Sumter at 2.', 'hours_source': 'derived',
        'derived_contact_hours': 60, 'derivation': 'Florida convention: 60 hours for a 3-credit C course.',
        'offerings': [off('SJRSC', 'St. Johns River State College', 'Motors and Controls', 3, 'EET 1084C, grade C.'),
                      off('LSSC', 'Lake-Sumter State College', 'Motors and Controls', 2, 'EET 1084C, grade C.'),
                      off('SCFMS', 'State College of Florida, Manatee-Sarasota', 'Motors and Controls', 3, 'EET 1084C.'),
                      off('DSC', 'Daytona State College', 'Motors and Controls', 3, 'EET 1021C and MAC 1105.'),
                      off('SSCF', 'Seminole State College of Florida', 'Motors and Controls', 3, 'EET 1015C.')],
    },
})

# ================================================================ ETS1511
html = (
    '<h2>Course Description</h2>'
    '<p><strong>ETS1511 Motors and Controls</strong> is a 3-credit course at two Florida public colleges, and they use '
    'it differently, so read the description for your college.</p>'
    '<h3>North Florida College</h3>'
    '<p>The course &ldquo;develops practical, hands-on knowledge in the theory, operation, installation and '
    'maintenance of the DC and AC electric motors, variable frequency drives (VFDs), and their various types of '
    'manual, magnetic, and electronic controls commonly found in industrial applications today&rdquo;, with NEC and '
    'NEMA codes and standards for motors, controls and enclosures, and &ldquo;limited coverage of '
    'troubleshooting&rdquo;.</p>'
    '<h3>Pasco-Hernando State College</h3>'
    '<p>Since 2026 the course combines two modules (' + a(PH_1511, 'Pasco-Hernando, ETS 1511') + '). <em>Mechanical '
    'Drives I</em> covers motor mounting, key fasteners, V-belt, chain, spur gear and multiple-shaft drives, shaft '
    'speed, rotary power, couplings, belt tension, chain sag, backlash and alignment. <em>Electric Motor Control</em> '
    'covers relay control of AC motors: schematics, start/stop, sequence, reversing and jogging circuits, with motor '
    'safety, lockout/tagout and interlocks. It lists 45 class hours, a lab fee and the prerequisite EET 1084.</p>'
    '<p>So a Pasco-Hernando student covers mechanical power transmission (taught elsewhere in Florida as ' +
    c('ETS2527') + ') and relay control, and less motor theory and drive content than a North Florida student. Four '
    'other colleges teach the subject with a laboratory as ' + c('ETS1511C') + ', and three more as ' + c('ETI1843') +
    '.</p>'
    '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3><p>What both colleges teach:</p>' + li([
        'Identify the components of electrical motor and drive systems and explain how they work.',
        'Read and design relay control circuits and ladder diagrams for starting, stopping and reversing AC motors.',
        'Install, adjust and test motor systems safely, including lockout/tagout.',
        'Calculate speed, torque and power for a motor system.',
    ]) + '<h3>Optional Outcomes</h3>' + li([
        'Name the types and classes of AC and DC motors and relate NEMA design codes and enclosures to them (North '
        'Florida).',
        'Inspect, clean, lubricate and test industrial motors to the manufacturer&rsquo;s procedures (North Florida).',
        'Configure and operate variable frequency drives (North Florida).',
        'Install and align belt, chain and gear drives and couplings, and calculate drive ratios (Pasco-Hernando).',
    ]) +
    '<h2>Major Topics</h2><h3>Required Topics</h3>' + li([
        'AC motor operation', 'Relay control circuits: start/stop, reversing, jogging, sequence',
        'Ladder and wiring diagrams', 'Motor safety and lockout/tagout', 'Speed, torque and power']) +
    '<h3>Optional Topics</h3>' + li([
        'DC motors and drives (North Florida)', 'Variable frequency drives (North Florida)',
        'NEC and NEMA standards (North Florida)', 'Belt, chain and gear drives; couplings and alignment '
        '(Pasco-Hernando)']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Motor control and mechanical drive trainers (Pasco-Hernando&rsquo;s modules follow the industrial trainer '
        'curricula their names suggest).',
        MOTOR_RES[2],
    ]) +
    '<h2>Career Pathways</h2>' + ul(MOTOR_CAREERS[:1] + [
        onet('49-9041.00', 'Industrial machinery mechanics', 'install and maintain the motors, drives and power '
             'transmission on production machinery.')] + MOTOR_CAREERS[3:]) +
    '<h2>Where to Learn More</h2>' + ul([
        a(PH_1511, 'Pasco-Hernando State College, ETS 1511') + ' (2026&ndash;27 catalogue).',
        'In Florida under other numbers: ' + c('ETS1511C') + ' (FSCJ, Polk State, St. Petersburg, Tallahassee State), ' +
        c('ETI1843') + ' and ' + c('ETI1843C') + '; mechanical drives as ' + c('ETS2527') + '.',
        'Similar courses, not equivalents for transfer: ' + a(ELE159, 'Virginia&rsquo;s Community Colleges, ELE 159 '
        'Electrical Motors') + ' and ' + a(ELE156, 'ELE 156 Electrical Control Systems') + '.',
    ]) +
    '<h2>Special Information</h2><h3>Offering Notes</h3>'
    '<p>Both carriers list it at 3 credits. Pasco-Hernando publishes 45 class hours.</p>' + offering_table([
        ('North Florida College', 'Motors and Controls', 3, 'Motors, VFDs, NEC/NEMA.'),
        ('Pasco-Hernando State College', 'Motors and Controls', 3, 'Mechanical Drives I + Electric Motor Control; '
         '45 class hours; prerequisite EET 1084; lab fee.'),
    ]) +
    '<h3>Transfer</h3><p>Because the two colleges cover different halves of the subject, keep the syllabus. A student '
    'moving to a college that teaches motor theory and drives under ETS 1511C or ETI 1843C may find gaps in drives and '
    'DC motors; one moving the other way may meet mechanical drives as new material.</p>'
    + ai('An assistant can explain a ladder diagram or check a belt-drive ratio calculation. Check generated wiring '
         'against the device&rsquo;s own diagram, and lock out the equipment before working on it.')
)
write('ETS1511', {
    'title': 'Motors and Controls', 'html_content': html, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'EET 1084 at Pasco-Hernando (which teaches it as Mechanical Drives I plus Electric Motor Control); '
                     'none listed at North Florida.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'North Florida and Pasco-Hernando, both 3 credits; Pasco-Hernando publishes 45 class hours.',
        'hours_source': 'mixed', 'derived_contact_hours': 45,
        'derivation': 'Pasco-Hernando publishes 45; Florida convention for a 3-credit course.',
        'offerings': [off('NFC', 'North Florida College', 'Motors and Controls', 3),
                      off('PHSC', 'Pasco-Hernando State College', 'Motors and Controls', 3, 'EET 1084; lab fee.', 45)],
    },
})
