# -*- coding: utf-8 -*-
"""Batch 283, second half: CAI2020C, CAI2511, CAI2702, CAI4805, CAI4824C (requests that arrived during the run).

    python scratchpad/b283_build2.py        (run from Tools/)

Sources read (2026-12-09):
  - SCNS flat file: one public carrier each.
      CAI2020C  SSCF  Artificial Intelligence and Implications to Society, 3 cr, eff 2026-05 (statewide AI ETHICS)
      CAI2511   SPC   Artificial Intelligence Systems, 3 cr, eff 2024-07
      CAI2702   PBSC  AI-Enhanced Project Management, 3 cr, eff 2026-08
      CAI4805   DSC   Artificial Intelligence Implementation and Maintenance, 3 cr, eff 2026-07 (statewide AI FOR DATA;
                      Broward carries CAI4805C AI for Data, 4 cr)
      CAI4824C  BC    Artificial Intelligence for Business, 4 cr, eff 2023-08
  - Seminole State catalog seminolestate.edu/catalog/courses/cai2020c (description, 3 cr, Fall/Spring/Summer).
  - Palm Beach State smartcatalogiq cai-computers/2000/cai2702 (description, prereq CIS2513 C).
  - Daytona State smartcatalogiq 2026-2027 cai-computing-artificial-intel/4000/cai4805 (description, CAP3744, Spring).
  - SPC: no official description found (an unofficial aggregator was not used).
  - Broward: catalog search route returns "Results not found" for every course (ENC 1101 too); no description read.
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


def box(inst, cid, what):
    return ('<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>%s</em> offers %s in Florida\'s '
            'public colleges and universities, and it publishes %s. This guide sets out what the record shows and what a '
            'course of this kind commonly covers. Check the institution\'s syllabus before relying on it.</div>' % (inst, cid, what))


AI_NOTE = """<h2>AI Integration (Optional)</h2>
<p>%s Follow your instructor's policy on AI-assisted work, say when you used a tool, and do not paste personal, client or
confidential information into a third-party service.</p>"""

# ---------------------------------------------------------------- CAI2020C
H = []
H.append("<h2>Course Description</h2>\n" + box('Seminole State College', 'CAI2020C', 'a one-paragraph description') + """
<p><strong>CAI2020C Artificial Intelligence and Implications to Society</strong> is Seminole State College's course on the
ethics of artificial intelligence; its statewide title is <em>Artificial Intelligence (AI) Ethics</em>. Seminole State describes
it in these words: <em>"This course acquaints students with ethics relevant to the design, implementation, and administration of
artificial intelligence and emerging technologies. It will explore issues such as the biases of algorithms, autonomous warfare,
the risks of surveillance technologies, and the effects of technologies on employment."</em></p>
<p>It carries 3 credits, is offered in fall, spring and summer, and has run online (spring 2027 schedule, with no-cost course
materials). Its statewide record dates from May 2026. No prerequisite is published.</p>""")
H.append("<h2>Learning Outcomes</h2>\n<h3>Required Outcomes</h3>\n" + ul([
    "Apply ethical reasoning to the design, implementation and administration of AI and emerging technologies.",
    "Explain how algorithms come to be biased and evaluate the consequences of algorithmic bias.",
    "Analyse the ethical issues raised by autonomous weapons and by surveillance technologies.",
    "Evaluate the effects of AI and automation on employment.",
]) + "\n<h3>Optional Outcomes</h3>\n" + ul([
    "Commonly covered: compare ethical frameworks (consequentialist, duty-based, virtue, rights-based) as tools for judging a technology.",
    "Commonly covered: describe privacy, transparency and accountability requirements and current AI governance efforts.",
]))
H.append("<h2>Major Topics</h2>\n<h3>Required Topics</h3>\n" + ul([
    "Ethics of designing, deploying and administering AI.",
    "Algorithmic bias and fairness.",
    "Autonomous warfare.",
    "Surveillance technologies and their risks.",
    "Technology and employment.",
]) + "\n<h3>Optional Topics</h3>\n" + ul([
    "Commonly covered: ethical theories applied to technology; privacy and data protection; accountability and governance of AI.",
]))
H.append("""<h2>Where to Learn More</h2>
<ul>
<li>Seminole State's catalogue entry: <a href="https://seminolestate.edu/catalog/courses/cai2020c">CAI2020C Artificial Intelligence and Implications to Society</a>.</li>
<li>AI ethics in Florida under other numbers: <a href="/courses/CAI4024">CAI4024 Ethical Issues in Artificial Intelligence</a> (USF) and, at graduate level, <a href="/courses/CAI5026">CAI5026 Artificial Intelligence Ethics and Impact</a> (FIU, UF, USF).</li>
<li>The """ + NIST + """.</li>
<li>""" + EOAI + """.</li>
</ul>""")
H.append("""<h2>Special Information</h2>
<h3>Offering Notes</h3>
<p>One carrier: Seminole State College, at 3 credits. No contact hours are published; the guide's 60 is the Florida convention
for a 3-credit <code>C</code> (combined) course and is derived, not published.</p>
<h3>Transfer</h3>
<p>The number is carried only by Seminole State, so a receiving university will evaluate it as elective credit unless it
matches a course of its own; keep the syllabus.</p>""")
H.append(AI_NOTE % "A course on AI ethics is a good place to examine the tools themselves: ask a chat model about a contested "
         "case and notice which positions it presents as settled and what it leaves out.")
save('CAI2020C', 'Artificial Intelligence and Implications to Society', '\n'.join(H), 3, 60,
     "None published (Seminole State College, the only carrier).")

# ---------------------------------------------------------------- CAI2511
H = []
H.append("<h2>Course Description</h2>\n" + box('St. Petersburg College', 'CAI2511', 'no description that could be read for this guide: the statewide record gives only the title and 3 credits') + """
<p><strong>CAI2511 Artificial Intelligence Systems</strong> is carried by St. Petersburg College at 3 credits; its statewide
record dates from July 2024, when St. Petersburg introduced its first AI courses (it also carries
<a href="/courses/CAI1000">CAI1000 Introduction to Artificial Intelligence</a>). The statewide title and St. Petersburg's title
are the same.</p>
<p>A course titled <em>Artificial Intelligence Systems</em> at this level commonly looks at how AI systems are put together and
used: the kinds of data they take in (language, images, structured data), the models that process it, and how a system is
deployed, evaluated and kept running. Everything in the outcomes and topics below beyond the title is a description of what such
a course commonly covers, not of St. Petersburg's syllabus.</p>""")
H.append("<h2>Learning Outcomes</h2>\n<h3>Required Outcomes</h3>\n" + ul([
    "Describe the components of an artificial-intelligence system and how they work together.",
]) + "\n<h3>Optional Outcomes</h3>\n" + ul([
    "Commonly covered: explain how AI systems process language and image data.",
    "Commonly covered: describe how an AI system is deployed, evaluated and monitored.",
    "Commonly covered: identify the risks of an AI system, including bias, privacy and security.",
]))
H.append("<h2>Major Topics</h2>\n<h3>Required Topics</h3>\n" + ul([
    "Artificial-intelligence systems: components and architecture.",
]) + "\n<h3>Optional Topics</h3>\n" + ul([
    "Commonly covered: data pipelines; language and vision systems; deployment and monitoring; risk and responsible use.",
]))
H.append("""<h2>Where to Learn More</h2>
<ul>
<li>St. Petersburg College's catalogue (search for CAI 2511): <a href="https://www.spcollege.edu/">spcollege.edu</a>.</li>
<li>Related Florida courses: <a href="/courses/CAI1000">CAI1000 Introduction to Artificial Intelligence</a> (St. Petersburg and five others), <a href="/courses/CAI2001">CAI2001</a> (including Hillsborough's <em>Introduction to AI-Driven Systems</em>), <a href="/courses/CAI4525C">CAI4525C</a> (Miami Dade) and <a href="/courses/CAI4624">CAI4624 AI System Architecture and Infrastructure</a> (USF).</li>
<li>The """ + NIST + """.</li>
</ul>""")
H.append("""<h2>Special Information</h2>
<h3>Offering Notes</h3>
<p>One carrier: St. Petersburg College, at 3 credits. No contact hours are published; the guide's 45 is the Florida convention
for a 3-credit lecture course. No prerequisite was found; ask the college.</p>""")
save('CAI2511', 'Artificial Intelligence Systems', '\n'.join(H), 3, 45,
     "Not published in a source read for this guide (St. Petersburg College, the only carrier); ask the college.")

