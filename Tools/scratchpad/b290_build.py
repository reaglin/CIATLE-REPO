# -*- coding: utf-8 -*-
"""Batch 290: write the three requested CAI guides to drafts/.  python Tools/scratchpad/b290/run.py scratchpad/b290_build.py"""
import json

L = '<li class="list-group-item">'


def ul(items):
    return '<ul class="list-group list-group-flush">\n' + '\n'.join(L + i + '</li>' for i in items) + '\n</ul>'


def plain(items):
    return '<ul>\n' + '\n'.join('<li>' + i + '</li>' for i in items) + '\n</ul>'


def write(cid, title, credits, hours, prereq, html):
    d = {'title': title, 'html_content': html.strip(), 'credits': credits, 'contact_hours': hours,
         'prerequisites': prereq, 'version': '1.0'}
    json.dump(d, open('drafts/%s_guide.json' % cid, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(cid, len(d['html_content']), 'chars html,', len(prereq or ''), 'chars prereq')


ONET = 'https://www.onetonline.org/link/summary/'
SKL = '<a href="https://scikit-learn.org/stable/user_guide.html">scikit-learn User Guide</a>: free documentation of the standard Python machine-learning library, from linear models and trees to clustering and neural network models.'
GMLCC = '<a href="https://developers.google.com/machine-learning/crash-course">Google Machine Learning Crash Course</a>: free lessons on regression, classification, data preparation, neural networks and production ML systems.'
MIT = '<a href="https://ocw.mit.edu/courses/6-036-introduction-to-machine-learning-fall-2020/">MIT OpenCourseWare 6.036 Introduction to Machine Learning</a> (Fall 2020): an undergraduate course with public materials (a similar course, not an equivalent for transfer).'

# ---------------------------------------------------------------- CAI4823 (UCF)
ucf_desc = ('Building data-driven decision support and AI systems with Python. Basic methodologies will be presented for analyzing '
            'and modeling real-world IE problems.')
html = f'''
<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>the University of Central Florida</em> offers CAI4823 in
Florida's public colleges and universities, and it publishes a two-sentence description. This guide sets out what the record shows and
what a course of this kind commonly covers; anything beyond UCF's own words is marked as such. Check UCF's syllabus before relying on
it.</div>
<p><strong>CAI4823 Artificial Intelligence for Industrial Engineers</strong> is a 3-credit senior course in UCF's Department of
Industrial Engineering and Management Systems (College of Engineering and Computer Science). UCF's description: <em>"{ucf_desc}"</em></p>
<p>It is an industrial engineering course that uses AI, not a computer science course: the problems are the ones industrial engineers
work on, such as production, quality, logistics, scheduling and service systems, and the tool is Python. UCF lists it as offered in the
fall term. Its graduate follow-on is <a href="/courses/ESI6630">ESI6630 Advanced Artificial Intelligence for Industrial Engineers</a>
(spring), which UCF describes as covering deep neural, graph neural and convolutional networks, transformers and generative modelling
for industrial engineering problems; so CAI4823 is the basic-methods half of the pair.</p>
<h2>Learning Outcomes</h2>
<h3>Required Outcomes</h3>
{ul([
    'Build data-driven decision-support models in Python.',
    'Apply basic AI and machine-learning methods to analyse real-world industrial engineering problems.',
    'Model an industrial engineering problem from data: prepare the data, fit a model and evaluate it.',
    'Interpret a model\'s results as a decision an engineer or manager could act on.',
])}
<h3>Optional Outcomes</h3>
{ul([
    'Commonly covered: choose between regression, classification and clustering for a given operations question.',
    'Commonly covered: validate a model with held-out data and explain over-fitting.',
    'Commonly covered: combine a predictive model with optimisation or simulation to recommend a decision.',
    'Commonly covered: discuss the limits, bias and accountability of AI-supported decisions in a workplace.',
])}
<h2>Major Topics</h2>
<h3>Required Topics</h3>
{ul([
    'Python for data analysis.',
    'Data-driven decision support.',
    'Basic AI and machine-learning methodologies.',
    'Analysing and modelling industrial engineering problems with data.',
])}
<h3>Optional Topics</h3>
{ul([
    'Commonly covered: data cleaning and exploratory analysis (for example with pandas).',
    'Commonly covered: linear and logistic regression, decision trees and ensembles.',
    'Commonly covered: clustering and dimensionality reduction.',
    'Commonly covered: demand forecasting, quality and defect prediction, and predictive maintenance as worked applications.',
    'Commonly covered: an introduction to neural networks (developed in depth in ESI6630).',
])}
<h2>Resources &amp; Tools</h2>
{plain([
    'Python with the usual data stack (for example pandas, NumPy, scikit-learn, Matplotlib), in Jupyter notebooks or an IDE.',
    SKL,
    GMLCC,
    '<a href="https://www.iise.org/">Institute of Industrial and Systems Engineers (IISE)</a>: the professional society for industrial engineering, with its own AI ethics and use policy.',
])}
<h2>Career Pathways</h2>
{plain([
    f'Industrial engineering in manufacturing, logistics, health-care operations and service systems (O*NET <a href="{ONET}17-2112.00">17-2112.00 Industrial Engineers</a>).',
    f'Analytics and data-science roles in operations (<a href="{ONET}15-2051.00">15-2051.00 Data Scientists</a>).',
    'Central Florida employers that hire industrial engineers include aerospace and defence manufacturers, theme parks and hospital systems; the course\'s Python and modelling skills apply across them.',
])}
<h2>Where to Learn More</h2>
{plain([
    '<a href="https://iems.ucf.edu/">UCF Department of Industrial Engineering and Management Systems</a>, which teaches the course. Its catalogue entry is in UCF\'s online catalogue (search for CAI 4823).',
    'The graduate follow-on at UCF: <a href="/courses/ESI6630">ESI6630 Advanced Artificial Intelligence for Industrial Engineers</a>. A related graduate course at the University of Florida: <a href="/courses/ESI6688">ESI6688 Machine Learning for Prognostics and Health Management in Manufacturing</a>.',
    MIT,
    SKL,
])}
<h2>Special Information</h2>
<h3>Offering Notes</h3>
<table class="table table-sm">
<thead><tr><th>Institution</th><th>Its title</th><th>Credits</th><th>Contact hours</th></tr></thead>
<tbody>
<tr><td>University of Central Florida (from Nov. 2024)</td><td>Artificial Intelligence for Industrial Engineers</td><td>3</td><td>3 a week (recorded as lab/studio hours)</td></tr>
</tbody></table>
<p>UCF's catalogue records the course's 3 weekly hours as laboratory/studio/field-work hours rather than lecture, which suggests
hands-on computing sessions; the guide's 45 hours is 3 hours a week over a 15-week term. It is offered in the fall, and it is not
repeatable for credit.</p>
<h3>Prerequisites</h3>
<p>UCF requires a grade of C or better in all of: Calculus I (MAC2311C) and II (MAC2312), Probability and Statistics for Engineers
(STA3032) and Introduction to Programming with C (COP3223C); calculus-based Physics I (PHY2048C, or PHY2048 with PHY2048L); and one
chemistry course (CHS1440C or CHM2045C). ⚠ The programming prerequisite is in C, but the course is taught in Python: a student who has
only written C should expect to pick up Python's syntax and data libraries in the first weeks.</p>
<h3>Transfer</h3>
<p>No other Florida public institution carries this number, so a student arriving from elsewhere will not have an equivalent on their
transcript; the statistics, programming and calculus prerequisites are the parts that transfer.</p>
<h2>AI Integration (Optional)</h2>
<p>The subject of the course is building AI tools, and AI coding assistants can write much of the Python. What they cannot supply is
the industrial engineering judgement: whether the data describe the process, whether the model was validated on data it did not see,
and whether a recommendation is safe to act on. The engineer signs off on the decision, not the model. Follow your instructor's policy
on AI-assisted work.</p>
'''
write('CAI4823', 'Artificial Intelligence for Industrial Engineers', 3, 45,
      'UCF: grade of C or better in MAC2311C, MAC2312, STA3032 and COP3223C; PHY2048C (or PHY2048 with PHY2048L); and CHS1440C '
      'or CHM2045C. Taught in Python although the programming prerequisite is in C. Offered in the fall, only at the University of '
      'Central Florida.', html)

# ---------------------------------------------------------------- CAI4775 (FIU)
fiu_desc = ('Provides a comprehensive introduction to solving complex biomedical data challenges using algorithmic and '
            'machine-learning techniques. It blends the fundamental principles of biomedical data generation (Mass Spec, EEG, MRI, '
            'PET, EHR) and advanced computational methods to gain useful health insights.')
html = f'''
<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>Florida International University</em> offers CAI4775 in
Florida's public colleges and universities (from August 2026, so it is new), and it publishes a two-sentence description. This guide
sets out what the record shows and what a course of this kind commonly covers; anything beyond FIU's own words is marked as such.
Check FIU's syllabus before relying on it.</div>
<p><strong>CAI4775 Advanced Computational Methods in Health and Biomedical Data</strong> is a 3-credit senior course at FIU. FIU's
description: <em>"{fiu_desc}"</em></p>
<p>Prerequisite: COP3530 (Data Structures) or CAP3764 (Advanced Data Science). It is therefore a computing course for students who
already program and know data structures, applied to health data, rather than a health-sciences course about AI. The five data types
FIU names are mass spectrometry (proteins and metabolites), EEG (brain electrical signals), MRI and PET (medical images) and EHR
(electronic health records); each has its own way of being generated and its own pitfalls.</p>
<h2>Learning Outcomes</h2>
<h3>Required Outcomes</h3>
{ul([
    'Explain how the main kinds of biomedical data are generated: mass spectrometry, EEG, MRI, PET and electronic health records.',
    'Apply algorithmic and machine-learning techniques to complex biomedical data.',
    'Derive useful health insights from biomedical data and judge how far the data support them.',
])}
<h3>Optional Outcomes</h3>
{ul([
    'Commonly covered: preprocess signals and images (filtering, normalisation, artefact removal) before modelling.',
    'Commonly covered: build and validate classification models on clinical or imaging data, reporting sensitivity and specificity.',
    'Commonly covered: handle missing, imbalanced and high-dimensional data, as health data usually are.',
    'Commonly covered: describe the privacy rules for health data (HIPAA, de-identification) and the ethics of clinical prediction.',
])}
<h2>Major Topics</h2>
<h3>Required Topics</h3>
{ul([
    'Principles of biomedical data generation: mass spectrometry, EEG, MRI, PET and EHR.',
    'Algorithmic techniques for biomedical data.',
    'Machine-learning techniques for biomedical data.',
    'From data to health insight.',
])}
<h3>Optional Topics</h3>
{ul([
    'Commonly covered: signal processing for time series such as EEG.',
    'Commonly covered: image analysis for MRI and PET, including convolutional neural networks.',
    'Commonly covered: feature selection and dimensionality reduction for omics data.',
    'Commonly covered: working with structured and free-text EHR data.',
    'Commonly covered: evaluation, bias and generalisation across hospitals and populations.',
])}
<h2>Resources &amp; Tools</h2>
{plain([
    'Python (or R) with scientific and machine-learning libraries.',
    '<a href="https://physionet.org/">PhysioNet</a>: a free research resource of physiologic signals and clinical databases; some, such as MIMIC-IV (de-identified hospital records), require credentialed access and training before use.',
    SKL,
    GMLCC,
])}
<h2>Career Pathways</h2>
{plain([
    f'Bioinformatics and biomedical data science (O*NET <a href="{ONET}19-1029.01">19-1029.01 Bioinformatics Scientists</a>, whose tasks include supervised and unsupervised machine learning).',
    f'Data science in health systems, insurers and life-science companies (<a href="{ONET}15-2051.00">15-2051.00 Data Scientists</a>).',
    'A foundation for graduate study in biomedical informatics, health data science or medicine.',
])}
<h2>Where to Learn More</h2>
{plain([
    'FIU\'s course catalogue at catalog.fiu.edu (search for CAI 4775); the description above is FIU\'s own record.',
    'Related courses in Florida: <a href="/courses/HIM4710">HIM4710 Artificial Intelligence in Healthcare</a> (UCF, undergraduate); <a href="/courses/CAP6545">CAP6545 Machine Learning Methods for Biomedical Data</a> (UCF, graduate); <a href="/courses/CAI5720">CAI5720 Fundamentals of Artificial Intelligence in Medicine I</a> (UF, graduate). FIU also has a graduate HIM6705 Machine Learning for Healthcare Applications.',
    '<a href="https://physionet.org/">PhysioNet</a>, for practice data.',
    MIT,
])}
<h2>Special Information</h2>
<h3>Offering Notes</h3>
<table class="table table-sm">
<thead><tr><th>Institution</th><th>Its title</th><th>Credits</th><th>Contact hours</th></tr></thead>
<tbody>
<tr><td>Florida International University (from Aug. 2026)</td><td>Advanced Computational Methods in Health and Biomedical Data</td><td>3</td><td>not published</td></tr>
</tbody></table>
<p>FIU lists the course as a lecture and does not publish contact hours; the guide's 45 hours is derived by the usual convention for a
3-credit lecture course (3 hours a week over a 15-week term).</p>
<h3>Working with health data</h3>
<p>Real patient data are protected. Expect to work with de-identified or public datasets, and expect that some datasets require
completing a data-use agreement or human-subjects training before access is granted; start that early if a project depends on it.</p>
<h2>AI Integration (Optional)</h2>
<p>This is a machine-learning course, so the question is not whether AI is used but how it is checked. In health data the usual failure
is a model that looks accurate and has learned the wrong thing: the hospital, the scanner, or a field that leaks the answer. Generated
code can make that mistake as readily as hand-written code. Never paste identifiable patient data into a public AI tool. Follow your
instructor's policy on AI-assisted work.</p>
'''
write('CAI4775', 'Advanced Computational Methods in Health and Biomedical Data', 3, 45,
      'FIU: COP3530 (Data Structures) or CAP3764 (Advanced Data Science). Offered only at Florida International University, from '
      'August 2026.', html)

# ---------------------------------------------------------------- CAI2003C (Polk State)
psc_desc = ('This course develops workforce-readiness skills and builds a foundation for success in Artificial Intelligence (AI) '
            'concepts for cybersecurity-related careers and degree programs. This introductory course in AI and Machine Learning (ML) '
            'is infused with a cybersecurity perspective that presents the popular and successful AI approaches and models that can '
            'be used to detect potential attacks and protect corporate systems. The curriculum canvases the roles of ML and neural '
            'networks (NNs), provides an in-depth study of cybersecurity, and demonstrates processes to infuse AI capabilities when '
            'building smart defensive mechanisms. Through course activities, the student applies strategies across a variety of '
            'applications, including spam filter, network intrusion detection, botnet detection, and secure-authentication tools.')
html = f'''
<h2>Course Description</h2>
<div class="alert alert-warning"><strong>Limited information.</strong> Only <em>Polk State College</em> offers CAI2003C in Florida's
public colleges and universities. It publishes a full description, which this guide follows; what else a course of this kind commonly
covers is marked as such. Check Polk State's syllabus before relying on it.</div>
<p><strong>CAI2003C Artificial Intelligence for Cybersecurity</strong> is a 3-credit lower-division course at Polk State College, with
3 hours of lecture and 1 hour of laboratory a week. Polk State's description: <em>"{psc_desc}"</em></p>
<p>Prerequisites: CTS1120C (Cybersecurity Fundamentals) and CTS2321C (Linux+), so it is taken by students already in Polk State's
networking and security courses. Polk State marks it <em>AA Elective: No</em>: it is a workforce (A.S.-side) course and does not count
as an elective in the Associate in Arts.</p>
<h2>Learning Outcomes</h2>
<h3>Required Outcomes</h3>
{ul([
    'Explain the roles of machine learning and neural networks in cybersecurity.',
    'Describe popular AI approaches and models used to detect potential attacks and protect corporate systems.',
    'Apply AI capabilities in building defensive mechanisms.',
    'Apply AI strategies to spam filtering, network intrusion detection, botnet detection and secure-authentication tools.',
])}
<h3>Optional Outcomes</h3>
{ul([
    'Commonly covered: prepare network-traffic or log data as features for a model.',
    'Commonly covered: evaluate a detector by its false positives and false negatives, not accuracy alone.',
    'Commonly covered: describe how attackers evade or poison machine-learning defences.',
])}
<h2>Major Topics</h2>
<h3>Required Topics</h3>
{ul([
    'Foundations of AI and machine learning.',
    'Neural networks.',
    'Cybersecurity concepts and threats to corporate systems.',
    'AI-based attack detection and smart defensive mechanisms.',
    'Applications: spam filters, network intrusion detection, botnet detection, secure authentication.',
])}
<h3>Optional Topics</h3>
{ul([
    'Commonly covered: supervised and unsupervised learning (classification and anomaly detection).',
    'Commonly covered: public intrusion-detection datasets for practice.',
    'Commonly covered: adversarial machine learning.',
    'Commonly covered: frameworks such as the NIST Cybersecurity Framework for placing a defence in an organisation.',
])}
<h2>Resources &amp; Tools</h2>
{plain([
    'Python and machine-learning libraries in the weekly lab, on Linux, which is why Linux+ is a prerequisite.',
    '<a href="https://www.unb.ca/cic/datasets/ids-2017.html">CIC-IDS2017</a> (Canadian Institute for Cybersecurity): a free intrusion-detection evaluation dataset of benign and attack traffic, widely used for practice.',
    '<a href="https://www.nist.gov/cyberframework">NIST Cybersecurity Framework (CSF 2.0)</a>: the federal framework for managing cybersecurity risk.',
    SKL,
])}
<h2>Career Pathways</h2>
{plain([
    f'Security operations and analysis (O*NET <a href="{ONET}15-1212.00">15-1212.00 Information Security Analysts</a>).',
    'Network and security support roles, the A.S.-level destinations of Polk State\'s network systems programmes.',
    '<a href="https://niccs.cisa.gov/workforce-development/nice-framework">NICE Workforce Framework for Cybersecurity</a> (CISA): describes cybersecurity work roles and the knowledge and skills each needs.',
])}
<h2>Where to Learn More</h2>
{plain([
    '<a href="https://catalog.polk.edu/preview_course_nopop.php?catoid=52&amp;coid=84943">Polk State\'s catalogue entry for CAI 2003C</a> (the source of the description above) and its <a href="https://www.polk.edu/network-systems-engineering-technology/">Network Systems Engineering Technology</a> programmes, which include a network security certificate and A.S. specialisations.',
    'The upper-division course on the same subject: <a href="/courses/CAI4802">CAI4802 Artificial Intelligence for Cybersecurity</a> (FAU, UWF), with UWF\'s graduate <a href="/courses/CAI6804">CAI6804</a> and FAU\'s <a href="/courses/CAI4742">CAI4742 Security Engineering with Generative AI</a>. The prerequisites named above: <a href="/courses/CTS1120C">CTS1120C</a> and <a href="/courses/CTS2321C">CTS2321C</a>.',
    GMLCC,
    '<a href="https://www.unb.ca/cic/datasets/ids-2017.html">CIC-IDS2017 dataset</a>, for practice outside class.',
])}
<h2>Special Information</h2>
<h3>Offering Notes</h3>
<table class="table table-sm">
<thead><tr><th>Institution</th><th>Its title</th><th>Credits</th><th>Contact hours</th></tr></thead>
<tbody>
<tr><td>Polk State College (state record from Aug. 2025)</td><td>Artificial Intelligence for Cybersecurity</td><td>3</td><td>3 lecture + 1 lab a week</td></tr>
</tbody></table>
<p>Polk State publishes 3 lecture hours and 1 lab hour a week; the guide's 60 hours is those 4 hours over a 15-week term. The
<code>C</code> marks the lecture and laboratory taken together as one course.</p>
<h3>Transfer</h3>
<p>No other public institution carries CAI2003C. At university level the subject is taught as the 4000-level CAI4802; a 2000-level
course cannot supply upper-division hours, so a transferring student should expect to take CAI4802 if their degree requires it and
should ask the receiving department how CAI2003C will count.</p>
<h2>AI Integration (Optional)</h2>
<p>The course is about using AI on defence, and the same tools are used on attack: AI writes convincing phishing and helps automate
reconnaissance, and a machine-learning detector can itself be evaded or poisoned. A detector that never alarms on the test set may
simply have learned the dataset. Use AI tools only on systems and data you are authorised to test, and follow your instructor's
policy on AI-assisted work.</p>
'''
write('CAI2003C', 'Artificial Intelligence for Cybersecurity', 3, 60,
      'Polk State: CTS 1120C (Cybersecurity Fundamentals) and CTS 2321C (Linux+). 3 lecture + 1 lab hours a week. Not an AA '
      'elective. Offered only at Polk State College.', html)
