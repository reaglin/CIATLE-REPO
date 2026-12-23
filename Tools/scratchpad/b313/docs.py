# -*- coding: utf-8 -*-
"""Batch 313: append the SOURCES.md section and REVIEW_QUEUE item 192 (once).  python scratchpad/b313/docs.py  (from Tools/)"""
import io

SRC = '''
## Batch 313 — scheduled request check (cybersecurity: testing, detection, forensics, operations), 2026-12-23

Ten requests waiting (`CIS4200`, `CIS4253`, `CIS4365`, `CIS4364`, `CIS4203`, `CIS2352`, `CIS2381`, `CIS1531`, `CIS2350`, `CIS2772`), all asked for a
Cybersecurity PlusBook; none held. **All ten written, validated clean, pushed and confirmed live** (live HTML equals the draft); none declined or
held. Base data sent (10 updated, 0 failed). 0 guide requests and 0 career-path requests waiting at the end. Scripts in `scratchpad/b313/`:
`h313.py` (helpers: `[[ID]]` makes a course link, `{{NAME}}` a shared block), `g1.py` and `g2.py` (drafts), `fetch.py` (hosts in parallel, takes
`@listfile`), `more.py`, `twins.py` (same-subject courses by title, one flat-file pass), `linkcheck.py` (every link in the drafts), `send_base.py`, `verify.py`.

### Source register

- ✅ **Statewide inventory** (`b271_inv.py`): descriptions for every public carrier of all ten.
- ✅ **USF** `cloud.usf.edu/academic-programs/details/prefix/CIS/code/{4200,4203,4253,4365}` (4253: 6AC and CEL attributes, permit required).
- ✅ **SPC** `courses.spcollege.edu/description/CIS-{4200,4253,2352}/expopup`. ✅ **Gulf Coast** `gulfcoast.edu/catalog/current/courses/cis/index.html`
  (CIS 2352, 2381, 3122, 4200 with terms and lecture hours). ✅ **Eastern Florida** `catalog.easternflorida.edu/course-descriptions-information/cis/`.
- ✅ **Miami Dade competency PDFs** (Fall 2025): `CIS4364%20Intrusion%20Detection%20and%20Incident%20Response.pdf`, `CIS1531%20Introduction%20to%20Secure%20Scripting.pdf`,
  `CIS2350%20Cybersecurity%20Analysis.pdf` (⚠ no longer "(CySA+)" in the title).
- ✅ **IRSC** `irsc.smartcatalogiq.com/en/current/catalog/courses/cis-computer-science/4000/cis-4200` (2026-27, rewritten). ✅ **PBSC**
  `palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/cis-computers/1000/cis1531`. ✅ **Pensacola** 2025-26
  `.../courses/cis-computer-science-and-information-systems/4000/cis-4253`. ✅ **Daytona** 2026-27 `.../course-descriptions/cis-computer-science/2000/cis2350`.
- ✅ **UCF Kuali** catalogue `688b8960ddeb091644d2b1ca` (2026-27 undergraduate), `CIS4364` pid `SJS6HI_Dt`. ✅ **UNF** `scratchpad/unf_courses_2026-2027.json` has
  `CIS4364` and `CIS4365` (⚠ batch 312 reported no UNF page: use this file). ✅ **FIU** `catalog.fiu.edu/courses/0375831` (4203), `/0366731` (4365).
- ✅ **Hillsborough** 2026-27 catalogue PDF p. 230 (`CIS 2772`, `2381C`). ✅ **Chipola** `chipola.edu/archived-course-syllabi/cis2381/`. ✅ **NWFSC** cache.
- ✅ **CampusAnswers mirror** `campusanswers.org/<college>/courses/<id>` for santafe, scf, tsc, fgc, cf, phsc, fsw, sjrstate (not linked; called "current listing"). ❌ 404 for `pbsc`.
- ❌ **Broward** names `CIS4253` as a requirement in 2026-27 but prints no entry (search: no results). ❌ Florida Poly `CIS-4203` syllabus not found.
- ✅ **Outside links read**: NIST SP 800-84, 86, 92, 94 (2012 draft revision retired), 101 r1; O*NET 15-1299.06, 13-1199.04, 11-9199.02; F.S. ch. 90; Autopsy; CFReDS; Snort;
  Suricata docs; Zeek; Security Onion docs; malware-traffic-analysis.net; GIAC GCFE; IEEE-CS code; SEP *it-privacy* (⚠ *ethics-computer* is retired, archive Summer 2020);
  copyright.gov DMCA; MIT 6.805; Ready.gov; Python tutorial; PowerShell; Bash manual; ShellCheck; OWASP Secure Coding Practices (archived).
- ⚠ **CySA+**: the English V3 exam **retired 2026-12-22**; V4 is current. `b296/common.py` `CYSA` still says "retires".
- ⚠ **Cisco 200-201** is now **CCNA Cybersecurity** (was CyberOps Associate): from web search results; cisco.com returns 403, so not linked.
- ❌ 403 or unreachable, not linked: acm.org code of ethics, ieee.org, suricata.io, swgde.org.

### Findings (REVIEW_QUEUE item 192)

- **`CIS2350`**: CySA+ analysis (MDC, FGC) vs introductory information assurance (DSC) — split candidate.
- **`CIS4364`**, **`CIS4365`**, **`CIS2381`**, **`CIS1531`**: one subject each, different emphasis by college; tables in the guides.
- **Digital forensics** runs on more than 15 undergraduate numbers (`twins.py`). **`CIS2772`** and Pensacola's **`CIS2722C`** share a title, one digit apart.
- Prerequisites differ between the state record and the current listing: `CIS2352` (FGC, SFC), `CIS2772` (FSW), `CIS4365` (FIU). The guides give both or follow the catalogue.
'''

ITEM = '''## 192. ⚠ `CIS2350` two courses on one number (found 2026-12-23, batch 313) — **split candidate**

Ten requested courses were published in batch 313 (`CIS4200`, `CIS4253`, `CIS4365`, `CIS4364`, `CIS4203`, `CIS2352`, `CIS2381`, `CIS1531`, `CIS2350`,
`CIS2772`), each with its finding in the guide.

- **`CIS2350`** (statewide *Computer Security*): **Miami Dade (4 cr) and Florida Gateway (3 cr) teach intermediate cybersecurity analysis** (Florida Gateway
  names CompTIA CySA+); ⚠ **Daytona State (3 cr) teaches *Principles of Information Assurance***, an introductory security course, and has its analysis course on
  `CIS2121`. Published as one guide on the analysis course, with Daytona's labelled and pointed to `CTS1120`. **Split candidate**: `-SCNS`, `-DSC`.

Informational, no decision needed:

- **CySA+ V3 (English) retired on 2026-12-22.** Live guides written before that date and naming the exam say it "retires"; reword them when next republished.
- **`CIS2772`** (FSW, Hillsborough, Tallahassee State) and Pensacola's **`CIS2722C`** have the same title, one digit apart. Possibly a mistyped number; the guide warns about it.
- **`CIS4253`** at Broward: required by the 2026-27 catalogue, which prints no entry for it.

'''

s = io.open('SOURCES.md', encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
if '## Batch 313' not in s:
    io.open('SOURCES.md', 'w', encoding='utf-8', newline='').write(s.rstrip() + nl + SRC.replace('\n', nl))
r = io.open('REVIEW_QUEUE.md', encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in r else '\n'
if '## 192.' not in r:
    i = r.rindex('## Resolved')
    io.open('REVIEW_QUEUE.md', 'w', encoding='utf-8', newline='').write(r[:i] + ITEM.replace('\n', nl) + r[i:])
print('docs written')
