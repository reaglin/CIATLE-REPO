# -*- coding: utf-8 -*-
"""Batch 264: COP3375, COP3410C, COP3415, COP4530 (the Python and upper-division data structures numbers).

    python scratchpad/b264_ds.py      (run from Tools/)

Sources (read 2026-12-01):
  SCNS statewide (sw_COP.csv): COP X375 Python Programming Concepts II (prereq COP 2030); COP X410 Data Structures and
    Algorithms Analysis with Python (prereq COP 2035, C); COP X415 Data Structures and Algorithms (prereq COP 3361; Python);
    COP X530 Data Structures and Algorithm Analysis (prereqs CIS 3020, COT 3100, MAC 2233 or MAC 2311).
  Flat file: COP3375 CF, USF; COP3410C FAU, FLPOLY; COP3415 FLPOLY, USF; COP4530 FSU, USF; all 3 cr.
  USF cloud.usf.edu/academic-programs/details/prefix/COP/code/3375, 3415, 4530, 2030, 3514.
  CF 2025-26 catalogue PDF (pr.cf.edu/files/college-catalog/CF-2025-2026-College-Catalog.pdf) p.213 COP3375, p.194 B.A.S. elective.
  FAU Coursedog cache (scratchpad/fau_courses.json): COP3410C and COP3410.
  Florida Poly COP 3415-01 syllabus, Spring 2026 (floridapoly.edu/wp-content/uploads/2026/01/COP-3415-01_SP-2026.pdf): 3 lecture
    hours, 0 lab; prereqs COP 2080 and COP 3337 (C); Drozdek, Data Structures and Algorithms in C++, 4th ed.
  FSU academic-guide.fsu.edu BS Computer Science guide and map; cs.fsu.edu/~myers/cop4530/syllabus.html (Weiss C++ 4th ed.).
  Outside: MIT OCW 6.006 (Spring 2020), OpenDSA server, UMass Lowell AIDA.1010/1020 catalogue entries.
"""
import sys

sys.path.insert(0, 'scratchpad')
from b263_common import li, ul, table, a, c, write, off  # noqa: E402

USF = 'https://cloud.usf.edu/academic-programs/details/prefix/COP/code/%s'
CF_PDF = 'https://pr.cf.edu/files/college-catalog/CF-2025-2026-College-Catalog.pdf'
POLY_SYL = 'https://floridapoly.edu/wp-content/uploads/2026/01/COP-3415-01_SP-2026.pdf'
POLY_TXT = 'https://floridapoly.edu/academics/textbooks/'
FSU_GUIDE = 'https://academic-guide.fsu.edu/program-guide/Computer%20Science,%20BS'
FSU_MAP = 'https://academic-guide.fsu.edu/academic-map/Computer%20Science,%20BS'
FSU_SYL = 'https://www.cs.fsu.edu/~myers/cop4530/syllabus.html'
OCW = 'https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/'
ODSA = 'https://opendsa-server.cs.vt.edu/'
UML1 = 'https://www.uml.edu/catalog/courses/aida/1010/'
UML2 = 'https://www.uml.edu/catalog/courses/aida/1020/'

OFF_HEAD = ['Institution', 'Title there', 'Credits', 'Contact hours']

DS_CAREERS = ul([
    'Software developers (SOC 15-1252), data scientists (15-2051), computer systems analysts (15-1211) and '
    'database administrators (15-1242): choosing the right structure is everyday work, and technical job interviews '
    'test it directly.',
    'Florida employers of computer science and IT graduates include the defence and aerospace firms on the Space Coast '
    'and in Orlando (Lockheed Martin, L3Harris, Northrop Grumman), Tampa Bay financial and health-technology firms, '
    'Jabil, and state and county government.',
])

AI_DS = (
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI coding assistants write a linked list, a binary search tree or a sorting routine in seconds, and they are '
    'usually close to right. This course is where you learn to tell <em>close</em> from <em>right</em>: an off-by-one '
    'error in a heap, a tree that is never rebalanced, a &ldquo;fast&rdquo; solution that is quadratic. Use an assistant '
    'to explain an algorithm a second way or to suggest test cases; write and trace the code you hand in yourself, '
    'and follow the instructor&rsquo;s policy. Exams, and technical interviews, are taken without it.</p>')

