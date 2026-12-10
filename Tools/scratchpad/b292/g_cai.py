# -*- coding: utf-8 -*-
"""Batch 292: the three Miami Dade CAI guides (HTML + fields)."""

MDC_COMP = 'https://www.mdc.edu/asa/documents/competencies/pdf/'

HOURS_NOTE = ("<p>Miami Dade's syllabus gives <strong>2 lecture hours and 2 laboratory hours a week</strong>; the guide's 60 contact hours "
              "is that over a 15-week term, the Florida convention for a 3-credit combined lecture-and-laboratory course.</p>")


def offering_table(cid, title, since):
    return ('<h3>Offering Notes</h3>\n<table class="table table-sm">\n<thead><tr><th>Institution</th><th>Its title</th><th>Credits</th>'
            '<th>Weekly hours</th></tr></thead>\n<tbody>\n<tr><td>Miami Dade College (from %s)</td><td>%s</td><td>3</td>'
            '<td>2 lecture + 2 laboratory</td></tr>\n</tbody></table>\n' % (since, title)) + HOURS_NOTE


PREREQ_NOTE = ("<h3>Which prerequisite?</h3>\n<p>Miami Dade's competency sheet (updated Fall 2025) names <strong>CAI3822C and COP3350</strong>; "
               "its Fall 2026 syllabus names <strong>COP 3530 and CAI 3822C</strong>. COP3350 is not on Miami Dade's statewide course "
               "record (the only public college carrying that number is Florida Gulf Coast University, as <em>Systems Admin and "
               "Programming</em>), so the syllabus's <a href=\"/courses/COP3530\">COP3530</a> (Data Structures) is very likely the "
               "intended course. Confirm with the department before registering.</p>\n")

