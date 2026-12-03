# -*- coding: utf-8 -*-
"""Batch 278: append the batch's entries to SOURCES.md and REVIEW_QUEUE.md (CRLF kept).  (run from Tools/ once)"""
import io

SOURCES = r"""
## Batch 278 — scheduled request check (graphics, print reading, CNC, linear algebra lab, ethical hacking), 2026-12-03

Seven requests waiting, all taken in rank order (`EGN1111`, `ETD2150`, `ETD1150C`, `ETI1414C`, `MAS1906`, `MAS4107L`,
`CIS1352`), none held, none with a REVIEW_QUEUE note, no re-request of a declined course. **All seven written, validated
(0 FAIL), pushed and confirmed live**; none declined or held (`MAS1906`, an independent-study number, got a variable-content
guide under the 2026-11-24 rule). Base data sent for all seven (7 updated, 0 failed). 0 requests waiting at the end; no
career-path requests. Build `scratchpad/b278_build.py`; base data `b278_base.py`; helpers in `scratchpad/b278/` (`fetch.py`
with an `@file` list, `links.txt` the outside links, `twins.py` title search over the flat file, `listed.py`, `links_on.py`).

### Source register

- ✅ **Statewide inventory** (`b271_inv.py`): descriptions for six; **EFSC `ETD1150C` lists six competencies with lecture/lab
  hours** (25 + 23 = 48); Polk `ETI1414C` objectives 1–15; FIU `MAS4107L` outcomes and text (Cohen); `MAS1906` title only.
- ✅ **CampusAnswers** `campusanswers.org/<college>/courses/<id>` for `polk` (eti1414c: 2 lecture + 2 lab, 3 cr), `cf`
  (egn1111, eti1414), `sjrstate`, `irsc` (`egn1111`, slug with a space in its title), `chipola` (cis1352, cts1120),
  `nwfsc`. ❌ `efsc`, `easternflorida`, `eastern` and `famu` slugs 404.
- ✅✅ **Eastern Florida's CourseLeaf catalogue answers again** (it was JS-empty / 403 before). ⚠ **It files lecture+lab
  courses under a pseudo-prefix**: `ETD 1150C` is `ETDC 1150` at `catalog.easternflorida.edu/course-descriptions-information/etdc/`
  and in `/search/?P=ETDC%201150`; a search for `ETD 1150C` returns "Results not found". Credits and lab fee, no hours.
- ✅ **NWFSC** `catalog.nwfsc.edu/courses/ETD2150` (3 cr, 1 repeat, Fall); the Coursedog cache title drops the state's "I".
- ✅ **FIU** `catalog.fiu.edu/courses/0378691` (MAS4107L) and `0378681` (MAS4107).
- ✅ **Chipola archived syllabus** `chipola.edu/archived-course-syllabi/cis1352/CIS-1352.pdf` (2023-24): prereq CTS 1120 or
  certifications or consent; TestOut Ethical Hacker Pro; six outcomes. Read with `python -P` (pypdf is in the user site, so
  `-I` cannot import it).
- ✅ **CF** engineering technology page (moved to `cf.edu/academics/areas-of-study/business-and-technology/engineering-technology/`):
  EGN1111 is one of six courses for MSSC CPT eligibility. ✅ **Polk** `polk.edu/engineering-technology/`.
- ❌ UCF has no MAS 1906 in its cache; `irsc.smartcatalogiq.com/.../egn-1111` 404; IRSC drafting programme URL 404;
  `eccouncil.org` CEH page 403 (Cloudflare), so CEH is named without a link; MIT OCW 2.008 404.
- ✅ Links read: O*NET 17-3013, 17-3011, 17-3027, 51-4041, 51-9161, 51-9162, 51-9061, 49-9041, 51-4121, 15-1212, 15-1299.04
  (the "All Other" aggregate's wage), 15-1244, 15-2051, 15-2021, 17-2141 (2025 medians); CompTIA PenTest+; OWASP Top 10;
  NIMS; ASME Y14.5; ADDA; MIT OCW 18.06, 18.065; FIU and UCF mathematics; UCF catalogues and Office of Undergraduate
  Research; flsenate s. 1009.286 and s. 815.06.

### Findings (REVIEW_QUEUE item 163)

- **`EGN1111`**: CF and SJR teach it in AutoCAD (SJR with 3D); **IRSC's new 2026-08-15 record is hand drafting**. FAMU's
  1-2 credit entry dates from 1991. 45 h.
- **`ETD2150`** (NWFSC): one-sentence description; limited information; Schultz and Smith text; 45 h derived.
- **`ETD1150C`** (EFSC): three-field blueprint reading with error-finding; 60 h derived, outline allocates 48.
- **`ETI1414C`** (Polk): 60 h published (2 + 2); prereqs ETI 1701C, ETM 1010C, ETI 1420C; CF's bare `ETI1414` differs in
  emphasis (programming and CAM).
- **`MAS1906`** (UCF): variable-content guide, 3 cr / 45 h shown.
- **`MAS4107L`** (FIU): Python/NumPy lab; FIU's catalogue prints the corequisite as "MAP 4107"; FAU's MAS 4107 is a proof
  course under the same number. 30 h derived.
- **`CIS1352`** (Chipola; Keiser private, left out): the content is ethical hacking (CEH), not the survey its title
  suggests; most colleges use `CIS2352`.
"""

