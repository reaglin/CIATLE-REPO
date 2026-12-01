# -*- coding: utf-8 -*-
"""Batch 263: COP2034, COP2047, COP1047C, the introductory Python numbers.

    python scratchpad/b263_py.py      (run from Tools/)

Sources (read 2026-12-01):
  SCNS statewide (sw_COP.csv): COP_034 Introduction to Programming Using Python (prereq MAC 2311 in the record,
    but its description says no programming background and high-school algebra); COP_047 Python Programming (prereq
    COP 2800; "control and data structures, functions and web implementation"); COP_041 Python 2: Computational
    Methods and Applications (prereq COP2034 or equivalent); COP_048 reserved, no public carrier.
  Flat file: COP2034 FAMU 3, FLPOLY 3, SFSC 3 (new, effective 2026-08-12, with COP2041 Python Programming II),
    SSCF 3; COP2047 EFSC, FIU, PBSC, SSCF, all 3; COP1047C MDC 4, TSC 4.
  seminolestate.edu/catalog/courses/cop2034 and cop2047; catalog.fiu.edu/courses/0380121 (COP2047),
    0380461 (COP3045 Python Programming II); palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/
    cop-computers/2000/cop2047 and its AS 2126 programme page;
    mdc.edu/asa/documents/competencies/pdf/COP1047C%20Pythn%20Programming.pdf (Fall 2025) and the COP2041C PDF.
  Not read: FAMU, Florida Poly, EFSC (403), SFSC, TSC catalogue entries.
  Outside: docs.python.org/3/tutorial/; OpenStax Introduction to Python Programming preface; pythoninstitute.org/pcep;
    MIT OCW 6.100L Fall 2022.
"""
import sys

sys.path.insert(0, 'scratchpad')
from b263_common import li, ul, table, a, c, write, off  # noqa: E402

SSC34 = 'https://www.seminolestate.edu/catalog/courses/cop2034'
SSC47 = 'https://www.seminolestate.edu/catalog/courses/cop2047'
FIU47 = 'https://catalog.fiu.edu/courses/0380121'
FIU3045 = 'https://catalog.fiu.edu/courses/0380461'
PBSC47 = 'https://palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/cop-computers/2000/cop2047'
MDC47 = 'https://www.mdc.edu/asa/documents/competencies/pdf/COP1047C%20Pythn%20Programming.pdf'
PYTUT = 'https://docs.python.org/3/tutorial/'
OSXPY = 'https://openstax.org/books/introduction-python-programming/pages/preface'
PCEP = 'https://pythoninstitute.org/pcep'
OCW = 'https://ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/'

FAMILY = (
    '<h3>&#9888; Five numbers for a first Python course</h3>'
    '<p>Florida files the introductory Python course under several numbers, and the course a student needs '
    'depends on the school: ' + c('COP2034') + ' (FAMU, Florida Poly, South Florida State, Seminole State), ' +
    c('COP2047') + ' (Eastern Florida, FIU, Palm Beach State, Seminole State), ' + c('COP1047C') +
    ' (Miami Dade, Tallahassee State), and the lab-integrated ' + c('COP2034C') + ' (FSCJ, Polk) and ' +
    c('COP2047C') + ' (Valencia). Under the statewide numbering system, <strong>COP2047 and COP1047C are the same '
    'statewide course</strong> (the first digit does not count, and they share one statewide record), and '
    'COP2034 is a separate one. A course under one number does not automatically count for a course under '
    'another, even when both teach beginning Python; ask the receiving school.</p>'
    '<p>The second Python course is ' + c('COP2041') + ' at South Florida State (<em>Python Programming II</em>), '
    + c('COP2041C') + ' at Miami Dade (<em>Python Programming 2</em>: object-oriented programming, NumPy, pandas, '
    'databases and visualisation), and ' + c('COP3045') + ' at FIU (<em>Python Programming II</em>).</p>')

RES = ul([
    'Python 3 (current release) from python.org, with an editor or IDE: IDLE, Thonny, VS Code or PyCharm; '
    'Jupyter Notebook for data work (named in Seminole State&rsquo;s COP2034).',
    'Textbooks vary by section. Widely used: Gaddis, <em>Starting Out with Python</em> (Pearson); Downey, '
    '<em>Think Python</em> (free online); and ' + a(OSXPY, 'OpenStax <em>Introduction to Python Programming</em>') +
    ' (free, 2024, CC BY-NC-SA).',
    a(PYTUT, 'The official Python Tutorial') + ' (written for people who already program a little: use it '
    'alongside the course, not instead of it).',
    'Online autograders or practice sites the instructor assigns (zyBooks, Codio, Gradescope, Replit).',
    'Git and GitHub for keeping and sharing code (some sections).',
])

