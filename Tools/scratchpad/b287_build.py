# -*- coding: utf-8 -*-
"""Batch 287: build the CAI6803, CAI6107, CAI5607, CAI5205, CAI4841 and CAI4802 guide drafts.

    python scratchpad/b287_build.py        (run from Tools/)

Sources read this batch (2026-12-09):
  - SCNS flat file (scratchpad/b285/carr.py, scratchpad/b287/oldid.py): carriers, titles, credits, effective dates; no clock hours.
      CAI6803 (statewide DATA ANALYSIS AND MODELING FOR CYBERSECURITY): FAU 3 (eff 2024-05), UWF 3 (Deep Learning for
        Cybersecurity, eff 2026-08-24).
      CAI6107 (statewide MACHINE LEARNING (G)): FGCU 3 (Advanced Machine Learning, eff 2024-08), UWF 3 (Machine Learning, eff
        2023-08), FAU 3 (Quantum Machine Learning, eff 2026-08).
      CAI5607 (statewide GENERATIVE AI): FIU 3 (eff 2026-08), UWF 3 (Generative AI, eff 2026-08-17).
      CAI5205 (statewide DEEP LEARNING (G)): USF 3 (eff 2024-08-02), FGCU 3 (Adv Neural Net & Deep Learning, eff 2024-08), UWF 3
        (eff 2026-08-17). USF's CAP6619 Deep Learning discontinued 2024-08-02, the day CAI5205 began there. Deep learning also
        under CAP6619 (FAU, active) and CAP5619 (FSU, Deep and Reinforcement Learning Fundamentals).
      CAI4841 (statewide COMPUTER VISION (U)): FIU 3 (Introduction to Computer Vision, eff 2025-08), USF 3 (eff 2026-08). USF's
        CAP4410 Computer Vision discontinued 2024-08. Also CAP4410 (UF, FLPOLY from 2026-08), CAP4453 (UCF, FIU, FLPOLY),
        graduate CAP5415 (UCF, FGCU, FLPOLY), CAP6415 (FAU).
      CAI4802 (statewide ARTIFICIAL INTELLIGENCE FOR CYBERSECURITY): FAU 3 (eff 2024-08), UWF 3 (Artificial Intelligence and
        Machine Learning for Cybersecurity, eff 2026-08-17).
      CAI3012C (arrived mid-run): Broward only, 4 (eff 2024-12-10). No part I on CAI; Broward's COP2044C Machine Learning with
        Python (3, eff 2022-04) is the likely first course by title (scratchpad/b287/bcai.py). catalog.broward.edu 403/404.
  - Caches (scratchpad/b287/cache.py): FIU Coursedog (CAI4841, CAI5607: descriptions, lecture); FAU Coursedog (CAI4802, CAI6107,
    CAI6803: descriptions, prerequisites, 3 lecture hours).
  - FGCU catalogue search P=CAI 5205, P=CAI 6107 (browser user agent): descriptions, 3 credits.
  - USF course inventory cloud.usf.edu .../CAI/code/4841 and /5205 (WebFetch): descriptions, prerequisites.
  - Not reachable: catalog.uwf.edu (connection refused / timeout, all five UWF courses).
  - Outside links read: deeplearningbook.org, d2l.ai, Stanford CS236 (deepgenerativemodels.github.io, Fall 2023 page),
    Hugging Face Diffusion Models Course, MITRE ATT&CK, NIST CSF 2.0, NIST AI 100-2 E2025, O*NET 15-1212.00 and 15-1221.00,
    UNB CIC datasets, IBM Quantum Learning quantum machine learning course, Szeliski Computer Vision 2nd ed. Reused (same day):
    Stanford CS231n, OpenCV tutorials, Hugging Face LLM Course, Stanford CS229, scikit-learn User Guide, NIST AI RMF, O*NET
    15-2051.00 and 15-1252.00. Not used (title only loaded): PennyLane, MITRE ATLAS.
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


def save(cid, title, parts, credits, hours, prereq):
    html = '\n'.join(parts)
    g = {"title": title, "html_content": html, "credits": credits, "contact_hours": hours,
         "prerequisites": prereq, "version": "1.0"}
    out = os.path.join('drafts', cid + '_guide.json')
    with io.open(out, 'w', encoding='utf-8') as f:
        json.dump(g, f, ensure_ascii=False, indent=2)
    print(out, len(html), 'html;', len(prereq or ''), 'prereq')


DLBOOK = ('<a href="https://www.deeplearningbook.org/"><em>Deep Learning</em></a> (Goodfellow, Bengio and Courville, MIT Press): '
          'the standard graduate text, free to read online')
D2L = ('<a href="https://d2l.ai/"><em>Dive into Deep Learning</em></a>: a free interactive book with runnable code in PyTorch, JAX '
       'and TensorFlow')
CS236 = ('<a href="https://deepgenerativemodels.github.io/">Stanford CS236, Deep Generative Models</a>: course notes and materials '
         'from the Fall 2023 offering (a similar course, not an equivalent for transfer)')
HFDIFF = ('<a href="https://huggingface.co/learn/diffusion-course/unit0/1">Hugging Face Diffusion Models Course</a>: a free course '
          'on the theory and practice of diffusion models with the Diffusers library')
HF = ('<a href="https://huggingface.co/learn/llm-course/chapter1/1">Hugging Face LLM Course</a>: free lessons on transformer '
      'language models and the Hugging Face libraries')
CS231N = ('<a href="https://cs231n.stanford.edu/">Stanford CS231n, Deep Learning for Computer Vision</a>: a university course with '
          'its notes and assignments published (a similar course, not an equivalent for transfer)')
OPENCV = ('<a href="https://docs.opencv.org/4.x/d9/df8/tutorial_root.html">OpenCV tutorials</a>: the official tutorials for the '
          'open-source computer-vision library')
SZEL = ('<a href="https://szeliski.org/Book/"><em>Computer Vision: Algorithms and Applications</em></a> (Szeliski, 2nd ed., 2022): '
        'a standard text, its PDF free for personal use after a short form')
CS229 = ('<a href="https://cs229.stanford.edu/">Stanford CS229, Machine Learning</a>: a university course covering supervised '
         'and unsupervised learning, learning theory and reinforcement learning (a similar course, not an equivalent for transfer)')
SKL = ('<a href="https://scikit-learn.org/stable/user_guide.html">scikit-learn User Guide</a>: the reference for the Python '
       'library most courses use for classical machine learning')
IBMQML = ('<a href="https://quantum.cloud.ibm.com/learning/en/courses/quantum-machine-learning">IBM Quantum Learning: Quantum '
          'machine learning</a>: lessons on data encoding, quantum kernels and variational circuits with Qiskit')
ATTACK = ('<a href="https://attack.mitre.org/">MITRE ATT&amp;CK</a>: the open knowledge base of adversary tactics and techniques that '
          'security teams use to describe and detect attacks')
CSF = ('<a href="https://www.nist.gov/cyberframework">NIST Cybersecurity Framework 2.0</a>: the federal framework for managing '
       'cybersecurity risk')
AML = ('<a href="https://csrc.nist.gov/pubs/ai/100/2/e2025/final">NIST AI 100-2 E2025, <em>Adversarial Machine Learning: A Taxonomy '
       'and Terminology of Attacks and Mitigations</em></a> (March 2025): attacks on machine-learning systems such as evasion, '
       'poisoning and privacy attacks, and their mitigations')
CIC = ('<a href="https://www.unb.ca/cic/datasets/index.html">Canadian Institute for Cybersecurity datasets</a> (University of New '
       'Brunswick): public research data sets such as CIC-IDS2017 for intrusion detection, downloaded through a request form')
NIST = ('<a href="https://www.nist.gov/itl/ai-risk-management-framework">NIST AI Risk Management Framework</a>: the U.S. '
        'federal reference for identifying and managing the risks of an AI system')
ONET_DS = '<a href="https://www.onetonline.org/link/summary/15-2051.00">15-2051.00 Data Scientists</a>'
ONET_SW = '<a href="https://www.onetonline.org/link/summary/15-1252.00">15-1252.00 Software Developers</a>'
ONET_SEC = '<a href="https://www.onetonline.org/link/summary/15-1212.00">15-1212.00 Information Security Analysts</a>'
ONET_RS = '<a href="https://www.onetonline.org/link/summary/15-1221.00">15-1221.00 Computer and Information Research Scientists</a>'

GRAD = """<h3>Graduate credit and transfer</h3>
<p>This is a graduate course. Graduate programs accept transfer credit by petition and usually limit how much; a course taken at
one university is evaluated by the next program on its syllabus, not on its number. Keep the syllabus.</p>"""

AI_SEC = """<h2>AI Integration (Optional)</h2>
<p>Security is a field where AI tools are both the subject and an assistant. An assistant will write a feature-extraction script or
a classifier for network traffic quickly, and it will also make the errors this course exists to catch: training and testing on
records from the same capture so the score is inflated, ignoring how rare attacks are in real traffic, or reporting accuracy where
the false-alarm rate is what an analyst lives with. Never paste real logs, packet captures, credentials or incident data into a
third-party service; that can itself be a security incident. Follow your instructor's policy on AI-assisted work and be able to
explain every line you hand in.</p>"""


# =========================================================== CAI6803
def g6803():
    H = ["""<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Two titles.</strong> Two universities offer CAI6803 in Florida's public colleges and
