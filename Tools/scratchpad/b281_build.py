# -*- coding: utf-8 -*-
"""Batch 281: nine requested guides (scheduled request check, 2026-12-07). Run from Tools/.

Rule: Tools/CLAUDE.md, "EVERY REQUESTED COURSE GETS A GUIDE" (Ron, 2026-11-24). Shell numbers (study abroad, special
topics, research report, honors directed readings) get a guide to how the number works; one-carrier courses get the
limited-information box; MUL4384 is written as a retired course. Helpers and shared paragraphs from b280_build.py.

Sources (each fetched and read 2026-12-07):
  SCNS flat file (scratchpad/crslist.txt via scratchpad/b281/flat.py): carriers, titles, credits, statewide titles,
    status. UCF MAS4934 deleted effective 2026-08-01 (FSU now the only carrier); FAU MUL4383 Jazz/Pop Lit I deleted
    2017-05-01, MUL4384 still active in SCNS.
  Statewide inventory (docs/All_StatewideInventory.xlsx via scratchpad/b271_inv.py): FGCU MAS5117 (description,
    outcomes, texts), FAU MAS6318 (objectives, texts), UF MAS7396 ("current topics in algebra"), UCF MAS4934 (old entry).
  UCF Kuali 2026-2027 graduate catalogue (scratchpad/b281/kuali_find.py, b280/kuali.py): MAS5937 Special Topics 3 cr
    fixed, repeatable; MAS6909 Research Report 1-99 cr, repeatable. MAS4904 and MAS5957 not in either 2026-27 catalogue.
    Mathematical Science MS (Master Along the Way) non-thesis requirement (scratchpad/b281/kuali_prog.py).
  UF catalogue search MAS 7396 (3 credits, max 6; prerequisites MAA 6407, MAA 6617, MAS 6332 or MTG 6347).
  FAU Coursedog (scratchpad/coursedog.py find fau): MAS6318 (prerequisites MAS 2103 and MAS 4301, min C); MUL4384 not
    found; cache shows MUL4383 Inactive since 201705.
  FSU Coursedog (coursedog.py find fsu MAS4934): 1-3 credits, repeatable to 12 hours, within the same semester.
  FGCU catalogue mas.pdf: MAS 5117 (3 credits, no prerequisite listed).
  Outside links: scratchpad/b281/links.py.
"""
import io
import json
import os
import sys

sys.path.insert(0, 'scratchpad')
from b280_build import (AMS, EXCESS_UNI, MIT702, MIT705, TRANSFER_SHELL, UCF_EL, UCF_FA_SA, VAR_AID, a,  # noqa: E402
                        box, offering, sections, site, table)

UF_7396 = 'https://catalog.ufl.edu/search/?P=MAS%207396'
UF_MATH = 'https://math.ufl.edu/'
FAU_MATH = 'https://www.fau.edu/science/departments/math/'
FAU_MUSIC = 'https://www.fau.edu/artsandletters/departments/music/'
FGCU_MAS = 'https://catalog.fgcu.edu/courses/mas/mas.pdf'
FSU_MATH = 'https://mathematics.fsu.edu'
UCF_MATH = 'https://sciences.ucf.edu/math/'
UCF_HONORS = 'https://honors.ucf.edu/'
VMLS = 'https://web.stanford.edu/~boyd/vmls/'
MIT065 = ('https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-'
          'spring-2018/')

GRAD_VAR = (
    "<h3>Variable credit and enrolment status</h3><p>The credit you register for is what counts toward full-time "
    "graduate enrolment, assistantship and fellowship requirements, financial aid, and veterans' and visa enrolment "
    "rules. Graduate full-time thresholds differ from undergraduate ones; confirm the total with the graduate "
    "programme before the add/drop deadline.</p>")

G = {}