# ---------------------------------------------------------------- CAI2702
H = []
H.append("<h2>Course Description</h2>\n" + box('Palm Beach State College', 'CAI2702', 'a one-paragraph description') + """
<p><strong>CAI2702 AI-Enhanced Project Management</strong> is a 3-credit course in Palm Beach State College's A.S. programmes,
new for 2026-27. Palm Beach State describes it in these words: <em>"This course explores the integration of artificial
intelligence technologies into modern project management practices. Students will examine how AI tools, such as ChatGPT and other
generative AI platforms, are revolutionizing project planning, execution, and control processes. The course covers AI-driven
approaches to both traditional predictive and agile project management methodologies, emphasizing practical applications of AI
for communication enhancement, risk management, decision-making, and project forecasting. Students will gain experience in using
AI to enhance project lifecycle management while understanding the limitations and best practices for AI adoption."</em></p>
<p>Its prerequisite is <code>CIS2513</code> with a C or higher. Palm Beach State also carries
<a href="/courses/CAI2057">CAI2057 Quality Systems for Project Managers</a> under the same prefix.</p>""")
H.append("<h2>Learning Outcomes</h2>\n<h3>Required Outcomes</h3>\n" + ul([
    "Use generative AI tools to support project planning, execution and control.",
    "Apply AI-driven approaches within predictive (traditional) and agile project-management methods.",
    "Use AI to improve project communication, risk management, decision-making and forecasting.",
    "Explain the limitations of AI tools in project management and the best practices for adopting them.",
]) + "\n<h3>Optional Outcomes</h3>\n" + ul([
    "Commonly covered: relate AI-assisted practice to the project-management body of knowledge used in professional certification.",
    "Commonly covered: evaluate AI-generated schedules, estimates and risk registers against project data.",
]))
H.append("<h2>Major Topics</h2>\n<h3>Required Topics</h3>\n" + ul([
    "Generative AI tools in project management.",
    "Planning, execution and control with AI support.",
    "Predictive and agile methodologies.",
    "Communication, risk management, decision-making and forecasting.",
    "Limitations and best practices for adopting AI.",
]) + "\n<h3>Optional Topics</h3>\n" + ul([
    "Commonly covered: data privacy and confidentiality when project information is given to an AI service.",
]))
H.append("""<h2>Where to Learn More</h2>
<ul>
<li>Palm Beach State's catalogue entry: <a href="https://palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/cai-computers/2000/cai2702/">CAI2702 AI-Enhanced Project Management</a>.</li>
<li>Related Florida courses: <a href="/courses/CIS2513">CIS2513</a> (the prerequisite) and <a href="/courses/CAI2057">CAI2057 Quality Systems for Project Managers</a> (Palm Beach State).</li>
<li>The """ + NIST + """, for judging the risks of adopting an AI tool.</li>
</ul>""")
H.append("""<h2>Special Information</h2>
<h3>Offering Notes</h3>
<p>One carrier: Palm Beach State College, at 3 credits, effective August 2026. No contact hours are published; the guide's 45 is
the Florida convention for a 3-credit lecture course.</p>""")
H.append(AI_NOTE % "The course is about using AI tools on project work, so the main caution is the one Palm Beach State names: "
         "their limitations. A generated schedule or risk register can look complete while resting on invented durations "
         "or missing the project's real constraints; check it against the project's own data.")
