# -*- coding: utf-8 -*-
"""Batch 285: build the CAI1001, CAI1001C, CAI2220, CAI2300, CAI2840 and CAI2840C guide drafts.

    python scratchpad/b285_build.py        (run from Tools/)

Sources read this batch (2026-12-09):
  - SCNS flat file (scratchpad/b285/carr.py): carriers, titles, credits, effective dates.
      CAI1001 (statewide ARTIFICIAL INTELLIGENCE (AI) THINKING): EFSC 3, FSCJ 3 (Introduction to AI), FSWSC 3 (eff 2026-08),
        NWFSC 3, PBSC 3, PHSC 3 (Introduction to AI; status P, eff 2026-12-14), SCF 3 (eff 2026-08).
      CAI1001C: BC, FGC (eff 2026-08), MDC, PESC, SSCF, TSC, all 3. Private Doral and Keiser not listed.
      CAI2220 (statewide INTRODUCTION TO PROMPT ENGINEERING FOR AI): LSSC 3 (Intro to Generative AI Prompt Engineering), PBSC 3.
      CAI2300 (INTRODUCTION TO NLP): FGC (eff 2026-08), HC, LSSC, NWFSC, PBSC, VC, all 3. CAI2300C: BC, EFSC, FSCJ, MDC, PESC 3; TSC 4.
      CAI2840 (INTRODUCTION TO COMPUTER VISION): FGC (eff 2026-08), LSSC, PBSC, all 3.
      CAI2840C: BC, EFSC, FSCJ, MDC, PESC 3; TSC 4.
  - FSCJ Coursedog cache: CAI1001 45 contact hours, no prerequisite, C or better; CAI2300C/CAI2840C 60 contact hours
    (Lecture/Laboratory Combination), prerequisite CAI2100C (course group 1223951).
  - NWFSC Coursedog cache (eff 2026-08-17): CAI1001 and CAI2300 descriptions, 3 lecture / 0 lab, Spring Summer Fall.
  - MDC competencies PDFs (Fall 2025): CAI1001C (7 competencies), CAI2300C, CAI2840C (prerequisite CAI2100C, COP1047C recommended).
  - Palm Beach State smartcatalogiq 2026-2027 (palmbeachstate.smartcatalogiq.com .../cai-computers/<level>/<id>/): CAI1001 (AA),
    CAI2220 (prereq CAI1001 C), CAI2300 and CAI2840 (prereq CAP2751 C).
  - Lake-Sumter courseleaf CAI page: CAI2220, CAI2300, CAI2840 (CAI1000, may be a corequisite).
  - Valencia CAI page: CAI 2300 Introduction to Practical NLP, 3/3/0, prereq CAI 2000 and COP 1000 (C).
  - Seminole State catalogue cai1001c: description, Fall Spring Summer, Spring 2027 section online, zero textbook cost.
  - Outside links read: Hugging Face LLM Course, Stanford CS224N, NLTK Book, Stanford CS231n, OpenCV tutorials,
    Claude prompt engineering overview, Prompt Engineering Guide (promptingguide.ai). Reused from batches 282-283 (read the
    same day): Elements of AI, NIST AI RMF, Google MLCC, O*NET 15-2051.00.
"""
import io
import json
import os

LI = '<li class="list-group-item">'


def ul(items):
    return '<ul class="list-group list-group-flush">\n' + '\n'.join(LI + i + '</li>' for i in items) + '\n</ul>'


def table(rows, hours=True):
    head = '<tr><th>Institution</th><th>Its title</th><th>Credits</th>' + ('<th>Contact hours</th>' if hours else '') + '</tr>'
    body = '\n'.join('<tr>' + ''.join('<td>' + c + '</td>' for c in (r if hours else r[:3])) + '</tr>' for r in rows)
    return '<table class="table table-sm">\n<thead>' + head + '</thead>\n<tbody>\n' + body + '\n</tbody></table>'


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
         'free lessons on the machine-learning ideas these courses build on')
ONET = '<a href="https://www.onetonline.org/link/summary/15-2051.00">15-2051.00 Data Scientists</a>'
HF = ('<a href="https://huggingface.co/learn/llm-course/chapter1/1">Hugging Face LLM Course</a>: free lessons on transformer '
      'language models and the Hugging Face libraries')
CS224N = ('<a href="https://web.stanford.edu/class/cs224n/">Stanford CS224N, Natural Language Processing with Deep Learning</a>: '
          'a university course with public lecture materials (a similar course at a higher level, not an equivalent for transfer)')
NLTK = ('<a href="https://www.nltk.org/book/">Natural Language Processing with Python</a> (the NLTK book, Bird, Klein and Loper), '
        'free online and updated for Python 3')
CS231N = ('<a href="https://cs231n.stanford.edu/">Stanford CS231n, Deep Learning for Computer Vision</a>: a university course with '
          'public notes and assignments (a similar course at a higher level, not an equivalent for transfer)')
OPENCV = '<a href="https://docs.opencv.org/4.x/d9/df8/tutorial_root.html">OpenCV tutorials</a>: the official tutorials for the open-source computer-vision library'
CLAUDEPE = ('<a href="https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview">Claude prompt engineering '
            'overview</a>: a model vendor\'s own guide to writing and testing prompts')
PEG = ('<a href="https://www.promptingguide.ai/">Prompt Engineering Guide</a>: a free, vendor-neutral collection of prompting '
       'techniques with references to the research papers behind them')


