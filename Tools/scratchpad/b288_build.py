# -*- coding: utf-8 -*-
"""Batch 288: build the CAI2300C, CAI3801, CAI3864, CAI3865, CAI4525C, CAI4714, CAI4854, CAI5731 and CAI5858 guide drafts.

    python scratchpad/b288_build.py        (run from Tools/)

Sources read this batch (2026-12-09):
  - SCNS flat file (scratchpad/b285/carr.py): carriers, titles, credits, effective dates; no clock hours.
      CAI2300C: BC 3 (eff 2025-08-08), EFSC 3 (2026-03-17), FSCJ 3 (2024-08), MDC 3 (2023-05), PESC 3 (2025-08-11), TSC 4 (2024-07-16).
        The lecture form CAI2300 (guide live since batch 285): FGC, HC, LSSC, NWFSC, PBSC, VC, all 3; no college carries both.
      CAI3801: USF only, 3 (eff 2025-08). CAI3864: FIU only, 3 (2025-08). CAI3865: FIU only, 3 (2026-08). CAI4854: FIU only,
        3 (2025-08). CAI5858: FIU only, 3 (no effective date in the flat file; FIU's record 2025-08). CAI4525C: MDC only, 3
        (2023-09); USF has CAI4525 Intelligent Process and Systems Automation pending (status P, eff 2027-08). CAI4714: FSU only,
        3 (2025-08-25). CAI5731: UF only, 2 (2025-08). Related: FIU CNT4149 Deep Learning in ECE, EEL2880 C Programming for
        Embedded Systems; MDC CAI4505C Artificial Intelligence, CAI4510C Machine Intelligence; UF CAI5720, CAI5721, CAI5724,
        CAI5026.
  - Caches (scratchpad/b288/cache.py): FIU Coursedog (CAI3864, CAI3865, CAI4854, CAI5858: descriptions with prerequisites,
    lecture); FSU (CAI4714: description, 3 contact hours, lecture); FSCJ (CAI2300C: description, 60 contact hours,
    lecture/laboratory combination, prerequisite course id 1223951 = CAI2100C, C or better).
  - USF course inventory cloud.usf.edu .../CAI/code/3801 (WebFetch): description (summarised), prerequisites verbatim.
    .../code/4525 returned an application error page.
  - Miami Dade competencies PDF CAI4525C (Fall 2025): description, prerequisites CAI4505C and CAI4510C, five competencies.
  - UF AIBHS M.S. proposal (fora.aa.ufl.edu, PDF): "Biostatistics for AI in Medicine" (2 credits) description, place in the
    sequence (first fall), 30-credit programme, transfer by petition (max 15 credits, grade B or better), delivery modes.
  - Outside links read this run: TinyMLedu (tinyml.seas.harvard.edu), Edge Impulse docs, LiteRT for Microcontrollers
    (developers.google.com), Power Apps overview, Power Automate getting started, UiPath Academy, statlearning.com, OpenIntro
    Statistics, Apache Spark docs, NLTK book, Stanford CS224N, HF LLM Course, Google MLCC, O*NET 17-2061.00, 15-2041.00,
    15-1211.00, 15-1243.00, 15-2051.00. Not used: tinyml.org (now redirects to the Edge AI Foundation's site); the NIST AI RMF
    page (its content had changed and was not checked against the document).
"""
import io
import json
import os

LI = '<li class="list-group-item">'


def ul(items):
    return '<ul class="list-group list-group-flush">\n' + '\n'.join(LI + i + '</li>' for i in items) + '\n</ul>'


def outcomes(req, opt):
    return "<h2>Learning Outcomes</h2>\n<h3>Required Outcomes</h3>\n" + ul(req) + "\n<h3>Optional Outcomes</h3>\n" + ul(opt)


def topics(req, opt):
    return "<h2>Major Topics</h2>\n<h3>Required Topics</h3>\n" + ul(req) + "\n<h3>Optional Topics</h3>\n" + ul(opt)


def table(rows):
    head = '<tr><th>Institution</th><th>Its title</th><th>Credits</th><th>Contact hours</th></tr>'
    body = '\n'.join('<tr>' + ''.join('<td>' + c + '</td>' for c in r) + '</tr>' for r in rows)
    return '<table class="table table-sm">\n<thead>' + head + '</thead>\n<tbody>\n' + body + '\n</tbody></table>'


def plain(items):
    return '<ul>\n' + '\n'.join('<li>' + i + '</li>' for i in items) + '\n</ul>'


def save(cid, title, parts, credits, hours, prereq):
    html = '\n'.join(parts)
    g = {"title": title, "html_content": html, "credits": credits, "contact_hours": hours,
         "prerequisites": prereq, "version": "1.0"}
    out = os.path.join('drafts', cid + '_guide.json')
    with io.open(out, 'w', encoding='utf-8') as f:
        json.dump(g, f, ensure_ascii=False, indent=2)
    print(out, len(html), 'html;', len(prereq or ''), 'prereq')


def box(text):
    return '<div class="alert alert-warning"><strong>Limited information.</strong> ' + text + '</div>'


NLTK = ('<a href="https://www.nltk.org/book/"><em>Natural Language Processing with Python</em></a> (the NLTK book, Bird, Klein and '
        'Loper): free online, updated for Python 3')
HF = ('<a href="https://huggingface.co/learn/llm-course/chapter1/1">Hugging Face LLM Course</a>: free lessons on transformer '
      'language models and the Hugging Face libraries')
CS224N = ('<a href="https://web.stanford.edu/class/cs224n/">Stanford CS224N, Natural Language Processing with Deep Learning</a>: a '
          'university course with public materials (a similar course at a higher level, not an equivalent for transfer)')
MLCC = ('<a href="https://developers.google.com/machine-learning/crash-course">Google Machine Learning Crash Course</a>: short '
        'modules with exercises on regression, classification, neural networks, embeddings and fairness')
ISL = ('<a href="https://www.statlearning.com/"><em>An Introduction to Statistical Learning</em></a> (James, Witten, Hastie, '
       'Tibshirani; Python edition with Taylor): free PDF editions in R and Python')
OPENINTRO = ('<a href="https://www.openintro.org/book/os/"><em>OpenIntro Statistics</em></a>: a free introductory statistics '
             'textbook with labs')
SPARK = ('<a href="https://spark.apache.org/docs/latest/">Apache Spark documentation</a>: the reference for the open-source '
         'big-data engine (SQL, streaming, machine learning)')
TINYEDU = ('<a href="https://tinyml.seas.harvard.edu/">TinyMLedu</a> (Harvard SEAS and partners): free tiny machine learning '
           'courses and teaching materials')