CAI4420C = {
    'title': 'Applied Decision and Optimization Theory',
    'credits': 3, 'contact_hours': 60,
    'prerequisites': ("Miami Dade College: CAI4505C (Artificial Intelligence). Offered only at Miami Dade, in its bachelor's programme in "
                      "applied artificial intelligence. Expect probability, linear algebra and Python from the earlier courses."),
    'html': """<h2>Course Description</h2>
<div class="alert alert-info"><strong>One institution.</strong> Only Miami Dade College offers CAI4420C in Florida's public colleges
and universities. This guide follows Miami Dade's published description and competencies; check the current syllabus before relying on it.</div>
<p><strong>CAI4420C Applied Decision and Optimization Theory</strong> is a 3-credit upper-division course in Miami Dade College's
bachelor's programme in applied artificial intelligence, on the statewide record since January 2023. Miami Dade's description:
<em>"Students will learn how to formulate and optimize queuing, linear and nonlinear programming models. Students will understand how to
apply decision-making logic and optimization techniques to artificial intelligence models and conduct decision analysis of real-world
problems."</em> Prerequisite: CAI4505C.</p>
<p>The course joins two fields: <strong>decision analysis</strong> (Bayesian inference, utility, the value of information, decision
trees and influence diagrams) and <strong>optimization</strong> (formulating objective functions and constraints, linear, nonlinear,
discrete and stochastic models, and programs that find local and global optima). Miami Dade's ten competencies also include Markov chain
Monte Carlo sampling, Bayesian networks and hidden Markov models, game-theoretic and multi-stakeholder decisions, and a block on
<strong>survey and experiment design</strong> (questionnaires, sampling, nonresponse, reliability and validity), which is unusual in an
optimization course and worth noticing early.</p>
<h2>Learning Outcomes</h2>
<h3>Required Outcomes</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Describe the elements of a decision model, apply Bayes' rule to simple inference problems, and compute and interpret the expected value of information (including EVPI against EVSI).</li>
<li class="list-group-item">Formalize preferences as utility functions and choose the action that maximizes expected utility over possible states and consequences.</li>
<li class="list-group-item">Build probabilistic models for inference and decision under uncertainty, including linear optimization and game-theoretic models.</li>
<li class="list-group-item">Analyse decisions involving several stakeholders with different interests, using normative and descriptive approaches.</li>
<li class="list-group-item">Estimate a target distribution by Monte Carlo sampling, including Markov chain Monte Carlo.</li>
<li class="list-group-item">Design decision trees, influence diagrams, Bayesian networks and hidden Markov models.</li>
<li class="list-group-item">Design surveys and experiments and judge whether their results are meaningful (sampling error, bias, nonresponse, reliability, validity).</li>
<li class="list-group-item">Formulate optimization problems (objective, variables, constraints) in continuous, discrete, unconstrained and constrained forms, and write programs that find local and global optima.</li>
<li class="list-group-item">Model uncertainty in optimization with two-stage and multi-stage stochastic programs and risk-averse optimization.</li>
</ul>
<h3>Optional Outcomes</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Model and optimize queuing systems (named in the description, not in the competencies).</li>
<li class="list-group-item">Commonly covered: use an optimization library or solver from Python and interpret its output.</li>
</ul>
<h2>Major Topics</h2>
<h3>Required Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Decision models; Bayes' rule; value of information (EVPI, EVSI).</li>
<li class="list-group-item">Utility functions and expected-utility maximization; multi-agent games and forecasts.</li>
<li class="list-group-item">Normative and descriptive decision research; judgment and choice.</li>
<li class="list-group-item">Monte Carlo and Markov chain Monte Carlo sampling.</li>
<li class="list-group-item">Decision trees, influence diagrams, Bayesian networks, hidden Markov models.</li>
<li class="list-group-item">Survey and experiment design: sampling, response rates, bias, reliability and validity.</li>
<li class="list-group-item">Linear, nonlinear, discrete and constrained optimization; local and global optima.</li>
<li class="list-group-item">Deterministic and stochastic optimization; two-stage and multi-stage programs.</li>
</ul>
<h3>Optional Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Queuing models.</li>
<li class="list-group-item">Commonly covered: integer programming and network optimization.</li>
</ul>
<h2>Resources &amp; Tools</h2>
<ul>
<li>Python with numerical and optimization libraries; a spreadsheet solver for small linear programs.</li>
<li><a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/">MIT OpenCourseWare 15.053 Optimization Methods in Management Science</a>: free lecture notes and problems on linear, network and integer programming and decision trees.</li>
<li><a href="https://web.stanford.edu/~boyd/cvxbook/">Boyd and Vandenberghe, <em>Convex Optimization</em></a>: the book's page, with example code in CVX, CVXOPT and CVXPY.</li>
<li><a href="https://aima.cs.berkeley.edu/">Russell and Norvig, <em>Artificial Intelligence: A Modern Approach</em></a>: the standard AI textbook's site (code, exercises, figures).</li>
</ul>
<h2>Career Pathways</h2>
<ul>
<li>Operations research and decision analysis in logistics, health care, finance and government (O*NET <a href="https://www.onetonline.org/link/summary/15-2031.00">15-2031.00 Operations Research Analysts</a>).</li>
<li>Data science roles that build decision and forecasting models (O*NET <a href="https://www.onetonline.org/link/summary/15-2051.00">15-2051.00 Data Scientists</a>).</li>
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Miami Dade College's competencies: <a href="https://www.mdc.edu/asa/documents/competencies/pdf/CAI4420C%20Applied%20Decision%20and%20Optimization%20Theory.pdf">CAI4420C Applied Decision and Optimization Theory</a> (PDF, updated Fall 2025).</li>
<li>The prerequisite: <a href="/courses/CAI4505C">CAI4505C Artificial Intelligence</a>. Other courses in the same Miami Dade programme: <a href="/courses/CAI4510C">CAI4510C Machine Intelligence</a> and <a href="/courses/CAI4525C">CAI4525C Artificial Intelligence Systems Automation</a>.</li>
<li><a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/">MIT OCW 15.053</a> (a similar course, not an equivalent for transfer).</li>
</ul>
<h2>Special Information</h2>
""" + offering_table('CAI4420C', 'Applied Decision and Optimization Theory', 'Jan. 2023') + """<h3>Position in the programme</h3>
<p>It follows CAI4505C, so it comes late in the bachelor's programme. Miami Dade's Spring 2027 syllabus library lists it as a blended
course. Students who have not had probability and statistics recently should review Bayes' rule and expected value first; the course
uses both from the first competency.</p>
<h2>AI Integration (Optional)</h2>
<p>AI assistants can write solver code and set up a model quickly, but the hard part of this course is the formulation: what the
objective is, which constraints are real, and which probabilities are justified. Check every AI-written model against a small case you
can solve by hand, and follow your instructor's policy on AI-assisted work.</p>""",
}