# ---------------------------------------------------------------- COP3375
cop3375 = (
    '<h2>Course Description</h2>'
    '<div class="alert alert-warning"><strong>One number, two courses.</strong> Only two Florida public institutions '
    'carry COP3375, and they teach different things under it: the <strong>University of South Florida</strong> teaches '
    '<em>Data Structures and Algorithms with Python</em>, and the <strong>College of Central Florida</strong> teaches '
    '<em>Advanced Programming Concepts</em>, a second Python programming course. The statewide record&rsquo;s title, '
    '<em>Python Programming Concepts II</em>, matches Central Florida&rsquo;s reading. This guide covers both and labels '
    'each. Check your institution&rsquo;s syllabus.</div>'
    '<p>The statewide (SCNS) record for COP X375 reads: &ldquo;This course focuses on the Python language and covers its '
    'features and capabilities in depth.&rdquo; Its prerequisite is COP 2030 (Programming Concepts I). Both carriers '
    'list it at 3 credits as an upper-division course.</p>'
    '<h3>At USF: Data Structures and Algorithms w/ Python</h3>'
    '<p>USF describes it as follows: &ldquo;The course provides a comprehensive understanding of the various data '
    'structures used to store and retrieve data, and which structures to use when. It integrates theoretical study '
    'with hands-on programming to enhance students&rsquo; problem solving skills&rdquo; (' + a(USF % '3375', 'USF COP 3375') +
    '). The prerequisite is COP 2030 Programming Concepts I, USF&rsquo;s first Python course (&ldquo;basic programming '
    'concepts using the Python language&rdquo;, ' + a(USF % '2030', 'USF COP 2030') + '). COP 3375 is in turn the '
    'prerequisite for USF&rsquo;s ' + c('COP3415') + ' Data Structures and Algorithms (minimum grade C-), so at USF it is '
    'the first of two data-structures courses in Python. It is offered by the Bellini College of Artificial '
    'Intelligence, Cybersecurity, and Computing.</p>'
    '<h3>At College of Central Florida: Advanced Programming Concepts</h3>'
    '<p>Central Florida&rsquo;s 2025&ndash;26 catalogue: &ldquo;This hands-on class will teach students the basic concepts '
    'of an object-oriented programming language using a programming language such as python. Students will learn to '
    'create interactive programs using lists, dictionaries and tuples. Students will learn more advanced techniques of '
    'working with files. Finally, students will learn about object oriented programming by manipulating functions and '
    'methods within object classes.&rdquo; Prerequisites: CGS 1100 and ' + c('COP1030') + '. It is a baccalaureate-level '
    'elective in Central Florida&rsquo;s B.A.S. in Business and Organizational Management (' + a(CF_PDF, 'CF catalogue') + ').</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>Both readings share these, because both are a second course in Python:</p>' + li([
        'Write, test and debug Python programs of several hundred lines, organised into functions and modules.',
        'Use Python&rsquo;s built-in collections (lists, tuples, dictionaries, sets) and choose among them for a task.',
        'Read and write files, and handle errors with exceptions.',
        'Define classes with attributes and methods, and use objects to organise a program.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p><strong>USF reading (data structures):</strong></p>' + li([
        'Implement stacks, queues, linked lists, trees and hash tables, and explain how each stores and retrieves data.',
        'Estimate running time with big-O notation and choose a structure for its cost.',
        'Implement and compare searching and sorting algorithms.',
    ]) +
    '<p><strong>Central Florida reading (programming concepts):</strong></p>' + li([
        'Build interactive programs that take and validate user input.',
        'Apply object-oriented ideas (encapsulation, methods, simple inheritance) to business and information-systems '
        'problems.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Python functions, modules and program structure', 'Lists, tuples, dictionaries and sets',
        'Files and exceptions', 'Classes and objects']) +
    '<h3>Optional Topics</h3>' + li([
        'USF: abstract data types; stacks and queues; linked lists; trees; hashing; big-O; searching and sorting',
        'Central Florida: interactive programs; object-oriented design for applications']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Python 3 with an editor or IDE (VS Code, PyCharm, IDLE, Thonny) and Jupyter notebooks.',
        a(ODSA, 'OpenDSA') + ' and ' + a(OCW, 'MIT OCW 6.006') + ' (Python-based) for the data-structures reading.',
        'Textbooks are chosen by the instructor; neither institution names one in its catalogue.',
    ]) +
    '<h2>Career Pathways</h2>' + DS_CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'The institutions&rsquo; own pages: ' + a(USF % '3375', 'USF COP 3375') + '; ' + a(USF % '3415', 'USF COP 3415') +
        ' (the next course); ' + a(CF_PDF, 'College of Central Florida 2025&ndash;26 catalogue') + ' (COP3375 on p.&nbsp;213).',
        'Related numbers on this site: ' + c('COP3415') + ' and ' + c('COP3410C') + ' (other Python data-structures numbers), '
        + c('COP3530') + ' (the most widely used data-structures number), ' + c('COP2047') + ' and ' + c('COP2034') +
        ' (introductory Python).',
        'Similar courses outside Florida (a similar course, not an equivalent for transfer): UMass Lowell ' +
        a(UML1, 'AIDA.1010 Data Structures in Python I') + ' and ' + a(UML2, 'AIDA.1020 Data Structures in Python II') + '.',
        'Free open materials: ' + a(OCW, 'MIT OpenCourseWare 6.006 Introduction to Algorithms') + ' (Python 3; lectures, '
        'problem sets and exams); ' + a(ODSA, 'OpenDSA') + ' (interactive data-structures textbooks with visualisations).',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' + table(OFF_HEAD, [
        ['University of South Florida', 'Data Structures and Algorithms w/ Python', '3', 'not published'],
        ['College of Central Florida', 'Advanced Programming Concepts', '3', 'not published'],
    ]) +
    '<p>Both carry it at 3 credits. Neither publishes contact hours; the guide uses 45, the Florida convention for a '
    '3-credit lecture.</p>'
    '<h3>&#9888; Transfer: the number does not tell you which course you took</h3>'
    '<p>SCNS guarantees transfer only &ldquo;to an institution offering the same course&rdquo;. A Central Florida student '
    'who took COP3375 has a second Python course; a USF student has a first data-structures course. An evaluator '
    'matching on the number cannot tell them apart, so keep the syllabus. A Central Florida COP3375 is unlikely to '
    'satisfy USF&rsquo;s prerequisite for COP 3415 without review.</p>' + AI_DS)

