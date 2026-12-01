# -*- coding: utf-8 -*-
"""Batch 264: CTS2433, CTS2445 (SQL programming) and COP3703, CGS1540 (database courses).

    python scratchpad/b264_db.py      (run from Tools/)

Sources (read 2026-12-01):
  Flat file: CTS2433 MDC(4) PESC PSC SCFMS SPC TSC (3); CTS2445 FGC HC MDC(4) SCFMS SFC SSCF (3); COP3703 EFSC FAMU SJRSC SSCF
    UNF (3); CGS1540 FIU HC(1) IRSC SJRSC USF (3). Statewide titles: CTS X433 MS Database Design and Implementation; CTS X445 SQL
    Programming; COP X703 Database Concepts (statewide description in sw_COP.csv); CGS X540 Database Management.
  MDC competencies mdc.edu/asa/documents/competencies/pdf/CTS2433%20Microsoft%20SQL%20Implementation.pdf (Fall 2025);
    MDC programme sheet mdc.edu/academics/programs/ps/25060.pdf (A.S. Database Technology - Oracle Database Developer).
  SCF Banner banner.scf.edu ... CTS 2433, CTS 2445 (term 202610). Pensacola State smartcatalogiq 2025-2026 CTS 2433;
    pensacolastate.edu/academic-programs/cyber-ct/. Seminole State seminolestate.edu/catalog/courses/cts2445, cop3703,
    /catalog/programs/cmppa-as. Hillsborough 2026-27 catalogue PDF (www.hcfl.edu/doc/2026-2027-hc-catalog): p.226 CGS 1540,
    p.237 CTS 2445, programme pages p.78, 135, 147, 165, 170. Florida Gateway Board agenda 8 Oct 2026 (item VII.B) and A.S. CPA
    degree path. Santa Fe programme pages 6635 and 3504.
  UNF course cache scratchpad/unf_courses_2026-2027.json (COP3703). St. Johns River 2026-27 catalogue PDF (p.268-270 B.A.S. IST,
    p.356 CGS 1540, p.382 COP 3703) and 2024-25 catalogue. EFSC project-management page. FAMU faculty profile (COP 3703 section).
  USF cloud.usf.edu .../CGS/code/1540. IRSC irsc.smartcatalogiq.com/current/catalog/courses/cgs-computer-science/1000/cgs-1540.
  FIU (cache) CGS1540.
  Outside: Microsoft Learn T-SQL reference and training path; Oracle PL/SQL Language Reference 26; PostgreSQL tutorial;
    Portland CC CIS 276 (CCOG); opentextbc.ca/dbdesign01; CMU 15-445; UW CSE course catalogue.
"""
import sys

sys.path.insert(0, 'scratchpad')
from b263_common import li, ul, table, a, c, write, off  # noqa: E402

MDC33 = 'https://www.mdc.edu/asa/documents/competencies/pdf/CTS2433%20Microsoft%20SQL%20Implementation.pdf'
MDC_PS = 'https://www.mdc.edu/academics/programs/ps/25060.pdf'
SCF33 = ('https://banner.scf.edu/ssbprod/bwckctlg.p_disp_course_detail?cat_term_in=202610&amp;subj_code_in=CTS&amp;'
         'crse_numb_in=2433')
SCF45 = ('https://banner.scf.edu/ssbprod/bwckctlg.p_disp_course_detail?cat_term_in=202610&amp;subj_code_in=CTS&amp;'
         'crse_numb_in=2445')
PESC33 = ('https://pensacolastate.smartcatalogiq.com/en/2025-2026/catalog/courses/cts-computer-technology-and-skills/2000/'
          'cts-2433')
PESC_CY = 'https://pensacolastate.edu/academic-programs/cyber-ct/'
SSC45 = 'https://www.seminolestate.edu/catalog/courses/cts2445'
SSC_AS = 'https://www.seminolestate.edu/catalog/programs/cmppa-as'
SSC03 = 'https://www.seminolestate.edu/catalog/courses/cop3703'
HC_CAT = 'https://www.hcfl.edu/doc/2026-2027-hc-catalog'
HC_DBT = 'https://www.hcfl.edu/academics/subjects/information-technology/database-technology'
FGC_AG = 'https://fgc.edu/florida-gateway-college/documents/October%208%202026%20Board%20Agenda.pdf'
SFC_CCC = 'https://www.sfcollege.edu/academics/programs/6635.html'
SJR_IS = 'https://www.sjrstate.edu/information-systems'
USF40 = 'https://cloud.usf.edu/academic-programs/details/prefix/CGS/code/1540'
IRSC40 = 'https://irsc.smartcatalogiq.com/current/catalog/courses/cgs-computer-science/1000/cgs-1540'
MS_REF = 'https://learn.microsoft.com/en-us/sql/t-sql/language-reference'
MS_PATH = 'https://learn.microsoft.com/en-us/training/paths/get-started-querying-with-transact-sql/'
ORA = 'https://docs.oracle.com/en/database/oracle/oracle-database/26/lnpls/overview.html'
PG = 'https://www.postgresql.org/docs/current/tutorial.html'
PCC = 'https://www.pcc.edu/ccog/cis/276/'
DBD = 'https://opentextbc.ca/dbdesign01/'
CMU = 'https://15445.courses.cs.cmu.edu/'
UW = 'https://www.washington.edu/students/crscat/cse.html'

