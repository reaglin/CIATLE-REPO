# -*- coding: utf-8 -*-
"""Batch 280: ten requested guides (scheduled request check, 2026-12-07). Run from Tools/.

Rule: Tools/CLAUDE.md, "EVERY REQUESTED COURSE GETS A GUIDE" (Ron, 2026-11-24). Shell numbers (co-op, independent
study, study abroad, special topics) get a guide to how the number works; one-carrier courses get the
limited-information box. Pattern and shared paragraphs from scratchpad/b256_shell.py.

Sources (each fetched and read 2026-12-07):
  SCNS flat file (scratchpad/crslist.txt): carriers, titles, credits, statewide titles, active/deleted.
  Statewide inventory (docs/All_StatewideInventory.xlsx via scratchpad/b271_inv.py): descriptions, outcomes,
    prerequisites for CC ENC1133 and ENC2905, CF ENC2905, FIU/UCF ENC4950, the ENC4930 carriers, UCF ENC6945
    (with the syllabus excerpt UCF filed), TSC ESC2930.
  UCF Kuali 2026-2027 undergraduate (ENC4950, ENC4379) and graduate (ENC6945) catalogues (scratchpad/b280/kuali.py).
  UNF 2026-2027 catalogue cache (scratchpad/unf_courses_2026-2027.json): ENC4930, MAS6933.
  FIU Coursedog cache (scratchpad/fiu_courses.json): ENC4930 (repeatable).
  UWF prefix PDFs enc.pdf and mas.pdf: ENC 2905, MAS 3905 Directed Study, 1-12 sh, repeatable indefinitely.
  Outside links, each fetched with scratchpad/b280/links.py: UCF Experiential Learning, UCF Financial Aid Study
    Abroad, UCF Writing and Rhetoric, UNF Mathematics and Statistics, Chipola, Tallahassee State, UWF English,
    NASA climate, NOAA climate, MIT OCW 18.702 and 18.705, AMS, s. 1009.286 F.S.
"""
import io
import json
import os

SITE = 'https://floridacourserepo.com/courses/'
EXCESS = 'https://www.flsenate.gov/Laws/Statutes/2025/1009.286'
UCF_EL = 'https://career.ucf.edu/el-overview/'
UCF_FA_SA = 'https://www.ucf.edu/financial-aid/apply/study-abroad/'
UCF_WR = 'https://cah.ucf.edu/writingrhetoric/'
UNF_MATH = 'https://www.unf.edu/coas/math-stat/'
UWF_ENG = 'https://uwf.edu/cassh/departments/english/'
UWF_ENC_PDF = 'https://catalog.uwf.edu/courseinformation/courses/enc/enc.pdf'
UWF_MAS_PDF = 'https://catalog.uwf.edu/courseinformation/courses/mas/mas.pdf'
CHIPOLA = 'https://www.chipola.edu/'
TSC = 'https://www.tsc.fl.edu/'
NASA = 'https://science.nasa.gov/climate-change/'
NOAA = 'https://www.noaa.gov/climate'
MIT702 = 'https://ocw.mit.edu/courses/18-702-algebra-ii-spring-2011/'
MIT705 = 'https://ocw.mit.edu/courses/18-705-commutative-algebra-fall-2008/'
AMS = 'https://www.ams.org/home/page'


def ul(items, group=True):
    if group:
        return '<ul class="list-group list-group-flush">' + ''.join(
            '<li class="list-group-item">%s</li>' % i for i in items) + '</ul>'
    return '<ul>' + ''.join('<li>%s</li>' % i for i in items) + '</ul>'


def a(url, text):
    return '<a href="%s">%s</a>' % (url, text)


def site(cid, title):
    return a(SITE + cid, '%s %s' % (cid, title))


def box(kind, text):
    return '<div class="alert alert-warning"><strong>%s.</strong> %s</div>' % (kind, text)


def table(rows):
    h = ('<table class="table table-sm"><thead><tr><th>Institution</th><th>Title</th><th>Credits</th>'
         '<th>Contact hours</th></tr></thead><tbody>')
    return h + ''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in rows) + '</tbody></table>'


def sections(desc, req_out, opt_out, req_top, opt_top, how, careers, learn, special, ai=None):
    h = '<h2>Course Description</h2>' + desc
    h += '<h2>Learning Outcomes</h2><h3>Required Outcomes</h3>' + ul(req_out)
    if opt_out:
        h += '<h3>Optional Outcomes</h3>' + ul(opt_out)
    h += '<h2>Major Topics</h2><h3>Required Topics</h3>' + ul(req_top)
    if opt_top:
        h += '<h3>Optional Topics</h3>' + ul(opt_top)
    if how:
        h += '<h2>How This Course Works</h2>' + how
    if careers:
        h += '<h2>Career Pathways</h2>' + ul(careers, False)
    h += '<h2>Where to Learn More</h2>' + ul(learn, False)
    h += '<h2>Special Information</h2>' + special
    if ai:
        h += '<h2>AI Integration (Optional)</h2>' + ai
    return h


def offering(inst, name, title, credits, hours, note):
    return {'institution': inst, 'institution_name': name, 'title': title, 'credits': credits,
            'contact_hours': hours, 'note': note}


UCF_VAR_NOTE = (
    "<p>UCF records the number in the statewide course inventory with a <strong>variable</strong> credit value "
    "(<em>VAR</em>), and UCF's current online catalogue does not list it: it is one of the reserved numbers UCF "
    "keeps in each prefix for work that is arranged student by student. The credit for a registration is set when "
    "it is arranged. <strong>Ask what your registration is worth before you register.</strong></p>")

TRANSFER_SHELL = (
    "<h3>Transfer</h3><p>A shell number transfers poorly. Statewide course numbering matches courses by content, "
    "and a number whose content changes from student to student has no fixed content to match, so a receiving "
    "institution usually counts it as elective credit or evaluates it from the paperwork. <strong>Keep the "
    "syllabus, the agreement or learning contract, and a description of the work you did</strong>; they are what "
    "an evaluator reads.</p>")

EXCESS_UNI = (
    "<h3>Florida excess hours</h3><p>At a state university, Florida charges an <strong>excess hour "
    "surcharge</strong> on credit hours beyond a set percentage of what the bachelor's degree requires (120% for "
    "students who entered from summer 2019 on), under " + a(EXCESS, "section 1009.286, Florida Statutes") + ". "
    "Variable-credit and elective registrations count toward that total unless they fall in one of the statute's "
    "exclusions, so register for the credit your degree can use rather than the most the number allows.</p>")

VAR_AID = (
    "<h3>Variable credit, full-time status and aid</h3><p>The credit you register for is what counts toward "
    "full-time enrolment, Bright Futures and federal aid, and veterans' and visa enrolment rules. A 1-credit "
    "registration in a variable number may leave a student below full time even when the work takes many hours a "
    "week; check the total before the add/drop deadline.</p>")

G = {}