# =========================================================== CAI1001 / CAI1001C
def ai_thinking(cid):
    lecture = cid == 'CAI1001'
    twin = 'CAI1001C' if lecture else 'CAI1001'
    H = []
    if lecture:
        intro = ("""<p><strong>CAI1001 Artificial Intelligence (AI) Thinking</strong> is a first course in artificial intelligence: a survey
of what AI is, how machine learning works, what data it needs, where it is used and what ethical questions it raises. It is
the course Florida's state colleges most often put at the start of their AI associate degrees and certificates, and it is new:
the earliest carrier record is Northwest Florida State's (December 2023).</p>
<p><strong>Seven Florida public institutions carry the lecture number</strong>, all at 3 credits: Eastern Florida State College,
Florida State College at Jacksonville, Florida SouthWestern State College (from August 2026), Northwest Florida State College,
Palm Beach State College, Pasco-Hernando State College (pending in the state system, effective December 2026) and the State
College of Florida, Manatee-Sarasota (from August 2026). <strong>Six more carry the same course as
<a href="/courses/CAI1001C">CAI1001C</a></strong>, the combined lecture-and-laboratory form, also at 3 credits.</p>""")
    else:
        intro = ("""<p><strong>CAI1001C Artificial Intelligence (AI) Thinking</strong> is a first course in artificial intelligence: a survey
of what AI is, how machine learning works, what data it needs, where it is used and what ethical questions it raises. The
<code>C</code> marks a combined lecture-and-laboratory course, and the published competencies include hands-on work in Python.
It is new: the earliest carrier record is Miami Dade College's (May 2023).</p>
<p><strong>Six Florida public institutions carry it</strong>, all at 3 credits: Broward College, Florida Gateway College (from
August 2026), Miami Dade College, Pensacola State College, Seminole State College and Tallahassee State College. Seven more carry
the same course on the lecture number <a href="/courses/CAI1001">CAI1001</a>, also at 3 credits.</p>""")
    H.append("<h2>Course Description</h2>\n" + intro + """
<p>The descriptions read agree closely, and most colleges use the same words:</p>
<ul>
<li><strong>Miami Dade College</strong> (CAI1001C; the same text at Seminole State, and at Palm Beach State on CAI1001): <em>"A survey
of artificial intelligence (AI) where students explore different technologies utilizing concepts and skills widely accepted for
AI and digital competency. Classification algorithms, supervised vs. unsupervised learning, data preparation, and training/using
learning models for predictions are presented."</em> Miami Dade adds that CGS1060C and MAT1033 are recommended but not required.</li>
<li><strong>Florida State College at Jacksonville</strong> (CAI1001, titled <em>Introduction to Artificial Intelligence</em>): the
same survey, listing classification algorithms, supervised versus unsupervised learning, data preparation and training and using
learning models for predictions.</li>
<li><strong>Northwest Florida State College</strong> (CAI1001): a fuller description built on the <em>"Five Big Ideas in AI:
Perception, Representation &amp; Reasoning, Machine Learning, Human AI Interaction, Societal impacts of AI"</em>, with practical
experience in AI system design, deployment and evaluation, creating and curating data sets, computer programming, machine
learning algorithms, ethical and responsible development, and <em>"specialized programming skills involving advanced mathematical
calculations and statistics."</em></li>
</ul>
<p>So the course is a survey with practice: no programming is required to enter it, but at several colleges students build
simple models in Python before the end. Miami Dade's competency list is the most detailed published outline and is the basis of
the outcomes below.</p>""")
    H.append("<h2>Learning Outcomes</h2>\n<h3>Required Outcomes</h3>\n" + ul([
        "Describe the field of artificial intelligence and machine learning, its history and its main applications.",
        "Distinguish supervised from unsupervised learning, and explain what classification is and how a model is trained and then used to make predictions.",
        "Describe data, its sources, acquisition, preparation, visualisation and transformation, and use a prepared data set to train a learning model.",
        "Explain ethical and legal issues in computing and AI, including algorithmic privacy and fairness, at the stages of developing, deploying and running a system.",
        "Explain the AI project cycle, from defining a problem to evaluating a deployed system.",
    ]) + "\n<h3>Optional Outcomes</h3>\n" + ul([
        "Describe classification algorithms (linear classifiers, support vector machines, k-nearest neighbours, decision trees, neural networks) and reproduce several of them in Python (Miami Dade).",
        "Explain computer vision and facial recognition, natural language processing (with a simple chatbot built in Python) and robotic sensing, navigation and reinforcement learning (Miami Dade).",
        "Research enterprise applications of AI and implementation readiness: computing scale, technical trade-offs and data pipelines (Miami Dade).",
        "Use the \"Five Big Ideas in AI\" as a framework, and design, deploy and evaluate a small AI system responsibly (Northwest Florida State).",
        "Describe digital literacy and digital collaboration skills, and curate information from data sources such as the Internet of Things (Miami Dade).",
    ]))
    H.append("<h2>Major Topics</h2>\n<h3>Required Topics</h3>\n" + ul([
        "What AI is: definitions, history and the main families of techniques.",
        "Machine learning: supervised and unsupervised learning, classification, training and prediction.",
        "Data: sources, preparation, visualisation and its effect on a model.",
        "Applications of AI across industries.",
        "Ethics: privacy, fairness and bias, accountability, responsible development.",
    ]) + "\n<h3>Optional Topics</h3>\n" + ul([
        "Python exercises that reproduce simple classifiers and a chatbot.",
        "Computer vision, natural language processing and robotics as areas of the field.",
        "The Five Big Ideas in AI; human-AI interaction.",
        "Enterprise adoption: scalability, trade-offs and data pipelines.",
    ]))
    H.append("""<h2>Resources &amp; Tools</h2>
<ul>
<li>Python in a notebook environment (Jupyter or Google Colab) where the course includes programming; colleges also use no-code
machine-learning tools and widely available AI assistants.</li>
<li>Low-cost or free materials are common: Seminole State's online section, for example, lists its required textbooks as provided at
no cost.</li>
<li>""" + EOAI + """.</li>
<li>""" + GMLCC + """.</li>
<li>The """ + NIST + """, for the ethics part of the course.</li>
</ul>""")
    H.append("""<h2>Career Pathways</h2>
<ul>
<li>The course is the first step of the colleges' AI sequences. At Florida State College at Jacksonville, Miami Dade and Palm Beach
State it leads to machine learning (<a href="/courses/CAI2100C">CAI2100C</a> / <a href="/courses/CAI2100">CAI2100</a>) and then to
natural language processing (<a href="/courses/CAI2300">CAI2300</a> / <a href="/courses/CAI2300C">CAI2300C</a>), computer vision
(<a href="/courses/CAI2840">CAI2840</a> / <a href="/courses/CAI2840C">CAI2840C</a>) and prompt engineering
(<a href="/courses/CAI2220">CAI2220</a>, which requires CAI1001 at Palm Beach State).</li>
<li>Those A.S. programmes and certificates prepare students for entry-level AI, data and technician roles; the university route
leads toward data science and software roles (O*NET """ + ONET + """).</li>
<li>For students in other fields, a working understanding of AI is increasingly expected in business, health care, education and
government.</li>
</ul>""")
    H.append("""<h2>Where to Learn More</h2>
<ul>
<li>Miami Dade College's course competencies: <a href="https://www.mdc.edu/asa/documents/competencies/pdf/CAI1001C%20Artificial%20Intelligence%20(AI)%20Thinking.pdf">CAI1001C Artificial Intelligence (AI) Thinking</a> (PDF, updated Fall 2025).</li>
<li>Seminole State College's catalogue entry: <a href="https://www.seminolestate.edu/catalog/courses/cai1001c">CAI1001C Artificial Intelligence (AI) Thinking</a>.</li>
<li>Palm Beach State College's catalogue entry: <a href="https://palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/cai-computers/1000/cai1001/">CAI1001 Artificial Intelligence (AI) Thinking</a>.</li>
<li>The same subject in Florida under other numbers: <a href="/courses/""" + twin + '">' + twin + """</a> (the same course in its other packaging),
<a href="/courses/CAI1000">CAI1000 Introduction to Artificial Intelligence</a> (six institutions), <a href="/courses/CAI2000">CAI2000</a>
(Hillsborough, Valencia) and the general-education <a href="/courses/CAI2004">CAI2004 AI Literacy</a> (UWF). Note that
<a href="/courses/CAI2001">CAI2001</a> carries the statewide title <em>AI Thinking</em> too, but no college teaches this course
on it.</li>
<li>""" + EOAI + """.</li>
</ul>""")
    rows_l = [
        ['Eastern Florida State College', 'Artificial Intelligence Thinking', '3', 'not published'],
        ['Florida State College at Jacksonville', 'Introduction to Artificial Intelligence', '3', '<strong>45</strong> (lecture)'],
        ['Florida SouthWestern State College (from Aug. 2026)', 'Artificial Intelligence (AI) Thinking', '3', 'not published'],
        ['Northwest Florida State College', 'Artificial Intelligence (AI) Thinking', '3', '3 a week lecture, 0 laboratory'],
        ['Palm Beach State College', 'Artificial Intelligence (AI) Thinking', '3', 'not published'],
        ['Pasco-Hernando State College (pending, from Dec. 2026)', 'Introduction to Artificial Intelligence', '3', 'not published'],
        ['State College of Florida, Manatee-Sarasota (from Aug. 2026)', 'Artificial Intelligence (AI) Thinking', '3', 'not published'],
    ]
    rows_c = [
        ['Broward College', 'Artificial Intelligence (AI) Thinking', '3', 'not published'],
        ['Florida Gateway College (from Aug. 2026)', 'Artificial Intelligence (AI) Thinking', '3', 'not published'],
        ['Miami Dade College', 'Artificial Intelligence (AI) Thinking', '3', 'not published'],
        ['Pensacola State College', 'Artificial Intelligence (AI) Thinking', '3', 'not published'],
        ['Seminole State College', 'Artificial Intelligence (AI) Thinking', '3', 'not published'],
        ['Tallahassee State College', 'Artificial Intelligence (AI) Thinking', '3', 'not published'],
    ]
    if lecture:
        offer = ("<h3>Offering Notes</h3>\n<p><strong>CAI1001</strong> (this number):</p>\n" + table(rows_l) +
                 "\n<p><strong>CAI1001C</strong> (the combined form): Broward, Florida Gateway, Miami Dade, Pensacola State, Seminole "
                 "State and Tallahassee State, all at 3 credits.</p>\n<p>Every public carrier of either number gives it 3 credits. "
                 "The guide's 45 hours is Florida State College at Jacksonville's published figure, and Northwest Florida State's "
                 "3 lecture hours a week with no laboratory agrees.</p>")
    else:
        offer = ("<h3>Offering Notes</h3>\n<p><strong>CAI1001C</strong> (this number):</p>\n" + table(rows_c) +
                 "\n<p><strong>CAI1001</strong> (the lecture form): Eastern Florida, Florida State College at Jacksonville, Florida "
                 "SouthWestern, Northwest Florida State, Palm Beach State, Pasco-Hernando and the State College of Florida, all at 3 "
                 "credits.</p>\n<p>No college carrying the <code>C</code> form publishes contact hours. The guide's 60 hours is derived "
                 "from the Florida convention for a 3-credit combined lecture-and-laboratory course, which is what Florida State College "
                 "at Jacksonville publishes for its other <code>C</code> courses in this prefix (CAI2300C, CAI2840C). The lecture form "
                 "runs 45 hours at the same 3 credits.</p>")
    H.append("<h2>Special Information</h2>\n" + offer + """
<h3>Two packagings of one course</h3>
<p>The lecture number <code>CAI1001</code> and the combined number <code>CAI1001C</code> carry the same statewide title, the same
description and the same 3 credits; no college carries both. They are two ways of scheduling one course, and either completes it
for transfer. The practical difference is time in class: the <code>C</code> form usually builds laboratory time into the week.</p>
<h3>Prerequisites</h3>
<p>None published (Florida State College at Jacksonville states "None"; Miami Dade recommends, but does not require, CGS1060C
computer literacy and MAT1033 Intermediate Algebra). Florida State College at Jacksonville requires a grade of C or better to
complete it, which matters because it is the prerequisite for the next courses in the sequence.</p>
<h3>One title, several numbers</h3>
<p>The first AI course in Florida runs under several numbers. <a href="/courses/CAI1000">CAI1000</a> and
<a href="/courses/CAI2000">CAI2000</a> carry the statewide title <em>Introduction to Artificial Intelligence</em>, which is also
what Florida State College at Jacksonville and Pasco-Hernando call their CAI1001; and <a href="/courses/CAI2001">CAI2001</a> carries
this course's statewide title, <em>AI Thinking</em>, while the colleges that teach it use it for other courses. Credit moves between
Florida public institutions, but a receiving college names its own number as the prerequisite for its next AI course, so a student
moving mid-sequence should ask the receiving college to confirm that their first AI course counts.</p>
<h3>General education</h3>
<p>Palm Beach State's catalogue tags this course <em>(AA)</em>, where its other CAI courses are tagged <em>(AS)</em>, so it is
available to associate in arts students there. Whether it meets a general-education requirement is set by each institution; check
the catalogue before counting on it.</p>""")
    H.append("""<h2>AI Integration (Optional)</h2>
<p>A first AI course is one where students are expected to use AI tools, and to use them critically. The course's own subject is the
best guide to how: a chat model will produce a fluent definition of supervised learning or a tidy list of "ethical issues" on
request, and it will also invent sources, state contested claims as settled and describe its own abilities inaccurately. Check its
output against a source, notice what it leaves out, and ask what data shaped it. Where the course has Python exercises, an assistant
can write the code for a classifier in seconds; the point of the exercise is to understand what the code does to the data, so run
it, change it and be able to explain each step. Follow your instructor's policy on AI-assisted work, say when you used a tool, and
do not paste personal or confidential information into a third-party service.</p>""")
    if lecture:
        pre = ("None published (FSCJ states none); written for beginners. Miami Dade recommends, but does not require, CGS1060C and "
               "MAT1033 for the same course. FSCJ requires a C or better to complete it, and it is the prerequisite for the colleges' "
               "next AI courses. The same course runs as CAI1001C (combined lecture and laboratory, 3 credits) at six other colleges; "
               "either packaging completes it.")
    else:
        pre = ("None published; written for beginners. Miami Dade recommends, but does not require, CGS1060C and MAT1033. Expect "
               "laboratory work in Python. The same course runs as CAI1001 (lecture, 3 credits) at seven other colleges; either "
               "packaging completes it, and it is the prerequisite for the colleges' next AI courses.")
    save(cid, 'Artificial Intelligence (AI) Thinking', '\n'.join(H), 3, 45 if lecture else 60, pre)