OFF_HEAD = ['Institution', 'Title there', 'Credits', 'Contact hours']

SQL_CAREERS = ul([
    'Database administrators and architects (SOC 15-1242, 15-1243), software and web developers (15-1252, 15-1254), '
    'data and business-intelligence analysts, and computer user support specialists who maintain reporting databases.',
    'Florida employers: hospital systems, banks and insurers, county and state agencies, school districts and the '
    'technology contractors that serve them all run SQL Server, Oracle or open-source databases.',
])

AI_SQL = (
    '<h2>AI Integration (Optional)</h2>'
    '<p>AI assistants now write SQL from a plain-English request, and database tools build them in (Microsoft Copilot in '
    'SQL Server Management Studio and Azure, Oracle&rsquo;s Select AI). They are useful for a first draft and for explaining '
    'an error message. They are also confidently wrong in ways this course teaches you to catch: a join that silently '
    'duplicates rows, a <code>NULL</code> comparison that drops records, a query that works on ten rows and scans a million. '
    'Read every query before you run it, test it against data whose answer you know, and never paste real personal or '
    'patient data into a public AI tool.</p>')

# ---------------------------------------------------------------- CTS2433
cts2433 = (
    '<h2>Course Description</h2>'
    '<p><strong>CTS2433</strong> is a lower-division SQL course in Florida College System A.S. and certificate programmes '
    'in database, programming and networking. The statewide title is <em>MS Database Design and Implementation</em>; the '
    'six public colleges that carry it give it six different titles, and their catalogues describe three different '
    'levels of course:</p>' + table(['Kind of course', 'Colleges'], [
        ['Advanced Microsoft SQL Server and Transact-SQL, after an administration course', 'Miami Dade (4 credits)'],
        ['Introduction to relational databases on SQL Server', 'State College of Florida'],
        ['General database development and SQL', 'Pensacola State; Polk State, St. Petersburg and Tallahassee State by '
         'title (their catalogues could not be read for this guide)'],
    ]) +
    '<h3>Miami Dade: Microsoft SQL Implementation</h3>'
    '<p>&ldquo;A comprehensive course in learning how to design and implement enterprise database solutions using SQL. '
    'Working through a system of modular lessons and hands-on labs to comprehend SQL Architecture.&rdquo; Prerequisite ' +
    c('CTS1437') + ' (Microsoft SQL Administration). Its competencies cover tables and views, Transact-SQL programming '
    '(stored procedures, functions, triggers, error handling, transactions and isolation levels), advanced queries '
    '(<code>MERGE</code>, common table expressions, ranking functions), XML data, and performance tools (' +
    a(MDC33, 'MDC competencies, Fall 2025') + ').</p>'
    '<h3>State College of Florida: SQL Implementation</h3>'
    '<p>&ldquo;This course presents the fundamentals of relational databases. It develops the skills needed to use SQL Server '
    'to create and manipulate a database and access and maintain data.&rdquo; Prerequisites CGS 1543, CET 1600 and CTS 2390 '
    'and CTS 2391 or CTS 2392 with a C, or permission (' + a(SCF33, 'SCF course detail') + ').</p>'
    '<h3>Pensacola State: Database Development and Management</h3>'
    '<p>&ldquo;Covers database development and management using current database systems with emphasis on SQL.&rdquo; '
    'Prerequisite CGS 1061C or CGS 1570 (' + a(PESC33, 'Pensacola State catalogue') + '). It is part of the Cybersecurity '
    'Analyst certificate (' + a(PESC_CY, 'Pensacola State') + ').</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Explain the relational model: tables, keys, relationships and constraints.',
        'Create and alter tables, views and indexes with SQL data-definition statements.',
        'Retrieve data with <code>SELECT</code>: filtering, sorting, joins, grouping and aggregate functions, and subqueries.',
        'Insert, update and delete data, and control transactions.',
        'Grant and revoke permissions on database objects.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Miami Dade: write stored procedures, user-defined functions and triggers in Transact-SQL, with error handling.',
        'Miami Dade: use common table expressions, window and ranking functions, and <code>MERGE</code>; read execution '
        'plans and tune queries.',
        'Design a database from requirements with an entity-relationship model and normalisation.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li([
        'Relational databases and the DBMS', 'Data definition: tables, data types, constraints, indexes, views',
        'Queries: joins, grouping, subqueries', 'Data modification and transactions', 'Security and permissions']) +
    '<h3>Optional Topics</h3>' + li(['Transact-SQL programming (Miami Dade)', 'Query performance and tuning',
                                     'Entity-relationship design and normalisation', 'XML and full-text search']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Microsoft SQL Server (Developer or Express edition, free) with SQL Server Management Studio or Azure Data Studio, '
        'at Miami Dade and State College of Florida.',
        a(MS_REF, 'Microsoft&rsquo;s Transact-SQL reference') + ' and the free ' + a(MS_PATH, 'Microsoft Learn path &ldquo;Query '
        'and modify data with Transact-SQL&rdquo;') + '.',
        'Other colleges may use MySQL or PostgreSQL; the core SQL is the same.',
    ]) +
    '<h2>Career Pathways</h2>' + SQL_CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'The colleges&rsquo; own pages: ' + a(MDC33, 'Miami Dade competencies') + '; ' + a(SCF33, 'State College of Florida') +
        '; ' + a(PESC33, 'Pensacola State') + '.',
        'Related numbers on this site: ' + c('CTS2445') + ' (SQL Programming), ' + c('CTS1437') + ' (Miami Dade&rsquo;s '
        'prerequisite), ' + c('CGS2541') + ', ' + c('COP2700') + ' and ' + c('CGS2545C') + ' (introductory database courses '
        'at other colleges).',
        'A similar course outside Florida (not an equivalent for transfer): ' + a(PCC, 'Portland Community College CIS 276 '
        'Advanced SQL') + '.',
        'Free materials: ' + a(MS_PATH, 'Microsoft Learn, Transact-SQL') + '; ' + a(PG, 'the PostgreSQL tutorial') +
        ' (tables, queries, joins, aggregates, views, transactions, window functions).',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' + table(OFF_HEAD, [
        ['Miami Dade College', 'Microsoft SQL Implementation', '4', 'not published'],
        ['Pensacola State College', 'Database Development and Management', '3', 'not published'],
        ['Polk State College', 'Programming in SQL', '3', 'not read'],
        ['State College of Florida, Manatee-Sarasota', 'SQL Implementation (state course file: SQL Programming)', '3',
         'not published'],
        ['St. Petersburg College', 'SQL Database Design &amp; Programming', '3', 'not read'],
        ['Tallahassee State College', 'SQL Database Design and Programming', '3', 'not read'],
    ]) +
    '<p>Five colleges carry it at 3 credits and Miami Dade at 4. No college publishes contact hours; the guide uses 45, the '
    'Florida convention for 3 credits (about 60 for Miami Dade&rsquo;s 4).</p>'
    '<h3>&#9888; Same number, different level</h3>'
    '<p>Miami Dade&rsquo;s CTS2433 comes after a SQL Server administration course and teaches advanced Transact-SQL; State '
    'College of Florida&rsquo;s is the introduction to SQL Server. Credit moves under the number, but the skills do not '
    'match: a student transferring in either direction should carry the syllabus and expect a review. These are A.S. '
    'and certificate courses; whether a university counts them toward a bachelor&rsquo;s degree is its own decision.</p>' +
    AI_SQL)

