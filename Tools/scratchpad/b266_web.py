# -*- coding: utf-8 -*-
"""Batch 266: six web courses -- CGS1820, CGS2820, COP2830, COP2822, COP2840, COP2801.

    python scratchpad/b266_web.py      (run from Tools/)

Sources read 2026-12-01 (two research agents plus a link check):
  phsc.smartcatalogiq.com/en/2025-2026/catalog-and-student-handbook/courses/cgs-computer-general-studies/1000/cgs-1820
  phsc.smartcatalogiq.com/en/2026-2027/catalog-and-student-handbook/courses/cop-computer-programming/2000/cop-2801 (45 h)
  daytonastate.smartcatalogiq.com/en/2025-2026/college-catalog/course-descriptions/cgs-computer-science/2000/cgs2820
  pensacolastate.smartcatalogiq.com/en/2025-2026/catalog/courses/cgs-computer-general-studies/2000/cgs-2820
  catalog.nwfsc.edu/courses/CGS2820 and COP2840
  faculty.scf.edu/winters/SylCGS2820.htm (SCF syllabus, Fall 2025, filed CGS2820C there)
  irsc.smartcatalogiq.com/en/current/catalog/courses/cop-computer-science/2000/cop-2830
  www.seminolestate.edu/catalog/courses/cop2830 (Seminole State = SSCF in the flat file)
  www.gulfcoast.edu/catalog/current/courses/cop/index.html (COP2840: 3 lecture hours)
  palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/cop-computers/2000/cop2840 and cop2822
  banner.scf.edu ... subj_code_in=COP&crse_numb_in=2822
  courses.spcollege.edu/description/COP-2801/expopup
  SCNS statewide records (sw_COP.csv) for COP2801, COP2822, COP2830, COP2840.
  Link check: MDN Learn web development, MDN JavaScript Guide, MDN Server-side, validator.w3.org, WCAG 2.2,
  WAI WCAG overview, BLS OOH web developers (May 2025 median $99,520; +5% 2025-35).
  Blocked (403/404/DNS): CF, Santa Fe, Tallahassee State, Lake-Sumter (now CourseLeaf), Hillsborough, South Florida
  State, FSW, St. Johns River, Florida Gateway, Eastern Florida State, UWF (refused), SPC COP2840.
"""
import sys

sys.path.insert(0, 'scratchpad')
from b262_common import li, ul, table, a, c, write, off  # noqa: E402

PHSC1820 = ('https://phsc.smartcatalogiq.com/en/2025-2026/catalog-and-student-handbook/courses/'
            'cgs-computer-general-studies/1000/cgs-1820')
PHSC2801 = ('https://phsc.smartcatalogiq.com/en/2026-2027/catalog-and-student-handbook/courses/'
            'cop-computer-programming/2000/cop-2801')
DSC2820 = ('https://daytonastate.smartcatalogiq.com/en/2025-2026/college-catalog/course-descriptions/'
           'cgs-computer-science/2000/cgs2820')
PSC2820 = ('https://pensacolastate.smartcatalogiq.com/en/2025-2026/catalog/courses/'
           'cgs-computer-general-studies/2000/cgs-2820')
NWF = 'https://catalog.nwfsc.edu/courses/%s'
SCF_SYL = 'https://faculty.scf.edu/winters/SylCGS2820.htm'
IRSC2830 = 'https://irsc.smartcatalogiq.com/en/current/catalog/courses/cop-computer-science/2000/cop-2830'
SSC2830 = 'https://www.seminolestate.edu/catalog/courses/cop2830'
GCSC = 'https://www.gulfcoast.edu/catalog/current/courses/cop/index.html'
PBSC = 'https://palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/cop-computers/2000/%s'
SCF2822 = ('https://banner.scf.edu/ssbprod/bwckctlg.p_disp_course_detail?cat_term_in=202610&amp;subj_code_in=COP'
           '&amp;crse_numb_in=2822')
SPC2801 = 'https://courses.spcollege.edu/description/COP-2801/expopup'
MDN = 'https://developer.mozilla.org/en-US/docs/Learn_web_development'
MDN_JS = 'https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide'
MDN_SS = 'https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side'
VALID = 'https://validator.w3.org/'
WCAG = 'https://www.w3.org/TR/WCAG22/'
WAI = 'https://www.w3.org/WAI/standards-guidelines/wcag/'
BLS = 'https://www.bls.gov/ooh/computer-and-information-technology/web-developers.htm'

RES = ul([
    a(MDN, 'MDN Learn web development') + ', Mozilla&rsquo;s free structured course in HTML, CSS and JavaScript, '
    'and the reference most working developers use.',
    'The ' + a(VALID, 'W3C Markup Validation Service') + ', which checks HTML against the standard.',
    a(WCAG, 'WCAG 2.2') + ', the W3C accessibility guidelines, with an ' + a(WAI, 'overview') + ' for beginners.',
    'A code editor (Visual Studio Code is free; some courses use Dreamweaver) and the developer tools built into '
    'every modern browser.',
])

CAREERS = ul([
    'Web developers and digital interface designers (SOC 15-1254, 15-1255). The Bureau of Labor Statistics gives a '
    'May 2025 median of $99,520 for the two together ($92,650 for web developers) and projects 5% growth for '
    '2025&ndash;35; it lists a bachelor&rsquo;s degree as typical entry education but notes requirements range from '
    'a high school diploma up (' + a(BLS, 'Occupational Outlook Handbook') + ').',
    'Front-end developer, web content specialist, webmaster, junior developer, digital marketing technician.',
    'In Florida, college certificates in web development (most colleges award a College Credit Certificate on the '
    'way to an A.S.) lead to entry-level work with agencies, school districts, local governments and employers '
    'with in-house web teams.',
])