# ================================================================ MAS5957 (UCF, graduate study abroad)
G['MAS5957'] = {
    'title': 'Study Abroad (Graduate Mathematics)',
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        "UCF records MAS5957 at variable credit; it is a graduate registration number for approved study abroad work, "
        "not a course with its own prerequisites. Requirements are the programme's, and work taken abroad must be "
        "approved in advance by the graduate programme in mathematics to count toward the degree."),
    'version': '1.0',
    'offering_notes': {
        'summary': 'One Florida public institution carries MAS5957: the University of Central Florida, at variable '
                   'credit (graduate level).',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "UCF records VAR. The guide uses 3 credits (one typical course) and 45 hours by Florida's "
                      "15-hours-per-credit convention; the real figure is set by the work taken abroad.",
        'offerings': [offering('UCF', 'University of Central Florida', 'Study Abroad', None, None,
                               "Variable credit (VAR). Not in UCF's 2026-2027 graduate catalogue. Statewide title: "
                               'Activities/Performances/Publications.')],
    },
}
G['MAS5957']['html_content'] = sections(
    box("Variable-content course", "MAS5957 is a graduate study abroad registration number. The course a student "
        "takes abroad, its content, place and credit, comes from the programme: a UCF faculty-led course, a partner "
        "university, or a research visit. This guide explains how the number and the process work; it is not a "
        "syllabus.")
    + "<p><strong>MAS5957 Study Abroad</strong> is carried in Florida's public colleges and universities only by the "
    "<strong>University of Central Florida</strong>, in the algebra prefix (MAS) at the 5000 (graduate) level. The "
    "statewide title is the generic "
    "<strong>Activities/Performances/Publications</strong>, which says nothing about the content.</p>"
    "<p>UCF records the number in the statewide course inventory at <strong>variable</strong> credit (<em>VAR</em>), "
    "and it does not appear in UCF's 2026-2027 graduate catalogue: it is one of the reserved numbers kept in each "
    "prefix for work arranged student by student. <strong>Ask what your registration is worth before you "
    "register.</strong></p>"
    "<p>The undergraduate counterpart is " + site('MAS4955', 'Study Abroad') + ". Where graduate work abroad matches "
    "a regular UCF course (for example " + site('MAS5311', 'Algebra I') + "), it is usually better to have it "
    "evaluated as that course, because a named course can satisfy a degree requirement and a study abroad number may "
    "count only as an elective, if at all.</p>",
    [
        "Complete an approved course of graduate study abroad in mathematics and earn credit for it.",
        "Work in a different academic setting and research culture.",
    ],
    [
        "Depending on the programme: study algebra, number theory or another area in a host university's graduate "
        "course.",
        "Depending on the programme: work with a research group abroad and present the work on return.",
    ],
    [
        "The content of the approved course or research work taken abroad.",
    ],
    [
        "Seminars or summer schools in algebra and related areas, where a programme includes them.",
    ],
    "<p><strong>Approval.</strong> Plan with the graduate programme director before you go: which work abroad will "
    "count, how many credits, and whether it will be posted under this number or as a named UCF course. Graduate "
    "programmes limit how much elective or outside credit counts toward a degree.</p>"
    "<p><strong>Grading and credit.</strong> The grade and credit come from the work abroad and are posted once the "
    "programme reports them. Ask before you go how the host's grades will be converted.</p>",
    [
        "Mathematicians (SOC 15-2021) and postsecondary mathematics teachers (25-1022): international collaboration "
        "is ordinary in mathematical research, and time abroad is an asset in an academic career.",
        "Statisticians (15-2041), actuaries (15-2011) and data scientists (15-2051) in international firms.",
    ],
    [
        a(UCF_FA_SA, "UCF Student Financial Assistance: Study Abroad") + " (which aid applies to which programme, "
        "and the forms).",
        a(UCF_EL, "UCF Experiential Learning") + " (UCF's overview of study abroad among its experiential options).",
        a(UCF_MATH, "UCF Department of Mathematics") + " (its graduate programmes and advisors).",
        "Related courses on this site: " + site('MAS4955', 'Study Abroad') + " (undergraduate), " +
        site('MAS5311', 'Algebra I') + ".",
    ],
    "<h3>Offering Notes</h3>" + table([('University of Central Florida', 'Study Abroad', 'variable (VAR)',
                                        'not published')]) +
    "<p>The page's figures of 3 credits and 45 hours are a placeholder for one typical course.</p>"
    "<h3>Financial aid</h3><p>UCF's financial aid page explains which study abroad programmes qualify for which aid, "
    "the enrolment that aid requires (approved study abroad coursework counts toward it), and that some costs "
    "(deposits, airfare, visas) may be due before aid is paid. Read it before committing to a programme.</p>"
    + GRAD_VAR + TRANSFER_SHELL,
)

# ================================================================ MUL4384 (FAU, retired)
G['MUL4384'] = {
    'title': 'Jazz/Pop Literature II',
    'credits': 2,
    'contact_hours': 30,
    'prerequisites': (
        "Retired in practice: Florida Atlantic University, the only carrier, does not list MUL4384 in its current "
        "catalogue, and FAU retired the first half, MUL 4383 Jazz/Pop Literature, in 2017. When it ran, the first half "
        "required the ability to read lead sheets (melody with chord symbols); the second half followed it. For the "
        "subject at FAU now, see MUN 4015 Commercial Music Ensemble (audition) or FAU's jazz and popular music "
        "history courses."),
    'version': '1.0',
    'offering_notes': {
        'summary': 'One institution, Florida Atlantic University, at 2 credits. The state record still lists the '
                   'number; FAU’s catalogue does not, and its first half was retired in 2017.',
        'hours_source': 'derived',
        'derived_contact_hours': 30,
        'derivation': "Florida convention: 15 contact hours per credit, so 30 for 2 credits. FAU's record for the "
                      "first half shows 2 'other' (non-lecture) hours a week.",
        'offerings': [offering('FAU', 'Florida Atlantic University', 'Jazz/Pop Lit II', 2, None,
                               'Active in the SCNS record (created 1990); not in FAU’s current catalogue. '
                               'MUL 4383 Jazz/Pop Lit I discontinued 2017-05-01.')],
    },
}
G['MUL4384']['html_content'] = sections(
    box("Retired course", "Only <em>Florida Atlantic University</em> carries MUL4384, and the state record still "
        "shows the number, but FAU's current catalogue does not list it, and FAU discontinued its first half, MUL 4383 "
        "Jazz/Pop Literature I, in May 2017. This guide says what the course was and where FAU teaches the subject "
        "now.")
    + "<p><strong>MUL4384 Jazz/Pop Lit II</strong> is a 2-credit, senior-level music literature course (the MUL "
    "prefix covers music literature) that FAU paired with <strong>MUL 4383</strong>. FAU publishes no description for "
    "the second half. Its description of the first half reads: <em>a study of standard Jazz, Popular, Rock and "
    "Country music literature through classroom performance with voice or instrument</em>, with the prerequisite "
    "<em>ability to read lead sheets (music with melody and chord symbols)</em>.</p>"
    "<p>So the course was a performance-based way of learning the repertoire: students played or sang the standard "
    "songs of jazz and popular music from lead sheets rather than studying them only by listening. The second "
    "semester continued the first.</p>"
    "<p><strong>Where FAU teaches the subject now.</strong> FAU's current catalogue carries " +
    site('MUN4015', 'Commercial Music Ensemble') + " (audition; students <em>analyze, study, arrange, and perform a "
    "variety of commercial music styles</em>), Chamber Jazz (MUN 4714) and the Jazz Orchestra (MUN 4713), and two "
    "history surveys, Jazz in American Society (MUH 3801) and American Popular Music and Culture (MUH 3521).</p>",
    [
        "Perform standard jazz and popular repertoire from lead sheets, on voice or an instrument.",
        "Recognise the standard songs of the jazz, popular, rock and country repertoires.",
    ],
    [
        "What a course of this kind commonly covered: realise chord symbols in an accompaniment or a bass line.",
        "Commonly: describe the form of a standard (for example 32-bar AABA and 12-bar blues) and the style traits "
        "of the main eras.",
        "Commonly: improvise simply over a standard's chord changes.",
    ],
    [
        "Standard jazz, popular, rock and country literature.",
        "Reading lead sheets: melody with chord symbols.",
    ],
    [
        "Commonly: song forms, the Great American Songbook, blues, and the main jazz and rock styles.",
        "Commonly: arranging a lead sheet for the players available.",
    ],
    None,
    [
        "Performing and session musicians (SOC 27-2042), music directors (27-2041) and music teachers (25-2031, "
        "25-1121): the standard repertoire and lead-sheet reading are working skills in all of these.",
    ],
    [
        a(FAU_MUSIC, "FAU Department of Music") + " (its current jazz and commercial music courses and ensembles).",
        "Related course on this site: " + site('MUN4015', 'Commercial Music Ensemble') + " (FAU's active "
        "performance course in commercial music styles).",
    ],
    "<h3>Offering Notes</h3>" + table([('Florida Atlantic University', 'Jazz/Pop Lit II (not in the current '
                                        'catalogue)', '2', '30 (derived)')]) +
    "<p>2 credits; 30 contact hours derived at 15 per credit. FAU's record for the first half shows its 2 hours a "
    "week as non-lecture time, which fits a performance class.</p>"
    "<h3>Transfer</h3><p>A transcript that shows MUL 4384 is 2 credits of upper-division music literature. A music "
    "programme will compare it with its own jazz or popular music literature requirement; keep any syllabus or "
    "repertoire list you have.</p>",
)

