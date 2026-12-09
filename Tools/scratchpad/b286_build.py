# -*- coding: utf-8 -*-
"""Batch 286: build the CAI4105, CAI4104, CAI3821C, CAI3822C, CAI2820C, CAI2820, CAI2800 and CAI1020 guide drafts.

    python scratchpad/b286_build.py        (run from Tools/)

Sources read this batch (2026-12-09):
  - SCNS flat file (scratchpad/b285/carr.py, scratchpad/b286/flags.py): carriers, titles, credits, effective dates; none
    carries a general-education or Gordon flag.
      CAI4105 (statewide MACHINE LEARNING; id_course_old set, so renumbered onto CAI): FGCU (eff 2026-08), FIU, FSWSC
        (eff 2026-08), UCF (Current Topics in Machine Learning I), UNF (eff 2026-05-18), USF, all 3.
      CAI4104 (statewide MACHINE LEARNING HARDWARE): FLPOLY 3 (eff 2023-08), UF 3 (Machine Learning Engineering, eff 2025-01),
        USF 3 (Hardware for Machine Learning; status P, eff 2027-08).
      CAI3821C / CAI3822C: MDC 3 (eff 2023-01), EFSC 3 (3821C eff 2026-08, 3822C eff 2026-03).
      CAI2820C: EFSC 3 (AI Applications Solutions 1), MDC 3, PESC 3, TSC 4. CAI2820: FGC 3 (eff 2026-08), NWFSC 3, PBSC 3.
      CAI2800: HC 3, LSSC 3. CAI1020: FGC 3 (eff 2026-08), LSSC 3 (Philosophy of Artificial Intelligence), NWFSC 3.
  - Caches: FIU Coursedog (CAI4105 description, lecture component), UNF 2026-2027 (CAI4105), NWFSC Coursedog eff 2026-08-17
    (CAI1020, CAI2820: 3 lecture, 0 lab).
  - UCF Kuali 2026-2027 catalogue 688b8960ddeb091644d2b1ca, pid B14JUs1uod (CAI4105: description, prerequisites, 0 lab hours).
  - UF Schedule of Courses (one.ufl.edu apix, Spring 2027): CAI4104 description, prerequisite COP 3530, registration note.
  - USF course inventory cloud.usf.edu .../CAI/code/4105 (4104 errored). FGCU catalogue search P=CAI 4105.
  - MDC competency PDFs (Fall 2025): CAI3821C/CAI3822C "...for Artificial Intelligence 1/2.pdf" (Arabic numerals; the
    Roman-numeral names 404), CAI2820C.
  - Palm Beach State smartcatalogiq cai2820; Lake-Sumter courseleaf CAI page (CAI1020, CAI2800); EFSC CAI catalogue PDF
    (published 2026-08-19, lists only CAI 1001).
  - Not reachable: catalog.ufl.edu (timeout), FLPOLY (202 empty / 404), FSW, TSC, PESC, FGC, HC (403/404/DNS).
  - Outside links read: NIST AI RMF, Google MLCC, Elements of AI, O*NET 15-2051/15-1252/17-2061, Stanford CS229, MIT Eyeriss
    DNN-accelerator tutorial, SEP Ethics of AI and Robotics, UNESCO Recommendation, Made With ML, scikit-learn User Guide,
    AI For Everyone (Coursera), MIT OCW 6.036.
"""
import io
import json
import os

LI = '<li class="list-group-item">'


def ul(items):
    return '<ul class="list-group list-group-flush">\n' + '\n'.join(LI + i + '</li>' for i in items) + '\n</ul>'


def plain(items):
    return '<ul>\n' + '\n'.join('<li>' + i + '</li>' for i in items) + '\n</ul>'


def table(rows):
    head = '<tr><th>Institution</th><th>Its title</th><th>Credits</th><th>Contact hours</th></tr>'
    body = '\n'.join('<tr>' + ''.join('<td>' + c + '</td>' for c in r) + '</tr>' for r in rows)
    return '<table class="table table-sm">\n<thead>' + head + '</thead>\n<tbody>\n' + body + '\n</tbody></table>'


def outcomes(req, opt):
    return "<h2>Learning Outcomes</h2>\n<h3>Required Outcomes</h3>\n" + ul(req) + "\n<h3>Optional Outcomes</h3>\n" + ul(opt)


def topics(req, opt):
    return "<h2>Major Topics</h2>\n<h3>Required Topics</h3>\n" + ul(req) + "\n<h3>Optional Topics</h3>\n" + ul(opt)


def save(cid, title, parts, credits, hours, prereq):
    html = '\n'.join(parts)
    g = {"title": title, "html_content": html, "credits": credits, "contact_hours": hours,
         "prerequisites": prereq, "version": "1.0"}
    out = os.path.join('drafts', cid + '_guide.json')
    with io.open(out, 'w', encoding='utf-8') as f:
        json.dump(g, f, ensure_ascii=False, indent=2)
    print(out, len(html), 'html;', len(prereq or ''), 'prereq')


NIST = ('<a href="https://www.nist.gov/itl/ai-risk-management-framework">NIST AI Risk Management Framework</a>: the U.S. '
        'federal reference for identifying and managing the risks of an AI system')
EOAI = ('<a href="https://www.elementsofai.com/">Elements of AI</a>: free online courses on artificial intelligence for '
        'non-experts from the University of Helsinki and MinnaLearn (a similar course, not an equivalent for transfer)')
GMLCC = ('<a href="https://developers.google.com/machine-learning/crash-course">Google\'s Machine Learning Crash Course</a>: '
         'free lessons and exercises on regression, classification, neural networks, production systems and fairness')
SKL = ('<a href="https://scikit-learn.org/stable/user_guide.html">scikit-learn User Guide</a>: the reference for the Python '
       'library most of these courses use for classical machine learning, including its section on common pitfalls')
CS229 = ('<a href="https://cs229.stanford.edu/">Stanford CS229, Machine Learning</a>: a university course covering supervised '
         'and unsupervised learning, learning theory and reinforcement learning (a similar course, not an equivalent for transfer)')
OCW6036 = ('<a href="https://ocw.mit.edu/courses/6-036-introduction-to-machine-learning-fall-2020/">MIT OpenCourseWare 6.036, '
           'Introduction to Machine Learning</a>: MIT\'s undergraduate course, Fall 2020, with its materials published through MITx '
           '(a similar course, not an equivalent for transfer)')
MWML = ('<a href="https://madewithml.com/">Made With ML</a>: a free course on taking machine learning into production: data, '
        'training, testing, serving and monitoring')
EYERISS = ('<a href="https://eyeriss.mit.edu/tutorial.html">Tutorial on Hardware Accelerators for Deep Neural Networks</a> '
           '(Emer, Sze, Chen and Yang, MIT): how accelerator hardware is designed around data movement, sparsity and flexibility')
SEP = ('<a href="https://plato.stanford.edu/entries/ethics-ai/">Ethics of Artificial Intelligence and Robotics</a>, Stanford '
       'Encyclopedia of Philosophy (revised 2026): a scholarly survey of privacy, manipulation, opacity, bias, autonomous systems, '
       'machine ethics and the moral status of AI')
UNESCO = ('<a href="https://www.unesco.org/en/artificial-intelligence/recommendation-ethics">UNESCO Recommendation on the Ethics '
          'of Artificial Intelligence</a>: the global standard adopted by 193 member states in 2021, with its values and principles')
AI4E = ('<a href="https://www.coursera.org/learn/ai-for-everyone">AI For Everyone</a> (Andrew Ng, DeepLearning.AI on Coursera): a '
        'short non-technical course on what AI can and cannot do and how AI projects are run in a business')
ONET_DS = '<a href="https://www.onetonline.org/link/summary/15-2051.00">15-2051.00 Data Scientists</a>'
ONET_SW = '<a href="https://www.onetonline.org/link/summary/15-1252.00">15-1252.00 Software Developers</a>'
ONET_HW = '<a href="https://www.onetonline.org/link/summary/17-2061.00">17-2061.00 Computer Hardware Engineers</a>'