EDGEIMP = ('<a href="https://docs.edgeimpulse.com/">Edge Impulse documentation</a>: a platform for building and deploying '
           'machine-learning models on edge devices, with a free developer plan')
LITERT = ('<a href="https://developers.google.com/edge/litert/microcontrollers/overview">LiteRT for Microcontrollers</a> '
          '(Google): the open-source runtime, formerly TensorFlow Lite for Microcontrollers, that runs models on devices with '
          'kilobytes of memory')
POWERAPPS = ('<a href="https://learn.microsoft.com/en-us/power-apps/powerapps-overview">What is Power Apps?</a> (Microsoft Learn): '
             'Microsoft\'s low-code app platform; a free developer plan is available')
POWERAUTO = ('<a href="https://learn.microsoft.com/en-us/power-automate/getting-started">Power Automate</a> (Microsoft Learn): '
             'workflow automation in the same platform')
UIPATH = ('<a href="https://academy.uipath.com/">UiPath Academy</a>: free online courses in robotic process automation and its '
          'certification paths')
ONET_DS = '<a href="https://www.onetonline.org/link/summary/15-2051.00">15-2051.00 Data Scientists</a>'
ONET_SA = '<a href="https://www.onetonline.org/link/summary/15-1211.00">15-1211.00 Computer Systems Analysts</a>'
ONET_DB = '<a href="https://www.onetonline.org/link/summary/15-1243.00">15-1243.00 Database Architects</a>'
ONET_HW = '<a href="https://www.onetonline.org/link/summary/17-2061.00">17-2061.00 Computer Hardware Engineers</a>'
ONET_ST = '<a href="https://www.onetonline.org/link/summary/15-2041.00">15-2041.00 Statisticians</a>'
ONET_SW = '<a href="https://www.onetonline.org/link/summary/15-1252.00">15-1252.00 Software Developers</a>'

LECT45 = ('FIU records it as a lecture course and publishes no contact-hour figure; the guide\'s 45 hours is the Florida convention '
          'for a 3-credit lecture course (3 hours a week over a 15-week term).')

FIU_PAGE = ('FIU\'s course catalogue at catalog.fiu.edu (search for the course number); the description above is FIU\'s own '
            'record')


# =========================================================== CAI2300C
def g2300c():
    H = ["""<h2>Course Description</h2>
<p><strong>CAI2300C Introduction to Natural Language Processing</strong> is the combined lecture-and-laboratory form of the
colleges' natural language processing course: how computers work with human language, from cleaning and representing text to
training models that classify or generate it and building applications such as chatbots, translators and question-answering
tools. It is a second-year course in the colleges' artificial intelligence associate degrees, taken after machine learning, and it
is done in Python.</p>
<p><strong>Six Florida public colleges carry it</strong>: Broward College, Eastern Florida State College (from March 2026), Florida
State College at Jacksonville, Miami Dade College and Pensacola State College at 3 credits, and <strong>Tallahassee State College
at 4</strong>. Six more teach the same course as a lecture, <a href="/courses/CAI2300">CAI2300</a>; no college carries both.</p>
<p>The descriptions read:</p>
<ul>
<li><strong>Florida State College at Jacksonville</strong>: <em>"This course offers a comprehensive introduction to natural language
processing (NLP), focusing on core concepts, challenges, and practical applications. Students will gain hands-on experience in
preprocessing NLP data, employing feature engineering, and implementing foundational NLP algorithms."</em></li>
<li><strong>Miami Dade College</strong>: <em>"Students will learn the fundamental concepts of natural language processing (NLP) and
text processing. In addition, the focus will be on the knowledge and skills necessary to create a language recognition
application."</em> Miami Dade publishes a list of competencies for the course, the most detailed outline in the state, and the
outcomes below draw on it.</li>
</ul>
<p>Broward's, Eastern Florida's, Pensacola State's and Tallahassee State's descriptions were not read; they carry the same number
and title.</p>""",
         outcomes([
             "Describe natural language processing, its standard techniques and its main applications.",
             "Prepare text for analysis: sentence segmentation, tokenisation, lemmatisation and stop-word removal.",
             "Represent text as numbers (bag of words, TF-IDF, word vectors) and engineer features from it.",
             "Train and evaluate models that classify text, such as a sentiment classifier.",
             "Build a working language application in Python in the laboratory.",
         ], [
             "Explain neural language models: sequence models, recurrent networks, LSTMs, transformers and BERT (Miami Dade).",
             "Use pre-trained transformer models and zero-, one- and few-shot learning (Miami Dade).",
             "Recognise named entities and implement language detection and translation (Miami Dade).",
             "Acquire, store and curate language data sets, including with the NLTK library (Miami Dade).",
             "Deploy a model and evaluate the ethical issues of language models, including bias in training text (Miami Dade).",
         ]),
         topics([
             "What NLP is and where it is used: search, translation, assistants, document analysis.",
             "Text preprocessing and the NLP data pipeline.",
             "Feature engineering and vectorisation; similarity measures.",
             "Text classification with machine learning; sentiment analysis.",
             "Conversational systems and chatbots.",
         ], [
             "Neural language models: RNNs, LSTMs, transformers, attention.",
             "Pre-trained models and fine-tuning.",
             "Named entity recognition, summarisation, translation, question answering.",
             "Deployment; ethics and bias in language data.",
         ]),
         "<h2>Resources &amp; Tools</h2>\n" + plain([
             "Python with NLTK, spaCy, scikit-learn and the Hugging Face <code>transformers</code> library, usually in Jupyter or "
             "Google Colab.",
             NLTK + ".",
             HF + ".",
         ]),
         "<h2>Career Pathways</h2>\n" + plain([
             "The course belongs to the colleges' A.S. degrees in artificial intelligence, which lead to entry-level AI, data and "
             "software-support roles.",
             "Language-processing skills are used in customer-service automation, document processing in health care, insurance, "
             "law and government, search, and LLM-based tools.",
             "With a bachelor's degree the route continues toward data science and machine-learning engineering (O*NET " + ONET_DS
             + ").",
         ]),
         "<h2>Where to Learn More</h2>\n" + plain([
             "Miami Dade College's competencies: <a href=\"https://www.mdc.edu/asa/documents/competencies/pdf/CAI2300C%20Introduction"
             "%20to%20Natural%20Language%20Processing.pdf\">CAI2300C Introduction to Natural Language Processing</a> (PDF, updated "
             "Fall 2025).",
             "The same course as a lecture: <a href=\"/courses/CAI2300\">CAI2300</a> (six colleges). The machine-learning course "
             "before it: <a href=\"/courses/CAI2100C\">CAI2100C Machine Learning Foundations</a>.",
             CS224N + ".",
         ]),
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Broward College (from Aug. 2025)', 'Natural Language Processing', '3', 'not published'],
             ['Eastern Florida State College (from Mar. 2026)', 'Introduction to Natural Language Processing', '3', 'not published'],
             ['Florida State College at Jacksonville', 'Introduction to Natural Language Processing', '3',
              '60 (lecture/laboratory combination)'],
             ['Miami Dade College', 'Introduction to Natural Language Processing', '3', 'not published'],
             ['Pensacola State College (from Aug. 2025)', 'Introduction to Natural Language Processing', '3', 'not published'],
             ['Tallahassee State College', 'Introduction to Natural Language Processing', '<strong>4</strong>', 'not published'],
         ]) + """
<p>Five colleges carry it at 3 credits and Tallahassee State at 4. The guide's 60 hours is Florida State College at Jacksonville's
published figure, which is also the Florida convention for a 3-credit combined course. A student moving from Tallahassee State
carries one more credit than the course requires elsewhere.</p>
<h3>Lecture and combined forms</h3>
<p><code>CAI2300</code> and <code>CAI2300C</code> share the statewide title and no college carries both. The combined form adds
scheduled laboratory time; either form completes the course for transfer. Register for the one your college lists.</p>
<h3>Prerequisites</h3>
<p>Florida State College at Jacksonville and Miami Dade require <a href="/courses/CAI2100C">CAI2100C Machine Learning
Foundations</a> (Miami Dade also recommends COP1047C, Python programming), and FSCJ requires a C or better to complete the course.
The lecture colleges set different prerequisites (a first AI course, programming or a data course), so a student moving between
colleges mid-sequence should ask the receiving college to confirm which of its prerequisites they have met.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>Natural language processing is the field behind today's chat assistants, so in this course AI tools are both the subject and a
help. An assistant can explain a tokeniser or draft a preprocessing function; run the code on real text and check the output,
because generated NLP code often fails quietly on punctuation, other languages or unusual input. A language model predicts likely
text, so it can state a wrong answer fluently and reflects the biases of the text it learned from; measuring that is part of what
the course teaches. Follow your instructor's policy on AI-assisted code and say when you used a tool.</p>"""]
    pre = ("FSCJ and Miami Dade: CAI2100C Machine Learning Foundations (FSCJ requires C or better to complete this course; Miami "
           "Dade recommends COP1047C Python). Broward, Eastern Florida, Pensacola State and Tallahassee State: check the college's "
           "catalogue. Python programming is used throughout. Tallahassee State carries it at 4 credits, the others at 3. The "
           "lecture form CAI2300 is the same course.")
    save('CAI2300C', 'Introduction to Natural Language Processing', H, 3, 60, pre)


