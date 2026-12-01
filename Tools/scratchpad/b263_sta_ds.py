# -*- coding: utf-8 -*-
"""Batch 263: STA3032 Probability and Statistics for Engineers; COP3538 Data Structures for IT; COP2535 Data Structures.

    python scratchpad/b263_sta_ds.py      (run from Tools/)

Sources (read 2026-12-01):
  SCNS statewide (sw_STA.csv, sw_COP.csv): STA X032 topics (probability, random variables, estimation and testing,
    multiple regression, engineering applications; prereq "the calculus sequence"; common prerequisite flag Y);
    STA X033 for computer science (FIU only); COP X538 (lists, stacks, queues, BSTs, hash tables, internal sorting;
    "not acceptable for credit for CS majors"; prereq "Programming II (IT)"); COP X535 (run-time analysis, linked
    lists, trees, multilinked structures, heaps).
  Flat file: STA3032 FLPOLY 3, FSU 3-5 (no single value), UCF 3 (+ honors), UF 3, UNF 3; FAMU and UWF rows deleted.
  UNF course API cache scratchpad/unf_courses_2026-2027.json (STA3032 description, prereq MAC 2312, courses requiring it).
  ucf.edu/degree/mechanical-engineering-bsme/, industrial-engineering-bsie/, civil-engineering-bsce/ (STA3032, min C).
  academic-guide.fsu.edu program guides: Civil (STA 3032 "Applied Statistics for Engineers & Scientists" one option),
    Industrial (EGN 3443), Electrical (EEL 4021).
  UF and Florida Poly catalogues unreachable (search snippets only: UF prereq MAC 2311; Poly text Walpole 9e) - not used.
  catalog.fiu.edu/courses/0133971 (COP3538), 0134041 (COP3530); cec.fiu.edu IT flowcharts (COP3538 not listed).
  fsw.edu/assets/pdf/academics/programs/bas-ist/FSW%20BAS%20ISTC%20Sequence%202025-26.pdf (COP 3538 in BAS IST
    programming concentration).
  chipola.edu/archived-course-syllabi/cop2535/ and COP-2535.pdf (C++, prereq COP 2224, A.S. CIT and NST).
  SJR (search snippet only: B.A.S. IST Software Application Development, prereq COP 2551) and Santa Fe: not read.
  Outside: MIT OCW 18.05 Spring 2022; NIST/SEMATECH e-Handbook chapter 4; OpenDSA; MIT OCW 6.006 Spring 2020;
    opendatastructures.org; visualgo.net.
"""
import sys

sys.path.insert(0, 'scratchpad')
from b263_common import li, ul, table, a, c, write, off  # noqa: E402

UCF_ME = 'https://www.ucf.edu/degree/mechanical-engineering-bsme/'
UCF_IE = 'https://www.ucf.edu/degree/industrial-engineering-bsie/'
UCF_CE = 'https://www.ucf.edu/degree/civil-engineering-bsce/'
FSU_CE = 'https://academic-guide.fsu.edu/program-guide/Engineering%20(Civil)'
OCW1805 = 'https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/'
NIST = 'https://www.itl.nist.gov/div898/handbook/pmd/pmd.htm'