AI_ML = """<h2>AI Integration (Optional)</h2>
<p>In a machine-learning course the AI assistant and the subject are the same technology, which makes the assistant both useful and
easy to misuse. It will write a working training loop, a scikit-learn pipeline or a plotting script in seconds, and it will also scale
the whole data set before splitting it, report accuracy on an imbalanced class without saying so, or quietly tune on the test set:
the classic errors the course teaches you to find. Treat generated code as something to audit: check where the data is split, what
the baseline is, and whether the reported metric is the one the problem needs. Be able to explain every line you hand in, follow
your instructor's policy on AI-assisted work, say when you used a tool, and do not upload personal or confidential data sets to a
third-party service.</p>"""


# =========================================================== CAI4105
def g4105():
    H = ["""<h2>Course Description</h2>
<p><strong>CAI4105 Machine Learning</strong> is the upper-division undergraduate course in machine learning: the algorithms that let a
program improve at a task by learning from data, and the practice of building, training and evaluating them. It is the course a
computer science, computer engineering or data science student takes after data structures and a first statistics course.</p>
<p><strong>Six Florida public universities and colleges carry it, all at 3 credits</strong>: Florida Gulf Coast University (from
August 2026), Florida International University, Florida SouthWestern State College (from August 2026), the University of Central
Florida (as <em>Current Topics in Machine Learning I</em>), the University of North Florida and the University of South Florida
(FIU and USF as <em>Introduction to Machine Learning</em>). The number is new: the state record shows the course was renumbered onto
the CAI (Computing: Artificial Intelligence) prefix from an older one, and every carrier's record dates from 2025 or 2026.</p>
<p>The published descriptions agree on the core and differ in emphasis:</p>
<ul>
<li><strong>University of North Florida</strong>: <em>"fundamental algorithms and programming techniques in machine learning that
enable software systems to improve their performance on certain tasks by learning from data"</em>: supervised and unsupervised
learning; decision trees and artificial neural networks for classification; linear and logistic regression; k-means and
agglomerative clustering. <em>"The course is both theoretical and practical, involving developing learning systems using
state-of-the-art machine learning tools."</em></li>
<li><strong>Florida International University</strong> and <strong>Florida Gulf Coast University</strong> (the same text):
<em>"concepts, principles, and approaches of machine learning, including classification, clustering, structured models and
recommendation system."</em> FGCU opens with <em>"An overview of machine learning algorithms and their applications."</em></li>
<li><strong>University of South Florida</strong>: an introduction to machine-learning concepts, methods, tools and applications
covering unsupervised, supervised, reinforcement and deep learning, with good practice, model evaluation and ethics.</li>
<li><strong>University of Central Florida</strong>: <em>"Machine Learning and Applications. Perception Network, BP Network,
Convolutional NN, Recurrent NN, Evolutionary Computation, and Reinforcement Learning."</em>, a neural-network-centred version
taught to engineering students.</li>
</ul>
<p>Florida SouthWestern's description could not be read for this guide.</p>""",
         outcomes([
             "Explain what machine learning is, and distinguish supervised, unsupervised and (where covered) reinforcement learning.",
             "Apply classification and regression models, such as decision trees, logistic and linear regression and neural networks, to data.",
             "Apply clustering methods such as k-means and hierarchical (agglomerative) clustering.",
             "Prepare data for learning, and evaluate a model with a held-out test set, cross-validation and metrics suited to the problem.",
             "Recognise overfitting and underfitting and use regularisation, model selection and validation to control them.",
             "Build, train and evaluate a learning system in a programming language, usually Python with standard libraries.",
         ], [
             "Build recommendation systems and structured models (FIU, FGCU).",
             "Implement and train deep networks: backpropagation, convolutional and recurrent networks (UCF; deep learning also at USF).",
             "Apply reinforcement learning and evolutionary computation (UCF; reinforcement learning also at USF).",
             "Discuss the ethics of machine learning: bias, fairness and responsible use (USF).",
             "Derive the mathematics behind the methods from linear algebra, probability and optimisation (most likely where the course requires linear algebra, as at UNF).",
         ]),
         topics([
             "The learning problem: data, features, labels, training and test sets, generalisation.",
             "Supervised learning: regression, classification, decision trees, neural networks.",
             "Unsupervised learning: clustering.",
             "Model evaluation and selection: metrics, cross-validation, the bias-variance trade-off.",
             "A machine-learning toolkit in practice (for example Python with scikit-learn).",
         ], [
             "Recommendation systems and structured models.",
             "Deep learning: convolutional and recurrent networks.",
             "Reinforcement learning; evolutionary computation.",
             "Ethics and good practice in deployed systems.",
         ]),
         """<h2>Resources &amp; Tools</h2>
<ul>
<li>Python in Jupyter or Google Colab, with NumPy, pandas, scikit-learn and Matplotlib; PyTorch or TensorFlow where the course covers
deep learning.</li>
<li>""" + SKL + """.</li>
<li>""" + GMLCC + """.</li>
<li>""" + CS229 + """.</li>
</ul>""",
         """<h2>Career Pathways</h2>
<ul>
<li>Machine learning is core preparation for data science (O*NET """ + ONET_DS + """), machine-learning engineering and AI-focused
software development (""" + ONET_SW + """).</li>
<li>In Florida these skills are in demand in defence and aerospace (Lockheed Martin, L3Harris, Northrop Grumman), simulation and
training in the Orlando corridor, financial services, health systems and logistics.</li>
<li>The course is also the usual prerequisite for graduate study in artificial intelligence and data science.</li>
</ul>""",
         """<h2>Where to Learn More</h2>
<ul>
<li>University of South Florida course inventory: <a href="https://cloud.usf.edu/academic-programs/details/prefix/CAI/code/4105">CAI 4105 Introduction to Machine Learning</a>.</li>
<li>Florida Gulf Coast University catalogue search: <a href="https://catalog.fgcu.edu/search/?P=CAI%204105">CAI 4105 Machine Learning</a>.</li>
<li>The lower-division machine-learning courses at Florida's state colleges: <a href="/courses/CAI2100C">CAI2100C</a> and
<a href="/courses/CAI2100">CAI2100</a> Machine Learning Foundations. They do not substitute for this upper-division course.</li>
<li>""" + OCW6036 + """.</li>
</ul>""",
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Florida Gulf Coast University (from Aug. 2026)', 'Machine Learning', '3', 'not published'],
             ['Florida International University', 'Introduction to Machine Learning', '3', 'not published (lecture)'],
             ['Florida SouthWestern State College (from Aug. 2026)', 'Machine Learning', '3', 'not published'],
             ['University of Central Florida', 'Current Topics in Machine Learning I', '3', 'not published; 0 laboratory hours'],
             ['University of North Florida', 'Machine Learning', '3', 'not published'],
             ['University of South Florida', 'Introduction to Machine Learning', '3', 'not published'],
         ]) + """
<p>All six carry it at 3 credits, and none publishes a contact-hour figure. The guide's 45 hours is derived from the Florida
convention for a 3-credit lecture course; FIU files it as a lecture and UCF records no laboratory hours.</p>
<h3>Prerequisites differ at every university</h3>
<table class="table table-sm">
<thead><tr><th>Institution</th><th>Published prerequisite</th></tr></thead>
<tbody>
<tr><td>University of North Florida</td><td>COP 3530 Data Structures, CAP 3784, and MAS 3105 Linear Algebra or PHZ 3113C</td></tr>
<tr><td>University of Central Florida</td><td>EEL 3801C Computer Organization and COP 3503C Computer Science II (C or better), and STA 3032 or EEL 3021</td></tr>
<tr><td>University of South Florida</td><td>CAI 4002 (C or better)</td></tr>
<tr><td>Florida International University</td><td>one introductory statistics course (STA 2023, STA 2122, STA 3033, STA 3111, STA 3145, STA 3163, STA 3193 or STA 4322)</td></tr>
<tr><td>Florida Gulf Coast University</td><td>COP 2006</td></tr>
</tbody></table>
<p>The gates range from one statistics course to data structures plus linear algebra, which says how much mathematics each version
will use. A student moving between universities should expect a different balance of theory and practice, and should ask the
receiving department whether the course already taken satisfies its own machine-learning requirement.</p>
<h3>Position in the curriculum</h3>
<p>At UNF the course is a prerequisite for the Data Science Capstone (CAP 4922). At FGCU it is an elective in the Computer Science
B.S. UCF's title, <em>Current Topics in Machine Learning I</em>, implies a second course; check the department's sequence.</p>""",
         AI_ML]
    pre = ("Differs at every university. UNF: COP3530, CAP3784 and MAS3105 or PHZ3113C. UCF: EEL3801C and COP3503C (C or "
           "better) and STA3032 or EEL3021. USF: CAI4002 (C or better). FIU: one introductory statistics course (STA2023 or "
           "equivalent). FGCU: COP2006. Expect programming in Python and some linear algebra and probability. Upper-division; "
           "the state colleges' CAI2100C/CAI2100 Machine Learning Foundations does not substitute for it.")
    save('CAI4105', 'Machine Learning', H, 3, 45, pre)


