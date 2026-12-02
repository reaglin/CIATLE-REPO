# Pending server changes

Changes that need a **server redeploy** (`.\Deployment\deploy-update.ps1` from the repo
root) to take effect. Curriculum guide content does *not* belong here — guides publish over
the REST API and need no deploy.

Bundle these into the next deploy, then delete the entry.

## Open entries

### ⏳ NOT YET DEPLOYED — header visitor figure falls back to 30 days; "requests worked daily at 4 AM" (plan 16.3, 16.4, 2026-12-02)

Code only, no migration: **`.\Deployment\deploy-update.ps1 -CodeOnly`**. Ron, 2026-12-02: no hurry, goes out with the next site additions.

| Verify after the deploy |
|---|
| The top bar on any public page shows a visitor figure again: "N visitors in the last 7 days", or on a week under 100 "N visitors in the last 30 days" (fewer days while counting is younger than 30); its link opens the matching range on `/visitors` |
| `/admin/visitors` says which of the two figures the public sees |
| `/queue/guides`, `/request-guide`, the home page's search note and the Request Guide button (tooltip, toast after a second click) say requests are worked every morning at 4 AM Eastern time, not "weekly" |

### ✅ DEPLOYED 2026-11-23 — next-deploy items (plan Phase 15, 2026-11-22)

Code only so far (no migration): **`.\Deployment\deploy-update.ps1 -CodeOnly`**. Built so far: 15.1, the single-school note; 15.2, the sponsor line; 15.3, automatic guide requests for the 7-day top 20; 15.4, titles in Most read; 15.5, Top 100.

| Verify after the deploy |
|---|
| A course offered at one school with no guide reads "offered at 1 school*" in a list and "Offered at 1 Florida institution*" on its page; the asterisk jumps to the note at the bottom; Request Guide (one click, and the form) says the same |
| The top bar and the footer read "Sponsored by Software Plus AI"; the link opens https://softwareplus.ai/ in a new tab (check on a phone width too) |
| `/visitors?days=7` → Most read: CJK0570 and other courses show their titles; **Top 100** lists up to 100, numbered, and the period buttons keep it |
| Within an hour of the deploy, the 7-day top 20's courses that have no guide (and no waiting or declined request) are in `/queue/guides`, one request each; the server log says "Requested guides for N most-read courses" |

### ✅ DEPLOYED 2026-11-22 — the program panel on the page a visitor lands on, once a browser session (plan Phase 14, 2026-11-22)

Code only, no migration: **`.\Deployment\deploy-update.ps1 -CodeOnly`** (or with a full deploy if one is waiting). The panel
leaves the home page's fixed spot and shows on the first public page a browser opens in a session; a session cookie
`fcr_programs_shown` keeps it off every later page. `/admin/visitors` rates clicks per 100 arrivals.

| Verify after the deploy |
|---|
| In a private window, open a course page (e.g. `/courses/COP1000`) first: the panel is above the page; open another page and the home page: no panel |
| Close the private window, open a new one on `/`: the panel is under the title; the × removes it |
| `/admin/visitors` → "Program panel" reads "Clicks per 100 arrivals" |

### ✅ DEPLOYED 2026-11-22 — guide requests on hold, public decline reasons, re-requests; weekly visitors in the header and a public `/visitors` page (plan Phases 12–13, 2026-11-22)

No migration of its own (the new **Held** status is a number in the existing column), but it goes out with Phase 11's, so
**`.\Deployment\deploy-update.ps1`** (full).

| Verify after the deploy |
|---|
| The top bar reads "… courses · … curriculum guides · N visitors in the last 7 days", and the link opens `/visitors?days=7` with the same number (signed out; no login asked) |
| The home page no longer shows the visitor line under the title |
| `/queue/guides?status=declined` shows a "Why:" line under each course, with "request it again" |
| Then, from `Tools/`: `python scratchpad/b251_reasons.py hold` → the five waiting courses show **On hold** in `/queue/guides` |
| Double-click `decide-requests.cmd`: the five are listed with their reasons; decide them (A, or O one at a time) |
| A declined course's page (e.g. `/courses/EEL4016`) shows the reason and "request it again"; the one-click Request Guide on lists opens the form for it |
| `/admin/guide-requests?status=held` shows the On hold tab with Decline / Send back to be written |

### ⬜ TO DEPLOY — the submitter suggests the listing (plan Phase 11, 2026-11-21) — a FULL deploy

⚠ **A migration** (`AddResourceSubmissionSuggestions`, three nullable columns on `ResourceSubmissions`), so this one is
**`.\Deployment\deploy-update.ps1`** (full, with migrations), not `-CodeOnly`. It also ships the badge fix below, since a
deploy sends the whole build. The Add a resource form gets optional Title, Summary and "Other courses it would help"; the
Approve form at `/admin/resources` opens with them filled in.

| Verify after the deploy |
|---|
| A course's Resources page shows "Suggest the listing (optional)" under the link box |
| Suggest a test link with a title, summary and one other course; `/admin/resources` → Approve… shows them filled in; then reject it ("Test.") |
| `GET /api/v1/queue/resources?status=pending` items carry `suggestedTitle`, `suggestedSummary`, `suggestedAlsoFor` |

### ⬜ TO DEPLOY — invisible badges: Bootstrap 5.2's `text-bg-*` colours added to `site.css` (2026-11-21)