# =========================================================== CAI3801
def g3801():
    H = ["""<h2>Course Description</h2>
<div class="alert alert-info"><strong>One institution.</strong> Only the University of South Florida offers CAI3801 in Florida's
public colleges and universities (since August 2025). This guide follows USF's published description; check the current syllabus
before relying on it.</div>
<p><strong>CAI3801 Artificial Intelligence and Analytics for Organizations</strong> is an upper-division business course at USF's
Muma College of Business (School of Information Systems), at 3 credits. In summary of USF's description, it introduces AI
concepts and machine-learning analytical methods and applies them to business data: students use <strong>Excel, Tableau and
Python</strong> to summarise data, apply predictive techniques and visualise results, with examples from marketing, accounting,
finance, operations, supply chain, human resources and sales.</p>
<p>It is a course about <em>using</em> AI and analytics in an organisation rather than building AI systems from scratch. The
prerequisites say who it is for: a first course in computing or information systems and a first course in statistics.</p>""",
         outcomes([
             "Explain the main concepts of artificial intelligence and machine learning as they apply to business.",
             "Summarise and prepare business data with Excel and Python.",
             "Apply predictive techniques to business data and interpret the results.",
             "Visualise data and model results, including with Tableau, for decision makers.",
             "Apply these methods to problems in functional areas such as marketing, finance, operations and human resources.",
         ], [
             "Commonly covered: evaluate a predictive model's accuracy and explain its limits to a non-technical audience.",
             "Commonly covered: recognise privacy, bias and governance issues when an organisation uses AI on its data.",
         ]),
         topics([
             "AI and machine-learning concepts for organisations.",
             "Data summarisation and preparation (Excel, Python).",
             "Predictive analytics: regression and classification.",
             "Data visualisation and dashboards (Tableau).",
             "Business applications across marketing, accounting, finance, operations, supply chain, HR and sales.",
         ], [
             "Commonly covered: model evaluation and communicating results.",
             "Commonly covered: responsible use of AI in business.",
         ]),
         "<h2>Resources &amp; Tools</h2>\n" + plain([
             "Microsoft Excel, Tableau, and Python (pandas, scikit-learn) in Jupyter notebooks.",
             ISL + ".",
             MLCC + ".",
         ]),
         "<h2>Career Pathways</h2>\n" + plain([
             "Business and data analysis roles that use AI tools (O*NET " + ONET_SA + "; " + ONET_DS + ").",
             "Information systems, consulting and analytics roles in Tampa Bay's financial services, health-care, logistics and "
             "defence employers.",
         ]),
         "<h2>Where to Learn More</h2>\n" + plain([
             "USF's course record: <a href=\"https://cloud.usf.edu/academic-programs/details/prefix/CAI/code/3801\">CAI 3801 "
             "Artificial Intelligence and Analytics for Organizations</a>.",
             "For machine learning itself: <a href=\"/courses/CAI4105\">CAI4105 Machine Learning</a> (six universities).",
             ISL + ".",
         ]),
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['University of South Florida (from Aug. 2025)', 'Artificial Intelligence and Analytics for Organizations', '3',
              'not published'],
         ]) + """
<p>USF does not publish contact hours; the guide's 45 is the Florida convention for a 3-credit lecture course.</p>
<h3>Prerequisites</h3>
<p>USF: <em>(CGS 2100 or ISM 2411) and (QMB 2100 or STA 2023 or STA 2122 or QMB 3253), all with a minimum grade of C</em>. A
transfer student who took computer applications and introductory statistics at a state college will usually have met them; check
that your courses carry those numbers.</p>
<h3>Transfer</h3>
<p>No other Florida public institution carries the number, so a student moving away from USF should keep the syllabus; another
institution will evaluate it as a business analytics or information systems elective.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>This course is partly about AI tools themselves. An assistant can write a pandas transformation or suggest a chart quickly,
which is useful; the course's skill is checking that the numbers are right, that the model was tested on data it did not see,
and that the chart does not mislead. Never paste an employer's or customer's confidential data into a third-party AI service.
Follow your instructor's policy on AI-assisted work.</p>"""]
    pre = ("USF: (CGS 2100 or ISM 2411) and (QMB 2100 or STA 2023 or STA 2122 or QMB 3253), all with a minimum grade of C. Offered "
           "only at the University of South Florida.")
    save('CAI3801', 'Artificial Intelligence and Analytics for Organizations', H, 3, 45, pre)