CAREERS = ul([
    'A first programming course leads into computer programming, software development, data analytics, '
    'cybersecurity and IT programmes. Occupations: software developers (SOC 15-1252), computer programmers '
    '(15-1251), web developers (15-1254), data scientists (15-2051), computer user support specialists (15-1232).',
    'Python is also used throughout engineering, science and business analytics for automation and data '
    'analysis, so the course serves students outside computing.',
    'Florida employers hiring for Python skills include the Space Coast aerospace firms (L3Harris, Lockheed '
    'Martin, Northrop Grumman), simulation and training companies in Orlando, financial-services and health '
    'systems in Tampa, Jacksonville and Miami, and state agencies in Tallahassee.',
])

CERT = (
    '<h3>Certification</h3>'
    '<p>The Python Institute&rsquo;s ' + a(PCEP, 'PCEP Certified Entry-Level Python Programmer') + ' exam (no '
    'prerequisites; 35 questions, 50 minutes) covers fundamentals, control flow, collections, functions and '
    'exceptions, and files and modules, which is close to what these courses teach. It is optional; no Florida '
    'course here requires it.</p>')

AI = (
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI coding assistants (GitHub Copilot, ChatGPT, Claude, Gemini) write beginner Python well, which makes '
    'this the course where using them carelessly costs the most: a student who has the tool write the '
    'assignments does not learn to read, trace and debug code, and the next course and the exams assume that '
    'skill. Good uses: asking for an explanation of an error message, a concept explained another way, or extra '
    'practice problems. Always run and test what an assistant suggests; it can be wrong or out of date. Many '
    'instructors set a written AI policy, and academic-integrity rules apply to code as they do to essays. '
    'Learning to use these tools responsibly is itself becoming part of programming practice.</p>')

LEARN_FREE = ('Free open materials: ' + a(OCW, 'MIT OpenCourseWare 6.100L Introduction to CS and Programming using '
                                                'Python') +
              ' (for students with little or no programming experience); ' + a(OSXPY, 'OpenStax <em>Introduction to '
                                                                                        'Python Programming</em>') +
              '; ' + a(PYTUT, 'the official Python Tutorial') + '.')

OUT_REQ = [
    'Write, run and debug Python programs in an editor or IDE.',
    'Use variables, data types, expressions and operators correctly.',
    'Control program flow with conditionals and loops.',
    'Write and call functions with parameters and return values, and organise a program into functions.',
    'Use lists, tuples, dictionaries and strings to store and process data.',
    'Read from and write to files, and handle input and errors with exceptions.',
    'Plan a solution (pseudocode, step-by-step design) before coding it, and test it.',
]
TOP_REQ = ['Program development: editing, running, debugging', 'Variables, data types and operators',
           'Input and output', 'Decision structures', 'Loops', 'Functions and modules',
           'Strings', 'Lists, tuples and dictionaries', 'Files', 'Exceptions']

