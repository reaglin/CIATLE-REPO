# -*- coding: utf-8 -*-
"""Batch 289: build the CAI6602, CAI6828, CAI4223, CAI4606, CAI2200, CAI4304 and CAI4827 guide drafts.

    python scratchpad/b289_build.py        (run from Tools/)

Sources read this batch (2026-12-09):
  - SCNS flat file (scratchpad/b285/carr.py, scratchpad/b289/titles.py): carriers, titles, credits, effective dates; no clock hours.
      CAI6602: FGCU only, 3 (eff 2026-08). CAI6828, CAI4827: UWF only, 3 (both eff 2026-08-24). CAI4223: FAU 3 (2026-01); Keiser
        (private) "Large Language Modeling". CAI4606: UWF only, 3 (no effective date). CAI2200: Valencia only, 3 (2025-01).
        CAI4304: FAU (2026-01), FIU (2026-08), Florida Poly (2026-08-17), all 3; Keiser (private) since 2023.
      Related: CAP4641 (UCF, UF, USF from 2026-08), CAI4313 FGCU, CAI3303C MDC, CAI2300/CAI2300C (12 colleges), graduate CAI5307
        USF, CAI6307 UF/FGCU, CAP5640 FIU, CAP6640 FAU/UCF; LLMs: USF CAI4332 pending (P, 2027-08), CAI5335 USF/UWF, UF CAI6007;
        GenAI: CAI5607 FIU/UWF, UWF CAI4829, FIU CAI4863, FAU CAI4742; deep learning: CAI4203 FGCU/FIU/FLPOLY/USF/UWF.
      Valencia's COP1000 rows are discontinued (1996, 2014); its active course is COP1000C (2023-09).
  - FAU Coursedog cache: CAI4223 and CAI4304 (descriptions, prerequisites, 3 lecture/contact hours). FIU Coursedog cache: CAI4304
    (description, prerequisites, lecture).
  - Browser-UA fetches (scratchpad/b286/probe.py): FGCU catalog.fgcu.edu/search/?P=CAI%206602 (description); UWF
    catalog.uwf.edu/search/?P=CAI%204827, %206828, %204606 and courseinformation/courses/cai/cai.pdf (descriptions, prerequisites,
    concurrent listing; UWF answered again after batches 286-287 found it down); Valencia coursesoffered/cai/ (CAI 2200, 3/3/0).
    Florida Poly acalog search: empty 202 (blocked, as before).
  - Outside links read this run: course.fast.ai, docs.github.com Copilot "About GitHub Copilot", genai.owasp.org/llm-top-10/,
    HF LLM Course, HF Diffusion Models Course, d2l.ai, Stanford CS224N, O*NET 15-1252.00, 15-2051.00, 15-1221.00.
    Not used: NIST SP 800-218A page (503).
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


def c(cid, label=None):
    return '<a href="/courses/' + cid + '">' + cid + (' ' + label if label else '') + '</a>'


HF = ('<a href="https://huggingface.co/learn/llm-course/chapter1/1">Hugging Face LLM Course</a>: free lessons on transformer '
      'language models, fine-tuning and the Hugging Face libraries')
HFDIFF = ('<a href="https://huggingface.co/learn/diffusion-course/unit0/1">Hugging Face Diffusion Models Course</a>: a free course on '
          'the theory of diffusion models and generating images and audio with the Diffusers library')
D2L = ('<a href="https://d2l.ai/"><em>Dive into Deep Learning</em></a> (Zhang, Lipton, Li, Smola): a free interactive textbook with '
       'runnable code, with chapters on attention and transformers, NLP, computer vision, GANs and recommender systems')
CS224N = ('<a href="https://web.stanford.edu/class/cs224n/">Stanford CS224N, Natural Language Processing with Deep Learning</a>: a '
          'university course with public materials (a similar course, not an equivalent for transfer)')
FASTAI = ('<a href="https://course.fast.ai/">Practical Deep Learning for Coders</a> (fast.ai): a free course for people with about a '
          'year of coding experience, covering image and text models, deployment and data ethics, with Jupyter notebooks')
COPILOT = ('<a href="https://docs.github.com/en/copilot/get-started/what-is-github-copilot">About GitHub Copilot</a> (GitHub Docs): '
           'an AI coding assistant used in editors, on the command line and in code review, now with coding agents')
OWASP = ('<a href="https://genai.owasp.org/llm-top-10/">OWASP Top 10 for LLM Applications</a> (OWASP Gen AI Security Project): the '
         'common security risks of software built on language models, such as prompt injection and improper output handling')
ONET_SW = '<a href="https://www.onetonline.org/link/summary/15-1252.00">15-1252.00 Software Developers</a>'
ONET_DS = '<a href="https://www.onetonline.org/link/summary/15-2051.00">15-2051.00 Data Scientists</a>'
ONET_RS = ('<a href="https://www.onetonline.org/link/summary/15-1221.00">15-1221.00 Computer and Information Research '
           'Scientists</a>')

CONV45 = 'the guide\'s 45 hours is the Florida convention for a 3-credit lecture course (3 hours a week over a 15-week term).'
UWF_SEARCH = '<a href="https://catalog.uwf.edu/search/?P=CAI%20{n}">UWF catalogue entry for CAI {n}</a>'


# =========================================================== CAI6602
def g6602():
    H = ["""<h2>Course Description</h2>