# ================================================================ MAS5937 (UCF, graduate special topics)
G['MAS5937'] = {
    'title': 'Special Topics (Graduate Algebra)',
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        "UCF: graduate standing or permission of the instructor; each topic sets its own background. For an algebra "
        "topic expect abstract algebra (MAS 4301) and linear algebra at least. UCF lists it at 3 credits, repeatable "
        "for credit under a different topic."),
    'version': '1.0',
    'offering_notes': {
        'summary': 'One Florida public institution carries MAS5937: the University of Central Florida. Its 2026-2027 '
                   'graduate catalogue lists it at 3 credits, repeatable; the state record shows variable credit.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "Florida convention: 45 contact hours for a 3-credit lecture course.",
        'offerings': [offering('UCF', 'University of Central Florida', 'Special Topics', 3, None,
                               'UCF 2026-2027 graduate catalogue: 3 credits (fixed), repeatable. SCNS record: VAR. '
                               'School of Data, Mathematical, and Statistical Sciences. Statewide title: Special '
                               'Topics/Seminars.')],
    },
}
G['MAS5937']['html_content'] = sections(
    box("Variable-content course", "MAS5937 is a special topics number: each offering has its own subject, set by "
        "the instructor and named in the section title. UCF publishes no description for it. This guide explains how "
        "the number works and what a graduate algebra topics course commonly covers; it is not a syllabus.")
    + "<p><strong>MAS5937 Special Topics</strong> is carried in Florida's public colleges and universities only by "
    "the <strong>University of Central Florida</strong>, in its <strong>School of Data, Mathematical, and Statistical "
    "Sciences</strong> (College of Sciences). UCF's 2026-2027 graduate catalogue lists it at <strong>3 credits, "
    "repeatable for credit</strong>; the statewide record still shows the older variable-credit entry. The MAS "
    "prefix covers algebraic structures, linear algebra and number theory, so a section is usually a topic in one "
    "of those areas. UCF also carries a 6000-level special topics number in the prefix, " +
    site('MAS6938', 'Special Topics') + ".</p>"
    "<p>Departments use a 5000-level topics number to try out a new course, to follow a visiting or new faculty "
    "member's speciality, or to serve a small group of students who need a subject no regular course offers.</p>",
    [
        "Meet the outcomes in the syllabus of the section taken.",
        "Understand and prove the main results of the topic, and work its examples.",
        "Write mathematics at graduate level.",
    ],
    [
        "Commonly in algebra: group theory beyond the first course (group actions, Sylow theory, representations).",
        "Commonly: rings, modules and fields; Galois theory.",
        "Commonly: algebraic number theory, coding theory or cryptography.",
        "Commonly in linear algebra: matrix analysis, numerical linear algebra or random matrices.",
    ],
    [
        "The topic named in the section title and syllabus.",
    ],
    [
        "Groups, rings, fields and modules.",
        "Linear algebra and matrix theory.",
        "Number theory and its applications (coding, cryptography).",
    ],
    "<p><strong>Finding the topic.</strong> Read the section title in the class schedule and ask the instructor for "
    "a syllabus before registering; the course number alone does not tell you what is taught.</p>"
    "<p><strong>Counting toward the degree.</strong> Ask the graduate advisor whether a given topic counts as an "
    "elective in your programme, and how many topics credits the degree allows.</p>",
    [
        "Mathematicians (SOC 15-2021) and postsecondary mathematics teachers (25-1022), usually after a master's or "
        "doctorate.",
        "Cryptography and information security, and data science (15-2051), where algebra and linear algebra are "
        "used directly.",
    ],
    [
        a(UCF_MATH, "UCF Department of Mathematics") + " (its graduate programmes, courses and faculty).",
        a(MIT702, "MIT OpenCourseWare 18.702 Algebra II") + " (free lecture materials on groups, rings and fields; a "
        "similar course, not an equivalent for transfer).",
        a(AMS, "American Mathematical Society") + " (the professional society).",
        "Related courses on this site: " + site('MAS5311', 'Algebra I') + ", " + site('MAS6312', 'Algebra II') +
        ", " + site('MAS6938', 'Special Topics') + ".",
    ],
    "<h3>Offering Notes</h3>" + table([('University of Central Florida', 'Special Topics', '3 (catalogue); VAR in '
                                        'the state record', '45 (derived)')]) +
    "<p>Because the number repeats under different topics, a transcript can show MAS 5937 more than once. Keep each "
    "syllabus: it is the only record of what each one covered.</p>" + TRANSFER_SHELL,
)