universities. Florida Atlantic University teaches it under the statewide title, <em>Data Analysis and Modeling for
Cybersecurity</em>, and publishes a description. The University of West Florida (from August 2026) titles it <em>Deep Learning for
Cybersecurity</em>, and its description could not be read for this guide. Check the university's syllabus before relying on this
guide.</div>
<p><strong>CAI6803</strong> is a graduate course applying data science and machine learning to cybersecurity. <strong>Two Florida
public universities carry it, both at 3 credits</strong>: Florida Atlantic University (since May 2024) and the University of West
Florida (from August 2026).</p>
<h3>Data Analysis and Modeling for Cybersecurity (Florida Atlantic University)</h3>
<p>FAU's description: <em>"This course introduces data science to the field of cyber security. Digital investigation approaches for
cybersecurity are discussed. Further, data analytics and traffic analysis methodologies are presented. Data acquisition and sound
analysis methods are also explained. Approaches for inferring and attributing various types of cyberattacks are presented."</em>
Prerequisite: permission of the instructor. It is a lecture course of 3 hours a week.</p>
<h3>Deep Learning for Cybersecurity (University of West Florida)</h3>
<p>Only the title and credits were available. A course of this title commonly applies neural networks to security data (network
traffic, logs, malware samples, phishing messages) for detection and classification, and examines how such models can themselves be
attacked. That description is what such a course commonly covers, not UWF's published syllabus.</p>""",
         outcomes([
             "Apply data-analysis and modelling methods to cybersecurity data.",
             "Analyse network traffic and other security data to characterise attacks.",
             "FAU: explain digital investigation approaches, data acquisition and sound analysis methods for cybersecurity.",
             "FAU: infer and attribute types of cyberattacks from data.",
         ], [
             "Commonly covered (UWF's title): build and evaluate deep-learning models for intrusion, malware or phishing detection.",
             "Commonly covered: evaluate detection models with metrics suited to rare events, such as precision, recall and false-alarm rate.",
             "Commonly covered: describe attacks on machine-learning models themselves (evasion, poisoning) and their mitigations.",
             "Commonly covered: work with public security data sets and explain their limits.",
         ]),
         topics([
             "Data science applied to cybersecurity.",
             "Data acquisition and digital investigation.",
             "Data analytics and traffic analysis.",
             "Inference and attribution of cyberattacks.",
         ], [
             "Commonly covered: deep learning for detection (UWF's title).",
             "Commonly covered: adversarial machine learning.",
             "Commonly covered: frameworks for describing attacks, such as MITRE ATT&amp;CK.",
         ]),
         """<h2>Resources &amp; Tools</h2>
<ul>
<li>Python with pandas and scikit-learn, and PyTorch or TensorFlow for deep learning; packet-analysis tools such as Wireshark.</li>
<li>""" + CIC + """.</li>
<li>""" + ATTACK + """.</li>
<li>""" + AML + """.</li>
</ul>""",
         """<h2>Career Pathways</h2>
<ul>
<li>Security analysis, threat detection and digital forensics (O*NET """ + ONET_SEC + """), and security data science
(""" + ONET_DS + """).</li>
<li>In Florida these roles are found with defence and aerospace contractors, federal agencies and military installations, financial
services and health systems.</li>
</ul>""",
         """<h2>Where to Learn More</h2>
<ul>
<li>The related undergraduate course: <a href="/courses/CAI4802">CAI4802 Artificial Intelligence for Cybersecurity</a> (FAU, UWF).</li>
<li>""" + ATTACK + """.</li>
<li>""" + CSF + """.</li>
<li>""" + CIC + """.</li>
</ul>""",
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Florida Atlantic University (from May 2024)', 'Data Analysis and Modeling for Cybersecurity', '3', '3 lecture hours a week'],
             ['University of West Florida (from Aug. 2026)', 'Deep Learning for Cybersecurity', '3', 'not published'],
         ]) + """
<p>Both carry it at 3 credits. FAU records 3 lecture hours a week; the guide's 45 hours is that figure over a 15-week term, and the
Florida convention for a 3-credit lecture course.</p>
<h3>Two emphases on one number</h3>
<p>FAU's course is data analysis for investigation and attribution; UWF's title points to deep learning for detection. Both are
data-driven security courses, but a student who has taken one should not assume the other's material is covered. Compare the
syllabi when moving between the two universities.</p>
""" + GRAD,
         AI_SEC]
    pre = ("Graduate standing. FAU: permission of the instructor. UWF: not published. Expect programming in Python, statistics and "
           "machine learning, and networking and security fundamentals. FAU titles it Data Analysis and Modeling for "
           "Cybersecurity; UWF, Deep Learning for Cybersecurity.")
    save('CAI6803', 'Data Analysis and Modeling for Cybersecurity', H, 3, 45, pre)