AI = (
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI assistants write HTML, CSS and JavaScript readily, and working developers use them. Their characteristic '
    'mistakes are exactly what a first web course teaches you to catch: markup that looks right but fails '
    'validation, missing labels and alternative text that make a page unusable with a screen reader, outdated '
    'practices copied from old tutorials, and (in scripts) code that trusts user input. Read and test everything '
    'the tool writes: run it through the validator and the browser&rsquo;s developer tools, and check it with a '
    'keyboard. The Bureau of Labor Statistics says AI tools may soften employment growth for web developers, which '
    'makes the judgement half of the job (reviewing, fixing and explaining code) more valuable than producing it. '
    'Follow your instructor&rsquo;s policy on AI use for graded work.</p>')


BLOCK = (
    '<h3>&#9888; One number, different courses</h3>'
    '<p>Florida&rsquo;s web courses sit in different departments at different colleges, and the department decides '
    'the approach: a web sequence housed in a programming department teaches its numbers as programming, one housed '
    'in digital media teaches them as design. So the same number can mean hand-coded HTML at one college and '
    'scripting at another. The course number transfers, but the content may not match what the next course at the '
    'receiving college assumes. Read your own college&rsquo;s description and prerequisites before registering, and '
    'keep the syllabus if you plan to transfer.</p>')

# ---------------------------------------------------------------------------------------------------- CGS1820
cgs1820 = (
    '<h2>Course Description</h2>'
    '<p><strong>CGS1820 Web Page Design</strong> is an introductory course in building web pages, statewide titled '
    '<em>Web Authoring&ndash;HTML</em>. Five Florida state colleges carry it, all at 3 credits, under five titles: '
    '<em>Web Development</em> (College of Central Florida), <em>Web Programming</em> (Lake-Sumter State), <em>Web '
    'Page Design</em> (Pasco-Hernando State), <em>Web Authoring I</em> (Santa Fe) and <em>Web Page Authoring</em> '
    '(Tallahassee State). Only Pasco-Hernando State&rsquo;s description could be read; it reads:</p>'
    '<blockquote>&ldquo;A course for the beginner and the intermediate user of web authoring software. The student '
    'will learn the various concepts and elements required to create webpages. Topics will include website planning '
    'and design, HyperText Markup Language (HTML), Cascading Style Sheets (CSS), responsive web design, links, '
    'images, tables, forms, audio, video, animation, the use of scripting languages, website maintenance, website '
    'accessibility, and an introduction to web frameworks.&rdquo; (' + a(PHSC1820, 'catalogue') + ')</blockquote>'
    '<p>The core is the same wherever the course runs: structure a page in HTML, style it with CSS, make it work on '
    'a phone, and publish it. How much scripting it adds varies; Lake-Sumter State&rsquo;s title, <em>Web '
    'Programming</em>, suggests more JavaScript than a design-first version, but its description could not be read. '
    'At Pasco-Hernando State it is the prerequisite for ' + c('COP2801') + ' <em>JavaScript Programming</em>, and the '
    'same subject is taught elsewhere as ' + c('CGS2820') + '.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>A student who completes CGS1820 should be able to:</p>' + li([
        'Plan a small website: its purpose, audience, pages and navigation.',
        'Write valid, well-structured HTML by hand, using semantic elements, links, images, lists, tables and forms.',
        'Style pages with CSS: selectors, the box model, colour, typography and layout.',
        'Make a page responsive, so it works on phones and desktops.',
        'Apply basic accessibility practice: alternative text, labelled form fields, headings in order, enough '
        'contrast.',
        'Validate and test pages in more than one browser, and publish a site to a web server.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>At some colleges:</p>' + li([
        'Add simple JavaScript for interactivity.',
        'Embed audio, video and animation (Pasco-Hernando State).',
        'Use a web authoring tool or a CSS framework (Pasco-Hernando State introduces frameworks).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Site planning and design', 'HTML structure and semantic elements', 'Links, images, tables and forms',
        'CSS selectors, box model and layout', 'Responsive design', 'Accessibility', 'Validation, testing and '
        'publishing',
    ]) +
    '<h3>Optional Topics</h3>' + li(['Introductory JavaScript', 'Audio, video and animation', 'Web frameworks',
                                     'Site maintenance']) +
    '<h2>Resources &amp; Tools</h2>' + RES +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'The catalogue entry: ' + a(PHSC1820, 'Pasco-Hernando State') + '.',
        'The same subject in Florida under other numbers: ' + c('CGS2820') + ' (also statewide <em>Web '
        'Authoring&ndash;HTML</em>), ' + c('CGS2820C') + ', and the design-first ' + c('GRA2144C') + '. The next '
        'course is usually JavaScript, ' + c('COP2801') + '.',
        'Free open material: ' + a(MDN, 'MDN Learn web development') + '.',
    ]) +
    '<h2>Special Information</h2>' + BLOCK +
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits'], [
        ['College of Central Florida', 'Web Development', '3'],
        ['Lake-Sumter State College', 'Web Programming', '3'],
        ['Pasco-Hernando State College', 'Web Page Design (lab fee)', '3'],
        ['Santa Fe College', 'Web Authoring I', '3'],
        ['Tallahassee State College', 'Web Page Authoring', '3'],
    ]) +
    '<p>All five carry it at 3 credits. No carrier&rsquo;s contact hours could be read; the guide uses 45, the Florida '
    'convention for a 3-credit course. Pasco-Hernando State lists no prerequisite. It is an elective for the A.A. and '
    'a core course in web and computer programming certificates.</p>' + AI
)
write('CGS1820', {
    'title': 'Web Page Design',
    'html_content': cgs1820,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'None listed at Pasco-Hernando State; basic computer skills assumed. Check your own college: the same course '
        'number is titled Web Development, Web Programming, Web Page Design, Web Authoring I or Web Page Authoring at '
        'its five carriers, and the amount of scripting differs.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Five Florida state colleges, all at 3 credits. No published contact hours.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': 'Florida convention: 45 contact hours for a 3-credit course.',
        'offerings': [
            off('CF', 'College of Central Florida', 'Web Development', 3),
            off('LSSC', 'Lake-Sumter State College', 'Web Programming', 3),
            off('PHSC', 'Pasco-Hernando State College', 'Web Page Design', 3, 'Lab fee.'),
            off('SFC', 'Santa Fe College', 'Web Authoring I', 3),
            off('TSC', 'Tallahassee State College', 'Web Page Authoring', 3),
        ],
    },
})