g3375 = {
    'title': 'Data Structures and Algorithms with Python / Advanced Programming Concepts',
    'html_content': cop3375, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'USF: COP 2030 Programming Concepts I (Python). College of Central Florida: CGS 1100 and COP 1030. '
                     'The two institutions teach different courses under this number (USF data structures in Python; '
                     'CF a second Python programming course); keep the syllabus for transfer.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Two public institutions, both 3 credits, teaching different subjects under the number. No published '
                   'contact hours.',
        'hours_source': 'derived', 'derived_contact_hours': 45, 'derivation': 'Florida convention for a 3-credit lecture.',
        'offerings': [
            off('USF', 'University of South Florida', 'Data Structures and Algorithms w/ Python', 3,
                'Prerequisite COP 2030. Leads to COP 3415.'),
            off('CF', 'College of Central Florida', 'Advanced Programming Concepts', 3,
                'Prerequisites CGS 1100 and COP 1030. B.A.S. elective; object-oriented Python.'),
        ]},
}

# ---------------------------------------------------------------- COP3410C
FAU_PRE = ('(COT 2000C or MAD 2104) and (COP 3035C or CEN 3062C), with minimum grades of &ldquo;C&rdquo;')
cop3410c = (
    '<h2>Course Description</h2>'
    '<p><strong>COP3410C Data Structures and Algorithms Analysis with Python</strong> is an upper-division data '
    'structures course taught in Python. The statewide description, which Florida Atlantic University prints word for '
    'word: &ldquo;This course is an advanced programming class that covers data structures and algorithm analysis using '
    'the Python programming language. The course covers various data structures (including arrays, linked lists, stacks, '
    'queues, trees) and abstract data types in the design and implementation of computer programs.&rdquo;</p>'
    '<p>Two public institutions are recorded as carrying it, both at 3 credits: <strong>Florida Atlantic University</strong> '
    'and <strong>Florida Polytechnic University</strong>. FAU&rsquo;s prerequisites are ' + FAU_PRE + ': discrete mathematics '
    'and an introductory Python course. FAU also keeps a lecture-only COP3410 with the same description and an older '
    'prerequisite (COP 3035, minimum C); the <code>C</code> form is the current one. Florida Poly&rsquo;s catalogue could '
    'not be read for this guide, and its published syllabi do not include this number, so check with Florida Poly before '
    'relying on it there.</p>'
    '<p>&#9888; FIU uses the bare number <a href="/courses/COP3410">COP3410</a> for a different course, '
    '<em>Computational Thinking</em>. Do not confuse the two.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Implement arrays, linked lists, stacks, queues and trees in Python, and use them through abstract data types.',
        'Analyse the running time of algorithms with big-O notation and compare data structures by cost.',
        'Choose an appropriate data structure for a problem and justify the choice.',
        'Implement and analyse searching and sorting algorithms.',
        'Use recursion to process recursive structures such as trees.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Implement hash tables, heaps and priority queues.',
        'Represent graphs and implement breadth-first and depth-first search.',
        'Use Python&rsquo;s standard library (lists, dictionaries, <code>collections</code>, <code>heapq</code>) and know '
        'the cost of each operation.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Abstract data types and Python classes', 'Algorithm analysis and big-O', 'Arrays and dynamic arrays',
        'Linked lists', 'Stacks and queues', 'Recursion', 'Trees and binary search trees', 'Searching and sorting']) +
    '<h3>Optional Topics</h3>' + li(['Hash tables', 'Heaps and priority queues', 'Graphs and traversal',
                                     'Balanced search trees']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Python 3 with an IDE (PyCharm, VS Code) and a testing framework (<code>unittest</code> or <code>pytest</code>).',
        a(ODSA, 'OpenDSA') + ' for visualisations and exercises; ' + a(OCW, 'MIT OCW 6.006') + ', which also uses Python.',
        'The textbook is the instructor&rsquo;s choice; FAU&rsquo;s catalogue does not name one.',
    ]) +
    '<h2>Career Pathways</h2>' + DS_CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'Related numbers on this site: ' + c('COP3530') + ' (the most widely used data-structures number), ' + c('COP3415') +
        ' and ' + c('COP3375') + ' (other Python data-structures numbers), ' + c('COP3035C') + ' (FAU&rsquo;s introductory '
        'Python prerequisite).',
        'Similar courses outside Florida (a similar course, not an equivalent for transfer): UMass Lowell ' +
        a(UML1, 'AIDA.1010 Data Structures in Python I') + ' and ' + a(UML2, 'AIDA.1020 Data Structures in Python II') + '.',
        'Free open materials: ' + a(OCW, 'MIT OpenCourseWare 6.006 Introduction to Algorithms') + '; ' +
        a(ODSA, 'OpenDSA') + '.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' + table(OFF_HEAD, [
        ['Florida Atlantic University', 'Data Structures and Algorithms Analysis with Python', '3', 'not published'],
        ['Florida Polytechnic University', 'Data Structures and Algorithms Analysis with Python', '3',
         'not published (catalogue not read)'],
    ]) +
    '<p>Both carry it at 3 credits. The <code>C</code> suffix normally marks an integrated lecture and laboratory, but '
    'FAU lists this one with 3 hours a week and no separate laboratory hours. The guide uses 45 contact hours (3 a week '
    'over a 15-week term); expect programming assignments outside class on top of that.</p>'
    '<h3>Relationship to COP3530</h3>'
    '<p>Most Florida computer science programmes use ' + c('COP3530') + ' for data structures. COP3410C covers the same '
    'core structures in Python. Whether one substitutes for the other is a department decision: if you may transfer, ask '
    'the receiving computer science department in writing.</p>' + AI_DS)