# =========================================================== CAI6107
def g6107():
    H = ["""<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Two subjects on one number.</strong> The statewide title of CAI6107 is <em>Machine
Learning</em> (graduate). Florida Gulf Coast University teaches it as <em>Advanced Machine Learning</em> and the University of West
Florida as <em>Machine Learning</em>. Florida Atlantic University uses the same number, from August 2026, for a different course:
<em>Quantum Machine Learning</em>. UWF's description could not be read for this guide. Check which course your university teaches
before relying on this guide.</div>
<p><strong>CAI6107</strong> is a graduate machine-learning course. <strong>Three Florida public universities carry it, all at 3
credits</strong>: the University of West Florida (since August 2023), Florida Gulf Coast University (since August 2024) and Florida
Atlantic University (from August 2026).</p>
<h3>Advanced Machine Learning (Florida Gulf Coast University)</h3>
<p>FGCU's description: <em>"A broad introduction to advanced machine learning, including data pre-processing and feature selection;
anomaly detection; advanced learning approaches (meta-learning, semi-supervised learning, reinforcement learning, federated learning,
transfer learning, multimodal learning); biclustering; recommender systems; ensembles and committee machines; multilabel
classification; unstructured data mining; graph and network mining."</em></p>
<h3>Machine Learning (University of West Florida)</h3>
<p>Only the title and credits were available. Under the statewide title, a graduate machine-learning course commonly covers
supervised and unsupervised learning with their mathematical foundations, model evaluation and selection, and an introduction to
neural networks.</p>
<h3>Quantum Machine Learning (Florida Atlantic University)</h3>
<p>FAU's description: <em>"This course introduces the emerging field of Quantum Machine Learning (QML), which integrates quantum
computing principles with classical artificial intelligence (AI) and machine learning. Students will explore how quantum principles
such as superposition and entanglement can enhance learning algorithms, and they will gain practical experience implementing both
hybrid quantum-classical and fully quantum models using real and simulated quantum hardware. Students are expected to have completed
an undergraduate-level course in machine learning before enrolling in this course."</em> Prerequisite: graduate standing in
Electrical Engineering and Computer Science.</p>""",
         outcomes([
             "Machine Learning (FGCU, UWF): apply supervised and unsupervised learning methods to data, with sound pre-processing, feature selection and evaluation.",
             "Machine Learning (FGCU, UWF): select, tune and compare models, including ensembles.",
             "Quantum Machine Learning (FAU): explain how superposition and entanglement are used in learning algorithms.",
             "Quantum Machine Learning (FAU): implement hybrid quantum-classical and fully quantum models on simulated and real quantum hardware.",
         ], [
             "FGCU: apply meta-, semi-supervised, reinforcement, federated, transfer and multimodal learning.",
             "FGCU: detect anomalies; build recommender systems; mine unstructured data, graphs and networks.",
             "Commonly covered (UWF): derive learning methods from linear algebra, probability and optimisation.",
             "Commonly covered (FAU): encode classical data into quantum states; use quantum kernels and variational circuits.",
         ]),
         topics([
             "Machine Learning: data pre-processing and feature selection; model evaluation and selection.",
             "Machine Learning: ensembles; multilabel classification; anomaly detection.",
             "Quantum Machine Learning: qubits, superposition, entanglement and quantum circuits as they bear on learning.",
             "Quantum Machine Learning: hybrid quantum-classical models.",
         ], [
             "FGCU: meta-learning, federated, transfer and multimodal learning; biclustering; recommender systems; graph mining.",
             "Commonly covered: neural networks and deep learning; reinforcement learning.",
             "Quantum, commonly covered: quantum kernels, variational quantum circuits, the limits of current quantum hardware.",
         ]),
         """<h2>Resources &amp; Tools</h2>
<ul>
<li>Python with NumPy, pandas, scikit-learn and PyTorch or TensorFlow; Qiskit or a similar quantum SDK for FAU's course.</li>
<li>""" + SKL + """.</li>
<li>""" + CS229 + """.</li>
<li>For the quantum course: """ + IBMQML + """.</li>
</ul>""",
         """<h2>Career Pathways</h2>
<ul>
<li>Machine-learning engineering, data science and AI research (O*NET """ + ONET_DS + """; """ + ONET_RS + """).</li>
<li>Quantum machine learning is a research area: its graduates go mostly to doctoral study and research laboratories in quantum
computing.</li>
</ul>""",
         """<h2>Where to Learn More</h2>
<ul>
<li>Florida Gulf Coast University catalogue search: <a href="https://catalog.fgcu.edu/search/?P=CAI%206107">CAI 6107 Advanced Machine Learning</a>.</li>
<li>The undergraduate course most Florida universities teach: <a href="/courses/CAI4105">CAI4105 Machine Learning</a>.</li>
<li>Graduate machine learning under other numbers at other Florida universities: CAP5610 (UCF, FIU, Florida Poly, New
College) and CAP6610 (UF, FAU, UNF).</li>
<li>""" + CS229 + """.</li>
</ul>""",
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['University of West Florida (from Aug. 2023)', 'Machine Learning', '3', 'not published'],
             ['Florida Gulf Coast University (from Aug. 2024)', 'Advanced Machine Learning', '3', 'not published'],
             ['Florida Atlantic University (from Aug. 2026)', 'Quantum Machine Learning', '3', '3 lecture hours a week'],
         ]) + """
<p>All three carry it at 3 credits. The guide's 45 hours is derived from the Florida convention for a 3-credit lecture course, and
matches FAU's 3 lecture hours a week.</p>
<h3>One number, two subjects</h3>
<p>FGCU's and UWF's courses are graduate machine learning; FAU's is quantum computing applied to machine learning and assumes an
undergraduate machine-learning course already taken. A transfer evaluator matching on the number alone cannot tell them apart.
A student who took one and moves to a program expecting the other has not covered its subject, and should carry the syllabus.</p>
""" + GRAD,
         """<h2>AI Integration (Optional)</h2>
<p>An assistant will write a working pipeline or a Qiskit circuit in seconds, and it will also leak test data into
pre-processing, tune on the test set, or produce quantum code for a library version that no longer exists. Audit what it writes:
where the data is split, what the baseline is, and whether the result would survive a fresh data set. In the quantum course, be
especially wary of confident claims that a quantum model outperforms a classical one; check the comparison. Follow your instructor's
policy on AI-assisted work.</p>"""]
    pre = ("Graduate standing. FAU (Quantum Machine Learning): graduate standing in Electrical Engineering and Computer Science, and "
           "an undergraduate machine-learning course expected. FGCU and UWF: not published; expect Python, linear algebra, "
           "probability and statistics. FAU's course is a different subject from FGCU's and UWF's.")
    save('CAI6107', 'Machine Learning (graduate) / Quantum Machine Learning', H, 3, 45, pre)