g2433 = {
    'title': 'SQL Programming (MS Database Design and Implementation)',
    'html_content': cts2433, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'Varies by college. Miami Dade: CTS 1437 (SQL Server administration). State College of Florida: CGS '
                     '1543, CET 1600 and CTS 2390 and CTS 2391 or CTS 2392 with a C, or permission. Pensacola State: CGS '
                     '1061C or CGS 1570. Check your college; the level differs from introductory to advanced.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Six public colleges: five at 3 credits, Miami Dade at 4. No published contact hours.',
        'hours_source': 'derived', 'derived_contact_hours': 45, 'derivation': 'Florida convention for 3 credits.',
        'offerings': [
            off('MDC', 'Miami Dade College', 'Microsoft SQL Implementation', 4, 'Advanced T-SQL; prerequisite CTS 1437.'),
            off('PESC', 'Pensacola State College', 'Database Development and Management', 3,
                'Prerequisite CGS 1061C or CGS 1570. Cybersecurity Analyst certificate.'),
            off('PSC', 'Polk State College', 'Programming in SQL', 3, 'Catalogue not readable.'),
            off('SCFMS', 'State College of Florida, Manatee-Sarasota', 'SQL Implementation', 3,
                'Introduction to SQL Server. State course file title SQL Programming.'),
            off('SPC', 'St. Petersburg College', 'SQL Database Design & Programming', 3, 'Catalogue not readable.'),
            off('TSC', 'Tallahassee State College', 'SQL Database Design and Programming', 3, 'Catalogue not readable.'),
        ]},
}