# ================================================================ MAS7396 (UF)
G['MAS7396'] = {
    'title': 'Advanced Topics in Algebra I',
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': "UF: MAA 6407, MAA 6617, MAS 6332 or MTG 6347 (graduate analysis, algebra or topology).",
    'version': '1.0',
    'offering_notes': {
        'summary': 'One Florida public institution carries MAS7396: the University of Florida, at 3 credits, '
                   'repeatable to 6.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "Florida convention: 45 contact hours for a 3-credit lecture course.",
        'offerings': [offering('UF', 'University of Florida', 'Advanced Topics in Algebra I', 3, None,
                               '3 credits, maximum 6; letter grade. Description: current topics in algebra. '
                               'Statewide title: Topics in Algebra I.')],
    },
}
G['MAS7396']['html_content'] = sections(
    box("Limited information", "Only the <em>University of Florida</em> offers MAS7396 in Florida's public colleges "
        "and universities, and it publishes a four-word description, <em>current topics in algebra</em>. This guide "
        "sets out what the record shows and what a doctoral topics course in algebra commonly covers. Check the "
        "section's syllabus before relying on it.")
    + "<p><strong>MAS7396 Advanced Topics in Algebra I</strong> is a 7000-level (doctoral) course in UF's "
    "<strong>Department of Mathematics</strong>. UF's 2026-2027 catalogue: <em>3 Credits, Max 6 Credits. Grading "
    "Scheme: Letter Grade. Current topics in algebra. Prerequisite: MAA 6407, MAA 6617, MAS 6332 or MTG 6347.</em></p>"
    "<p>The prerequisite list is the best signal of the level. Any one of a first-year graduate course in complex "
    "analysis or real analysis, graduate algebra or algebraic topology admits a student, so the course sits after "
    "the doctoral qualifying sequence and before or alongside dissertation research. The <em>Max 6 Credits</em> "
    "means it can be taken twice under different topics. The statewide title is <strong>Topics in Algebra I</strong>.</p>",
    [
        "Meet the outcomes in the syllabus of the section taken.",
        "Read and present current research literature in the topic.",
        "Prove results at the level of a research paper.",
    ],
    [
        "Commonly, depending on the instructor: representation theory of groups or algebras.",
        "Commonly: commutative algebra and algebraic geometry.",
        "Commonly: algebraic number theory or arithmetic geometry.",
        "Commonly: homological algebra and category theory; Lie theory.",
    ],
    [
        "A current area of algebra chosen by the instructor and named in the section.",
    ],
    [
        "Representation theory; commutative algebra; algebraic geometry; number theory; homological algebra; Lie "
        "algebras.",
    ],
    "<p><strong>Who takes it.</strong> Doctoral students in mathematics working toward, or already in, algebra "
    "research, and students from neighbouring areas who need the topic for their own work. Ask the instructor for "
    "the reading list before registering: a research-level topics course often works from papers and a recent "
    "monograph rather than a textbook.</p>",
    [
        "Mathematicians (SOC 15-2021) and postsecondary mathematics teachers (25-1022): a doctoral topics course is "
        "part of preparing for research in algebra.",
        "Cryptography and coding research, where algebraic number theory and algebraic geometry are used directly.",
    ],
    [
        a(UF_7396, "UF catalogue entry for MAS 7396") + ".",
        a(UF_MATH, "UF Department of Mathematics") + " (its graduate programme and algebra faculty).",
        a(MIT705, "MIT OpenCourseWare 18.705 Commutative Algebra") + " (free graduate materials on rings and "
        "modules; a similar course, not an equivalent for transfer).",
        "Related courses on this site: " + site('MAS5311', 'Algebra I') + ", " + site('MAS6312', 'Algebra II') +
        ", " + site('MAS6333', 'Commutative Algebra') + ".",
    ],
    "<h3>Offering Notes</h3>" + table([('University of Florida', 'Advanced Topics in Algebra I', '3 (max 6)',
                                        '45 (derived)')]) +
    "<p>Doctoral courses do not usually transfer between universities as credit; a receiving programme reads the "
    "syllabus and may count the work toward its own requirements.</p>",
)

