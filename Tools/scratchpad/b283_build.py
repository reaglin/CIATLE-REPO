# -*- coding: utf-8 -*-
"""Batch 283: build the CAI1000, CAI2000, CAI2001, CAI2004 and CAI2100 guide drafts.

    python scratchpad/b283_build.py        (run from Tools/)

Sources read this batch (2026-12-09):
  - SCNS flat file (scratchpad/b281/flat.py): carriers, titles, credits, effective dates.
      CAI1000 (statewide INTRODUCTION TO ARTIFICIAL INTELLIGENCE): CF 3, FGC 3 (eff 2026-08), IRSC 1 (Overview of AI),
        LSSC 3, SPC 3, USF 3 (AI Fundamentals, eff 2026-08). Private: Keiser, Barry (not listed).
      CAI2000 (same statewide title): HC 3, VC 3 (+ VC honors section on the same number).
      CAI2001 (statewide ARTIFICIAL INTELLIGENCE (AI) THINKING): HC 3 (Introduction to AI-Driven Systems),
        IRSC 3 (Artificial Intelligence for All), USF 3 (Artificial Intelligence Applications, eff 2026-08).
        Keiser CAI2001C discontinued 2026-03.
      CAI2004 (AI LITERACY): UWF 3, eff 2026-08-17.
      CAI2100 (Machine Learning Foundations): HC LSSC NWFSC PBSC VC, all 3.
  - USF course inventory cloud.usf.edu/academic-programs/details/prefix/CAI/code/{1000,2001}.
  - UWF catalog.uwf.edu/search/?P=CAI%202004.
  - IRSC smartcatalogiq CAI 1000 and CAI 2001 (2026-2027).
  - LSSC lssc-public.courseleaf.com/courses/cai/ (CAI 1000, CAI 1020, CAI 2100 with prerequisites).
  - Valencia catalogue CAI page and search: CAI 2000 title only, 3 credits, 3 contact, 0 lab.
  - Hillsborough A.S. in Artificial Intelligence programme page (hcfl.edu): course sequence only, no descriptions.
  - Elements of AI (elementsofai.com): free introductory course, University of Helsinki and MinnaLearn.
  - Outside links reused from batch 282 (read 2026-12-09): NIST AI RMF, scikit-learn, Google MLCC, MIT OCW 6.036.
"""
import io
import json
import os

LI = '<li class="list-group-item">'


def ul(items):
    return '<ul class="list-group list-group-flush">\n' + '\n'.join(LI + i + '</li>' for i in items) + '\n</ul>'


def save(cid, title, html, credits, hours, prereq):
    g = {"title": title, "html_content": html, "credits": credits, "contact_hours": hours,
         "prerequisites": prereq, "version": "1.0"}
    out = os.path.join('drafts', cid + '_guide.json')
    with io.open(out, 'w', encoding='utf-8') as f:
        json.dump(g, f, ensure_ascii=False, indent=2)
    print(out, len(html), 'html;', len(prereq or ''), 'prereq')


NIST = ('<a href="https://www.nist.gov/itl/ai-risk-management-framework">NIST AI Risk Management Framework</a>: the U.S. '
        'federal reference for identifying and managing the risks of an AI system')
EOAI = ('<a href="https://www.elementsofai.com/">Elements of AI</a>: a free online introduction to artificial intelligence '
        'for non-experts from the University of Helsinki and MinnaLearn (a similar course, not an equivalent for transfer)')
GMLCC = ('<a href="https://developers.google.com/machine-learning/crash-course">Google\'s Machine Learning Crash Course</a>: '
         'free lessons for students who go on to machine learning')

AI_SURVEY_AI = """<h2>AI Integration (Optional)</h2>
<p>An introductory AI course is one where students are expected to use AI tools, and usually to use them critically. The
course's own subject is the best guide to how: a chat model will produce a fluent definition, a confident history or a tidy
list of "ethical issues" on request, and it will also invent sources, state contested claims as settled and describe its own
abilities inaccurately. Treat its output the way the course teaches you to treat any AI system: check it against a source,
notice what it leaves out, and ask what data shaped it. Follow your instructor's policy on AI-assisted work, say when you used
a tool, and do not paste personal or confidential information into a third-party service.</p>"""