# ---------------------------------------------------------------- CTS2445
cts2445 = (
    '<h2>Course Description</h2>'
    '<p><strong>CTS2445 SQL Programming</strong> is a lower-division course in Florida College System database and '
    'programming programmes. The statewide title is <em>SQL Programming</em>, but the six public colleges that carry it '
    'build it on <strong>different database systems</strong>, and that decides what you learn:</p>' +
    table(['Database system', 'Colleges', 'What the course is'], [
        ['Oracle', 'Seminole State; Miami Dade (4 credits)', 'Oracle SQL, and at Miami Dade the PL/SQL procedural language'],
        ['Microsoft SQL Server', 'State College of Florida', 'advanced SQL Server: business intelligence, data warehousing, '
         'high availability'],
        ['The platform the student is studying', 'Hillsborough', 'advanced database coding: VBA for Access, Transact-SQL for '
         'SQL Server or PL/SQL for Oracle'],
        ['not stated', 'Florida Gateway; Santa Fe', 'SQL programming in an A.S. or certificate programme'],
    ]) +
    '<h3>Seminole State: SQL Programming</h3>'
    '<p>Covers &ldquo;the industry standard Structured Query Language (SQL)&rdquo; and the features specific to Oracle '
    'relational databases; students create and maintain database objects and store, retrieve and manipulate data, in '
    'lecture and hands-on labs. It &ldquo;prepares students for the Oracle Application Developer and Database Administrator '
    'exams.&rdquo; Prerequisite CGS 2545C or department permission; a required course in the A.S. in Software Development (' +
    a(SSC45, 'Seminole State CTS 2445') + ', ' + a(SSC_AS, 'programme') + ').</p>'
    '<h3>Miami Dade: Programming PL/SQL in Oracle</h3>'
    '<p>Four credits, in the A.S. in Database Technology (Oracle Database Developer), after ' + c('CTS2440') + ' Introduction '
    'to Oracle: SQL and PL/SQL and before ' + c('CTS2446') + ' Introduction to Oracle Database Applications (' +
    a(MDC_PS, 'MDC programme sheet') + '). Its own course description could not be read.</p>'
    '<h3>Hillsborough: Database Programming &ndash; Advanced</h3>'
    '<p>&ldquo;This course covers advanced coding concepts of a specific DBMS. For example, if the student is studying MS '
    'Access, this course covers coding using Visual Basic for Applications (VBA). If the student is studying MS SQL Server, '
    'this course introduces advanced concepts using Transact SQL (TSQL). If the student is studying Oracle DBMS, the student '
    'will code in PL/SQL. Students will be taught to code programs to perform error handling and create triggers. Students '
    'will program stored procedures and custom functions and learn to call those reusable programs.&rdquo; It may be repeated '
    'once to learn a second platform; permission of the instructor is required; prerequisite ' + c('CGS2541') + ' (' +
    a(HC_CAT, 'Hillsborough 2026&ndash;27 catalogue') + ', p.&nbsp;237).</p>'
    '<h3>State College of Florida: SQL Server Database Advanced Development</h3>'
    '<p>&ldquo;This course provides a comprehensive advanced approach to the Business Intelligence of SQL Server,&rdquo; '
    'including high-availability solutions, data-warehouse infrastructure and disaster recovery. Prerequisite ' +
    c('CTS2434') + ' with a C (' + a(SCF45, 'SCF course detail') + ').</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Write SQL to create and maintain database objects and to store, retrieve and manipulate data.',
        'Write queries that join, group and summarise data, using subqueries where needed.',
        'Write procedural database code on the college&rsquo;s platform: stored procedures, functions and triggers, with '
        'error handling.',
        'Control transactions and protect data integrity with constraints.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Oracle (Seminole State, Miami Dade): write PL/SQL blocks, cursors, packages and exception handlers; prepare for '
        'Oracle certification.',
        'SQL Server (State College of Florida): design data-warehouse and business-intelligence solutions, and plan for '
        'high availability and disaster recovery.',
        'Access (Hillsborough option): automate a database with VBA.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li(['SQL data definition and manipulation', 'Joins, grouping and subqueries',
                                     'Stored procedures and functions', 'Triggers', 'Error and exception handling',
                                     'Transactions']) +
    '<h3>Optional Topics</h3>' + li(['PL/SQL packages and cursors (Oracle)', 'Transact-SQL (SQL Server)',
                                     'Business intelligence and data warehousing', 'High availability and recovery',
                                     'VBA for Access']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Oracle Database (the free edition) with SQL Developer, or Microsoft SQL Server (Developer or Express) with SQL '
        'Server Management Studio, as the college specifies.',
        a(ORA, 'Oracle PL/SQL Language Reference') + '; ' + a(MS_REF, 'Microsoft Transact-SQL reference') + '.',
        'Seminole State and Miami Dade lab fees apply where listed.',
    ]) +
    '<h2>Career Pathways</h2>' + SQL_CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'The colleges&rsquo; own pages: ' + a(SSC45, 'Seminole State') + '; ' + a(MDC_PS, 'Miami Dade programme sheet') + '; ' +
        a(HC_DBT, 'Hillsborough A.S. Database Technology') + '; ' + a(SCF45, 'State College of Florida') + '; ' +
        a(SFC_CCC, 'Santa Fe Computer Programming Specialist certificate') + '.',
        'Related numbers on this site: ' + c('CTS2433') + ', ' + c('CTS2440') + ' (Introduction to Oracle SQL and PL/SQL), ' +
        c('CGS2541') + ' and ' + c('CGS2545C') + ' (the prerequisites at Hillsborough and Seminole State).',
        'A similar course outside Florida (not an equivalent for transfer): ' + a(PCC, 'Portland Community College CIS 276 '
        'Advanced SQL') + ' (4 credits, 30 lecture and 30 lab hours).',
        'Free materials: ' + a(ORA, 'Oracle PL/SQL Language Reference') + '; ' + a(MS_PATH, 'Microsoft Learn, Transact-SQL') +
        '; ' + a(PG, 'the PostgreSQL tutorial') + '.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' + table(OFF_HEAD, [
        ['Florida Gateway College', 'SQL Programming', '3', 'not published'],
        ['Hillsborough College', 'Database Programming &ndash; Advanced (state course file: Programming with PL/SQL)', '3',
         'not published'],
        ['Miami Dade College', 'Programming PL/SQL in Oracle', '4', 'not published'],
        ['State College of Florida, Manatee-Sarasota', 'SQL Server Database Advanced Development', '3', 'not published'],
        ['Santa Fe College', 'SQL/Oracle Programming (programme pages: SQL Programming)', '3', 'not published'],
        ['Seminole State College of Florida', 'SQL Programming', '3', 'not published'],
    ]) +
    '<p>Five colleges carry it at 3 credits and Miami Dade at 4. None publishes contact hours; the guide uses 45 for 3 '
    'credits.</p>'
    '<h3>&#9888; Check the platform before you register</h3>'
    '<p>An Oracle PL/SQL course and a SQL Server business-intelligence course share this number. Employers and '
    'certifications are platform-specific, so pick the section whose platform you need, and carry the syllabus if you '
    'transfer. At Hillsborough, ask which platform your section uses; you may repeat the course once for a second one.</p>'
    '<h3>Florida Gateway is dropping it</h3>'
    '<p>Florida Gateway&rsquo;s board approved removing CTS 2445 from the A.S. in Computer Programming and Analysis from '
    'spring 2027, &ldquo;because its content is already covered through CGS 2541&rdquo; (' + a(FGC_AG, 'board agenda, 8 '
    'October 2026') + ').</p>' + AI_SQL)

