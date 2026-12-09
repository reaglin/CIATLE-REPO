# -*- coding: utf-8 -*-
"""Batch 282: build the CAI2100C guide draft.

    python scratchpad/b282_build.py        (run from Tools/)

Sources read this batch (2026-12-09):
  - SCNS flat file (carriers.py): CAI2100C at EFSC FGC FSCJ MDC PESC TSC; bare CAI2100 at HC LSSC NWFSC PBSC VC;
    all at 3 credits, no clock hours.
  - FSCJ Coursedog cache: CAI2100C, Lecture/Laboratory Combination, 60 contact hours, prereq CAI1001 + COP2034C.
  - MDC competencies PDF (Updated Fall 2025): description, five competencies, prereq CAI1001C and COP1047C.
  - Palm Beach State smartcatalogiq CAI2100 (2026-2027): same description as MDC; prereq CAP2751 (C or higher).
  - NWFSC Coursedog cache CAI2100 (eff. 2026-08-17): framework-style description; prereq COP 2030, C.
  - Valencia catalogue CAI 2100 Introduction to Practical Machine Learning: prereq CAI 2000 and COP 1000 (C).
  - EFSC 2026-2027 catalogue lists only CAI 1001 under CAI.
"""
import io
import json
import os

H = []
a = H.append

a("""<h2>Course Description</h2>
<p><strong>CAI2100C Machine Learning Foundations</strong> is the machine-learning course of the artificial-intelligence
A.S. sequence that a group of Florida College System institutions now runs (Florida State College at Jacksonville's record
of the course dates from August 2024). It is a 3-credit course in which students learn what
machine learning is, prepare real data in Python, and train, evaluate and deploy their first models: supervised learning
(classification and regression), unsupervised learning (clustering), and an introduction to reinforcement learning, with
attention throughout to bias and responsible use.</p>
<p><strong>Six Florida College System institutions carry the number with the <code>C</code> suffix</strong> (Eastern
Florida State, Florida Gateway, Florida State College at Jacksonville, Miami Dade, Pensacola State and Tallahassee State), and
<strong>five more carry the same course as bare <code>CAI2100</code></strong> (Hillsborough, Lake-Sumter, Northwest Florida
State, Palm Beach State and Valencia). Both identifiers share the statewide title <em>Machine Learning Foundations</em>, and
no institution carries both. The colleges that carry it also carry the rest of the same sequence: <code>CAI1001</code>/<code>CAI1001C</code>
<em>Artificial Intelligence (AI) Thinking</em>, <code>CAI2300</code>/<code>CAI2300C</code> <em>Introduction to Natural Language
Processing</em>, <code>CAI2840</code>/<code>CAI2840C</code> <em>Introduction to Computer Vision</em> and
<code>CAI2820</code>/<code>CAI2820C</code> <em>Artificial Intelligence Applications</em>.</p>
<p>The published descriptions agree on the core. Miami Dade and Palm Beach State use the same wording: <em>"Students are
introduced to machine learning concepts and Python applications, including data acquisition, supervised, unsupervised, and
reinforced learning. In addition, students will develop and deploy artificial intelligence (AI) models utilizing
classification algorithms."</em> Northwest Florida State describes the course as building <em>"the mathematical foundation
needed to create algorithms for use in artificial intelligence and machine learning"</em>, with instruction <em>"in a
laboratory setting using hands-on experiences"</em>. Florida State College at Jacksonville says only that it <em>"introduces
students to the core concepts, techniques, and applications of machine learning."</em> Valencia titles its version
<em>Introduction to Practical Machine Learning</em> and stresses working with data to predict outcomes and find patterns,
<em>"decision trees and other simple techniques"</em>, and recognising and addressing fairness and bias.</p>
<p>It is a programming course: every college that publishes a prerequisite asks for a programming course first, in most
cases Python, and several also ask for the sequence's introductory AI course (the prerequisite table under Special
Information gives each college's own).</p>""")

