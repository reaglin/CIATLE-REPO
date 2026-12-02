# -*- coding: utf-8 -*-
"""Batch 270: ETS2604, ETS2527, ETI1420, ETI1710 (manufacturing technology; scheduled request check), and the
ETI1420C credit correction (4 cr / 80 h had come from Keiser, a private carrier; every public carrier lists 3).

    python scratchpad/b270_build.py      (run from Tools/)

Sources read 2026-12-02:
  SCNS flat file (b270_look.py): ETS2604 GCSC 1 cr, HC/SCFMS/SFSC/SSCF 3; ETS2604C SJRSC/VC/SPC/SFC 3. ETS2527 HC/NFC/SFSC
      3; ETS2527C SJRSC/SFC 3. ETI1420 13 FCS carriers all 3; ETI1420C SJRSC/LSSC/SCFMS/PSC/NFC/SSCF/TSC 3, Keiser (private)
      4. ETI1710 NWFSC only, 3 cr, statewide title OBSERVED SAFETY ENGINEERING. ETI1701 Industrial Safety: 21 carriers.
  Hillsborough 2026-27 catalogue PDF (hcfl.edu/doc/2026-2027-hc-catalog; p.259 ETI 1420, p.261 ETS 2527 and ETS 2604;
      programme pages 139, 164, 174, 182 - AS Engineering Technology, Automation CCC, Mechatronics CCC); 2025-26 the same.
  North Florida 2026-27 catalogue PDF (b249): ETS 2527, 3 credits, 3 hours.
  Gulf Coast ETS and ETI catalogue pages: ETS 2604 1 cr/1 lecture hour with corequisite ETS 2604L (2 cr, 4 lab hours,
      capstone); ETI 1420 Manufacturing Processes, 3 lecture hours, spring, lab fee; ETI 1701 Industrial Safety.
  Seminole State ETS2604 (prereq ETS 1535C, fall); SCF Banner ETS 2604 (Fall 2025); Daytona State ETI1420 (2025-26);
      Pensacola State ETI 1420 (2025-26, AS only); PHSC ETI 1420 (2025-26, 45 class hours, MSSC CPT module);
      St. Petersburg 2024-25 catalogue PDF (b260dl) ETI 1420 Manufacturing Processes and Materials I, no requisites.
  NWFSC and FSCJ Coursedog caches: NWFSC ETI1420 and ETI1710 descriptions and hours; FSCJ ETS2527C outline (no longer a
      flat-file carrier).
  O*NET 17-3024.00/.01, 49-9041.00, 19-5011.00, 19-5012.00 (2025 wages, 2025-35 projections); BLS OOH industrial
      machinery mechanics (via WebFetch; other BLS pages 403).
  OSHA robotics page and Technical Manual IV-4; 1910.147; 1910.219; outreach training page; safety-management page;
      recordkeeping page; Florida area offices page. Florida DFS Division of Workers' Compensation. MSSC CPT 4.0.
  Outside courses read: Sinclair EGR 2252; PCC MT 155; VCCS MEC 112 and SAF 126; QCC MT-122; IVCC MET 1202.
  Not loaded: Broward and Seminole ETI catalogue pages, BLS OOH (403), NCTC RBTC 1305, HFCC TAMT-110, MIT OCW 2.008/2.810.
"""
import io
import json
import sys

sys.path.insert(0, 'scratchpad')
from b262_common import li, ul, a, c, write, off, table  # noqa: E402

HC = 'https://www.hcfl.edu/doc/2026-2027-hc-catalog'
GC_ETS = 'https://www.gulfcoast.edu/catalog/current/courses/ets/index.html'
GC_ETI = 'https://www.gulfcoast.edu/catalog/current/courses/eti/index.html'
SSC = 'https://www.seminolestate.edu/catalog/courses/ets2604'
SCF = ('https://banner.scf.edu/ssbprod/bwckctlg.p_disp_course_detail?cat_term_in=202610&subj_code_in=ETS&'
       'crse_numb_in=2604')
DSC = ('https://daytonastate.smartcatalogiq.com/en/2025-2026/college-catalog/course-descriptions/'
       'eti-engineering-tech-indust/1000/eti1420/')
PESC = ('https://pensacolastate.smartcatalogiq.com/en/2025-2026/catalog/courses/'
        'eti-engineering-technology-industrial/1000/eti-1420')
PHSC = ('https://phsc.smartcatalogiq.com/en/2025-2026/catalog-and-student-handbook/courses/'
        'eti-engineering-technology-industrial/1000/eti-1420')
ON_EM = 'https://www.onetonline.org/link/summary/17-3024.00'
ON_ROB = 'https://www.onetonline.org/link/summary/17-3024.01'
ON_IMM = 'https://www.onetonline.org/link/summary/49-9041.00'
ON_IET = 'https://www.onetonline.org/link/summary/17-3026.01'
ON_SS = 'https://www.onetonline.org/link/summary/19-5011.00'
ON_ST = 'https://www.onetonline.org/link/summary/19-5012.00'
BLS_IMM = ('https://www.bls.gov/ooh/installation-maintenance-and-repair/'
           'industrial-machinery-mechanics-and-maintenance-workers-and-millwrights.htm')