Code only (one CSS file), no migration: **`.\Deployment\deploy-update.ps1 -CodeOnly`** (Ron runs it). Ron, 2026-11-21: the
guide queue showed no status. The site ships Bootstrap **5.1**, but 12 pages use the `text-bg-*` classes that came in 5.2,
so those badges drew white text on no background: the queues' "Waiting" status and request counts, the Published/Declined
tab counts, admin badges and the Request Guide toasts. `site.css` now defines the eight classes with 5.2's values. Checked
by rendering the live queue page with the new CSS.

| Verify after the deploy |
|---|
| `/queue/guides`: each row shows a blue request count and a "Waiting" badge; the tabs show 57 and 7 |
| `/queue/careers` and `/queue/resources` show their badges too |

### ✅ DEPLOYED 2026-11-21 — the program panel on the home page (plan Phase 10, 2026-11-21)

Ron deployed it 2026-11-21 (full deploy, with the HtmlSanitizer fix and `/account/access-denied`). Checked live by Claude:
the panel shows and changes on reload, a closed cookie leaves it out, `POST /visit/program` answers 204, the new `site.js`
is served, `/account/access-denied` answers (403 with its page). Ron signed in to `/admin/visitors`. ⚠ Ron: the phone
checks below.

Migration **`AddProgramPanelClicks`** (one new table, `ProgramPanelClicks`; nothing existing changes), so a **full deploy**
that takes the database backup: **`.\Deployment\deploy-update.ps1`** (Ron runs it; it asks for the password). It carries the
HtmlSanitizer fix below as well, so one deploy covers both. No setting is needed: the list comes from
`https://softwareplus.ai/apps.json` (live since 2026-11-21); to point elsewhere set `SiteSettings__ProgramsUrl`.

The home page shows one Store program at random under the title; × hides it until the browser is closed; clicks on its
links are counted (`POST /visit/program`) and shown on `/admin/visitors` → "Program panel on the home page".

| Verify after the deploy |
|---|
| The home page shows the panel; reloading usually shows another program |
| × hides it; reloading the home page keeps it hidden; after closing and reopening the browser it is back |
| On a phone (not signed in), click "Get it from the Microsoft Store"; a minute later `/admin/visitors` shows it under Store |

Also in this deploy: **`/account/access-denied`** now exists (it was a 404). Ron, 2026-11-21: `/admin/visitors` after
logging in went to that 404, meaning the account signed in was not in the Administrator role. The new page says which
account is signed in and its roles, with a Log out button.

### ✅ DEPLOYED 2026-11-21 — HtmlSanitizer 9.0.892 → 9.0.967, a security fix (2026-11-21)

Went out with the program panel's full deploy, 2026-11-21.

Code only — no migration, no taxonomy change: **`.\Deployment\deploy-update.ps1 -CodeOnly`** (Ron runs it; it asks for
the password). Advisory GHSA-464h-4j8h-q5mf (high, published 2026-11-19: crafted CSS can tie up the server; fixed in
9.0.967, the same major version, so not 11.x). The sanitizer cleans career-path, programme and taxonomy HTML. Checked:
the build is clean and reports no vulnerable packages, 52 tests pass, and the old and new versions give **identical
output** on all 94 career-path HTML fields plus six hostile inputs (script, `javascript:` link, inline style, `onerror`).

| Verify after the deploy |
|---|
| A career path page (e.g. `/careers/registered-nurse`) and a programme page look as before |

### ✅ DONE 2026-11-20 — keep two months of Nginx logs (not a deploy)

Ron ran it 2026-11-20: "Done, logs now kept 62 days". The later check below is still worth doing once.

A one-time server setting, no code: **`.\Deployment\keep-logs-two-months.ps1`** (Ron runs it from `repos\CIATLE-REPO`;
it asks for the password). Sets `/etc/logrotate.d/nginx` to `daily` / `rotate 62`, keeps the old file as
`/root/logrotate-nginx.bak`, and prints the result. Plan item 9.2. From then on, in the first days of each month,
double-click **`visitor-report-last-month.cmd`**. The extra days build up from the day it runs, so the first full
month on the server is the one after it.

| Verify |
|---|
| The script ends with "Done" and the printed file shows `daily` and `rotate 62` |
| About 15 days later, `/var/log/nginx` holds more than 14 `access.log` files |

### ✅ DEPLOYED 2026-11-21 — the visitor counter, `/admin/visitors` and the home page figure (2026-11-20)

Ron deployed it 2026-11-21 (full deploy, backup `repo-20261121-015326-predeploy.db`; the first try stopped at a timed-out
password prompt before touching the server, and `-SkipBackup` finished it). Checked live by Claude: pages carry
`data-visit="1"`, the new `site.js` is served, `POST /visit` answers 204, `/admin/visitors` asks for a sign-in, course
pages answer 200. ⚠ Ron: the checks below that need the phone and the admin sign-in.

Migration **`AddVisitorCounter`** (two new tables, `SiteVisits` and `SitePageViews`; nothing existing changes), so a
**full deploy** that takes the database backup: **`.\Deployment\deploy-update.ps1`** (Ron runs it; it asks for the
password). Plan items 9.3, 9.4, 9.5, 9.6. Counting starts at the deploy. Nothing earlier is recovered except by
`visitor-report.cmd` from the server's logs: the last 14 days, until two months build up from 2026-11-20. Run it
**before** the deploy as well, so the time before the counter is saved.