# ================================================================ MAS6318 (FAU)
G['MAS6318'] = {
    'title': 'Advanced Algebra and Geometry',
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        "FAU: MAS 2103 (Matrix Theory) and MAS 4301 (Modern Algebra), each with a minimum grade of C. FAU states the "
        "course is not intended for students in the Ph.D. program in mathematics."),
    'version': '1.0',
    'offering_notes': {
        'summary': 'One Florida public institution carries MAS6318: Florida Atlantic University, at 3 credits.',
        'hours_source': 'published',
        'derived_contact_hours': 45,
        'derivation': "FAU's record gives 3 lecture hours a week; over a 15-week term that is 45 contact hours.",
        'offerings': [offering('FAU', 'Florida Atlantic University', 'Advanced Algebra and Geometry', 3, 45,
                               'Graduate. 3 lecture hours a week. Prerequisites MAS 2103 and MAS 4301, minimum C. '
                               'Not intended for mathematics Ph.D. students.')],
    },
}
G['MAS6318']['html_content'] = sections(
    box("Limited information", "Only <em>Florida Atlantic University</em> offers MAS6318 in Florida's public colleges "
        "and universities, and it publishes a two-sentence description, three course objectives and two textbooks. "
        "This guide sets out what the record shows and what a course of this kind commonly covers. Check the "
        "syllabus before relying on it.")
    + "<p><strong>MAS6318 Advanced Algebra and Geometry</strong> is a 3-credit graduate course in FAU's "
    "<strong>Department of Mathematical Sciences</strong>. FAU's description: <em>Integrative treatment of advanced "
    "topics in classical algebra and geometry. Not intended for students in the Ph.D. program in mathematics.</em> "
    "The prerequisites are <strong>MAS 2103</strong> (Matrix Theory) and <strong>MAS 4301</strong> (Modern Algebra), "
    "each with at least a C.</p>"
    "<p>FAU's objectives say students will learn an integrative treatment of advanced topics in classical algebra and "
    "geometry; handle more efficiently challenging problems in classical algebra, geometry and calculus; and write "
    "simple proofs of propositions when possible. The texts FAU filed are J. Bewersdorff, <em>Galois Theory for "
    "Beginners</em> (AMS, 2006), and C. V. Durell and A. Robson, <em>Advanced Trigonometry</em> (Dover reprint, "
    "2003).</p>"
    "<p>Read together, the exclusion of doctoral students, the problem-solving objective and the two texts point to a "
    "course for master's students and practising or future <strong>teachers of mathematics</strong>: the classical "
    "mathematics behind the school and college curriculum, from the solution of polynomial equations to "
    "trigonometric identities, seen from an advanced standpoint. That reading is an inference from the record; FAU "
    "does not state the audience.</p>",
    [
        "Treat advanced topics in classical algebra and geometry as one subject (FAU's objective).",
        "Solve challenging problems in classical algebra, geometry and calculus efficiently (FAU's objective).",
        "Write simple proofs of propositions where possible (FAU's objective).",
    ],
    [
        "From Bewersdorff's text, commonly: explain why cubic and quartic equations have formulas in radicals and "
        "quintics in general do not.",
        "From Durell and Robson, commonly: prove and apply trigonometric identities, series and complex-number "
        "methods in trigonometry.",
        "Commonly: connect geometric constructions (ruler and compass) to field extensions.",
    ],
    [
        "Classical algebra: polynomial equations and their solution.",
        "Classical geometry and trigonometry.",
        "Proof writing.",
    ],
    [
        "Commonly from the texts: solution of cubics and quartics, symmetric polynomials, an introduction to Galois "
        "groups and solvability, constructible numbers.",
        "Commonly: De Moivre's theorem, trigonometric series and products, complex numbers in geometry.",
    ],
    None,
    [
        "Secondary and postsecondary mathematics teachers (SOC 25-2031, 25-1022): a deeper view of the algebra and "
        "geometry they teach. Florida college mathematics instructors generally need a master's with graduate "
        "mathematics credit.",
        "Mathematicians and statisticians (15-2021, 15-2041) at master's level.",
    ],
    [
        a(FAU_MATH, "FAU Department of Mathematical Sciences") + " (its graduate programmes).",
        a(MIT702, "MIT OpenCourseWare 18.702 Algebra II") + " (free materials including Galois theory; a similar "
        "course, not an equivalent for transfer).",
        "Related courses on this site: " + site('MAS4301', 'Abstract Algebra I') + " (the prerequisite), " +
        site('MAS2103', 'Linear Algebra') + ", " + site('MAS6333', 'Commutative Algebra') + " (FAU's doctoral-track "
        "algebra).",
    ],
    "<h3>Offering Notes</h3>" + table([('Florida Atlantic University', 'Advanced Algebra and Geometry', '3',
                                        '45 (3 lecture hours a week)')]) +
    "<h3>Not for the doctorate</h3><p>FAU says the course is not intended for students in its mathematics Ph.D. "
    "programme. If you might move from a master's into the doctorate, ask whether MAS 6318 will count toward the "
    "doctoral requirements before you rely on it.</p>",
)