""" + box("""Only <em>Florida Gulf Coast University</em> offers CAI6602 in Florida's public colleges and universities (from August
2026), and it publishes a two-sentence description with no prerequisite. This guide sets out what the record shows and what a
course of this kind commonly covers. Check FGCU's syllabus before relying on it.""") + """
<p><strong>CAI6602 AI and Applications</strong> is a 3-credit graduate course at Florida Gulf Coast University, new in August 2026.
FGCU's description: <em>"Application of AI techniques and frameworks to various problems, such as structured and unstructured data
analysis, natural language processing, computer vision, recommender systems, and robotics. Models include neural networks, machine
learning, deep learning, and generative AI."</em></p>
<p>It is a broad, applied graduate course: one term spent using established methods and frameworks across several kinds of
problem, rather than a deep treatment of any one. FGCU's catalogue entry lists no prerequisite; graduate courses of this kind
usually expect Python programming and some statistics.</p>""",
         outcomes([
             "Apply AI techniques and frameworks to structured and unstructured data analysis.",
             "Apply AI to natural language processing and computer vision problems.",
             "Apply AI to recommender systems and robotics.",
             "Use neural networks, machine learning, deep learning and generative AI models in applications.",
         ], [
             "Commonly covered: choose a suitable model for a problem and evaluate it with appropriate metrics.",
             "Commonly covered: use pretrained models and fine-tune them rather than training from scratch.",
             "Commonly covered: complete an applied project on a real data set.",
         ]),
         topics([
             "Structured and unstructured data analysis.", "Natural language processing.", "Computer vision.",
             "Recommender systems.", "Robotics.", "Neural networks, machine learning and deep learning.", "Generative AI.",
         ], [
             "Commonly covered: Python frameworks such as scikit-learn and PyTorch or TensorFlow.",
             "Commonly covered: transfer learning and pretrained models.",
             "Commonly covered: ethics, bias and responsible use.",
         ]),
         "<h2>Resources &amp; Tools</h2>\n" + plain(["Python with scikit-learn and a deep-learning framework.", D2L + ".", HF + "."]),
         "<h2>Career Pathways</h2>\n" + plain([
             "Roles that apply AI to an organisation's data: data scientists (O*NET " + ONET_DS + ") and software developers "
             "building AI features (" + ONET_SW + ").",
         ]),
         "<h2>Where to Learn More</h2>\n" + plain([
             "FGCU's catalogue entry: <a href=\"https://catalog.fgcu.edu/search/?P=CAI%206602\">CAI 6602 AI and Applications</a>.",
             "FGCU's other graduate AI courses: " + c('CAI5205', 'Deep Learning') + ", " + c('CAI6107', 'Machine Learning') + " and "
             + c('CAI6307', 'Natural Language Processing') + ".",
             D2L + ".",
         ]),
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Florida Gulf Coast University (from Aug. 2026)', 'AI and Applications', '3', 'not published'],
         ]) + "\n<p>FGCU does not publish contact hours; " + CONV45 + """</p>
<h3>A new course</h3>
<p>The course begins in August 2026, so no syllabus from a previous term exists. Its breadth means the mix of topics will depend on
the instructor; ask which applications get the most time.</p>
<h3>Graduate credit and transfer</h3>
<p>Graduate programmes accept transfer credit by petition and usually limit how much; keep the syllabus.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>AI is the subject, and coding assistants will write much of the routine code for these applications. What the student must
still do is judge the result: whether the model was evaluated on data it had not seen, whether the metric suits the problem, and
whether the output is fair to the people it affects. Follow your instructor's policy on AI-assisted work.</p>"""]
    pre = "None listed by FGCU; graduate standing. Expect Python programming and some statistics. Offered only at Florida Gulf Coast University, from August 2026."
    save('CAI6602', 'AI and Applications', H, 3, 45, pre)