g3410c = {
    'title': 'Data Structures and Algorithms Analysis with Python',
    'html_content': cop3410c, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'FAU: (COT 2000C or MAD 2104) and (COP 3035C or CEN 3062C), minimum grades of C: discrete '
                     'mathematics and an introductory Python course. Florida Polytechnic: check its catalogue.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Two public institutions recorded, both 3 credits. FAU lists 3 hours a week; no laboratory hours.',
        'hours_source': 'derived', 'derived_contact_hours': 45,
        'derivation': 'FAU lists 3 contact hours a week; 3 x 15 weeks.',
        'offerings': [
            off('FAU', 'Florida Atlantic University', 'Data Structures and Algorithms Analysis with Python', 3,
                'Prerequisites (COT 2000C or MAD 2104) and (COP 3035C or CEN 3062C), minimum C.'),
            off('FLPOLY', 'Florida Polytechnic University', 'Data Structures and Algorithms Analysis with Python', 3,
                'Catalogue not readable; not found in Spring 2026 syllabi.'),
        ]},
}

# ---------------------------------------------------------------- COP3415
cop3415 = (
    '<h2>Course Description</h2>'
    '<p><strong>COP3415 Data Structures and Algorithms</strong> is a first upper-division course in data structures and '
    'algorithms. The statewide description: &ldquo;This course is intended to be a first course on data structures and '
    'algorithms, implemented using the Python language. As such it deals with abstract data types and data structures. '
    'It also deals with writing algorithms and problem solving.&rdquo; The statewide prerequisite is COP 3361.</p>'
    '<p>Two public institutions carry it, both at 3 credits, and they use <strong>different programming '
    'languages</strong>:</p>' + table(['', 'University of South Florida', 'Florida Polytechnic University'], [
        ['Title', 'Data Structures and Algorithms', 'Data Structures'],
        ['Language', 'Python (USF prints the statewide description)', 'C++ (Spring 2026 syllabus)'],
        ['Prerequisite', c('COP3375') + ' Data Structures and Algorithms w/ Python, minimum C-',
         c('COP2080') + ' Computation Problem Solving in Python and ' + c('COP3337') + ' Object Oriented Programming, '
         'minimum C'],
        ['Textbook', 'not named in the catalogue', 'Drozdek, <em>Data Structures and Algorithms in C++</em>, 4th ed. '
         '(Cengage, 2012)'],
        ['Format', 'not published', '3 lecture hours, no laboratory'],
    ]) +
    '<p>At USF it follows ' + c('COP3375') + ', so a USF student meets data structures twice in Python, the second time '
    'in more depth (' + a(USF % '3415', 'USF COP 3415') + '). At Florida Poly it is the data-structures course of the B.S. '
    'in Computer Science; its syllabus describes it this way: &ldquo;The course studies a variety of useful algorithms and '
    'analyzes their complexity. Students will gain an understanding of principles and data structures that are useful in '
    'algorithm design&rdquo; (' + a(POLY_SYL, 'Florida Poly syllabus, Spring 2026') + ').</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Define abstract data types and implement them with appropriate data structures.',
        'Develop and apply solutions using basic data structures: lists, stacks, queues, trees and hash tables.',
        'Analyse and compare the efficiency of data structures and algorithms with big-O notation.',
        'Write algorithms to solve problems, and debug programs that use the structures.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Florida Poly: write and debug C++ programs that use the structures, and evaluate structures in a team setting '
        '(its listed outcomes).',
        'USF: implement the structures in Python and use Python&rsquo;s built-in types with an understanding of their cost.',
        'Implement graphs, heaps and balanced trees.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Abstract data types', 'Algorithm analysis and big-O', 'Linked lists', 'Stacks and queues', 'Recursion',
        'Trees and binary search trees', 'Hashing', 'Searching and sorting']) +
    '<h3>Optional Topics</h3>' + li(['Heaps and priority queues', 'Balanced trees (AVL, red-black)',
                                     'Graphs and graph algorithms', 'C++ memory management and templates (Florida Poly)']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'USF: Python 3 and an IDE. Florida Poly: a C++ compiler and IDE (g++, Visual Studio, CLion or VS Code).',
        'Florida Poly&rsquo;s text: Adam Drozdek, <em>Data Structures and Algorithms in C++</em>, 4th ed. Check the current '
        'syllabus on ' + a(POLY_TXT, 'Florida Poly&rsquo;s textbook page') + '.',
        a(ODSA, 'OpenDSA') + ' visualisations, which work whatever the language.',
    ]) +
    '<h2>Career Pathways</h2>' + DS_CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'The institutions&rsquo; own pages: ' + a(USF % '3415', 'USF COP 3415') + '; ' + a(POLY_SYL, 'Florida Poly COP 3415 '
        'syllabus (Spring 2026)') + '.',
        'Related numbers on this site: ' + c('COP3375') + ' (USF&rsquo;s first course), ' + c('COP3530') +
        ' (the most widely used data-structures number), ' + c('COP3410C') + ' (another Python data-structures number).',
        'Similar courses outside Florida (a similar course, not an equivalent for transfer): UMass Lowell ' +
        a(UML2, 'AIDA.1020 Data Structures in Python II') + '.',
        'Free open materials: ' + a(OCW, 'MIT OpenCourseWare 6.006 Introduction to Algorithms') + '; ' +
        a(ODSA, 'OpenDSA') + '.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' + table(OFF_HEAD, [
        ['University of South Florida', 'Data Structures and Algorithms', '3', 'not published'],
        ['Florida Polytechnic University', 'Data Structures', '3', '3 lecture hours a week (45), no lab'],
    ]) +
    '<h3>&#9888; Same number, different language</h3>'
    '<p>The statewide record says Python; Florida Poly teaches it in C++. The data structures are the same, so the course '
    'transfers as data structures, but a student moving from USF to a C++ programme (or the reverse) should expect to '
    'practise the other language before the next course. The statewide prerequisite, COP 3361, has no carrier in '
    'Florida; each institution sets its own chain.</p>' + AI_DS)