OSHA_ROB = 'https://www.osha.gov/robotics'
OTM = 'https://www.osha.gov/otm/section-4-safety-hazards/chapter-4'
LOTO = 'https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147'
PTA = 'https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.219'
OUTREACH = 'https://www.osha.gov/training/outreach'
SAFEMGT = 'https://www.osha.gov/safety-management'
RECORD = 'https://www.osha.gov/recordkeeping'
OSHA_FL = 'https://www.osha.gov/contactus/bystate/FL/areaoffice'
FL_WC = 'https://www.myfloridacfo.com/division/wc'
MSSC = 'https://www.msscusa.org/certification/production-certification-cpt/'
SINC = 'https://sinclair.edu/course/params/subject/EGR/courseNo/2252/'
PCC = 'https://www.pcc.edu/ccog/mt/155/'
VCCS_MEC = 'https://courses.vccs.edu/courses/MEC112-Processes%20of%20Industry'
VCCS_SAF = 'https://courses.vccs.edu/courses/SAF126-Principles%20of%20Industrial%20Safety'
QCC = 'https://www.qcc.cuny.edu/engtech/syllabi/MT122.html'
IVCC = ('https://ivcc.smartcatalogiq.com/en/2023-2024/college-catalog/courses/met-manufacturing-engineering-tech/'
        '1000/met-1202')

NAMES = {
    'BC': 'Broward College', 'CC': 'Chipola College', 'DSC': 'Daytona State College',
    'EFSC': 'Eastern Florida State College', 'GCSC': 'Gulf Coast State College', 'HC': 'Hillsborough College',
    'LSSC': 'Lake-Sumter State College', 'NFC': 'North Florida College', 'NWFSC': 'Northwest Florida State College',
    'PESC': 'Pensacola State College', 'PHSC': 'Pasco-Hernando State College', 'PSC': 'Polk State College',
    'SCFMS': 'State College of Florida, Manatee-Sarasota', 'SFC': 'Santa Fe College',
    'SFSC': 'South Florida State College', 'SJRSC': 'St. Johns River State College', 'SPC': 'St. Petersburg College',
    'SSCF': 'Seminole State College of Florida', 'TSC': 'Tallahassee State College', 'VC': 'Valencia College',
}


def offs(rows):
    return [off(k, NAMES[k], t, cr, n, h) for k, t, cr, n, h in rows]


def offer_table(rows, extra_head=None):
    return table(['Institution', 'Its title', 'Credits', 'Notes'],
                 [[NAMES[k], t, str(cr), n or '&mdash;'] for k, t, cr, n, h in rows])


def ai(text):
    return '<h2>AI Integration (Optional)</h2><p>' + text + ' Follow your instructor&rsquo;s policy on AI use.</p>'