g2445 = {
    'title': 'SQL Programming',
    'html_content': cts2445, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'Varies by college. Seminole State: CGS 2545C or department permission (Oracle). Hillsborough: CGS 2541 '
                     'and instructor permission. State College of Florida: CTS 2434 with a C (SQL Server). Miami Dade: '
                     'follows CTS 2440. The database platform differs by college; check before registering.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Six public colleges: five at 3 credits, Miami Dade at 4. Oracle at Seminole State and Miami Dade, SQL '
                   'Server at SCF, the student\'s platform at Hillsborough. No published contact hours.',
        'hours_source': 'derived', 'derived_contact_hours': 45, 'derivation': 'Florida convention for 3 credits.',
        'offerings': [
            off('FGC', 'Florida Gateway College', 'SQL Programming', 3,
                'Being removed from the A.S. Computer Programming and Analysis from spring 2027.'),
            off('HC', 'Hillsborough College', 'Database Programming - Advanced', 3,
                'VBA, T-SQL or PL/SQL by platform; repeatable once; prerequisite CGS 2541.'),
            off('MDC', 'Miami Dade College', 'Programming PL/SQL in Oracle', 4, 'A.S. Oracle Database Developer.'),
            off('SCFMS', 'State College of Florida, Manatee-Sarasota', 'SQL Server Database Advanced Development', 3,
                'SQL Server business intelligence; prerequisite CTS 2434.'),
            off('SFC', 'Santa Fe College', 'SQL/Oracle Programming', 3, 'Computer Programming Specialist certificate.'),
            off('SSCF', 'Seminole State College of Florida', 'SQL Programming', 3,
                'Oracle; prerequisite CGS 2545C. A.S. Software Development.'),
        ]},
}