# =========================================================== CAI3864
def g3864():
    H = ["""<h2>Course Description</h2>
""" + box("""Only <em>Florida International University</em> offers CAI3864 in Florida's public colleges and universities (since
August 2025), and it publishes a one-sentence description. This guide sets out what the record shows and what a course of this
kind commonly covers. Check FIU's syllabus before relying on it.""") + """
<p><strong>CAI3864 Data Engineering in ECE</strong> is a 3-credit upper-division course in FIU's Department of Electrical and
Computer Engineering. FIU's description: <em>"This course covers data engineering principles, data pipeline, big data
technologies, cloud data engineering in relation to ECE applications such as smart grid systems, telecommunications, and
AI-driven robotics."</em> Prerequisite: EEL 2880 (C Programming for Embedded Systems), COP 2210 or COP 2250 (a first programming
course).</p>
<p>Data engineering is the work of collecting, moving, storing and preparing data so that analysis and AI models can use it. In
electrical and computer engineering that data is often sensor, network and machine data arriving continuously, which is what the
named applications (power grids, telecommunications, robots) have in common.</p>""",
         outcomes([
             "Explain data engineering principles and the stages of a data pipeline.",
             "Describe big data technologies and when they are needed.",
             "Describe cloud data engineering services and how they are used.",
             "Relate data engineering to ECE applications such as smart grid systems, telecommunications and AI-driven robotics.",
         ], [
             "Commonly covered: build a pipeline that ingests, cleans, stores and serves data, including streaming sensor data.",
             "Commonly covered: work with SQL and NoSQL stores and file formats suited to large data.",
             "Commonly covered: use a distributed engine such as Apache Spark.",
             "Commonly covered: prepare data for machine-learning models and monitor data quality.",
         ]),
         topics([
             "Data engineering principles.",
             "Data pipelines.",
             "Big data technologies.",
             "Cloud data engineering.",
             "ECE applications: smart grid, telecommunications, AI-driven robotics.",
         ], [
             "Commonly covered: batch and stream processing.",
             "Commonly covered: databases, data lakes and warehouses.",
             "Commonly covered: data quality, security and governance.",
         ]),
         "<h2>Resources &amp; Tools</h2>\n" + plain([
             "Python and SQL; commonly a cloud platform's data services and a distributed engine.",
             SPARK + ".",
         ]),
         "<h2>Career Pathways</h2>\n" + plain([
             "Data engineering roles; O*NET classes this work with database design and data architecture (" + ONET_DB + ").",
             "Data roles in utilities, telecommunications and robotics, the course's own examples; in Florida, power utilities, "
             "telecommunications providers and aerospace and defence manufacturers.",
         ]),
         "<h2>Where to Learn More</h2>\n" + plain([
             FIU_PAGE + ".",
             "The programming prerequisite: <a href=\"/courses/EEL2880\">EEL2880 C Programming for Embedded Systems</a>. FIU's "
             "companion AI courses for ECE students: <a href=\"/courses/CAI3865\">CAI3865 Applied AI Fundamentals in ECE</a> and "
             "<a href=\"/courses/CAI4854\">CAI4854 Embedded AI</a>.",
             SPARK + ".",
         ]),
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Florida International University (from Aug. 2025)', 'Data Engineering in ECE', '3', 'not published (lecture)'],
         ]) + "\n<p>" + LECT45 + """</p>
<h3>Transfer</h3>
<p>No other Florida public institution carries the number. Keep the syllabus; another institution will evaluate it as a data
engineering or computer engineering elective.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>AI assistants write SQL, Spark jobs and pipeline configuration well enough to be useful and wrong often enough to be risky: a
generated query can silently drop rows, duplicate them in a join, or mishandle time zones in sensor data. Test every pipeline
stage against data whose correct output you know. Follow your instructor's policy on AI-assisted work.</p>"""]
    pre = ("FIU: EEL 2880 (C Programming for Embedded Systems) or COP 2210 or COP 2250. Offered only at Florida International "
           "University.")
    save('CAI3864', 'Data Engineering in ECE', H, 3, 45, pre)


# =========================================================== CAI3865
def g3865():
    H = ["""<h2>Course Description</h2>
""" + box("""Only <em>Florida International University</em> offers CAI3865 in Florida's public colleges and universities (from
August 2026), and it publishes a one-sentence description. This guide sets out what the record shows and what a course of this
kind commonly covers. Check FIU's syllabus before relying on it.""") + """
<p><strong>CAI3865 Applied AI Fundamentals in ECE</strong> is a 3-credit upper-division course in FIU's Department of Electrical
and Computer Engineering, new in August 2026. FIU's description: <em>"This course introduces the basic topics of Applied
Artificial Intelligence, including machine learning, deep learning, generative AI, prompt engineering, agentic AI, big data,
ethical AI, and real-world applications in ECE."</em> Prerequisite: EEL 2880 (C Programming for Embedded Systems).</p>
<p>It is a broad first AI course for electrical and computer engineering students: a survey of the current toolset rather than a
deep treatment of any one method. FIU's later AI courses for ECE go deeper (deep learning in CNT4149, embedded AI in
<a href="/courses/CAI4854">CAI4854</a>).</p>""",
         outcomes([
             "Explain the basic ideas of machine learning and deep learning.",
             "Describe generative AI and use prompt engineering effectively.",
             "Describe agentic AI systems and what they can and cannot do.",
             "Explain the role of big data in AI.",
             "Discuss ethical issues in AI and apply AI to real-world ECE problems.",
         ], [
             "Commonly covered: train and evaluate a simple model in Python.",
             "Commonly covered: build a small application around a generative-AI service.",
         ]),
         topics([
             "Machine learning.", "Deep learning.", "Generative AI and prompt engineering.", "Agentic AI.", "Big data.",
             "Ethical AI.", "Applications in electrical and computer engineering.",
         ], [
             "Commonly covered: Python tools for AI (scikit-learn, PyTorch or TensorFlow).",
             "Commonly covered: evaluation metrics and overfitting.",
         ]),
         "<h2>Resources &amp; Tools</h2>\n" + plain([MLCC + ".", HF + "."]),
         "<h2>Career Pathways</h2>\n" + plain([
             "A foundation for engineering roles that apply AI: computer and hardware engineering (O*NET " + ONET_HW + ") and "
             "software development (" + ONET_SW + ").",
         ]),
         "<h2>Where to Learn More</h2>\n" + plain([
             FIU_PAGE + ".",
             "FIU's other AI courses for ECE students: <a href=\"/courses/CAI3864\">CAI3864 Data Engineering in ECE</a>, "
             "<a href=\"/courses/CAI4854\">CAI4854 Embedded AI</a>. A general undergraduate machine-learning course offered at "
             "several universities: <a href=\"/courses/CAI4105\">CAI4105 Machine Learning</a>.",
             MLCC + ".",
         ]),
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Florida International University (from Aug. 2026)', 'Applied AI Fundamentals in ECE', '3', 'not published (lecture)'],
         ]) + "\n<p>" + LECT45 + """</p>
<h3>A new course</h3>
<p>The course begins in August 2026, so no syllabus from a previous term exists. Topics such as agentic AI change quickly; expect
the course to change with them.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>Generative AI and prompt engineering are part of the course's own content, so students will use AI tools as a subject of study.
The engineering habit to build is verification: an assistant's answer about a circuit, a protocol or a datasheet value has to be
checked against the source. Follow your instructor's policy on AI-assisted work.</p>"""]
    pre = "FIU: EEL 2880 (C Programming for Embedded Systems). Offered only at Florida International University, from August 2026."
    save('CAI3865', 'Applied AI Fundamentals in ECE', H, 3, 45, pre)