sta = (
    '<h2>Course Description</h2>'
    '<p><strong>STA3032 Probability and Statistics for Engineers</strong> is the calculus-based probability and '
    'statistics course of Florida&rsquo;s engineering degrees. The statewide topics are &ldquo;probability, random '
    'variables, estimation and hypothesis testing, multiple regression, applications to engineering&rdquo;. UNF '
    'describes it as &ldquo;a survey of the basic concepts in probability and statistics with applications in '
    'electrical, mechanical, and civil engineering. Topics include probability, common discrete and continuous '
    'probability distributions, estimation and hypothesis testing, and simple regression&rdquo;.</p>'
    '<p>Five state universities carry it: <strong>Florida Polytechnic</strong> (<em>Probability and '
    'Statistics</em>), <strong>Florida State</strong> (whose engineering guides now call it <em>Applied Statistics '
    'for Engineers &amp; Scientists</em>), <strong>UCF</strong> (<em>Probability and Statistics for Engineers</em>, '
    'with an honors section), <strong>UF</strong> (<em>Engineering Statistics</em>) and <strong>UNF</strong> '
    '(<em>Probability and Statistics for Engineers</em>). The statewide record marks it a <strong>common '
    'prerequisite</strong>.</p>'
    '<p>Who takes it differs by school. UCF lists it in the core of its mechanical, industrial and civil '
    'engineering degrees with a minimum grade of C (' + a(UCF_ME, 'mechanical') + ', ' + a(UCF_IE, 'industrial') +
    ', ' + a(UCF_CE, 'civil') + '). At UNF it is required by industrial and manufacturing courses and is one '
    'route into the mechanical capstone. At FSU it is one choice for civil engineering (' + a(FSU_CE, 'FSU '
    'programme guide') + '), while FSU&rsquo;s industrial engineers take ' + c('EGN3443') + ' and its electrical '
    'engineers take ' + c('EEL4021') + '. UNF notes it cannot count toward a mathematics or statistics major.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Describe and summarise engineering data numerically and graphically.',
        'Apply the rules of probability, conditional probability, independence and Bayes&rsquo; theorem.',
        'Work with discrete and continuous random variables: probability functions, expectation and variance.',
        'Use the common distributions (binomial, Poisson, normal, exponential and others) to model engineering '
        'quantities.',
        'Explain sampling distributions and the central limit theorem.',
        'Construct and interpret confidence intervals for means, proportions and variances.',
        'Carry out and interpret hypothesis tests, including p-values and the two kinds of error.',
        'Fit and interpret a regression model and judge its adequacy.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Fit multiple regression models (in the statewide description; UNF names simple regression).',
        'Use joint distributions, covariance and correlation.',
        'Analyse designed experiments with analysis of variance.',
        'Apply statistical process control and reliability to engineering problems.',
        'Analyse data with software (R, MATLAB, Python, Minitab or Excel).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Descriptive statistics', 'Probability and counting', 'Conditional probability and Bayes&rsquo; theorem',
        'Discrete random variables and distributions', 'Continuous random variables and distributions',
        'Expectation and variance', 'Sampling distributions and the central limit theorem',
        'Confidence intervals', 'Hypothesis testing', 'Linear regression and correlation']) +
    '<h3>Optional Topics</h3>' + li([
        'Multiple regression', 'Joint distributions', 'Analysis of variance and design of experiments',
        'Statistical quality control', 'Reliability', 'Nonparametric methods']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Common textbooks for this course nationally (check the syllabus for the one used): Montgomery and Runger, '
        '<em>Applied Statistics and Probability for Engineers</em>; Walpole, Myers, Myers and Ye, <em>Probability '
        'and Statistics for Engineers and Scientists</em>; Devore, <em>Probability and Statistics for Engineering and '
        'the Sciences</em>.',
        'Statistical software: R and RStudio, Python (NumPy, SciPy, pandas), MATLAB, Minitab or Excel.',
        a(NIST, 'NIST/SEMATECH e-Handbook of Statistical Methods') + ' (free; written for engineers).',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Required for engineers who work with measurement, quality and reliability: industrial engineers (SOC '
        '17-2112), mechanical (17-2141), civil (17-2051) and electrical (17-2071) engineers.',
        'Foundation for quality engineering, Six Sigma, reliability engineering and data analysis roles.',
        'Florida employers who rely on it include manufacturers (Jabil, Lockheed Martin, L3Harris), utilities '
        '(FPL, Duke Energy Florida, TECO), the Florida Department of Transportation and its consultants, and '
        'healthcare systems and logistics firms that hire industrial engineers.',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'The institutions&rsquo; own pages: ' + a(UCF_ME, 'UCF mechanical engineering') + ', ' +
        a(UCF_IE, 'UCF industrial engineering') + ', ' + a(UCF_CE, 'UCF civil engineering') + ', ' +
        a(FSU_CE, 'FSU civil engineering programme guide') + '.',
        'Related numbers on this site: ' + c('STA3033') + ' (probability and statistics for computer science, FIU), ' +
        c('EGN3443') + ' and ' + c('EEL4021') + ' (the engineering-statistics courses FSU uses for industrial and '
        'electrical engineers).',
        'Free open materials: ' + a(OCW1805, 'MIT OpenCourseWare 18.05 Introduction to Probability and Statistics') +
        ' (notes, problem sets and exams with solutions, R tutorials); ' + a(NIST, 'NIST/SEMATECH e-Handbook') + '.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Contact hours'], [
        ['Florida Polytechnic University', 'Probability and Statistics', '3', 'not published in what could be read'],
        ['Florida State University', 'Probability &amp; Statistics for Sciences &amp; Engineering (statewide record); '
                                     'Applied Statistics for Engineers &amp; Scientists (FSU programme guides)',
         '3 in FSU&rsquo;s programme guide; the statewide file records a 3&ndash;5 range', 'not published'],
        ['University of Central Florida', 'Probability and Statistics for Engineers', '3', 'not published'],
        ['University of Florida', 'Engineering Statistics', '3', 'not read'],
        ['University of North Florida', 'Probability and Statistics for Engineers', '3', 'not published'],
    ]) +
    '<p>All carry it at 3 credits except where FSU&rsquo;s entry in the statewide file shows a range; FSU&rsquo;s '
    'programme guide lists it at 3. The guide uses 45 contact hours, the Florida convention for a 3-credit '
    'lecture.</p>'
    '<h3>Prerequisites differ</h3>'
    '<p>The statewide record asks for &ldquo;the calculus sequence&rdquo;. UNF requires Calculus II (MAC 2312). '
    'Check UCF, UF, FSU and Florida Poly&rsquo;s current entries: universities have set it after Calculus I or '
    'Calculus II, and a course that needs integration of probability densities is easier after Calculus II.</p>'
    '<h3>Grades</h3>'
    '<p>UCF requires a C or better. FSU&rsquo;s engineering guides require a C-minus or better on the first attempt '
    'in pre-engineering courses and a C or better in major courses.</p>'
    '<h3>FE exam</h3>'
    '<p>Probability and statistics is a topic area on every discipline&rsquo;s FE (Fundamentals of Engineering) '
    'exam, the first step to a Professional Engineer licence. This course is the main preparation for it.</p>'
    '<h3>Not the same as general statistics</h3>'
    '<p>' + c('STA2023') + ' Elementary Statistics is not calculus-based and does not replace STA3032 in an '
    'engineering degree, though FSU&rsquo;s civil engineering guide accepts it as one choice. Check your '
    'programme.</p>'
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI assistants can write R or Python for a test or a regression in seconds, and explain output. They also '
    'choose the wrong test, ignore assumptions (independence, normality, equal variance) and report results with '
    'false confidence. The engineer&rsquo;s job, which this course teaches, is to choose the method, check its '
    'assumptions and state what the result does and does not support. Use AI to check work and code, not to '
    'replace that judgement; follow the instructor&rsquo;s policy.</p>')