# ---------------------------------------------------------------- COP2034
cop2034 = (
    '<h2>Course Description</h2>'
    '<p><strong>COP2034 Introduction to Programming Using Python</strong> is a first programming course taught '
    'in Python. The statewide description calls it &ldquo;an introduction to computational thinking and the art '
    'of computer programming using Python&rdquo;: students learn fundamental programming concepts and systematic '
    'design techniques and use them &ldquo;to write programs that computationally solve and reduce problems&rdquo;. '
    'It says no prior programming background is required and &ldquo;a working knowledge of high school level '
    'algebra is expected&rdquo;.</p>'
    '<p>Four public institutions carry it, all at 3 credits:</p>' + ul([
        '<strong>Florida A&amp;M University</strong> and <strong>Florida Polytechnic University</strong>, under the '
        'statewide title. Their catalogue entries could not be read for this guide.',
        '<strong>Seminole State College</strong>, as <em>Practical Programming with Python</em>: types, variables, '
        'functions, iteration, conditionals, data structures, classes, objects, modules and I/O, worked in several '
        'environments including Jupyter Notebook, with test-driven development, debugging and style, and projects '
        'on &ldquo;enterprise data and document manipulation, web scraping, and data analysis&rdquo; (' +
        a(SSC34, 'Seminole State catalog') + ').',
        '<strong>South Florida State College</strong>, as <em>Python Programming I</em>, new in the statewide '
        'record from August 2026 and paired with a new COP2041 <em>Python Programming II</em>.',
    ]) +
    '<p>&#9888; The statewide record lists MAC 2311 (Calculus I) as a prerequisite, which contradicts its own '
    'description; none of the carrier pages read for this guide names a calculus prerequisite. Check your own '
    'school&rsquo;s entry.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li(['Apply computational thinking: break a problem into steps, recognise '
                                       'patterns, and design an algorithm before coding it.'] + OUT_REQ) +
    '<h3>Optional Outcomes</h3>' + li([
        'Define classes and create objects (named at Seminole State).',
        'Use test-driven development and follow a style guide (Seminole State).',
        'Work in Jupyter Notebook and analyse data with Python libraries (Seminole State).',
        'Scrape data from web pages and manipulate documents (Seminole State).',
        'Apply Python to science and engineering problems (likely emphasis at Florida Poly; not confirmed).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li(['Computational thinking and algorithm design'] + TOP_REQ) +
    '<h3>Optional Topics</h3>' + li(['Classes and objects', 'Test-driven development and style',
                                     'Jupyter Notebook', 'Web scraping', 'Introductory data analysis']) +
    '<h2>Resources &amp; Tools</h2>' + RES +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'The institutions&rsquo; own pages: ' + a(SSC34, 'Seminole State COP 2034') + '.',
        'The other introductory Python numbers on this site: ' + c('COP2047') + ', ' + c('COP1047C') + ', ' +
        c('COP2034C') + '.',
        LEARN_FREE,
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Contact hours'], [
        ['Florida A&amp;M University', 'Introduction to Programming Using Python', '3', 'not published in what '
                                                                                         'could be read'],
        ['Florida Polytechnic University', 'Introduction to Programming Using Python', '3', 'not published in what '
                                                                                              'could be read'],
        ['South Florida State College', 'Python Programming I', '3', 'not read (new from August 2026)'],
        ['Seminole State College', 'Practical Programming with Python', '3', 'not published'],
    ]) +
    '<p>All four carry it at 3 credits. The guide uses 45 contact hours, the Florida convention for a 3-credit '
    'course without a separate lab number; expect several hours a week of programming outside class.</p>' +
    FAMILY +
    '<h3>Seminole State carries two</h3>'
    '<p>Seminole State offers both COP2034 (<em>Practical Programming with Python</em>, the applied course with '
    'data and automation projects) and ' + c('COP2047') + ' (<em>Python Programming</em>, the general '
    'introduction). Neither page names the other as a prerequisite; ask an adviser which one your programme '
    'uses.</p>' + CERT + AI)

write('COP2034', {
    'title': 'Introduction to Programming Using Python',
    'html_content': cop2034,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'Varies. The statewide description expects no programming background and high-school algebra, though the '
        'statewide record also lists MAC 2311; Seminole State\'s catalogue lists no prerequisite. FAMU, Florida '
        'Poly and South Florida State entries not read: check your school\'s catalogue.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Four public institutions, all 3 credits. No published contact hours were found.',
        'hours_source': 'derived', 'derived_contact_hours': 45,
        'derivation': 'Florida convention for a 3-credit course without a separate lab number.',
        'offerings': [
            off('FAMU', 'Florida A&M University', 'Introduction to Programming Using Python', 3,
                'Catalogue entry not read.'),
            off('FLPOLY', 'Florida Polytechnic University', 'Introduction to Programming Using Python', 3,
                'Catalogue entry not read.'),
            off('SFSC', 'South Florida State College', 'Python Programming I', 3,
                'New, effective August 2026; followed by COP2041 Python Programming II.'),
            off('SSCF', 'Seminole State College of Florida', 'Practical Programming with Python', 3,
                'Applied: Jupyter, test-driven development, web scraping, data analysis.'),
        ],
    },
})