# =========================================================== CAI5607
def g5607():
    H = ["""<h2>Course Description</h2>
<p><strong>CAI5607 Generative Artificial Intelligence</strong> is a graduate course on the models that generate text, images and
other content: large transformer-based language and multimodal models and diffusion models. <strong>Two Florida public universities
carry it, both at 3 credits and both new from August 2026</strong>: Florida International University (<em>Generative Artificial
Intelligence</em>) and the University of West Florida (<em>Generative AI</em>).</p>
<p>FIU's description: <em>"This graduate course introduces Generative Artificial Intelligence (GenAI), focusing on modern techniques
such as diffusion models and large transformer-based language and multimodal models. It covers core foundations, model training and
deployment strategies, real-world applications, and societal implications of GenAI."</em> FIU files it as a lecture course.
UWF's description could not be read for this guide.</p>""",
         outcomes([
             "Explain the foundations of generative AI and how generative models differ from predictive ones.",
             "Explain how diffusion models and large transformer-based language and multimodal models are built and trained.",
             "Describe strategies for training, adapting and deploying generative models.",
             "Apply generative models to real-world problems.",
             "Analyse the societal implications of generative AI.",
         ], [
             "Commonly covered: earlier generative models (variational autoencoders, generative adversarial networks, normalising flows) as background to diffusion.",
             "Commonly covered: fine-tune a pretrained model and build retrieval-augmented or prompting pipelines.",
             "Commonly covered: evaluate generated output for quality, fabrication, bias and safety.",
             "Commonly covered: discuss copyright, provenance and the detection of generated content.",
         ]),
         topics([
             "Foundations of generative modelling.",
             "Transformer-based large language models and multimodal models.",
             "Diffusion models.",
             "Training and deployment strategies.",
             "Applications and societal implications.",
         ], [
             "Commonly covered: VAEs, GANs and flows.",
             "Commonly covered: fine-tuning, parameter-efficient adaptation, retrieval-augmented generation.",
             "Commonly covered: evaluation, safety, intellectual property.",
         ]),
         """<h2>Resources &amp; Tools</h2>
<ul>
<li>Python with PyTorch and the Hugging Face Transformers and Diffusers libraries; GPU access through a university cluster or a cloud
notebook.</li>
<li>""" + CS236 + """.</li>
<li>""" + HFDIFF + """.</li>
<li>""" + HF + """.</li>
</ul>""",
         """<h2>Career Pathways</h2>
<ul>
<li>Applied AI and machine-learning engineering, AI product development and research (O*NET """ + ONET_SW + """;
""" + ONET_DS + """; """ + ONET_RS + """).</li>
<li>Generative AI is used in Florida's simulation and training industry in the Orlando corridor, in media and entertainment, health
systems and financial services.</li>
</ul>""",
         """<h2>Where to Learn More</h2>
<ul>
<li>The graduate course on large language models alone: <a href="/courses/CAI5335">CAI5335 Large Language Models</a> (USF, UWF).</li>
<li>Deep learning, the usual foundation: <a href="/courses/CAI5205">CAI5205 Deep Learning</a>.</li>
<li>""" + CS236 + """.</li>
<li>""" + HFDIFF + """.</li>
</ul>""",
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Florida International University (from Aug. 2026)', 'Generative Artificial Intelligence', '3', 'not published (lecture)'],
             ['University of West Florida (from Aug. 2026)', 'Generative AI', '3', 'not published'],
         ]) + """
<p>Both carry it at 3 credits. Neither publishes contact hours; the guide's 45 hours is derived from the Florida convention for a
3-credit lecture course.</p>
<h3>Prerequisites</h3>
<p>Neither university's prerequisites could be read. A graduate course on these models assumes Python, machine learning and some deep
learning, with the linear algebra and probability they use; ask the instructor if you lack them. The field changes from term to term,
so the models a section uses will differ from those named here.</p>
""" + GRAD,
         """<h2>AI Integration (Optional)</h2>
<p>Here the AI tool is the subject. Use generative tools to explore their behaviour, and treat their explanations of how they work
with scepticism: models describe their own training inaccurately and cite papers that do not exist. Check claims against the papers.
Generated images and text raise questions of copyright and attribution; say when you used a tool, follow your instructor's policy,
and keep confidential data out of third-party services.</p>"""]
    pre = ("Graduate standing. Neither FIU nor UWF publishes prerequisites that could be read. Expect Python, machine learning and "
           "some deep learning, with linear algebra and probability; ask the instructor if you lack them.")
    save('CAI5607', 'Generative Artificial Intelligence', H, 3, 45, pre)