# =========================================================== CAI4104
def g4104():
    H = ["""<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Two courses on one number.</strong> The statewide title of CAI4104 is <em>Machine Learning
Hardware</em>, and that is what Florida Polytechnic University teaches on it (the University of South Florida is adding it as
<em>Hardware for Machine Learning</em> from August 2027). The University of Florida uses the same number for a different course,
<em>Machine Learning Engineering</em>, a programming course in applied machine learning. Neither hardware carrier published a
description that could be read for this guide. Check which course your institution teaches before relying on this guide.</div>
<p><strong>Three Florida public universities carry CAI4104, all at 3 credits</strong>: Florida Polytechnic University (since
August 2023), the University of Florida (since January 2025) and the University of South Florida (pending in the state system,
effective August 2027).</p>
<h3>Machine Learning Engineering (University of Florida)</h3>
<p>UF's description: <em>"Covers foundational machine learning concepts with an emphasis on applying these concepts to real-world data
through programming exercises and assignments using the relevant tools, libraries, and frameworks such as Python, Scikit-Learn,
Tensorflow, and more."</em> Prerequisite COP 3530 (Data Structures); <em>"Experience with Python is a plus but not required."</em>
It is taught by the Department of Computer &amp; Information Science &amp; Engineering, and in Spring 2027 registration opened first to
senior computing majors, then to computing majors and computer science minors, then to all UF majors.</p>
<h3>Machine Learning Hardware (Florida Polytechnic University; University of South Florida from 2027)</h3>
<p>Only the title and credits were available. A course of this title commonly covers how machine-learning workloads, chiefly neural
networks, are executed on processors: why they are dominated by matrix arithmetic and data movement, and how GPUs, tensor processors,
FPGAs and custom accelerators are designed to run them faster and with less energy. The outcomes for this reading below are what such
a course commonly covers, not the institution's published syllabus.</p>""",
         outcomes([
             "Machine Learning Engineering (UF): apply foundational machine-learning methods to real-world data in Python.",
             "Machine Learning Engineering (UF): use standard libraries and frameworks such as scikit-learn and TensorFlow to train, evaluate and compare models.",
             "Machine Learning Engineering (UF): prepare data and evaluate models with appropriate validation and metrics.",
             "Machine Learning Hardware: explain how machine-learning computations are mapped onto computing hardware.",
         ], [
             "Machine Learning Engineering, commonly covered: build an end-to-end pipeline from raw data to a deployed or reproducible model.",
             "Machine Learning Hardware, commonly covered: analyse the arithmetic and memory traffic of a neural-network layer.",
             "Machine Learning Hardware, commonly covered: compare CPUs, GPUs, FPGAs and dedicated accelerators for training and inference.",
             "Machine Learning Hardware, commonly covered: explain dataflows, reduced-precision arithmetic (quantisation) and sparsity as ways to save time and energy.",
             "Machine Learning Hardware, commonly covered: evaluate accelerator designs for throughput, latency and energy, including on edge devices.",
         ]),
         topics([
             "Machine Learning Engineering: supervised and unsupervised learning applied to real data sets.",
             "Machine Learning Engineering: Python, scikit-learn and TensorFlow.",
             "Machine Learning Engineering: data preparation, training, validation and model comparison.",
             "Machine Learning Hardware: the computational structure of neural networks and the hardware that runs them.",
         ], [
             "Machine Learning Hardware, commonly covered: GPU and tensor-processor architecture; memory hierarchy and data reuse.",
             "Machine Learning Hardware, commonly covered: FPGA and ASIC accelerators; quantisation, pruning and sparsity.",
             "Machine Learning Hardware, commonly covered: edge and embedded inference.",
             "Machine Learning Engineering, commonly covered: deep learning with a framework; reproducibility and deployment.",
         ]),
         """<h2>Resources &amp; Tools</h2>
<ul>
<li>For the UF course: Python with scikit-learn and TensorFlow, as UF's description names; """ + SKL + """.</li>
<li>For a hardware course: """ + EYERISS + """.</li>
<li>""" + MWML + """ (closer to the engineering reading).</li>
</ul>""",
         """<h2>Career Pathways</h2>
<ul>
<li>Machine Learning Engineering leads toward machine-learning engineering and data-science roles (O*NET """ + ONET_SW + """;
""" + ONET_DS + """).</li>
<li>Machine Learning Hardware leads toward computer and chip design, accelerator and embedded-systems work (O*NET """ + ONET_HW + """).
Florida's semiconductor employers, including the NeoCity district in Osceola County, and its defence-electronics employers
hire in this area.</li>
</ul>""",
         """<h2>Where to Learn More</h2>
<ul>
<li>The machine-learning course most Florida universities teach under its own number: <a href="/courses/CAI4105">CAI4105 Machine
Learning</a>.</li>
<li>""" + EYERISS + """.</li>
<li>""" + GMLCC + """.</li>
</ul>""",
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Florida Polytechnic University', 'Machine Learning Hardware', '3', 'not published'],
             ['University of Florida', 'Machine Learning Engineering', '3', 'not published'],
             ['University of South Florida (pending, from Aug. 2027)', 'Hardware for Machine Learning', '3', 'not published'],
         ]) + """
<p>All three carry it at 3 credits. No carrier publishes contact hours; the guide's 45 hours is derived from the Florida convention
for a 3-credit lecture course.</p>
<h3>One number, two subjects</h3>
<p>The two courses share a number and a credit value and almost nothing else: one is applied machine-learning programming, the other
is computer architecture for machine learning. A transfer evaluator matching on the number alone cannot tell them apart. A student who
took UF's course and moves to a program expecting the hardware course (or the reverse) has not covered the other subject, and should
carry the syllabus and ask the receiving department to evaluate it.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>In the engineering course, an assistant will produce working scikit-learn and TensorFlow code quickly, and it will also make the
errors the course teaches you to catch: leaking test data into preprocessing, reporting the wrong metric, or tuning on the test set.
Audit what it writes. In a hardware course, ask an assistant for figures such as an accelerator's throughput or a chip's memory
bandwidth and it may state numbers confidently that do not match the datasheet; check them against the vendor's published
specification. Follow your instructor's policy on AI-assisted work and say when you used a tool.</p>"""]
    pre = ("Two courses share this number. UF (Machine Learning Engineering): COP3530 Data Structures; Python experience helpful "
           "but not required; in Spring 2027 computing majors registered first. Florida Poly and, from 2027, USF (Machine "
           "Learning Hardware): prerequisites not published; expect computer organization or architecture and some machine "
           "learning. Check which course your institution teaches.")
    save('CAI4104', 'Machine Learning Hardware / Machine Learning Engineering', H, 3, 45, pre)