# ================================================================ MAS6909 (UCF, graduate research report)
G['MAS6909'] = {
    'title': 'Research Report (Mathematics)',
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        "UCF: graduate standing and a supervising faculty member who has agreed the project; approval of the "
        "graduate advisor. UCF lists the number at 1 to 99 credits, repeatable; the credit for a registration is set "
        "when it is arranged."),
    'version': '1.0',
    'offering_notes': {
        'summary': 'One Florida public institution carries MAS6909: the University of Central Florida, at variable '
                   'credit (1 to 99 in its 2026-2027 graduate catalogue).',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "UCF records variable credit. The guide uses 3 credits and 45 hours (Florida's "
                      "15-hours-per-credit convention) as a placeholder for one typical registration.",
        'offerings': [offering('UCF', 'University of Central Florida', 'Research Report', None, None,
                               'UCF 2026-2027 graduate catalogue: 1 to 99 credits, repeatable. SCNS: VAR. Statewide '
                               'title: Directed Reading/Directed Independent Study.')],
    },
}
G['MAS6909']['html_content'] = sections(
    box("Variable-content course", "MAS6909 is a graduate research report number: a student writes a report on a "
        "research project supervised by a faculty member. The topic and the work are different for every student. "
        "This guide explains how the number works; it is not a syllabus.")
    + "<p><strong>MAS6909 Research Report</strong> is carried in Florida's public colleges and universities only by "
    "the <strong>University of Central Florida</strong>, in its <strong>School of Data, Mathematical, and Statistical "
    "Sciences</strong>. UCF's 2026-2027 graduate catalogue lists it at <strong>1 to 99 credits, repeatable</strong>, "
    "with no description. The statewide title is <strong>Directed Reading/Directed Independent Study</strong>.</p>"
    "<p><strong>How UCF uses this kind of number.</strong> UCF's Mathematical Science MS (the Master Along the Way "
    "track for students in the mathematics Ph.D.) has a 6-credit non-thesis requirement of research-oriented work, "
    "which <em>can include credit hours in internship (MAP 6946), research project (MAP 6909), independent study "
    "(MAP 6908), restricted electives or directed research (MAP 6918), as approved by the student's graduate "
    "advisor</em>. MAP 6909 is the same research report number in the applied mathematics prefix; MAS 6909 is its "
    "counterpart in algebra (see " + site('MAP6909', 'Research Report') + ").</p>",
    [
        "Agree a research question and plan with a supervising faculty member.",
        "Carry out the study: read the literature, work the mathematics, and where needed compute.",
        "Write a research report in the conventions of mathematical writing, with complete proofs or analysis and "
        "references.",
    ],
    [
        "Depending on the project: present the work in a seminar or to a committee.",
        "Depending on the project: use computer algebra or programming to test conjectures and examples.",
    ],
    [
        "The research topic set in the agreement.",
        "Mathematical writing and the use of the research literature.",
    ],
    [
        "Commonly in algebra: group, ring or field theory; linear algebra and matrix theory; number theory, coding "
        "and cryptography.",
        "Typesetting mathematics in LaTeX.",
    ],
    "<p><strong>Arranging it.</strong> Ask a faculty member in your area to supervise, agree in writing what the "
    "report will contain and how it will be judged, and get the graduate advisor's approval before registering.</p>"
    "<p><strong>Grading.</strong> Set by the supervisor, commonly on the written report and progress meetings, and "
    "sometimes a short presentation.</p>",
    [
        "Mathematicians (SOC 15-2021), statisticians (15-2041) and data scientists (15-2051): a research report is "
        "evidence of independent work for employers and doctoral admissions.",
        "Postsecondary mathematics teachers (25-1022).",
    ],
    [
        a(UCF_MATH, "UCF Department of Mathematics") + " (its graduate programmes and faculty research areas).",
        a(AMS, "American Mathematical Society") + " (the professional society; journals and writing guides).",
        "Related courses on this site: " + site('MAP6909', 'Research Report') + " (UCF, applied mathematics), " +
        site('MAS5917', 'Directed Research') + ".",
    ],
    "<h3>Offering Notes</h3>" + table([('University of Central Florida', 'Research Report', '1 to 99 (variable)',
                                        'not published')]) +
    "<p>The page's figures of 3 credits and 45 hours are a placeholder for one typical registration.</p>"
    + GRAD_VAR + TRANSFER_SHELL,
)

# ================================================================ MAS4934 (FSU; UCF deleted 2026-08-01)
G['MAS4934'] = {
    'title': 'Topics in Algebra',
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        "FSU: none listed; topics in algebra assume abstract algebra and linear algebra, so ask the instructor. FSU "
        "lists 1 to 3 credits, repeatable to 12 hours. (UCF's version, discontinued August 2026, required MAS 3106 and "
        "MAS 4301.)"),
    'version': '1.0',
    'offering_notes': {
        'summary': 'One Florida public institution carries MAS4934 now: Florida State University, at 1 to 3 credits, '
                   'repeatable to 12. UCF carried it at 3 credits until 1 August 2026.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "FSU records 3 contact hours a week for a 3-credit section; 45 over a 15-week term.",
        'offerings': [offering('FSU', 'Florida State University', 'Topics in Algebra', None, None,
                               '1 to 3 credits; repeatable to 12 semester hours, also within the same semester. '
                               'Statewide title: Topics in Algebra and Discrete Mathematics.')],
    },
}
G['MAS4934']['html_content'] = sections(
    box("Variable-content course", "MAS4934 is a topics number: each offering has its own subject in algebra, set "
        "by the instructor. Florida State University, the only current carrier, describes it only as a special topics "
        "course. This guide explains how the number works and what an undergraduate algebra topics course commonly "
        "covers; it is not a syllabus.")
    + "<p><strong>MAS4934 Topics in Algebra</strong> is carried by <strong>Florida State University</strong>. FSU's "
    "bulletin: <em>Special topics course. May be repeated to a maximum of twelve semester hours. May be repeated "
    "within the same semester.</em> FSU records it at <strong>1 to 3 credits</strong>. The statewide title is "
    "<strong>Topics in Algebra and Discrete Mathematics</strong>.</p>"
    "<p>The <strong>University of Central Florida</strong> also carried MAS4934 until the state record discontinued "
    "it on 1 August 2026. Its description is a useful picture of what the number holds: <em>Advanced topics in "
    "abstract algebra and discrete mathematics. Selection of topics will vary. May be used in the degree program a "
    "maximum of 3 times</em>, at 3 credits, with MAS 3106 and MAS 4301 or consent of the instructor as "
    "prerequisites. Students who took it at UCF keep the credit; it is simply no longer offered there.</p>",
    [
        "Meet the outcomes in the syllabus of the section taken.",
        "Understand and prove the main results of the chosen topic and work its examples.",
        "Write proofs at the level of an upper-division mathematics course.",
    ],
    [
        "Commonly: groups and their actions, rings and fields beyond the first abstract algebra course.",
        "Commonly: Galois theory, finite fields and their use in coding theory and cryptography.",
        "Commonly in the discrete side of the statewide title: combinatorics, graph theory or algebraic "
        "combinatorics.",
        "Commonly: number theory.",
    ],
    [
        "The topic named in the section title and syllabus.",
    ],
    [
        "Groups, rings, fields; Galois theory; finite fields; coding theory; cryptography; combinatorics; number "
        "theory.",
    ],
    "<p><strong>Finding the topic.</strong> Read the section title in FSU's class schedule and ask the instructor "
    "for a syllabus before registering.</p>"
    "<p><strong>Repeating it.</strong> Because the number can be repeated, even in the same semester, two different "
    "topics can both be on a transcript as MAS 4934. Check with an advisor how many topics credits your major "
    "counts.</p>",
    [
        "Mathematicians (SOC 15-2021) and statisticians (15-2041), usually after graduate study.",
        "Secondary mathematics teachers (25-2031); cryptography and information security, where finite fields and "
        "number theory are used directly.",
    ],
    [
        a(FSU_MATH, "FSU Department of Mathematics") + " (its undergraduate courses and advisors).",
        a(MIT702, "MIT OpenCourseWare 18.702 Algebra II") + " (free materials on groups, rings and fields; a similar "
        "course, not an equivalent for transfer).",
        "Related courses on this site: " + site('MAS4301', 'Abstract Algebra I') + ", " +
        site('MAS4302', 'Abstract Algebra II') + ", " + site('MAS6933', 'Topics in Algebra') + " (UNF, graduate).",
    ],
    "<h3>Offering Notes</h3>" + table([
        ('Florida State University', 'Topics in Algebra', '1 to 3 (variable); repeatable to 12', '45 for 3 credits'),
        ('University of Central Florida', 'Topics in Algebra (discontinued 1 August 2026)', '3', 'not published')]) +
    "<p>The page's figures of 3 credits and 45 hours are for one full 3-credit section.</p>"
    + VAR_AID + EXCESS_UNI + TRANSFER_SHELL,
)