# ================================================================ ENC6945 (UCF, graduate)
G['ENC6945'] = {
    'title': 'Community Literacy Practicum',
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': "UCF: graduate standing in English, or consent of the instructor (C.I.).",
    'version': '1.0',
    'offering_notes': {
        'summary': 'One Florida public institution carries ENC6945: the University of Central Florida, a 3-credit '
                   'graduate course in the Department of Writing and Rhetoric, offered occasionally.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "UCF's catalogue gives 3 credits and 0 lab/studio/fieldwork hours. 45 is Florida's "
                      "15-hours-per-credit convention for the class meetings; the syllabus UCF filed with the "
                      "statewide inventory adds about five hours a week of off-campus service.",
        'offerings': [offering('UCF', 'University of Central Florida', 'Community Literacy Practicum', 3, None,
                               'Graduate. Department of Writing and Rhetoric, College of Arts and Humanities. '
                               'Offered: Occasional. Statewide title: Internships/Practicums/Clinical Practice.')],
    },
}
G['ENC6945']['html_content'] = sections(
    box("Limited information", "Only the <em>University of Central Florida</em> offers ENC6945 in Florida's public "
        "colleges and universities, and its catalogue publishes a one-sentence description. This guide sets out what "
        "the record shows, including a syllabus excerpt UCF filed with the statewide course inventory (its date is "
        "not given), and what a course of this kind commonly covers. Check the current syllabus before relying on "
        "it.")
    + "<p><strong>ENC6945 Community Literacy Practicum</strong> is a 3-credit graduate course in UCF's "
    "<strong>Department of Writing and Rhetoric</strong> (College of Arts and Humanities). UCF's 2026-2027 graduate "
    "catalogue describes it in one sentence: <em>Designed to deepen theoretical understanding of literacy through "
    "participation in a community literacy project.</em> It is offered <strong>occasionally</strong>, not every "
    "year. The statewide title is <strong>Internships/Practicums/Clinical Practice</strong>.</p>"
    "<p>The syllabus excerpt in the statewide inventory says participants <em>spend approximately five hours per "
    "week in an off-campus service learning experience working with local non-profit agencies involved in "
    "community literacy</em>, and alongside it <em>study ethnographic research, theories of literacy, and the "
    "politics of community service.</em> Students keep a journal of experiences and reflections, meet weekly to "
    "discuss readings and connect theory to practice, and write a 10 to 12 page article narrating and reflecting on "
    "the experience. The readings it lists include Shirley Brice Heath's <em>Ways with Words</em>, Ira Shor's "
    "<em>Empowering Education</em>, Hull and Rose on remediation, and Tharp and Gallimore's <em>Rousing Minds to "
    "Life</em>.</p>",
    [
        "Participate, under the instructor's approval, in a community literacy project with a local non-profit "
        "agency (about five hours a week in the filed syllabus).",
        "Explain major theories of literacy and apply them to what is observed in the project.",
        "Keep a reflective journal of the experience.",
        "Write an article-length piece (10 to 12 pages in the filed syllabus) that narrates and analyses the "
        "experience in the light of the readings.",
    ],
    [
        "Commonly covered: use ethnographic methods (observation, field notes) ethically in a community setting.",
        "Commonly covered: analyse the politics and ethics of service learning and university-community "
        "partnerships.",
        "Commonly covered: design or adapt literacy activities for adult learners, families or young people.",
    ],
    [
        "Theories of literacy as social practice.",
        "Ethnographic research in literacy.",
        "The politics of community service.",
        "Reflection that links theory to practice.",
    ],
    [
        "Commonly covered: adult literacy and family literacy programmes.",
        "Commonly covered: literacy, language and identity in multilingual communities.",
        "Commonly covered: critical pedagogy and remediation.",
    ],
    "<p><strong>Who can take it.</strong> Graduate students in English, or others with the instructor's consent. "
    "Because it is offered occasionally, ask the department when it will run next.</p>"
    "<p><strong>The placement.</strong> The project must have the instructor's approval. Agencies that work with "
    "children or vulnerable adults may require Florida background screening before you start, which takes time; ask "
    "the agency in the first week.</p>"
    "<p><strong>Graded work</strong> (in the filed syllabus): the service hours, the journal, participation in the "
    "weekly meetings, and the final article.</p>",
    [
        "Adult basic and secondary education and literacy teachers (SOC 25-3011), and programme staff of literacy "
        "non-profits and library literacy programmes.",
        "Postsecondary teachers of English (SOC 25-1123), especially in writing programmes with community-engaged "
        "teaching.",
        "Grant writers and programme coordinators in non-profits, where community literacy experience is directly "
        "relevant.",
    ],
    [
        a(UCF_WR, "UCF Department of Writing and Rhetoric") + " (the department that offers ENC6945 and its "
        "graduate programmes).",
        a(UCF_EL, "UCF Experiential Learning") + " (UCF's service-learning and other experiential options).",
        "Related courses on this site: " + site('ENC1101', 'English Composition I') + ", " +
        site('ENC1102', 'English Composition II') + ".",
    ],
    "<h3>Offering Notes</h3>" + table([('University of Central Florida', 'Community Literacy Practicum', '3',
                                        '45 (derived) + about 5 hours a week of service')]) +
    "<p>UCF's catalogue records 0 lab, studio or fieldwork hours; the service hours are part of the course's work, "
    "not scheduled class time.</p>",
)