The home page shows "N people used the site in the last … days" only once the figure reaches
`SiteSettings:PublicVisitorMinimum` (default 100, no setting needed). To change it, set
`SiteSettings__PublicVisitorMinimum` in the server's environment file and restart the service.

| Verify after the deploy |
|---|
| `/admin/visitors` opens and says "Nothing has been counted yet" (or already shows figures) |
| Open two or three public pages on a phone (not signed in) and read each for 5 seconds or scroll; wait a minute, reload `/admin/visitors`: they are there |
| On the phone, a page closed within 2 seconds without touching it is **not** there |
| Browse a public page while signed in as admin: it does **not** appear |
| The dashboard's Visitors card shows the last 7 days and "Counting began …" |
| `/admin/visitors` has an "On the home page" line: hidden until 100 visitors, then the same figure the home page shows |
| The home page opens normally (no figure until the minimum is reached) |

### ✅ DEPLOYED 2026-11-21 (with the visitor counter: a deploy ships the whole build) — "Other" files accepted again, and module update never touches removed materials (2026-10-21)

Code only — no migration, no taxonomy change: **`.\Deployment\deploy-update.ps1 -CodeOnly`** (Ron runs it; it asks for the password).

Found while making CourseBuilder+ update a module it published before (PreseMaker plan 20.11). `Storage:OtherMimeTypes`
holds `".ext:mime"` entries, but `MaterialTypeHelper.IsMimeAccepted` compared the bare content type with the whole
entry, so **every "Other" file was refused** by `POST`/`PUT …/materials`. Now the entry is split; content-type
parameters (`; charset=…`) are ignored; `application/octet-stream` is accepted for Other when the extension is listed.
`PUT …/modules/{id}` matched replacement files against removed materials too, and by title before file name; now
only live materials, file name first. New test project `PreseMakerRepo.Tests` (13 tests, `dotnet test`).

| Verify after the deploy |
|---|
| Upload a `.csv` or `.json` material of type Other to a module you own (`POST /api/v1/courses/{id}/modules/{moduleId}/materials`): 201, not "Content type … is not accepted" |
| Replace it (`PUT …/materials/{materialId}`) with another `.csv`: 200 |
| Then tell Claude: CourseBuilder+ can stop sending Other files as Presentation/PrintableHTML/Document (its workaround, `RepoApiClient`) |

### ✅ DEPLOYED 2026-09-23 — career requests counted per browser, and a public decline reason

✅ Verified live by Claude: queue and admin items carry `publicNote`; the field page shows the new wording; a Request post set the `cr_vid` cookie (a request for an already-covered career, so nothing was stored — the queue still holds 2 items). ⚠ Ron: the two-browser press test and a declined reason on the live admin page are still worth doing once.

Migration **`CareerRequestBrowserAndPublicNote`** (two nullable columns on `CareerRequests`), so a full
deploy that takes the database backup. Plan items 6.8 and 6.9; API spec §17.

| Verify after the deploy |
|---|
| Press Request on a field page in two different browsers on the same network: both count (`/queue/careers` shows 2) |
| Press it twice in one browser: the second says "You already requested …" and the count does not change |
| On `/admin/career-requests`, set a request Declined with a *reason shown to visitors*: it appears under the badge on `/queue/careers?status=declined` |

⚠ Phase 7 (free-text career requests) is **planned only** — do not build or deploy it until Ron decides.

### ✅ DEPLOYED 2026-09-23 — CIP seed at 228 nodes, the taxonomy key fix, and request-driven career paths

✅ **Verified live the same day:** `GET /api/v1/cip` returns 228 nodes (all 19 new groups present); the browse tree totals **40,870 = the catalog total**, with 171 disciplines and Art & Art History holding its 648 courses; `/api/v1/cip/{code}/occupations`, `/queue/careers`, `/careers?q=` and the Request section render; the request API refuses a covered career (409), an unlisted one (404) and a malformed code (400); the admin list answers 200 with a token and `/admin/career-requests` redirects an anonymous visitor to sign-in. All 85 paths re-pushed; 35 now carry `additionalSocCodes`. ⚠ **Not verified by Claude:** the admin page rendered while signed in, and the Set fix on `/admin/guide-requests` — both need a browser session.

Full deploy (**not** `-CodeOnly`: `taxonomy.json` changed, and there is a migration).

| What | Commit | Verify after the deploy |
|---|---|---|
| Taxonomy key collision fix — `ART`/`LAW` disciplines renamed, self-parent guard in `TaxonomySeed` (plan 1.5) | `502603a` | `/browse` shows an Art discipline; the tree total matches `/api/v1/courses/catalog` |
| CIP seed 209 → 228 nodes, the 19 groups of `REVIEW_QUEUE` item 116 | this commit series | `GET /api/v1/cip` returns 228 nodes, including `12.04`, `12.05`, `49.02`, `01.83`, `01.06` |

| **Request-driven career paths** — migration `AddCareerRequests` (`CipOccupations`, `CareerRequests`, `CareerPaths.AdditionalSocCodes`), the `cip_soc.json` seed (1,170 rows), the Request button on `/careers/area/{code}`, `/queue/careers`, `/admin/career-requests`, API spec §17 | this commit | `GET /api/v1/cip/04.03/occupations` lists planners; `/queue/careers` answers 200; `/admin/career-requests` renders; then `python career_paths.py push --all` (29 paths gain `additionalSocCodes`) and `python career_paths.py requests` |