# =========================================================== CAI4854
def g4854():
    H = ["""<h2>Course Description</h2>
""" + box("""Only <em>Florida International University</em> offers CAI4854 in Florida's public colleges and universities (since
August 2025), and it publishes a one-sentence description. This guide sets out what the record shows and what a course of this
kind commonly covers. Check FIU's syllabus before relying on it.""") + """
<p><strong>CAI4854 Embedded AI</strong> is a 3-credit senior course in FIU's Department of Electrical and Computer Engineering.
FIU's description: <em>"The course covers Tiny ML, AI/ML on edge devices, deployment, building models at data points, edge AI design
patterns, and embedded AI development."</em> Prerequisites: EEL 2880 (C Programming for Embedded Systems) and CNT 4149 (Deep
Learning in ECE).</p>
<p>Embedded or edge AI runs a trained model on the device that collects the data (a microcontroller, sensor node or phone) instead
of sending the data to a server. <strong>TinyML</strong> is the end of that range where the device has kilobytes of memory and runs
on a battery. The prerequisites say what the course expects: embedded C and a deep-learning course.</p>""",
         outcomes([
             "Explain TinyML and the reasons for running AI on edge devices.",
             "Build and deploy machine-learning models to edge devices.",
             "Build models where the data is collected.",
             "Apply edge AI design patterns to embedded AI development.",
         ], [
             "Commonly covered: shrink a model to fit a device by quantisation and pruning, and measure the cost in accuracy.",
             "Commonly covered: collect sensor data (audio, motion, images) and train a model on it.",
             "Commonly covered: measure latency, memory use and power on the device.",
         ]),
         topics([
             "TinyML.", "AI and machine learning on edge devices.", "Model deployment.", "Building models at the data source.",
             "Edge AI design patterns.", "Embedded AI development.",
         ], [
             "Commonly covered: model compression (quantisation, pruning).",
             "Commonly covered: microcontroller runtimes such as LiteRT for Microcontrollers.",
             "Commonly covered: keyword spotting, gesture and anomaly detection as example applications.",
         ]),
         "<h2>Resources &amp; Tools</h2>\n" + plain([
             "Microcontroller development boards, C/C++ and Python, and a training framework such as TensorFlow or PyTorch.",
             LITERT + ".", EDGEIMP + ".", TINYEDU + ".",
         ]),
         "<h2>Career Pathways</h2>\n" + plain([
             "Embedded systems and hardware engineering (O*NET " + ONET_HW + "), and embedded software development (" + ONET_SW
             + ").",
             "In Florida: aerospace and defence electronics, medical devices, consumer electronics and industrial IoT.",
         ]),
         "<h2>Where to Learn More</h2>\n" + plain([
             FIU_PAGE + ".",
             "The graduate course that follows: <a href=\"/courses/CAI5858\">CAI5858 Advanced Embedded AI</a> (FIU). The "
             "prerequisites: <a href=\"/courses/EEL2880\">EEL2880</a> and <a href=\"/courses/CNT4149\">CNT4149 Deep Learning in "
             "ECE</a>.",
             TINYEDU + ".", LITERT + ".",
         ]),
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Florida International University (from Aug. 2025)', 'Embedded AI', '3', 'not published (lecture)'],
         ]) + "\n<p>" + LECT45 + """ Courses of this kind usually include hands-on work with development boards.</p>
<h3>Transfer</h3>
<p>No other Florida public institution carries the number. Keep the syllabus; another institution will evaluate it as a computer
engineering elective.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>An assistant can write firmware and conversion scripts, but embedded code fails in ways a desktop test does not show: a buffer
that overflows on the device, a model that no longer fits after a library update, a timing assumption the hardware breaks. Test
on the target board. Follow your instructor's policy on AI-assisted work.</p>"""]
    pre = ("FIU: EEL 2880 (C Programming for Embedded Systems) and CNT 4149 (Deep Learning in ECE). Offered only at Florida "
           "International University.")
    save('CAI4854', 'Embedded AI', H, 3, 45, pre)