# ---------------------------------------------------------------------------------------------------- CGS2820
cgs2820 = (
    '<h2>Course Description</h2>'
    '<p><strong>CGS2820 Introduction to Web Design</strong>, statewide <em>Web Authoring&ndash;HTML</em>, is carried '
    'by six Florida state colleges at 3 credits. &#9888; <strong>It is the clearest case in Florida of one web '
    'course number teaching different subjects</strong>, so read the description at your own college:</p>' +
    table(['Institution', 'Title', 'What the college describes'], [
        ['Pensacola State', 'HTML', '&ldquo;develop websites using Hypertext Markup Language (HTML) and Cascading '
                                    'Style Sheets (CSS), learn to write HTML code manually, use graphical user '
                                    'interface (GUI) authoring tools&hellip; cross-browser user-input forms&hellip; '
                                    'transformations, transitions, and animations&hellip; Responsive Web Design '
                                    '(RWD)&rdquo; (' + a(PSC2820, 'catalogue') + ')'],
        ['State College of Florida', 'Web Page Development', 'a Fall 2025 syllabus (filed there as CGS2820C) builds '
                                                             'pages by hand in a code editor, introduces dynamic HTML '
                                                             'and JavaScript, and ends with each student&rsquo;s live '
                                                             'portfolio site (' + a(SCF_SYL, 'syllabus') + ')'],
        ['Daytona State', 'Web Programming (JavaScript, AJAX, ASP.NET)', '&ldquo;Dynamic Web sites using a design '
                                                                          'tool and a client side scripting language '
                                                                          'like JavaScript, Ajax, and server side '
                                                                          'technique with ASP.Net&rdquo;; '
                                                                          'prerequisites COP1000 and CTS1851 (' +
         a(DSC2820, 'catalogue') + ')'],
        ['Northwest Florida State', 'Web Design', 'an introduction to programming with web-based languages: '
                                                  '&ldquo;variables, string handling, loops and arrays&hellip; labels, '
                                                  'buttons, menus&hellip; error handling&rdquo; (' +
         a(NWF % 'CGS2820', 'catalogue') + ')'],
        ['Hillsborough', 'Web Authoring&ndash;HTML', 'a second-semester course in its programme; no description read'],
        ['South Florida State', 'Introduction to Web Design', 'no description could be read'],
    ]) +
    '<p>Most carriers teach the statewide subject: building web pages in HTML and CSS by hand, made responsive and '
    'accessible. Daytona State teaches a programming course on the number, with programming prerequisites; Northwest '
    'Florida State&rsquo;s description also reads as programming. This guide covers the HTML and CSS course as '
    'required and the programming version as optional.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>A student who completes the HTML and CSS version should be able to:</p>' + li([
        'Write valid, semantic HTML by hand: structure, links, images, lists, tables, audio, video and forms.',
        'Style and lay out pages with CSS, including flexbox or grid layout.',
        'Build responsive pages with media queries that work from phone to desktop.',
        'Apply accessibility basics and check pages against the validator and in several browsers.',
        'Publish a site to a web server and maintain it.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Use CSS transitions, transformations and animations (Pensacola State).',
        'Add JavaScript for interactivity and form validation (State College of Florida; Daytona State).',
        'Program a dynamic site with JavaScript and Ajax on the client and ASP.NET on the server (Daytona State).',
        'Use a GUI authoring tool alongside hand coding (Pensacola State).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'HTML document structure and semantic elements', 'Links, images, media and forms', 'CSS styling and layout',
        'Responsive web design', 'Accessibility', 'Validation and cross-browser testing', 'Publishing a site',
    ]) +
    '<h3>Optional Topics</h3>' + li(['CSS animation', 'JavaScript and Ajax', 'Server-side ASP.NET (Daytona State)',
                                     'Authoring tools']) +
    '<h2>Resources &amp; Tools</h2>' + RES +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'Catalogue entries: ' + a(PSC2820, 'Pensacola State') + ', ' + a(DSC2820, 'Daytona State') + ', ' +
        a(NWF % 'CGS2820', 'Northwest Florida State') + '; ' + a(SCF_SYL, 'a State College of Florida syllabus') + '.',
        'The same subject in Florida under other numbers: ' + c('CGS1820') + ' (also statewide <em>Web '
        'Authoring&ndash;HTML</em>) and ' + c('CGS2820C') + ', the integrated version; the next course at several '
        'colleges is ' + c('CGS2821C') + ' or a scripting course such as ' + c('COP2830') + '.',
        'Free open material: ' + a(MDN, 'MDN Learn web development') + '.',
    ]) +
    '<h2>Special Information</h2>' + BLOCK +
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Prerequisite'], [
        ['Daytona State College', 'Web Programming (JavaScript, AJAX, ASP.NET)', '3', 'COP1000 and CTS1851'],
        ['Hillsborough Community College', 'Web Authoring&ndash;HTML', '3', 'not read'],
        ['Northwest Florida State College', 'Web Design', '3', 'basic computer and keyboarding skills recommended; '
                                                               'fall'],
        ['Pensacola State College', 'HTML', '3', 'none listed; lab fee'],
        ['State College of Florida', 'Web Page Development (CGS2820C in its syllabus)', '3', 'not read'],
        ['South Florida State College', 'Introduction to Web Design', '3', 'not read'],
    ]) +
    '<p>All six carry it at 3 credits. No college publishes contact hours for it; the guide uses 45, the Florida '
    'convention for a 3-credit course. A student coming from Daytona State has taken a programming course under this '
    'number and may not have covered hand-coded CSS layout; a student going to Daytona State may need its '
    'programming prerequisites before the next course.</p>' + AI
)
write('CGS2820', {
    'title': 'Introduction to Web Design',
    'html_content': cgs2820,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'Varies: none listed at Pensacola State; basic computer skills recommended at Northwest Florida State; '
        'COP1000 and CTS1851 at Daytona State, where the course is web programming (JavaScript, Ajax, ASP.NET) rather '
        'than HTML and CSS. Read your college\'s description before registering.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Six Florida state colleges, all at 3 credits. Pensacola State and SCF teach HTML and CSS; Daytona '
                   'State teaches web programming; NWFSC describes programming.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': 'Florida convention: 45 contact hours for a 3-credit course.',
        'offerings': [
            off('DSC', 'Daytona State College', 'Web Programming (JavaScript, AJAX, ASP.NET)', 3,
                'Prereq COP1000 and CTS1851; programming, not HTML.'),
            off('HC', 'Hillsborough Community College', 'Web Authoring-HTML', 3),
            off('NWFSC', 'Northwest Florida State College', 'Web Design', 3, 'Fall.'),
            off('PESC', 'Pensacola State College', 'HTML', 3, 'Lab fee.'),
            off('SCFMS', 'State College of Florida, Manatee-Sarasota', 'Web Page Development', 3,
                'Syllabus files it as CGS2820C.'),
            off('SFSC', 'South Florida State College', 'Introduction to Web Design', 3),
        ],
    },
})