a("""<h2>Learning Outcomes</h2>
<h3>Required Outcomes</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Explain what machine learning is and distinguish supervised, unsupervised and reinforcement learning, with an example problem suited to each.</li>
<li class="list-group-item">Use the standard Python data stack (NumPy arrays, pandas data frames, Matplotlib plots and scikit-learn models) to load, inspect and manipulate a data set, including reading a CSV file into a data frame.</li>
<li class="list-group-item">Acquire data from files and other sources, find and handle missing, erroneous and outlying values, and describe a data set with summary statistics, percentiles, box plots and histograms.</li>
<li class="list-group-item">Split data into training and test sets, train a classification model, and evaluate it with an appropriate measure rather than accuracy alone.</li>
<li class="list-group-item">Compare several classification algorithms (for example linear classifiers, k-nearest neighbours, decision trees, support vector machines and a simple neural network) and select one on the evidence, explaining the bias-variance trade-off and overfitting.</li>
<li class="list-group-item">Interpret a model's output in plain terms and state what it can and cannot support.</li>
<li class="list-group-item">Identify sources of bias in data and models, and describe the ethical, privacy and societal implications of deploying a machine-learning system.</li>
<li class="list-group-item">Carry a small project from a problem statement and scope through data collection, model selection and evaluation to a deployed or demonstrable model.</li>
</ul>
<h3>Optional Outcomes</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Apply design thinking and systems thinking to frame an AI solution, including drawing a system map of its components (Miami Dade's competencies).</li>
<li class="list-group-item">Describe emotional intelligence and social-emotional skills as workplace skills for AI project teams (Miami Dade's competencies).</li>
<li class="list-group-item">Relate the mathematics behind the algorithms (linear algebra, probability and optimisation at an introductory level) to how a model learns (Northwest Florida State's emphasis).</li>
<li class="list-group-item">Apply models to typical industry problems such as predictive maintenance and recommendation.</li>
<li class="list-group-item">Fit and evaluate regression models and clustering methods (k-means) alongside classification.</li>
</ul>""")

a("""<h2>Major Topics</h2>
<h3>Required Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">What machine learning is: learning from data, features and labels, training and prediction; where it sits within artificial intelligence.</li>
<li class="list-group-item">Python for machine learning: lists against NumPy arrays, pandas data frames, Matplotlib visualisation, scikit-learn's fit/predict pattern, notebooks.</li>
<li class="list-group-item">Data acquisition and preparation: reading files, automating downloads, cleaning, missing and erroneous values, outliers, encoding categories, scaling.</li>
<li class="list-group-item">Exploratory analysis and visualisation: distributions, percentiles, box plots, histograms, correlation.</li>
<li class="list-group-item">Supervised learning: classification algorithms (logistic regression and other linear classifiers, k-nearest neighbours, decision trees, support vector machines, an introductory neural network).</li>
<li class="list-group-item">Unsupervised learning (clustering) and an introduction to reinforcement learning.</li>
<li class="list-group-item">Model evaluation: train/test split, cross-validation, confusion matrix, precision and recall, overfitting and underfitting, bias and variance, data leakage.</li>
<li class="list-group-item">Responsible AI: bias in data and models, fairness, privacy, the limits of a model's output.</li>
<li class="list-group-item">A project: problem statement, scope, data collection, model selection, evaluation and deployment.</li>
</ul>
<h3>Optional Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Design thinking, systems thinking and the entrepreneurial mindset in building AI solutions (Miami Dade).</li>
<li class="list-group-item">Emotional intelligence and social-emotional skills for AI work (Miami Dade).</li>
<li class="list-group-item">The mathematical foundations of the algorithms (Northwest Florida State).</li>
<li class="list-group-item">Regression models and their error measures; ensemble methods such as random forests.</li>
<li class="list-group-item">Industry applications: predictive maintenance, recommendation, sensor data.</li>
</ul>""")

a("""<h2>Resources &amp; Tools</h2>
<ul>
<li><strong>Python 3</strong> with <strong>NumPy</strong>, <strong>pandas</strong>, <strong>Matplotlib</strong> and <strong>scikit-learn</strong>, usually in Jupyter notebooks or Google Colab; the libraries named in Miami Dade's competencies.</li>
<li>The <a href="https://scikit-learn.org/stable/user_guide.html">scikit-learn User Guide</a>: the reference for every model the course uses, with worked examples.</li>
<li><a href="https://developers.google.com/machine-learning/crash-course">Google's Machine Learning Crash Course</a>: free lessons on regression, classification, data preparation, generalisation and overfitting.</li>
<li>Public data sets (the UCI Machine Learning Repository, Kaggle, scikit-learn's built-in sets) for practice and projects.</li>
<li>The <a href="https://www.nist.gov/itl/ai-risk-management-framework">NIST AI Risk Management Framework</a>: the U.S. federal reference for identifying and managing the risks of an AI system, useful for the responsible-AI part of the course.</li>
</ul>""")

