# -*- coding: utf-8 -*-
"""Batch 284: write drafts for CAI5005, CAI5133, CAI5720 (graduate AI). python scratchpad/b284_build.py (from Tools/)"""
import json

LG = '<ul class="list-group list-group-flush">'


def lg(items):
    return LG + ''.join('<li class="list-group-item">%s</li>' % i for i in items) + '</ul>'


def ul(items):
    return '<ul>' + ''.join('<li>%s</li>' % i for i in items) + '</ul>'


def write(cid, title, html, credits, hours, prereq, offerings, summary, derivation):
    d = {
        'title': title, 'html_content': html, 'credits': credits, 'contact_hours': hours,
        'prerequisites': prereq, 'version': '1.0',
        'offering_notes': {'summary': summary, 'hours_source': 'derived', 'derived_contact_hours': hours,
                           'derivation': derivation, 'offerings': offerings},
    }
    with open('drafts/%s_guide.json' % cid, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    print(cid, len(html), len(prereq or ''))


CONV = 'Florida convention: 45 contact hours for a 3-credit lecture course. Neither carrier publishes a contact-hour figure.'

# ---------------------------------------------------------------- CAI5005
h = []
h.append('<h2>Course Description</h2>')
h.append('<div class="alert alert-warning"><strong>One number, two different courses.</strong> CAI5005 is carried by two '
         'Florida public universities, and they teach different things under it. At the <em>University of South Florida</em> '
         'it is <strong>Introduction to Artificial Intelligence</strong>, a computer-science course on the techniques AI is built '
         'from (search, knowledge representation, constraints, language understanding). At the <em>University of North '
         'Florida</em> it is <strong>AI for All</strong>, an AI-literacy course for graduate students from any field that '
         'deliberately avoids programming and mathematical theory. This guide covers both, each labelled. Check which one your '
         'institution teaches before relying on it.</div>')
h.append('<p><strong>CAI5005</strong> is a 3-credit graduate course (statewide title <em>Introduction to Artificial '
         'Intelligence (G)</em>) in the Computing: Artificial Intelligence prefix that Florida created for its new AI degrees. '
         'USF has carried it since August 2024 in the Bellini College of Artificial Intelligence, Cybersecurity and Computing; '
         'UNF added it in August 2025.</p>')
h.append('<h3>At USF: Introduction to Artificial Intelligence</h3>')
h.append('<p>USF describes the course as: <em>"Basic concepts, tools, and techniques used to produce and study intelligent '
         'behavior. Organizing knowledge, exploiting constraints, searching spaces, understanding natural languages, and problem '
         'solving strategies."</em> USF lists no prerequisites. The description is the classic graduate survey of AI as a field '
         'of computer science, the subject that <a href="/courses/CAP5625">CAP5625</a> and <a href="/courses/CAP5605">CAP5605</a> '
         'cover elsewhere in Florida. Expect algorithms and some programming.</p>')
h.append('<h3>At UNF: AI for All</h3>')
h.append('<p>UNF\'s AI page describes its graduate <em>AI for All</em> as <em>"designed for students from diverse backgrounds to '
         'leverage Artificial Intelligence (AI) in their respective fields. The course provides a comprehensive overview of AI '
         'concepts, technologies, and applications without delving into complex programming or mathematical theories."</em> '
         'Students work through case studies, discussions and hands-on projects with user-friendly AI tools to build AI '
         'literacy. ⚠ UNF\'s web page still lists this course as <strong>IDC 5001</strong>; the statewide record carries UNF\'s '
         '<em>AI for All</em> as CAI5005 from August 2025. Use whichever number UNF\'s current schedule shows. UNF\'s '
         'undergraduate counterpart is IDC2002 <em>AI for All</em>.</p>')
h.append('<p>The two are <strong>not substitutes</strong> for each other: the USF course is technical preparation for further AI '
         'study, the UNF course is literacy for professionals who will use AI rather than build it.</p>')
h.append('<h2>Learning Outcomes</h2><h3>Required Outcomes</h3>')
h.append(lg([
    'USF: explain how search, constraint satisfaction and knowledge representation are used to produce intelligent behaviour.',
    'USF: apply problem-solving strategies (uninformed and heuristic search) to a defined problem.',
    'USF: describe the basic approaches to understanding natural language.',
    'UNF: explain what AI is and is not, and describe the main AI technologies and their applications.',
    'UNF: use user-friendly AI tools on tasks from the student\'s own field.',
    'UNF: evaluate the real-world implications of AI in a profession, including ethical ones.',
]))
h.append('<h3>Optional Outcomes</h3>')
h.append(lg([
    'USF, commonly covered: implement a search or reasoning algorithm in code.',
    'USF, commonly covered: describe planning, reasoning under uncertainty and an introduction to machine learning.',
    'UNF, commonly covered: plan how an AI solution could be brought into a workplace process, with its risks.',
]))
h.append('<h2>Major Topics</h2><h3>Required Topics</h3>')
h.append(lg([
    'USF: intelligent agents and problem solving; state-space search; organising knowledge; exploiting constraints; natural language understanding.',
    'UNF: AI concepts and vocabulary; AI technologies and applications across industries; hands-on AI tools; AI literacy and its implications.',
]))
h.append('<h3>Optional Topics</h3>')
h.append(lg([
    'USF, commonly covered: game playing and adversarial search; logic and inference; probabilistic reasoning; an introduction to learning.',
    'UNF, commonly covered: generative AI tools; privacy, fairness and plagiarism; AI and the future of work.',
]))
h.append('<h2>Resources &amp; Tools</h2>')
h.append(ul([
    'USF version: a graduate AI survey text is usual, commonly Russell and Norvig, <em>Artificial Intelligence: A Modern Approach</em>; Python for assignments.',
    'UNF version: publicly available AI assistants and tools; no programming environment is needed.',
]))
h.append('<h2>Career Pathways</h2>')
h.append('<p>The USF version is a foundation course for graduate study in AI and computer science, leading towards roles such as '
         'AI or machine-learning engineer and data scientist (SOC 15-2051). The UNF version is aimed at professionals in other '
         'fields (business, health, education, public service) who need to use AI tools well; it is not itself preparation for '
         'a technical AI role.</p>')
h.append('<h2>Where to Learn More</h2>')
h.append(ul([
    'USF\'s course inventory entry: <a href="https://cloud.usf.edu/academic-programs/details/prefix/CAI/code/5005">CAI 5005 at USF</a>.',
    'UNF\'s list of AI courses, with the <em>AI for All</em> description: <a href="https://www.unf.edu/ai/courses.html">unf.edu/ai/courses</a>.',
    'Related Florida courses: <a href="/courses/CAP5625">CAP5625 Computational Foundations of Artificial Intelligence</a>, '
    '<a href="/courses/CAP5605">CAP5605 Introduction to Artificial Intelligence</a>, <a href="/courses/CAP4630">CAP4630 '
    'Introduction to Artificial Intelligence</a> (undergraduate), and <a href="/courses/CAI1000">CAI1000</a> and '
    '<a href="/courses/CAI2004">CAI2004</a> for AI literacy at the lower-division level.',
    'Free: <a href="https://www.elementsofai.com/">Elements of AI</a> (University of Helsinki and MinnaLearn), a non-technical '
    'introduction close to the UNF version.',
]))
h.append('<h2>Special Information</h2>')
h.append('<h3>Offering Notes</h3>')
h.append('<table class="table table-sm"><thead><tr><th>Institution</th><th>Title</th><th>Credits</th></tr></thead><tbody>'
         '<tr><td>University of South Florida</td><td>Introduction to Artificial Intelligence</td><td>3</td></tr>'
         '<tr><td>University of North Florida</td><td>AI for All</td><td>3</td></tr></tbody></table>')
h.append('<p>Both carry it at 3 credits. Neither publishes contact hours; the guide\'s 45 is the Florida convention for a 3-credit '
         'lecture course. USF lists no prerequisite; UNF\'s course is open to graduate students from any background.</p>')
h.append('<h3>Transfer</h3>')
h.append('<p>Graduate credit transfers by petition to the receiving programme, not by SCNS number alone. Because the two courses '
         'share a number but not a subject, send the syllabus with any transfer request: an evaluator matching on CAI5005 alone '
         'cannot tell the technical course from the literacy course.</p>')
h.append('<h2>AI Integration (Optional)</h2>')
h.append('<p>In the UNF version, using AI tools is the subject. In the USF version, AI assistants can explain search algorithms '
         'and write code for them, which makes it easy to hand in working code without understanding why it works; the '
         'examinable skill is tracing and analysing the algorithm by hand. In both, check generated claims against the course '
         'reading: assistants state confident, wrong answers about how their own technology works.</p>')
write('CAI5005', 'Introduction to Artificial Intelligence / AI for All (Graduate)', ''.join(h), 3, 45,
      'USF (Introduction to Artificial Intelligence): none listed. UNF (AI for All): none; open to graduate students from any '
      'background, no programming needed. Two different courses share this number; check which one your institution teaches.',
      [{'institution': 'USF', 'institution_name': 'University of South Florida', 'title': 'Introduction to Artificial Intelligence',
        'credits': 3, 'contact_hours': None, 'note': 'Technical AI survey; no prerequisites listed.'},
       {'institution': 'UNF', 'institution_name': 'University of North Florida', 'title': 'AI for All', 'credits': 3,
        'contact_hours': None, 'note': 'AI literacy for any field; UNF\'s web page lists it as IDC 5001.'}],
      'Two carriers, both at 3 credits, teaching different subjects. No contact hours published.', CONV)

# ---------------------------------------------------------------- CAI5133
h = []
h.append('<h2>Course Description</h2>')
h.append('<div class="alert alert-warning"><strong>Limited information.</strong> Only the <em>University of South Florida</em> '
         'offers CAI5133 in Florida\'s public colleges and universities, and it publishes a one-sentence description. This guide '
         'sets out what the record shows and what a course of this kind commonly covers. Check the institution\'s syllabus before '
         'relying on it.</div>')
h.append('<p><strong>CAI5133 Social Media Mining</strong> is a 3-credit graduate course in USF\'s Bellini College of Artificial '
         'Intelligence, Cybersecurity and Computing, on the CAI number since August 2024 (it replaced an earlier USF number for '
         'the same course). USF describes it as: <em>"This course introduces useful techniques to model, analyze, and understand '
         'large-scale social media, with focus on social network analysis, user modeling, bot detection, and dynamical processes '
         'over social and information networks."</em> USF lists no prerequisites, but a course of this kind assumes graduate '
         'standing in computing, with programming, probability and some machine learning.</p>')
h.append('<p>The four named focuses are the required core below. Everything else is labelled as what a social-media-mining course '
         'commonly covers, not USF\'s syllabus.</p>')
h.append('<h2>Learning Outcomes</h2><h3>Required Outcomes</h3>')
h.append(lg([
    'Model a social network as a graph and compute its structural measures (centrality, communities, ties).',
    'Build models of users from their behaviour and content on social media.',
    'Describe and apply methods for detecting automated (bot) accounts.',
    'Explain dynamical processes on social and information networks, such as diffusion of information and influence.',
]))
h.append('<h3>Optional Outcomes</h3>')
h.append(lg([
    'Commonly covered: collect social-media data through platform interfaces, within the platforms\' terms and ethical limits.',
    'Commonly covered: apply text mining and sentiment analysis to posts.',
    'Commonly covered: evaluate recommendation and link-prediction methods.',
    'Commonly covered: detect misinformation and coordinated behaviour.',
]))
h.append('<h2>Major Topics</h2><h3>Required Topics</h3>')
h.append(lg(['Social network analysis', 'User modelling', 'Bot detection', 'Information diffusion and other dynamical processes on networks']))
h.append('<h3>Optional Topics</h3>')
h.append(lg(['Commonly covered: graph essentials and network models (random, small-world, preferential attachment); community detection; '
             'influence and homophily; recommendation; sentiment and text mining; data collection and research ethics.']))
h.append('<h2>Resources &amp; Tools</h2>')
h.append(ul([
    'A standard text for the subject is Zafarani, Abbasi and Liu, <em>Social Media Mining: An Introduction</em> (Cambridge University Press, 2014); whether USF assigns it is not published.',
    'Python with network and data libraries (for example NetworkX and pandas) is the usual working environment.',
]))
h.append('<h2>Career Pathways</h2>')
h.append(ul(['Data scientist (SOC 15-2051), including trust-and-safety and platform-integrity teams that detect bots and coordinated campaigns.',
             'Research in computational social science, communication and cybersecurity (influence operations).']))
h.append('<h2>Where to Learn More</h2>')
h.append(ul([
    'USF\'s course inventory entry: <a href="https://cloud.usf.edu/academic-programs/details/prefix/CAI/code/5133">CAI 5133 at USF</a>.',
    'Related Florida courses: <a href="/courses/CAI5155">CAI5155 Network Analysis and Machine Learning with Graphs</a> and '
    '<a href="/courses/CAI5135">CAI5135 Data Mining</a> (both USF), and <a href="/courses/CAI5107">CAI5107 Machine Learning</a>.',
    'A similar course, not an equivalent for transfer: Stanford\'s <a href="https://web.stanford.edu/class/cs224w/">CS224W Machine '
    'Learning with Graphs</a>, which posts its lecture slides publicly.',
]))
h.append('<h2>Special Information</h2><h3>Offering Notes</h3>')
h.append('<p>One carrier: the University of South Florida, at 3 credits. No contact hours are published; the guide\'s 45 is the '
         'Florida convention for a 3-credit lecture course. USF lists no prerequisites.</p>')
h.append('<h3>Working with social-media data</h3>')
h.append('<p>Projects in a course like this use real people\'s posts. Expect to follow the platform\'s terms for data access and, '
         'for research beyond class exercises, the university\'s Institutional Review Board rules on human-subjects data.</p>')
h.append('<h2>AI Integration (Optional)</h2>')
h.append('<p>The subject now includes AI on both sides: language models write much of the automated content a bot detector has to '
         'catch, which has made older detection features (repetitive text, odd grammar) less reliable. Coding assistants help with '
         'graph and data-processing code, but the analysis choices, and their ethics, remain the student\'s.</p>')
write('CAI5133', 'Social Media Mining (Graduate)', ''.join(h), 3, 45,
      'None listed by USF (the only carrier). Expect graduate standing in computing with programming, probability and some machine learning.',
      [{'institution': 'USF', 'institution_name': 'University of South Florida', 'title': 'Social Media Mining', 'credits': 3,
        'contact_hours': None, 'note': 'No prerequisites listed.'}],
      'One carrier, USF, at 3 credits. No contact hours published.', CONV.replace('Neither carrier publishes', 'USF does not publish'))

# ---------------------------------------------------------------- CAI5720
h = []
h.append('<h2>Course Description</h2>')
h.append('<div class="alert alert-warning"><strong>Limited information.</strong> Only the <em>University of Florida</em> offers '
         'CAI5720 in Florida\'s public colleges and universities. Its catalogue entry could not be read for this guide; the '
         'description below is from UF\'s proposal for the degree the course belongs to. This guide sets out what the record shows '
         'and what a course of this kind commonly covers. Check the institution\'s syllabus before relying on it.</div>')
h.append('<p><strong>CAI5720 Fundamentals of Artificial Intelligence in Medicine I</strong> is a 3-credit graduate course in UF\'s '
         'College of Medicine, the first required core course of the <strong>M.S. in Artificial Intelligence in Biomedical and '
         'Health Sciences</strong> (AIBHS), run by the Intelligent Clinical Care Center (IC3) in Gainesville and at UF Jacksonville. '
         'UF\'s programme proposal describes it as: <em>"This course introduces the fundamental concepts of Artificial Intelligence '
         'and Machine Learning (AI/ML) with a focus on applications in the medical field. It covers foundational AI/ML concepts, '
         'diverse medical data sources, and the complete lifecycle of AI/ML in healthcare, complemented by insights into model '
         'evaluation and ethical considerations. The course offers a mix of lectures, hands-on labs, and project work, emphasizing '
         'practical application in real-world scenarios."</em></p>')
h.append('<p>It is taken in the first fall term alongside <a href="/courses/CAI5731">CAI5731 Biostatistics for AI</a> and '
         '<a href="/courses/CAI5724">CAI5724 AI in Health Design Studio I</a>, and it leads into '
         '<a href="/courses/CAI5721">CAI5721 Fundamentals of Artificial Intelligence in Medicine II</a> (deep learning on images, '
         'clinical notes and health records). The programme admits students from medicine and the biomedical sciences as well as '
         'computing; UF says Python or R proficiency is "highly desirable" but not mandatory.</p>')
h.append('<h2>Learning Outcomes</h2><h3>Required Outcomes</h3>')
h.append(lg([
    'Explain the foundational concepts of artificial intelligence and machine learning.',
    'Describe the main sources of medical data and their characteristics.',
    'Describe the lifecycle of an AI/ML model in health care, from data to deployment and monitoring.',
    'Evaluate a model\'s performance with appropriate measures.',
    'Identify the ethical considerations in medical AI.',
    'Apply AI/ML methods to a medical problem in hands-on labs and a project.',
]))
h.append('<h3>Optional Outcomes</h3>')
h.append(lg([
    'Commonly covered: train and compare classical models (regression, decision trees and ensembles such as gradient boosting) on clinical data.',
    'Commonly covered: interpret predicted probabilities and calibration for clinical decisions.',
    'Commonly covered: recognise data leakage, bias and distribution shift in health-care datasets.',
]))
h.append('<h2>Major Topics</h2><h3>Required Topics</h3>')
h.append(lg(['AI/ML fundamentals', 'Medical data sources (electronic health records, imaging, signals, genomics)',
             'The AI/ML lifecycle in health care', 'Model evaluation', 'Ethical considerations']))
h.append('<h3>Optional Topics</h3>')
h.append(lg(['Commonly covered: supervised learning methods and ensembles; validation design; fairness across patient groups; '
             'privacy (HIPAA) and data governance; how the FDA regulates AI-enabled medical devices.']))
h.append('<h2>Resources &amp; Tools</h2>')
h.append(ul(['Python with scikit-learn and pandas is the usual environment for a course of this kind; UF\'s tools are not published.',
             'De-identified clinical datasets for labs and projects.']))
h.append('<h2>Career Pathways</h2>')
h.append('<p>UF lists the programme\'s graduates as prepared for roles such as clinical data scientist, biomedical AI researcher, '
         'health informatics analyst and AI product manager in health technology. Physicians and medical students take the M.S. '
         'alongside their clinical training.</p>')
h.append('<h2>Where to Learn More</h2>')
h.append(ul([
    'UF Jacksonville\'s programme page: <a href="https://jax.ufl.edu/programs/ai-health-science">M.S. in AI in Biomedical and Health Sciences</a>.',
    'UF\'s programme proposal, with every course description: <a href="https://fora.aa.ufl.edu/docs/78/2024-2025/19698%20MED%20-%20Artificial%20Intelligence%20in%20Biomedical%20and%20Health%20Sciences%20major%20for%20MS%20-%208-22-24%20update.pdf">UF AIBHS M.S. proposal (PDF)</a>.',
    'Related Florida courses: <a href="/courses/CAI5721">CAI5721</a> (the second half), <a href="/courses/CAI5107">CAI5107 Machine Learning</a> (USF) and <a href="/courses/CAI5026">CAI5026</a> (AI ethics; UF\'s version is <em>AI Ethics and Alignment in Health</em>).',
    'Free: Google\'s <a href="https://developers.google.com/machine-learning/crash-course">Machine Learning Crash Course</a>; '
    'the FDA\'s list of <a href="https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-enabled-medical-devices">AI-enabled medical devices</a>.',
]))
h.append('<h2>Special Information</h2><h3>Offering Notes</h3>')
h.append('<p>One carrier: the University of Florida, at 3 credits, statewide record effective August 2024. No contact hours are '
         'published; the guide\'s 45 is the Florida convention for a 3-credit course, and the course\'s labs may add time. No '
         'course prerequisite is published; admission to the programme requires a bachelor\'s degree and a 3.0 GPA.</p>')
h.append('<h3>Transfer</h3>')
h.append('<p>The AIBHS programme accepts transfer credit only case by case, by petition in the first term, for graduate work graded '
         'B or better.</p>')
h.append('<h2>AI Integration (Optional)</h2>')
h.append('<p>AI is the subject. The point worth carrying out of the course: a model that scores well on a retrospective dataset can '
         'still fail patients, through leakage, bias against groups under-represented in the data, or a hospital whose data differ '
         'from the training site. Coding assistants speed up the modelling code but will not catch those problems for you.</p>')
write('CAI5720', 'Fundamentals of Artificial Intelligence in Medicine I', ''.join(h), 3, 45,
      'Admission to UF\'s M.S. in AI in Biomedical and Health Sciences (bachelor\'s degree, 3.0 GPA). Python or R proficiency '
      'highly desirable, not required. No course prerequisite published.',
      [{'institution': 'UF', 'institution_name': 'University of Florida',
        'title': 'Fundamentals of Artificial Intelligence in Medicine I', 'credits': 3, 'contact_hours': None,
        'note': 'First core course of the AIBHS M.S.; followed by CAI5721.'}],
      'One carrier, UF, at 3 credits. No contact hours published.', CONV.replace('Neither carrier publishes', 'UF does not publish'))