# ---------------------------------------------------------------------------------------------------- COP2830
cop2830 = (
    '<h2>Course Description</h2>'
    '<p><strong>COP2830 Web Programming Languages</strong>, statewide <em>Basic Web Page Programming</em>, is the '
    'second web course at eight Florida public institutions, all at 3 credits: seven state colleges and the '
    'University of West Florida. The statewide record gives only &ldquo;Introduction to software application tools '
    'necessary to create website&rdquo; and lists the introductory web course (CGS 2820) as its prerequisite. The '
    'carriers give it eight different titles, from <em>Basic Web Page Programming</em> (Florida Gateway) to '
    '<em>Scripting for the Web</em> (Tallahassee State) and <em>Script Programming</em> (UWF), which shows where it '
    'has moved: from tools for building a site to programming one. Indian River State describes it as:</p>'
    '<blockquote>&ldquo;In this course, students examine the fundamentals of web programming to produce modern Web '
    'pages and Web-based applications. Students explore Web page design, server and client-side scripting, and the '
    'essentials of electronic commerce. Additional topics may include HTML, CSS, and scripting languages such as '
    'JavaScript.&rdquo; (' + a(IRSC2830, 'catalogue') + ')</blockquote>'
    '<p>Seminole State (<em>Web Programming I</em>) gives a fuller account: '
    'web application development &ldquo;using XHTML, client-side scripting and basic server-side scripts&rdquo;, '
    'page layout and CSS, server-side scripting &ldquo;as it pertains to form processing&rdquo;, W3 standards and '
    'cross-browser compatibility, ending with a published site (' + a(SSC2830, 'catalogue') + '). The other '
    'carriers&rsquo; descriptions could not be read. Expect the course to build on HTML and CSS and to add '
    'JavaScript, with some server-side scripting; how much of each varies.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>A student who completes COP2830 should be able to:</p>' + li([
        'Build standards-compliant pages with HTML and CSS as the base for programming.',
        'Write client-side JavaScript: variables, conditions, loops, functions and events.',
        'Change a page through the Document Object Model in response to the user.',
        'Validate form input in the browser and explain why the server must check it again.',
        'Test and debug scripts with the browser&rsquo;s developer tools, across browsers.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Process a form on the server with a server-side scripting language (Seminole State; Indian River State).',
        'Describe the parts of an e-commerce site (Indian River State).',
        'Publish a complete commercial-grade site (Seminole State).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'HTML and CSS review', 'JavaScript syntax and control structures', 'Functions and events',
        'The Document Object Model', 'Form validation', 'Debugging with developer tools', 'Cross-browser testing',
    ]) +
    '<h3>Optional Topics</h3>' + li(['Server-side scripting and form processing', 'E-commerce essentials',
                                     'XML and data exchange', 'Publishing']) +
    '<h2>Resources &amp; Tools</h2>' + RES.replace('</ul>', '<li>The ' + a(MDN_JS, 'MDN JavaScript Guide') +
                                                    ' and MDN&rsquo;s ' + a(MDN_SS, 'server-side module') +
                                                    '.</li></ul>') +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'Catalogue entries: ' + a(IRSC2830, 'Indian River State') + ', ' + a(SSC2830, 'Seminole State') + '.',
        'The same subject in Florida under other numbers: ' + c('COP2830C') + ' (the integrated form, carried by '
        'Valencia), ' + c('COP2801') + ' JavaScript, ' + c('COP2822') + ' and ' + c('COP2840') + '. The usual first '
        'course is ' + c('CGS2820') + ' or ' + c('CGS1820') + '.',
        'Free open material: ' + a(MDN, 'MDN Learn web development') + ', ' + a(MDN_JS, 'MDN JavaScript Guide') + '.',
    ]) +
    '<h2>Special Information</h2>' + BLOCK +
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits'], [
        ['Florida Gateway College', 'Basic Web Page Programming', '3'],
        ['Florida SouthWestern State College', 'Internet Programming HTML II', '3'],
        ['Hillsborough Community College', 'CGI Programming for the Web (its programme page titles it Scripting for '
                                           'the Web)', '3'],
        ['Indian River State College', 'Web Programming (lab fee)', '3'],
        ['St. Johns River State College', 'Web Programming Languages', '3'],
        ['Seminole State College', 'Web Programming I (lab fee)', '3'],
        ['Tallahassee State College', 'Scripting for the Web', '3'],
        ['University of West Florida', 'Script Programming', '3'],
    ]) +
    '<p>All eight carry it at 3 credits. No carrier&rsquo;s contact hours could be read; the guide uses 45, the '
    'Florida convention for a 3-credit lecture (the statewide record marks it as having no laboratory). Florida '
    'SouthWestern&rsquo;s title, <em>HTML II</em>, suggests a second HTML course rather than a scripting one there. '
    'Valencia teaches the subject as ' + c('COP2830C') + ' instead.</p>' + AI
)
write('COP2830', {
    'title': 'Web Programming Languages',
    'html_content': cop2830,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'An introductory web course in HTML and CSS (the statewide record names CGS 2820); colleges vary and some '
        'also expect an introductory programming course. Titles differ across the eight carriers (Script '
        'Programming, Scripting for the Web, Internet Programming HTML II, ...), so read your college\'s '
        'description.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Eight Florida public institutions (seven state colleges and UWF), all at 3 credits, under eight '
                   'titles. No published contact hours.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': 'Florida convention: 45 contact hours for a 3-credit lecture.',
        'offerings': [
            off('FGC', 'Florida Gateway College', 'Basic Web Page Programming', 3),
            off('FSWSC', 'Florida SouthWestern State College', 'Internet Programming HTML II', 3),
            off('HC', 'Hillsborough Community College', 'CGI Programming for the Web', 3,
                'Its programme page titles it Scripting for the Web.'),
            off('IRSC', 'Indian River State College', 'Web Programming', 3, 'Lab fee.'),
            off('SJRSC', 'St. Johns River State College', 'Web Programming Languages', 3),
            off('SSCF', 'Seminole State College of Florida', 'Web Programming I', 3, 'Lab fee.'),
            off('TSC', 'Tallahassee State College', 'Scripting for the Web', 3),
            off('UWF', 'University of West Florida', 'Script Programming', 3),
        ],
    },
})