# ================================================================ MAS4904 (UCF honors)
G['MAS4904'] = {
    'title': 'Honors Directed Readings II (Mathematics)',
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        "UCF: honors standing and a supervising mathematics faculty member; it follows MAS 4903 Honors Directed "
        "Readings I. UCF records variable credit; the credit and the reading plan are agreed before registration."),
    'version': '1.0',
    'offering_notes': {
        'summary': 'One Florida public institution carries MAS4904: the University of Central Florida, at variable '
                   'credit, flagged as an honors course.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "UCF records VAR. The guide uses 3 credits and 45 hours (Florida's 15-hours-per-credit "
                      "convention) as a placeholder for one typical registration.",
        'offerings': [offering('UCF', 'University of Central Florida', 'Honors Directed Readings II', None, None,
                               "Variable credit (VAR); honors. Not in UCF's 2026-2027 undergraduate catalogue. "
                               'Statewide title: Directed Reading/Directed Independent Study.')],
    },
}
G['MAS4904']['html_content'] = sections(
    box("Variable-content course", "MAS4904 is an honors directed reading number: an honors student reads a topic "
        "in mathematics under a faculty member's direction. The content is different for every student. This guide "
        "explains how the number works; it is not a syllabus.")
    + "<p><strong>MAS4904 Honors Directed Readings II</strong> is carried in Florida's public colleges and "
    "universities only by the <strong>University of Central Florida</strong>. The state record flags it as an honors "
    "course at <strong>variable</strong> credit and gives the statewide title <strong>Directed Reading/Directed "
    "Independent Study</strong>. It is the second of a pair; the first is " +
    site('MAS4903', 'Honors Directed Readings I') + ". Neither number appears in UCF's 2026-2027 undergraduate "
    "catalogue: they are reserved numbers used when a reading is arranged. <strong>Ask what your registration is "
    "worth before you register.</strong></p>"
    "<p>Honors directed readings commonly let a student go further in a subject than the regular courses do, or "
    "prepare the background for an honors thesis. At UCF, honors work is coordinated with the Burnett Honors College; "
    "UCF publishes no description of what this number requires, so the plan is whatever the student and the "
    "supervisor agree.</p>",
    [
        "Agree with a supervising faculty member a reading plan that continues the first semester's.",
        "Read mathematics independently, at a level beyond the regular courses.",
        "Write mathematics clearly: proofs, solutions or an expository paper.",
    ],
    [
        "Depending on the plan: prepare the background and proposal for an honors thesis.",
        "Depending on the plan: present the topic in a seminar.",
    ],
    [
        "The reading set in the agreement.",
    ],
    [
        "Commonly in algebra: group and ring theory, fields and Galois theory, linear algebra, number theory, coding "
        "theory, cryptography.",
    ],
    "<p><strong>Arranging it.</strong> Agree the plan, the credit and how the work will be graded with the supervisor "
    "before registration, and check with the honors college how the readings fit any honors requirement you are "
    "completing.</p>",
    [
        "Mathematicians (SOC 15-2021) and statisticians (15-2041), usually after graduate study: honors readings are "
        "good preparation for research and support a letter of recommendation.",
        "Secondary mathematics teachers (25-2031) and actuaries (15-2011).",
    ],
    [
        a(UCF_HONORS, "UCF Burnett Honors College") + " (honors requirements and the honors thesis).",
        a(UCF_MATH, "UCF Department of Mathematics") + " (faculty and their areas).",
        "Related courses on this site: " + site('MAS4903', 'Honors Directed Readings I') + ", " +
        site('MAS4301', 'Abstract Algebra I') + ".",
    ],
    "<h3>Offering Notes</h3>" + table([('University of Central Florida', 'Honors Directed Readings II',
                                        'variable (VAR)', 'not published')]) +
    "<p>The page's figures of 3 credits and 45 hours are a placeholder for one typical registration.</p>"
    + VAR_AID + EXCESS_UNI + TRANSFER_SHELL,
)