# =========================================================== CAI5858
def g5858():
    H = ["""<h2>Course Description</h2>
""" + box("""Only <em>Florida International University</em> offers CAI5858 in Florida's public colleges and universities, and it
publishes a one-sentence description. This guide sets out what the record shows and what a course of this kind commonly covers.
Check FIU's syllabus before relying on it.""") + """
<p><strong>CAI5858 Advanced Embedded AI</strong> is a 3-credit graduate course in FIU's Department of Electrical and Computer
Engineering. FIU's description: <em>"The course covers advanced AI to embedded platforms, power/performance constraints,
accuracy-size tradeoffs, model transformation, domain synthesis, and edge computing assessment."</em> Prerequisite: CNT 4149 (Deep
Learning in ECE).</p>
<p>It is the graduate counterpart of FIU's <a href="/courses/CAI4854">CAI4854 Embedded AI</a>: the same field, with the trade-offs
at its centre. Fitting a model to a small device means giving something up, in accuracy, speed, memory or battery life, and the
course is about measuring and choosing those trade-offs.</p>""",
         outcomes([
             "Deploy advanced AI models to embedded platforms.",
             "Analyse power and performance constraints of embedded AI.",
             "Evaluate trade-offs between model accuracy and model size.",
             "Apply model transformation techniques for embedded targets.",
             "Assess edge computing solutions.",
         ], [
             "Commonly covered: quantisation, pruning, knowledge distillation and hardware-aware model design.",
             "Commonly covered: benchmark models on real devices and report latency, memory and energy.",
             "Commonly covered: read and present research papers on edge AI.",
         ]),
         topics([
             "Advanced AI on embedded platforms.", "Power and performance constraints.", "Accuracy-size trade-offs.",
             "Model transformation.", "Domain synthesis.", "Edge computing assessment.",
         ], [
             "Commonly covered: hardware accelerators for edge inference.",
             "Commonly covered: on-device learning and federated learning.",
         ]),
         "<h2>Resources &amp; Tools</h2>\n" + plain([LITERT + ".", EDGEIMP + ".", TINYEDU + "."]),
         "<h2>Career Pathways</h2>\n" + plain([
             "Embedded and hardware engineering for AI products (O*NET " + ONET_HW + ").",
             "Research and development in edge AI, in industry or toward a Ph.D.",
         ]),
         "<h2>Where to Learn More</h2>\n" + plain([
             FIU_PAGE + ".",
             "The undergraduate course: <a href=\"/courses/CAI4854\">CAI4854 Embedded AI</a>. The prerequisite: "
             "<a href=\"/courses/CNT4149\">CNT4149 Deep Learning in ECE</a>.",
             TINYEDU + ".",
         ]),
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Florida International University', 'Advanced Embedded AI', '3', 'not published (lecture)'],
         ]) + "\n<p>" + LECT45 + """</p>
<h3>Undergraduate and graduate versions</h3>
<p>FIU teaches embedded AI at both levels. A student who took CAI4854 as an undergraduate should ask the department how much of
CAI5858 repeats it before registering; FIU's prerequisite for the graduate course is CNT 4149, not CAI4854.</p>
<h3>Graduate credit and transfer</h3>
<p>Graduate programmes accept transfer credit by petition and usually limit how much; keep the syllabus.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>AI tools can help read research papers and write benchmarking scripts. A measured trade-off is only as good as the
measurement: report how a number was obtained and on which device, and do not let a tool fill a results table. Follow your
instructor's policy on AI-assisted work.</p>"""]
    pre = "Graduate standing. FIU: CNT 4149 (Deep Learning in ECE). Offered only at Florida International University."
    save('CAI5858', 'Advanced Embedded AI', H, 3, 45, pre)


# =========================================================== CAI4525C
def g4525c():
    H = ["""<h2>Course Description</h2>
<div class="alert alert-info"><strong>One institution.</strong> Only Miami Dade College offers CAI4525C in Florida's public colleges
and universities. This guide follows Miami Dade's published competencies; check the current syllabus before relying on it.</div>
<p><strong>CAI4525C Artificial Intelligence Systems Automation</strong> is a 3-credit upper-division course in Miami Dade College's
bachelor's programme in applied artificial intelligence. Miami Dade's description: <em>"Students will learn how to use automated
tools to develop enterprise automation projects. Students will understand how to create variables, arguments, workflows, build and
publish automated process and effective user interface automations."</em> Prerequisites: CAI4505C (Artificial Intelligence) and
CAI4510C (Machine Intelligence).</p>
<p>It is a course in <strong>robotic process automation (RPA)</strong>: software "robots" that carry out the repetitive steps a
person does in business software, such as reading a spreadsheet, filling a form or moving data between systems. Miami Dade's
competencies are written for "an automated tool"; their vocabulary (Orchestrator, unattended robots, modern and classic design
experience, Workbook and Excel App Integration activities) is that of UiPath, a widely used RPA platform.</p>""",
         outcomes([
             "Distinguish robotic, business and digital process automation (RPA, BPA, DPA) and identify their business benefits.",
             "Find the steps in a business process that are eligible for automation, document them in flowcharts, sequences and state "
             "machines, and simplify the process.",
             "Build user-interface automations using selectors, descriptors, containers and OCR, and make them reliable.",
             "Create and manipulate data tables, Excel data and strings, including with regular expressions.",
             "Test and debug automations, including data-driven test cases, so they are ready for production.",
             "Create, configure and provision unattended robots and run jobs and queues through orchestration.",
         ], [
             "Commonly covered: combine automation with AI services such as document understanding.",
             "Commonly covered: prepare for a vendor's RPA developer certification.",
         ]),
         topics([
             "RPA, BPA and DPA; finding automation-eligible processes.",
             "Process documentation and global exception handling.",
             "User-interface automation; OCR for image automation.",
             "Data tables, Excel automation, string manipulation and regular expressions.",
             "Testing and debugging automations; levels of RPA testing.",
             "Orchestration: unattended robots, jobs, queues, libraries, templates and storage buckets.",
         ], [
             "Commonly covered: AI-enhanced automation (intelligent document processing).",
             "Commonly covered: governance and security of software robots.",
         ]),
         "<h2>Resources &amp; Tools</h2>\n" + plain([
             "An RPA development platform and its orchestration service (the competencies describe UiPath's).",
             UIPATH + ".",
             POWERAUTO + ": another widely used automation platform.",
         ]),
         "<h2>Career Pathways</h2>\n" + plain([
             "RPA developer and automation analyst roles in banking, insurance, health care, logistics and government "
             "back offices (O*NET " + ONET_SW + "; " + ONET_SA + ").",
         ]),
         "<h2>Where to Learn More</h2>\n" + plain([
             "Miami Dade College's competencies: <a href=\"https://www.mdc.edu/asa/documents/competencies/pdf/CAI4525C%20Artificial"
             "%20Intelligence%20Systems%20Automation.pdf\">CAI4525C Artificial Intelligence Systems Automation</a> (PDF, updated "
             "Fall 2025).",
             "Miami Dade's prerequisites: <a href=\"/courses/CAI4505C\">CAI4505C Artificial Intelligence</a> and "
             "<a href=\"/courses/CAI4510C\">CAI4510C Machine Intelligence</a>. A related low-code course: "
             "<a href=\"/courses/CAI4714\">CAI4714 Low Code Application Development</a> (Florida State University).",
             UIPATH + ".",
         ]),
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Miami Dade College (from Sept. 2023)', 'Artificial Intelligence Systems Automation', '3', 'not published'],
         ]) + """
<p>Miami Dade does not publish contact hours; the guide's 60 is the Florida convention for a 3-credit combined lecture-and-laboratory
course.</p>
<h3>A related number at USF</h3>
<p>The University of South Florida has <strong>CAI4525</strong> (no <code>C</code>), <em>Intelligent Process and Systems
Automation</em>, recorded as pending from August 2027. Its description could not be read, so whether it teaches the same subject is
not yet known. Compare the syllabi when it begins.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>Automation platforms now add AI for reading documents, classifying requests and generating workflows. A software robot repeats
whatever it is told thousands of times, so an error an AI component makes once becomes an error in every record; build in
validation and human review for anything an AI step decides. Follow your instructor's policy on AI-assisted work.</p>"""]
    pre = ("Miami Dade: CAI4505C (Artificial Intelligence) and CAI4510C (Machine Intelligence), courses in its applied AI "
           "bachelor's programme. Offered only at Miami Dade College.")
    save('CAI4525C', 'Artificial Intelligence Systems Automation', H, 3, 60, pre)