# =========================================================== CAI6828 / CAI4827 (UWF, one title at two levels)
PAIR = """<h3>Two courses with this title at UWF</h3>
<p>UWF carries <em>Artificial Intelligence Enabled Software Development</em> at two levels, both from August 2026:
""" + c('CAI4827') + """ for undergraduates (prerequisite CAI 4930 or CAI 4002) and """ + c('CAI6828') + """ for graduate students
(prerequisite CAI 6005 or CAI 5931). They have <strong>different descriptions</strong>, and UWF does not list them as offered
concurrently. Check with the department before taking both.</p>"""


def g6828():
    H = ["""<h2>Course Description</h2>
""" + box("""Only the <em>University of West Florida</em> offers CAI6828 in Florida's public colleges and universities (from
August 2026), and it publishes a short description. This guide sets out what the record shows and what a course of this kind
commonly covers. Check UWF's syllabus before relying on it.""") + """
<p><strong>CAI6828 Artificial Intelligence Enabled Software Development</strong> is a 3-credit graduate course in UWF's Department
of Cybersecurity and Information Technology. UWF's description: <em>"This course introduces the integration of artificial
intelligence (AI) techniques and tools in the software development lifecycle. Students will learn how AI can enhance requirements
analysis, design, coding, testing, debugging, deployment, and maintenance of software systems. The course covers the use of common
AI models to support productivity, automation, and innovation in software engineering. Ethical, legal, and professional issues
related to AI-assisted development will be emphasized."</em></p>
<p>The course is about <strong>using AI to build software</strong>, across the whole lifecycle, rather than building AI models.
Its prerequisite is one of UWF's graduate AI introductions: CAI 6005 Artificial Intelligence Fundamentals or CAI 5931 Emerging Trends
in Artificial Intelligence.</p>""",
         outcomes([
             "Explain how AI techniques and tools fit into each stage of the software development lifecycle.",
             "Use AI tools in requirements analysis, design, coding, testing, debugging, deployment and maintenance.",
             "Use common AI models to support productivity and automation in software engineering.",
             "Analyse the ethical, legal and professional issues of AI-assisted development.",
         ], [
             "Commonly covered: review, test and correct AI-generated code before accepting it.",
             "Commonly covered: generate test cases and documentation with AI tools, and judge their quality.",
             "Commonly covered: use coding agents for multi-step changes, with human review.",
             "Commonly covered: identify the security risks of AI-assisted code and of applications that call language models.",
         ]),
         topics([
             "AI across the software development lifecycle.", "AI-assisted requirements analysis and design.",
             "AI-assisted coding, testing and debugging.", "AI in deployment and maintenance.",
             "Common AI models for productivity, automation and innovation.",
             "Ethical, legal and professional issues of AI-assisted development.",
         ], [
             "Commonly covered: coding assistants and agents.", "Commonly covered: prompt design for software tasks.",
             "Commonly covered: licensing and intellectual property of generated code.",
             "Commonly covered: security of AI-generated code and LLM-based applications.",
         ]),
         "<h2>Resources &amp; Tools</h2>\n" + plain([
             "A code editor with an AI assistant, version control (Git) and a testing framework.", COPILOT + ".", OWASP + ".",
         ]),
         "<h2>Career Pathways</h2>\n" + plain([
             "Software development and engineering (O*NET " + ONET_SW + "), where AI-assisted work is becoming ordinary practice.",
         ]),
         "<h2>Where to Learn More</h2>\n" + plain([
             "UWF's catalogue entry: " + UWF_SEARCH.format(n='6828') + ".",
             "The undergraduate course with the same title: " + c('CAI4827') + ". A general software engineering course: "
             + c('CEN4020', 'Software Engineering') + ".",
             COPILOT + ".", OWASP + ".",
         ]),
         "<h2>Special Information</h2>\n" + PAIR + "\n<h3>Offering Notes</h3>\n" + table([
             ['University of West Florida (from Aug. 2026)', 'Artificial Intelligence Enabled Software Development', '3',
              'not published'],
         ]) + "\n<p>UWF does not publish contact hours; " + CONV45 + """</p>
<h3>A new course in a fast-moving field</h3>
<p>AI coding tools change within months; expect the tools named in the syllabus to differ from those in older tutorials.</p>
<h3>Graduate credit and transfer</h3>
<p>Graduate programmes accept transfer credit by petition and usually limit how much; keep the syllabus.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>AI tools are the course's subject. The professional responsibility is the developer's: generated code can look right and still
be wrong, insecure or copied from code under a licence, so it is reviewed and tested like anyone else's. Know what your employer
allows to be sent to an outside AI service. Follow your instructor's policy on AI-assisted work.</p>"""]
    pre = "UWF: CAI 6005 (Artificial Intelligence Fundamentals) or CAI 5931 (Emerging Trends in Artificial Intelligence). Offered only at the University of West Florida, from August 2026."
    save('CAI6828', 'Artificial Intelligence Enabled Software Development', H, 3, 45, pre)