# =========================================================== CAI3821C / CAI3822C
def g382x(cid):
    first = cid == 'CAI3821C'
    roman, other = ('I', 'CAI3822C') if first else ('II', 'CAI3821C')
    title = 'Computational Methods and Applications for Artificial Intelligence ' + roman
    if first:
        desc = """<p>Miami Dade College's description: <em>"Computational data analysis is an essential part of artificial
intelligence (AI). This course is designed to help students develop programming skills for AI applications. Students will learn core
concepts of computational methods to solve data analysis problems, AI algorithmic methodologies, and how to test AI models."</em>
Prerequisites at Miami Dade: CAI2100C, COP1047C, MAC1105 and STA2023.</p>
<p>Miami Dade's published competencies set out the content: the computational theory behind AI and its place in the AI life cycle;
data acquisition (raw data and information, data ethics, feature engineering); descriptive analysis (sampling, sampling bias and
error, central tendency and variability, computed in Python, R or MATLAB); inferential analysis; and data visualisation
(univariate, bivariate and multivariate analysis, dashboards and key performance indicators, Python visualisation libraries).</p>"""
        out = outcomes([
            "Explain the role of computational theory and data literacy in the AI life cycle.",
            "Acquire, evaluate and categorise data, explain data ethics in collection, and engineer features for an AI model.",
            "Perform descriptive analysis: sampling, sampling bias and error, measures of central tendency and variability, computed in a programming language.",
            "Perform inferential analysis on samples of large populations and explain its role in decision-making.",
            "Explore and visualise data (univariate, bivariate, multivariate) with Python libraries, including dashboards and key performance indicators.",
        ], [
            "Use R or MATLAB in place of, or alongside, Python (Miami Dade names all three).",
            "Test AI models and AI algorithmic methods on prepared data (named in Miami Dade's description).",
        ])
        top = topics([
            "Computational theory for AI; AI in everyday life; the AI life cycle.",
            "Data acquisition, data ethics and feature engineering.",
            "Descriptive statistics in code: sampling, central tendency, variability, aggregate functions.",
            "Inferential analysis.",
            "Data exploration and visualisation; dashboards and KPIs.",
        ], [
            "R or MATLAB as alternative tools.",
            "Testing AI models.",
        ])
        pre = ("Miami Dade: CAI2100C Machine Learning Foundations, COP1047C (Python), MAC1105 College Algebra and STA2023 "
               "Statistics. Eastern Florida's prerequisites not published. Upper-division course in the colleges' AI "
               "bachelor's coursework; enrolment may be limited to students admitted to that program. Leads to CAI3822C.")
    else:
        desc = """<p>Miami Dade College's description: <em>"This course is designed for students to acquire a deeper understanding of
computational methods used in the applications of artificial intelligence (AI) with programming. The topics of this course will be a
continuation of those covered in Computational Methods and Applications for Artificial Intelligence I, with added emphasis on case
studies using machine learning."</em> Prerequisite: CAI3821C.</p>
<p>Miami Dade's competencies: data structures used in AI (data frames, lists and arrays in Python); dimensionality reduction and
feature extraction (principal component analysis, singular value decomposition, linear discriminant analysis); decision trees and
random forests, including feature importance, and distributional learning; model evaluation (accuracy, precision, recall and F1,
bias and unbalanced results, underfitting and overfitting); optimisation by gradient descent and the training of neural networks;
and supervised and unsupervised methods including k-nearest neighbours and k-means clustering.</p>"""
        out = outcomes([
            "Represent and manipulate data in the structures AI programs use (arrays, lists, data frames) in Python.",
            "Apply dimensionality reduction and feature extraction: principal component analysis, singular value decomposition and linear discriminant analysis.",
            "Apply decision trees and random forests, including feature-importance computation.",
            "Evaluate models with accuracy, precision, recall and F1; identify and address bias, class imbalance, underfitting and overfitting.",
            "Explain and apply gradient descent and its variants, the learning rate, and techniques for training and optimising neural networks.",
            "Distinguish supervised from unsupervised learning and apply k-nearest neighbours and k-means clustering.",
        ], [
            "Work machine-learning case studies from industry (the added emphasis named in Miami Dade's description).",
            "Explain distributional learning and its applications (Miami Dade).",
        ])
        top = topics([
            "Data structures for AI in Python.",
            "Dimensionality reduction: PCA, SVD, LDA.",
            "Decision trees, random forests, feature importance.",
            "Model evaluation metrics; bias and imbalance; underfitting and overfitting.",
            "Gradient descent and neural-network optimisation.",
            "Supervised and unsupervised learning: k-NN, k-means.",
        ], [
            "Machine-learning case studies.",
            "Distributional learning.",
        ])
        pre = ("CAI3821C Computational Methods and Applications for AI I (Miami Dade), which itself requires CAI2100C, COP1047C, "
               "MAC1105 and STA2023. Eastern Florida's prerequisites not published. Upper-division course in the colleges' AI "
               "bachelor's coursework; enrolment may be limited to students admitted to that program.")
    efsc_t = 'Computational Methods &amp; Applications ' + ('1' if first else '2')
    efsc_d = 'from Aug. 2026' if first else 'from Mar. 2026'
    H = ["""<h2>Course Description</h2>
<p><strong>""" + cid + ' ' + title + """</strong> is """ + (
        "the first of a two-course sequence in the computational and statistical methods behind artificial intelligence, taught in "
        "Python as a combined lecture-and-laboratory course." if first else
        "the second of a two-course sequence in the computational methods behind artificial intelligence: it moves from the data "
        "analysis of part I to the machine-learning methods built on it, taught in Python as a combined lecture-and-laboratory course.") + """
It is an upper-division (3000-level) course taught by state colleges in their bachelor's-level AI coursework.</p>
<p><strong>Two Florida public colleges carry it, both at 3 credits</strong>: Miami Dade College (since January 2023) and Eastern
Florida State College (""" + efsc_d + """, as <em>""" + efsc_t + """</em>). Eastern Florida's 2026-2027 catalogue
(published August 2026) does not yet list it, so Miami Dade's description and competencies are the basis of this guide.</p>
""" + desc, out, top,
         """<h2>Resources &amp; Tools</h2>
<ul>
<li>Python in Jupyter or Google Colab with NumPy, pandas, Matplotlib or Seaborn""" + (", and scikit-learn" if not first else "") + """;
Miami Dade's competencies also allow R or MATLAB.</li>
<li>""" + SKL + """.</li>
<li>""" + GMLCC + """.</li>
</ul>""",
         """<h2>Career Pathways</h2>
<ul>
<li>The sequence prepares students for data analyst, data scientist and machine-learning roles (O*NET """ + ONET_DS + """).</li>
<li>In South Florida and on the Space Coast these skills are used in finance and banking, health care, logistics and trade,
tourism, and aerospace and defence.</li>
</ul>""",
         """<h2>Where to Learn More</h2>
<ul>
<li>Miami Dade College's course competencies: <a href="https://www.mdc.edu/asa/documents/competencies/pdf/""" + cid +
         "%20Computational%20Methods%20and%20Applications%20for%20Artificial%20Intelligence%20" + ('1' if first else '2') +
         '.pdf">' + cid + ' ' + title.replace(' ' + roman, ' ' + ('1' if first else '2')) + """</a> (PDF, updated Fall 2025).</li>
<li>The other half of the sequence: <a href="/courses/""" + other + '">' + other + """</a>. The machine-learning course before it:
<a href="/courses/CAI2100C">CAI2100C Machine Learning Foundations</a>. The universities' upper-division machine-learning course:
<a href="/courses/CAI4105">CAI4105 Machine Learning</a>.</li>
<li>""" + OCW6036 + """.</li>
</ul>""",
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Miami Dade College', title.replace(' ' + roman, ' ' + ('1' if first else '2')), '3', 'not published'],
             ['Eastern Florida State College (' + efsc_d + ')', efsc_t, '3', 'not published'],
         ]) + """
<p>Both carry it at 3 credits, and neither publishes contact hours. The guide's 60 hours is derived from the Florida convention for a
3-credit combined lecture-and-laboratory (<code>C</code>) course.</p>
<h3>An upper-division course at a state college</h3>
<p>Florida College System institutions with bachelor's degree authority offer 3000- and 4000-level courses. Two consequences:
enrolment may be limited to students admitted to the college's bachelor's program, and a student moving to a university should
ask for a written evaluation of how these courses count toward its degree.</p>
<h3>An odd order of dates</h3>
<p>Eastern Florida's state record lists part II from March 2026 and part I from August 2026. Taking part II needs part I, so check
which of the two the college is running in a given term.</p>""",
         AI_ML]
    save(cid, title, H, 3, 60, pre)