# ---------------------------------------------------------------------------------------------------- COP2822
cop2822 = (
    '<h2>Course Description</h2>'
    '<p><strong>COP2822 Web Scripting</strong>, statewide <em>Web Page Programming</em>, is carried by four Florida '
    'state colleges at 3 credits. The statewide description is an HTML course: it &ldquo;will cover all components '
    'of HTML necessary to create WWW pages&rdquo;, including formatting tags, anchors, graphics and forms, with the '
    'introduction to the Internet or experience as prerequisite. &#9888; <strong>The carriers now teach it at two '
    'levels</strong>:</p>' +
    table(['Institution', 'Title', 'What the college describes'], [
        ['Palm Beach State', 'Web Site Design', '&ldquo;introduce the student to Hypertext Markup Language which is '
                                                'used on the Internet&hellip; to create home pages on the World Wide '
                                                'Web&rdquo;, with Cascading Style Sheets; open to programming '
                                                'students and to art and graphic design students (' +
         a(PBSC % 'cop2822', 'catalogue') + ')'],
        ['State College of Florida', 'Web Scripting', '&ldquo;Web scripting utilizing current programming and '
                                                      'scripting languages for Web application&hellip; Various '
                                                      'scripting languages will be used to create interactive Web '
                                                      'pages&rdquo;; prerequisites CGS 2820C and COP 2510, each with '
                                                      'a C (' + a(SCF2822, 'catalogue') + ')'],
        ['Eastern Florida State', 'Web Page Authoring', 'description could not be read'],
        ['Santa Fe', 'Internet Programming', 'description could not be read'],
    ]) +
    '<p>At Palm Beach State it is a first course in HTML and CSS; at the State College of Florida it is a scripting '
    'course that follows a web course and a programming course. This guide gives the HTML and CSS core as required, '
    'since it is common to both, and the scripting as optional. Know which version your college teaches before '
    'counting it toward a sequence.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>A student who completes COP2822 should be able to:</p>' + li([
        'Write well-structured, valid HTML: formatting, links, images, tables and forms.',
        'Style and lay out pages with Cascading Style Sheets.',
        'Organise and publish a small multi-page website.',
        'Test pages in more than one browser and with the validator.',
    ]) +
    '<h3>Optional Outcomes</h3>'
    '<p>In the scripting version (State College of Florida):</p>' + li([
        'Write scripts that make pages interactive: variables, conditions, loops, functions and events.',
        'Process and validate form input.',
        'Use more than one scripting language for web applications.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li(['HTML structure and formatting', 'Links and images', 'Tables and forms',
                                     'Cascading Style Sheets', 'Site organisation and publishing', 'Testing']) +
    '<h3>Optional Topics</h3>' + li(['Client-side scripting (JavaScript)', 'Form processing',
                                     'Server-side scripting']) +
    '<h2>Resources &amp; Tools</h2>' + RES +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'Catalogue entries: ' + a(PBSC % 'cop2822', 'Palm Beach State') + ', ' + a(SCF2822, 'State College of '
                                                                                            'Florida') + '.',
        'The same subject in Florida under other numbers: ' + c('COP2822C') + ' (Florida State College at '
        'Jacksonville, 4 credits, and Valencia), ' + c('CGS2820') + ', ' + c('CGS1820') + ', ' + c('COP2830') + ' and '
        + c('COP2801') + '.',
        'Free open material: ' + a(MDN, 'MDN Learn web development') + '.',
    ]) +
    '<h2>Special Information</h2>' + BLOCK +
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Prerequisite'], [
        ['Eastern Florida State College', 'Web Page Authoring', '3', 'not read'],
        ['Palm Beach State College', 'Web Site Design', '3', 'CGS2555 or COP1000, or a set of art and graphic '
                                                             'design courses'],
        ['State College of Florida', 'Web Scripting (A.S.)', '3', 'CGS 2820C and COP 2510, each with a C'],
        ['Santa Fe College', 'Internet Programming', '3', 'not read'],
    ]) +
    '<p>All four carry it at 3 credits. No carrier publishes contact hours; the guide uses 45, the Florida convention '
    'for a 3-credit course. The integrated form ' + c('COP2822C') + ' runs at 4 credits at Florida State College at '
    'Jacksonville and 3 at Valencia.</p>' + AI
)
write('COP2822', {
    'title': 'Web Scripting',
    'html_content': cop2822,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'Varies with the version taught: Palm Beach State (HTML and CSS) requires CGS2555 or COP1000, or a set of '
        'art and graphic design courses; State College of Florida (web scripting) requires CGS 2820C and COP 2510, '
        'each with a C. The statewide record asks for an introduction to the Internet or experience.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Four Florida state colleges, all at 3 credits: HTML and CSS at Palm Beach State, scripting at '
                   'State College of Florida.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': 'Florida convention: 45 contact hours for a 3-credit course.',
        'offerings': [
            off('EFSC', 'Eastern Florida State College', 'Web Page Authoring', 3),
            off('PBSC', 'Palm Beach State College', 'Web Site Design', 3, 'HTML and CSS.'),
            off('SCFMS', 'State College of Florida, Manatee-Sarasota', 'Web Scripting', 3,
                'Prereq CGS 2820C and COP 2510.'),
            off('SFC', 'Santa Fe College', 'Internet Programming', 3),
        ],
    },
})