CAI4505C = {
    'title': 'Artificial Intelligence',
    'credits': 3, 'contact_hours': 60,
    'prerequisites': ("Miami Dade College: CAI3822C and COP3530 per the Fall 2026 syllabus (the Fall 2025 competency sheet names CAI3822C and "
                      "COP3350; confirm with the department). Offered only at Miami Dade, in its bachelor's programme in applied artificial "
                      "intelligence. It is the prerequisite for CAI4420C and, with CAI4510C, for CAI4525C."),
    'html': """<h2>Course Description</h2>
<div class="alert alert-info"><strong>One institution.</strong> Only Miami Dade College carries CAI4505C in Florida's public colleges
and universities. This guide follows Miami Dade's published description, competencies and syllabus; check the current syllabus before relying on it.</div>
<p><strong>CAI4505C Artificial Intelligence</strong> is a 3-credit upper-division course in Miami Dade College's bachelor's programme in
applied artificial intelligence, on the statewide record since January 2023. Miami Dade's description: <em>"The course provides an
in-depth survey of important concepts, problems, and techniques in artificial intelligence, including heuristic and adversarial search,
constraint satisfaction problems, logical reasoning, reasoning with uncertainty, and machine learning. A particular focus and a unifying
theme of the course will be the notion of intelligent agents and their implementation."</em></p>
<p>⚠ <strong>The description and the competencies describe different courses.</strong> The description is a classic AI survey (the
content of a textbook such as Russell and Norvig's). Miami Dade's competency sheet (updated Fall 2025) is a <strong>team project
course</strong>: forming a team, writing requirements and a statement of work, building an AI solution through its whole lifecycle
(problem definition, data, exploration, model, evaluation, deployment), presenting it to the college, and discussing ethics, risk and
decision making. The guide lists the survey content and the project work separately; the syllabus for your section will show the balance.</p>
<h2>Learning Outcomes</h2>
<h3>Required Outcomes</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Formulate an AI project's requirements and statement of work: purpose, scope, deliverables, timeline with milestones and acceptance criteria.</li>
<li class="list-group-item">Develop and document an AI solution through the project lifecycle: problem definition, data acquisition, exploration and visualization, model development, evaluation and deployment.</li>
<li class="list-group-item">Apply human-centred design, socially responsible computing and design thinking to an AI solution.</li>
<li class="list-group-item">Work in a project team with defined roles, communication and goals, and present the project.</li>
<li class="list-group-item">Assess ethical considerations, recent trends and the risks of AI solutions, and compare decision-making methods.</li>
<li class="list-group-item">Explain intelligent agents and the main AI techniques named in the description: heuristic and adversarial search, constraint satisfaction, logical reasoning, reasoning under uncertainty and machine learning.</li>
</ul>
<h3>Optional Outcomes</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Commonly covered in a survey of this kind: implement search algorithms (A*, minimax with alpha-beta pruning) and a constraint-satisfaction solver.</li>
<li class="list-group-item">Build a dashboard and data visualizations for the project (named in the competencies).</li>
<li class="list-group-item">Create a work breakdown structure by analogy, top-down, bottom-up or mind-mapping methods.</li>
</ul>
<h2>Major Topics</h2>
<h3>Required Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Intelligent agents.</li>
<li class="list-group-item">Heuristic and adversarial search; constraint satisfaction problems.</li>
<li class="list-group-item">Logical reasoning; reasoning with uncertainty.</li>
<li class="list-group-item">Machine learning (introduced; developed in CAI4510C).</li>
<li class="list-group-item">The AI project lifecycle, data cleansing and model design; project documentation and reporting.</li>
<li class="list-group-item">Ethics and social responsibility in AI; risk assessment.</li>
</ul>
<h3>Optional Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Dashboards and advanced data visualization.</li>
<li class="list-group-item">Project management: work breakdown structures and decision-making methods.</li>
</ul>
<h2>Resources &amp; Tools</h2>
<ul>
<li><a href="https://aima.cs.berkeley.edu/">Russell and Norvig, <em>Artificial Intelligence: A Modern Approach</em></a>, 4th edition: the standard text for the survey topics in the description; its site has code and exercises.</li>
<li><a href="https://ocw.mit.edu/courses/6-034-artificial-intelligence-fall-2010/">MIT OpenCourseWare 6.034 Artificial Intelligence</a>: free lectures and assignments on knowledge representation, problem solving and learning.</li>
<li>Python, Jupyter notebooks and a dashboarding or visualization tool for the project.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
<li>AI and data science roles that design and deploy models (O*NET <a href="https://www.onetonline.org/link/summary/15-2051.00">15-2051.00 Data Scientists</a>).</li>
<li>With further study, research roles (O*NET <a href="https://www.onetonline.org/link/summary/15-1221.00">15-1221.00 Computer and Information Research Scientists</a>, typically a master's degree or higher).</li>
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Miami Dade College's competencies: <a href="https://www.mdc.edu/asa/documents/competencies/pdf/CAI4505C%20Artificial%20Intelligence.pdf">CAI4505C Artificial Intelligence</a> (PDF, updated Fall 2025).</li>
<li>Courses that follow it at Miami Dade: <a href="/courses/CAI4420C">CAI4420C Applied Decision and Optimization Theory</a> and <a href="/courses/CAI4525C">CAI4525C Artificial Intelligence Systems Automation</a>; the companion <a href="/courses/CAI4510C">CAI4510C Machine Intelligence</a>. The prerequisite <a href="/courses/CAI3822C">CAI3822C Computational Methods and Applications for Artificial Intelligence II</a>.</li>
<li><a href="https://ocw.mit.edu/courses/6-034-artificial-intelligence-fall-2010/">MIT OCW 6.034</a> (a similar course, not an equivalent for transfer).</li>
</ul>
<h2>Special Information</h2>
""" + offering_table('CAI4505C', 'Artificial Intelligence', 'Jan. 2023') + PREREQ_NOTE + """<h3>Transfer</h3>
<p>Other Florida universities teach introductory AI under other numbers, often <code>CAP</code>; no other public institution carries
CAI4505C, so credit moves by course-by-course evaluation, not by the shared number.</p>
<h2>AI Integration (Optional)</h2>
<p>This is a course about building AI, and AI coding assistants are now part of that work. Use them as you would in industry: for
boilerplate and debugging, with every result tested. In the team project, record which parts an AI tool produced; the ethics and
risk competencies apply to your own process too. Follow your instructor's policy on AI-assisted work.</p>""",
}