# =========================================================== CAI2820C / CAI2820
def g2820(cid):
    combined = cid == 'CAI2820C'
    other = 'CAI2820' if combined else 'CAI2820C'
    mdc = """<li><strong>Miami Dade College</strong> (CAI2820C; Palm Beach State's CAI2820 description opens with the same sentence
and describes the same end-to-end team project): <em>"A lower division
course for students majoring in Applied Artificial Intelligence (AI). Students will demonstrate competence to scope, acquire/explore
data, model, evaluate, and deploy an AI/machine learning solution in a team environment. Students will create and present a code or
no-code AI solution. Must be taken during the last semester before graduation."</em> Miami Dade's prerequisites are CAI2300C and
CAI2840C; Palm Beach State's is CAP2751 (C or better).</li>"""
    nw = """<li><strong>Northwest Florida State College</strong> (CAI2820, titled <em>Artificial Intelligence (AI) Applications</em>):
<em>"The purpose of this course is to assist students in deepening understanding for application of AI and to explore methods and
tools utilized to build AI models. The content includes but is not limited to foundational knowledge and skills related to methods
and software used to develop AI applications using data sets."</em> Its record shows 3 lecture hours and no laboratory hours a week,
although the description says instruction is given in a laboratory setting.</li>"""
    if combined:
        intro = """<p><strong>CAI2820C Artificial Intelligence Applications Solutions</strong> is, at Miami Dade College, the capstone
of its Applied Artificial Intelligence associate program: a team project that takes an AI or machine-learning solution through the whole life cycle,
from scoping the problem and acquiring data to modelling, evaluation, deployment and a public presentation. The <code>C</code> marks
a combined lecture-and-laboratory course.</p>
<p><strong>Four Florida public colleges carry it</strong>: Miami Dade College, Eastern Florida State College (from March 2026, as
<em>AI Applications Solutions 1</em>) and Pensacola State College at 3 credits, and <strong>Tallahassee State College at 4
credits</strong>. Three more carry the same statewide title on the lecture number <a href="/courses/CAI2820">CAI2820</a>.</p>"""
    else:
        intro = """<p><strong>CAI2820 Artificial Intelligence Applications Solutions</strong> is a late-program course in the colleges'
applied AI associate programs, built around applying AI methods to real data sets. At Palm Beach State it is a team project taken
through the whole AI life cycle, the same project Miami Dade runs as its capstone on the combined number.</p>
<p><strong>Three Florida public colleges carry it, all at 3 credits</strong>: Florida Gateway College (from August 2026), Northwest
Florida State College (as <em>Artificial Intelligence (AI) Applications</em>) and Palm Beach State College. Four more carry the same
statewide title as <a href="/courses/CAI2820C">CAI2820C</a>, the combined lecture-and-laboratory form.</p>"""
    H = ["<h2>Course Description</h2>\n" + intro + """
<p>Two descriptions were read, and they show two emphases:</p>
<ul>
""" + mdc + "\n" + nw + """
</ul>
<p>So most carriers teach it as a project capstone, and Northwest Florida State as a broader applications course. Miami Dade's
competency list is the most detailed published outline and is the basis of the outcomes below.</p>""",
         outcomes([
             "Scope an AI project: define its purpose, deliverables, milestones and the quantifiable criteria for acceptance, in a formal statement of work.",
             "Work through the AI project life cycle: problem definition, data acquisition, exploration and visualisation, model development, evaluation and deployment.",
             "Build and present a working code or no-code AI/machine-learning solution, documenting each phase.",
             "Work effectively in a project team with defined roles and regular communication.",
             "Assess the ethical considerations, security needs and potential pitfalls of deploying an AI solution.",
         ], [
             "Apply human-centred design, socially responsible computing and design thinking to the solution (Miami Dade).",
             "Present dashboards and data visualisations as part of the deployed solution (Miami Dade).",
             "Use supervised, unsupervised and reinforcement learning models on common industry problems (Miami Dade).",
             "Explore the methods and software used to build AI applications from data sets, as a course rather than a capstone (Northwest Florida State).",
         ]),
         topics([
             "Project scoping, requirements and statements of work.",
             "The AI project life cycle from problem to deployment.",
             "Model development and evaluation on a real data set.",
             "Team roles, communication and project management.",
             "Ethics, security and risks of deployed AI.",
         ], [
             "Human-centred design and design thinking.",
             "Dashboards and data visualisation.",
             "No-code and low-code AI platforms.",
             "Recent trends affecting AI applications.",
         ]),
         """<h2>Resources &amp; Tools</h2>
<ul>
<li>Python with the libraries used earlier in the program (pandas, scikit-learn, and a deep-learning framework where the project needs
one), or a no-code machine-learning platform, which Miami Dade explicitly allows.</li>
<li>Dashboard and visualisation tools for presenting results.</li>
<li>The """ + NIST + """, a useful checklist for the project's risk and ethics section.</li>
<li>""" + MWML + """.</li>
</ul>""",
         """<h2>Career Pathways</h2>
<ul>
<li>The A.S. in Applied Artificial Intelligence prepares graduates for entry-level AI, data and machine-learning technician roles; the
capstone project is often the portfolio piece shown to employers.</li>
<li>Graduates continuing to a bachelor's degree move toward data science and AI engineering (O*NET """ + ONET_DS + """).</li>
</ul>""",
         """<h2>Where to Learn More</h2>
<ul>
<li>Miami Dade College's course competencies: <a href="https://www.mdc.edu/asa/documents/competencies/pdf/CAI2820C%20Artificial%20Intelligence%20Applications%20Solutions.pdf">CAI2820C Artificial Intelligence Applications Solutions</a> (PDF, updated Fall 2025).</li>
<li>Palm Beach State College's catalogue entry: <a href="https://palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/cai-computers/2000/cai2820/">CAI2820 Artificial Intelligence Applications Solutions</a>.</li>
<li>The same course in its other packaging: <a href="/courses/""" + other + '">' + other + """</a>. The courses that lead to it at
Miami Dade: <a href="/courses/CAI2300C">CAI2300C</a> (natural language processing) and <a href="/courses/CAI2840C">CAI2840C</a>
(computer vision).</li>
<li>""" + GMLCC + """.</li>
</ul>""",
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + (
             "<p><strong>CAI2820C</strong> (this number):</p>\n" + table([
                 ['Eastern Florida State College (from Mar. 2026)', 'AI Applications Solutions 1', '3', 'not published'],
                 ['Miami Dade College', 'Artificial Intelligence Applications Solutions', '3', 'not published'],
                 ['Pensacola State College', 'Artificial Intelligence Application Solutions', '3', 'not published'],
                 ['Tallahassee State College', 'Artificial Intelligence Application Solutions', '<strong>4</strong>', 'not published'],
             ]) + """
<p><strong>CAI2820</strong> (the lecture form): Florida Gateway, Northwest Florida State and Palm Beach State, all at 3 credits.</p>
<p>No carrier of the <code>C</code> form publishes contact hours. The guide's 60 hours is derived from the Florida convention for a
3-credit combined course; Tallahassee State's 4-credit version would run correspondingly longer. A student moving between
Tallahassee State and another college is a credit long or short against the other's program.</p>"""
             if combined else
             "<p><strong>CAI2820</strong> (this number):</p>\n" + table([
                 ['Florida Gateway College (from Aug. 2026)', 'Artificial Intelligence Application Solutions', '3', 'not published'],
                 ['Northwest Florida State College', 'Artificial Intelligence (AI) Applications', '3', '3 a week lecture, 0 laboratory'],
                 ['Palm Beach State College', 'Artificial Intelligence Applications Solutions', '3', 'not published'],
             ]) + """
<p><strong>CAI2820C</strong> (the combined form): Eastern Florida, Miami Dade and Pensacola State at 3 credits, Tallahassee State at
4.</p>
<p>All three carriers of this number give it 3 credits. The guide's 45 hours follows Northwest Florida State's 3 lecture hours a week
and the Florida convention for a 3-credit lecture course.</p>""") + """
<h3>Two packagings of one course</h3>
<p>CAI2820 and CAI2820C carry the same statewide title, and no college carries both; they are two ways of scheduling the same course,
and either completes it for transfer. The real difference between carriers is emphasis (a capstone at Miami Dade and Palm Beach
State, an applications course at Northwest Florida State), and at Tallahassee State, the credit value.</p>
<h3>Timing</h3>
<p>Miami Dade requires it in the last semester before graduation, after natural language processing and computer vision. Plan the
program so the prerequisites are complete in time; missing one can delay graduation by a term.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>A capstone in AI is a place where AI tools are part of the work, and where the team is responsible for what they produce. Use
assistants to draft code, documentation and slides, but test the model the team ships: check the data split, the baseline, the metric
the client actually needs and how the model fails on the cases that matter. Record which tools were used and for what, as part of
the project documentation. Do not put a partner organisation's confidential data into a third-party service without permission, and
follow your instructor's policy on AI-assisted work.</p>"""]
    if combined:
        pre = ("Miami Dade: CAI2300C (natural language processing) and CAI2840C (computer vision), and it must be taken in the "
               "last semester before graduation. Other carriers' prerequisites not published; expect the program's earlier AI "
               "and Python courses. Tallahassee State carries it at 4 credits, the others at 3. The lecture form CAI2820 "
               "(Florida Gateway, Northwest Florida State, Palm Beach State) completes the same course.")
    else:
        pre = ("Palm Beach State: CAP2751 with a C or better; there it is an end-to-end team project like Miami Dade's capstone. "
               "Northwest Florida State and Florida Gateway: prerequisites not published; expect the program's earlier AI and "
               "Python courses. The combined form CAI2820C (Eastern Florida, Miami Dade, Pensacola State; Tallahassee State at "
               "4 credits) completes the same course.")
    save(cid, 'Artificial Intelligence Applications Solutions', H, 3, 60 if combined else 45, pre)