# =========================================================== CAI5205
def g5205():
    H = ["""<h2>Course Description</h2>
<p><strong>CAI5205 Deep Learning</strong> is a graduate course on artificial neural networks and the methods for training them.
<strong>Three Florida public universities carry it, all at 3 credits</strong>: the University of South Florida (since August 2024),
Florida Gulf Coast University (since August 2024, as <em>Advanced Neural Networks and Deep Learning</em>) and the University of West
Florida (from August 2026).</p>
<ul>
<li><strong>University of South Florida</strong>: <em>"The study of deep learning is a subset of machine learning that focuses on
neural networks."</em> Its topics include the mathematics behind deep learning, single- and multi-layer neural networks, applications,
and the ethical concerns raised by its use. No prerequisites listed.</li>
<li><strong>Florida Gulf Coast University</strong>: <em>"This course focuses on advanced concepts and applications of artificial
neural networks and deep learning, exploring the cutting-edge developments in the field. Participants will gain an in-depth
understanding of the latest architectures, optimization techniques, and emerging trends in neural network research and
applications."</em></li>
<li><strong>University of West Florida</strong>: the description could not be read for this guide.</li>
</ul>
<p>USF's version starts from the mathematics and single-layer networks; FGCU's is pitched at advanced architectures and current
research.</p>""",
         outcomes([
             "Explain the mathematics of neural networks: linear algebra, gradients, loss functions and backpropagation.",
             "Build and train single- and multi-layer neural networks.",
             "Use optimisation and regularisation techniques to train deep networks well.",
             "Apply deep-learning architectures to real problems and evaluate the results.",
         ], [
             "FGCU: analyse the latest architectures and emerging trends in neural-network research.",
             "USF: discuss the ethical concerns raised by deep learning.",
             "Commonly covered: apply convolutional networks to images and recurrent networks or transformers to sequences.",
             "Commonly covered: use transfer learning from pretrained models.",
         ]),
         topics([
             "The mathematics of deep learning.",
             "Single- and multi-layer networks; backpropagation.",
             "Optimisation and regularisation.",
             "Deep-learning architectures and applications.",
         ], [
             "Commonly covered: convolutional networks, recurrent networks, attention and transformers.",
             "Commonly covered: generative models and representation learning.",
             "Ethics of deep learning (USF).",
         ]),
         """<h2>Resources &amp; Tools</h2>
<ul>
<li>Python with PyTorch or TensorFlow; GPU access through a university cluster or a cloud notebook.</li>
<li>""" + DLBOOK + """.</li>
<li>""" + D2L + """.</li>
</ul>""",
         """<h2>Career Pathways</h2>
<ul>
<li>Machine-learning and deep-learning engineering, computer vision and language-model development, and AI research (O*NET
""" + ONET_DS + """; """ + ONET_RS + """).</li>
<li>In Florida these skills are used in defence and aerospace, simulation and training in the Orlando corridor, health systems and
financial services.</li>
</ul>""",
         """<h2>Where to Learn More</h2>
<ul>
<li>University of South Florida course inventory: <a href="https://cloud.usf.edu/academic-programs/details/prefix/CAI/code/5205">CAI 5205 Deep Learning</a>.</li>
<li>Florida Gulf Coast University catalogue search: <a href="https://catalog.fgcu.edu/search/?P=CAI%205205">CAI 5205 Adv Neural Net &amp; Deep Learning</a>.</li>
<li>The same subject under other numbers: CAP6619 Deep Learning (Florida Atlantic University) and CAP5619 Deep and Reinforcement
Learning Fundamentals (Florida State University).</li>
<li>""" + D2L + """.</li>
</ul>""",
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['University of South Florida (from Aug. 2024)', 'Deep Learning', '3', 'not published'],
             ['Florida Gulf Coast University (from Aug. 2024)', 'Adv Neural Net &amp; Deep Learning', '3', 'not published'],
             ['University of West Florida (from Aug. 2026)', 'Deep Learning', '3', 'not published'],
         ]) + """
<p>All three carry it at 3 credits. None publishes contact hours; the guide's 45 hours is derived from the Florida convention for a
3-credit lecture course.</p>
<h3>Course numbers</h3>
<p>USF's earlier graduate deep-learning course, CAP6619, was discontinued in the state record on 2 August 2024, the day CAI5205 began
there; older USF transcripts may carry the subject under that number. Florida Atlantic University still teaches deep learning as
CAP6619. Course-number equivalence does not cross numbers, so a student moving between universities should have the syllabus
evaluated.</p>
<h3>Prerequisites</h3>
<p>USF lists none, but the course assumes Python, a first machine-learning course, and the linear algebra, calculus and probability
deep learning uses. Expect 8–12 hours a week outside class, more when training models.</p>
""" + GRAD,
         """<h2>AI Integration (Optional)</h2>
<p>An assistant will write a PyTorch training loop in seconds, and it will also leave the model in training mode during evaluation,
normalise with statistics from the test set, or pick hyperparameters that look good on one run. Treat generated code as something to
audit: check the data split, the baseline, and whether results hold across random seeds. Be able to explain every line, follow your
instructor's policy on AI-assisted work, and say when you used a tool.</p>"""]
    pre = ("Graduate standing. USF lists none; FGCU's and UWF's could not be read. Expect Python, a first machine-learning course, "
           "and linear algebra, calculus and probability. FGCU's version is pitched at advanced architectures.")
    save('CAI5205', 'Deep Learning (graduate)', H, 3, 45, pre)