# ---------------------------------------------------------------- CAI1000
H = []
H.append("""<h2>Course Description</h2>
<p><strong>CAI1000 Introduction to Artificial Intelligence</strong> is a first course in artificial intelligence for students
who have not studied it before. It surveys what AI is, how its main techniques work at a conceptual level, where it is used,
and the ethical and social questions it raises. The published descriptions require no programming and no advanced
mathematics.</p>
<p><strong>Six Florida public institutions carry the number</strong>: the College of Central Florida, Florida Gateway College,
Indian River State College, Lake-Sumter State College, St. Petersburg College and the University of South Florida. It is a new
course everywhere: the earliest carrier record dates from July 2024 (St. Petersburg), and Florida Gateway and USF add it in
the 2026-27 year. <strong>Indian River carries it at 1 credit</strong>, as a short overview; everyone else carries 3.</p>
<p>The three descriptions read agree on the shape of the course:</p>
<ul>
<li><strong>Lake-Sumter State College</strong>: <em>"This course surveys Artificial Intelligence (AI) techniques, theories,
and applications, exposing students to AI project cycles and decision making. Students will be introduced to various social
issues and concerns surrounding AI such as ethics and bias."</em></li>
<li><strong>University of South Florida</strong> (as <em>Artificial Intelligence Fundamentals</em>): <em>"a broad introduction
to artificial intelligence, its core concepts, and its applications. Students learn essential terminology and gain an
understanding of the capabilities and limitations of AI systems using clear, non-technical language."</em></li>
<li><strong>Indian River State College</strong> (as <em>Overview of Artificial Intelligence</em>, 1 credit): <em>"a conceptual
survey of Artificial Intelligence ... from its origins to expectations for the future. Data techniques, AI applications,
ethics, and philosophical issues are covered. No high-level math or programming is required. The students will apply AI tools
to solve real-world problems."</em></li>
</ul>
<p>The descriptions of the College of Central Florida, Florida Gateway and St. Petersburg College were not read for this
guide; their offerings share the statewide title and 3 credits.</p>""")
H.append("<h2>Learning Outcomes</h2>\n<h3>Required Outcomes</h3>\n" + ul([
    "Define artificial intelligence and explain, in non-technical language, how its main approaches (rule-based systems, machine learning, neural networks and generative models) differ.",
    "Use the field's essential terminology correctly: data, model, training, prediction, algorithm, bias.",
    "Describe what current AI systems can and cannot do, and recognise claims that overstate them.",
    "Identify applications of AI in everyday life and in industries such as health care, finance, transport and entertainment.",
    "Explain the ethical and social issues AI raises, including bias, privacy, accountability and effects on work.",
]) + "\n<h3>Optional Outcomes</h3>\n" + ul([
    "Outline the stages of an AI project, from defining the problem and gathering data to evaluating and deploying a system (Lake-Sumter's \"AI project cycles\").",
    "Trace the history of AI from its origins to current expectations, and discuss philosophical questions about machine intelligence (Indian River).",
    "Apply AI tools to a real-world problem and evaluate the result (Indian River).",
]))
H.append("<h2>Major Topics</h2>\n<h3>Required Topics</h3>\n" + ul([
    "What AI is: definitions, narrow and general AI, the main families of techniques.",
    "Data and how AI systems learn from it, explained conceptually.",
    "Applications of AI across industries and in daily life.",
    "Capabilities and limitations of current systems, including generative AI.",
    "Ethics and society: bias and fairness, privacy, transparency, accountability, AI and jobs.",
]) + "\n<h3>Optional Topics</h3>\n" + ul([
    "The AI project cycle and decision making (Lake-Sumter).",
    "History and philosophy of AI (Indian River).",
    "Hands-on use of AI tools on a small problem.",
]))
H.append("""<h2>Resources &amp; Tools</h2>
<ul>
<li>Widely available AI assistants and tools used in class exercises (chat models, image generators, simple no-code machine-learning tools); the tools change from term to term.</li>
<li>""" + EOAI + """.</li>
<li>The """ + NIST + """, useful for the ethics and risk part of the course.</li>
</ul>""")
H.append("""<h2>Career Pathways</h2>
<ul>
<li>On its own, an introductory course prepares no one for a specific job; it is the first course of the colleges' AI sequences.
At Lake-Sumter it opens the way to <a href="/courses/CAI2100">CAI2100 Machine Learning Foundations</a>, CAI 1020 Philosophy of
Artificial Intelligence and CAI 2300 Natural Language Processing (each allows CAI 1000 as a corequisite); at USF it is the
prerequisite for <a href="/courses/CAI2001">CAI2001 Artificial Intelligence Applications</a>.</li>
<li>Students who continue in AI move toward data and AI technician roles after an A.S., or toward data science and software
roles after a bachelor's degree (O*NET <a href="https://www.onetonline.org/link/summary/15-2051.00">15-2051.00 Data Scientists</a>).</li>
<li>For students in other fields, a working understanding of AI is increasingly expected in business, health care, education
and government.</li>
</ul>""")
H.append("""<h2>Where to Learn More</h2>
<ul>
<li>USF's course record: <a href="https://cloud.usf.edu/academic-programs/details/prefix/CAI/code/1000">CAI 1000 Artificial Intelligence Fundamentals</a>.</li>
<li>Lake-Sumter State College's CAI courses: <a href="https://lssc-public.courseleaf.com/courses/cai/">Lake-Sumter catalogue, CAI</a>.</li>
<li>Indian River State College's catalogue entry: <a href="https://irsc.smartcatalogiq.com/en/current/catalog/courses/cai-computing-artificial-intelligence/1000/cai-1000">CAI 1000 Overview of Artificial Intelligence</a>.</li>
<li>The same subject in Florida under other numbers: <a href="/courses/CAI2000">CAI2000 Introduction to Artificial Intelligence</a> (Hillsborough, Valencia; the same statewide title at 2000 level), <a href="/courses/CAI1001">CAI1001</a> and <a href="/courses/CAI1001C">CAI1001C</a> (the first course of other colleges' AI sequences), and the general-education <a href="/courses/CAI2004">CAI2004 AI Literacy</a> (UWF).</li>
<li>""" + EOAI + """.</li>
</ul>""")
H.append("""<h2>Special Information</h2>
<h3>Offering Notes</h3>
<table class="table table-sm">
<thead><tr><th>Institution</th><th>Its title</th><th>Credits</th></tr></thead>
<tbody>
<tr><td>College of Central Florida</td><td>Introduction to Artificial Intelligence</td><td>3</td></tr>
<tr><td>Florida Gateway College</td><td>Introduction to Artificial Intelligence</td><td>3</td></tr>
<tr><td>Indian River State College</td><td>Overview of Artificial Intelligence</td><td><strong>1</strong></td></tr>
<tr><td>Lake-Sumter State College</td><td>Introduction to Artificial Intelligence</td><td>3</td></tr>
<tr><td>St. Petersburg College</td><td>Introduction to Artificial Intelligence</td><td>3</td></tr>
<tr><td>University of South Florida</td><td>Artificial Intelligence Fundamentals</td><td>3</td></tr>
</tbody></table>
<p>No institution publishes contact hours. The guide's 45 hours is the Florida convention for a 3-credit lecture course;
Indian River's 1-credit version would be about 15. A student who took Indian River's 1-credit course has not taken the same
amount of the subject as a 3-credit student, so a college that requires CAI 1000 as a prerequisite may ask for more.</p>
<h3>Prerequisites</h3>
<p>None published at USF, Lake-Sumter or Indian River; the course is written for beginners.</p>
<h3>One subject, several numbers</h3>
<p>Florida's colleges introduced AI courses quickly from 2023 on, and the first course of the subject now runs under more than
one number: <code>CAI1000</code> here, <code>CAI2000</code> (same statewide title) at Hillsborough and Valencia, and
<code>CAI1001</code>/<code>CAI1001C</code> at others, where the statewide title is <em>Artificial Intelligence (AI) Thinking</em>
but some colleges call it <em>Introduction to Artificial Intelligence</em>. Credit transfers between Florida public institutions,
but a receiving college's prerequisite names its own number, so a student moving mid-sequence should ask the receiving college
to confirm that their first AI course meets its prerequisite.</p>
<h3>Course format</h3>
<p>Expect readings, discussions, short exercises with AI tools and written reflections on ethics; there is no programming in
the published descriptions.</p>""")
H.append(AI_SURVEY_AI)
save('CAI1000', 'Introduction to Artificial Intelligence', '\n'.join(H), 3, 45,
     "None published (USF, Lake-Sumter, Indian River); written for beginners, with no programming or advanced math. "
     "Indian River carries it at 1 credit as Overview of Artificial Intelligence; the other five carriers at 3. The same "
     "first AI course runs as CAI2000 at Hillsborough and Valencia and as CAI1001/CAI1001C at other colleges; students "
     "moving between colleges should confirm it meets the receiving college's prerequisite.")