write('STA3032', {
    'title': 'Probability and Statistics for Engineers',
    'html_content': sta,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'Calculus. Statewide record: "the calculus sequence". UNF: MAC 2312 Calculus II. Other universities set it '
        'after Calculus I or II: check the current catalogue. UCF requires a C or better for the degree.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Five state universities, 3 credits (FSU\'s statewide entry shows a 3-5 range; its programme guide '
                   'lists 3). No published contact hours.',
        'hours_source': 'derived', 'derived_contact_hours': 45,
        'derivation': 'Florida convention for a 3-credit lecture.',
        'offerings': [
            off('FLPOLY', 'Florida Polytechnic University', 'Probability and Statistics', 3, 'Catalogue not read.'),
            off('FSU', 'Florida State University', 'Probability & Statistics for Sciences & Engineering', None,
                'Statewide file records 3-5 credits; FSU programme guides list it at 3 as Applied Statistics for '
                'Engineers & Scientists (civil engineering option).'),
            off('UCF', 'University of Central Florida', 'Probability and Statistics for Engineers', 3,
                'Core of BSME, BSIE and BSCE, minimum C; honors section also carried.'),
            off('UF', 'University of Florida', 'Engineering Statistics', 3, 'Catalogue not read.'),
            off('UNF', 'University of North Florida', 'Probability and Statistics for Engineers', 3,
                'Prerequisite MAC 2312.'),
        ],
    },
})