# ================================================================ ENC4950 (FIU, UCF)
G['ENC4950'] = {
    'title': 'Capstone: Writing and Rhetoric',
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        "FIU: ENC 1101 and ENC 1102 or equivalents, or ENC 2304. UCF (Professional Identities and Portfolios, "
        "2026-2027 catalogue): a minimum grade of C in ENC 1102. UCF's required capstone for Writing and Rhetoric "
        "majors is a different number, ENC 4379, taken in the final fall or spring."),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Two Florida public universities carry ENC4950 under different titles: FIU (Capstone: Writing '
                   'and Rhetoric, 3 credits) and UCF (Professional Identities and Portfolios, 1 to 3 credits from '
                   'the 2026-2027 catalogue). Both centre on a professional writing portfolio.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "Neither institution publishes contact hours; UCF records 0 lab/studio hours. 45 is Florida's "
                      "15-hours-per-credit convention for 3 credits.",
        'offerings': [
            offering('FIU', 'Florida International University', 'Capstone: Writing and Rhetoric', 3, None,
                     'Statewide record effective 1 January 2024.'),
            offering('UCF', 'University of Central Florida', 'Professional Identities and Portfolios', None, None,
                     '1 to 3 credits, offered occasionally, from the 2026-2027 catalogue (activated 1 August 2026). '
                     'Earlier a 0-credit, S/U Writing ePortfolio course for graduating majors, minors and '
                     'certificate students.')],
    },
}
G['ENC4950']['html_content'] = sections(
    box("Limited information", "Two universities carry ENC4950, each publishing a short description: "
        "<em>Florida International University</em> as <em>Capstone: Writing and Rhetoric</em> and the "
        "<em>University of Central Florida</em> as <em>Professional Identities and Portfolios</em>. Both are built "
        "around a portfolio of the student's writing, but they are not the same course. This guide sets out what "
        "each records; check the institution's syllabus before relying on it.")
    + "<p><strong>At FIU</strong>, ENC4950 is a 3-credit capstone: <em>This capstone course provides an opportunity "
    "for students to synthesize knowledge from previous courses, reflect on career goals, and develop a portfolio of "
    "their writing for professional audiences.</em> The outcomes FIU filed with the statewide inventory are to "
    "reflect critically on one's education, identifying strengths and areas for growth; to research and report on "
    "the job or graduate school requirements in an area of interest; to evaluate one's own writing through a "
    "rhetorical analysis; to write in a variety of genres for different audiences; and to develop a portfolio that "
    "presents one's education favourably, <em>makes an argument for your hiring</em> and shows a professional ethos "
    "as a writer.</p>"
    "<p><strong>At UCF</strong>, the 2026-2027 catalogue (Department of Writing and Rhetoric) lists ENC4950 as "
    "<em>Professional Identities and Portfolios</em>, 1 to 3 credits, offered occasionally: <em>Development and "
    "refinement of a professional portfolio demonstrating students' skills, achievements, and career "
    "readiness.</em> Until that change the number was a 0-credit, pass/fail <em>Writing ePortfolio</em> course in "
    "which graduating Writing and Rhetoric majors, minors and certificate students revised the ePortfolio begun "
    "earlier for faculty approval. UCF's <strong>required</strong> capstone for the major is "
    "<strong>ENC4379</strong> Writing and Rhetoric Capstone (3 credits, senior standing, final fall or spring), a "
    "different number.</p>",
    [
        "Assemble and revise a portfolio of one's best writing, selected and framed for a professional audience.",
        "Reflect critically on one's development as a writer and identify strengths and areas for growth.",
        "Analyse one's own writing rhetorically: audience, purpose, genre and choices made.",
        "Present a professional identity as a writer (for example a statement of purpose, resume or professional "
        "biography).",
    ],
    [
        "FIU: research and report on the requirements of jobs or graduate programmes in an area of interest.",
        "FIU: write in several genres, adapting tone, style and content to different audiences.",
        "Commonly covered: build the portfolio as a website and design it for readers who skim.",
    ],
    [
        "Selecting, revising and framing portfolio pieces.",
        "Reflective and rhetorical self-analysis.",
        "Professional identity and career readiness for writers.",
    ],
    [
        "Job and graduate-school research (FIU's outcomes).",
        "Digital portfolio platforms and design.",
        "Writing careers: technical and professional writing, editing, content and communications.",
    ],
    None,
    [
        "Technical writers (SOC 27-3042), writers and authors (27-3043), and editors (27-3041): a portfolio is the "
        "evidence these employers ask for.",
        "Public relations specialists (SOC 27-3031) and other communications roles in Florida's government, "
        "health-care, tourism and technology employers.",
        "Graduate study in rhetoric and composition or professional writing.",
    ],
    [
        a(UCF_WR, "UCF Department of Writing and Rhetoric") + " (the major, minor and certificate the UCF course "
        "serves).",
        "Related courses on this site: " + site('ENC2210', 'Technical Writing') + ", " +
        site('ENC3213', 'Writing for Managers') + ", " + site('ENC1102', 'English Composition II') + ".",
    ],
    "<h3>Offering Notes</h3>" + table([
        ('Florida International University', 'Capstone: Writing and Rhetoric', '3', '45 (derived)'),
        ('University of Central Florida', 'Professional Identities and Portfolios', '1 to 3 (variable)',
         'not published')]) +
    "<p>⚠ <strong>The two are not interchangeable.</strong> FIU's is a capstone for students finishing a writing "
    "programme; UCF's is a portfolio course, and UCF's capstone is ENC4379. A student moving between the two "
    "universities should have the course evaluated from its syllabus, not matched by number.</p>",
)

# ================================================================ ENC3949 (UCF co-op)
G['ENC3949'] = {
    'title': 'Cooperative Education (English)',
    'credits': 1,
    'contact_hours': 15,
    'prerequisites': (
        "UCF records ENC3949 at variable credit; it is a co-op registration number, not a course with its own "
        "prerequisites. A co-op position is arranged through UCF's Experiential Learning office and approved for "
        "the student's academic unit before the term; ask the Department of English or Writing and Rhetoric whether "
        "co-op credit under this number counts toward your degree."),
    'version': '1.0',
    'offering_notes': {
        'summary': 'One Florida public institution carries ENC3949: the University of Central Florida, at variable '
                   'credit. (UWF once carried it at 1 to 2 credits; that entry is deleted.)',
        'hours_source': 'derived',
        'derived_contact_hours': 15,
        'derivation': "UCF records VAR and publishes no workplace hours. The guide uses 1 credit, the smallest "
                      "credit-bearing registration, and 15 hours by Florida's 15-hours-per-credit convention; UCF "
                      "also allows zero-credit co-op registrations, and the workplace hours are far higher.",
        'offerings': [offering('UCF', 'University of Central Florida', 'Cooperative Education', None, None,
                               "Variable credit (VAR); not in UCF's current online catalogue. Co-op at UCF is paid, "
                               "runs over several semesters, and may be registered for credit or zero credit. "
                               "Statewide title: Internships/Practicums/Clinical Practice.")],
    },
}
G['ENC3949']['html_content'] = sections(
    box("Variable-content course", "ENC3949 is a cooperative education (co-op) number: the student works in a "
        "paid position related to English or writing and the work is recorded under this number. What you do is "
        "set by the employer and the agreement made for the placement, so each student's course is different. "
        "This guide explains how co-op works at UCF; it is not a syllabus.")
    + "<p><strong>ENC3949 Cooperative Education</strong> is carried in Florida's public colleges and universities "
    "only by the <strong>University of Central Florida</strong>, in the English composition prefix at the junior "
    "(3000) level. The statewide title is <strong>Internships/Practicums/Clinical Practice</strong>. The University "
    "of West Florida carried it until its entry was deleted.</p>"
    + UCF_VAR_NOTE +
    "<p>UCF's Experiential Learning office describes co-op as <em>an academic program that allows students to apply "
    "classroom theory in a real-world setting</em>. <em>Co-op experiences take place over multiple semesters and are "
    "always paid</em>, and students <em>can register multiple semesters of experience in a co-op program, either "
    "for credit, or zero credit.</em> In English the work is typically writing, editing or communications for an "
    "employer.</p>",
    [
        "Carry out the writing, editing or communications work agreed for the co-op position, under a workplace "
        "supervisor.",
        "Connect what was learned in coursework to the work, through the reflection or reports the registration "
        "requires.",
        "Behave professionally: deadlines, communication with a supervisor, and confidentiality of the employer's "
        "information.",
    ],
    [
        "Depending on the position: write and edit documents for a real audience (web content, reports, "
        "manuals, publications).",
        "Depending on the position: work with an editorial or documentation process (style guides, review, "
        "version control).",
        "Assess one's own strengths and interests and set career next steps.",
    ],
    [
        "The agreed work at the placement and the supervisor's evaluation of it.",
        "Reflection that links coursework to the workplace.",
    ],
    [
        "Professional and technical writing in the workplace.",
        "Building a portfolio from co-op work (with the employer's permission).",
    ],
    "<p><strong>Finding a position.</strong> Start with UCF's Experiential Learning office (appointments through "
    "Handshake or myKnightSTAR); positions are posted in Handshake.</p>"
    "<p><strong>Credit.</strong> Co-op runs over several semesters, and each semester may be registered for credit "
    "or for zero credit. A zero-credit registration keeps the experience on the record without adding credit; it "
    "does not count toward full-time enrolment.</p>"
    "<p><strong>Grading.</strong> Set for the registration: usually the supervisor's evaluation and the student's "
    "reports or reflections.</p>",
    [
        "Technical writers (SOC 27-3042), editors (27-3041), and writers and authors (27-3043).",
        "Public relations and communications specialists (SOC 27-3031).",
        "A co-op is often how employers recruit: Central Florida's simulation, defence, health-care and tourism "
        "employers hire writers and communicators.",
    ],
    [
        a(UCF_EL, "UCF Experiential Learning") + " (co-op at UCF: paid, several semesters, credit or zero credit, "
        "and how to make an appointment).",
        a(UCF_WR, "UCF Department of Writing and Rhetoric") + " (degrees where workplace writing experience fits).",
        "Related courses on this site: " + site('ENC2210', 'Technical Writing') + ", " +
        site('ENC3213', 'Writing for Managers') + ".",
    ],
    "<h3>Offering Notes</h3>" + table([('University of Central Florida', 'Cooperative Education', 'variable (VAR)',
                                        'not published')]) +
    "<p>The page's figures of 1 credit and 15 hours stand for the smallest credit-bearing registration, not the "
    "workplace hours.</p>"
    + VAR_AID + EXCESS_UNI +
    "<p>The statute excludes credit hours earned through internship programmes from the count; ask UCF's registrar "
    "whether a co-op registration is treated the same way.</p>" + TRANSFER_SHELL,
)