# ---------------------------------------------------------------- COP3703
cop3703 = (
    '<h2>Course Description</h2>'
    '<p><strong>COP3703</strong> is an upper-division database course. The statewide title is <em>Database Concepts</em> '
    'and the statewide description reads: &ldquo;The relational model using current software, logical and physical data '
    'structure and data concepts and modeling conceptual database design; implementation and physical design; relational '
    'database language fundamentals.&rdquo; Five public institutions carry it, all at 3 credits, and they use it in two '
    'kinds of degree:</p>' + ul([
        '<strong>Bachelor of Applied Science (B.A.S.) programmes at state colleges</strong>, under the title <em>Database '
        'Design and Architecture</em>: Eastern Florida State, St. Johns River State and Seminole State.',
        '<strong>University computing degrees</strong>, under the title <em>Introduction to Databases</em>: the University '
        'of North Florida and Florida A&amp;M.',
    ]) +
    '<h3>Seminole State and St. Johns River: Database Design and Architecture</h3>'
    '<p>Both print the same description: &ldquo;This course is an in-depth study of database management systems. The course '
    'focuses on the relational database which is the most common model used by businesses. Key topics include an overview '
    'of database systems, database design, the relational model, physical design, indexing, transaction management, '
    'concurrency management, recovery and tuning. In addition, some non-relational topics will be addressed such as data '
    'warehousing, decision support and data mining databases&rdquo; (' + a(SSC03, 'Seminole State COP 3703') + '). Seminole '
    'State&rsquo;s prerequisite is ' + c('CGS2545C') + ' Database Concepts. St. Johns River lists it at 3 credits and 3 '
    'contact hours a week, in the upper-division core of its B.A.S. in Information Systems Technology (' +
    a(SJR_IS, 'St. Johns River') + '). Eastern Florida&rsquo;s catalogue could not be read; it uses the same title in its B.A.S. '
    'in Computer Information Systems Technology.</p>'
    '<h3>UNF: Introduction to Databases</h3>'
    '<p>&ldquo;This course covers database modeling with emphasis on the relational data model. Principles of relational '
    'database design, normal forms, constraints, and SQL programming will be discussed extensively. Additionally, topics '
    'related to indexing, views, transactions, XML and No-SQL databases will also be discussed. The course will cover '
    'aspects of information security and assurance as they relate to data management.&rdquo; Prerequisite ' + c('COP3503') +
    '. At UNF it is a prerequisite for Software Engineering (CEN 4010), the Information Systems senior project (CIS 4327) '
    'and Advanced Database Systems (' + c('COP4721') + ').</p>'
    '<h3>FAMU: Introduction to Databases</h3>'
    '<p>FAMU teaches sections of COP 3703, but the catalogue entry available for this guide lists ' + c('COP3710') +
    ' Database Management Systems for its database requirement. Check the current FAMU catalogue for which number your '
    'programme requires.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Explain the components of a database system and the relational model.',
        'Model data with entity-relationship diagrams and convert the model to relational tables.',
        'Normalise a design to remove redundancy and update anomalies.',
        'Write SQL to define, query and modify a relational database.',
        'Explain physical design and indexing, and how they affect performance.',
        'Explain transactions, concurrency control and recovery.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'Describe data warehousing, decision support and data mining (Seminole State, St. Johns River).',
        'Use views, constraints and stored code; compare XML and NoSQL databases with relational ones (UNF).',
        'Apply database security and information-assurance principles (UNF).',
        'Tune a database and plan backup and recovery.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li(['Database systems overview', 'The relational model', 'Conceptual design and ER modelling',
                                     'Normalisation', 'SQL', 'Physical design and indexing',
                                     'Transactions, concurrency and recovery']) +
    '<h3>Optional Topics</h3>' + li(['Data warehousing and decision support', 'NoSQL and XML data', 'Database security',
                                     'Tuning']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'A relational DBMS chosen by the instructor (UNF: &ldquo;open source and/or commercial&rdquo;), such as MySQL, '
        'PostgreSQL, SQL Server or Oracle, and a modelling tool for ER diagrams.',
        'The free open textbook ' + a(DBD, '<em>Database Design &ndash; 2nd Edition</em>') + ' (Watt, BCcampus, CC BY 4.0).',
    ]) +
    '<h2>Career Pathways</h2>' + SQL_CAREERS +
    '<h2>Where to Learn More</h2>' + ul([
        'The institutions&rsquo; own pages: ' + a(SSC03, 'Seminole State COP 3703') + '; ' + a(SJR_IS, 'St. Johns River '
        'B.A.S. Information Systems Technology') + '.',
        'Related numbers on this site: ' + c('COP3710') + ' and ' + c('COP4710') + ' (other upper-division database numbers), '
        + c('CGS2545C') + ' and ' + c('COP2700') + ' (lower-division database courses that lead to it), ' + c('COP4721') + '.',
        'A similar course outside Florida (not an equivalent for transfer): University of Washington CSE 344 Introduction '
        'to Data Management, in the ' + a(UW, 'UW computer science course catalogue') + '.',
        'Free materials: ' + a(DBD, '<em>Database Design &ndash; 2nd Edition</em>') + '; ' + a(CMU, 'Carnegie Mellon 15-445/645 '
        'Introduction to Database Systems') + ' (course site); ' + a(PG, 'the PostgreSQL tutorial') + '.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' + table(OFF_HEAD, [
        ['Eastern Florida State College', 'Database Design and Architecture', '3', 'not read'],
        ['Florida A&amp;M University', 'Introduction to Databases', '3', 'not published'],
        ['St. Johns River State College', 'Database Design and Architecture', '3', '3 a week (45); fall'],
        ['Seminole State College of Florida', 'Database Design/Architecture', '3', 'not published'],
        ['University of North Florida', 'Introduction to Databases', '3', 'not published'],
    ]) +
    '<p>All five carry it at 3 credits. St. Johns River publishes 3 contact hours a week; the guide uses 45.</p>'
    '<h3>Prerequisites differ by programme</h3>'
    '<p>Seminole State requires a lower-division database course (' + c('CGS2545C') + '); UNF requires its Computer Science '
    'II (' + c('COP3503') + '); the statewide record lists none. In the B.A.S. programmes, admission to the bachelor&rsquo;s '
    'programme is normally required for upper-division courses.</p>'
    '<h3>Transfer</h3>'
    '<p>The two titles describe one subject, relational database design, so the number transfers as such. A B.A.S. '
    'graduate going on to a master&rsquo;s degree should expect a university to look at the depth of SQL and design work, '
    'so keep the syllabus and projects.</p>' + AI_SQL)

g3703 = {
    'title': 'Database Design and Architecture / Introduction to Databases',
    'html_content': cop3703, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'Varies. Seminole State: CGS 2545C. UNF: COP 3503. B.A.S. programmes (Seminole State, St. Johns '
                     'River, Eastern Florida) normally require admission to the bachelor\'s programme. The statewide '
                     'record lists none.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Five public institutions, all 3 credits. St. Johns River publishes 3 contact hours a week.',
        'hours_source': 'mixed', 'derived_contact_hours': 45,
        'derivation': 'St. Johns River: 3 contact hours a week; 3 x 15 weeks.',
        'offerings': [
            off('EFSC', 'Eastern Florida State College', 'Database Design and Architecture', 3,
                'B.A.S. Computer Information Systems Technology. Catalogue not readable.'),
            off('FAMU', 'Florida A&M University', 'Introduction to Databases', 3,
                'Sections taught; catalogue lists COP 3710 for its database requirement.'),
            off('SJRSC', 'St. Johns River State College', 'Database Design and Architecture', 3,
                'B.A.S. Information Systems Technology core. 3 contact hours; fall.', 45),
            off('SSCF', 'Seminole State College of Florida', 'Database Design/Architecture', 3, 'Prerequisite CGS 2545C.'),
            off('UNF', 'University of North Florida', 'Introduction to Databases', 3,
                'Prerequisite COP 3503. Leads to CEN 4010, CIS 4327, COP 4721.'),
        ]},
}