⚠ **This deploy carries a MIGRATION.** The script backs up the database first; do not pass `-SkipBackup`.
⚠ The server has no SSH key auth, so the script prompts for the password; Ron runs it.

### ✅ DEPLOYED 2026-09-20 — the connections, the CIP seed at 209 nodes, and everything behind them

Migrations `AddProgramRelations` and `AddProgramConnections`, the programme↔career sections, the
curated *related programmes* web, `isRoute`, and `cip.json` at 209 nodes (gaining **15.05**, where
Florida actually files HVAC).

✅ **Verified live the same day, and the content behind it pushed:**

| | |
|---|---|
| Programmes | **22 live** — eight created by this deploy: computer, electrical, environmental, materials and ocean engineering, HVAC/R, statistics, paralegal studies |
| Career paths | **17 live** — five created: environmental, computer-hardware and materials engineer, HVAC technician, electrician |
| Curated *programmes similar to this one* links | **60 edges**, read in both directions |
| Programmes with no career path | **none** |
| Courses listed to support the new paths | ~55, all with clock hours and per-institution offerings |

⚠ The push order matters and the pipeline enforces it: programmes first (`programs.py push --all`,
which sends each document twice when a related programme is new), then paths
(`career_paths.py push --all`). Two courses the electrician path names were still unlisted and were
sent afterwards — the push response named them, which is what `unlistedCourses` is for.

**Nothing else is waiting on a deploy for Career Paths, Programs or the CIP tree** — all of it went out
on 2026-09-19 and is verified live (record below). The entries left here are the guide-field items
the `Tools/` session raised, which are still unwritten.

~~**Still open, not written yet:** the **`offering_notes`** field on guides and the **field sizing**
items from 2026-09-11 (both below).~~ ❌ **Not required — Ron, 2026-09-23** (plan Phase 5). Kept below for
the record only; do not build them.

## ✅ DEPLOYED 2026-09-19 — Career Paths, the CIP tree, Programs, and the guide prerequisite ceiling

One deploy carried everything written on 2026-09-17 plus the 2026-09-12 field raise. **Verified
against the live site the same day:**

| What shipped | Verified live |
|---|---|
| **Career Paths + the CIP tree** (migrations `AddCipAndCareerPaths`, `AddCareerPathCips`; `CipSeed`; `/careers`, `/careers/area/{code}`, `/careers/{slug}`; `GET /api/v1/cip`, career-path API; Career Paths off "Coming soon"; static export) | `GET /api/v1/cip` returns **208 nodes**; `/careers` 200; ten paths published |
| **The widened CIP seed** — the nine career-and-technical 4-digit groups the evidence rule missed, then `30.71` Data Analytics for Data Scientist | `30.71`, `15.07`, `47.03`, `46.03`, `51.06`, `14.02`, `14.07` all present live |
| **Programs** (migration `AddPrograms`; `programs.json` + 6,427 IPEDS award rows; `/programs`, `/programs/{slug}`) | `/programs` and `/programs/mechanical-engineering` both 200 |
| **"Programs that lead here"** on a path page | renders on `/careers/mechanical-engineer` |
| **"Where you can take these courses in Florida"** on a path page | renders on all ten path pages |
| **Guide `Prerequisites` ceiling 500 → 1000** (migration `WidenGuidePrerequisites`, validator + EF column + `validate_drafts.py` mirror) | migration is in the deployed build; ⚠ **the end-to-end check still belongs to the `Tools/` session** — push a guide whose `prerequisites` runs past 500 characters (`SCE4320` is the known case) and confirm it is not refused 400 |

### ✅ DEPLOYED 2026-09-19 (second deploy) — programmes over the API

`ProgramsController` (GET public, PUT/DELETE admin), `Tools/programs.py`, `Tools/programs/*.json`,
`Tools/PROGRAM_API.md`, API spec §16, and a **create-only `ProgramSeed`** so the build-shipped file
bootstraps a fresh database without overwriting a pushed edit. Code only, no migration.

✅ Verified live: `PUT /api/v1/programs/__probe` returns **401** (deployed, auth required), the five
existing programmes round-tripped unchanged, and **seven new programmes were authored and pushed
without a deploy** — which was the point.

⚠⚠ **The first push found a real defect in the seeded programmes.** Every engineering programme
claimed CIP **14.01 General Engineering** "where several Florida institutions place a first year common
to all engineering majors" — but IPEDS counts *awarded degrees*, not first years, so 14.01 added six
institutions that award an engineering-SCIENCE or general-engineering degree and not the named one.
On Aerospace it took the school list from **3 to 9**, so two thirds of the list would have been wrong,
and USF appeared on it with **zero completions**. **14.01 was dropped from all seven engineering
programmes and the corrected counts pushed** (mechanical 13→11, aerospace 9→3, industrial 10→6).
✅ The CLI's new "THIS PUSH REMOVES" warning is what made the change legible while doing it.

⚠ **The content step that the deploy unblocked is done:** `data-scientist` was pushed
2026-09-19 (13 CIP anchors, 17 courses, 7 sources) and `/careers/data-scientist` returns 200 with
every section. **Ten paths are now live** — the seven engineering paths, Registered Nurse, Lawyer
and Data Scientist — and `Tools/career_paths/QUEUE.csv` carries `published` on those ten rows.