# ================================================================ ESC2930 (TSC)
G['ESC2930'] = {
    'title': 'Special Topics: Climate Change',
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': None,
    'version': '1.0',
    'offering_notes': {
        'summary': 'One Florida public institution carries ESC2930: Tallahassee State College, at 3 credits, as a '
                   'climate change course under its special topics number.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "Tallahassee State publishes 3 credits and no contact hours; no lab suffix. 45 is Florida's "
                      "15-hours-per-credit convention.",
        'offerings': [offering('TSC', 'Tallahassee State College', 'Special Topics: Climate Change', 3, None,
                               'Statewide record effective 1 August 2014. Statewide title: Special '
                               'Topics/Seminars.')],
    },
}
G['ESC2930']['html_content'] = sections(
    box("Limited information", "Only <em>Tallahassee State College</em> offers ESC2930 in Florida's public colleges "
        "and universities. The number is a special topics number, which Tallahassee State uses for one course, on "
        "climate change; its description and outcomes are set out below. Check the college's syllabus before "
        "relying on this guide.")
    + "<p><strong>ESC2930 Special Topics: Climate Change</strong> is a 3-credit earth science course at "
    "<strong>Tallahassee State College</strong>. Its description in the statewide course inventory: <em>This course "
    "explores the science of climate change. Students will learn how the climate system works; what factors cause "
    "climate to change across different time scales and how those factors interact; how climate has changed in the "
    "past; how scientists use models, observations and theory to make predictions about future climate; and the "
    "possible consequences of climate change for our planet.</em> It covers evidence for changes in ocean "
    "temperature, sea level and acidity, how today's change differs from past climate cycles, how satellites and "
    "other technologies reveal its global signals, and <em>the connection between human activity and the current "
    "warming trend</em> with its social, economic and environmental consequences.</p>"
    "<p>The record lists no prerequisite and no laboratory. The statewide title is <strong>Special "
    "Topics/Seminars</strong>, so the number itself does not say what the course is; Tallahassee State's title "
    "does.</p>",
    [
        "Demonstrate a solid understanding of the climate system.",
        "Evaluate the various factors that shape climate.",
        "Describe how past climates contribute to our current understanding of climate change.",
        "Explain the consequences, risks and uncertainties of climate change.",
    ],
    [
        "Commonly covered: interpret a climate dataset or graph (temperature record, sea-level record, carbon "
        "dioxide record).",
        "Commonly covered: describe how climate change affects Florida in particular (sea-level rise, coastal "
        "flooding, heat, hurricanes).",
    ],
    [
        "The climate system: energy balance, atmosphere, oceans, ice and the carbon cycle.",
        "Factors that change climate across time scales and how they interact.",
        "Past climates and how they are reconstructed.",
        "Climate models, observations and theory; predicting future climate.",
        "Ocean temperature, sea level and ocean acidity.",
        "Satellite and other observations of a changing climate.",
        "Human activity and the current warming; social, economic and environmental consequences.",
    ],
    [
        "Commonly covered: mitigation and adaptation choices.",
        "Commonly covered: Florida's coasts, sea-level rise and planning.",
    ],
    None,
    [
        "An introductory science course: a foundation for further study toward environmental scientists and "
        "specialists (SOC 19-2041), atmospheric scientists including meteorologists (19-2021), and hydrologists "
        "(19-2043), which need a bachelor's degree.",
        "Florida employers in the field include state agencies (the Department of Environmental Protection, water "
        "management districts), local governments planning for sea-level rise, and environmental consulting firms; "
        "Tallahassee, the state capital, is home to many of the agencies.",
    ],
    [
        a(TSC, "Tallahassee State College") + " (the college's site, where its catalogue and class schedule are "
        "published).",
        a(NASA, "NASA Science: Climate Change") + " (free, current evidence and explanations from NASA).",
        a(NOAA, "NOAA: Climate") + " (the National Oceanic and Atmospheric Administration's climate pages).",
        "The same subject in Florida under other numbers, on this site: " + site('ESC1000C', 'Earth Science') + ", "
        + site('ESC2000', 'Introduction to Earth Science') + ", " +
        site('EVR2001', 'Introduction to Environmental Science') + ".",
    ],
    "<h3>Offering Notes</h3>" + table([('Tallahassee State College', 'Special Topics: Climate Change', '3',
                                        '45 (derived)')]) +
    "<h3>General education and transfer</h3><p>ESC2930 is not one of Florida's statewide general education core "
    "courses, and a special topics number carries no guaranteed equivalent elsewhere. Ask Tallahassee State whether "
    "it counts as a natural science elective in your A.A., and keep the syllabus: a receiving university will "
    "evaluate it from that.</p>",
)