def g4827():
    H = ["""<h2>Course Description</h2>
""" + box("""Only the <em>University of West Florida</em> offers CAI4827 in Florida's public colleges and universities (from
August 2026), and it publishes a short description. This guide sets out what the record shows and what a course of this kind
commonly covers. Check UWF's syllabus before relying on it.""") + """
<p><strong>CAI4827 Artificial Intelligence Enabled Software Development</strong> is a 3-credit upper-division course in UWF's
Department of Cybersecurity and Information Technology. UWF's description: <em>"This course offers students an immersive journey
into the world of artificial intelligence and its applications in software development. This course is designed to equip students
with the fundamental concepts and practical skills necessary to develop intelligent software solutions that respond to real-world
challenges. Students will explore the principles of AI, while gaining hands-on experience with popular AI programming tools."</em></p>
<p>Its prerequisite is one of UWF's introductory AI courses: CAI 4002 Artificial Intelligence Fundamentals or CAI 4930 Emerging
Trends in Artificial Intelligence (an introduction open to any major). The description reads two ways, building software that
contains AI and using AI tools to write software; a course of this title usually does both, so ask which carries more weight.</p>""",
         outcomes([
             "Explain the principles of AI that underlie intelligent software.",
             "Develop software solutions that use AI to address real-world problems.",
             "Use popular AI programming tools.",
         ], [
             "Commonly covered: add AI features (for example a language-model API or a trained model) to an application.",
             "Commonly covered: use AI coding assistants and review and test what they produce.",
             "Commonly covered: discuss the ethical and security issues of AI in software.",
         ]),
         topics([
             "Principles of AI.", "AI applications in software development.", "Developing intelligent software solutions.",
             "Popular AI programming tools.",
         ], [
             "Commonly covered: calling AI services and models from code.", "Commonly covered: AI coding assistants.",
             "Commonly covered: testing and security of AI-enabled software.",
         ]),
         "<h2>Resources &amp; Tools</h2>\n" + plain([
             "Python or another language the department uses, version control (Git) and an AI coding assistant.", COPILOT + ".",
             HF + ".",
         ]),
         "<h2>Career Pathways</h2>\n" + plain([
             "Software development (O*NET " + ONET_SW + "), including roles that build AI features into applications.",
         ]),
         "<h2>Where to Learn More</h2>\n" + plain([
             "UWF's catalogue entry: " + UWF_SEARCH.format(n='4827') + ".",
             "The graduate course with the same title: " + c('CAI6828') + ". The prerequisites: " + c('CAI4002') + " and "
             + c('CAI4930') + ". A general software engineering course: " + c('CEN4020', 'Software Engineering') + ".",
             COPILOT + ".", OWASP + ".",
         ]),
         "<h2>Special Information</h2>\n" + PAIR + "\n<h3>Offering Notes</h3>\n" + table([
             ['University of West Florida (from Aug. 2026)', 'Artificial Intelligence Enabled Software Development', '3',
              'not published'],
         ]) + "\n<p>UWF does not publish contact hours; " + CONV45 + """</p>
<h3>A new course</h3>
<p>The course begins in August 2026, so no syllabus from a previous term exists. No other Florida public institution carries the
number; another institution will evaluate it as a computing elective, so keep the syllabus.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>AI tools are part of the course's own content. Generated code still has to be read, tested and understood by the person who
submits it; code that works without the student knowing why will fail them in the next course and on the job. Follow your
instructor's policy on AI-assisted work.</p>"""]
    pre = "UWF: CAI 4930 (Emerging Trends in Artificial Intelligence) or CAI 4002 (Artificial Intelligence Fundamentals). Offered only at the University of West Florida, from August 2026."
    save('CAI4827', 'Artificial Intelligence Enabled Software Development', H, 3, 45, pre)