# ---------------------------------------------------------------------------------------------------- COP2840
cop2840 = (
    '<h2>Course Description</h2>'
    '<p><strong>COP2840 Internet Programming</strong> is statewide <em>Scripting for Browsers</em>, described as '
    '&ldquo;Internet programming such as VBScript, JavaScript, ECMAScript, Perl and CGI in order to create dynamic web '
    'applications using both client-side and server-side scripting technologies&rdquo;. Five Florida state colleges '
    'carry it. &#9888; <strong>Despite the statewide title, the carriers that could be read teach mostly server-side '
    'programming</strong>:</p>' +
    table(['Institution', 'Title', 'What the college describes'], [
        ['Gulf Coast', 'Internet Programming', '&ldquo;Internet programming using JavaScript and Vbscript '
                                               'languages&hellip; Client-side and server-side scripting are '
                                               'included. Scripts will be used with HTML to add interactive '
                                               'capabilities to web sites.&rdquo; (' + a(GCSC, 'catalogue') + ')'],
        ['Palm Beach State', 'Server-Side Programming', '&ldquo;server-side scripting languages: PHP, ASP.NET, and '
                                                        'Java Server Pages&rdquo;, with SQL for working with '
                                                        'databases (' + a(PBSC % 'cop2840', 'catalogue') + ')'],
        ['Northwest Florida State', 'Web-Based Programming I', '&ldquo;extend the student&rsquo;s understanding of '
                                                               'web-based programming techniques, and give them '
                                                               'practical experience in the use of a range of '
                                                               'technologies for creating e-Commerce '
                                                               'applications&rdquo; (' + a(NWF % 'COP2840',
                                                                                           'catalogue') + ')'],
        ['Tallahassee State', 'Internet Programming', 'description could not be read'],
        ['St. Petersburg', 'Scripting for Browsers (2 credits)', 'description could not be read'],
    ]) +
    '<p>What they share is <strong>dynamic web pages</strong>: programs that build or change a page in response to '
    'the user, in the browser, on the server or both. Palm Beach State teaches only the server side; Gulf Coast '
    'covers both with JavaScript and VBScript. This guide treats the server-side work, which every readable carrier '
    'includes, as required, and browser scripting as required where the statewide title applies.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>A student who completes COP2840 should be able to:</p>' + li([
        'Explain the request and response cycle between browser and server, and where client-side and server-side '
        'code run.',
        'Write server-side scripts that receive form data, validate it and generate a page.',
        'Read and write data in a database from a script using basic SQL.',
        'Write client-side scripts that respond to events and change the page.',
        'Protect a web application against common attacks by validating input and never building SQL from raw '
        'user input.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Compare server-side platforms: PHP, ASP.NET and Java Server Pages (Palm Beach State).',
        'Build the parts of an e-commerce application, such as a catalogue and a cart (Northwest Florida State).',
        'Maintain older VBScript and classic ASP code (Gulf Coast).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'HTTP, browsers and servers', 'Server-side scripting and form processing', 'Databases and SQL from a script',
        'Client-side scripting and the DOM', 'Sessions and state', 'Input validation and web security',
    ]) +
    '<h3>Optional Topics</h3>' + li(['PHP, ASP.NET and JSP compared', 'E-commerce applications',
                                     'VBScript and classic ASP']) +
    '<h2>Resources &amp; Tools</h2>' + RES.replace('</ul>', '<li>MDN&rsquo;s ' + a(MDN_SS, 'server-side website '
                                                                                          'programming') +
                                                    ' module and the ' + a(MDN_JS, 'JavaScript Guide') + '.</li>'
                                                    '<li>A local web server stack with PHP and a database (for '
                                                    'example XAMPP) or the platform the course uses.</li></ul>') +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'Catalogue entries: ' + a(GCSC, 'Gulf Coast') + ', ' + a(PBSC % 'cop2840', 'Palm Beach State') + ', ' +
        a(NWF % 'COP2840', 'Northwest Florida State') + '.',
        'The same subject in Florida under other numbers: ' + c('COP2830') + ' and ' + c('COP2801') + ' (client side), '
        + c('CGS2821C') + ' (server-side at Daytona State), and the university course ' + c('COP4813') + '.',
        'Free open material: ' + a(MDN_SS, 'MDN server-side website programming') + '.',
    ]) +
    '<h2>Special Information</h2>' + BLOCK +
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Hours', 'Prerequisite'], [
        ['Gulf Coast State College', 'Internet Programming', '3', '3 lecture hours a week; spring', 'DIG2100, '
                                                                                                    'COP1000'],
        ['Northwest Florida State College', 'Web-Based Programming I', '3', 'spring', 'basic computer skills '
                                                                                      'recommended'],
        ['Palm Beach State College', 'Server-Side Programming', '3', '&mdash;', 'COP1000 and one of COP1220, COP1332, '
                                                                                'COP2334, COP2800, COP2831'],
        ['St. Petersburg College', 'Scripting for Browsers', '2', '&mdash;', 'not read'],
        ['Tallahassee State College', 'Internet Programming', '3', '&mdash;', 'not read'],
    ]) +
    '<p>Four carry it at 3 credits and St. Petersburg College at 2 in the statewide record, so a student moving '
    'between them may be a credit short or long against a degree requirement. Gulf Coast&rsquo;s 3 lecture hours a '
    'week give the guide&rsquo;s 45 contact hours.</p>' + AI
)
write('COP2840', {
    'title': 'Internet Programming (Scripting for Browsers)',
    'html_content': cop2840,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'An introductory programming course, usually COP1000: Gulf Coast requires DIG2100 and COP1000; Palm Beach '
        'State requires COP1000 and one programming language course (COP1220, COP1332, COP2334, COP2800 or COP2831); '
        'Northwest Florida State recommends basic computer skills only. Despite the statewide title, Palm Beach State '
        'teaches it as server-side programming.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Five Florida state colleges: 3 credits at four, 2 at St. Petersburg. Server-side at Palm Beach '
                   'State, both sides at Gulf Coast, e-commerce at NWFSC.',
        'hours_source': 'published',
        'derived_contact_hours': 45,
        'derivation': 'Gulf Coast publishes 3 lecture hours a week.',
        'offerings': [
            off('GCSC', 'Gulf Coast State College', 'Internet Programming', 3, 'Spring; prereq DIG2100, COP1000.', 45),
            off('NWFSC', 'Northwest Florida State College', 'Web-Based Programming I', 3, 'Spring.'),
            off('PBSC', 'Palm Beach State College', 'Server-Side Programming', 3, 'PHP, ASP.NET, JSP and SQL.'),
            off('SPC', 'St. Petersburg College', 'Scripting for Browsers', 2),
            off('TSC', 'Tallahassee State College', 'Internet Programming', 3),
        ],
    },
})