# ---------------------------------------------------------------- COP2047
cop2047 = (
    '<h2>Course Description</h2>'
    '<p><strong>COP2047 Python Programming</strong> is an introductory course in the Python language. The '
    'statewide description is &ldquo;an introduction to the Python programming language to include control and data '
    'structures, functions and web implementation&rdquo;. Four public institutions carry it, all at 3 credits, and '
    '<strong>where it sits differs</strong>:</p>' + ul([
        '<strong>Palm Beach State College</strong> (<em>Python Programming</em>): requires COP 1000 with a C or '
        'higher, and covers variables, data types, decision structures, loops, functions, input and output, data '
        'structures and classes, introducing object-oriented programming (' + a(PBSC47, 'Palm Beach State catalog') +
        '). In the A.S. in Computer Programming it is one of the choices for the programming-language elective, '
        'after COP 1000, so at Palm Beach State it is <em>not</em> a first programming course.',
        '<strong>Florida International University</strong> (<em>Python Programming I</em>): &ldquo;introduction to '
        'computer programming using Python including fundamental concepts and systematic design techniques&rdquo;, '
        'with no prerequisite on the course page (' + a(FIU47, 'FIU catalog') + '). It leads to ' + c('COP3045') +
        ' <em>Python Programming II</em> (' + a(FIU3045, 'FIU') + ').',
        '<strong>Seminole State College</strong> (<em>Python Programming</em>): prints the statewide description, '
        'no prerequisite, offered fall, spring and summer (' + a(SSC47, 'Seminole State catalog') + ').',
        '<strong>Eastern Florida State College</strong> (<em>Python Programming</em>): its catalogue entry could not '
        'be read for this guide.',
    ]) +
    '<p>The statewide record still names COP 2800 (Java) as the prerequisite, from when the course was a second '
    'language for students who already programmed; the carriers above no longer require it. ' + c('COP1047C') +
    ' at Miami Dade and Tallahassee State is the same statewide course with a lab.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li(OUT_REQ) +
    '<h3>Optional Outcomes</h3>' + li([
        'Define classes and create objects, and explain basic object-oriented ideas (Palm Beach State).',
        'Build a simple web page or web application in Python (the statewide description&rsquo;s &ldquo;web '
        'implementation&rdquo;).',
        'Use systematic design techniques to solve problems computationally (FIU).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li(TOP_REQ) +
    '<h3>Optional Topics</h3>' + li(['Classes and objects', 'Web implementation in Python',
                                     'Introductory data analysis or visualisation']) +
    '<h2>Resources &amp; Tools</h2>' + RES +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'The institutions&rsquo; own pages: ' + a(PBSC47, 'Palm Beach State COP2047') + '; ' +
        a(FIU47, 'FIU COP 2047') + '; ' + a(SSC47, 'Seminole State COP 2047') + '; ' +
        a(FIU3045, 'FIU COP 3045 Python Programming II') + '.',
        'The other introductory Python numbers on this site: ' + c('COP2034') + ', ' + c('COP1047C') + ', ' +
        c('COP2047C') + '.',
        LEARN_FREE,
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Contact hours'], [
        ['Eastern Florida State College', 'Python Programming', '3', 'not read'],
        ['Florida International University', 'Python Programming I', '3', 'not published'],
        ['Palm Beach State College', 'Python Programming', '3', 'not published in what could be read'],
        ['Seminole State College', 'Python Programming', '3', 'not published'],
    ]) +
    '<p>All four carry it at 3 credits. The guide uses 45 contact hours, the Florida convention for a 3-credit '
    'course without a separate lab number.</p>'
    '<h3>Prerequisites differ</h3>'
    '<p>Palm Beach State requires COP 1000 (C or higher). FIU and Seminole State list none. The statewide record '
    'names COP 2800. Check before you register.</p>' +
    FAMILY +
    '<h3>Seminole State carries two</h3>'
    '<p>Seminole State also offers ' + c('COP2034') + ' <em>Practical Programming with Python</em>, an applied '
    'course with Jupyter, testing and data projects. Ask an adviser which one your programme uses.</p>' + CERT + AI)

write('COP2047', {
    'title': 'Python Programming',
    'html_content': cop2047,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'Varies by school. Palm Beach State: COP 1000 with a C or higher. FIU and Seminole State: none listed. '
        'Eastern Florida: not read. The statewide record still names COP 2800.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Four public institutions, all 3 credits. No published contact hours were found.',
        'hours_source': 'derived', 'derived_contact_hours': 45,
        'derivation': 'Florida convention for a 3-credit course without a separate lab number.',
        'offerings': [
            off('EFSC', 'Eastern Florida State College', 'Python Programming', 3, 'Catalogue entry not read.'),
            off('FIU', 'Florida International University', 'Python Programming I', 3,
                'No prerequisite listed; followed by COP3045 Python Programming II.'),
            off('PBSC', 'Palm Beach State College', 'Python Programming', 3,
                'Prerequisite COP1000 (C or higher); programming-language elective in the A.S. Computer Programming.'),
            off('SSCF', 'Seminole State College of Florida', 'Python Programming', 3,
                'No prerequisite listed; fall, spring and summer.'),
        ],
    },
})