# ================================================================ ENC4930 (FAU, FGCU, FIU, UF, UNF)
G['ENC4930'] = {
    'title': 'Advanced Topics in Composition',
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        "Set by each university and section: UNF, senior standing or permission of the instructor; UF, 60 completed "
        "credit hours; FAU, FGCU and FIU publish none for the number in the statewide record. Read the section's "
        "title and syllabus before registering."),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Five Florida public universities carry ENC4930, all at 3 credits: FAU, FGCU, FIU, UF and UNF. '
                   'It is a topics number; the subject changes from section to section.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "All five record 3 credits; FIU records 0 contact hours as a field value, and none publishes "
                      "weekly hours. 45 is Florida's 15-hours-per-credit convention.",
        'offerings': [
            offering('FAU', 'Florida Atlantic University', 'Special Topics: Composition', 3, None,
                     'Topics in the teaching of writing and composition pedagogy.'),
            offering('FGCU', 'Florida Gulf Coast University', 'Selected Topics in Writing', 3, None,
                     'Advanced writing skills in a variety of modes.'),
            offering('FIU', 'Florida International University', 'Special Topics in Composition', 3, None,
                     'Nonfiction writing in a variety of genres. May be repeated.'),
            offering('UF', 'University of Florida', 'Special Topics in Rhetoric and Writing', 3, None,
                     '60 credit hours completed. Writing in specific genres, sections tailored to the faculty.'),
            offering('UNF', 'University of North Florida', 'Advanced Topics in Composition', 3, None,
                     'Senior standing or permission of instructor. Repeatable to 12 credits under different '
                     'topics.')],
    },
}
G['ENC4930']['html_content'] = sections(
    box("Variable-content course", "ENC4930 is a topics number: five universities use it for advanced writing "
        "courses whose subject changes from section to section, and they do not use it for the same thing. This "
        "guide sets out what each university says the number is for; the section's syllabus is the authority on "
        "what a given section teaches.")
    + "<p><strong>ENC4930</strong> is a senior-level (4000) topics number in English composition, carried by five "
    "Florida public universities, all at <strong>3 credits</strong>. The statewide title is <strong>Special "
    "Topics/Seminars</strong>. What each says it is for:</p>"
    "<ul><li><strong>University of North Florida</strong>, <em>Advanced Topics in Composition</em>: <em>Topics of "
    "importance in theory and/or practice in composition.</em> Repeatable for up to 12 credits under different "
    "topics; senior standing or the instructor's permission.</li>"
    "<li><strong>Florida International University</strong>, <em>Special Topics in Composition</em>: <em>Allows "
    "students to refine nonfiction writing skills in a variety of genres. May be repeated.</em></li>"
    "<li><strong>Florida Gulf Coast University</strong>, <em>Selected Topics in Writing</em>: <em>Selected topics in "
    "writing with an emphasis on advanced writing skills in a variety of modes.</em></li>"
    "<li><strong>University of Florida</strong>, <em>Special Topics in Rhetoric and Writing</em>: designed to "
    "advance students' ability to write in specific genres and to understand special topics in the field, with "
    "<em>specific sections … tailored to the expertise of the faculty members teaching the course</em>; 60 "
    "completed credit hours required.</li>"
    "<li><strong>Florida Atlantic University</strong>, <em>Special Topics: Composition</em>: <em>Topics concerning "
    "the teaching of writing and composition pedagogy. Introduces students to issues of composition as a "
    "discipline.</em></li></ul>"
    "<p>So the number covers two kinds of course: <strong>advanced writing</strong> in particular genres or modes "
    "(FIU, FGCU, UF) and <strong>composition as a field</strong>, its theory and teaching (UNF, FAU). Read the "
    "section's title in the schedule.</p>",
    [
        "Meet the outcomes in the syllabus of the section taken.",
        "Write with facility in the genre or mode the section focuses on, through drafting, feedback and "
        "revision.",
        "Analyse examples of writing in that genre or of research on the section's topic and critique them "
        "with reasons.",
    ],
    [
        "UF's filed outcomes: analyse influential research, theories or philosophies related to the topic, and "
        "explain the linguistic and rhetorical components of the topic.",
        "FAU and UNF sections: explain theories of composition and how writing is taught, and apply them to a "
        "teaching or tutoring situation.",
        "FIU and FGCU sections: produce a substantial piece of advanced nonfiction (for example creative "
        "nonfiction, essay, or writing for public audiences).",
    ],
    [
        "The section's topic, as set in its syllabus.",
        "Advanced drafting, workshop feedback and revision.",
        "Genre and rhetorical analysis.",
    ],
    [
        "Composition theory and pedagogy (FAU, UNF).",
        "Creative nonfiction, the essay, public and digital writing (FIU, FGCU, UF, as offered).",
        "Rhetorical history and theory (UF's filed reading list includes a history of rhetoric from Aristotle "
        "on).",
    ],
    "<p><strong>Finding a section.</strong> Each term's sections appear under this number with their own titles. "
    "The title and syllabus, not the number, tell you what the course is.</p>"
    "<p><strong>Taking it more than once.</strong> UNF allows up to 12 credits under different topics and FIU says "
    "the course may be repeated; ask how a second registration is recorded at the others, because repeating a "
    "number can be read as repeating a course.</p>",
    [
        "Technical writers (SOC 27-3042), editors (27-3041), writers and authors (27-3043).",
        "Teaching: a composition-pedagogy section is useful for students heading to secondary English teaching "
        "(SOC 25-2031) or to graduate study and teaching assistantships in rhetoric and composition.",
    ],
    [
        a(UWF_ENG, "University of West Florida: Department of English") + " (an example of the "
        "English departments where advanced composition courses sit; UWF does not carry ENC4930).",
        "Related courses on this site: " + site('ENC1102', 'English Composition II') + ", " +
        site('ENC2210', 'Technical Writing') + ", " + site('ENC3213', 'Writing for Managers') + ".",
    ],
    "<h3>Offering Notes</h3>" + table([
        ('Florida Atlantic University', 'Special Topics: Composition', '3', '45 (derived)'),
        ('Florida Gulf Coast University', 'Selected Topics in Writing', '3', '45 (derived)'),
        ('Florida International University', 'Special Topics in Composition', '3', '45 (derived)'),
        ('University of Florida', 'Special Topics in Rhetoric and Writing', '3', '45 (derived)'),
        ('University of North Florida', 'Advanced Topics in Composition', '3', '45 (derived)')]) +
    "<p>All five carry it at 3 credits. Keep the section title on your record: an advisor or another institution "
    "reading only the number cannot tell what you studied.</p>" + EXCESS_UNI + TRANSFER_SHELL,
)

# ================================================================ ENC1133 (Chipola)
G['ENC1133'] = {
    'title': 'Library Research and Writing',
    'credits': 1,
    'contact_hours': 15,
    'prerequisites': "Chipola College: grades of C or higher in ENC 1101 and ENC 1102.",
    'version': '1.0',
    'offering_notes': {
        'summary': 'One Florida public institution carries ENC1133: Chipola College, at 1 credit. It fulfils 2,000 '
                   "words of the Gordon Rule writing requirement at Chipola. (Pasco-Hernando State's 'Writing a "
                   "Research Paper' entry is deleted; Florida National University, a private institution, also "
                   'carries the number.)',
        'hours_source': 'derived',
        'derived_contact_hours': 15,
        'derivation': "Chipola publishes 1 semester hour credit and no contact hours. 15 is Florida's "
                      "15-hours-per-credit convention.",
        'offerings': [offering('CC', 'Chipola College', 'Library Research and Writing', 1, None,
                               'Prerequisite: C or higher in ENC 1101 and 1102. Fulfils 2,000 words of the Gordon '
                               'Rule writing requirement. Statewide record effective 19 August 2024.')],
    },
}
G['ENC1133']['html_content'] = sections(
    box("Limited information", "Only <em>Chipola College</em> offers ENC1133 in Florida's public colleges and "
        "universities, and it publishes a short description listing four topics. This guide sets out what the "
        "record shows and what a one-credit research-writing course commonly covers. Check the college's syllabus "
        "before relying on it.")
    + "<p><strong>ENC1133 Library Research and Writing</strong> is a <strong>1-credit</strong> course at "
    "<strong>Chipola College</strong>, taken after the two composition courses. Chipola's description in the "
    "statewide inventory lists its content as <em>1. Conducting library research. 2. Documenting information. 3. "
    "Outlining the research paper. 4. Writing and formatting research reports</em>, and its requirements as "
    "conducting library research on a selected topic, developing the research paper, documenting the information, "
    "and editing and revising the paper. <em>ENC 1133 fulfills 2,000 words of the Gordon Rule writing "
    "requirement.</em></p>"
    "<p>The number has been used by other colleges for the same subject: Pasco-Hernando State College's <em>Writing "
    "a Research Paper</em> and Valencia's research writing laboratory are deleted entries, and Florida National "
    "University, a private institution, carries a 1-credit <em>Research Writing</em> course under it.</p>",
    [
        "Conduct library research on a selected topic, finding and evaluating sources.",
        "Document information from sources accurately in a standard citation style.",
        "Outline a research paper.",
        "Write, format, edit and revise a research paper or report.",
    ],
    [
        "Commonly covered: use the library catalogue and subscription databases, and judge sources for credibility.",
        "Commonly covered: integrate sources by quotation, paraphrase and summary without plagiarism.",
    ],
    [
        "Conducting library research.",
        "Documenting information.",
        "Outlining the research paper.",
        "Writing and formatting research reports.",
    ],
    [
        "Commonly covered: citation styles (MLA, APA) and citation tools.",
        "Commonly covered: academic integrity.",
    ],
    None,
    None,
    [
        a(CHIPOLA, "Chipola College") + " (the college's site, where its catalogue and class schedule are "
        "published).",
        "The same skills in Florida under other numbers, on this site: " +
        site('LIS2004', 'Research Strategies for College Students') + ", " + site('ENC1102', 'English Composition II')
        + ".",
    ],
    "<h3>Offering Notes</h3>" + table([('Chipola College', 'Library Research and Writing', '1', '15 (derived)')]) +
    "<h3>Gordon Rule</h3><p>Florida requires students earning an A.A. or a bachelor's degree to complete writing "
    "courses in which they write a set number of words (the Gordon Rule, State Board of Education Rule 6A-10.030). "
    "At Chipola, ENC1133 counts for 2,000 words of it. Another institution decides for itself whether a 1-credit "
    "course counts toward its own Gordon Rule requirement, so a transfer student should not assume it does.</p>",
)