# ---------------------------------------------------------------------------------------------------- COP2801
cop2801 = (
    '<h2>Course Description</h2>'
    '<p><strong>COP2801 JavaScript</strong> teaches programming in JavaScript, the language of the web browser. Four '
    'Florida state colleges carry it at 3 credits: Florida Gateway (<em>JavaScript</em>), Lake-Sumter State '
    '(<em>JavaScript Fundamentals</em>), Pasco-Hernando State (<em>JavaScript Programming</em>) and St. Petersburg '
    '(<em>JavaScript</em>). Unlike most web course numbers, it means the same thing everywhere it could be read. The '
    'statewide record: &ldquo;Course will teach students to write JavaScript programs&hellip; designed to interact '
    'over the Internet&hellip; with an appropriate web browser. Students will conceptualize and develop interactive '
    'web sites using the full features of JavaScript.&rdquo;</p>' + ul([
        '<strong>St. Petersburg:</strong> &ldquo;JavaScript programs using strings, arrays, built-in functions, '
        'user-defined functions, control structures, and looping structures&rdquo; (' + a(SPC2801, 'catalogue') + ').',
        '<strong>Pasco-Hernando State:</strong> &ldquo;structured programming concepts used to create dynamic and '
        'interactive webpages&hellip; data, variables, functions, methods, and events&hellip; control program flow '
        'and change HTML dynamically&hellip; the Document Object Model (DOM)&hellip; debugging and troubleshooting&hellip; '
        'JavaScript security, libraries, and frameworks&rdquo;, preparing students for the CIW JavaScript Specialist '
        'certification (' + a(PHSC2801, 'catalogue') + ').',
    ]) +
    '<p>Florida Gateway&rsquo;s and Lake-Sumter State&rsquo;s descriptions could not be read. At St. Petersburg it '
    'leads to a second course, COP 2803 <em>Client-Side JavaScript</em>.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>'
    '<p>A student who completes COP2801 should be able to:</p>' + li([
        'Write JavaScript using variables, data types, operators, conditions and loops.',
        'Write and call functions, and use built-in objects such as strings, arrays, Math and Date.',
        'Respond to user events and change a page through the Document Object Model.',
        'Validate form input in the browser.',
        'Debug scripts with the browser&rsquo;s developer tools and console.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Create custom objects (Pasco-Hernando State).',
        'Describe JavaScript security issues and use a library or framework (Pasco-Hernando State).',
        'Prepare for the CIW JavaScript Specialist examination (Pasco-Hernando State).',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'JavaScript syntax, variables and data types', 'Control structures and loops', 'Functions',
        'Strings, arrays and built-in objects', 'Events and the DOM', 'Form validation', 'Debugging',
    ]) +
    '<h3>Optional Topics</h3>' + li(['Custom objects', 'Libraries and frameworks', 'Security',
                                     'Certification preparation']) +
    '<h2>Resources &amp; Tools</h2>' + RES.replace('</ul>', '<li>The ' + a(MDN_JS, 'MDN JavaScript Guide') +
                                                    ', the standard free reference.</li></ul>') +
    '<h2>Career Pathways</h2>' + CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'Catalogue entries: ' + a(SPC2801, 'St. Petersburg') + ', ' + a(PHSC2801, 'Pasco-Hernando State') + '.',
        'In Florida: the HTML course before it, ' + c('CGS1820') + ' or ' + c('CGS2820') + '; web programming '
        'courses that include JavaScript, ' + c('COP2830') + ' and ' + c('COP2840') + '.',
        'Free open material: ' + a(MDN_JS, 'MDN JavaScript Guide') + ', ' + a(MDN, 'MDN Learn web development') + '.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Prerequisites</h3>'
    '<p>Pasco-Hernando State requires CGS 1820 (HTML) and COP 1000 (programming concepts); St. Petersburg requires '
    'COP 1000. A student without programming experience should expect COP1000 first; a student without HTML should '
    'take the web page course first, since every exercise changes a page.</p>'
    '<h3>Offering Notes</h3>' +
    table(['Institution', 'Title', 'Credits', 'Hours'], [
        ['Florida Gateway College', 'JavaScript', '3', '&mdash;'],
        ['Lake-Sumter State College', 'JavaScript Fundamentals', '3', '&mdash;'],
        ['Pasco-Hernando State College', 'JavaScript Programming (lab fee)', '3', '45 class hours'],
        ['St. Petersburg College', 'JavaScript', '3', '&mdash;'],
    ]) +
    '<p>All four carry it at 3 credits; Pasco-Hernando State publishes 45 class hours. The statewide record marks '
    'it as having a laboratory component and as eligible for dual enrollment. It counts as an elective toward the '
    'A.A. and as a core course in web development certificates.</p>' + AI
)
write('COP2801', {
    'title': 'JavaScript',
    'html_content': cop2801,
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        'COP1000 Introduction to Programming at Pasco-Hernando State and St. Petersburg; Pasco-Hernando State also '
        'requires CGS 1820 (HTML). Basic HTML and CSS are assumed everywhere.'),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Four Florida state colleges, all at 3 credits; Pasco-Hernando State publishes 45 class hours.',
        'hours_source': 'published',
        'derived_contact_hours': 45,
        'derivation': 'Pasco-Hernando State publishes 45 class hours.',
        'offerings': [
            off('FGC', 'Florida Gateway College', 'JavaScript', 3),
            off('LSSC', 'Lake-Sumter State College', 'JavaScript Fundamentals', 3),
            off('PHSC', 'Pasco-Hernando State College', 'JavaScript Programming', 3, 'Lab fee; prereq CGS 1820, COP 1000.',
                45),
            off('SPC', 'St. Petersburg College', 'JavaScript', 3, 'Prereq COP 1000.'),
        ],
    },
})