# =========================================================== CAI4223
def g4223():
    H = ["""<h2>Course Description</h2>
""" + box("""Only <em>Florida Atlantic University</em> offers CAI4223 in Florida's public colleges and universities (since January
2026). It publishes a full description, which this guide follows; what else a course of this kind commonly covers is marked as
such. Check FAU's syllabus before relying on it.""") + """
<p><strong>CAI4223 Introduction to Large Language Models</strong> is a 3-credit senior course at Florida Atlantic University. FAU's
description: <em>"This course introduces the fundamental concepts underlying Large Language Models (LLMs). It starts with an
introduction to the various problems in NLP, and discusses how to approach the problem of language modeling using deep learning. It
describes the architectural intricacies of Transformers and the pre-training objectives of the different Transformer-based models. It
also discusses the recent advances in LLM research, including LLM alignment, prompting, parameter-efficient adaptation,
hallucination, bias and ethical considerations. This course prepares a student to comprehend, critique and approach various
research problems on LLMs."</em></p>
<p>Prerequisites: COP 3530C or COP 3410C (data structures) and CAP 4770 (Introduction to Data Mining and Machine Learning). It is a
technical course on how language models work, aimed at reading and critiquing research, not a course on using chatbots.</p>""",
         outcomes([
             "Describe the main problems in natural language processing.",
             "Explain how deep learning approaches the problem of language modelling.",
             "Describe the Transformer architecture and the pre-training objectives of Transformer-based models.",
             "Explain LLM alignment, prompting and parameter-efficient adaptation.",
             "Analyse hallucination, bias and ethical considerations in LLMs.",
             "Read, critique and approach research problems on LLMs.",
         ], [
             "Commonly covered: fine-tune a pretrained model with a parameter-efficient method such as LoRA.",
             "Commonly covered: evaluate a model on a benchmark and report its failure cases.",
             "Commonly covered: present and critique a recent research paper.",
         ]),
         topics([
             "Problems in NLP.", "Language modelling with deep learning.", "The Transformer architecture.",
             "Pre-training objectives (masked and causal language modelling).", "Alignment.", "Prompting.",
             "Parameter-efficient adaptation.", "Hallucination.", "Bias and ethics.",
         ], [
             "Commonly covered: tokenisation and embeddings.", "Commonly covered: retrieval-augmented generation.",
             "Commonly covered: evaluation of language models.",
         ]),
         "<h2>Resources &amp; Tools</h2>\n" + plain(["Python and PyTorch, with the Hugging Face libraries.", HF + ".", CS224N + ".",
                                                     D2L + "."]),
         "<h2>Career Pathways</h2>\n" + plain([
             "Machine-learning engineering and applied research on language models (O*NET " + ONET_RS + "; " + ONET_DS + ").",
             "Software development of LLM-based applications (" + ONET_SW + ").",
         ]),
         "<h2>Where to Learn More</h2>\n" + plain([
             "FAU's course catalogue at catalog.fau.edu (search for CAI 4223); the description above is FAU's own record.",
             "Natural language processing, often taken first: " + c('CAI4304', 'Natural Language Processing') + ". Graduate "
             "courses on the same subject: " + c('CAI5335', 'Introduction to Large Language Models') + " (USF, UWF) and "
             + c('CAI6007', 'Large Language Models') + " (UF). USF has an undergraduate CAI4332 Intro to Large Language Models "
             "approved to begin in August 2027.",
             HF + ".", CS224N + ".",
         ]),
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Florida Atlantic University (from Jan. 2026)', 'Introduction to Large Language Models', '3', '3 a week (lecture)'],
         ]) + """
<p>FAU records 3 lecture hours a week; the guide's 45 hours is that over a 15-week term. A private university also carries the
number; this guide covers the public offering only.</p>
<h3>Mathematics</h3>
<p>Expect linear algebra and probability: attention, embeddings and training objectives are written in matrices and probability
distributions.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>The course studies the tools students use every day, which gives a practical lesson: hallucination and bias are not occasional
bugs but consequences of how these models are trained, so a fluent answer is not evidence of a correct one. Follow your instructor's
policy on AI-assisted work.</p>"""]
    pre = ("FAU: COP 3530C or COP 3410C (data structures) and CAP 4770 (Introduction to Data Mining and Machine Learning). Offered "
           "only at Florida Atlantic University.")
    save('CAI4223', 'Introduction to Large Language Models', H, 3, 45, pre)