g3415 = {
    'title': 'Data Structures and Algorithms',
    'html_content': cop3415, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'USF: COP 3375 Data Structures and Algorithms w/ Python, minimum C-. Florida Polytechnic: COP 2080 '
                     'Computation Problem Solving in Python and COP 3337 Object Oriented Programming, minimum C. USF '
                     'teaches it in Python, Florida Poly in C++.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Two public institutions, both 3 credits. Florida Poly publishes 3 lecture hours and no lab.',
        'hours_source': 'mixed', 'derived_contact_hours': 45,
        'derivation': 'Florida Poly: 3 lecture hours a week; 3 x 15 weeks. USF does not publish hours.',
        'offerings': [
            off('USF', 'University of South Florida', 'Data Structures and Algorithms', 3,
                'Python. Prerequisite COP 3375 (C-).'),
            off('FLPOLY', 'Florida Polytechnic University', 'Data Structures', 3,
                'C++ (Drozdek). Prerequisites COP 2080 and COP 3337 (C). 3 lecture hours, 0 lab.'),
        ]},
}

# ---------------------------------------------------------------- COP4530
cop4530 = (
    '<h2>Course Description</h2>'
    '<p><strong>COP4530 Data Structures</strong> is the senior-numbered data-structures course of the computer science '
    'degrees at Florida State University and the University of South Florida. The statewide title is <em>Data Structures '
    'and Algorithm Analysis</em>, and the statewide description is one line: &ldquo;Provides an overview of data '
    'structures and their implementation.&rdquo; Both carry it at 3 credits, and at both it is a required course for '
    'computer science majors.</p>'
    '<h3>At Florida State: Data Structures, Algorithms, and Generic Programming II</h3>'
    '<p>FSU&rsquo;s catalogue: &ldquo;This course focuses on definition, use, and implementation of generic data structures '
    'using a modern programming language; reusable program components. This course also provides introduction to '
    'analysis of the complexity of algorithms, including sorting and searching.&rdquo; It continues COP 3330 '
    '(<em>Generic Programming I</em>) and is taught in <strong>C++</strong> with class and function templates. A 2026 '
    'syllabus lists the prerequisites as COP 3330 and MAD 2104 Discrete Mathematics, and the text as Weiss, <em>Data '
    'Structures and Algorithm Analysis in C++</em>, 4th ed. (' + a(FSU_SYL, 'FSU COP 4530 syllabus') + '). FSU&rsquo;s '
    'academic map places it in the fourth term of the B.S. in Computer Science and requires a C- or better by the seventh '
    '(' + a(FSU_MAP, 'FSU academic map') + ').</p>'
    '<h3>At USF: Data Structures</h3>'
    '<p>USF: &ldquo;Understand and implement fundamentals of concise data structure and organization for program efficiency, '
    'clarity and simplification. Implementation of different data types and structures. Understanding of current data '
    'structures. Functional programming concepts will be covered.&rdquo; It is restricted to majors, and its prerequisites '
    'are COP 3514 Program Design (a C course), CDA 3103 and COT 3100, each with a <strong>B or better</strong> (' +
    a(USF % '4530', 'USF COP 4530') + ').</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Define abstract data types and implement them: vectors and lists, stacks, queues, trees, priority queues, maps '
        'and sets.',
        'Analyse the time and space complexity of algorithms, and compare implementations.',
        'Implement and analyse searching and sorting algorithms.',
        'Choose a data structure for a problem on the basis of its operations and their costs.',
        'Write reusable, generic program components.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'FSU: use C++ templates and the Standard Template Library; argue the correctness of algorithms.',
        'USF: apply functional programming concepts to data structures.',
        'Represent graphs and digraphs and implement their algorithms.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Abstract data types', 'Algorithm analysis', 'Vectors, deques and linked lists', 'Stacks and queues',
        'Trees and binary search trees', 'Priority queues and heaps', 'Maps, sets and hash tables', 'Searching and sorting']) +
    '<h3>Optional Topics</h3>' + li(['Graphs and digraphs', 'Generic programming with templates (FSU)',
                                     'Functional programming concepts (USF)', 'Correctness proofs']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'FSU: Mark Allen Weiss, <em>Data Structures and Algorithm Analysis in C++</em>, 4th ed. (Pearson, 2013); a C++ '
        'compiler and the department&rsquo;s Linux servers.',
        'USF: language and text chosen by the instructor; the prerequisite chain is in C.',
        a(ODSA, 'OpenDSA') + ' and ' + a(OCW, 'MIT OCW 6.006') + ' for the algorithms.',
    ]) +
    '<h2>Career Pathways</h2>' + DS_CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'The institutions&rsquo; own pages: ' + a(FSU_GUIDE, 'FSU B.S. Computer Science programme guide') + '; ' +
        a(FSU_SYL, 'FSU COP 4530 syllabus') + '; ' + a(USF % '4530', 'USF COP 4530') + '.',
        'Related numbers on this site: ' + c('COP3530') + ' (the data-structures number most Florida institutions use), ' +
        c('COP3330') + ' (FSU&rsquo;s prerequisite), ' + c('COP3514') + ' (USF&rsquo;s prerequisite), ' + c('COT3100') + '.',
        'Free open materials: ' + a(OCW, 'MIT OpenCourseWare 6.006 Introduction to Algorithms') + '; ' +
        a(ODSA, 'OpenDSA') + '.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' + table(OFF_HEAD, [
        ['Florida State University', 'Data Structures, Algorithms, and Generic Programming II', '3',
         'not published (meets three times a week)'],
        ['University of South Florida', 'Data Structures', '3', 'not published'],
    ]) +
    '<p>Both carry it at 3 credits. The guide uses 45 contact hours, the Florida convention for a 3-credit lecture.</p>'
    '<h3>&#9888; COP4530 is not COP3530</h3>'
    '<p>Most Florida institutions teach data structures under ' + c('COP3530') + '. FSU and USF use COP4530 instead. '
    'The subject is the same, but SCNS equivalence does not cross numbers, so a transfer student with COP3530 should '
    'ask FSU or USF in writing whether it satisfies COP4530, and a student leaving FSU or USF should carry the syllabus. '
    'At USF, note the B grades the prerequisites require.</p>'
    '<h3>Workload</h3>'
    '<p>FSU&rsquo;s 2026 syllabus requires at least 60% on both the programming average and the exam average for a C- or '
    'better. Expect 8&ndash;12 hours a week of programming and study outside class.</p>' + AI_DS)

g4530 = {
    'title': 'Data Structures',
    'html_content': cop4530, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'FSU: COP 3330 (Generic Programming I) and MAD 2104 Discrete Mathematics; C++. USF: COP 3514, '
                     'CDA 3103 and COT 3100, each with a B or better; majors only. Most other institutions use COP 3530 '
                     'for this subject.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Two public institutions, both 3 credits, both required for the computer science major. No published '
                   'contact hours.',
        'hours_source': 'derived', 'derived_contact_hours': 45, 'derivation': 'Florida convention for a 3-credit lecture.',
        'offerings': [
            off('FSU', 'Florida State University', 'Data Structures, Algorithms, and Generic Programming II', 3,
                'C++ (Weiss). Prerequisites COP 3330 and MAD 2104.'),
            off('USF', 'University of South Florida', 'Data Structures', 3,
                'Majors only. Prerequisites COP 3514, CDA 3103, COT 3100, each B or better.'),
        ]},
}

for cid, g in (('COP3375', g3375), ('COP3410C', g3410c), ('COP3415', g3415), ('COP4530', g4530)):
    write(cid, g)