ai_thinking('CAI1001')
ai_thinking('CAI1001C')

# =========================================================== CAI2220
H = []
H.append("""<h2>Course Description</h2>
<p><strong>CAI2220 Introduction to Prompt Engineering for Artificial Intelligence (AI)</strong> teaches students to write, test and
improve the instructions ("prompts") given to large language models (LLMs) such as ChatGPT, Claude, Gemini, Copilot and Llama,
using techniques that apply to any model rather than to one product.</p>
<p><strong>Two Florida public institutions carry it</strong>, both at 3 credits: <strong>Lake-Sumter State College</strong>, as
<em>Introduction to Generative AI Prompt Engineering</em>, and <strong>Palm Beach State College</strong>, under the statewide title.
Both descriptions are nearly the same text:</p>
<ul>
<li><strong>Palm Beach State College</strong>: <em>"This course provides the student with a strong understanding of the core concepts
and methodologies that apply to any large language model (LLM), including but not limited to ChatGPT, Claude, BARD, and LlaMA. The
students will develop and evaluate LLM prompts using advanced prompt techniques and current best practices."</em></li>
<li><strong>Lake-Sumter State College</strong>: the same course, naming <em>"OpenAI ChatGPT, Google Gemini, and Microsoft Copilot"</em>
as its examples.</li>
</ul>
<p>With two carriers and a short shared description, the outcomes below that go beyond it are what a course of this kind commonly
covers, and are marked as such. The field changes quickly: the products named in the descriptions are renamed or replaced within
a year or two, which is why both colleges stress methods that work across models.</p>""")
H.append("<h2>Learning Outcomes</h2>\n<h3>Required Outcomes</h3>\n" + ul([
    "Explain, at a conceptual level, how a large language model produces text, and why that explains both its usefulness and its typical errors.",
    "Write clear prompts that state the task, the context, the format of the answer and the constraints.",
    "Apply advanced prompting techniques, such as giving examples (few-shot prompting), asking for step-by-step reasoning, assigning a role and breaking a task into a chain of prompts.",
    "Evaluate prompts and their outputs against stated criteria, and revise them systematically rather than by trial and error.",
    "Apply current best practices that hold across different LLMs.",
]) + "\n<h3>Optional Outcomes</h3>\n" + ul([
    "Commonly covered: recognise and reduce fabricated facts (\"hallucinations\"), for example by supplying source material and asking the model to cite it.",
    "Commonly covered: recognise prompt injection and the risks of putting confidential data into a prompt.",
    "Commonly covered: use model settings such as temperature and system instructions, and compare the same prompt across models.",
    "Commonly covered: build a reusable prompt template or a small prompt-based tool for a workplace task.",
]))
H.append("<h2>Major Topics</h2>\n<h3>Required Topics</h3>\n" + ul([
    "What large language models are and how they generate text.",
    "The parts of a good prompt: instruction, context, examples, output format, constraints.",
    "Prompting techniques: zero-shot and few-shot prompting, step-by-step reasoning, roles, prompt chaining.",
    "Testing and evaluating prompts; iterating toward a reliable result.",
]) + "\n<h3>Optional Topics</h3>\n" + ul([
    "Commonly covered: hallucination, bias and verification of outputs.",
    "Commonly covered: security and privacy (prompt injection, data leakage) and responsible use.",
    "Commonly covered: retrieval of source documents to ground answers; model settings; image-generation prompts.",
    "Commonly covered: applications in writing, coding, data analysis and customer service.",
]))
H.append("""<h2>Resources &amp; Tools</h2>
<ul>
<li>Access to one or more current LLMs (free tiers are often enough); the course compares models rather than teaching one.</li>
<li>""" + PEG + """.</li>
<li>""" + CLAUDEPE + """; OpenAI and Google publish similar guides for their own models.</li>
<li>The """ + NIST + """.</li>
</ul>""")
H.append("""<h2>Career Pathways</h2>
<ul>
<li>Both colleges place the course in their A.S. AI sequences; at Palm Beach State it follows <a href="/courses/CAI1001">CAI1001
Artificial Intelligence (AI) Thinking</a>.</li>
<li>"Prompt engineer" appears as a job title, but the skill is far more often part of another job: software development, data
analysis, marketing and communications, customer support, and instructional design all now ask for it. Treat the course as a skill
that makes other work faster, not as a career by itself.</li>
<li>Students continuing in AI move toward data and AI technician roles after an A.S., or data science and software roles after a
bachelor's degree (O*NET """ + ONET + """).</li>
</ul>""")
H.append("""<h2>Where to Learn More</h2>
<ul>
<li>Palm Beach State College's catalogue entry: <a href="https://palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/cai-computers/2000/cai2220/">CAI2220 Introduction to Prompt Engineering for Artificial Intelligence</a>.</li>
<li>Lake-Sumter State College's CAI courses: <a href="https://lssc-public.courseleaf.com/courses/cai/">Lake-Sumter catalogue, CAI</a>.</li>
<li>Related Florida courses: <a href="/courses/CAI2001">CAI2001</a> (at USF, applied LLM applications), <a href="/courses/CAI2300">CAI2300
Introduction to Natural Language Processing</a> (how language models are built) and <a href="/courses/CAI1001">CAI1001</a>
(the first course in the sequence).</li>
<li>""" + PEG + """.</li>
<li>""" + HF + """, for students who want to see what is underneath the prompt.</li>
</ul>""")
H.append("""<h2>Special Information</h2>
<h3>Offering Notes</h3>
""" + table([
    ['Lake-Sumter State College', 'Introduction to Generative AI Prompt Engineering', '3', 'not published'],
    ['Palm Beach State College', 'Introduction to Prompt Engineering for Artificial Intelligence (AI)', '3', 'not published'],
]) + """
<p>Both carry it at 3 credits. Neither publishes contact hours; the guide's 45 hours is the Florida convention for a 3-credit lecture
course.</p>
<h3>Prerequisites</h3>
<p>Palm Beach State requires <a href="/courses/CAI1001">CAI1001</a> with a grade of C or higher. Lake-Sumter lists no prerequisite
for this course (its other AI courses ask for CAI 1000, which may be taken at the same time). A student moving between the two
should expect the other college's prerequisite to be checked.</p>
<h3>A course that dates quickly</h3>
<p>The model names in both descriptions (BARD is now Gemini) show how fast the subject moves. Ask what models and tools the current
section uses, and expect techniques to matter more than any one product.</p>""")
H.append("""<h2>AI Integration (Optional)</h2>
<p>This course is AI use, so the question is how to use it well. Three habits carry beyond the course. First, test a prompt on several
inputs, including awkward ones, before trusting it; one good answer proves little. Second, verify facts the model states, and supply
the source text when accuracy matters. Third, never paste personal, student or company-confidential information into a public tool,
and learn your employer's policy before using one at work. Your instructor will say how AI-written work is to be credited; record
the prompts you used as part of your submission where asked.</p>""")
save('CAI2220', 'Introduction to Prompt Engineering for Artificial Intelligence (AI)', '\n'.join(H), 3, 45,
     "Palm Beach State: CAI1001 with a C or higher. Lake-Sumter lists none for this course (its other AI courses ask for CAI 1000, "
     "which may be taken at the same time). Both carry it at 3 credits. Expect to use current large language models in class.")