# ================================================================ ENC2905 (CC, CF, UCF, UWF)
G['ENC2905'] = {
    'title': 'Independent Study (English)',
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        "Different at each institution. College of Central Florida: ENC 1101. Chipola College (Communications "
        "Through Tutoring): consent of the department. UCF and UWF: arranged with a supervising faculty member and "
        "the department before the term. Independent study is never chosen from the schedule alone; it needs an "
        "agreement first."),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Four Florida public institutions carry ENC2905 under different titles: Chipola College '
                   '(Communications Through Tutoring, 1 to 3 credits), the College of Central Florida (Directed '
                   'Independent Study II, 2 credits), UCF (Independent Study, variable) and UWF (Directed Study, 1 '
                   'to 12 credits).',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "The credit varies by institution and registration. The guide uses 3 credits and 45 hours "
                      "(Florida's 15-hours-per-credit convention) as a placeholder. Chipola publishes tutoring "
                      "hours: 24, 48 or 72 for 1, 2 or 3 credits.",
        'offerings': [
            offering('CC', 'Chipola College', 'Communications Through Tutoring', None, None,
                     '1 to 3 credits: 1 credit = 24 tutoring hours, 2 = 48, 3 = 72. Consent of the department.'),
            offering('CF', 'College of Central Florida', 'Directed Independent Study II', 2, None,
                     "Prerequisite ENC 1101. Work on CF's student publications or a specified aspect of English."),
            offering('UCF', 'University of Central Florida', 'Independent Study', None, None,
                     "Variable credit (VAR); not in UCF's current online catalogue."),
            offering('UWF', 'University of West Florida', 'Directed Study', None, None,
                     '1 to 12 semester hours; may be repeated indefinitely for credit.')],
    },
}
G['ENC2905']['html_content'] = sections(
    box("Variable-content course", "ENC2905 is an independent study number: a student does work no scheduled "
        "course offers, under a faculty member's direction. Four institutions carry it and use it for different "
        "things, from tutoring to student publications. This guide explains how the number works at each; it is "
        "not a syllabus.")
    + "<p><strong>ENC2905</strong> is a sophomore-level (2000) independent study number in English composition. The "
    "statewide title is <strong>Directed Reading/Directed Independent Study</strong>. Its four carriers:</p>"
    "<ul><li><strong>Chipola College</strong>, <em>Communications Through Tutoring</em>, 1 to 3 credits: students "
    "tutor English in an academic setting, with teacher-tutor seminars, conferences and formal instruction "
    "supplementing <em>the extensive tutoring experiences</em>. Credit depends on tutoring hours: <strong>1 credit "
    "for 24 hours, 2 for 48, 3 for 72</strong>. Consent of the department is required.</li>"
    "<li><strong>College of Central Florida</strong>, <em>Directed Independent Study II</em>, 2 credits (after ENC "
    "1101): for students who <em>wish to gain experience by participating in</em> CF's student literary and arts "
    "magazines, its student newspaper, another Communications Department publication, <em>or a specified aspect of "
    "the discipline of English</em>, under the direction of a faculty member. Goals are <em>adapted to each "
    "student's academic and professional interests</em>.</li>"
    "<li><strong>University of Central Florida</strong>, <em>Independent Study</em>, variable credit.</li>"
    "<li><strong>University of West Florida</strong>, <em>Directed Study</em>, 1 to 12 semester hours, <em>may be "
    "repeated indefinitely for credit</em>, in the Department of English.</li></ul>"
    + UCF_VAR_NOTE,
    [
        "Agree with a supervising faculty member (or, at Chipola, the department) a plan of work, its credit and "
        "how it will be graded.",
        "Carry out the work independently, meeting the supervisor at agreed intervals.",
        "Produce the agreed product and explain what was learned.",
    ],
    [
        "Chipola's filed outcomes: identify communication and questioning techniques for tutoring sessions; show "
        "knowledge of the subject at the level of coursework completed; practise ethical tutoring; know learning "
        "styles and the problem-solving strategies used in English classes; keep logs of tutoring sessions.",
        "College of Central Florida: write, edit and help publish a student magazine or newspaper.",
        "UCF and UWF: a reading or writing project in English agreed with a faculty member.",
    ],
    [
        "The work set in the agreement or, at Chipola, the tutoring assignment.",
        "Planning and managing independent work.",
        "Reflection on, or presentation of, the result.",
    ],
    [
        "Tutoring methods and ethics (Chipola).",
        "Editing and publishing (College of Central Florida).",
    ],
    "<p><strong>Arranging it.</strong> Approach a faculty member (or the department) before the term with a short "
    "written idea of what you want to do. Expect a form recording the plan, the credit and how it will be "
    "graded.</p>"
    "<p><strong>Grading.</strong> Set in the agreement: the final product and the work through the term (at Chipola, "
    "the tutoring hours completed and the seminars).</p>",
    [
        "Tutors (SOC 25-3041) and, later, teachers: tutoring experience is a common first step toward teaching.",
        "Editors (SOC 27-3041), writers and authors (27-3043), and reporters (27-3023): student publications are "
        "where many begin.",
    ],
    [
        a(UWF_ENC_PDF, "University of West Florida: ENC course listing (PDF)") + " (ENC 2905 Directed Study, 1 to 12 "
        "semester hours, and the other English numbers).",
        a(UWF_ENG, "University of West Florida: Department of English") + ".",
        a(CHIPOLA, "Chipola College") + ".",
        "Related courses on this site: " + site('ENC1101', 'English Composition I') + ", " +
        site('ENC1102', 'English Composition II') + ".",
    ],
    "<h3>Offering Notes</h3>" + table([
        ('Chipola College', 'Communications Through Tutoring', '1 to 3 (variable)', '24, 48 or 72 tutoring hours'),
        ('College of Central Florida', 'Directed Independent Study II', '2', 'not published'),
        ('University of Central Florida', 'Independent Study', 'variable (VAR)', 'not published'),
        ('University of West Florida', 'Directed Study', '1 to 12 (variable)', 'not published')]) +
    "<p>The page's figures of 3 credits and 45 hours are a placeholder for one typical registration.</p>"
    "<h3>Does it count toward the degree?</h3><p>Independent study credit counts only where the degree has room for "
    "it, usually as an elective, often with a limit on how many such hours count. Ask an advisor before "
    "registering.</p>" + VAR_AID + TRANSFER_SHELL,
)