# =========================================================== CAI2800
def g2800():
    H = ["""<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Limited information.</strong> Two colleges offer CAI2800 in Florida's public colleges and
universities. Lake-Sumter State College publishes a short description; Hillsborough College's could not be read for this guide. This
guide sets out what the record shows and what a course of this kind commonly covers. Check the college's syllabus before relying on
it.</div>
<p><strong>CAI2800 Artificial Intelligence for Business Solutions</strong> introduces artificial intelligence and machine learning as
business tools: the algorithms behind data-driven predictions and how companies use them in customer service, sales and marketing.
<strong>Two Florida public colleges carry it, both at 3 credits and under the statewide title</strong>: Hillsborough College (since
August 2024) and Lake-Sumter State College (since August 2024).</p>
<p>Lake-Sumter's description: <em>"This course explores how Artificial Intelligence (AI) and machine learning can revolutionize
business solutions. Learn the foundational algorithms used to make data-driven predictions, like classifying customers or identifying
trends. Discover how AI is transforming industries by optimizing customer service, boosting sales, and creating targeted marketing
campaigns. Gain the knowledge to leverage AI and turn data into a powerful business advantage."</em> Its prerequisite is CAI 1000
with a C or higher, which may also be taken at the same time.</p>""",
         outcomes([
             "Describe the foundational machine-learning algorithms used for data-driven predictions, such as classifying customers and identifying trends.",
             "Explain how AI is applied in business functions, including customer service, sales and marketing.",
             "Identify where AI could add value in an organisation's use of its data.",
         ], [
             "Commonly covered: use a no-code or low-code tool to build a simple predictive model on business data.",
             "Commonly covered: segment customers, forecast sales or score leads, and interpret the results for a manager.",
             "Commonly covered: use generative AI tools for business writing, analysis and customer interaction, and judge their output.",
             "Commonly covered: assess the cost, risk, privacy and ethical questions of adopting AI, and plan how a business would introduce it.",
         ]),
         topics([
             "AI and machine learning for business: concepts and vocabulary.",
             "Prediction from data: classification and trend identification.",
             "AI in customer service, sales and marketing.",
         ], [
             "Commonly covered: customer segmentation and recommendation; forecasting.",
             "Commonly covered: generative AI in the workplace.",
             "Commonly covered: AI strategy, adoption and return on investment.",
             "Commonly covered: data privacy, bias and responsible use in business.",
         ]),
         """<h2>Resources &amp; Tools</h2>
<ul>
<li>Spreadsheet and no-code analytics or machine-learning tools, and widely available generative AI assistants; some sections may use
introductory Python.</li>
<li>""" + AI4E + """.</li>
<li>The """ + NIST + """.</li>
</ul>""",
         """<h2>Career Pathways</h2>
<ul>
<li>The course serves business, marketing, management and AI students who will use AI tools at work rather than build them: analysts,
marketing and sales specialists, managers and small-business owners.</li>
<li>Within the colleges' AI sequences it sits beside machine learning (<a href="/courses/CAI2100">CAI2100</a>), natural language
processing and computer vision, all of which Lake-Sumter gates on CAI 1000.</li>
</ul>""",
         """<h2>Where to Learn More</h2>
<ul>
<li>Lake-Sumter State College's CAI courses: <a href="https://lssc-public.courseleaf.com/courses/cai/">CAI course descriptions</a>
(2026-2027).</li>
<li>The same subject in Florida under other numbers: <a href="/courses/CAI4824C">CAI4824C Artificial Intelligence for Business</a>
(Broward, upper division) and the first course Lake-Sumter requires, <a href="/courses/CAI1000">CAI1000 Introduction to Artificial
Intelligence</a>.</li>
<li>""" + AI4E + """ (a similar course, not an equivalent for transfer).</li>
<li>""" + EOAI + """.</li>
</ul>""",
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Hillsborough College', 'Artificial Intelligence for Business Solutions', '3', 'not published'],
             ['Lake-Sumter State College', 'Artificial Intelligence for Business Solutions', '3', 'not published'],
         ]) + """
<p>Both carry it at 3 credits under the statewide title. Neither publishes contact hours; the guide's 45 hours is derived from the
Florida convention for a 3-credit lecture course.</p>
<h3>Prerequisites</h3>
<p>Lake-Sumter requires CAI 1000 Introduction to Artificial Intelligence with a C or higher, and allows it to be taken at the same
time. Hillsborough's prerequisites could not be read.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>A business course about AI will have students using AI tools, and the skill being taught is judgement about them. A chat model
will produce a confident marketing plan, a sales forecast or a summary of customer feedback; check the numbers against the data,
ask what it was not told, and be alert to biased targeting, such as a model that learns to exclude a group of customers. Do not paste
customer records, financial data or other confidential business information into a public tool, and follow your instructor's policy
on AI-assisted work.</p>"""]
    pre = ("Lake-Sumter: CAI1000 Introduction to Artificial Intelligence with a C or higher, which may be taken as a corequisite. "
           "Hillsborough's prerequisites not published. Written for students who will use AI in business rather than build it; "
           "little or no programming expected.")
    save('CAI2800', 'Artificial Intelligence for Business Solutions', H, 3, 45, pre)