## ✅ DEPLOYED 2026-09-11 — course catalog phases 1–4b, in two releases, both verified live

**Release 1 — phases 1 + 2** (migrations `AddCourseCatalog`, `GuideRequestChannel`): courses exist without
guides, with base data and institution offerings over `PUT /api/v1/courses/{id}` and
`POST /api/v1/courses/batch` (contract `Tools/COURSE_API.md`, spec §14); subject pages list every course with
**View Guide / Request Guide** and a with/without-guide filter; one-click guide requests with the public queue
`/queue/guides`; the main page gained **Courses · Programs · Career Paths**; counts read "N courses · M
guides"; guide-less course pages are `noindex`.

**Release 2 — phases 3, 4, 4b** (migrations `AddCourseResources`, `AddResourceVotes`): **course resources** —
a **Resources** button on every row and course page, `/courses/{id}/resources` with AI-written summaries, an
**Add a resource** form, the public review queue `/queue/resources`, the reviewer API
(`Tools/RESOURCE_API.md`), and `/admin/resources`; **thumbs-up voting** on each listing
(`POST /api/v1/resources/{id}/helpful`), listings ordered most-helpful first; course titles no longer repeat
the course number; the home page's "Recently Added" section is gone. Reviewer tooling (`Tools/resources/`)
shipped in the same commits and needed no deploy.

**Verified live after release 2:** resources and guide queue APIs 200 (both migrations applied); the EEE page
shows a Resources button on all 32 rows; `/courses/{id}/resources`, `/queue/resources`, `/queue/guides`,
`/programs`, `/careers` render; admin pages are login-protected; new `site.js` and `site.css` are served;
existing guide pages unchanged; header reads "3,003 courses · 2,197 curriculum guides".

**Notes for the `Tools/` session:** 806 guide-less courses were already in the database (mostly Engineering
Technology prefixes — ETI, CET, EET, ETS, ETD, ETP) and are now listed with Request Guide; some carry bad data
worth correcting (e.g. `EEV0360L` credits = 30, which are clock hours; `ETC5605` is graduate-level). Most
courses still store the course id as their title, so pages fall back to the guide title until real titles are
sent.

**Also resolved:** the four missing taxonomy nodes (CES, CWR, CEG, ENV) are in `taxonomy.json` and deployed,
and the guide-request / static-export release of 2026-09-03 is live (`/request-guide` 200,
`/admin/guide-requests` and `/admin/static-export` protected, `GET /api/v1/guide-requests` present). Both
entries have been removed from this file.

## Superseded — the 2026-09-04 taxonomy-node block (resolved; kept only as a pointer)

Ten queued guides (CES/CWR/CEG/ENV prefixes) were blocked with HTTP 422 because those four taxonomy leaves
were missing from `taxonomy.json`. They were added in commit `2d4984a` and are deployed — `CES4702C` and the
rest push normally now. Background: `Tools/REVIEW_QUEUE.md` item 13, `Tools/SOURCES.md` (batch 142).

⚠ The lesson worth keeping: **a guide push for a prefix with no taxonomy leaf fails with 422 even though
`validate_drafts.py` passes**, so check the seed file before drafting a new prefix:
`grep -c '"CES"' PreseMakerRepo.Api/Data/Seed/taxonomy.json`. Adding a node in the admin editor unblocks a
push immediately, but **`taxonomy.json` must be updated too**, or the seed file and the live database drift.

---

## ✅ DEPLOYED 2026-09-19 — the guide `Prerequisites` ceiling, 500 → 1000

⚠ **Still owed: the end-to-end check by the `Tools/` session** — push a guide whose
`prerequisites` runs past 500 characters (`SCE4320` is the known case) and confirm it is not
refused 400. The write-up below is kept for the reasoning.

**Ron's note, 2026-09-08: raise the validation ceiling in the next site publish.** Escalated 2026-09-11: the
ceiling is blocking guides, so this was written and is ready to deploy on its own.

**What changed** (all in one commit): `PublishValidators.cs` → `MaximumLength(1000)`;
`CurriculumGuideConfiguration.cs` → `HasMaxLength(1000)`; migration **`WidenGuidePrerequisites`** (empty on
SQLite by design — TEXT has no declared width — but it carries the width into the model snapshot so a future
PostgreSQL swap does not narrow the column; the reasoning is in the migration file); `Tools/validate_drafts.py`
→ `MAX_PREREQ = 1000`; limits tables corrected in `Tools/CLAUDE.md`,
`Tools/Generate_Guides_and_Push_Process.md` and `.claude/skills/guide/SKILL.md` (whose stale
`contact_hours 0–300` note was fixed too).

**Deploy without `-SkipMigrations`.** After deploy, push a guide whose `prerequisites` runs past 500
characters and confirm it does not come back 400 — `SCE4320` is the known case that needed two trims.

**The original write-up follows.**

**Why.** The `prerequisites` field has become the place the guide pipeline puts the warnings a student most
needs before registering — concurrency traps (`*` prerequisites that are required, not optional), exclusion
pairs (*"credit may not be received in both X and Y"*), minimum-grade conditions, competitive-entry GPA
gates, background-screening deadlines for practicum courses, split-family credit differences, and
accreditation warnings. **It is the first thing a queue reader and the guide page show, so it carries more
than a course-number list.**