# ---------------------------------------------------------------- COP1047C
cop1047c = (
    '<h2>Course Description</h2>'
    '<p><strong>COP1047C Introduction to Python Programming</strong> is a first Python course with an integrated '
    'lab, carried at 4 credits by <strong>Miami Dade College</strong> and <strong>Tallahassee State '
    'College</strong>. Miami Dade describes it as &ldquo;a course in Python programming available for students at '
    'all levels. Students will learn the syntax and rules of the Python language, including how to code, compile, '
    'and execute programs. Students study program design, structured modular programming arrays, report '
    'generation, and file processing&rdquo; (' + a(MDC47, 'Miami Dade course competencies, Fall 2025') + '). '
    'Tallahassee State&rsquo;s catalogue entry could not be read for this guide.</p>'
    '<p>Under the statewide numbering system it is the same course as ' + c('COP2047') + ' <em>Python '
    'Programming</em>, filed with a lab (the C) and at the 1000 level. At Miami Dade it is the entry course of a '
    'two-course sequence: ' + c('COP2041C') + ' <em>Python Programming 2</em> (4 credits) requires it and goes on '
    'to object-oriented programming, NumPy and pandas, databases, visualisation and GUIs.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>Miami Dade&rsquo;s seven competencies:</p>' + li([
        'Describe the program development process, using pseudocode and working in teams.',
        'Use Python data types and operators.',
        'Write programs that make decisions with conditional statements.',
        'Write programs that repeat with loops.',
        'Write and use functions.',
        'Use lists, tuples, sets and dictionaries, and use a Python library to graph and manipulate data frames.',
        'Handle input and output, files and exceptions.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Generate formatted reports from data (named in Miami Dade&rsquo;s description).',
        'Define simple classes (more often left to COP2041C at Miami Dade).',
        'Use version control for lab work.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li(['Program development and pseudocode', 'Data types and operators',
                                     'Conditionals', 'Loops', 'Functions', 'Lists, tuples, sets and dictionaries',
                                     'Introductory data frames and graphing', 'Files and exceptions']) +
    '<h3>Optional Topics</h3>' + li(['Report generation', 'Classes and objects', 'Team projects']) +
    '<h2>Resources &amp; Tools</h2>' + RES +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'The institutions&rsquo; own pages: ' + a(MDC47, 'Miami Dade COP1047C competencies') + '.',
        'The other introductory Python numbers on this site: ' + c('COP2047') + ', ' + c('COP2034') + ', ' +
        c('COP2034C') + '.',
        LEARN_FREE,
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Contact hours'], [
        ['Miami Dade College', 'Introduction to Python Programming', '4', 'not published'],
        ['Tallahassee State College', 'Introduction to Python Programming', '4', 'not read'],
    ]) +
    '<p>Both carry it at 4 credits. Neither publishes its lecture and lab split; the guide uses 60 contact hours '
    '(15 per credit). A 4-credit course with a lab can meet for more than that, so check the schedule.</p>'
    '<h3>Prerequisites</h3>'
    '<p>Miami Dade&rsquo;s competencies list none and describe it as open to &ldquo;students at all levels&rdquo;. '
    'The statewide record still names COP 2800, an old setting the carriers no longer use. Check Tallahassee '
    'State&rsquo;s catalogue.</p>'
    '<h3>Four credits here, three elsewhere</h3>'
    '<p>COP1047C carries 4 credits; the same statewide course as COP2047 carries 3 at Eastern Florida, FIU, Palm '
    'Beach State and Seminole State. A student transferring the course keeps the credits earned, but a 4-credit '
    'course arriving for a 3-credit requirement can leave an extra elective credit, and the reverse can leave a '
    'gap of one credit. Check with the receiving school.</p>' +
    FAMILY + CERT + AI)

write('COP1047C', {
    'title': 'Introduction to Python Programming',
    'html_content': cop1047c,
    'credits': 4,
    'contact_hours': 60,
    'prerequisites': (
        'None listed in Miami Dade\'s competencies ("available for students at all levels"). Tallahassee State: '
        'not read. The statewide record still names COP 2800. Check your school\'s catalogue.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Miami Dade and Tallahassee State, both 4 credits. Same statewide course as COP2047 (3 credits).',
        'hours_source': 'derived', 'derived_contact_hours': 60,
        'derivation': '15 hours per credit; the lecture/lab split is not published.',
        'offerings': [
            off('MDC', 'Miami Dade College', 'Introduction to Python Programming', 4,
                'Entry course; COP2041C Python Programming 2 follows. Competencies updated Fall 2025.'),
            off('TSC', 'Tallahassee State College', 'Introduction to Python Programming', 4,
                'Catalogue entry not read.'),
        ],
    },
})