# =========================================================== CAI1020
def g1020():
    H = ["""<h2>Course Description</h2>
<p><strong>CAI1020 Artificial Intelligence (AI) Ethics</strong> examines artificial intelligence philosophically: the ideas and
reasoning behind it, the problems it creates, solves or transforms, and its ethical, social and cultural effects. It is a
lower-division course in the colleges' AI programs, closer in method to a philosophy course than to a programming one.</p>
<p><strong>Three Florida public colleges carry it, all at 3 credits</strong>: Florida Gateway College (from August 2026), Lake-Sumter
State College (as <em>Philosophy of Artificial Intelligence</em>) and Northwest Florida State College (since December 2023).</p>
<p>The two descriptions read share their wording and differ in emphasis:</p>
<ul>
<li><strong>Northwest Florida State College</strong>: <em>"The study of ideas and their logical structure, including arguments and
investigations about abstract and real phenomena pertaining to Artificial Intelligence and its applications. The course includes
logic, aesthetics, epistemology, metaphysics, symbolism and applications to the theoretical foundations and methods as applied in the
use and development of Artificial Intelligence in various disciplines. Students will explore the basic building blocks and components
of AI and the problems created, aggravated, or transformed by its use. It is intended that students will reflect on the ethical,
social, and cultural impact of AI by focusing on the issues by and brought about by professionals in the field, society, and various
institutions."</em> (The college's entry heads this text with the number CAI 1001, a slip; the record is CAI 1020.)</li>
<li><strong>Lake-Sumter State College</strong>: <em>"This course explores the fundamental ideas and reasoning behind artificial
intelligence (AI) by examining the building blocks and components of AI, along with the problems it creates, solves, or alters. The
course emphasizes the ethical, social, and cultural impact of AI, considering the issues raised by professionals, society, and
institutions."</em></li>
</ul>
<p>So the statewide title says ethics, Lake-Sumter's says philosophy, and both descriptions cover both: philosophical method
(logic, epistemology, metaphysics) applied to AI, and the ethical and social questions it raises.</p>""",
         outcomes([
             "Analyse and construct arguments about artificial intelligence, using the tools of logic.",
             "Describe the basic building blocks and components of AI systems, at a level that supports ethical analysis.",
             "Identify problems that AI creates, aggravates or transforms, and analyse them using ethical theories.",
             "Evaluate the ethical, social and cultural impact of AI, including the issues raised by professionals in the field, by society and by institutions.",
         ], [
             "Apply epistemology, metaphysics and aesthetics to questions about AI: what a system can know, whether a machine can think or understand, and the status of AI-generated art (Northwest Florida State).",
             "Commonly covered: analyse bias and fairness, privacy and surveillance, transparency and explanation, and accountability for automated decisions.",
             "Commonly covered: evaluate effects of AI on work, education, creativity and democratic life.",
             "Commonly covered: compare current governance frameworks, such as the NIST AI Risk Management Framework and UNESCO's Recommendation on the Ethics of AI.",
         ]),
         topics([
             "Logic and argument about AI.",
             "What AI is: its components and how its outputs are produced.",
             "Ethical theories applied to AI.",
             "Social and cultural impact of AI; professional responsibility.",
         ], [
             "Philosophy of mind: can machines think?; knowledge and AI.",
             "AI-generated art and aesthetics.",
             "Commonly covered: bias, privacy, transparency, accountability; autonomous systems.",
             "Commonly covered: AI governance and regulation.",
         ]),
         """<h2>Resources &amp; Tools</h2>
<ul>
<li>""" + SEP + """.</li>
<li>""" + UNESCO + """.</li>
<li>The """ + NIST + """.</li>
<li>Case studies drawn from current news; and access to an AI assistant, since several ethical questions are easiest to study by
watching one work.</li>
</ul>""",
         """<h2>Career Pathways</h2>
<ul>
<li>The course is part of the colleges' AI A.S. programs and certificates, where it prepares technicians and developers to recognise the
ethical and legal questions their work raises.</li>
<li>Ethical and responsible-AI judgement is increasingly expected in AI governance, compliance, policy and product roles, and of anyone
who deploys AI in business, health care, education or government.</li>
</ul>""",
         """<h2>Where to Learn More</h2>
<ul>
<li>Lake-Sumter State College's CAI courses: <a href="https://lssc-public.courseleaf.com/courses/cai/">CAI course descriptions</a>
(2026-2027).</li>
<li>The first AI course these programs build on: <a href="/courses/CAI1000">CAI1000 Introduction to Artificial Intelligence</a>, which
Lake-Sumter requires, and <a href="/courses/CAI1001">CAI1001 Artificial Intelligence (AI) Thinking</a>; the general-education AI
course at UWF, <a href="/courses/CAI2004">CAI2004 AI Literacy</a>.</li>
<li>""" + SEP + """.</li>
<li>""" + EOAI + """.</li>
</ul>""",
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Florida Gateway College (from Aug. 2026)', 'Artificial Intelligence (AI) Ethics', '3', 'not published'],
             ['Lake-Sumter State College', 'Philosophy of Artificial Intelligence', '3', 'not published'],
             ['Northwest Florida State College', 'Artificial Intelligence (AI) Ethics', '3', '3 a week lecture, 0 laboratory'],
         ]) + """
<p>All three carry it at 3 credits. The guide's 45 hours follows Northwest Florida State's 3 lecture hours a week.</p>
<h3>Prerequisites</h3>
<p>Lake-Sumter requires CAI 1000 with a C or higher, which may be taken at the same time. Northwest Florida State lists none, and
Florida Gateway's were not available.</p>
<h3>Not general education</h3>
<p>Although the course reads like a humanities course, the state record does not designate it as meeting a general-education
humanities requirement at any carrier. Expect it to count as an elective or as a requirement of an AI program, not toward the
humanities core; check the catalogue.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>An ethics-of-AI course can study its subject directly. Ask an assistant a contested moral question and notice how it frames it,
what it treats as settled, and where its answer may reflect the data and instructions it was trained on rather than an argument. It
will write a fluent essay on the trolley problem and invent a citation to support it; verify every source. Arguments you hand in must
be your own, and the course is a good place to work out when using an AI tool is honest and when it is not: follow your instructor's
policy and say when you used one.</p>"""]
    pre = ("Lake-Sumter: CAI1000 Introduction to AI with a C or higher, which may be taken as a corequisite. Northwest Florida "
           "State: none listed. Florida Gateway: not published. No programming required; expect reading, discussion and "
           "argumentative writing. Not designated as general-education humanities at any carrier.")
    save('CAI1020', 'Artificial Intelligence (AI) Ethics', H, 3, 45, pre)


CS224N = ('<a href="https://web.stanford.edu/class/cs224n/">Stanford CS224N, Natural Language Processing with Deep Learning</a>: '
          'a university course covering deep learning for language and current research on large language models (a similar '
          'course, not an equivalent for transfer)')
HF = ('<a href="https://huggingface.co/learn/llm-course/chapter1/1">Hugging Face LLM Course</a>: free lessons on transformer '
      'language models and the Hugging Face libraries')
PEG = ('<a href="https://www.promptingguide.ai/">Prompt Engineering Guide</a> (DAIR.AI): techniques for prompting language models, '
       'with references to the research behind them')