**500 characters is now a live constraint rather than a generous one.** Recent batches:

| Guide | Length | Batch |
|---|---|---|
| `SCE4320` | **546 — FAILED, needed two trims to 475** | 186 |
| `CLP4110` | 500 (exactly at the limit) | 181 |
| `PHY3220` | 499 | 185 |
| `PHI4633` | 493 | 184 |
| `ENG3010` | 494 | 181 |

⚠ **Nothing has reached production truncated** — `validate_drafts.py` mirrors the server rule and blocks the
push — **but the failure mode is that real warnings get cut to fit**, which is the wrong trade.

### Two places to change, and the second needs a migration

**1. The FluentValidation rule** — `PreseMakerRepo.Api/Validators/PublishValidators.cs`, in
`UpsertCurriculumGuideRequestValidator` (~line 109):

```csharp
RuleFor(x => x.Prerequisites).MaximumLength(1000).When(x => x.Prerequisites is not null);
```

**2. ⚠ The EF Core column** — `PreseMakerRepo.Infrastructure/Data/Configurations/CurriculumGuideConfiguration.cs`
(~line 15):

```csharp
builder.Property(g => g.Prerequisites).HasMaxLength(1000);
```

⚠⚠ **This one needs an EF migration**, unlike the taxonomy entry above:

```powershell
dotnet ef migrations add WidenGuidePrerequisites --project PreseMakerRepo.Infrastructure --startup-project PreseMakerRepo.Api
```

**SQLite will tolerate the widened column without complaint; PostgreSQL will not**, so the migration matters
for the planned provider swap even though nothing breaks today. **Do not change the validator alone** — that
would let a 900-character string past validation and into a 500-character column.

**Deploy with migrations** (i.e. **not** `-SkipMigrations`).

### Also update the client-side mirror

`Tools/validate_drafts.py` hard-codes the same limits so a batch fails locally rather than at the API.
**Change its prerequisites check to 1000 in the same commit**, and update the limits tables in
`Tools/CLAUDE.md` and `.claude/skills/guide/SKILL.md`, which both document 500.

⚠ **Note while you are in that file:** `SKILL.md`'s limits table still says `contact_hours` **0–300**, while
the server has been **0–1500** since the PSAV fix. **Worth correcting in the same pass.**

### After deploy, verify

```powershell
cd Tools
python -c "import json;d=json.load(open('drafts/SCE4320_guide.json',encoding='utf-8'));print(len(d['prerequisites']))"
# then push any guide with a >500-char prerequisites string and confirm no 400
```

**No nginx, systemd or `taxonomy.json` change.**

---

## Curriculum guides: carry the new `offering_notes` field (Ron, 2026-09-11)

**Ron's direction:** the guides gain **an additional field** holding, per school, **the title that school
uses for the course and the hours it requires** — so a reader can resolve "3 credits at which institution?"
without leaving the guide. **Credit hours are integers.** Rationale in his words: *"Now I am collecting from
users the information that they find useful in the guides."*

**The `Tools/` session is already emitting it.** Batch 190's six `CET` drafts carry `offering_notes`, and
`validate_drafts.py` enforces its shape (including the integer-credits rule). `PUT /api/v1/courses/{id}/guide`
builds its payload from the six named scalars, so **the field is silently dropped today** — drafts publish
fine, the data just does not reach the site. Nothing is broken; the field is simply invisible until this
lands.

### The shape being sent

```json
"offering_notes": {
  "summary": "All five institutions carry it at 3 credits. No institution publishes a contact-hour figure.",
  "hours_source": "derived",              // published | derived | mixed
  "derived_contact_hours": 60,
  "derivation": "Florida convention: 45 hours for a 3-credit lecture course, 60 for a 3-credit C course.",
  "offerings": [
    { "institution": "GCSC", "institution_name": "Gulf Coast State College",
      "title": "Digital and Computer Circuits", "credits": 3, "contact_hours": null,
      "note": "Offered spring term only. Prerequisite MAC1105 and EET1084C, minimum grade C." }
  ]
}
```

### ⚠⚠ Before building it: the per-school rows already exist in the database

**`CourseOffering` (added in this release) already stores exactly this data** — `InstitutionCode`,
`InstitutionTitle`, `Credits`, `ClockHours` — fed by `offerings[]` on the course API. **Storing the same
rows again on the guide would create two sources of truth that drift**, which is the failure this project
has spent months cleaning up elsewhere.

**Recommended split, and it is cheaper than a new table:**

| Part | Where it should live | Why |
|---|---|---|
| Per-school **title, credits, clock hours** | **`CourseOffering`** (already there) | already populated by the course API; one writer |
| **`summary`**, **`hours_source`**, **`derived_contact_hours`**, **`derivation`**, per-school **`note`** | **new on `CurriculumGuide`** | interpretation, not data — no structured source for it |

So the server work is: **one nullable `OfferingNotes` column** (JSON text, suggest ≤ 8000 chars) on
`CurriculumGuide`, accepted by the guide upsert and rendered on the guide page **joined against the course's
existing `CourseOffering` rows**. The per-school `note` is the only per-row item with nowhere to go — either
fold it into the JSON keyed by institution code (simplest) or add a `Note` column to `CourseOffering`.