# =========================================================== CAI4714
def g4714():
    H = ["""<h2>Course Description</h2>
<div class="alert alert-info"><strong>One institution.</strong> Only Florida State University offers CAI4714 in Florida's public
colleges and universities (since August 2025). This guide follows FSU's published description; check the current syllabus before
relying on it.</div>
<p><strong>CAI4714 Low Code Application Development</strong> is a 3-credit upper-division course at Florida State University. FSU's
description: <em>"In this course students develop skills needed to design, build, and implement workflows, applications,
chat-bots, and data reports for low-code/no-code platforms. Students also learn how to design and implement custom solutions for
real-world problems needed in today's job market."</em> FSU lists no prerequisite in its course record.</p>
<p><strong>Low-code and no-code platforms</strong> let people build business applications by assembling components and rules
rather than writing most of the code: forms and apps over a data source, automated workflows, chatbots and reports. The course
sits under the artificial-intelligence prefix because these platforms now build AI features in, such as chatbots and AI-assisted
app building.</p>""",
         outcomes([
             "Design, build and implement workflows on low-code/no-code platforms.",
             "Design, build and implement applications on low-code/no-code platforms.",
             "Build chatbots and data reports on low-code/no-code platforms.",
             "Design and implement custom solutions for real-world problems.",
         ], [
             "Commonly covered: model the data an application uses and connect it to existing sources.",
             "Commonly covered: decide when a low-code platform is the right tool and when custom code is needed.",
             "Commonly covered: manage security, sharing and governance of citizen-built applications.",
         ]),
         topics([
             "Low-code and no-code platforms.", "Workflow automation.", "Application building.", "Chatbots.",
             "Data reports and dashboards.", "Designing solutions for real-world problems.",
         ], [
             "Commonly covered: AI features in low-code platforms.",
             "Commonly covered: governance, licensing and security.",
         ]),
         "<h2>Resources &amp; Tools</h2>\n" + plain([
             "A low-code platform; Microsoft's Power Platform is common in business, but FSU's description does not name one.",
             POWERAPPS + ".", POWERAUTO + ".",
         ]),
         "<h2>Career Pathways</h2>\n" + plain([
             "Business analyst, systems analyst and application developer roles that build internal tools (O*NET " + ONET_SA
             + "; " + ONET_SW + ").",
         ]),
         "<h2>Where to Learn More</h2>\n" + plain([
             "FSU's course catalogue (search for CAI 4714); the description above is FSU's own record.",
             "Related automation course: <a href=\"/courses/CAI4525C\">CAI4525C Artificial Intelligence Systems Automation</a> "
             "(Miami Dade College).",
             POWERAPPS + ".",
         ]),
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Florida State University (from Aug. 2025)', 'Low Code Application Development', '3', '3 a week (lecture)'],
         ]) + """
<p>FSU records 3 contact hours a week; the guide's 45 hours is that figure over a 15-week term.</p>
<h3>Platform access</h3>
<p>Low-code platforms are commercial products. Universities usually provide licences through the course; after it, a free
developer or trial plan is often available for practice, but running applications for others normally needs a paid licence.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>Low-code platforms increasingly build apps and flows from a plain-language description. That is quick, and it hides the design:
check what data the generated app reads and writes, who can see it, and what happens on bad input. Follow your instructor's
policy on AI-assisted work.</p>"""]
    pre = "None listed in FSU's course record. Offered only at Florida State University."
    save('CAI4714', 'Low Code Application Development', H, 3, 45, pre)


# =========================================================== CAI5731
def g5731():
    H = ["""<h2>Course Description</h2>
<div class="alert alert-info"><strong>One institution.</strong> Only the University of Florida offers CAI5731 in Florida's public
colleges and universities (since August 2025). Its description below comes from UF's proposal for the programme it belongs to,
written before the number was assigned; check the current syllabus before relying on it.</div>
<p><strong>CAI5731 Biostatistics for AI</strong> is a <strong>2-credit</strong> graduate course and one of the four core courses
of UF's <strong>M.S. in Artificial Intelligence in Biomedical and Health Sciences</strong> (AIBHS), a 30-credit programme run by
the College of Medicine's Intelligent Clinical Care Center. The proposal calls it <em>Biostatistics for AI in Medicine</em> and
describes it so: <em>"This course highlights the crucial role of biostatistics in AI-driven medical applications. Students will
master foundational biostatistical methods, design effective medical experiments, and navigate the intricacies of large biomedical
datasets. Emphasizing the union of traditional biostatistics with contemporary AI techniques, the course ensures proficiency in
data analysis, AI model validation, and addressing ethical challenges in medical data use. Through lectures, labs, and case
studies, participants will be adept at bridging the gap between AI, medicine, and biostatistical principles."</em></p>
<p>In the programme's sample sequence it is taken in the first fall term, alongside <a href="/courses/CAI5720">CAI5720
Fundamentals of Artificial Intelligence in Medicine I</a> and the first design studio.</p>""",
         outcomes([
             "Apply foundational biostatistical methods to biomedical data.",
             "Design medical experiments and studies effectively.",
             "Work with large biomedical data sets.",
             "Validate AI models with statistical methods.",
             "Address ethical challenges in the use of medical data.",
         ], [
             "Commonly covered: sample size, power, and confidence intervals for a model's performance.",
             "Commonly covered: sensitivity, specificity, ROC curves and calibration for diagnostic models.",
             "Commonly covered: bias in clinical data and evaluating a model across patient groups.",
         ]),
         topics([
             "Foundational biostatistics.", "Design of medical experiments.", "Large biomedical data sets.",
             "Statistical validation of AI models.", "Ethics of medical data use.",
         ], [
             "Commonly covered: survival analysis and regression models used in medicine.",
             "Commonly covered: missing data and confounding in electronic health records.",
         ]),
         "<h2>Resources &amp; Tools</h2>\n" + plain([
             "R or Python for statistical analysis.", ISL + ".", OPENINTRO + " (for a review of the basics).",
         ]),
         "<h2>Career Pathways</h2>\n" + plain([
             "Clinical and health-care AI, biostatistics and health data science (O*NET " + ONET_ST + "; " + ONET_DS + ").",
             "In Florida: academic medical centres and health systems, and health-technology and pharmaceutical companies.",
         ]),
         "<h2>Where to Learn More</h2>\n" + plain([
             "UF's programme proposal, with every course description: <a href=\"https://fora.aa.ufl.edu/docs/78/2024-2025/19698%20MED"
             "%20-%20Artificial%20Intelligence%20in%20Biomedical%20and%20Health%20Sciences%20major%20for%20MS%20-%208-22-24%20update"
             ".pdf\">UF AIBHS M.S. proposal (PDF)</a>.",
             "Other AIBHS courses: <a href=\"/courses/CAI5720\">CAI5720</a>, <a href=\"/courses/CAI5721\">CAI5721</a>, "
             "<a href=\"/courses/CAI5026\">CAI5026</a> (UF's AI Ethics and Alignment in Health).",
             ISL + ".",
         ]),
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['University of Florida (from Aug. 2025)', 'Biostatistics for AI', '<strong>2</strong>', 'not published'],
         ]) + """
<p>UF carries it at 2 credits, not the usual 3. UF does not publish contact hours; the guide's 30 is the Florida convention for a
2-credit course (2 hours a week over a 15-week term), and the proposal says the course includes labs as well as lectures.</p>
<h3>Delivery and transfer</h3>
<p>The proposal plans face-to-face, hybrid and synchronous online delivery, in Gainesville and Jacksonville. Transfer credit into
the M.S. is by petition in the first term, needs the programme committee's approval, and is limited to graduate work graded B or
better; UF's Graduate School allows no more than 15 transfer credits toward a master's.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>This course is where AI claims in medicine get tested. An AI assistant can run a statistical test or write analysis code; the
course's skill is knowing whether it was the right test, whether the validation data were independent, and whether the result
holds for every patient group. Never put identifiable patient data into a third-party AI service; HIPAA and the institution's
rules apply. Follow your instructor's policy on AI-assisted work.</p>"""]
    pre = ("Admission to UF's M.S. in Artificial Intelligence in Biomedical and Health Sciences or graduate standing; check with the "
           "programme. Offered only at the University of Florida, at 2 credits.")
    save('CAI5731', 'Biostatistics for AI', H, 2, 30, pre)