# ---------------------------------------------------------------- CGS1540
cgs1540 = (
    '<h2>Course Description</h2>'
    '<p><strong>CGS1540</strong> is a first course in databases for students outside computer science. The statewide '
    'title is <em>Database Management</em>. Five public institutions carry it, and they teach it in two different '
    'ways:</p>' + table(['Approach', 'Institutions'], [
        ['Relational databases and SQL, for information technology and non-computer-science students',
         'Florida International University; University of South Florida'],
        ['Microsoft Access for business applications', 'Indian River State; St. Johns River State; Hillsborough '
         '(1 credit)'],
    ]) +
    '<h3>FIU: Introduction to Databases for All</h3>'
    '<p>&ldquo;Introduction to database concepts including query languages, data organization and modeling, architecture, and '
    'security. Emphasis on relational databases with SQL. Not acceptable for CS majors.&rdquo;</p>'
    '<h3>USF: Introduction to Databases</h3>'
    '<p>&ldquo;An introduction to databases, their uses, design, and implementation with IT applications. Query languages, '
    'data organization, and modeling are covered. The course emphasizes standard practices for managing information.&rdquo; '
    'No prerequisite; majors only (' + a(USF40, 'USF CGS 1540') + ').</p>'
    '<h3>Indian River and St. Johns River: Database Fundamentals</h3>'
    '<p>St. Johns River: &ldquo;In this course the students are taught relational database design and how to create '
    'powerful application using the Microsoft Access software package. Students are presented with topics such as designing, '
    'creating, and modifying tables, queries, forms and reports with emphasis on business applications&rdquo; (3 credits, 3 '
    'contact hours, A.A. transferable; 2026&ndash;27 catalogue). Indian River prints nearly the same text, with a lab fee, and '
    'requires the course in its A.S. in Computer Information Technology (' + a(IRSC40, 'IRSC CGS 1540') + ').</p>'
    '<h3>Hillsborough: Database Management I (1 credit)</h3>'
    '<p>&ldquo;Teaches how to work effectively with a data management application, with an emphasis on assembling and '
    'organizing data in manageable records and files. Not intended for students planning to transfer to USF&rdquo; (' +
    a(HC_CAT, 'Hillsborough 2026&ndash;27 catalogue') + ', p.&nbsp;226). It is one of Hillsborough&rsquo;s 1-credit software '
    'courses, followed by Database Management II, and appears in its Information Technology A.A. pathway, Business '
    'Intelligence Professional certificate and Medical Office Management certificate.</p>'
    '<h2>Learning Outcomes</h2>'
    '<h3>Required Outcomes</h3>' + li([
        'Explain what a database is, how relational databases organise data in tables, and why keys and relationships '
        'matter.',
        'Design simple tables with appropriate fields, data types and primary and foreign keys.',
        'Retrieve and summarise data with queries.',
        'Enter, maintain and protect data in a database.',
    ]) +
    '<h3>Optional Outcomes</h3>' + li([
        'FIU and USF: write SQL queries; model data with entity-relationship diagrams; explain database architecture and '
        'security.',
        'Indian River, St. Johns River and Hillsborough: build Access tables, queries, forms and reports for a business '
        'task.',
    ]) +
    '<h2>Major Topics</h2>'
    '<h3>Required Topics</h3>' + li(['Database concepts and the relational model', 'Tables, fields and keys',
                                     'Relationships', 'Queries', 'Data entry and maintenance']) +
    '<h3>Optional Topics</h3>' + li(['SQL (FIU, USF)', 'Data modelling (FIU, USF)', 'Database security',
                                     'Access forms and reports (Indian River, St. Johns River, Hillsborough)']) +
    '<h2>Resources &amp; Tools</h2>' + ul([
        'Microsoft Access (part of Microsoft 365 for Windows) at the colleges that teach the Access version.',
        'A SQL database at FIU and USF (the instructor chooses: SQLite, MySQL, PostgreSQL or SQL Server).',
        'The free open textbook ' + a(DBD, '<em>Database Design &ndash; 2nd Edition</em>') + '.',
    ]) +
    '<h2>Career Pathways</h2>' + ul([
        'Office, medical-office and administrative staff who keep records in a database; business and data analysts at '
        'the entry level; computer user support specialists (SOC 15-1232).',
        'A first step toward database administration and development (SOC 15-1242, 15-1243) through further courses.',
    ]) +
    '<h2>Where to Learn More</h2>' + ul([
        'The institutions&rsquo; own pages: ' + a(USF40, 'USF CGS 1540') + '; ' + a(IRSC40, 'Indian River CGS 1540') + '; ' +
        a(HC_CAT, 'Hillsborough catalogue') + '.',
        'Related numbers on this site: ' + c('CGS2541') + ' and ' + c('COP2700') + ' (the next database courses at several '
        'colleges), ' + c('COP3703') + ' (an upper-division database course).',
        'Free materials: ' + a(DBD, '<em>Database Design &ndash; 2nd Edition</em>') + ' (Watt, BCcampus, CC BY 4.0: data '
        'models, ER modelling, normalisation and SQL); ' + a(PG, 'the PostgreSQL tutorial') + '.',
    ]) +
    '<h2>Special Information</h2>'
    '<h3>Offering Notes</h3>' + table(OFF_HEAD, [
        ['Florida International University', 'Introduction to Databases for All', '3', 'not published'],
        ['Hillsborough College', 'Database Management I', '<strong>1</strong>', 'not published'],
        ['Indian River State College', 'Database Fundamentals', '3', 'not published'],
        ['St. Johns River State College', 'Database Fundamentals', '3', '3 a week (45)'],
        ['University of South Florida', 'Introduction to Databases', '3', 'not published'],
    ]) +
    '<p>Four institutions carry it at 3 credits; Hillsborough carries a 1-credit course under the number. St. Johns River '
    'publishes 3 contact hours a week; the guide uses 45 for the 3-credit form.</p>'
    '<h3>&#9888; Same number, different course</h3>'
    '<p>An Access course and a SQL course share this number, and Hillsborough&rsquo;s is a third of the size. Hillsborough '
    'says plainly that its version is not intended for students transferring to USF. If you plan to transfer, ask the '
    'receiving institution which version it accepts, and keep the syllabus.</p>'
    '<h3>Not for computer science majors</h3>'
    '<p>FIU states that the course is not acceptable for computer science majors; computer science degrees use their own '
    'database courses.</p>' + AI_SQL)