# ---------------------------------------------------------------- CAI2000
H = []
H.append("""<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>Hillsborough College</em> and <em>Valencia
College</em> offer CAI2000 in Florida's public colleges and universities, and neither publishes a description of it: both list
only the title and 3 credits. This guide sets out what the record shows and what a course of this kind commonly covers. Check
the college's syllabus before relying on it.</div>
<p><strong>CAI2000 Introduction to Artificial Intelligence</strong> is the first AI course of the artificial-intelligence
associate degrees at Hillsborough College and Valencia College. Valencia lists it at 3 credits with 3 contact hours a week and
no laboratory, and also runs an honors section on the same number (<em>Introduction to Artificial Intelligence - Honors</em>).
Hillsborough places it in the second semester of the first year of its A.S. in Artificial Intelligence, beside
<code>COP 1030</code> Introduction to Python Programming and after <code>COP 1000</code> Programming Logic.</p>
<p>It shares its statewide title with <a href="/courses/CAI1000">CAI1000 Introduction to Artificial Intelligence</a>, which six
other public institutions carry and describe: a survey of AI techniques, applications and limitations, with ethics and bias,
written for beginners. A course of this title commonly covers the same ground, and that is what the outcomes below describe;
at both colleges it is followed by programming-based courses in machine learning, deep learning and natural language
processing, so it may lean more technical than a general-education survey.</p>""")
H.append("<h2>Learning Outcomes</h2>\n<h3>Required Outcomes</h3>\n" + ul([
    "Define artificial intelligence and distinguish its main approaches (rule-based systems, machine learning, neural networks, generative models).",
    "Describe applications of AI across industries and the capabilities and limitations of current systems.",
    "Explain the ethical and social issues AI raises, including bias, privacy and accountability.",
]) + "\n<h3>Optional Outcomes</h3>\n" + ul([
    "Commonly covered: describe how data is used to train and evaluate a model, in preparation for the machine-learning course that follows.",
    "Commonly covered: describe the stages of an AI project from problem definition to deployment.",
    "Commonly covered: use AI tools on a small practical problem and evaluate the result.",
]))
H.append("<h2>Major Topics</h2>\n<h3>Required Topics</h3>\n" + ul([
    "What AI is and the main families of techniques.",
    "Applications, capabilities and limitations.",
    "Ethics and society.",
]) + "\n<h3>Optional Topics</h3>\n" + ul([
    "Commonly covered: data, training and evaluation at a conceptual level; an introduction to machine learning.",
    "Commonly covered: natural language processing, computer vision and generative AI as areas of the field.",
    "Commonly covered: the AI project cycle.",
]))
H.append("""<h2>Career Pathways</h2>
<ul>
<li>The course opens the colleges' AI sequences. At Valencia, <code>CAI 2000</code> and <code>COP 1000</code> are the prerequisites
for <a href="/courses/CAI2100">CAI 2100 Introduction to Practical Machine Learning</a>, CAI 2200 Introduction to Practical Deep
Learning and the natural-language-processing course; Hillsborough's A.S. continues to machine learning, natural language
processing, AI for business and a capstone.</li>
<li>Those A.S. programmes prepare students for entry-level AI, data and technician roles; the university route leads toward
data science (O*NET <a href="https://www.onetonline.org/link/summary/15-2051.00">15-2051.00</a>).</li>
</ul>""")
H.append("""<h2>Where to Learn More</h2>
<ul>
<li>Valencia College's CAI courses, with the descriptions of the courses CAI 2000 leads to: <a href="https://catalog.valenciacollege.edu/coursedescriptions/coursesoffered/cai/">Valencia catalogue, CAI</a>.</li>
<li>Hillsborough College's programme page: <a href="https://www.hcfl.edu/academics/subjects/information-technology/artificial-intelligence">Artificial Intelligence A.S.</a> (the course sequence).</li>
<li>The same subject in Florida under other numbers: <a href="/courses/CAI1000">CAI1000 Introduction to Artificial Intelligence</a> (six institutions, with published descriptions), <a href="/courses/CAI1001">CAI1001</a> and <a href="/courses/CAI1001C">CAI1001C</a>.</li>
<li>""" + EOAI + """.</li>
<li>The """ + NIST + """.</li>
</ul>""")
H.append("""<h2>Special Information</h2>
<h3>Offering Notes</h3>
<table class="table table-sm">
<thead><tr><th>Institution</th><th>Its title</th><th>Credits</th><th>Contact hours</th></tr></thead>
<tbody>
<tr><td>Hillsborough College</td><td>Introduction to Artificial Intelligence</td><td>3</td><td>not published</td></tr>
<tr><td>Valencia College</td><td>Introduction to Artificial Intelligence (and an honors section)</td><td>3</td><td>3 a week, 0 laboratory (45 a term)</td></tr>
</tbody></table>
<h3>Prerequisites</h3>
<p>Neither college publishes one. At Hillsborough the course follows Programming Logic in the A.S. sequence, and at Valencia it
is paired with <code>COP 1000</code> as the prerequisite for the next courses, so plan to take the programming course before or
alongside it.</p>
<h3>Level and numbering</h3>
<p>Although numbered at 2000 level, CAI2000 is the first AI course at both colleges and the same statewide title as the 1000-level
<code>CAI1000</code>. A student transferring between a CAI2000 college and a CAI1000 or CAI1001 college should ask the receiving
college to confirm that the course meets its prerequisite for the next course.</p>""")
H.append(AI_SURVEY_AI)
save('CAI2000', 'Introduction to Artificial Intelligence (CAI2000)', '\n'.join(H), 3, 45,
     "None published at Hillsborough or Valencia. It is the first AI course of both colleges' A.S. sequences: plan to take "
     "the programming course (COP 1000 at Valencia; Programming Logic at Hillsborough) before or alongside it, since the "
     "next AI courses require both. Same statewide title as CAI1000; students moving between colleges should confirm it "
     "meets the receiving college's prerequisite.")