# =========================================================== CAI6528 (arrived mid-run)
ANTH = ('<a href="https://www.anthropic.com/engineering/building-effective-agents">Building effective AI agents</a> (Anthropic, '
        'December 2024): the difference between workflows and agents, and common patterns for building them; the page notes '
        'that much of its tooling has since changed')
HFAG = ('<a href="https://huggingface.co/learn/agents-course/unit0/introduction">Hugging Face AI Agents Course</a>: a free course on '
        'building agents with open-source libraries such as smolagents, LlamaIndex and LangGraph')


def g6528():
    H = ["""<h2>Course Description</h2>
""" + box("""Only the <em>University of South Florida</em> offers CAI6528 in Florida's public colleges and universities (from
August 2026), and it publishes a two-sentence description. This guide sets out what the record shows and what a course of this
kind commonly covers. Check USF's syllabus before relying on it.""") + """
<p><strong>CAI6528 Agentic AI</strong> is a 3-credit graduate course in USF's Bellini College of Artificial Intelligence,
Cybersecurity and Computing, new in August 2026. USF's description opens: <em>"This course aims to bridge the gap between advances
in AI models and modern AI-based software development."</em> It goes on to say that students design, deploy and evaluate agentic
AI systems, with attention to reliability, safety and human-in-the-loop governance. USF lists no prerequisite.</p>
<p>An <strong>agentic AI system</strong> uses a language model to decide its own next steps toward a goal: it plans, calls tools
(search, code, databases, other programs), reads the results and continues, rather than answering a single prompt. The course's
stated emphases, reliability, safety and keeping a person in the loop, are the hard parts of building such systems.</p>""",
         outcomes([
             "Design agentic AI systems that use AI models within software.",
             "Deploy agentic AI systems.",
             "Evaluate agentic AI systems, including their reliability.",
             "Address safety and human-in-the-loop governance in agentic systems.",
         ], [
             "Commonly covered: build agents that call tools and use retrieval, with an agent framework.",
             "Commonly covered: compare workflow patterns (chaining, routing, orchestrator-worker) with autonomous agents.",
             "Commonly covered: test agents against tasks and measure failure rates and cost.",
             "Commonly covered: defend agents against prompt injection and misuse of their tools.",
         ]),
         topics([
             "From AI models to AI-based software.", "Designing agentic systems.", "Deployment.", "Evaluation and reliability.",
             "Safety and human-in-the-loop governance.",
         ], [
             "Commonly covered: tool use, memory and retrieval.", "Commonly covered: multi-agent systems.",
             "Commonly covered: agent security.",
         ]),
         "<h2>Resources &amp; Tools</h2>\n" + plain([
             "Python, a language-model API or an open model, and an agent framework.", ANTH + ".", HFAG + ".",
         ]),
         "<h2>Career Pathways</h2>\n" + plain([
             "AI and software engineering roles that build LLM-based applications (O*NET " + ONET_SW + "; " + ONET_DS + ").",
         ]),
         "<h2>Where to Learn More</h2>\n" + plain([
             "USF's course record: <a href=\"https://cloud.usf.edu/academic-programs/details/prefix/CAI/code/6528\">CAI 6528 "
             "Agentic AI</a>.",
             HFAG + ".", ANTH + ".",
         ]),
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['University of South Florida (from Aug. 2026)', 'Agentic AI', '3', 'not published'],
         ]) + """
<p>USF does not publish contact hours; the guide's 45 is the Florida convention for a 3-credit lecture course.</p>
<h3>A new course in a fast-moving field</h3>
<p>The course begins in August 2026. Agent frameworks and tools change within months, so expect the tools named in the syllabus
to differ from those in older tutorials; the design questions (when to let a model act, how to check it, when to involve a person)
change more slowly.</p>
<h3>Graduate credit and transfer</h3>
<p>Graduate programmes accept transfer credit by petition and usually limit how much; keep the syllabus.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>In this course AI is the material the student builds with. The responsibility that comes with it is the course's own subject:
an agent that can send email, run code or change a database can do harm quickly, so give it the least access it needs, log what
it does, and require a person's approval for consequential actions. Follow your instructor's policy on AI-assisted work.</p>"""]
    pre = "None listed by USF; graduate standing. Expect Python programming and a prior machine-learning or AI course. Offered only at the University of South Florida, from August 2026."
    save('CAI6528', 'Agentic AI', H, 3, 45, pre)


if __name__ == '__main__':
    for f in (g2300c, g3801, g3864, g3865, g4854, g5858, g4525c, g4714, g5731, g6528):
        f()