g1540 = {
    'title': 'Database Fundamentals (Database Management)',
    'html_content': cgs1540, 'credits': 3, 'contact_hours': 45,
    'prerequisites': 'None at USF, Indian River or St. Johns River (check Hillsborough and FIU). Access-based at Indian '
                     'River, St. Johns River and Hillsborough; SQL-based at FIU and USF. Hillsborough\'s is 1 credit and '
                     'not intended for transfer to USF. Not for computer science majors at FIU.',
    'version': '1.0',
    'offering_notes': {
        'summary': 'Five public institutions: four at 3 credits, Hillsborough at 1. St. Johns River publishes 3 contact '
                   'hours.',
        'hours_source': 'mixed', 'derived_contact_hours': 45,
        'derivation': 'St. Johns River: 3 contact hours a week; 3 x 15 weeks.',
        'offerings': [
            off('FIU', 'Florida International University', 'Introduction to Databases for All', 3,
                'SQL; not acceptable for CS majors.'),
            off('HC', 'Hillsborough College', 'Database Management I', 1,
                'Data management application; not intended for transfer to USF.'),
            off('IRSC', 'Indian River State College', 'Database Fundamentals', 3,
                'Microsoft Access; A.S. Computer Information Technology.'),
            off('SJRSC', 'St. Johns River State College', 'Database Fundamentals', 3, 'Microsoft Access; A.A. transferable.',
                45),
            off('USF', 'University of South Florida', 'Introduction to Databases', 3, 'Majors only; no prerequisite.'),
        ]},
}

for cid, g in (('CTS2433', g2433), ('CTS2445', g2445), ('COP3703', g3703), ('CGS1540', g1540)):
    write(cid, g)