⚠ **If the simpler path is preferred**, storing the whole blob as sent and rendering it verbatim also works
and needs no join — but then a course's offerings can disagree with its guide's offerings, and someone will
have to reconcile them later.

### ✅ Both questions ANSWERED by Ron, 2026-09-11 — and the split design above is APPROVED

1. **Variable-credit courses — the note is sufficient.** No `credits_min`/`credits_max` pair. A row with a
   genuine in-school range sends `credits: null` and explains it in `note` ("Variable credit: 1 to 4 at this
   institution"). **So `credits` is a plain nullable integer column/property** — nothing further needed.
2. **`Institution.Sector` is the OWNER of the sector fact** (Ron, 2026-09-11). The guide JSON does **not**
   carry a `sector` field — offering rows carry the institution code and **the page joins to `Institution`**.
   One writer, one source of truth. The `Tools/` session has removed its copy.

3. **Public institutions only** (Ron, 2026-09-11, refining his earlier answer): *"In doing search and fetch
   to determine eligibility for a curriculum guide we will only do public institutions… we are not adding
   private institutions as part of our adding data."* So the `Tools/` session sends **FCS and SUS offerings
   only**; a private, career or out-of-state institution carrying an SCNS number is not added.

   ⚠ **Server-side implication: none required, but worth knowing.** A course's `OfferingCount` and its
   "Offered at N Florida institutions" panel will therefore count **public institutions only**, which is the
   intended reading. **No filtering belongs on the server** — the content session decides what a course is,
   per principle 1 of `COURSE_CATALOG_PLAN.md`.

   ⚠ **A visitor request overrides the rule**, applied by queueing that course rather than by widening the
   filter. The one live instance, `CET1112` (carried only by a private career college), **was a test click
   by Ron and is being withdrawn** — its draft is deleted and it is removed from the local queue. **Its
   request is still Open on `/queue/guides` and should be set to `Declined`** via
   `PATCH /api/v1/guide-requests/CET1112/status`, or it will sit in the public queue unfillable.

### Not now

**Existing guides do not carry the field**, and Ron has said the retro-fit is *"a task for much later."*
2,197 live guides would need it. **Do not schedule it with this change** — the column is nullable and a guide
without it renders exactly as it does today.

---

## Field sizing — align the guide and course ceilings, and the 133 clock-hour rows (from the `Tools/` session, 2026-09-11)

**Raised by the content session after reading the course-catalog release.** Three sizing items, one of
which **blocks the Engineering Technology guide work that Ron's 2026-09-09 prefix direction points at**.

### 1. ⚠⚠ 133 courses hold CLOCK HOURS in `creditHours`, and the new ceiling rejects them

Measured live 2026-09-11 against `GET /api/v1/courses/catalog?hasGuide=false&pageSize=1000`:

| | |
|---|---|
| Guide-less courses on the site | **806** (all Engineering Technology prefixes) |
| Of those, `creditHours` **> 20** | **133** — values run to **667** |
| Of those 133, PSAV `0xxx` courses | **132** (the exception is `ETI2941`, a practicum, credits `30`) |
| Courses with `contactHours` set | **0 of 806** |
| `creditHours` between 13 and 20 | **0** |

Worst rows: `EEV0940` 667, `TDR0780C` 470, `EEV0142` / `ETI0304` / `ETI0459` / `ETI0473` / `TDR0301` /
`TDR0302` 450. By prefix: TDR 40, ETI 31, EEV 30, ETP 18, EER 9, ETC 3, ETM 2.

⚠ **This is the PSAV clock-hours-as-credits mistake, already in production data** — the same error the guide
pipeline guards against with `credits: 0` + `contact_hours`. It predates the catalog release (all 806 rows
carry `source: Guide`, created as side effects of old pushes).

**Why it needs a decision rather than just a fix:** `UpsertCourseRequestValidator` caps `CreditHours` at
**20**, so **the content session cannot refresh any of those 133 rows through `PUT /api/v1/courses/{id}`
without first correcting the value** — a round-trip read-modify-write of the site's own data fails
validation. The values are also plainly wrong on the public course pages today.

**Recommendation (cheapest path, no migration):** the `Tools/` session corrects them over the API as it
works each prefix — `creditHours: 0`, `contactHours: <the clock hours>` — since it has to touch every one of
these courses anyway to add titles and offerings. **No server change required for this item**, but the site
session should know the rows exist and that the ceiling is what surfaces them. If a bulk fix is preferred
instead, a one-off migration moving `CreditHours > 20` into `ContactHours` and zeroing credits would clear
132 of the 133 correctly (`ETI2941` needs a human look — a practicum at 30 is more likely hours than credits
but is not a `0xxx` course).

### 2. The guide and course validators disagree about the same two fields

| Field | Guide (`UpsertCurriculumGuideRequestValidator`) | Course (`UpsertCourseRequestValidator`) |
|---|---|---|
| credits | **0–12** | **0–20** |
| contact hours | **0–1500** | **0–3000** |

A course record can legitimately hold 20 credits while its own guide is rejected at 13. Nothing has hit this
yet — there are **zero** rows in the 13–20 band — so it is a latent inconsistency, not a live failure.

**Recommendation:** make the guide ceilings match the course ceilings (**0–20** and **0–3000**). Both
comments in the source already say the ceiling is "a sanity guard against typos, not a course-length
policy", and a single number is easier to mirror in `validate_drafts.py` than two.

### 3. The `Prerequisites` 500 → 1000 raise is still the only open entry

Reaffirmed from the content side: `PublishValidators.cs:109` is still `MaximumLength(500)`. The entry above
has the full rationale and both code sites. **Recommend bundling items 2 and 3 into the same release** — they
are two adjacent lines in the same validator, and item 3 needs a migration that item 2 does not.

### Sizing items that are correctly sized (checked, no action)

`title` / `stateTitle` ≤ 300 (longest Florida course title seen is well under), `offerings[]` ≤ 250 per
course (Florida has ~40 public institutions), resource `summary` ≤ 2000, institution `code` ≤ 10,
`name` ≤ 200.

---

## ✅ DEPLOYED — guide requests and static export (written 2026-09-03; confirmed live 2026-09-11)

Verified: `/request-guide` returns 200, `/admin/guide-requests` and `/admin/static-export` are
login-protected, and `GET /api/v1/guide-requests` requires an admin token (so the endpoint is present).
The `AddGuideRequests` migration is applied. Kept as a record of what the release contained.

| Change | What to verify after deploy |
|---|---|
| **Request a Curriculum Guide** — `/request-guide` page; button on every course page without a guide; `/courses/{ID}/guide` for a course with no guide now redirects to the request form; empty-search message links to it. Stores course, title, school, optional reason/email, hashed IP (`Security:ReporterIpSalt`), 5 per IP per hour (`Repository:GuideRequestRateLimitPerHour`, default 5 — no config change needed). | `https://floridacourserepo.com/request-guide?course=XXX0000` renders; submitting records a request; `/courses/ACG2021C/guide` (has a guide) still renders the guide |
| **Admin → Guide Requests** (`/admin/guide-requests`): ranking by request count, status triage, CSV download; dashboard card with open-request counts. | page loads; the dashboard shows "Curriculum Guides" card |
| **API** — `POST /api/v1/guide-requests` (public), `GET /api/v1/guide-requests?status=open` and `PATCH /api/v1/guide-requests/{id}/status` (admin JWT). New error codes `GUIDE_ALREADY_EXISTS` (409), `GUIDE_REQUEST_NOT_FOUND` (404). | `python Tools\queue_mgr.py import-requests` returns "No open guide requests." (or the list) |
| **Admin → Static Export** (`/admin/static-export`): builds a self-contained static zip of the public site in the background (loopback fetch of `ASPNETCORE_URLS`, i.e. `http://localhost:5000`); files kept in `/var/presemaker-repo/storage/exports/` (created on first run; owned by `presemaker`). | start an export, watch the page refresh, download the zip, unzip locally and open `index.html` |

No nginx or systemd change. `taxonomy.json` is unchanged by this release.

---

## Deployed 2026-09-02 — verified live, entries removed

Kept as a short record so the same ground is not re-covered. All four verified against the live
API and site after Ron's deploy.

| Change | Verification |
|---|---|
| **CJK/CJJ/CJL out of Dentistry** + `TaxonomySeed` re-parenting fix | `/api/v1/courses/CJK0330` → `level1: Criminal Justice` ✅ (had been `DENTISTRY`) |
| **Taxonomy hierarchy repair** — 2 key collisions, 34 re-parentings, new Photography node | `PGY1800C` → `Photography` ✅ (was Plant Pathology under Ornamental/Horticultural Science); `FFP0030C` → `Fire Science` ✅ (was Finance); `SON1000C` → `Medical Imaging And Radiation Therapy` ✅ (was Philosophy); `MVK1111C` → `Music - Applied` ✅ (was Speech Pathology); `HSC1531C` → `Health Sciences/Resources` ✅ (was Mechanical Engineering); `ASL2140C` → `Foreign Language: American Sign Language And Interpreting` ✅ — the `FOREIGN_LANGUAGE__AM` key collision is resolved |
| **386 approved SCNS prefix names** | live: `FFP` = "Fire Fighting & Protection", `CJK` = "Criminal Justice Basic Training (A.A.S or Vocational)", `MVK` = "Applied Music: Keyboard", `SON` = "Sonography" ✅ |
| **PSAV `0 credit hours` badge** | `PRN0090C` guide page shows `120 contact hours` + `PSAV clock-hour`, and **no** credit badge ✅; `ACG2021C` still shows `3 credit hours` + `45 contact hours` ✅ |
| **Guide page `v@Model.Guide.Version` literal** (`Pages/Browse/Guide.cshtml` ~line 48) — Razor treats `@` between two word characters as a literal email character, so the expression was emitted verbatim on all published guide pages. Fixed with explicit `@(...)` parentheses. | Verified 2026-09-02 after Ron's second deploy: `ACG2021C`, `PRN0090C`, and `MSS0804` guide pages all render `v1.0`, and `grep -c 'v@Model'` returns **0** on each ✅ |

⚠ **The taxonomy work only reached production because `deploy-update.ps1` was fixed first.**
Production reads `Taxonomy:ConfigPath = /etc/presemaker-repo/taxonomy.json`, and neither update
script had ever copied the file there — so every taxonomy change since initial deployment had been
a silent no-op, including the CJK fix. Both scripts now `scp` it to `$ETC_DIR` before the restart,
and the PowerShell version validates the JSON and checks for duplicate discipline keys first.
See `Tools/TAXONOMY_HIERARCHY_REPAIR.md`.