save('CAI2702', 'AI-Enhanced Project Management', '\n'.join(H), 3, 45,
     "CIS2513 with a grade of C or higher (Palm Beach State College, the only carrier).")

# ---------------------------------------------------------------- CAI4805
H = []
H.append("<h2>Course Description</h2>\n" + box('Daytona State College', 'CAI4805', 'a one-paragraph description') + """
<p><strong>CAI4805 Artificial Intelligence Implementation and Maintenance</strong> is an upper-division course at Daytona State
College, in its 2026-27 catalogue, at 3 credits, offered in spring. Its statewide title is <em>Artificial Intelligence for
Data</em>; Daytona State's own title and description are different from that, and the description reads as a course on AI in
business and IT management: <em>"Students will learn the key elements of artificial intelligence and its applications in a
business or information technology management environment. Concepts and practices on how to structure business questions as
artificial intelligence projects will be emphasized. Students will learn the different types of artificial intelligence and
machine learning models, what kind of business problem solutions they can support, and what kind of opportunities they can
uncover. Students will also demonstrate critical thinking to identify correct application of artificial intelligence to business
problems."</em></p>
<p>It requires <code>CAP3744</code> as a prerequisite or corequisite. Broward College carries the related
<a href="/courses/CAI4805C">CAI4805C Artificial Intelligence for Data</a> at 4 credits.</p>""")
H.append("<h2>Learning Outcomes</h2>\n<h3>Required Outcomes</h3>\n" + ul([
    "Explain the key elements of artificial intelligence and its applications in business and IT management.",
    "Structure a business question as an artificial-intelligence project.",
    "Distinguish the main types of AI and machine-learning models and the business problems each can support.",
    "Identify opportunities AI can uncover, and judge when AI is and is not a correct solution to a business problem.",
]) + "\n<h3>Optional Outcomes</h3>\n" + ul([
    "Commonly covered, from the title: plan the implementation of an AI solution and its maintenance after deployment (monitoring, retraining, updating).",
]))
H.append("<h2>Major Topics</h2>\n<h3>Required Topics</h3>\n" + ul([
    "AI in business and IT management.",
    "Framing business questions as AI projects.",
    "Types of AI and machine-learning models and what they support.",
    "Critical evaluation of AI applications to business problems.",
]) + "\n<h3>Optional Topics</h3>\n" + ul([
    "Commonly covered, from the title: implementation, monitoring and maintenance of AI systems.",
]))
H.append("""<h2>Where to Learn More</h2>
<ul>
<li>Daytona State's catalogue entry: <a href="https://daytonastate.smartcatalogiq.com/en/2026-2027/college-catalog/course-descriptions/cai-computing-artificial-intel/4000/cai4805">CAI4805 Artificial Intelligence Implementation and Maintenance</a>.</li>
<li>Related Florida courses: <a href="/courses/CAP3744">CAP3744</a> (the prerequisite), <a href="/courses/CAI4805C">CAI4805C Artificial Intelligence for Data</a> (Broward), <a href="/courses/CAI4824C">CAI4824C Artificial Intelligence for Business</a> (Broward) and <a href="/courses/CAI2800">CAI2800 Artificial Intelligence for Business Solutions</a> (Hillsborough, Lake-Sumter).</li>
<li>The """ + NIST + """, a reference for managing an AI system's risks through its life.</li>
</ul>""")
H.append("""<h2>Special Information</h2>
<h3>Title and description</h3>
<p>The statewide title (<em>AI for Data</em>), Daytona State's title (<em>Implementation and Maintenance</em>) and Daytona State's
description (AI for business problems) point in three directions. Follow the description and the syllabus, and keep the syllabus:
a receiving institution matching on the number will see <em>AI for Data</em>.</p>
<h3>Offering Notes</h3>
<p>One carrier of the bare number: Daytona State College, at 3 credits. No contact hours are published; the guide's 45 is the
Florida convention for a 3-credit lecture course.</p>""")
save('CAI4805', 'Artificial Intelligence Implementation and Maintenance', '\n'.join(H), 3, 45,
     "CAP3744, as a prerequisite or corequisite (Daytona State College, the only carrier). Offered in spring.")