a("""<h2>Career Pathways</h2>
<ul>
<li>The A.S. sequence this course belongs to prepares students for entry-level technical roles that build, test and support machine-learning and AI systems, such as AI or machine-learning technician, junior data analyst, and data-preparation and model-testing work inside software, analytics and engineering teams.</li>
<li><strong>Data Scientists</strong> (O*NET <a href="https://www.onetonline.org/link/summary/15-2051.00">15-2051.00</a>): the occupation the field leads toward. The university route continues to <code>CAI4105</code> <em>Machine Learning</em>, carried by six state universities, and to <code>CAI4002</code> <em>Artificial Intelligence</em>.</li>
<li>Florida employers using machine learning include health systems (AdventHealth, Orlando Health, BayCare), aerospace and defence firms on the Space Coast and in Orlando, financial services in Jacksonville and South Florida, and logistics and tourism companies across the state.</li>
<li>Machine learning is also used in technician fields: <a href="/courses/EET2271C">EET2271C AI Industry Applications and Sensor Fusion</a> names this course as a prerequisite.</li>
</ul>""")

a("""<h2>Where to Learn More</h2>
<ul>
<li>Miami Dade College's course competencies: <a href="https://www.mdc.edu/asa/documents/competencies/pdf/CAI2100C%20Machine%20Learning%20Foundations.pdf">CAI2100C Machine Learning Foundations</a> (the most detailed public outline of the course).</li>
<li>Palm Beach State College's catalogue entry: <a href="https://palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/cai-computers/2000/cai2100/">CAI2100 Machine Learning Foundations</a>.</li>
<li>Valencia College's CAI courses, including CAI 2100 and its deep-learning follow-on CAI 2200: <a href="https://catalog.valenciacollege.edu/coursedescriptions/coursesoffered/cai/">Valencia catalogue, CAI</a>.</li>
<li>The same subject in Florida under other numbers: <a href="/courses/CAI2010">CAI2010 Introduction to AI and Machine Learning with Python</a> (Daytona State) and, at university level, <a href="/courses/CAI4002">CAI4002 Artificial Intelligence</a> and <a href="/courses/CAP4770">CAP4770 Data Mining</a>.</li>
<li>Free open course: <a href="https://ocw.mit.edu/courses/6-036-introduction-to-machine-learning-fall-2020/">MIT OpenCourseWare 6.036 Introduction to Machine Learning</a> (a university course, more mathematical than CAI2100C; a similar subject, not an equivalent for transfer).</li>
</ul>""")