# =========================================================== CAI4606
def g4606():
    H = ["""<h2>Course Description</h2>
""" + box("""Only the <em>University of West Florida</em> offers CAI4606 in Florida's public colleges and universities. It
publishes a full description, which this guide follows; what else a course of this kind commonly covers is marked as such. Check
UWF's syllabus before relying on it.""") + """
<p><strong>CAI4606 Generative AI</strong> is a 3-credit senior course in UWF's Department of Computer Science; UWF's catalogue
titles it <em>Generative AI Architectures and Algorithms</em>. UWF's description: <em>"This course introduces the fundamental
concepts, architectures, and applications of Generative Artificial Intelligence (Generative AI) — algorithms that learn from data to
create new text, images, audio, etc. Students will study foundational models such as variational autoencoders (VAEs), generative
adversarial networks (GANs), and transformer-based large language models (LLMs). The course emphasizes both mathematical principles
and hands-on implementation, with attention to ethical considerations such as bias, misinformation, intellectual property, and
responsible AI use. A project will enable students to develop a generative AI system that addresses a real-world problem."</em></p>
<p>Prerequisites: CAI 4203 (Deep Learning) and STA 4321 (Introduction to Mathematical Statistics I). It is offered concurrently
with the graduate """ + c('CAI5607', 'Generative AI') + """: the two meet together and graduate students do additional work.</p>""",
         outcomes([
             "Explain the concepts behind generative AI and its applications to text, images and audio.",
             "Describe and implement variational autoencoders, generative adversarial networks and transformer-based language models.",
             "Apply the mathematical principles (probability and statistics) behind generative models.",
             "Analyse ethical issues: bias, misinformation, intellectual property and responsible use.",
             "Develop a generative AI system that addresses a real-world problem.",
         ], [
             "Commonly covered: diffusion models for image generation.",
             "Commonly covered: evaluate generated output and compare models.",
         ]),
         topics([
             "Foundations of generative AI.", "Variational autoencoders.", "Generative adversarial networks.",
             "Transformer-based large language models.", "Mathematical principles of generative models.",
             "Ethics: bias, misinformation, intellectual property, responsible use.", "A generative AI project.",
         ], ["Commonly covered: diffusion models.", "Commonly covered: fine-tuning pretrained generative models."]),
         "<h2>Resources &amp; Tools</h2>\n" + plain(["Python and PyTorch.", D2L + ".", HFDIFF + ".", HF + "."]),
         "<h2>Career Pathways</h2>\n" + plain([
             "Machine-learning engineering and research (O*NET " + ONET_RS + "; " + ONET_DS + ").",
             "Software development of generative-AI applications (" + ONET_SW + ").",
         ]),
         "<h2>Where to Learn More</h2>\n" + plain([
             "UWF's catalogue entry: " + UWF_SEARCH.format(n='4606') + ".",
             "The graduate section: " + c('CAI5607') + " (UWF, FIU). The prerequisite: " + c('CAI4203', 'Deep Learning') + ". "
             "A different UWF course for a wider audience: " + c('CAI4829', 'Applications of Generative AI') + " (Department of "
             "Cybersecurity and Information Technology; prerequisites statistics and introductory programming). Other "
             "universities' undergraduate generative AI courses: " + c('CAI4863') + " (FIU, for ECE students) and "
             + c('CAI4742', 'Security Engineering with Generative AI') + " (FAU).",
             D2L + ".", HFDIFF + ".",
         ]),
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['University of West Florida', 'Generative AI (catalogue: Generative AI Architectures and Algorithms)', '3',
              'not published'],
         ]) + "\n<p>UWF does not publish contact hours; " + CONV45 + """</p>
<h3>Two generative AI courses at UWF</h3>
<p>CAI4606 is the technical course, gated on deep learning and mathematical statistics. CAI4829 <em>Applications of Generative
AI</em> is an applications course with a lower entry bar. Check which one your degree requires.</p>
<h3>Dual listing</h3>
<p>Because CAI4606 meets with CAI5607, a student who later enters a UWF graduate programme should ask whether taking CAI4606 limits
taking CAI5607 for graduate credit.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>The course builds the kind of system that produces deepfakes, fluent misinformation and text drawn from copyrighted training
data, which is why its description names those issues. Knowing how a generator works is what lets a developer explain its
failures honestly. Follow your instructor's policy on AI-assisted work.</p>"""]
    pre = ("UWF: CAI 4203 (Deep Learning) and STA 4321 (Introduction to Mathematical Statistics I). Offered concurrently with "
           "CAI 5607. Offered only at the University of West Florida.")
    save('CAI4606', 'Generative AI', H, 3, 45, pre)