CAI4510C = {
    'title': 'Machine Intelligence',
    'credits': 3, 'contact_hours': 60,
    'prerequisites': ("Miami Dade College: CAI3822C and COP3530 per the Fall 2026 syllabus (the Fall 2025 competency sheet names CAI3822C and "
                      "COP3350; confirm with the department). Offered only at Miami Dade, in its bachelor's programme in applied artificial "
                      "intelligence. With CAI4505C it is the prerequisite for CAI4525C."),
    'html': """<h2>Course Description</h2>
<div class="alert alert-info"><strong>One institution.</strong> Only Miami Dade College offers CAI4510C in Florida's public colleges
and universities. This guide follows Miami Dade's published description, competencies and syllabus; check the current syllabus before relying on it.</div>
<p><strong>CAI4510C Machine Intelligence</strong> is a 3-credit upper-division machine-learning course in Miami Dade College's bachelor's
programme in applied artificial intelligence, on the statewide record since January 2023. Miami Dade's description: <em>"The course will
cover advanced modeling techniques, including ensemble learning, extended linear models and kernel methods (PCA, support vector
machines), probabilistic graphical models, Bayesian networks, mixture and latent variable models, biologically inspired computing
(neural networks), feature selection and feature engineering techniques, Markov models, and temporal modeling to find patterns over
time."</em></p>
<p>Its competencies run from regression and classification through model evaluation (bias and variance, overfitting, R², ROC curves,
confusion matrices) to neural networks, graphical and sequential models (Bayesian networks, hidden Markov models) and unsupervised
learning (k-means, expectation-maximization, Gaussian mixtures). It is a broad machine-learning course with a mathematical side:
gradient descent, kernel methods and backpropagation are all named.</p>
<h2>Learning Outcomes</h2>
<h3>Required Outcomes</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Explain the main machine-learning methods, with their strengths and weaknesses, and the software tools used to apply them.</li>
<li class="list-group-item">Apply regression methods (linear, polynomial, locally weighted, nearest-neighbour, kernel) using numerical optimization and gradient descent, and measure them with mean squared error.</li>
<li class="list-group-item">Build classifiers (k-nearest neighbour, decision trees, naïve Bayes, support vector machines) and analyse their performance.</li>
<li class="list-group-item">Split data into training and test sets, recognise overfitting and underfitting, and decompose error into bias and variance.</li>
<li class="list-group-item">Evaluate models with R², ROC curves and confusion matrices.</li>
<li class="list-group-item">Explain and train neural networks (perceptron, multilayer networks, backpropagation) and describe deep network structures.</li>
<li class="list-group-item">Use Bayesian networks, Markov and hidden Markov models, and inference in graphical models.</li>
<li class="list-group-item">Apply unsupervised learning: k-means, expectation-maximization and Gaussian mixture models.</li>
</ul>
<h3>Optional Outcomes</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Apply ensemble methods, PCA and feature engineering (named in the description).</li>
<li class="list-group-item">Commonly covered: model temporal data and time series.</li>
</ul>
<h2>Major Topics</h2>
<h3>Required Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Regression; gradient descent and numerical optimization; kernel methods.</li>
<li class="list-group-item">Classification: k-NN, decision trees, naïve Bayes, support vector machines.</li>
<li class="list-group-item">Model selection and evaluation: train/test splits, bias–variance, R², ROC, confusion matrices.</li>
<li class="list-group-item">Neural networks and backpropagation.</li>
<li class="list-group-item">Bayesian networks, Markov and hidden Markov models, belief propagation.</li>
<li class="list-group-item">Unsupervised learning: clustering, EM, mixture models.</li>
</ul>
<h3>Optional Topics</h3>
<ul class="list-group list-group-flush">
<li class="list-group-item">Ensemble learning; PCA and latent-variable models; feature selection and engineering.</li>
<li class="list-group-item">Temporal modelling.</li>
</ul>
<h2>Resources &amp; Tools</h2>
<ul>
<li>Python with NumPy, pandas and a machine-learning library.</li>
<li><a href="https://scikit-learn.org/stable/user_guide.html">scikit-learn User Guide</a>: free documentation of most of the course's classical methods, with examples.</li>
<li><a href="https://aima.cs.berkeley.edu/">Russell and Norvig, <em>Artificial Intelligence: A Modern Approach</em></a>: its learning and probabilistic-reasoning material covers the graphical models.</li>
</ul>
<h2>Career Pathways</h2>
<ul>
<li>Machine-learning and data science roles (O*NET <a href="https://www.onetonline.org/link/summary/15-2051.00">15-2051.00 Data Scientists</a>).</li>
<li>With further study, research roles (O*NET <a href="https://www.onetonline.org/link/summary/15-1221.00">15-1221.00 Computer and Information Research Scientists</a>).</li>
</ul>
<h2>Where to Learn More</h2>
<ul>
<li>Miami Dade College's competencies: <a href="https://www.mdc.edu/asa/documents/competencies/pdf/CAI4510C%20Machine%20Intelligence.pdf">CAI4510C Machine Intelligence</a> (PDF, updated Fall 2025).</li>
<li>Related Miami Dade courses: <a href="/courses/CAI4505C">CAI4505C Artificial Intelligence</a>, <a href="/courses/CAI4525C">CAI4525C Artificial Intelligence Systems Automation</a>, and the prerequisite <a href="/courses/CAI3822C">CAI3822C</a>. Lower-division machine learning elsewhere in Florida: <a href="/courses/CAI2100C">CAI2100C Machine Learning Foundations</a>.</li>
<li><a href="https://scikit-learn.org/stable/user_guide.html">scikit-learn User Guide</a>.</li>
</ul>
<h2>Special Information</h2>
""" + offering_table('CAI4510C', 'Machine Intelligence', 'Jan. 2023') + PREREQ_NOTE + """<h3>Workload</h3>
<p>The course combines programming with the mathematics behind the methods (linear algebra, probability, calculus for gradient
descent). Students coming from the A.S. side of the programme should expect to refresh these early.</p>
<h2>AI Integration (Optional)</h2>
<p>Coding assistants can produce a working training loop in seconds; what they do not do reliably is choose the right evaluation,
notice data leakage between training and test sets, or explain why a model fails. Those are the skills this course grades. Check AI-written
code line by line and follow your instructor's policy on AI-assisted work.</p>""",
}