# ---------------------------------------------------------------- CAI2001
H = []
H.append("""<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Limited information.</strong> Three Florida public institutions carry CAI2001, and each
uses it for a different course. Indian River State College and the University of South Florida publish descriptions;
Hillsborough College publishes only a title. This guide describes each version as its institution does. Check your own
institution's syllabus before relying on it.</div>
<p><strong>CAI2001</strong> carries the statewide title <em>Artificial Intelligence (AI) Thinking</em>, the same statewide title
as <a href="/courses/CAI1001">CAI1001</a>. None of its three carriers uses that title, and the three courses are not the same:</p>
<h3>University of South Florida: Artificial Intelligence Applications</h3>
<p>A hands-on applied course, new for 2026-27: <em>"Hands-on course on practical AI using low-/no-code tools to build intelligent
apps. Learn LLM workflows, prompting, structured outputs, tool/function calls, RAG and agent orchestration. Evaluate quality,
latency, cost, and safety through team projects applying responsible AI in privacy, bias, and ethics."</em> It requires
<code>CAI 1000</code> and a programming or computing course, each with a B.</p>
<h3>Indian River State College: Artificial Intelligence for All</h3>
<p>A survey for any student: <em>"In this course, students explore Artificial Intelligence (AI). Concepts include current and
future applications and ethical implications. Students will apply AI tools to solve real-world problems through hands-on
projects. Students will develop critical thinking and problem-solving skills while learning how AI is shaping industries such as
healthcare, finance, entertainment, and others."</em></p>
<h3>Hillsborough College: Introduction to AI-Driven Systems</h3>
<p>Hillsborough publishes only the title and 3 credits. It sits in the final semester of Hillsborough's A.S. in Artificial
Intelligence, after machine learning and natural language processing, beside the programme's capstone. A course with this title
at that point commonly deals with building and integrating complete AI systems; nothing more about it was published.</p>""")
H.append("<h2>Learning Outcomes</h2>\n<h3>Required Outcomes</h3>\n" + ul([
    "All versions: apply AI tools to practical problems and evaluate the results.",
    "All versions: explain the ethical implications of AI applications, including privacy and bias.",
    "USF: build an AI application with low-code or no-code tools using large-language-model workflows: prompting, structured outputs, tool or function calls, retrieval-augmented generation (RAG) and agent orchestration.",
    "USF: evaluate an AI application's quality, latency, cost and safety.",
    "Indian River: describe current and future applications of AI and how AI is shaping industries such as health care, finance and entertainment.",
]) + "\n<h3>Optional Outcomes</h3>\n" + ul([
    "USF: work in a team to deliver an AI project that applies responsible-AI practice.",
    "Indian River: develop critical-thinking and problem-solving skills through hands-on AI projects.",
    "Hillsborough (commonly covered, not published): design and integrate the components of an AI-driven system.",
]))
H.append("<h2>Major Topics</h2>\n<h3>Required Topics</h3>\n" + ul([
    "Applications of AI and their ethical implications (all versions).",
    "USF: LLM workflows, prompting and prompt design, structured outputs, tool and function calling, retrieval-augmented generation, agents.",
    "USF: evaluating AI applications (quality, latency, cost, safety).",
    "Indian River: AI concepts, applications across industries, hands-on projects with AI tools.",
]) + "\n<h3>Optional Topics</h3>\n" + ul([
    "Low-code and no-code AI application builders (USF).",
    "Responsible AI: privacy, bias and ethics in a team project (USF).",
    "Hillsborough (commonly covered, not published): AI systems integration.",
]))
H.append("""<h2>Resources &amp; Tools</h2>
<ul>
<li>Large-language-model platforms and low-code or no-code application builders (USF); general AI assistants and tools (Indian River). The tools change from term to term.</li>
<li>The """ + NIST + """: a reference for evaluating the safety and risks of an application.</li>
</ul>""")
H.append("""<h2>Career Pathways</h2>
<ul>
<li>USF's version teaches the skills used to build applications on large language models, which employers now ask of
software, data and business-analysis staff; it sits early in USF's AI-related programmes.</li>
<li>Indian River's version serves students in any field who need to understand and use AI.</li>
<li>Hillsborough's version completes an A.S. that prepares for entry-level AI and data roles.</li>
</ul>""")
H.append("""<h2>Where to Learn More</h2>
<ul>
<li>USF's course record: <a href="https://cloud.usf.edu/academic-programs/details/prefix/CAI/code/2001">CAI 2001 Artificial Intelligence Applications</a>.</li>
<li>Indian River State College's catalogue entry: <a href="https://irsc.smartcatalogiq.com/en/current/catalog/courses/cai-computing-artificial-intelligence/2000/cai-2001">CAI 2001 Artificial Intelligence for All</a>.</li>
<li>Hillsborough College's programme page: <a href="https://www.hcfl.edu/academics/subjects/information-technology/artificial-intelligence">Artificial Intelligence A.S.</a></li>
<li>Related Florida courses: <a href="/courses/CAI1000">CAI1000 Introduction to Artificial Intelligence</a> (USF's prerequisite), <a href="/courses/CAI1001">CAI1001</a> (the statewide <em>AI Thinking</em> title), <a href="/courses/CAI2004">CAI2004 AI Literacy</a> (UWF).</li>
<li>""" + EOAI + """.</li>
</ul>""")
H.append("""<h2>Special Information</h2>
<h3>Three courses on one number</h3>
<p>An applied LLM-application course (USF), a survey for all students (Indian River) and an A.S. capstone-semester systems course
(Hillsborough) share the number. Credit for <code>CAI2001</code> transfers between Florida public institutions, but it does not
tell a receiving department which course the student took. <strong>Keep the syllabus</strong> and send it with any request to
count the course toward a requirement.</p>
<h3>Offering Notes</h3>
<table class="table table-sm">
<thead><tr><th>Institution</th><th>Its title</th><th>Credits</th><th>Prerequisite</th></tr></thead>
<tbody>
<tr><td>Hillsborough College</td><td>Introduction to AI-Driven Systems</td><td>3</td><td>not published (final semester of the A.S.)</td></tr>
<tr><td>Indian River State College</td><td>Artificial Intelligence for All</td><td>3</td><td>none published</td></tr>
<tr><td>University of South Florida</td><td>Artificial Intelligence Applications</td><td>3</td><td>CAI 1000 (B) and COP 2510 or CGS 2060 (B)</td></tr>
</tbody></table>
<p>All three carry 3 credits; none publishes contact hours, so the guide's 45 is the Florida convention for a 3-credit lecture
course. Keiser University (private) once carried a 4-credit <code>CAI2001C</code>, discontinued in March 2026.</p>""")
H.append("""<h2>AI Integration (Optional)</h2>
<p>Every version is about using AI, and USF's is about building with it. The lessons that matter most are the ones the USF
description names: evaluating quality, cost and safety. A large-language-model application can look finished after one good
answer and fail on the next input; it can return confidently wrong facts, leak information placed in its prompt or retrieved
documents, or behave differently when the provider updates the model. Test it on inputs it was not designed around, keep a
record of how it was evaluated, and never place personal or confidential data in a third-party service without permission.
Follow your instructor's policy on AI-assisted work.</p>""")
save('CAI2001', 'Artificial Intelligence Applications and Systems (CAI2001)', '\n'.join(H), 3, 45,
     "Differs by institution, because three different courses share the number. USF (Artificial Intelligence "
     "Applications): CAI 1000 with a B and COP 2510 or CGS 2060 with a B. Indian River (Artificial Intelligence for All): "
     "none published. Hillsborough (Introduction to AI-Driven Systems): not published; it is in the final semester of the "
     "A.S. in Artificial Intelligence, after machine learning and natural language processing. Keep the syllabus: the "
     "number does not tell a receiving department which course was taken.")