# =========================================================== CAI2200
def g2200():
    H = ["""<h2>Course Description</h2>
""" + box("""Only <em>Valencia College</em> offers CAI2200 in Florida's public colleges and universities (since January 2025). It
publishes a full description, which this guide follows; what else a course of this kind commonly covers is marked as such. Check
Valencia's syllabus before relying on it.""") + """
<p><strong>CAI2200 Introduction to Practical Deep Learning</strong> is a 3-credit lecture course (3 contact hours a week, no
laboratory) in Valencia College's artificial intelligence courses. Valencia's description: <em>"Deep learning has powered many
advances in machine learning by enabling computers to learn from large amounts of data. This course introduces deep learning
concepts in a way that allows students to quickly apply them to real-world problems. Students will explore various types of neural
networks and how they are used to solve tasks involving text and images. Through a mix of instruction and hands-on exercises,
students will learn how to build deep learning models and apply them to practical problems in areas such as language understanding
and image recognition."</em></p>
<p>Prerequisite: minimum grades of C in CAI 2000 (Introduction to Artificial Intelligence) and COP 1000 (programming). It sits
beside Valencia's """ + c('CAI2100', 'Introduction to Practical Machine Learning') + """ and """ + c('CAI2300', 'Introduction to Practical Natural Language Processing') + """,
which carry the same prerequisites. The word <em>practical</em> signals the approach: build working models first, with the theory
introduced as it is needed.</p>""",
         outcomes([
             "Explain how deep learning lets computers learn from large amounts of data.",
             "Describe the main types of neural networks and the tasks each suits.",
             "Build deep learning models for text and image tasks.",
             "Apply deep learning to practical problems such as language understanding and image recognition.",
         ], [
             "Commonly covered: use transfer learning with a pretrained model.",
             "Commonly covered: train, validate and test a model and recognise overfitting.",
             "Commonly covered: deploy a model in a simple application.",
         ]),
         topics([
             "Deep learning and why it works with large data.", "Types of neural networks.",
             "Convolutional networks for images.", "Neural networks for text.", "Building and training models.",
             "Practical applications: language understanding and image recognition.",
         ], [
             "Commonly covered: transfer learning.", "Commonly covered: data ethics and bias.",
             "Commonly covered: frameworks such as PyTorch, Keras or fastai.",
         ]),
         "<h2>Resources &amp; Tools</h2>\n" + plain(["Python with Jupyter notebooks and a deep-learning framework; a free cloud GPU "
                                                     "notebook service is commonly used.", FASTAI + ".", D2L + "."]),
         "<h2>Career Pathways</h2>\n" + plain([
             "A step toward AI and data roles (O*NET " + ONET_DS + "; " + ONET_SW + "); most such roles expect a bachelor's "
             "degree, so the course is usually part of a route that continues.",
         ]),
         "<h2>Where to Learn More</h2>\n" + plain([
             "Valencia's course list: <a href=\"https://catalog.valenciacollege.edu/coursedescriptions/coursesoffered/cai/\">CAI: "
             "Computing: Artificial Intelligence</a>.",
             "The universities' deep learning course: " + c('CAI4203', 'Deep Learning') + " (FGCU, FIU, Florida Poly, USF, UWF). "
             "Valencia's prerequisite AI course: " + c('CAI2000', 'Introduction to Artificial Intelligence') + ".",
             FASTAI + ".", D2L + ".",
         ]),
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Valencia College (from Jan. 2025)', 'Introduction to Practical Deep Learning', '3', '3 a week; 0 lab'],
         ]) + """
<p>Valencia publishes 3 contact hours a week; the guide's 45 is that over a 15-week term.</p>
<h3>The programming prerequisite</h3>
<p>Valencia's catalogue writes the prerequisite as COP 1000. The state course record shows Valencia's active programming course as
<strong>COP1000C</strong> <em>Introduction to Programming Concepts</em>; the older COP1000 rows are discontinued. Ask an adviser
which course satisfies it.</p>
<h3>Transfer</h3>
<p>No other Florida public institution carries CAI2200. The universities teach deep learning at upper division (CAI4203), and a
2000-level course cannot supply upper-division credit, so expect it to transfer as an elective. Keep the syllabus.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>Coding assistants are good at writing training loops and data-loading code, and that is exactly where silent mistakes hide: data
that leaks from the test set into training, labels shuffled out of step with the images, a metric computed on the wrong split.
Check the code that decides what the model sees. Follow your instructor's policy on AI-assisted work.</p>"""]
    pre = ("Valencia: minimum grades of C in CAI 2000 (Introduction to Artificial Intelligence) and COP 1000 (programming; the state "
           "record lists Valencia's course as COP1000C). Offered only at Valencia College.")
    save('CAI2200', 'Introduction to Practical Deep Learning', H, 3, 45, pre)