# ================================================================ MAS5117 (FGCU)
G['MAS5117'] = {
    'title': 'Math for Machine Learning',
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        "FGCU lists no prerequisite. The course works with block matrices, least squares, principal component "
        "analysis and regularised regression, so expect linear algebra (MAS 3105 or equivalent), calculus and some "
        "programming; ask the department if unsure."),
    'version': '1.0',
    'offering_notes': {
        'summary': 'One Florida public institution carries MAS5117: Florida Gulf Coast University, at 3 credits '
                   '(graduate level, added 2024).',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "Florida convention: 45 contact hours for a 3-credit lecture course.",
        'offerings': [offering('FGCU', 'Florida Gulf Coast University', 'Math for Machine Learning', 3, None,
                               'No prerequisite listed in the catalogue. Effective August 2024.')],
    },
}
G['MAS5117']['html_content'] = sections(
    box("Limited information", "Only <em>Florida Gulf Coast University</em> offers MAS5117 in Florida's public "
        "colleges and universities. FGCU publishes a full description, three outcomes and two textbooks, so this "
        "guide follows them; what is not in FGCU's record is marked as commonly covered. Check the syllabus before "
        "relying on it.")
    + "<p><strong>MAS5117 Math for Machine Learning</strong> is a 3-credit, 5000-level course at "
    "<strong>Florida Gulf Coast University</strong>, added to the state record in 2024. FGCU's catalogue: "
    "<em>Numerical methods underlying a variety of modern machine learning and data analysis techniques are "
    "discussed. Topics include block-matrix multiplication and its role in high-performance computing, "
    "identification of fundamental low-dimensional structure or parameters in high-dimensional problems, and model "
    "reduction through Principal Component Analysis, data fitting and classification through multi-objective and "
    "constrained least squares, introduction to data fitting and classification through nonlinear least squares, "
    "bias-variance tradeoff in Lasso (L1) and Ridge (L2) regression in data fitting problems, and ill "
    "conditioning.</em></p>"
    "<p>FGCU lists no prerequisite. It is a linear algebra course pointed at data: the matrix and least-squares "
    "methods inside machine learning, rather than a course in using machine learning libraries. The undergraduate "
    "course closest to it on this site is " + site('MAS4115', 'Linear Algebra for Data Science') + " (UF).</p>",
    [
        "Translate common data science problems as data fitting problems (FGCU).",
        "Formulate data fitting problems as least squares problems (FGCU).",
        "Edit and write code using modern scientific computing software to solve least squares problems using data, "
        "and interpret the results (FGCU).",
    ],
    [
        "Commonly: compute and interpret a singular value decomposition and use it for principal component analysis.",
        "Commonly: explain how ill conditioning affects a computed solution and how regularisation helps.",
        "Commonly: compare ridge and lasso fits on real data and choose the regularisation by validation.",
    ],
    [
        "Block-matrix multiplication and its role in high-performance computing.",
        "Low-dimensional structure in high-dimensional problems; model reduction by principal component analysis.",
        "Data fitting and classification by multi-objective and constrained least squares.",
        "Introduction to nonlinear least squares.",
        "Bias-variance trade-off in lasso (L1) and ridge (L2) regression.",
        "Ill conditioning.",
    ],
    [
        "Commonly: QR factorisation and the singular value decomposition as computing tools.",
        "Commonly: gradient descent and the Gauss-Newton and Levenberg-Marquardt methods for nonlinear least squares.",
        "Commonly: cross-validation and train/test splits.",
    ],
    None,
    [
        "Data scientists (SOC 15-2051) and operations research analysts (15-2031).",
        "Statisticians (15-2041) and machine learning engineers within software development (15-1252).",
        "Engineers and scientists who fit models to data in research and industry.",
    ],
    [
        a(FGCU_MAS, "FGCU catalogue: MAS courses (PDF)") + " (the MAS 5117 entry and FGCU's other graduate algebra "
        "courses).",
        a(VMLS, "Boyd and Vandenberghe, Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares") +
        " (a free textbook covering multi-objective, constrained and nonlinear least squares, as in FGCU's "
        "description).",
        a(MIT065, "MIT OpenCourseWare 18.065 Matrix Methods in Data Analysis, Signal Processing, and Machine "
        "Learning") + " (Strang's course, built on his <em>Linear Algebra and Learning from Data</em>, one of FGCU's "
        "texts; a similar course, not an equivalent for transfer).",
        "Related courses on this site: " + site('MAS3105', 'Linear Algebra') + ", " +
        site('MAS4115', 'Linear Algebra for Data Science') + ", " + site('MAS5145', 'Linear Algebra') + ".",
    ],
    "<h3>Offering Notes</h3>" + table([('Florida Gulf Coast University', 'Math for Machine Learning', '3',
                                        '45 (derived)')]) +
    "<h3>Textbooks FGCU lists</h3><ul><li>C. C. Aggarwal, <em>Linear Algebra and Optimization for Machine "
    "Learning</em>.</li><li>G. Strang, <em>Linear Algebra and Learning from Data</em>.</li></ul>"
    "<h3>Level</h3><p>A 5000-level course is a graduate course that advanced undergraduates can often take with "
    "permission. Ask FGCU's Department of Mathematics whether it counts toward your degree.</p>",
    "<p>AI tools sit on both sides of this course. They write least-squares and PCA code quickly, and the course's "
    "third outcome asks students to edit and write such code. But the course is about why the methods work and when "
    "they fail: a generated script will happily solve an ill-conditioned system and report a confident answer, which "
    "is exactly the failure the course teaches you to detect. Check every generated fit against the condition number, "
    "the residuals and a held-out test set, and follow the instructor's rules on what assistance is allowed.</p>",
)

if __name__ == '__main__':
    for cid, g in G.items():
        order = ['title', 'html_content', 'credits', 'contact_hours', 'prerequisites', 'version', 'offering_notes']
        out = {k: g[k] for k in order}
        p = os.path.join('drafts', '%s_guide.json' % cid)
        with io.open(p, 'w', encoding='utf-8') as fh:
            json.dump(out, fh, ensure_ascii=False, indent=2)
        print(cid, 'html', len(out['html_content']), 'prereq', len(out['prerequisites'] or ''))