# ---------------------------------------------------------------- CAI2004
H = []
H.append("""<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>the University of West Florida</em> offers CAI2004
in Florida's public colleges and universities, and it is new for 2026-27 (effective August 2026). UWF publishes a full
description, which this guide follows; its syllabus is not public. Check UWF's syllabus before relying on the detail.</div>
<p><strong>CAI2004 AI Literacy</strong> is a 3-semester-hour course from UWF's Department of Computer Science, written for
students in any discipline. UWF describes it in these words: <em>"This course introduces the fundamental concepts, applications,
and societal implications of artificial intelligence (AI). It covers both the foundations of how AI systems function and their
role across disciplines, emphasizing core ideas such as machine learning, natural language processing, computer vision,
robotics, and generative AI. The course examines real-world applications of AI alongside issues of ethics, bias, fairness, and
the future of work. It cultivates the ability to critically analyze AI technologies and to apply AI concepts responsibly in
everyday and professional settings."</em></p>
<p>The catalogue says it may not be repeated for credit. No prerequisite is listed.</p>""")
H.append("<h2>Learning Outcomes</h2>\n<h3>Required Outcomes</h3>\n" + ul([
    "Explain, at a conceptual level, how AI systems function, including how machine-learning systems learn from data.",
    "Describe the core areas of AI (machine learning, natural language processing, computer vision, robotics and generative AI) and give an application of each.",
    "Describe the role of AI across disciplines and in real-world applications.",
    "Analyse issues of ethics, bias and fairness in AI systems, and the effects of AI on the future of work.",
    "Critically analyse an AI technology or claim about one.",
    "Apply AI concepts and tools responsibly in everyday and professional settings.",
]) + "\n<h3>Optional Outcomes</h3>\n" + ul([
    "Commonly covered: use generative AI tools effectively and evaluate their output for accuracy and bias.",
    "Commonly covered: relate AI to the student's own major or intended profession.",
]))
H.append("<h2>Major Topics</h2>\n<h3>Required Topics</h3>\n" + ul([
    "Foundations: what AI is and how AI systems function.",
    "Machine learning, natural language processing, computer vision, robotics, generative AI.",
    "Applications of AI across disciplines.",
    "Ethics, bias and fairness; AI and the future of work.",
    "Critical analysis and responsible use of AI.",
]) + "\n<h3>Optional Topics</h3>\n" + ul([
    "Commonly covered: privacy, intellectual property and academic integrity with generative AI.",
    "Commonly covered: the history of AI and its current limits.",
]))
H.append("""<h2>Resources &amp; Tools</h2>
<ul>
<li>Generative AI and other AI tools used in class exercises; the tools change from term to term.</li>
<li>""" + EOAI + """.</li>
<li>The """ + NIST + """.</li>
</ul>""")
H.append("""<h2>Career Pathways</h2>
<ul>
<li>An AI-literacy course is preparation for working alongside AI in any field rather than for an AI job: the description's
emphasis on applying AI concepts <em>"in everyday and professional settings"</em> and on the future of work says as much.</li>
<li>Students who want to go further can continue to UWF's computer-science AI courses or to the colleges' AI sequences (for example
<a href="/courses/CAI2100">CAI2100 Machine Learning Foundations</a>).</li>
</ul>""")
H.append("""<h2>Where to Learn More</h2>
<ul>
<li>UWF's catalogue entry: <a href="https://catalog.uwf.edu/search/?P=CAI%202004">CAI 2004 AI Literacy</a>, and UWF's <a href="https://catalog.uwf.edu/courseinformation/courses/cai/">CAI courses</a>.</li>
<li>Introductory AI courses at other Florida institutions: <a href="/courses/CAI1000">CAI1000 Introduction to Artificial Intelligence</a> (six institutions), <a href="/courses/CAI2000">CAI2000</a> (Hillsborough, Valencia) and <a href="/courses/CAI2001">CAI2001</a> (Indian River's <em>Artificial Intelligence for All</em>).</li>
<li>""" + EOAI + """.</li>
<li>The """ + NIST + """.</li>
</ul>""")
H.append("""<h2>Special Information</h2>
<h3>Offering Notes</h3>
<p>One carrier: the University of West Florida, at 3 semester hours, effective August 2026. UWF publishes no contact hours; the
guide's 45 is the Florida convention for a 3-credit lecture course.</p>
<h3>Transfer</h3>
<p>No other Florida public institution carries <code>CAI2004</code>. A student who took an introductory AI course elsewhere
(<code>CAI1000</code>, <code>CAI2000</code>, <code>CAI2001</code> at Indian River) and wants it counted in its place should ask UWF's
Department of Computer Science, with the syllabus. Whether CAI2004 counts toward UWF's general-education requirements was not
confirmed for this guide; ask an adviser.</p>""")
H.append(AI_SURVEY_AI)
save('CAI2004', 'AI Literacy', '\n'.join(H), 3, 45,
     "None listed (University of West Florida, the only carrier; new for 2026-27). Written for students in any discipline; "
     "may not be repeated for credit.")