# =========================================================== CAI4841
def g4841():
    H = ["""<h2>Course Description</h2>
<p><strong>CAI4841 Computer Vision</strong> is the upper-division undergraduate course on making computers interpret images and
video: how images are formed, how features are found and matched, and how objects and scenes are recognised. <strong>Two Florida
public universities carry it, both at 3 credits</strong>: Florida International University (<em>Introduction to Computer
Vision</em>, since August 2025) and the University of South Florida (<em>Computer Vision</em>, from August 2026).</p>
<ul>
<li><strong>Florida International University</strong>: <em>"Computer Vision is a rapidly expanding area and it is becoming
progressively easier for developers to make use of this field due to the ready availability of high quality libraries (such as OpenCV
2). This course is intended to facilitate the practical use of computer vision with the goal being to bridge the gap between the theory
and the practical implementation of computer vision."</em> FIU files it as a lecture course.</li>
<li><strong>University of South Florida</strong>: <em>"Introduction to topics such as image formation, segmentation, feature
extraction, matching,"</em> continuing with shape recovery, texture analysis, object recognition and dynamic scene analysis.
Prerequisite COP 4530 (Data Structures), C or better.</li>
</ul>
<p>FIU's version is practical, built on libraries such as OpenCV; USF's lists the classical topics of the field.</p>""",
         outcomes([
             "Explain how images are formed and represented.",
             "Apply segmentation and feature extraction to images.",
             "Match features between images and recognise objects.",
             "Implement computer-vision methods with a standard library such as OpenCV.",
         ], [
             "USF: recover shape, analyse texture and analyse dynamic scenes.",
             "FIU: connect the theory of computer vision to practical implementation.",
             "Commonly covered: apply convolutional neural networks to image classification and detection.",
             "Commonly covered: calibrate a camera and reason about geometry across multiple views.",
         ]),
         topics([
             "Image formation and representation; filtering.",
             "Segmentation and feature extraction.",
             "Feature matching.",
             "Object recognition.",
         ], [
             "USF: shape recovery, texture analysis, dynamic scene analysis (motion).",
             "Commonly covered: camera models and stereo; deep learning for vision.",
         ]),
         """<h2>Resources &amp; Tools</h2>
<ul>
<li>Python or C++ with OpenCV and NumPy; PyTorch where the course covers deep learning.</li>
<li>""" + OPENCV + """.</li>
<li>""" + SZEL + """.</li>
<li>""" + CS231N + """.</li>
</ul>""",
         """<h2>Career Pathways</h2>
<ul>
<li>Computer-vision and machine-learning engineering, robotics, autonomous systems and medical imaging (O*NET """ + ONET_SW + """;
""" + ONET_DS + """).</li>
<li>In Florida, vision work is done in defence and aerospace (targeting, surveillance, space imaging), simulation and training in the
Orlando corridor, agriculture technology and health systems.</li>
<li>The course prepares for graduate computer vision.</li>
</ul>""",
         """<h2>Where to Learn More</h2>
<ul>
<li>University of South Florida course inventory: <a href="https://cloud.usf.edu/academic-programs/details/prefix/CAI/code/4841">CAI 4841 Computer Vision</a>.</li>
<li>The lower-division course at Florida's state colleges: <a href="/courses/CAI2840C">CAI2840C</a> and <a href="/courses/CAI2840">CAI2840</a>
Introduction to Computer Vision. They do not substitute for this upper-division course.</li>
<li>The same subject under other numbers: CAP4410 Computer Vision (University of Florida; Florida Polytechnic University from August
2026) and the robot-vision course CAP4453 (UCF, FIU, Florida Poly).</li>
<li>""" + CS231N + """.</li>
</ul>""",
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Florida International University (from Aug. 2025)', 'Introduction to Computer Vision', '3', 'not published (lecture)'],
             ['University of South Florida (from Aug. 2026)', 'Computer Vision', '3', 'not published'],
         ]) + """
<p>Both carry it at 3 credits. Neither publishes contact hours; the guide's 45 hours is derived from the Florida convention for a
3-credit lecture course.</p>
<h3>Prerequisites and course numbers</h3>
<p>USF requires COP 4530 Data Structures with a C or better; FIU's prerequisites could not be read. Expect programming and the
linear algebra and calculus that image processing uses. USF's earlier undergraduate course, CAP4410 Computer Vision, was discontinued
in the state record in August 2024. Course-number equivalence does not cross numbers, so a student moving between universities should
have the syllabus evaluated.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>An assistant will write OpenCV code quickly, and it will also mix up colour orders (OpenCV loads images as BGR), confuse row and
column coordinates, or call functions from an older OpenCV version. Run and check what it writes, look at the output images, and be
able to explain the method. Images of people are personal data: do not upload them to third-party services without permission.
Follow your instructor's policy on AI-assisted work.</p>"""]
    pre = ("USF: COP4530 Data Structures, C or better. FIU: not published. Expect programming (Python or C++), linear algebra and "
           "calculus. Upper-division; the state colleges' CAI2840C/CAI2840 does not substitute for it.")
    save('CAI4841', 'Computer Vision', H, 3, 45, pre)