# =========================================================== CAI5026 (added mid-run)
def g5026():
    H = ["""<h2>Course Description</h2>
<p><strong>CAI5026</strong> is a graduate course on the ethics of artificial intelligence: the risks AI systems raise (bias,
disinformation, privacy, opacity), the responsibilities of the people who build and deploy them, and how society and law respond.
<strong>Three Florida public universities carry it, all at 3 credits, each under its own title</strong>: Florida International
University (<em>Artificial Intelligence Ethics and Impact</em>, from August 2025), the University of Florida (<em>AI Ethics and
Alignment in Health</em>, from August 2024) and the University of South Florida (<em>Ethical Issues in Artificial Intelligence</em>,
from August 2025).</p>
<ul>
<li><strong>Florida International University</strong> (College of Engineering and Computing; fall term only): <em>"Artificial
intelligence (AI) and its applications continue to evolve and expand, informing decision-making and generating new content. However,
AI can also raise questions about issues like bias, disinformation, and privacy. Given the potential implications, it is important to
consider the role of ethics and the responsibilities of humans. This course will explore the scope of AI, discuss how to anticipate
risks and safeguard users rights, and reflect on how choices made could impact society."</em></li>
<li><strong>University of South Florida</strong>: an introduction to ethical issues and professional responsibilities arising in
artificial intelligence, in which students develop ethical solutions to real-world problems and present them. No prerequisites.</li>
<li><strong>University of Florida</strong>, a required core course of the M.S. in Artificial Intelligence in Biomedical and Health
Sciences (from the program proposal): <em>"an in-depth exploration of the intersection between Artificial Intelligence (AI) and
society, with a focus on alignment, ethics, economic implications, and legal policy"</em>, covering bias, fairness, transparency,
accountability and privacy; economic disruption and the equitable distribution of AI's benefits; legal and regulatory frameworks
(data protection, intellectual property, liability); and national and international policy for responsible AI.</li>
</ul>
<p>The three agree on the core of AI ethics. UF's version is set in health care and adds alignment, economics and law; USF's is built
around professional responsibility and student-presented solutions.</p>""",
         outcomes([
             "Analyse ethical issues raised by AI systems, including bias and fairness, disinformation, privacy, transparency and accountability.",
             "Anticipate the risks of an AI application and propose safeguards for the rights of the people it affects.",
             "Explain the professional responsibilities of those who design, build and deploy AI.",
             "Develop and defend an ethical solution to a real-world AI problem.",
         ], [
             "Analyse AI alignment, the economic effects of AI and strategies for equitable distribution of its benefits (UF).",
             "Examine legal and regulatory frameworks for AI: data protection, intellectual property, liability (UF).",
             "Apply AI ethics to clinical and biomedical settings (UF).",
             "Present ethical analyses and solutions to an audience (USF).",
         ]),
         topics([
             "The scope of AI and how its decisions and content are produced.",
             "Bias, fairness, disinformation, privacy, transparency, accountability.",
             "Professional responsibility and risk anticipation.",
             "Case studies of deployed AI systems.",
         ], [
             "Alignment; economic impact; law and regulation; international policy (UF).",
             "AI in health care (UF).",
         ]),
         """<h2>Resources &amp; Tools</h2>
<ul>
<li>""" + SEP + """.</li>
<li>""" + UNESCO + """.</li>
<li>The """ + NIST + """.</li>
</ul>""",
         """<h2>Career Pathways</h2>
<ul>
<li>Responsible-AI, AI governance, risk and compliance, and policy roles; and the ethical judgement now expected of AI engineers and
data scientists (O*NET """ + ONET_DS + """).</li>
<li>UF's version serves clinical AI and health-informatics careers, where patient safety, privacy law and equity are central.</li>
</ul>""",
         """<h2>Where to Learn More</h2>
<ul>
<li>University of South Florida course inventory: <a href="https://cloud.usf.edu/academic-programs/details/prefix/CAI/code/5026">CAI 5026 Ethical Issues in Artificial Intelligence</a>.</li>
<li>UF's program proposal, with the course description: <a href="https://fora.aa.ufl.edu/docs/78/2024-2025/19698%20MED%20-%20Artificial%20Intelligence%20in%20Biomedical%20and%20Health%20Sciences%20major%20for%20MS%20-%208-22-24%20update.pdf">UF AIBHS M.S. proposal (PDF)</a>.</li>
<li>The undergraduate course on the same subject at Florida's state colleges: <a href="/courses/CAI1020">CAI1020 Artificial
Intelligence (AI) Ethics</a>. UF's companion AIBHS course: <a href="/courses/CAI5720">CAI5720 Fundamentals of AI in Medicine I</a>.</li>
<li>""" + SEP + """.</li>
</ul>""",
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Florida International University (from Aug. 2025)', 'Artificial Intelligence Ethics and Impact', '3', 'not published (lecture; fall only)'],
             ['University of Florida (from Aug. 2024)', 'AI Ethics and Alignment in Health', '3', 'not published'],
             ['University of South Florida (from Aug. 2025)', 'Ethical Issues in Artificial Intelligence', '3', 'not published'],
         ]) + """
<p>All three carry it at 3 credits. None publishes contact hours; the guide's 45 hours is derived from the Florida convention for a
3-credit lecture course.</p>
<h3>Graduate credit and transfer</h3>
<p>This is a graduate course. Graduate programs accept transfer credit by petition and usually limit how much; UF's AIBHS program
considers it case by case in the first term. A student who took one university's version should ask the next program to evaluate it,
especially between UF's health-focused version and the general ones.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>An AI ethics course can use AI tools as case material: ask a model about a contested question and examine what it assumes, what it
omits and how its training and instructions shape the answer. It will also invent citations to court cases, regulations and papers
with complete confidence; verify every source. Arguments you submit must be your own; follow your instructor's policy and say when
you used a tool. Never put patient or other protected data into a public AI service.</p>"""]
    pre = ("Graduate standing. USF: no prerequisites. FIU: none published (fall term only). UF: part of the M.S. in AI in "
           "Biomedical and Health Sciences, normally taken by students admitted to it. Three titles, one subject; UF's "
           "version is set in health care.")
    save('CAI5026', 'Ethics of Artificial Intelligence (graduate)', H, 3, 45, pre)


# =========================================================== CAI5335 (added mid-run)
def g5335():
    H = ["""<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Limited information.</strong> Two universities offer CAI5335 in Florida's public colleges
and universities. The University of South Florida publishes a one-sentence description; the University of West Florida's (from
August 2026) could not be read for this guide. This guide sets out what the record shows and what a course of this kind commonly
covers. Check the university's syllabus before relying on it.</div>
<p><strong>CAI5335</strong> is a graduate introduction to <strong>large language models</strong> (LLMs), the transformer-based
models behind ChatGPT, Claude, Gemini and Llama. <strong>Two Florida public universities carry it, both at 3 credits</strong>: the
University of South Florida (<em>Introduction to Large Language Models</em>, from August 2025) and the University of West Florida
(<em>Foundations of Large Language Models (LLMs)</em>, from August 2026).</p>
<p>USF's description introduces research advances in state-of-the-art natural language processing (NLP) models and methods, building
up to large language models. It lists no prerequisites.</p>""",
         outcomes([
             "Explain how modern NLP models represent and generate language, up to the transformer architecture behind large language models.",
             "Describe recent research advances in NLP and LLMs.",
         ], [
             "Commonly covered: explain pretraining, fine-tuning and instruction tuning, and alignment from human feedback.",
             "Commonly covered: use and adapt pretrained models with a library such as Hugging Face Transformers.",
             "Commonly covered: build retrieval-augmented generation and prompting pipelines, and evaluate them.",
             "Commonly covered: evaluate LLM output, including fabrication (\"hallucination\"), bias and safety risks.",
             "Commonly covered: read and present current research papers.",
         ]),
         topics([
             "Language modelling and word representations.",
             "Neural NLP models and the transformer.",
             "Large language models: what they are and how they are built.",
         ], [
             "Commonly covered: pretraining, fine-tuning, parameter-efficient adaptation.",
             "Commonly covered: prompting, retrieval-augmented generation, agents.",
             "Commonly covered: evaluation, safety and ethics of LLMs.",
         ]),
         """<h2>Resources &amp; Tools</h2>
<ul>
<li>Python with PyTorch and the Hugging Face libraries; GPU access through a university cluster or a cloud notebook.</li>
<li>""" + HF + """.</li>
<li>""" + CS224N + """.</li>
</ul>""",
         """<h2>Career Pathways</h2>
<ul>
<li>Machine-learning and NLP engineering, applied AI development and research roles (O*NET """ + ONET_DS + """;
""" + ONET_SW + """).</li>
<li>The course is also a foundation for doctoral research in natural language processing.</li>
</ul>""",
         """<h2>Where to Learn More</h2>
<ul>
<li>University of South Florida course inventory: <a href="https://cloud.usf.edu/academic-programs/details/prefix/CAI/code/5335">CAI 5335 Introduction to Large Language Models</a>.</li>
<li>The undergraduate courses on the subject at Florida's state colleges: <a href="/courses/CAI2300">CAI2300</a> and
<a href="/courses/CAI2300C">CAI2300C</a> Introduction to Natural Language Processing, and <a href="/courses/CAI2220">CAI2220</a>
Introduction to Prompt Engineering.</li>
<li>""" + CS224N + """.</li>
<li>""" + PEG + """.</li>
</ul>""",
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['University of South Florida (from Aug. 2025)', 'Introduction to Large Language Models', '3', 'not published'],
             ['University of West Florida (from Aug. 2026)', 'Foundations of Large Language Models (LLMs)', '3', 'not published'],
         ]) + """
<p>Both carry it at 3 credits. Neither publishes contact hours; the guide's 45 hours is derived from the Florida convention for a
3-credit lecture course.</p>
<h3>Prerequisites</h3>
<p>USF lists none, but a course built on NLP research assumes Python, machine learning and the linear algebra and probability it
uses. Students without them should ask the instructor before enrolling. The field changes from term to term, so the models and tools
a section uses will differ from those named here.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>Here the AI tool is the subject. Use assistants to explore model behaviour, but treat their explanations of how LLMs work with the
same scepticism as any other output: models describe their own architecture and training inaccurately and cite papers that do not
exist. Check against the research papers. Follow your instructor's policy on AI-assisted code and writing, and keep confidential data
out of third-party services.</p>"""]
    pre = ("Graduate standing. USF lists no prerequisites; UWF's are not published. Expect Python, machine learning, and the "
           "linear algebra and probability that natural language processing uses; ask the instructor if you lack them.")
    save('CAI5335', 'Large Language Models', H, 3, 45, pre)


g5026()
g5335()
g4105()
g4104()
g382x('CAI3821C')
g382x('CAI3822C')
g2820('CAI2820C')
g2820('CAI2820')
g2800()
g1020()