# =========================================================== CAI2300
H = []
H.append("""<h2>Course Description</h2>
<p><strong>CAI2300 Introduction to Natural Language Processing</strong> teaches how computers work with human language: turning text
into data, training models that classify or generate it, and building applications such as sentiment analysis, translation,
question answering and chatbots. It is a second-year course in the colleges' AI associate degrees, taken after a first AI course
and some programming, and it is done in Python.</p>
<p><strong>Six Florida public institutions carry the number</strong>, all at 3 credits: Florida Gateway College (from August 2026),
Hillsborough College, Lake-Sumter State College, Northwest Florida State College, Palm Beach State College and Valencia College.
<strong>Six more carry the combined lecture-and-laboratory form, <a href="/courses/CAI2300C">CAI2300C</a></strong>: Broward,
Eastern Florida, Florida State College at Jacksonville, Miami Dade and Pensacola State at 3 credits, and Tallahassee State at 4.</p>
<p>The descriptions read:</p>
<ul>
<li><strong>Palm Beach State College</strong>: <em>"Students will learn the fundamental concepts of natural language processing (NLP)
and text processing. In addition, the focus will be on the knowledge and skills necessary to create a language recognition
application."</em> (Miami Dade uses the same text for CAI2300C.)</li>
<li><strong>Lake-Sumter State College</strong>: <em>"Master the fundamentals of how computers interpret and manipulate human language.
The course focuses on the knowledge and skills needed to develop language recognition applications, empowering the student to
bridge the gap between humans and machines."</em></li>
<li><strong>Valencia College</strong> (<em>Introduction to Practical Natural Language Processing</em>): <em>"This course introduces
students to the essential concepts and techniques used in NLP. Through applied learning, students will engage in practical
activities ... The course covers real-world applications of NLP, such as translation, question answering, text summarization, and
creating conversational systems."</em></li>
<li><strong>Northwest Florida State College</strong> (<em>Artificial Intelligence (AI) Natural Language Processing</em>): continues
the study of programming <em>"employing procedural programming techniques using AI resources"</em>, data acquisition and processing
with AI tools, and <em>"a review of advanced NLP models and architects such as Distibert, Roberta, GPT, BERT, BART."</em></li>
</ul>
<p>Hillsborough's and Florida Gateway's descriptions were not read; they carry the same number and credits. Miami Dade's competency
list for the <code>C</code> form is the most detailed outline published, and the outcomes below draw on it where the lecture
carriers agree.</p>""")
H.append("<h2>Learning Outcomes</h2>\n<h3>Required Outcomes</h3>\n" + ul([
    "Describe natural language processing, its standard techniques and its main applications.",
    "Process text for analysis: sentence segmentation, tokenisation, lemmatisation and stop-word removal.",
    "Represent text as numbers (bag of words, word vectors) and measure document similarity, for example with cosine similarity.",
    "Train and evaluate machine-learning models that classify text, such as a sentiment classifier.",
    "Build a working language application, such as a chatbot, translator or question-answering tool, in Python.",
]) + "\n<h3>Optional Outcomes</h3>\n" + ul([
    "Explain neural language models: n-gram and sequence models, recurrent networks, LSTMs, transformers and BERT (Miami Dade, Northwest Florida State).",
    "Compare pre-trained transformer models such as BERT, DistilBERT, RoBERTa, GPT and BART, and use zero-, one- and few-shot learning (Miami Dade, Northwest Florida State).",
    "Recognise named entities and implement language detection, transliteration and translation (Miami Dade).",
    "Acquire, store and curate language data sets, including with the NLTK library (Miami Dade).",
    "Deploy a model and evaluate the ethical issues of language models, including bias in training text (Miami Dade).",
]))
H.append("<h2>Major Topics</h2>\n<h3>Required Topics</h3>\n" + ul([
    "What NLP is; its applications in search, translation, assistants and analysis.",
    "Text preprocessing and the NLP data pipeline.",
    "Vectorisation: bag of words, TF-IDF, word embeddings; similarity and distance measures.",
    "Text classification with machine learning; sentiment analysis.",
    "Conversational systems and chatbots.",
]) + "\n<h3>Optional Topics</h3>\n" + ul([
    "Neural language models: RNNs, LSTMs, transformers, attention.",
    "Pre-trained models and fine-tuning; few-shot learning.",
    "Named entity recognition, summarisation, translation, question answering.",
    "Deploying a language model; ethics and bias in language data.",
]))
H.append("""<h2>Resources &amp; Tools</h2>
<ul>
<li>Python with NLTK, spaCy, scikit-learn and the Hugging Face <code>transformers</code> library, usually in Jupyter or Google Colab.</li>
<li>""" + NLTK + """.</li>
<li>""" + HF + """.</li>
<li>""" + CS224N + """.</li>
</ul>""")
H.append("""<h2>Career Pathways</h2>
<ul>
<li>The course belongs to the colleges' A.S. degrees in artificial intelligence, after machine learning; those degrees lead to
entry-level AI, data and software-support roles.</li>
<li>Language-processing skills are used in customer-service automation, document processing in health care, insurance, law and
government, search and recommendation, and the building of LLM-based tools.</li>
<li>With a bachelor's degree the route continues toward data science and machine-learning engineering (O*NET """ + ONET + """).</li>
</ul>""")
H.append("""<h2>Where to Learn More</h2>
<ul>
<li>Palm Beach State College's catalogue entry: <a href="https://palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/cai-computers/2000/cai2300/">CAI2300 Introduction to Natural Language Processing</a>.</li>
<li>Valencia College's CAI courses: <a href="https://catalog.valenciacollege.edu/coursedescriptions/coursesoffered/cai/">Valencia catalogue, CAI</a>; Lake-Sumter's: <a href="https://lssc-public.courseleaf.com/courses/cai/">Lake-Sumter catalogue, CAI</a>.</li>
<li>Miami Dade College's competencies for the combined form: <a href="https://www.mdc.edu/asa/documents/competencies/pdf/CAI2300C%20Introduction%20to%20Natural%20Language%20Processing.pdf">CAI2300C Introduction to Natural Language Processing</a> (PDF, updated Fall 2025).</li>
<li>The same subject in Florida under other numbers: <a href="/courses/CAI2300C">CAI2300C</a> (combined lecture and laboratory, six colleges).</li>
<li>""" + HF + """.</li>
<li>""" + CS224N + """.</li>
</ul>""")
H.append("""<h2>Special Information</h2>
<h3>Offering Notes</h3>
""" + table([
    ['Florida Gateway College (from Aug. 2026)', 'Introduction to Natural Language Processing', '3', 'not published'],
    ['Hillsborough College', 'Natural Language Processing', '3', 'not published'],
    ['Lake-Sumter State College', 'Introduction to Natural Language Processing', '3', 'not published'],
    ['Northwest Florida State College', 'Artificial Intelligence (AI) Natural Language Processing', '3', '3 a week lecture, 0 laboratory'],
    ['Palm Beach State College', 'Introduction to Natural Language Processing', '3', 'not published'],
    ['Valencia College', 'Introduction to Practical Natural Language Processing', '3', '3 a week, 0 laboratory'],
]) + """
<p>All six carry it at 3 credits. The guide's 45 hours is what Valencia's and Northwest Florida State's 3 hours a week with no
laboratory make over a term. The combined form <a href="/courses/CAI2300C">CAI2300C</a> is the same course with laboratory time:
60 contact hours at Florida State College at Jacksonville, and 4 credits at Tallahassee State.</p>
<h3>Prerequisites differ at every college</h3>
<table class="table table-sm">
<thead><tr><th>College</th><th>Prerequisite</th></tr></thead>
<tbody>
<tr><td>Palm Beach State College</td><td>CAP2751 (C or higher)</td></tr>
<tr><td>Lake-Sumter State College</td><td>CAI 1000 (C or higher), which may be taken at the same time</td></tr>
<tr><td>Valencia College</td><td>CAI 2000 and COP 1000 (C or higher)</td></tr>
<tr><td>Northwest Florida State College</td><td>none listed in its course record; its description says it continues the study of programming</td></tr>
<tr><td><em>For comparison, CAI2300C:</em> Florida State College at Jacksonville, Miami Dade</td><td>CAI2100C Machine Learning Foundations (Miami Dade also recommends COP1047C Python)</td></tr>
</tbody></table>
<p>So the course sits at different points in different sequences: after a first AI course at Lake-Sumter, after programming at
Valencia, after a data course at Palm Beach State and after machine learning at the <code>C</code> colleges. Students who arrive
without machine learning should expect to work harder on the model-training part. A student moving between colleges mid-sequence
should ask the receiving college to confirm which of its prerequisites they have met.</p>
<h3>Lecture and combined forms</h3>
<p><code>CAI2300</code> and <code>CAI2300C</code> share the statewide title, and no college carries both; lecture plus laboratory
time is a scheduling choice, and either completes the course for transfer. Tallahassee State's 4-credit <code>C</code> form is the
exception in credit, so a student moving from it carries one more credit than the course requires elsewhere.</p>""")
H.append("""<h2>AI Integration (Optional)</h2>
<p>Natural language processing is the field behind today's chat assistants, so in this course AI tools are both the subject and a
help. An assistant can explain a tokeniser or write a preprocessing function; use it that way, but run the code on real text and
check the output, because generated NLP code often fails quietly on punctuation, other languages or unusual input. The course's own
subject explains the limits: a language model predicts likely text, so it can state a wrong answer fluently, and it reflects the
biases of the text it was trained on. Measuring that, rather than assuming it, is part of what the course teaches. Follow your
instructor's policy on AI-assisted code and say when you used a tool.</p>""")
save('CAI2300', 'Introduction to Natural Language Processing', '\n'.join(H), 3, 45,
     "Differs by college (all C or higher): Palm Beach State CAP2751; Lake-Sumter CAI 1000 (may be taken at the same time); "
     "Valencia CAI 2000 and COP 1000; Northwest Florida State none listed. Python programming is used throughout. The combined "
     "form CAI2300C requires CAI2100C Machine Learning Foundations at FSCJ and Miami Dade. Students moving between colleges should "
     "confirm the receiving college's prerequisite.")