# ---------------------------------------------------------------- data structures
FIU3538 = 'https://catalog.fiu.edu/courses/0133971'
FIU3530 = 'https://catalog.fiu.edu/courses/0134041'
FSW_SEQ = 'https://fsw.edu/assets/pdf/academics/programs/bas-ist/FSW%20BAS%20ISTC%20Sequence%202025-26.pdf'
CHIP = 'https://www.chipola.edu/archived-course-syllabi/cop2535/'
CHIP_PDF = 'https://www.chipola.edu/archived-course-syllabi/cop2535/COP-2535.pdf'
OPENDSA = 'https://opendsa-server.cs.vt.edu/'
OCW6006 = 'https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/'
ODS = 'https://opendatastructures.org/'
VISU = 'https://visualgo.net/en'

DS_FREE = ('Free open materials: ' + a(OPENDSA, 'OpenDSA') + ' (interactive data-structures eTextbooks with '
           'visualisations and exercises); ' + a(ODS, 'Open Data Structures') + ' (a free textbook in Java and '
           'pseudocode editions); ' + a(VISU, 'VisuAlgo') + ' (animations of data structures and algorithms); ' +
           a(OCW6006, 'MIT OpenCourseWare 6.006 Introduction to Algorithms') + ' (for the more mathematical '
                                                                               'treatment).')

DS_AI = (
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI assistants can produce a linked list, a binary search tree or a sorting routine on request, and they '
    'are good at explaining why code is slow. What they cannot do for you is the skill this course grades and '
    'employers interview for: choosing a structure, reasoning about its running time, and tracing it by hand. '
    'Use AI to explain, to generate test cases and to review your code; write the implementations yourself '
    'unless the instructor says otherwise. Technical interviews are still largely done without AI help.</p>')

cop3538 = (
    '<h2>Course Description</h2>'
    '<p><strong>COP3538 Data Structures for IT</strong> is an upper-division data-structures course for '
    'information technology and information systems students. The statewide description: &ldquo;basic concepts of '
    'running time of a program, data structures including lists, stacks, queues, binary search trees, and hash '
    'tables, and internal sorting. Not acceptable for credit for CS majors.&rdquo; FIU prints the same, adding that '
    'the course has additional fees (' + a(FIU3538, 'FIU catalog') + ').</p>'
    '<p>Three public institutions carry it, all at 3 credits: <strong>Florida International University</strong> '
    '(<em>Data Structures Fundamentals</em>), <strong>Florida SouthWestern State College</strong> and '
    '<strong>St. Johns River State College</strong> (both <em>Data Structures for IT</em>). At FSW it sits in the '
    'final year of the programming concentration of the B.A.S. in Information Systems Technology, after '
    'intermediate Java and web and mobile programming courses (' + a(FSW_SEQ, 'FSW programme sequence') + '); at '
    'St. Johns River it belongs to the B.A.S. in Information Systems Technology (software application '
    'development).</p>'
    '<p><strong>How it differs from ' + c('COP3530') + ' Data Structures</strong>, the computer-science course: at '
    'FIU, COP3530 adds abstract data types, n-ary trees, sets and graphs and requires discrete mathematics (' +
    a(FIU3530, 'FIU COP 3530') + '); COP3538 requires programming only and stops short of graphs. Computer '
    'science majors cannot use COP3538 in place of COP3530.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Estimate and compare the running time of programs using big-O notation.',
        'Implement and use lists (array-based and linked), stacks and queues.',
        'Implement and use binary search trees, and explain how their shape affects performance.',
        'Implement and use hash tables, and explain collisions and how they are resolved.',
        'Implement and compare internal sorting algorithms and searching methods.',
        'Choose an appropriate data structure for an information-technology problem and justify the choice.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Use recursion to process lists and trees.',
        'Use the data structures in a language&rsquo;s standard library (Java collections, Python lists and '
        'dictionaries) and know their costs.',
        'Apply data structures to databases, files and web applications.',
        'Introduce heaps, priority queues or graphs.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li(['Running time and big-O', 'Lists: arrays and linked lists', 'Stacks',
                                     'Queues', 'Binary search trees', 'Hash tables', 'Searching',
                                     'Internal sorting']) +
    '<h3>Optional Topics</h3>' + li(['Recursion', 'Heaps and priority queues', 'Graphs', 'Standard-library '
                                                                                         'collections']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'The language is the programme&rsquo;s: Java is likely at FSW (its sequence leads in through intermediate '
        'Java); FIU&rsquo;s prerequisites are Python Programming II (COP 3045) and Computational Thinking (COP '
        '3410). Check the syllabus.',
        'An IDE (IntelliJ IDEA, Eclipse, VS Code or PyCharm) and Git.',
        a(OPENDSA, 'OpenDSA') + ' and ' + a(VISU, 'VisuAlgo') + ' to watch the structures work.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Software and application developers (SOC 15-1252), web developers (15-1254), database administrators '
        '(15-1242) and computer systems analysts (15-1211) all rely on knowing which structure to use.',
        'Florida employers hiring B.A.S. and B.S. IT graduates include hospital systems (Lee Health, NCH, Baptist '
        'Health, Mayo Clinic Jacksonville), banks and insurers, and state and county government.',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'The institutions&rsquo; own pages: ' + a(FIU3538, 'FIU COP 3538') + '; ' +
        a(FSW_SEQ, 'FSW B.A.S. Information Systems Technology sequence') + '.',
        'Related numbers on this site: ' + c('COP3530') + ' (the computer-science course), ' + c('COP2535') +
        ' (a lower-division data-structures course).',
        DS_FREE,
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Contact hours'], [
        ['Florida International University', 'Data Structures Fundamentals', '3', 'not published'],
        ['Florida SouthWestern State College', 'Data Structures for IT', '3', 'not read'],
        ['St. Johns River State College', 'Data Structures for IT', '3', 'not read'],
    ]) +
    '<p>All three carry it at 3 credits. The guide uses 45 contact hours, the Florida convention for a 3-credit '
    'lecture; expect substantial programming outside class.</p>'
    '<h3>Prerequisites</h3>'
    '<p>The statewide record asks for a second programming course (&ldquo;Programming II (IT)&rdquo;). FIU: COP '
    '3410 and COP 3045. FSW and St. Johns River: a second programming course in the B.A.S. sequence; check the '
    'catalogue.</p>'
    '<h3>&#9888; Not for computer science majors</h3>'
    '<p>The statewide record and FIU say COP3538 is not acceptable for credit for computer science majors. A '
    'student who may move into computer science, or apply to a computer science graduate programme, should take '
    + c('COP3530') + ' instead. Even FIU&rsquo;s B.S. in Information Technology software track requires COP3530, '
    'not COP3538.</p>' + DS_AI)