# ================================================================ MAS3905 (UCF, UWF)
G['MAS3905'] = {
    'title': 'Directed Independent Study (Mathematics)',
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        "No published course prerequisite: the work is arranged with a supervising mathematics faculty member and "
        "approved by the department before the term. In practice the faculty member expects the coursework the "
        "topic builds on (for algebra, usually a proof course and linear algebra or abstract algebra)."),
    'version': '1.0',
    'offering_notes': {
        'summary': 'Two Florida public universities carry MAS3905: UCF (Directed Independent Study, variable '
                   'credit) and UWF (Directed Study, 1 to 12 credits, repeatable).',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "Both record variable credit. The guide uses 3 credits and 45 hours (Florida's "
                      "15-hours-per-credit convention) as a placeholder for one typical registration.",
        'offerings': [
            offering('UCF', 'University of Central Florida', 'Directed Independent Study', None, None,
                     "Variable credit (VAR); not in UCF's current online catalogue."),
            offering('UWF', 'University of West Florida', 'Directed Study', None, None,
                     '1 to 12 semester hours; may be repeated indefinitely for credit. Department of Mathematics '
                     'and Statistics.')],
    },
}
G['MAS3905']['html_content'] = sections(
    box("Variable-content course", "MAS3905 is a directed independent study number in algebra (the MAS prefix "
        "covers algebraic structures, linear algebra and number theory): a student studies a topic no scheduled "
        "course offers, under a mathematics faculty member's direction. The content is different for every "
        "student. This guide explains how the number works; it is not a syllabus.")
    + "<p><strong>MAS3905</strong> is carried by two Florida public universities: the <strong>University of Central "
    "Florida</strong> (<em>Directed Independent Study</em>, variable credit) and the <strong>University of West "
    "Florida</strong> (<em>Directed Study</em>, 1 to 12 semester hours, <em>may be repeated indefinitely for "
    "credit</em>, Department of Mathematics and Statistics). The statewide title is <strong>Directed "
    "Reading/Directed Independent Study</strong>.</p>"
    + UCF_VAR_NOTE +
    "<p>Students use a junior-level directed study in mathematics to read a topic beyond the regular courses (for "
    "example more group or ring theory, coding theory or cryptography), to prepare for a research experience or "
    "competition, or, occasionally, to complete a required course that will not be offered in time.</p>",
    [
        "Agree with a supervising faculty member a plan of reading or problems, with goals and a final product.",
        "Study the agreed topic independently, meeting the supervisor at agreed intervals.",
        "Write mathematics clearly: solutions with complete proofs, or an expository paper on the topic.",
    ],
    [
        "Depending on the plan: present the topic in a seminar or talk.",
        "Depending on the plan: use software (for example a computer algebra system) to explore examples.",
    ],
    [
        "The topic set in the agreement.",
        "Reading mathematics independently and writing proofs.",
    ],
    [
        "Commonly chosen: group theory, rings and fields, number theory, linear algebra, coding theory, "
        "cryptography.",
    ],
    "<p><strong>Finding a supervisor.</strong> Approach a faculty member whose area interests you, with a short "
    "written idea of what you want to study. Faculty agree to supervise only a few students, and the agreement "
    "must be in place before registration.</p>"
    "<p><strong>Grading.</strong> Set in the agreement: commonly problem sets, a paper or a presentation, and "
    "regular meetings.</p>",
    [
        "Mathematicians (SOC 15-2021) and statisticians (15-2041), usually after graduate study: directed study is "
        "a first taste of independent mathematical work and supports a letter of recommendation.",
        "Cryptography and information security, actuarial work and secondary mathematics teaching (SOC 25-2031) "
        "also draw on algebra.",
    ],
    [
        a(UWF_MAS_PDF, "University of West Florida: MAS course listing (PDF)") + " (MAS 3905 Directed Study and the "
        "algebra courses it builds on).",
        a(AMS, "American Mathematical Society") + " (the professional society; its site lists student research "
        "opportunities).",
        "Related courses on this site: " + site('MAS3105', 'Linear Algebra') + ", " +
        site('MAS4301', 'Abstract Algebra I') + ".",
    ],
    "<h3>Offering Notes</h3>" + table([
        ('University of Central Florida', 'Directed Independent Study', 'variable (VAR)', 'not published'),
        ('University of West Florida', 'Directed Study', '1 to 12 (variable)', 'not published')]) +
    "<p>The page's figures of 3 credits and 45 hours are a placeholder for one typical registration.</p>"
    "<h3>Does it count toward the degree?</h3><p>Directed study counts where the degree has room for it, usually as "
    "an elective, and departments often limit how many such hours count toward the major. Ask an advisor before "
    "registering.</p>" + VAR_AID + EXCESS_UNI + TRANSFER_SHELL,
)

