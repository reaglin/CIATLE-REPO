# -*- coding: utf-8 -*-
"""Batch 314: append the SOURCES.md section and REVIEW_QUEUE item 193 (once).  python scratchpad/b314/docs.py  (from Tools/)"""
import io

SRC = '''
## Batch 314 — scheduled request check (cybersecurity: labs, mobile, cybercrime, operating systems), 2026-12-23

Five requests waiting (`CIS4622`, `CNT4524`, `CJE4694`, `CIS4367`, `CTS1110`), all asked for a Cybersecurity PlusBook; none held. **All five written,
validated clean, pushed and confirmed live** (live HTML equals the draft); none declined or held. Base data sent (5 updated, 0 failed). 0 guide requests and
0 career-path requests waiting at the end. Scripts in `scratchpad/b314/`: `prep.py` derives `fetch.py`, `twins.py`, `linkcheck.py`, `send_base.py` and
`verify.py` from batch 313's; `g1.py` and `g2.py` (drafts, on `b313/h313.py`); `cache.py` (ids in the FAU, FIU and UCF caches); `more.py`, `brief.py`,
`facts.py`, `chk.py`.

### Source register

- ✅ **Statewide inventory** (`b271_inv.py`; ⚠ codes need the space, `"CIS 4622"`; without it the script prints nothing): descriptions for every public carrier of all five.
- ✅ **USF** `cloud.usf.edu/academic-programs/details/prefix/CIS/code/4622` (COP 2513 grade B, majors only). ✅ **FGCU** `catalog.fgcu.edu/search/?P=CIS%204622`.
- ✅ **Seminole State** `seminolestate.edu/catalog/courses/cnt4524` (terms, prerequisite, current textbook). ✅ **CampusAnswers mirror** for `santafe`, `fsw` (CNT4524),
  `chipola`, `phsc` (CTS1110).
- ✅ **Chipola** `chipola.edu/archived-course-syllabi/cts1110/` (2023-24: outline, text, CTS 1131 corequisite). ✅ **PBSC**
  `palmbeachstate.smartcatalogiq.com/en/current/catalog/courses/cts-computers/1000/cts1110`. ✅ **PHSC** 2026-27
  `.../courses/cts-computer-technology-and-skills/1000/cts-1110` (⚠ prints a "Corequisite" heading with nothing under it).
- ✅ **Pensacola** 2025-26 `.../catalog/courses/cje-law-enforcement/4000/cje-4694` (terms). ✅ **UCF Kuali** `CJE4694` pid `B1eTUqydoO` ("Occasional").
- ✅ **FAU Coursedog cache** `CIS4367`: COP 4610 grade C, 3 contact hours, all lecture, graduate and undergraduate careers. ✅ **FIU cache** `CJE4694`: all three terms.
- ❌ Florida Poly: no `CIS-4622` or `CIS-4367` syllabus at the Spring 2026 URL pattern (404), and its catalogue answers an empty 202. State record used.
- ✅ **Outside links read**: NIST SP 800-123, 800-124 r2, 800-163 r1, 1800-22; OWASP MAS and Mobile Top 10 (2024); Apple Platform Security; Android Security; ATT&CK Mobile;
  SEED Labs; OSTEP; MIT 6.858; kernel LSM docs; CIS Benchmarks; Microsoft Learn (Windows security, client management, Windows 10 lifecycle); CompTIA A+ (V15);
  IC3 2025 report; DOJ CCIPS; NIJ 219941; BJS identity theft; 18 U.S.C. 1030, *Riley*, *Carpenter*, *Van Buren* (Cornell LII); F.S. 784.048, 817.568;
  O*NET 15-1232.00, 33-3021.00, 33-3021.06.
- ❌ 403 or unreachable, not linked: fbi.gov, coe.int (Budapest Convention), fdle.state.fl.us, nsa.gov, docs.redhat.com, selinuxproject.org, picoctf.org.
- **IC3 2025**: 1,008,597 complaints, $20.877 billion; Florida third in both, 71,843 complaints and $1,596,138,595. Update `CJE4694` when the 2026 report appears.

### Findings (REVIEW_QUEUE item 193)

- **`CIS4367`**: operating systems security after COP 4610 (FAU) vs a first computer security course (FLPOLY) — split candidate.
- **`CIS4622`**: a first practical course (FGCU, USF) vs an advanced lab with three security prerequisites (FLPOLY). Same subject at a different position; table in the guide.
- **Cybercrime** runs on at least nine undergraduate numbers besides `CJE4694`; UWF's `CJE3694` has the same title, one digit away.
- **`CTS1110`**: the flat file's state title is now *Operating Systems and Configuration for CompTIA's A+ Cert.* The A+ software subject runs on at least six more numbers.
'''

ITEM = '''## 193. ⚠ `CIS4367` two courses on one number (found 2026-12-23, batch 314) — **split candidate**

Five requested courses were published in batch 314 (`CIS4622`, `CNT4524`, `CJE4694`, `CIS4367`, `CTS1110`), each with its finding in the guide.

- **`CIS4367`** (statewide *Architecting Operating System Security*): **FAU teaches operating systems security** after COP 4610; ⚠ **Florida Polytechnic teaches
  *Computer Security***, a broader first course (access control, database security, malware, policy) after programming, close to `CIS4360`. Published as one guide on the
  shared core, with a table and a test for telling the two apart. **Split candidate**: `-SCNS` (from FAU), `-FLPOLY` (⚠ six letters; the id pattern allows five).

Informational, no decision needed:

- **`CIS4622`**: Florida Polytechnic's *Secure Systems Lab* needs three security courses first; FGCU and USF need one programming course. Same subject, different level.

'''

s = io.open('SOURCES.md', encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
if '## Batch 314' not in s:
    io.open('SOURCES.md', 'w', encoding='utf-8', newline='').write(s.rstrip() + nl + SRC.replace('\n', nl))
r = io.open('REVIEW_QUEUE.md', encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in r else '\n'
if '## 193.' not in r:
    i = r.rindex('## Resolved')
    io.open('REVIEW_QUEUE.md', 'w', encoding='utf-8', newline='').write(r[:i] + ITEM.replace('\n', nl) + r[i:])
print('docs written')