write('COP3538', {
    'title': 'Data Structures for IT',
    'html_content': cop3538,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'A second programming course. FIU: COP 3410 and COP 3045. FSW and St. Johns River: the B.A.S. programme\'s '
        'second programming course (check the catalogue). Not acceptable for credit for computer science majors.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Three public institutions, all 3 credits. No published contact hours.',
        'hours_source': 'derived', 'derived_contact_hours': 45,
        'derivation': 'Florida convention for a 3-credit lecture.',
        'offerings': [
            off('FIU', 'Florida International University', 'Data Structures Fundamentals', 3,
                'Prerequisites COP 3410 and COP 3045; additional fees.'),
            off('FSWSC', 'Florida SouthWestern State College', 'Data Structures for IT', 3,
                'B.A.S. Information Systems Technology, programming concentration.'),
            off('SJRSC', 'St. Johns River State College', 'Data Structures for IT', 3,
                'B.A.S. Information Systems Technology (software application development); entry not read.'),
        ],
    },
})

cop2535 = (
    '<h2>Course Description</h2>'
    '<p><strong>COP2535 Data Structures</strong> is a lower-division data-structures course. The statewide '
    'description lists &ldquo;run-time analysis, algorithm development, program design techniques, linked linear '
    'lists, trees and multilinked structures, heaps&rdquo;. Two state colleges carry it, both at 3 credits:</p>' + ul([
        '<strong>Chipola College</strong> (<em>Introduction to Data Structures and Algorithms</em>): &ldquo;the third '
        'course in computer programming. Topics will include standard data structures, such as lists, queues, '
        'stacks, trees, graphs; associated algorithms; and an introduction to algorithm analysis techniques. A '
        'comparison of pointer-based implementations and array-based implementations will be made.&rdquo; It is '
        'taught in C++ and follows COP 2224; its syllabus maps it to the A.S. degrees in Computer Information '
        'Technology and Network Systems Technology (' + a(CHIP, 'Chipola syllabus') + ').',
        '<strong>Santa Fe College</strong> (<em>Data Structures</em>): its catalogue entry could not be read for '
        'this guide.',
    ]) +
    '<p>It covers much of the ground of the university course ' + c('COP3530') + ' at an introductory level, '
    'usually as a third programming course in a college&rsquo;s own language.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Analyse the running time of algorithms and compare them with big-O notation.',
        'Develop algorithms and design programs in a modular, object-oriented way.',
        'Implement linked lists, and compare pointer-based and array-based implementations.',
        'Implement and use stacks and queues.',
        'Implement and traverse binary trees and other multilinked structures.',
        'Implement heaps and use them for priority queues or sorting.',
        'Implement and compare searching and sorting algorithms.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Use recursion, templates and the C++ Standard Template Library (Chipola).',
        'Represent and traverse graphs (Chipola&rsquo;s description).',
        'Use pointers, classes, polymorphism and exceptions in C++ (Chipola).',
        'Use hash tables.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li(['Algorithm analysis and big-O', 'Program design techniques',
                                     'Linked lists', 'Stacks and queues', 'Trees and binary trees', 'Heaps',
                                     'Searching and sorting']) +
    '<h3>Optional Topics</h3>' + li(['Graphs', 'Recursion', 'Templates and the STL', 'Hash tables',
                                     'Pointers and dynamic memory']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'C++ at Chipola (zero textbook cost in its 2023&ndash;24 syllabus): a C++ compiler and IDE such as Visual '
        'Studio, Code::Blocks or VS Code. Santa Fe&rsquo;s language was not confirmed.',
        a(OPENDSA, 'OpenDSA') + ', ' + a(ODS, 'Open Data Structures') + ' and ' + a(VISU, 'VisuAlgo') + '.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Leads toward programming and IT roles: computer programmers (SOC 15-1251), software developers (15-1252), '
        'computer support and network specialists (15-1232, 15-1231).',
        'For students heading to a university computer science degree, it is preparation for COP3530 and the '
        'algorithms course that follows.',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'The institutions&rsquo; own pages: ' + a(CHIP, 'Chipola COP 2535 syllabus') + ' (' + a(CHIP_PDF, 'PDF') +
        ').',
        'Related numbers on this site: ' + c('COP3530') + ' (the university computer-science course), ' +
        c('COP3538') + ' (data structures for IT).',
        DS_FREE,
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Contact hours'], [
        ['Chipola College', 'Introduction to Data Structures and Algorithms', '3', 'not published'],
        ['Santa Fe College', 'Data Structures', '3', 'not read'],
    ]) +
    '<p>Both carry it at 3 credits. The guide uses 45 contact hours, the Florida convention for a 3-credit '
    'lecture.</p>'
    '<h3>Prerequisites</h3>'
    '<p>Chipola: COP 2224 (C++), which the department may waive for appropriate coursework or work experience. '
    'Santa Fe: check the catalogue.</p>'
    '<h3>&#9888; Transfer</h3>'
    '<p>COP2535 is a different number from ' + c('COP3530') + ', and the statewide record guarantees transfer only '
    'to institutions offering the same course. A university may accept it for COP3530, give elective credit, or '
    'ask the student to take COP3530; ask the computer science department before relying on it. A student on '
    'an A.S. degree should also know that the A.S. is built for employment, so not every course in it transfers '
    'toward a bachelor&rsquo;s degree.</p>' + DS_AI)

write('COP2535', {
    'title': 'Data Structures',
    'html_content': cop2535,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'A previous programming course. Chipola: COP 2224 (C++), waivable by the department for appropriate '
        'coursework or experience. Santa Fe: check the catalogue.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Chipola and Santa Fe, both 3 credits. No published contact hours.',
        'hours_source': 'derived', 'derived_contact_hours': 45,
        'derivation': 'Florida convention for a 3-credit lecture.',
        'offerings': [
            off('CC', 'Chipola College', 'Introduction to Data Structures and Algorithms', 3,
                'C++; prerequisite COP 2224; A.S. Computer Information Technology and Network Systems Technology.'),
            off('SFC', 'Santa Fe College', 'Data Structures', 3, 'Catalogue entry not read.'),
        ],
    },
})