# ================================================================ MAS6933 (UNF)
G['MAS6933'] = {
    'title': 'Topics in Algebra',
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': "UNF: MAS 4301 (Abstract Algebra) or permission of the instructor.",
    'version': '1.0',
    'offering_notes': {
        'summary': 'One Florida public institution carries MAS6933: the University of North Florida, a graduate '
                   'topics course at 1 to 3 credits.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "UNF records variable credit, 1 to 3. The guide uses 3 credits and 45 hours (Florida's "
                      "15-hours-per-credit convention) for a full section.",
        'offerings': [offering('UNF', 'University of North Florida', 'Topics in Algebra', None, None,
                               '1 to 3 credits. Graduate. Department of Mathematics and Statistics. Prerequisite MAS '
                               '4301 or permission of instructor. Statewide title: Special Topics/Seminars.')],
    },
}
G['MAS6933']['html_content'] = sections(
    box("Limited information", "Only the <em>University of North Florida</em> offers MAS6933 in Florida's public "
        "colleges and universities, and it publishes a one-sentence list of possible topics. This guide sets out "
        "what the record shows and what a graduate topics course in algebra commonly covers. Check the section's "
        "syllabus before relying on it.")
    + "<p><strong>MAS6933 Topics in Algebra</strong> is a graduate course in UNF's <strong>Department of "
    "Mathematics and Statistics</strong>, at <strong>1 to 3 credits</strong>. UNF's 2026-2027 catalogue: "
    "<em>Prerequisites: MAS 4301 or permission of instructor. Selected topics from ring theory, group theory, "
    "algebraic geometry, algebraic number theory, category theory, homological algebra.</em> It serves UNF's "
    "Master of Science, which the department offers with concentrations in mathematics and statistics.</p>"
    "<p>Each offering chooses one or two of these areas; the section title and syllabus say which. The statewide "
    "title is <strong>Special Topics/Seminars</strong>.</p>",
    [
        "Meet the outcomes in the syllabus of the section taken.",
        "State and prove the main theorems of the chosen area of algebra and work examples of its structures.",
        "Write rigorous proofs at graduate level.",
    ],
    [
        "Group theory, commonly: Sylow theorems, group actions, solvable and nilpotent groups, representations.",
        "Ring theory, commonly: ideals, modules, Noetherian rings, localisation.",
        "Algebraic number theory, commonly: number fields, rings of integers, factorisation of ideals.",
        "Algebraic geometry, commonly: affine varieties, the Nullstellensatz, coordinate rings.",
        "Category theory and homological algebra, commonly: functors, natural transformations, exact sequences, "
        "Ext and Tor.",
    ],
    [
        "One or more of UNF's listed areas: ring theory, group theory, algebraic geometry, algebraic number theory, "
        "category theory, homological algebra.",
    ],
    [
        "Field and Galois theory, where a section continues from abstract algebra.",
        "Applications in coding theory or cryptography.",
    ],
    None,
    [
        "Mathematicians (SOC 15-2021) and postsecondary mathematics teachers (25-1022); many Florida college "
        "mathematics instructors hold a master's with graduate algebra.",
        "Cryptography and information security, where number theory and finite fields are used directly.",
        "Doctoral study in mathematics.",
    ],
    [
        a(UNF_MATH, "UNF Department of Mathematics and Statistics") + " (its graduate programme and faculty).",
        a(MIT702, "MIT OpenCourseWare 18.702 Algebra II") + " (free lecture materials on groups, rings and fields; "
        "a similar course, not an equivalent for transfer).",
        a(MIT705, "MIT OpenCourseWare 18.705 Commutative Algebra") + " (free graduate materials on rings and "
        "modules; a similar course, not an equivalent for transfer).",
        "Related course on this site: " + site('MAS4301', 'Abstract Algebra I') + " (the prerequisite).",
    ],
    "<h3>Offering Notes</h3>" + table([('University of North Florida', 'Topics in Algebra', '1 to 3 (variable)',
                                        '45 for 3 credits (derived)')]) +
    "<p>Ask how many credits a given section carries and whether it can be repeated under a different topic for "
    "credit toward the master's.</p>",
)

# ================================================================ MAS4955 (UCF study abroad)
G['MAS4955'] = {
    'title': 'Study Abroad (Mathematics)',
    'credits': 3,
    'contact_hours': 45,
    'prerequisites': (
        "UCF records MAS4955 at variable credit; it is a registration number for approved study abroad work, not a "
        "course with its own prerequisites. The requirements are the programme's, and courses taken abroad must be "
        "approved in advance by the Department of Mathematics to count toward the degree."),
    'version': '1.0',
    'offering_notes': {
        'summary': 'One Florida public institution carries MAS4955: the University of Central Florida, at variable '
                   'credit.',
        'hours_source': 'derived',
        'derived_contact_hours': 45,
        'derivation': "UCF records VAR. The guide uses 3 credits (one typical course) and 45 hours by Florida's "
                      "15-hours-per-credit convention; the real figure is set by the course taken abroad.",
        'offerings': [offering('UCF', 'University of Central Florida', 'Study Abroad', None, None,
                               "Variable credit (VAR). Not in UCF's current online catalogue. Statewide title: "
                               'Activities/Performances/Publications.')],
    },
}
G['MAS4955']['html_content'] = sections(
    box("Variable-content course", "MAS4955 is a study abroad registration number. The course a student takes "
        "abroad, its content, place and credit, comes from the programme: a UCF faculty-led course, a partner "
        "university on exchange, or another approved programme. This guide explains how the number and the "
        "process work; it is not a syllabus.")
    + "<p><strong>MAS4955 Study Abroad</strong> is carried in Florida's public colleges and universities only by the "
    "<strong>University of Central Florida</strong>, in the algebra prefix (MAS) at the senior (4000) level. The "
    "statewide title is the generic <strong>Activities/Performances/Publications</strong>, which says nothing about "
    "the content.</p>"
    + UCF_VAR_NOTE +
    "<p>The number lets upper-level mathematics done abroad be recorded in the MAS prefix while its equivalence to a "
    "regular UCF course is worked out. Where a course abroad matches a UCF course (for example abstract or linear "
    "algebra), it is usually better to have it evaluated as that course, because a named equivalent counts toward "
    "degree requirements and a study abroad number may count only as an elective.</p>",
    [
        "Complete an approved course of study abroad in mathematics and earn credit for it.",
        "Apply mathematical knowledge in a different academic setting.",
        "Describe how mathematics is taught and examined in the host country.",
    ],
    [
        "Depending on the programme: study algebra, number theory or another area in a host university's course.",
        "Depending on the programme: work with students from the host country.",
    ],
    [
        "The content of the approved course or courses taken abroad.",
    ],
    [
        "The history of mathematics in the host country, where a programme includes it.",
    ],
    "<p><strong>Approval.</strong> Plan with an advisor in the Department of Mathematics before you go: which "
    "courses abroad will count, and whether each will be posted under this number or as a named UCF equivalent.</p>"
    "<p><strong>Grading and credit.</strong> The grade and credit come from the course taken abroad and are posted "
    "to the UCF record once the programme reports them. Ask before you go how the host's grades will be "
    "converted.</p>",
    [
        "Mathematicians (SOC 15-2021), statisticians (15-2041), actuaries (15-2011) and data scientists (15-2051) "
        "work in international firms and research groups, where experience abroad is an asset.",
    ],
    [
        a(UCF_FA_SA, "UCF Student Financial Assistance: Study Abroad") + " (which aid applies to which programme, "
        "and the forms).",
        a(UCF_EL, "UCF Experiential Learning") + " (UCF's overview of study abroad among its experiential "
        "options).",
        "Related courses on this site: " + site('MAS4301', 'Abstract Algebra I') + ", " +
        site('MAS3105', 'Linear Algebra') + ".",
    ],
    "<h3>Offering Notes</h3>" + table([('University of Central Florida', 'Study Abroad', 'variable (VAR)',
                                        'not published')]) +
    "<p>The page's figures of 3 credits and 45 hours are a placeholder for one typical course.</p>"
    "<h3>Financial aid</h3><p>UCF's financial aid page says most aid requires at least 6 enrolled hours, including "
    "approved study abroad coursework; that short-term and exchange programmes in which students register for UCF "
    "courses are eligible for Bright Futures, federal and Florida aid, while partner programmes qualify only for "
    "federal and private aid; and that some costs (deposits, airfare, visas) may be due before aid is paid.</p>"
    + VAR_AID + EXCESS_UNI + TRANSFER_SHELL,
)

if __name__ == '__main__':
    for cid, g in G.items():
        order = ['title', 'html_content', 'credits', 'contact_hours', 'prerequisites', 'version', 'offering_notes']
        out = {k: g[k] for k in order}
        p = os.path.join('drafts', '%s_guide.json' % cid)
        with io.open(p, 'w', encoding='utf-8') as fh:
            json.dump(out, fh, ensure_ascii=False, indent=2)
        print(cid, 'html', len(out['html_content']), 'prereq', len(out['prerequisites'] or ''))