# =========================================================== CAI4802
def g4802():
    H = ["""<h2>Course Description</h2>
<p><strong>CAI4802 Artificial Intelligence for Cybersecurity</strong> is an upper-division undergraduate course applying machine
learning to security problems. <strong>Two Florida public universities carry it, both at 3 credits</strong>: Florida Atlantic
University (since August 2024) and the University of West Florida (from August 2026, as <em>Artificial Intelligence and Machine
Learning for Cybersecurity</em>).</p>
<p>FAU's description: <em>"This course introduces artificial intelligence methods within the field of cybersecurity. Students learn
how supervised learning, unsupervised learning and big data are applied in practice to relevant various cybersecurity models,
including in characterizing cyber-attacks, malware and intrusion detection, and threat modeling. The importance of fairness,
transparency and explainability in cybersecurity machine learning models is highlighted."</em> Prerequisites: CAP 4773 and COP 3410C
or COP 3530C, each with a C or better. It is a lecture course of 3 hours a week.</p>
<p>UWF's description could not be read for this guide; its title names the same subject.</p>""",
         outcomes([
             "Apply supervised and unsupervised learning to cybersecurity problems.",
             "Characterise cyberattacks from data.",
             "Build and evaluate models for malware and intrusion detection.",
             "Apply machine learning to threat modelling.",
             "Explain the importance of fairness, transparency and explainability in security models.",
         ], [
             "Work with big-data methods on security data (FAU).",
             "Commonly covered: evaluate detectors with precision, recall and false-alarm rate on imbalanced data.",
             "Commonly covered: describe attacks on machine-learning models (evasion, poisoning) and their mitigations.",
         ]),
         topics([
             "Supervised and unsupervised learning for security.",
             "Big data in cybersecurity.",
             "Characterising cyberattacks; malware and intrusion detection.",
             "Threat modelling.",
             "Fairness, transparency and explainability.",
         ], [
             "Commonly covered: adversarial machine learning.",
             "Commonly covered: public security data sets and their limits.",
         ]),
         """<h2>Resources &amp; Tools</h2>
<ul>
<li>Python with pandas and scikit-learn; packet-analysis tools such as Wireshark.</li>
<li>""" + CIC + """.</li>
<li>""" + ATTACK + """.</li>
<li>""" + AML + """.</li>
</ul>""",
         """<h2>Career Pathways</h2>
<ul>
<li>Security analysis and threat detection (O*NET """ + ONET_SEC + """) and security data science (""" + ONET_DS + """).</li>
<li>In Florida these roles are found with defence and aerospace contractors, federal agencies and military installations, financial
services and health systems.</li>
<li>The course prepares for graduate study such as <a href="/courses/CAI6803">CAI6803 Data Analysis and Modeling for
Cybersecurity</a>.</li>
</ul>""",
         """<h2>Where to Learn More</h2>
<ul>
<li>The undergraduate machine-learning course: <a href="/courses/CAI4105">CAI4105 Machine Learning</a>.</li>
<li>""" + ATTACK + """.</li>
<li>""" + CSF + """.</li>
<li>""" + NIST + """.</li>
</ul>""",
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Florida Atlantic University (from Aug. 2024)', 'Artificial Intelligence for Cybersecurity', '3', '3 lecture hours a week'],
             ['University of West Florida (from Aug. 2026)', 'Artificial Intelligence and Machine Learning for Cybersecurity', '3', 'not published'],
         ]) + """
<p>Both carry it at 3 credits. FAU records 3 lecture hours a week; the guide's 45 hours is that figure over a 15-week term.</p>
<h3>Prerequisites</h3>
<p>FAU requires CAP 4773 and either COP 3410C or COP 3530C (data structures), each with a C or better. UWF's prerequisites could not
be read. A student moving between the two should expect the course to assume a prior machine-learning or data-science course and
data structures.</p>""",
         AI_SEC]
    pre = ("FAU: CAP4773 and COP3410C or COP3530C, each C or better. UWF: not published. Expect Python, data structures, a prior "
           "machine-learning or data-science course, and networking and security fundamentals.")
    save('CAI4802', 'Artificial Intelligence for Cybersecurity', H, 3, 45, pre)