# ---------------------------------------------------------------- CAI2100 (bare): the CAI2100C guide, reframed
src = json.load(io.open(os.path.join('drafts', 'CAI2100C_guide.json'), encoding='utf-8'))
h = src['html_content']
reps = [
    ('<p><strong>CAI2100C Machine Learning Foundations</strong> is the machine-learning course',
     '<p><strong>CAI2100 Machine Learning Foundations</strong> (no <code>C</code> suffix) is the machine-learning course'),
    ('<p><strong>Six Florida College System institutions carry the number with the <code>C</code> suffix</strong> (Eastern\nFlorida State, Florida Gateway, Florida State College at Jacksonville, Miami Dade, Pensacola State and Tallahassee State), and\n<strong>five more carry the same course as bare <code>CAI2100</code></strong> (Hillsborough, Lake-Sumter, Northwest Florida\nState, Palm Beach State and Valencia).',
     '<p><strong>Five Florida College System institutions carry this bare number</strong> (Hillsborough, Lake-Sumter, Northwest\nFlorida State, Palm Beach State and Valencia), and <strong>six more carry the same course as <a href="/courses/CAI2100C"><code>CAI2100C</code></a></strong>\n(Eastern Florida State, Florida Gateway, Florida State College at Jacksonville, Miami Dade, Pensacola State and Tallahassee State).'),
    ('All eleven public carriers record the course at <strong>3 credits</strong>. Only Florida State College at Jacksonville\npublishes contact hours: <strong>60</strong>, as a lecture/laboratory combination. The guide\'s 60 hours is that figure, which\nis also the Florida convention for a 3-credit <code>C</code> course; the bare <code>CAI2100</code> form would carry 45 by the\nconvention for a 3-credit lecture course (Valencia and Northwest Florida State list 3 lecture hours and 0 laboratory hours).',
     'All eleven public carriers record the course at <strong>3 credits</strong>. Valencia and Northwest Florida State list the\nbare <code>CAI2100</code> at 3 lecture hours and 0 laboratory hours a week, so this guide uses <strong>45</strong> contact hours,\nthe Florida convention for a 3-credit lecture course. Florida State College at Jacksonville publishes 60 for its combined\nlecture/laboratory <code>CAI2100C</code>.'),
]
for a, b in reps:
    assert a in h, a[:60]
    h = h.replace(a, b)