# =========================================================== CAI4304
def g4304():
    H = ["""<h2>Course Description</h2>
<p><strong>CAI4304 Natural Language Processing</strong> is a 3-credit upper-division course on how computers analyse and generate
human language. <strong>Three Florida public universities carry it, all at 3 credits and all recently</strong>: Florida Atlantic
University (from January 2026, titled <em>Introduction to Natural Language Processing</em>), Florida International University (from
August 2026) and Florida Polytechnic University (from August 2026). Florida Poly's description could not be read.</p>
<ul>
<li><strong>Florida Atlantic University</strong>: <em>"Introduces students to the domain of natural language processing. It includes
relevant background material in Linguistics, Mathematics, Probabilities, and Computer Science. Some of the topics covered in the
class are Text Similarity, Part of Speech Tagging, Parsing, Semantics, Question Answering, Sentiment Analysis, Text Summarization,
and Large Language Models."</em> Prerequisite: COP 3530C or COP 3410C (data structures).</li>
<li><strong>Florida International University</strong>: <em>"The concepts and principles of computer processing of natural language,
including linguistic phenomena, formal methods, and applications."</em> Prerequisite: COP 3530 or COP 3538 (data structures).</li>
</ul>
<p>Both gate the course on data structures, so it is a computer science course, taken in the junior or senior year. Several other
universities teach the same subject as """ + c('CAP4641', 'Natural Language Processing') + """ (UCF, UF, USF).</p>""",
         outcomes([
             "Describe the linguistic phenomena that make natural language hard for computers.",
             "Apply the mathematical, probabilistic and computational methods of natural language processing.",
             "Implement core NLP tasks such as part-of-speech tagging, parsing and text similarity.",
             "Build applications such as question answering, sentiment analysis and text summarisation.",
             "Explain how large language models relate to earlier NLP methods.",
         ], [
             "FAU: include large language models as a course topic.",
             "Commonly covered: represent text with word embeddings and use pretrained transformer models.",
             "Commonly covered: evaluate NLP systems with standard metrics and data sets.",
         ]),
         topics([
             "Background in linguistics, mathematics and probability.", "Text processing and text similarity.",
             "Part-of-speech tagging.", "Parsing.", "Semantics.", "Applications: question answering, sentiment analysis, "
             "summarisation.",
         ], [
             "Large language models (named by FAU).", "Formal methods (named by FIU).",
             "Commonly covered: language models (n-gram and neural), embeddings and transformers.",
         ]),
         "<h2>Resources &amp; Tools</h2>\n" + plain(["Python with NLP libraries (NLTK, spaCy, Hugging Face Transformers).",
                                                     CS224N + ".", HF + "."]),
         "<h2>Career Pathways</h2>\n" + plain([
             "Machine-learning and NLP engineering, data science and research (O*NET " + ONET_DS + "; " + ONET_RS + ").",
             "Software development of language-based applications (" + ONET_SW + ").",
         ]),
         "<h2>Where to Learn More</h2>\n" + plain([
             "The same subject under other numbers: " + c('CAP4641') + " (UCF, UF, USF), " + c('CAI4313', 'Applied Natural '
             'Language Processing') + " (FGCU), " + c('CAI3303C') + " (Miami Dade), and the colleges' lower-division "
             + c('CAI2300') + " and " + c('CAI2300C') + ".",
             "Courses that follow: " + c('CAI4223', 'Introduction to Large Language Models') + " (FAU); graduate "
             + c('CAP5640') + " (FIU), " + c('CAP6640') + " (FAU, UCF), " + c('CAI5307') + " (USF) and " + c('CAI6307')
             + " (UF, FGCU).",
             CS224N + ".", HF + ".",
         ]),
         "<h2>Special Information</h2>\n<h3>Offering Notes</h3>\n" + table([
             ['Florida Atlantic University (from Jan. 2026)', 'Introduction to Natural Language Processing', '3',
              '3 a week (lecture)'],
             ['Florida International University (from Aug. 2026)', 'Natural Language Processing', '3', 'not published (lecture)'],
             ['Florida Polytechnic University (from Aug. 2026)', 'Natural Language Processing', '3', 'not published'],
         ]) + """
<p>All three carry it at 3 credits. FAU records 3 lecture hours a week; the guide's 45 hours is that over a 15-week term, the
Florida convention for a 3-credit lecture course. A private university also carries the number; this guide covers the public
offerings only.</p>
<h3>Two numbers for one subject</h3>
<p>Natural language processing is taught at upper division under both CAI4304 and CAP4641, and SCNS equivalency does not cross
numbers. A student moving between universities should send the syllabus and ask for the course to be evaluated as the receiving
university's NLP course.</p>""",
         """<h2>AI Integration (Optional)</h2>
<p>Language models are both a topic of the course and a tool students will be tempted to use for it. They are good at explaining
an algorithm and poor at the details that matter in NLP code, such as tokenisation that differs from the model's own or an
evaluation run on training data. Follow your instructor's policy on AI-assisted work.</p>"""]
    pre = ("FAU: COP 3530C or COP 3410C. FIU: COP 3530 or COP 3538. Both are data structures courses. Florida Poly's prerequisite "
           "was not readable.")
    save('CAI4304', 'Natural Language Processing', H, 3, 45, pre)


if __name__ == '__main__':
    for f in (g6602, g6828, g4223, g4606, g2200, g4304, g4827):
        f()