# ---------------------------------------------------------------- CAI4824C
H = []
H.append("<h2>Course Description</h2>\n" + box('Broward College', 'CAI4824C', 'no description that could be read for this guide: the statewide record gives the title and 4 credits') + """
<p><strong>CAI4824C Artificial Intelligence for Business</strong> is an upper-division combined lecture and laboratory course
carried by Broward College at 4 credits; its statewide record dates from August 2023. Broward also carries
<a href="/courses/CAI4805C">CAI4805C Artificial Intelligence for Data</a> (4 credits) under the same prefix.</p>
<p>A course of this title commonly teaches how AI and machine learning are applied to business problems: framing a business
question as an AI project, choosing a kind of model, working with business data, and judging the results, costs and risks of
adopting AI. Everything below beyond the title is what such a course commonly covers, not Broward's syllabus.</p>""")
H.append("<h2>Learning Outcomes</h2>\n<h3>Required Outcomes</h3>\n" + ul([
    "Describe applications of artificial intelligence in business.",
]) + "\n<h3>Optional Outcomes</h3>\n" + ul([
    "Commonly covered: frame a business question as an AI or machine-learning project.",
    "Commonly covered: build or configure a model on business data in a hands-on laboratory and evaluate it.",
    "Commonly covered: assess the costs, risks and ethical issues of adopting AI in an organisation.",
]))
H.append("<h2>Major Topics</h2>\n<h3>Required Topics</h3>\n" + ul([
    "Artificial intelligence in business.",
]) + "\n<h3>Optional Topics</h3>\n" + ul([
    "Commonly covered: machine-learning models for business data; analytics tools; AI strategy and governance; responsible AI.",
]))
H.append("""<h2>Where to Learn More</h2>
<ul>
<li>Broward College's catalogue: <a href="https://catalog.broward.edu/">catalog.broward.edu</a>.</li>
<li>Related Florida courses with published descriptions: <a href="/courses/CAI4805">CAI4805</a> (Daytona State, AI for business problems), <a href="/courses/CAI2800">CAI2800 Artificial Intelligence for Business Solutions</a> (Hillsborough, Lake-Sumter) and <a href="/courses/CAI4805C">CAI4805C</a> (Broward).</li>
<li>The """ + NIST + """.</li>
</ul>""")
H.append("""<h2>Special Information</h2>
<h3>Offering Notes</h3>
<p>One carrier: Broward College, at 4 credits. No contact hours are published; the guide's 60 is derived at 15 hours per credit,
and a combined course's laboratory may add more. The course was not found in Broward's online catalogue search (which returned
no result for any course tried), so confirm with Broward that it is currently taught.</p>""")
save('CAI4824C', 'Artificial Intelligence for Business', '\n'.join(H), 4, 60,
     "Not published in a source read for this guide (Broward College, the only carrier); upper-division, so expect a "
     "bachelor's-programme prerequisite. Ask the college.")