lssc = ('<tr><td>Lake-Sumter State College</td><td>C or higher in CAI 1000 (may also be taken as a corequisite)</td></tr>\n'
        '<tr><td>Northwest Florida State College</td>')
a = '<tr><td>Northwest Florida State College</td>'
assert h.count(a) == 2
i = h.rfind(a)
h = h[:i] + lssc + h[i + len(a):]
a = ('<tr><td>Valencia College</td><td>CAI 2000 and COP 1000, minimum grades C</td></tr>')
assert a in h
h = h.replace(a, a + '\n<tr><td>Hillsborough College</td><td>not published; it follows CAI 2000 Introduction to Artificial '
              'Intelligence and COP 1030 Introduction to Python Programming in the A.S. sequence</td></tr>')
save('CAI2100', 'Machine Learning Foundations (CAI2100)', h, 3, 45,
     "Varies by college; every published prerequisite is a programming course or the first AI course. Lake-Sumter: CAI 1000 "
     "(C), which may be taken as a corequisite. Palm Beach State: CAP2751 (C). Northwest Florida State: COP 2030 Programming "
     "in Python (C). Valencia: CAI 2000 and COP 1000 (C). Hillsborough: not published (after CAI 2000 and COP 1030 in its "
     "A.S.). The same course is CAI2100C at six other colleges. Students moving between colleges mid-sequence should confirm "
     "their first AI and programming courses meet the receiving college's prerequisite.")