# ================================================================ ETS2604
R2604 = [
    ('GCSC', 'Robotics Applications', 1, '1 lecture hour, with corequisite ETS 2604L Robotics Applications Lab '
     '(Capstone), 2 credits, 4 lab hours: 3 credits together.', 15),
    ('HC', 'Robotics Applications', 3, 'Automation CCC and Mechatronics CCC; elective in the Engineering Technology '
     'A.S.', None),
    ('SCFMS', 'Robotics Applications', 3, '', None),
    ('SFSC', 'Robotics Applications', 3, '', None),
    ('SSCF', 'Robotics Applications', 3, 'Prerequisite ETS 1535C; usually fall.', None),
]
html = (
    '<h2>Course Description</h2>'
    '<p><strong>ETS2604 Robotics Applications</strong> is the introductory industrial robotics course of '
    'Florida&rsquo;s Engineering Technology A.S. degree and its automation and mechatronics certificates. Five state '
    'colleges carry it under this number: Hillsborough, State College of Florida, South Florida State and Seminole '
    'State at 3 credits, and Gulf Coast at 1 lecture credit paired with a 2-credit laboratory. Four more carry the '
    'integrated form, ' + c('ETS2604C') + ' (St. Johns River, Valencia, St. Petersburg, Santa Fe). Both forms sit on '
    'one statewide record, <em>Robotics Applications</em>.</p>'
    '<p>The colleges describe it in nearly the same words. Hillsborough (' + a(HC, '2026-27 catalogue') + '):</p>'
    '<blockquote>&ldquo;This course is designed to introduce students to the basic principles of robots, including '
    'classification, operation, maintenance, troubleshooting and applications in the robotics industry. Students use '
    'hands-on practices to become familiar with sections of a robotic system.&rdquo;</blockquote>'
    '<p>State College of Florida uses the same sentences (' + a(SCF, 'course detail') + '); Seminole State adds '
    'programming to the list (' + a(SSC, 'catalogue') + '); Gulf Coast puts the hands-on practice in its corequisite '
    'laboratory (' + a(GC_ETS, 'catalogue') + '). So even without a C suffix, expect time on a real robot.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    + li([
        'Classify industrial robots by configuration (Cartesian, cylindrical, SCARA, articulated, delta) and by type of '
        'control, and name typical applications for each.',
        'Identify the sections of a robot system: manipulator, drives, controller, teach pendant, end-of-arm tooling and '
        'sensors.',
        'Operate a robot safely: jog it in joint and world coordinates, respect the work envelope and guarding, and '
        'follow lockout/tagout.',
        'Write, test and edit a simple point-to-point program, using inputs and outputs to work with other equipment.',
        'Carry out routine maintenance and troubleshoot common faults.',
        'Describe the main industrial applications: material handling, machine tending, welding, painting, assembly, '
        'inspection.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    + li([
        'Set user and tool frames and use them in a program.',
        'Program with loops, branches, registers and palletizing routines.',
        'Use offline programming or simulation software.',
        'Coordinate a robot with a PLC in a work cell.',
        'Describe collaborative robots and how their safety differs from a guarded cell.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>'
    + li([
        'History and terminology of industrial robots', 'Configurations, work envelopes and degrees of freedom',
        'Drives, controllers, teach pendants and end-of-arm tooling', 'Robot safety, guarding and lockout/tagout',
        'Coordinate systems and jogging', 'Basic programming and I/O', 'Maintenance and troubleshooting',
        'Industrial applications',
    ]) +
    '<h3>Optional Topics</h3>'
    + li(['Frames and position registers', 'Offline programming and simulation', 'Machine vision',
          'PLC integration in a work cell', 'Collaborative robots', 'Work-cell design and cycle time']) +
    '<h2>Resources &amp; Tools</h2>'
    + ul([
        'An industrial or educational robot arm with a teach pendant; the brand varies by college.',
        a(OSHA_ROB, 'OSHA Robotics') + ', which notes that there are &ldquo;no specific OSHA standards for the robotics '
        'industry&rdquo; and that many robot accidents happen during programming, maintenance, setup or adjustment; and '
        'the ' + a(OTM, 'OSHA Technical Manual chapter on industrial robot system safety') + '.',
        a(LOTO, 'OSHA 29 CFR 1910.147, the control of hazardous energy (lockout/tagout)') + '.',
    ]) +
    '<h2>Career Pathways</h2>'
    + ul([
        'Robotics technicians (O*NET ' + a(ON_ROB, '17-3024.01') + '): build, install, test and maintain robotic '
        'equipment. Their figures are those of the parent group, electro-mechanical and mechatronics technologists and '
        'technicians: a median of $73,900 (2025), about 15,700 employed, average growth (3&ndash;4%) and 1,400 openings '
        'over 2025&ndash;35.',
        'Industrial machinery mechanics and maintenance technicians (O*NET ' + a(ON_IMM, '49-9041') + '): the larger '
        'route in, since plant maintenance staff look after the robots on a line. ' + a(BLS_IMM, 'BLS') + ' gives a '
        'median of $64,100 for the group, growth of 14% (much faster than average) for 2025&ndash;35, and a high school '
        'diploma as the entry education; a robotics course is how a candidate stands out.',
        'Automation and controls technicians in Florida manufacturing, distribution centres and aerospace.',
    ]) +
    '<h2>Where to Learn More</h2>'
    + ul([
        a(HC, 'Hillsborough College 2026-27 catalogue') + ': ETS 2604 in the 12-credit Automation CCC (with ETI 1843 '
        'Motors and Controls, ' + c('ETS1542') + ' and ' + c('ETS1535') + ') and the 30-credit Mechatronics CCC; both '
        'apply to the Engineering Technology A.S.',
        a(SSC, 'Seminole State College, ETS2604') + ', ' + a(SCF, 'State College of Florida, ETS 2604') + ' and ' +
        a(GC_ETS, 'Gulf Coast State College, ETS 2604 and ETS 2604L') + '.',
        'In Florida under other numbers: ' + c('ETS2604C') + ' (integrated lecture and laboratory) and ' +
        c('ETS1603C') + ' Fundamentals of Robotics. ' + c('ETS1540') + ' pairs robotics with PLCs.',
        'A similar course, not an equivalent for transfer: ' + a(SINC, 'Sinclair College EGR 2252, Teach Pendant '
        'Robot Programming') + ' (Ohio; 3 credits, two classroom and three lab hours; programs for motion, I/O and '
        'palletizing on Fanuc robots).',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>'
    '<p>Four of the five carriers list ETS2604 at 3 credits. Gulf Coast splits it: ETS 2604 is 1 lecture credit and '
    'its corequisite ETS 2604L is a 2-credit capstone laboratory with 4 lab hours, so a Gulf Coast student takes both '
    'and earns 3. None of the 3-credit carriers publishes contact hours in a page we could read; 45 hours is the Florida '
    'convention for a 3-credit lecture.</p>'
    + offer_table(R2604) +
    '<h3>Three packagings, one course</h3>'
    '<p>ETS2604, ETS2604C and Gulf Coast&rsquo;s ETS 2604 + ETS 2604L share one statewide record and the same '
    'description. They are different packagings of the same course, and credit moves between them as such. If your '
    'college splits it, register for both halves. Seminole State expects ' + c('ETS1535C') + ' Automated Process '
    'Control first; Hillsborough sets no course prerequisite beyond college-level reading, writing and math.</p>'
    '<h3>Certification</h3>'
    '<p>The course is not itself a certification. Robot manufacturers run their own operator and programming training, '
    'and colleges often teach to the brand on their floor. ' + a(MSSC, 'MSSC Certified Production Technician 4.0') +
    ' covers safety, quality, processes and maintenance and lists autonomous robots among its Industry 4.0 '
    'topics.</p>'
    + ai('Robot makers and simulation packages now offer AI help for writing programs and planning paths, and a '
         'general assistant can explain a teach-pendant instruction or a fault code. Two cautions: a generated program '
         'has never seen your cell, its fixtures or its people, so run anything new at reduced speed with the safety '
         'system active; and fault-code explanations vary by controller and software version, so check them against '
         'the manufacturer&rsquo;s manual.')
)
write('ETS2604', {
    'title': 'Robotics Applications', 'html_content': html, 'credits': 3, 'contact_hours': 45,
    'prerequisites': ('Varies: Seminole State requires ETS 1535C Automated Process Control; Hillsborough requires '
                      'college-level reading, writing and math; State College of Florida, South Florida State and Gulf '
                      'Coast list none. At Gulf Coast ETS 2604 is 1 credit and the 2-credit lab ETS 2604L is a '
                      'corequisite. Same course as ETS2604C.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Five state colleges carry ETS2604: four at 3 credits; Gulf Coast at 1 credit with the 2-credit '
                   'corequisite laboratory ETS 2604L.',
        'hours_source': 'derived', 'derived_contact_hours': 45,
        'derivation': 'Florida convention: 45 hours for a 3-credit lecture. Gulf Coast publishes 1 lecture hour a week.',
        'offerings': offs(R2604),
    },
})

# ================================================================ ETS2527
R2527 = [
    ('HC', 'Electromechanical Components and Mechanisms', 3, 'Engineering Technology A.S. (year II) and Mechatronics '
     'CCC.', None),
    ('NFC', 'Electromechanical Components and Mechanism', 3, '3 hours a week.', 45),
    ('SFSC', 'Electromechanical Components and Mechanisms', 3, '', None),
]
html = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-warning"><strong>Read the description, not the title.</strong> Despite the word '
    '&ldquo;electromechanical&rdquo;, both colleges that publish a description of ETS2527 describe a course on '
    'mechanical power transmission: gears, belts, chains and their alignment. Motors and controls are taught in a '
    'separate course at those colleges.</div>'
    '<p><strong>ETS2527 Electromechanical Components and Mechanisms</strong> is a 3-credit course in Florida&rsquo;s '
    'Engineering Technology A.S. and mechatronics programmes, carried by three state colleges under this number '
    '(Hillsborough, North Florida, South Florida State) and by two more as ' + c('ETS2527C') + ' (St. Johns River and '
    'Santa Fe). Hillsborough and North Florida publish the same description (' + a(HC, 'Hillsborough 2026-27 '
    'catalogue') + '; North Florida&rsquo;s 2026-27 catalogue):</p>'
    '<blockquote>&ldquo;This course covers gears and gearboxes, belts and pulleys, chains and sprockets, alignments and '
    'measures found in the industrial environment.&rdquo;</blockquote>'
    '<p>That is the mechanical-drive half of industrial maintenance: how power gets from a motor shaft to the machine, '
    'and how a technician installs, aligns, lubricates and troubleshoots the parts that carry it. At Hillsborough the '
    'electrical half is ETI 1843 Motors and Controls, taken a semester earlier in the same programmes.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    + li([
        'Identify gear types (spur, helical, bevel, worm) and gearboxes, and calculate speed and torque ratios.',
        'Install, tension and align belt drives and chain drives.',
        'Align shafts and couplings using straightedge, dial indicator or laser methods, and explain why misalignment '
        'shortens component life.',
        'Select and install bearings, couplings and seals, and lubricate drive components correctly.',
        'Use precision measuring tools to check runout, backlash and alignment.',
        'Work safely on power-transmission equipment: guarding and lockout/tagout.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    + li([
        'Troubleshoot a drive system from symptoms such as noise, heat, vibration and wear patterns.',
        'Describe linear motion components: lead screws, ball screws, slides and actuators.',
        'Relate mechanical drives to the motors, sensors and controls that run them (the emphasis of the live '
        + c('ETS2527C') + ' guide).',
        'Plan preventive maintenance for a drive train.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>'
    + li(['Mechanical power transmission and safety', 'Gears and gearboxes; speed and torque ratios',
          'Belt drives and pulleys', 'Chain drives and sprockets', 'Shafts, couplings and alignment',
          'Bearings, seals and lubrication', 'Measurement for alignment and fit']) +
    '<h3>Optional Topics</h3>'
    + li(['Vibration and failure analysis basics', 'Clutches and brakes', 'Linear motion systems',
          'Motors and drives as the source of power', 'Preventive and predictive maintenance']) +
    '<h2>Resources &amp; Tools</h2>'
    + ul([
        'A mechanical drives trainer (belt, chain and gear drives on a common base), dial indicators or a laser '
        'alignment kit, feeler gauges, and hand tools.',
        a(PTA, 'OSHA 29 CFR 1910.219, mechanical power-transmission apparatus') + ': the guarding rules for belts, '
        'pulleys, gears, sprockets and chains.',
        a(LOTO, 'OSHA 29 CFR 1910.147, lockout/tagout') + '.',
    ]) +
    '<h2>Career Pathways</h2>'
    + ul([
        'Industrial machinery mechanics and maintenance workers (O*NET ' + a(ON_IMM, '49-9041') + '): the job this '
        'course most directly prepares for. ' + a(BLS_IMM, 'BLS') + ' gives a median of $64,100 for the group, 14% '
        'growth (much faster than average) for 2025&ndash;35, and a high school diploma as the entry education.',
        'Electro-mechanical and mechatronics technicians (O*NET ' + a(ON_EM, '17-3024') + '): a median of $73,900 '
        '(2025), average growth (3&ndash;4%), about 1,400 openings over 2025&ndash;35.',
        'Maintenance technicians in Florida food and beverage plants, distribution centres, utilities, aerospace and '
        'manufacturing.',
    ]) +
    '<h2>Where to Learn More</h2>'
    + ul([
        a(HC, 'Hillsborough College 2026-27 catalogue') + ': ETS 2527 in the Engineering Technology A.S. (year II, '
        'with ETM 2315 Hydraulic and Pneumatic Systems) and in the Mechatronics CCC.',
        'In Florida: ' + c('ETS2527C') + ' (with laboratory); the fluid-power partner ' + c('ETM2315') + '; ' +
        c('ETS1511C') + ' Motors and Controls.',
        'A similar course, not an equivalent for transfer: ' + a(PCC, 'Portland Community College MT 155, Mechanical '
        'Systems') + ' (Oregon; 5 credits), whose outline covers gear drives, speed ratios and torque, belt and chain '
        'drives, couplings and lubrication.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>'
    '<p>All three carriers list it at 3 credits; North Florida gives 3 hours a week, which is 45 contact hours over a '
    'term.</p>'
    + offer_table(R2527) +
    '<h3>The C form</h3>'
    '<p>' + c('ETS2527C') + ' shares the statewide record. Its live guide on this site describes a course weighted '
    'toward motors, relays and sensors. The catalogues for this bare number describe mechanical drives. If you are '
    'moving between the two forms, compare syllabi: a student from one may have covered the half the other expects. '
    'Florida State College at Jacksonville once ran ETS2527C as a capstone covering mechanical devices, hydraulics, '
    'PLCs, motors, pumps and robotics; it no longer appears among its carriers.</p>'
    + ai('An assistant can work a gear-ratio or belt-length problem and explain an alignment method, which is useful '
         'practice. It cannot see the machine. Noise, heat and wear patterns are judged on the floor, and a '
         'manufacturer&rsquo;s torque, tension and lubrication figures override any general figure a model gives.')
)
write('ETS2527', {
    'title': 'Electromechanical Components and Mechanisms', 'html_content': html, 'credits': 3, 'contact_hours': 45,
    'prerequisites': ('Hillsborough requires college-level reading, writing and math skills; no course prerequisite '
                      'is published by Hillsborough or North Florida. Taught as mechanical power transmission (gears, '
                      'belts, chains, alignment); same statewide course as ETS2527C.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Three state colleges carry ETS2527, all at 3 credits; North Florida lists 3 hours a week.',
        'hours_source': 'mixed', 'derived_contact_hours': 45,
        'derivation': 'North Florida publishes 3 hours a week (45 over a 15-week term); the others follow the 3-credit '
                      'lecture convention.',
        'offerings': offs(R2527),
    },
})

# ================================================================ ETI1420
R1420 = [
    ('BC', 'Processes and Materials', 3, '', None),
    ('CC', 'Manufacturing Processes and Materials', 3, '', None),
    ('DSC', 'Manufacturing Processes and Materials', 3, 'Spring and summer.', None),
    ('EFSC', 'Manufacturing Processes and Materials', 3, '', None),
    ('GCSC', 'Manufacturing Processes', 3, '3 lecture hours; spring; lab fee. Honors form ETI 1420H.', 45),
    ('HC', 'Manufacturing Processes and Materials', 3, 'Engineering Technology A.S.; Mechatronics CCC.', None),
    ('NWFSC', 'Properties of Materials and Processes', 3, '3 lecture hours; offered as needed.', 45),
    ('PESC', 'Manufacturing Processes &amp; Materials', 3, 'A.S. only.', None),
    ('PHSC', 'Manufacturing Processes and Materials', 3, '45 class hours; aimed at the MSSC CPT.', 45),
    ('SFC', 'Manufacturing Processes and Materials', 3, '', None),
    ('SFSC', 'Manufacturing Processes and Materials', 3, '', None),
    ('SPC', 'Manufacturing Processes &amp; Materials I', 3, 'No requisites.', None),
    ('SSCF', 'Materials and Processes for Engineering Technology', 3, 'Also carries ETI1420C at 3 credits.', None),
]
html = (
    '<h2>Course Description</h2>'
    '<p><strong>ETI1420 Manufacturing Processes and Materials</strong> is one of the most widely carried courses in '
    'Florida&rsquo;s Engineering Technology A.S. degree: thirteen state colleges list it, all at '
    '<strong>3 credits</strong>, and seven more carry the integrated ' + c('ETI1420C') + '. Its statewide record is '
    '<em>Engineering Materials and Processes</em>. It teaches the materials manufacturers work with and the processes '
    'that turn them into parts.</p>'
    '<p>Daytona State and St. Petersburg use the same description (' + a(DSC, 'Daytona State catalogue') + '):</p>'
    '<blockquote>&ldquo;This course provides coverage of the characteristics, fundamentals, and manufacturing '
    'properties of materials, including metal alloys, polymers, ceramics, and composites. The metal-casting processes '
    'and the shaping and forming processes are also covered along with the machines needed for '
    'manufacturing.&rdquo;</blockquote>'
    '<p>Hillsborough calls it &ldquo;an introduction to modern manufacturing materials, processes and systems&rdquo;, '
    'in which students learn to choose a process &ldquo;given general performance needs and production rates&rdquo; '
    '(' + a(HC, '2026-27 catalogue') + '). The weighting differs from college to college:</p>'
    + table(['Emphasis', 'Colleges', 'What their descriptions stress'], [
        ['Materials and processes together', 'Daytona State, St. Petersburg, Hillsborough, Pensacola State',
         'metals, polymers, ceramics and composites; casting, shaping and forming; machines'],
        ['Processes', 'Gulf Coast (' + a(GC_ETI, 'catalogue') + '), Northwest Florida State',
         'machining, casting, forging, welding, sheet metal and additive manufacturing (Gulf Coast); chip and non-chip '
         'metalworking processes (Northwest Florida State)'],
        ['Manufacturing operations', 'Pasco-Hernando (' + a(PHSC, 'catalogue') + ')',
         'an overview of advanced manufacturing, with lean, Six Sigma, supply chain and basic business practice, '
         'preparing for the MSSC CPT manufacturing module'],
    ]) +
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    + li([
        'Describe the main families of engineering materials (metals, polymers, ceramics, composites) and their '
        'mechanical and physical properties.',
        'Explain the main manufacturing processes: casting, forming and shaping, machining, joining, and additive '
        'manufacturing.',
        'Select a material and a process for a part, given its performance needs and production rate.',
        'Identify the machines and tooling each process uses.',
        'Describe safe practice around manufacturing equipment.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    + li([
        'Interpret tensile, hardness and impact test results.',
        'Explain heat treatment of steels.',
        'Describe production systems, lean manufacturing and supply chains (Pasco-Hernando&rsquo;s emphasis).',
        'Operate basic machine tools in a laboratory (where the college adds lab work or runs the C form).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>'
    + li(['Properties of materials', 'Ferrous and non-ferrous metals', 'Polymers, ceramics and composites',
          'Metal casting', 'Forming and shaping: rolling, forging, extrusion, sheet metal', 'Machining',
          'Welding and joining', 'Additive manufacturing', 'Material and process selection']) +
    '<h3>Optional Topics</h3>'
    + li(['Material testing', 'Heat treatment', 'Powder metallurgy', 'Surface finishing',
          'Production systems, lean and supply chain', 'Cost and production rate']) +
    '<h2>Resources &amp; Tools</h2>'
    + ul([
        'A manufacturing processes textbook; colleges choose their own.',
        'Material samples and, where the college has them, a machine shop, hardness tester or 3D printer.',
        a(MSSC, 'MSSC Certified Production Technician 4.0') + ', whose manufacturing processes module this course '
        'prepares for at Pasco-Hernando.',
    ]) +
    '<h2>Career Pathways</h2>'
    + ul([
        'Industrial engineering technologists and technicians (SOC 17-3026; ' + a(ON_IET, 'O*NET') + '): the group '
        'median is $66,120 (2025), with average growth (3&ndash;4%) over 2025&ndash;35; the Engineering Technology '
        'A.S. is the usual route.',
        'Production technicians and machine operators moving toward process, quality or maintenance roles.',
        'Industrial machinery mechanics (O*NET ' + a(ON_IMM, '49-9041') + '; ' + a(BLS_IMM, 'BLS') + ': a median of '
        '$64,100 and 14% growth for the group).',
    ]) +
    '<h2>Where to Learn More</h2>'
    + ul([
        a(DSC, 'Daytona State College, ETI1420') + ', ' + a(PESC, 'Pensacola State College, ETI 1420') + ', ' +
        a(PHSC, 'Pasco-Hernando State College, ETI 1420') + ' and ' + a(GC_ETI, 'Gulf Coast State College, '
        'ETI 1420') + ' (catalogue entries).',
        'In Florida: ' + c('ETI1420C') + ' (integrated lecture and laboratory); at baccalaureate level, ' +
        c('ETI3421') + ' Materials and Processes.',
        'Similar courses, not equivalents for transfer: ' + a(VCCS_MEC, 'Virginia Community College System MEC 112, '
        'Processes of Industry') + ' (3 credits: machining, casting, forming, molding, welding, inspection); ' +
        a(QCC, 'Queensborough Community College MT-122, Manufacturing Processes') + ' (3 credits, with laboratory); ' +
        a(IVCC, 'Illinois Valley Community College MET 1202') + ' (3 credits, with a machine-tool laboratory).',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>'
    '<p>All thirteen carriers list ETI1420 at 3 credits. Gulf Coast, Northwest Florida State and Pasco-Hernando publish '
    '3 lecture hours a week or 45 class hours.</p>'
    + offer_table(R1420) +
    '<h3>Bare number and C form</h3>'
    '<p>' + c('ETI1420C') + ' shares the statewide record and is carried at 3 credits by St. Johns River, Lake-Sumter, '
    'State College of Florida, Polk State, North Florida, Seminole State and Tallahassee State. The C form adds '
    'laboratory time; credit moves between the two as the same course. Seminole State carries both at 3 credits under '
    'the same title, so ask which section you are in. Gulf Coast&rsquo;s lecture-only course still charges a lab fee.</p>'
    + ai('An assistant is a quick way to compare materials or explain a process, and AI tools increasingly suggest '
         'process parameters. Their figures for strength, hardness, temperatures or feeds are general; a material '
         'datasheet, a standard or the machine manufacturer governs the real part.')
)
write('ETI1420', {
    'title': 'Manufacturing Processes and Materials', 'html_content': html, 'credits': 3, 'contact_hours': 45,
    'prerequisites': ('None listed at Daytona State, St. Petersburg, Pensacola State, Pasco-Hernando, Gulf Coast or '
                      'Northwest Florida State. Same statewide course as ETI1420C (with laboratory).'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Thirteen state colleges carry ETI1420, all at 3 credits.',
        'hours_source': 'mixed', 'derived_contact_hours': 45,
        'derivation': 'Pasco-Hernando publishes 45 class hours; Gulf Coast and Northwest Florida State 3 lecture hours '
                      'a week.',
        'offerings': offs(R1420),
    },
})

# ================================================================ ETI1710
R1710 = [('NWFSC', 'Occupational Safety', 3, '3 lecture hours; fall, spring and summer.', 45)]
html = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>Northwest Florida State '
    'College</em> offers ETI1710 in Florida&rsquo;s public colleges and universities, and it publishes a one-sentence '
    'description. This guide sets out what the record shows and what a course of this kind commonly covers. Check the '
    'college&rsquo;s syllabus before relying on it.</div>'
    '<p><strong>ETI1710 Occupational Safety</strong> is a 3-credit lecture course (3 lecture hours a week) that Northwest '
    'Florida State offers in fall, spring and summer. Its catalogue says:</p>'
    '<blockquote>&ldquo;A basic course in occupational safety and health covering such topics as: theories of accident '
    'causation, workplace hazards, hazard analysis and prevention, accident reporting, OSHA, ergonomics, product '
    'safety, workers&rsquo; compensation, and stress on the job.&rdquo;</blockquote>'
    '<p>The statewide record files the number as <em>Observed Safety Engineering</em>, a label with no description '
    'behind it; the course Northwest Florida State teaches is the general occupational safety course above. '
    'Florida&rsquo;s widely carried course on the same ground is ' + c('ETI1701') + ' Industrial Safety, at 21 state '
    'colleges; Gulf Coast describes it as focused &ldquo;on the theories and principles of occupational safety and '
    'health&rdquo;, with OSHA compliance and ergonomic, mechanical, electrical and fire hazards (' +
    a(GC_ETI, 'catalogue') + ').</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>From the topics Northwest Florida State lists:</p>'
    + li([
        'Explain the main theories of accident causation.',
        'Recognise common workplace hazards and analyse a task or workplace for them.',
        'Choose prevention measures for a hazard.',
        'Describe how workplace injuries and illnesses are reported and recorded.',
        'Explain what OSHA is, what it requires of employers, and the rights it gives workers.',
        'Describe ergonomic hazards and their prevention.',
        'Explain product safety and the employer&rsquo;s and manufacturer&rsquo;s responsibilities.',
        'Describe how workers&rsquo; compensation works.',
        'Describe job stress as a workplace health issue.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>What a course of this kind commonly adds; not confirmed for this course:</p>'
    + li([
        'Use the hierarchy of controls to rank prevention measures.',
        'Carry out a job hazard analysis and an incident investigation.',
        'Describe the elements of a safety and health programme.',
        'Describe specific hazard areas: machine guarding, lockout/tagout, electrical, fire, hazardous materials.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>'
    + li(['Accident causation theories', 'Workplace hazards', 'Hazard analysis and prevention', 'Accident reporting',
          'OSHA', 'Ergonomics', 'Product safety', 'Workers&rsquo; compensation', 'Stress on the job']) +
    '<h3>Optional Topics</h3>'
    + li(['Hierarchy of controls', 'Job hazard analysis', 'Incident investigation', 'Safety and health programmes',
          'Machine guarding and lockout/tagout', 'Hazard communication']) +
    '<h2>Resources &amp; Tools</h2>'
    + ul([
        a(SAFEMGT, 'OSHA, Recommended Practices for Safety and Health Programs') + ': management leadership, worker '
        'participation, hazard identification and assessment, hazard prevention and control.',
        a(RECORD, 'OSHA injury and illness recordkeeping') + '.',
        a(OUTREACH, 'OSHA Outreach Training Program') + ' (the 10- and 30-hour cards). OSHA says none of these courses '
        '&ldquo;is considered a certification&rdquo;.',
    ]) +
    '<h2>Career Pathways</h2>'
    + ul([
        'Occupational health and safety technicians (O*NET ' + a(ON_ST, '19-5012') + '): a median of $61,560 (2025), '
        'about 31,200 employed, much faster than average growth (7% or more) and 3,800 openings over 2025&ndash;35.',
        'Occupational health and safety specialists (O*NET ' + a(ON_SS, '19-5011') + '): a median of $90,150, much '
        'faster than average growth and 17,100 openings; usually a bachelor&rsquo;s degree.',
        'Supervisors and technicians in manufacturing and construction, where a safety course is part of the job.',
    ]) +
    '<h2>Where to Learn More</h2>'
    + ul([
        'In Florida: ' + c('ETI1701') + ' Industrial Safety, the same subject at 21 state colleges.',
        a(OSHA_FL, 'OSHA area offices for Florida') + '. Florida has no state OSHA plan; federal OSHA covers '
        'private-sector employers and workers.',
        a(FL_WC, 'Florida Division of Workers&rsquo; Compensation') + ' (Department of Financial Services).',
        'A similar course, not an equivalent for transfer: ' + a(VCCS_SAF, 'Virginia Community College System SAF 126, '
        'Principles of Industrial Safety') + ' (3 credits: mechanical safeguards, fire prevention, occupational '
        'diseases, protective equipment, safety organisation).',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>'
    + offer_table(R1710) +
    '<h3>Transfer</h3>'
    '<p>ETI1710 and ETI1701 are different numbers, so statewide course numbering does not match them automatically. A '
    'student moving to a programme that requires ETI 1701 should take the syllabus and ask for a course '
    'substitution.</p>'
    '<h3>Florida context</h3>'
    '<p>Federal OSHA enforces workplace safety for private employers in Florida through area offices in Fort '
    'Lauderdale, Jacksonville, Tampa and Orlando. Workers&rsquo; compensation is state law, chapter 440, Florida '
    'Statutes, administered by the Division of Workers&rsquo; Compensation.</p>'
    + ai('AI tools are appearing in safety work: drafting job hazard analyses, sorting incident reports, reading camera '
         'feeds for missing protective equipment. A drafted hazard analysis is a starting list, not an assessment: '
         'hazards are found by looking at the task with the people who do it. Check any regulation a model cites '
         'against the text on osha.gov.')
)
write('ETI1710', {
    'title': 'Occupational Safety', 'html_content': html, 'credits': 3, 'contact_hours': 45,
    'prerequisites': ('None listed. Offered only at Northwest Florida State College (3 credits). The same subject is '
                      'taught statewide as ETI1701 Industrial Safety; ask for a substitution if a programme names that '
                      'number.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Northwest Florida State College is the only carrier: 3 credits, 3 lecture hours.',
        'hours_source': 'published', 'derived_contact_hours': None, 'derivation': '',
        'offerings': offs(R1710),
    },
})

# ================================================================ ETI1420C correction
d = json.load(io.open('drafts/ETI1420C_guide.json', encoding='utf-8'))
d.pop('pushed_utc', None)
note = ('<p>Seven state colleges carry ETI1420C, all at <strong>3 credits</strong>: St. Johns River, Lake-Sumter, '
        'State College of Florida, Polk State, North Florida, Seminole State and Tallahassee State. The lecture form, ' +
        c('ETI1420') + ', is carried by thirteen more at 3 credits. (This guide earlier gave 4 credits; that figure '
        'belongs to a private institution&rsquo;s offering.)</p>')
if 'Seven state colleges carry ETI1420C' not in d['html_content']:
    marker = '<h2>Learning Outcomes</h2>'
    i = d['html_content'].index(marker)
    d['html_content'] = d['html_content'][:i] + note + d['html_content'][i:]
d['credits'], d['contact_hours'], d['version'] = 3, 60, '1.1'
write('ETI1420C', d)