REVIEW = r"""## 163. ℹ️ Batch 278 findings (informational, found 2026-12-03)

None blocks anything; points for Ron when convenient.

- **`MAS4107L` (FIU)**: FIU's catalogue prints the corequisite as **"MAP 4107"**, which is not on the state record; the
  lecture is `MAS4107`. The guide tells students to register for both and ask the department if blocked.
- **`MAS4107` carries two different courses**: FIU's applied, computational Linear Algebra II (with the lab) and FAU's
  proof course (vector spaces over general fields, Jordan form). Noted in the `MAS4107L` guide; a split candidate if
  `MAS4107` is ever requested.
- **`EGN1111`**: FAMU's "Graphics for Engineers" (1-2 credits, effective 1991) is likely historical; FAMU's current record
  is `EGN1110C`. An `isActive`/offering clean-up candidate. Indian River's new record teaches it by hand, the others in
  AutoCAD.
- **`CIS1352` (Chipola)**: titled *Introduction to Server and Network Security*, taught as ethical hacking (CEH); the
  guide title adds "(Ethical Hacking)" so the subject is visible.
- **`ETD1150C` (EFSC)**: the competency list allocates 48 hours; the guide uses the 60-hour convention and says so.

"""

with io.open('SOURCES.md', 'r', encoding='utf-8', newline='') as f:
    s = f.read()
if 'Batch 278 — scheduled' not in s:
    s = s.rstrip('\r\n') + '\r\n' + SOURCES.replace('\n', '\r\n')
    with io.open('SOURCES.md', 'w', encoding='utf-8', newline='') as f:
        f.write(s)

with io.open('REVIEW_QUEUE.md', 'r', encoding='utf-8', newline='') as f:
    r = f.read()
nl = '\r\n' if '\r\n' in r else '\n'
if '## 163.' not in r:
    idx = '| 162 | ℹ️ Batch 277 findings (informational, found 2026-12-03) |'
    r = r.replace(idx + nl, idx + nl + '| 163 | ℹ️ Batch 278 findings (informational, found 2026-12-03) |' + nl, 1)
    r = r.replace(nl + '## Resolved' + nl, nl + REVIEW.replace('\n', nl) + '## Resolved' + nl, 1)
    with io.open('REVIEW_QUEUE.md', 'w', encoding='utf-8', newline='') as f:
        f.write(r)
print('ok')