# =========================================================== CAI2840 / CAI2840C
def computer_vision(cid):
    lecture = cid == 'CAI2840'
    H = []
    if lecture:
        intro = """<p><strong>CAI2840 Introduction to Computer Vision</strong> teaches how computers process, analyse and interpret images and
video: image processing, convolutional neural networks (CNNs), and applications such as image classification and object detection,
programmed in Python with open-source and commercial libraries. It is a second-year course in the colleges' AI associate degrees.</p>
<p><strong>Three Florida public institutions carry the lecture number</strong>, all at 3 credits: Florida Gateway College (from August
2026), Lake-Sumter State College and Palm Beach State College. <strong>Six more carry the combined lecture-and-laboratory form,
<a href="/courses/CAI2840C">CAI2840C</a></strong>.</p>"""
    else:
        intro = """<p><strong>CAI2840C Introduction to Computer Vision</strong> teaches how computers process, analyse and interpret images and
video: image processing, convolutional neural networks (CNNs), generative adversarial networks (GANs) and deployment on cloud and edge
devices, programmed in Python with open-source and commercial libraries. The <code>C</code> marks a combined lecture-and-laboratory
course built around hands-on projects. It is a second-year course in the colleges' AI associate degrees.</p>
<p><strong>Six Florida public institutions carry it</strong>: Broward College, Eastern Florida State College, Florida State College at
Jacksonville, Miami Dade College and Pensacola State College at 3 credits, and <strong>Tallahassee State College at 4</strong>. Three
more carry the lecture form, <a href="/courses/CAI2840">CAI2840</a>, at 3 credits.</p>"""
    H.append("<h2>Course Description</h2>\n" + intro + """
<p>The descriptions read:</p>
<ul>
<li><strong>Miami Dade College</strong> (CAI2840C; Palm Beach State uses the same text for CAI2840): <em>"Students will learn
fundamental concepts in Computer Vision (CV) and image processing, including introduction to necessary proprietary and opensource
Python libraries."</em></li>
<li><strong>Florida State College at Jacksonville</strong> (CAI2840C): <em>"This course introduces the fundamental concepts,
techniques, and applications of computer vision. Students will gain an understanding of the process of extracting and analyzing
information from image sources with hands-on projects."</em></li>
<li><strong>Lake-Sumter State College</strong> (CAI2840): <em>"how computers process, analyze, and interpret digital images and
videos ... Topics include Convolutional Neural Networks (CNNs), the workhorses of modern computer vision, and Generative Adversarial
Networks (GANs), AI systems that can not only analyze images but also generate entirely new, realistic ones."</em></li>
</ul>
<p>Miami Dade's seven-part competency list is the most detailed published outline and is the basis of the outcomes below.</p>""")
    H.append("<h2>Learning Outcomes</h2>\n<h3>Required Outcomes</h3>\n" + ul([
        "Define computer vision, trace how the field developed, and describe its applications and societal impact.",
        "Describe the steps of a computer-vision project and the types and sources of image data, and the ethical questions raised in collecting it.",
        "Preprocess image data sets, including segmentation and balancing an imbalanced data set.",
        "Build and tune convolutional neural networks: layers, activation functions and hyperparameters, and compare well-known architectures.",
        "Use pretrained models and transfer learning, and implement computer-vision projects with open-source and commercial Python libraries.",
    ]) + "\n<h3>Optional Outcomes</h3>\n" + ul([
        "Explain how generative adversarial networks work, and develop one end to end, weighing the ethics of generated images (Miami Dade, Lake-Sumter).",
        "Compare the biological visual cortex with a CNN, and apply the mathematics used in vision applications (Miami Dade).",
        "Build solutions with vendors' pretrained models and toolkits, and deploy vision models to the cloud and to edge and IoT devices (Miami Dade).",
        "Discuss advances in the field and its future ethical and computational limits (Miami Dade).",
    ]))
    H.append("<h2>Major Topics</h2>\n<h3>Required Topics</h3>\n" + ul([
        "What computer vision is; applications in health care, manufacturing, transport, security and retail.",
        "Digital images: pixels, colour, filtering, segmentation; image data sets and preprocessing.",
        "Convolutional neural networks: convolution, pooling, activation, training and tuning; standard architectures.",
        "Transfer learning and pretrained models.",
        "Python libraries for vision, such as OpenCV and a deep-learning framework.",
    ]) + "\n<h3>Optional Topics</h3>\n" + ul([
        "Generative adversarial networks and image generation.",
        "Object detection, facial recognition and their ethical and legal questions.",
        "Vendor vision services; edge AI and IoT deployment.",
        "Current advances and limits of the field.",
    ]))
    H.append("""<h2>Resources &amp; Tools</h2>
<ul>
<li>Python with OpenCV, NumPy and a deep-learning framework (TensorFlow/Keras or PyTorch), in Jupyter or Google Colab; a GPU helps and
cloud notebooks provide one.</li>
<li>Vendors' cloud vision services and toolkits, which Miami Dade's competencies include.</li>
<li>""" + OPENCV + """.</li>
<li>""" + CS231N + """.</li>
<li>""" + GMLCC + """.</li>
</ul>""")
    H.append("""<h2>Career Pathways</h2>
<ul>
<li>The course belongs to the colleges' A.S. degrees in artificial intelligence, after machine learning; those degrees lead to
entry-level AI, data and technician roles.</li>
<li>Vision systems are used in manufacturing inspection, medical imaging, agriculture, retail, security and autonomous vehicles and
drones, all of which employ in Florida; technicians who can collect and label image data and run trained models are part of that work.</li>
<li>With a bachelor's degree the route continues toward machine-learning engineering and data science (O*NET """ + ONET + """).</li>
</ul>""")
    H.append("""<h2>Where to Learn More</h2>
<ul>
<li>Miami Dade College's course competencies: <a href="https://www.mdc.edu/asa/documents/competencies/pdf/CAI2840C%20Introduction%20to%20Computer%20Vision.pdf">CAI2840C Introduction to Computer Vision</a> (PDF, updated Fall 2025).</li>
<li>Palm Beach State College's catalogue entry: <a href="https://palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/cai-computers/2000/cai2840/">CAI2840 Introduction to Computer Vision</a>; Lake-Sumter's CAI courses: <a href="https://lssc-public.courseleaf.com/courses/cai/">Lake-Sumter catalogue, CAI</a>.</li>
<li>The same subject in Florida in its other packaging: <a href="/courses/""" + ('CAI2840C">CAI2840C</a> (combined lecture and laboratory, six colleges)' if lecture else 'CAI2840">CAI2840</a> (lecture, three colleges)') + """.</li>
<li>""" + OPENCV + """.</li>
<li>""" + CS231N + """.</li>
</ul>""")
    rows_l = [
        ['Florida Gateway College (from Aug. 2026)', 'Introduction to Computer Vision', '3', 'not published'],
        ['Lake-Sumter State College', 'Introduction to Computer Vision', '3', 'not published'],
        ['Palm Beach State College', 'Introduction to Computer Vision', '3', 'not published'],
    ]
    rows_c = [
        ['Broward College', 'Computer Vision', '3', 'not published'],
        ['Eastern Florida State College', 'Introduction to Computer Vision', '3', 'not published'],
        ['Florida State College at Jacksonville', 'Introduction to Computer Vision', '3', '<strong>60</strong> (lecture/laboratory combination)'],
        ['Miami Dade College', 'Introduction to Computer Vision', '3', 'not published'],
        ['Pensacola State College', 'Introduction to Computer Vision', '3', 'not published'],
        ['Tallahassee State College', 'Introduction to Computer Vision', '<strong>4</strong>', 'not published'],
    ]
    if lecture:
        offer = ("<h3>Offering Notes</h3>\n<p><strong>CAI2840</strong> (this number):</p>\n" + table(rows_l) +
                 "\n<p>All three carry it at 3 credits; none publishes contact hours, and the guide's 45 is the Florida convention for a "
                 "3-credit lecture course. <strong>CAI2840C</strong> is carried by Broward, Eastern Florida, Florida State College at "
                 "Jacksonville, Miami Dade and Pensacola State at 3 credits (60 contact hours at FSCJ) and by Tallahassee State at 4.</p>")
    else:
        offer = ("<h3>Offering Notes</h3>\n<p><strong>CAI2840C</strong> (this number):</p>\n" + table(rows_c) +
                 "\n<p>The guide's 60 hours is Florida State College at Jacksonville's published figure for this course. Tallahassee State "
                 "is the one carrier at 4 credits, so a student moving from it carries one more credit than the course requires elsewhere. "
                 "<strong>CAI2840</strong>, the lecture form, is carried by Florida Gateway, Lake-Sumter and Palm Beach State at 3 credits.</p>")
    H.append("<h2>Special Information</h2>\n" + offer + """
<h3>Prerequisites differ at every college</h3>
<table class="table table-sm">
<thead><tr><th>College</th><th>Number</th><th>Prerequisite</th></tr></thead>
<tbody>
<tr><td>Florida State College at Jacksonville</td><td>CAI2840C</td><td>CAI2100C Machine Learning Foundations; C or better to complete</td></tr>
<tr><td>Miami Dade College</td><td>CAI2840C</td><td>CAI2100C; COP1047C or equivalent Python recommended</td></tr>
<tr><td>Palm Beach State College</td><td>CAI2840</td><td>CAP2751 (C or higher)</td></tr>
<tr><td>Lake-Sumter State College</td><td>CAI2840</td><td>CAI 1000 (C or higher), which may be taken at the same time</td></tr>
</tbody></table>
<p>Students who reach the course without machine learning (as Lake-Sumter allows) should expect to learn how a neural network is
trained here, at speed. A student moving between colleges mid-sequence should ask the receiving college to confirm which of its
prerequisites they have met.</p>
<h3>Lecture and combined forms</h3>
<p><code>CAI2840</code> and <code>CAI2840C</code> share the statewide title, and no college carries both. Lecture plus laboratory time
is a scheduling choice, and either completes the course for transfer.</p>""")
    H.append("""<h2>AI Integration (Optional)</h2>
<p>Computer vision is itself AI, and AI assistants are good at producing the standard code for loading images and training a CNN. Use
that to move faster, but the skill the course builds is judging whether a vision model works: checking it on images it has not seen,
looking at what it gets wrong, and asking whether the training images represent the people and conditions it will meet. Facial
recognition systems have measurably different error rates across groups of people when trained on unbalanced data, which is why the
course spends time on data collection and ethics. Image generators raise their own questions about consent and deception. Follow your
instructor's policy on AI-assisted code and say when you used a tool.</p>""")
    if lecture:
        pre = ("Differs by college (C or higher): Palm Beach State CAP2751; Lake-Sumter CAI 1000 (may be taken at the same time). "
               "Python programming is used throughout. The combined form CAI2840C requires CAI2100C Machine Learning Foundations at "
               "FSCJ and Miami Dade. Students moving between colleges should confirm the receiving college's prerequisite.")
    else:
        pre = ("CAI2100C Machine Learning Foundations (FSCJ, Miami Dade); Miami Dade recommends COP1047C or equivalent Python. FSCJ "
               "requires a C or better to complete it. Tallahassee State carries it at 4 credits, the others at 3. The lecture form "
               "CAI2840 asks for CAP2751 (Palm Beach State) or CAI 1000 (Lake-Sumter). Confirm the receiving college's prerequisite "
               "before moving mid-sequence.")
    save(cid, 'Introduction to Computer Vision', '\n'.join(H), 3, 45 if lecture else 60, pre)


computer_vision('CAI2840')
computer_vision('CAI2840C')