GMLCC = ('<a href="https://developers.google.com/machine-learning/crash-course">Google\'s Machine Learning Crash Course</a>: '
         'free lessons and exercises on regression, classification, neural networks, production systems and fairness')


# =========================================================== CAI3012C (arrived mid-run)
def g3012c():
    H = ["""<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>Broward College</em> offers CAI3012C in Florida's
public colleges and universities, and its catalogue could not be read for this guide, so the state record supplies only the title and
credits. This guide sets out what the record shows and what a course of this kind commonly covers. Check Broward's syllabus before
relying on it.</div>
<p><strong>CAI3012C Machine Learning with Python II</strong> is an upper-division (3000-level) machine-learning course with an
integrated laboratory (the <strong>C</strong> suffix), carried by <strong>Broward College at 4 credits</strong> since December 2024.
A 3000-level number at a state college means the course belongs to one of the college's bachelor's degrees rather than to the
associate-degree transfer track.</p>
<p>The title says it is the second course of a sequence. The state record shows no <em>Machine Learning with Python I</em> on the
CAI prefix; Broward does carry <a href="/courses/COP2044C">COP2044C Machine Learning with Python</a> (3 credits, since 2022), which by
its title is the likely first course. That reading is an inference from the titles, not from a published prerequisite.</p>
<p>A second course in applied machine learning with Python commonly moves from the basic supervised methods of a first course to
model tuning, ensembles, unsupervised learning, neural networks and complete projects on real data. The outcomes and topics below
marked "commonly covered" describe such a course, not Broward's published syllabus.</p>""",
         outcomes([
             "Build, train and evaluate machine-learning models in Python.",
             "Complete hands-on laboratory work applying machine learning to data.",
         ], [
             "Commonly covered: tune models with cross-validation and hyperparameter search, and compare them with suitable metrics.",
             "Commonly covered: apply ensemble methods such as random forests and gradient boosting.",
             "Commonly covered: apply unsupervised methods: clustering and dimensionality reduction.",
             "Commonly covered: build and train neural networks with a deep-learning library.",
             "Commonly covered: carry a project from raw data to a documented, reproducible model.",
         ]),
         topics([
             "Machine learning in Python: data preparation, training and evaluation.",
             "Laboratory projects on real data sets.",
         ], [
             "Commonly covered: model selection, cross-validation and hyperparameter tuning.",
             "Commonly covered: ensembles; support vector machines.",
             "Commonly covered: clustering; principal component analysis.",
             "Commonly covered: introductory neural networks and deep learning.",
             "Commonly covered: pipelines, reproducibility and responsible use.",
         ]),
         """<h2>Resources &amp; Tools</h2>
<ul>
<li>Python in Jupyter or Google Colab, with NumPy, pandas, scikit-learn and Matplotlib; PyTorch or TensorFlow if neural networks are
covered.</li>
<li>""" + SKL + """.</li>
<li>""" + GMLCC + """.</li>
</ul>""",
         """<h2>Career Pathways</h2>
<ul>
<li>Entry-level data analysis, data science and machine-learning roles (O*NET """ + ONET_DS + """; """ + ONET_SW + """).</li>
<li>In South Florida these skills are used in financial services, health systems, logistics and the port and airport economy.</li>
</ul>""",
         """<h2>Where to Learn More</h2>
<ul>
<li>Broward's likely first course: <a href="/courses/COP2044C">COP2044C Machine Learning with Python</a>. Broward's other
upper-division AI course: <a href="/courses/CAI4805C">CAI4805C Artificial Intelligence for Data</a>.</li>
<li>Lower-division machine learning at other Florida state colleges: <a href="/courses/CAI2100C">CAI2100C Machine Learning
Foundations</a> and <a href="/courses/CAI2010">CAI2010 Introduction to AI and Machine Learning with Python Programming</a> (Daytona
State).</li>
<li>The university course: <a href="/courses/CAI4105">CAI4105 Machine Learning</a>.</li>
<li>""" + CS229 + """.</li>
</ul>""",
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Broward College (from Dec. 2024)', 'Machine Learning with Python II', '4', 'not published'],
         ]) + """
<p>Broward is the only carrier, at 4 credits. Its catalogue, which normally publishes lecture and laboratory hours, could not be read.
The guide's 60 hours is the minimum Florida's definition of a credit hour gives for 4 credits (15 hours of instruction per credit);
an integrated laboratory usually adds scheduled hours beyond that, so expect more time in class.</p>
<h3>Transfer</h3>
<p>No other Florida public institution carries this number, so the state's course-number equivalence cannot carry it. A student moving
on should keep the syllabus and ask the receiving program to evaluate it, probably against its own machine-learning course
(CAI4105 or similar at a university).</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>An assistant will write a scikit-learn pipeline in seconds, and it will also scale the whole data set before splitting it, report
accuracy on an imbalanced class without saying so, or tune on the test set: the classic errors a machine-learning course teaches you to
find. Audit generated code: where the data is split, what the baseline is, whether the metric fits the problem. Be able to explain every
line you hand in, and follow your instructor's policy on AI-assisted work.</p>"""]
    pre = ("Broward College only; its prerequisites could not be read. By its title it follows a first machine-learning course, "
           "probably Broward's COP2044C Machine Learning with Python. Expect Python programming and introductory statistics. "
           "Upper-division (3000-level) with an integrated lab, 4 credits.")
    save('CAI3012C', 'Machine Learning with Python II', H, 4, 60, pre)


g3012c()
g6803()
g6107()
g5607()
g5205()
g4841()
g4802()