a("""<h2>Special Information</h2>
<h3>Two identifiers, one course</h3>
<p><code>CAI2100C</code> and <code>CAI2100</code> are two packagings of the same course under the same statewide title: the
<code>C</code> form is a combined lecture and laboratory course and the bare form is filed as lecture. Both carry 3 credits
everywhere. Register for whichever your college lists; the content is the same.</p>
<h3>Offering Notes</h3>
<p>All eleven public carriers record the course at <strong>3 credits</strong>. Only Florida State College at Jacksonville
publishes contact hours: <strong>60</strong>, as a lecture/laboratory combination. The guide's 60 hours is that figure, which
is also the Florida convention for a 3-credit <code>C</code> course; the bare <code>CAI2100</code> form would carry 45 by the
convention for a 3-credit lecture course (Valencia and Northwest Florida State list 3 lecture hours and 0 laboratory hours).</p>
<table class="table table-sm">
<thead><tr><th>Institution</th><th>Number</th><th>Its title</th><th>Credits</th><th>Contact hours</th></tr></thead>
<tbody>
<tr><td>Eastern Florida State College</td><td>CAI2100C</td><td>Machine Learning Foundations</td><td>3</td><td>not published</td></tr>
<tr><td>Florida Gateway College</td><td>CAI2100C</td><td>Machine Learning</td><td>3</td><td>not published</td></tr>
<tr><td>Florida State College at Jacksonville</td><td>CAI2100C</td><td>Machine Learning Foundations</td><td>3</td><td>60</td></tr>
<tr><td>Miami Dade College</td><td>CAI2100C</td><td>Machine Learning Foundations</td><td>3</td><td>not published</td></tr>
<tr><td>Pensacola State College</td><td>CAI2100C</td><td>Machine Learning Foundations</td><td>3</td><td>not published</td></tr>
<tr><td>Tallahassee State College</td><td>CAI2100C</td><td>Machine Learning Foundations</td><td>3</td><td>not published</td></tr>
<tr><td>Hillsborough College</td><td>CAI2100</td><td>Introduction to Machine Learning</td><td>3</td><td>not published</td></tr>
<tr><td>Lake-Sumter State College</td><td>CAI2100</td><td>Machine Learning Foundations</td><td>3</td><td>not published</td></tr>
<tr><td>Northwest Florida State College</td><td>CAI2100</td><td>Artificial Intelligence Machine Learning Foundations</td><td>3</td><td>not published (3 lecture, 0 lab)</td></tr>
<tr><td>Palm Beach State College</td><td>CAI2100</td><td>Machine Learning Foundations</td><td>3</td><td>not published</td></tr>
<tr><td>Valencia College</td><td>CAI2100</td><td>Introduction to Practical Machine Learning</td><td>3</td><td>not published (3 lecture, 0 lab)</td></tr>
</tbody></table>
<p>Eastern Florida State's 2026-2027 catalogue lists only <code>CAI 1001</code> under the prefix, so check with the college
before planning on its <code>CAI2100C</code>.</p>
<h3>Prerequisites by college</h3>
<table class="table table-sm">
<thead><tr><th>Institution</th><th>Published prerequisite</th></tr></thead>
<tbody>
<tr><td>Florida State College at Jacksonville</td><td>CAI1001 (Introduction to Artificial Intelligence) and COP2034C (Programming in Python); a C or better is required to complete the course</td></tr>
<tr><td>Miami Dade College</td><td>CAI1001C and COP1047C</td></tr>
<tr><td>Palm Beach State College</td><td>CAP2751, grade C or higher</td></tr>
<tr><td>Northwest Florida State College</td><td>COP 2030 Programming in Python, minimum grade C</td></tr>
<tr><td>Valencia College</td><td>CAI 2000 and COP 1000, minimum grades C</td></tr>
</tbody></table>
<p>The other carriers' prerequisites were not read. Because the first AI course differs (<code>CAI1001</code>,
<code>CAI1001C</code>, <code>CAI2000</code>) and so does the programming course, a student moving between colleges
mid-sequence should ask the receiving college to confirm that what they took meets its prerequisite.</p>
<h3>Position in the curriculum and transfer</h3>
<p>The course is the second or third course of the colleges' AI sequence: after the introductory AI course and a programming
course, and before natural language processing, computer vision, deep learning (Valencia's CAI 2200) and the AI applications
course. It is a lower-division course in an A.S. sequence; how it counts toward a bachelor's degree is the receiving
university's decision, and university machine-learning courses (<code>CAI4105</code>) are upper division and generally
expect more mathematics than this course does. Ask the receiving university how it will count the course before relying on
it toward a bachelor's degree.</p>
<h3>Course format and workload</h3>
<p>Expect weekly programming work in notebooks, data-preparation exercises, model-building assignments and a final project.
Students who are new to Python should allow extra time early in the term; the difficulty is mostly in the data preparation
and in reading results honestly, not in the mathematics.</p>""")

a("""<h2>AI Integration (Optional)</h2>
<p>This is a course about building AI, so the question is how far to let AI tools write the code. Coding assistants and
chat models can produce a working scikit-learn pipeline in seconds, and they are useful for explaining an error, suggesting
a plot or reminding you of a function's arguments. They are also good at producing confident results that are wrong in the
ways this course teaches you to catch: scaling the data before splitting it, so the test set leaks into training; reporting
accuracy on an imbalanced data set; tuning against the test set; and describing a model's output with more certainty than
the evaluation supports. When a number looks surprisingly good, check for leakage before believing it.</p>
<p>Do not paste confidential, personal or client data into a third-party AI service. Follow your instructor's policy on
AI-assisted code, keep a note of what a tool wrote, and be able to explain every line you submit: in this field, "the
model wrote it" does not excuse a biased or faulty system.</p>""")

html = "\n".join(H)
guide = {
    "title": "Machine Learning Foundations",
    "html_content": html,
    "credits": 3,
    "contact_hours": 60,
    "prerequisites": ("Varies by college; every published prerequisite is a programming course, usually Python, and most "
                      "add the introductory AI course. FSCJ: CAI1001 and COP2034C. Miami Dade: CAI1001C and COP1047C. "
                      "Palm Beach State: CAP2751 (C or higher). Northwest Florida State: COP 2030 Programming in Python "
                      "(C). Valencia (as CAI 2100): CAI 2000 and COP 1000 (C). The same course is numbered CAI2100 "
                      "(no C) at Hillsborough, Lake-Sumter, Northwest Florida State, Palm Beach State and Valencia; "
                      "register for whichever your college lists. Students moving between colleges mid-sequence should "
                      "confirm their first AI and programming courses meet the receiving college's prerequisite."),
    "version": "1.0",
}
out = os.path.join('drafts', 'CAI2100C_guide.json')
with io.open(out, 'w', encoding='utf-8') as f:
    json.dump(guide, f, ensure_ascii=False, indent=2)
print(out, len(html), 'chars html;', len(guide['prerequisites']), 'chars prerequisites')
