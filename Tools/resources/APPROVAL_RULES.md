# Resource approval rules

**Settled by Ron, 2026-09-11.** This file is the standard for **what gets listed** on a course's Resources
page. The mechanics — endpoints, payloads, error codes — are in [`../RESOURCE_API.md`](../RESOURCE_API.md);
the loop is the `/resources` skill.

---

## What a resource is

A website or YouTube video listed for a course. It may be:

- a **free resource** — course notes, a textbook, video lectures, a simulator, practice problems;
- a **product** — something a vendor or sales agent offers that suits the course: a textbook, software, a
  lab kit, a paid course.

**Both are welcome, with no limit on commercial resources.** The difference is disclosed, never hidden.

## Decide in this order

1. **Look at the resource.** Fetch the page or video and read it. Never approve, and never write a summary,
   from the URL or the submitter's note alone.
2. **Does it match the course?** That is the whole relevance test — see below.
3. **Is it on the always-reject list?**
4. **Is it already listed?** (duplicate check)
5. **Write the summary**, then list it for this course and any others it genuinely suits.

## An organization's suggested listing is the default (Ron, 2026-12-11)

Ron: *"if an organization requests a resource, the information entered should be the default for approval."*

When the suggestion comes from an **organization** (a publisher, vendor, college, agency or nonprofit: its "Note to
the reviewer" says so, or the link is on its own site) and it filled in the suggested **title**, **summary** or
**other courses**, **approve with what it entered.** Steps 1–4 above still apply: look at the resource, check the
course match, the always-reject list and duplicates. Change the entered text **only where a rule on this page
requires it**, and change no more than that rule needs:

- the summary must say **who offers it and what it costs**: add that sentence if it is missing; do not rewrite the rest;
- a claim the page does not support, or marketing language ("the best", "leading"): remove that phrase only;
- the length limits (title ≤ 200, summary 20–2000 characters), and plain text;
- other courses: list every one that passes the course-match test; leave off only those that do not;
- on another course than the one it was built for, the "Developed for … with application to this course." sentence
  goes first (rule below).

**Say in the decisions shown to Ron which entries were changed and why**; an unchanged entry needs no comment. A
visitor who is not an organization still gets the ordinary handling: their suggestion is a starting point.

## Course match — the only relevance test

**Reject only resources that do not match the course.** Judge against the course title and its curriculum
guide.

**Level is not grounds for rejection on its own.** A resource pitched above or below the course still gets
listed when it covers the course's material — say so in the summary ("a more advanced treatment…",
"a gentler introduction than this course assumes…") and let the student judge.

## Always reject

- adult content; gambling
- malware, or anything a browser flags as unsafe
- essay mills and homework-answer services
- pirated textbooks or other pirated material
- pages that are mostly advertising, with little content of their own
- dead links, and pages that cannot be reached
- paywalled pages with nothing visible to a student who does not pay
- **age-restricted videos** (a video that requires sign-in to confirm age)

Where a page cannot be judged — it will not load, or it is behind a wall — leave the suggestion pending or
reject it as unreachable. **Never guess.**

## Commercial resources and vendors

- **No limit** on how many products are listed, per course or per vendor.
- **The vendor must be identified in the summary**, along with what the resource costs. With that stated,
  vendor suggestions are welcome.
- Never repeat marketing copy. Describe what the product is and what it covers, in the same plain voice used
  for a free resource.

## Free resources

Say **what kind of resource it is** and **what it applies to** — lecture videos, worked examples, a
simulator, a full textbook, a single chapter — and which part of the course it lines up with.

**The student decides whether it is useful; the summary gives them what they need to decide, and may offer
guidance.** Guidance sounds like "best read alongside the first four weeks" or "assumes calculus", not
"the best site for this course".

## PreseMaker-generated sites

**Ron's rule, 2026-09-11.** A submitted site built with **PreseMaker** carries a "Created with PreseMaker"
line, usually in the footer. Where it does, **say so in the summary and give the Microsoft Store link**:

> https://apps.microsoft.com/detail/9mt854nv3fgf?hl=en-US&gl=US

Write it as the last sentence, in the same plain voice as the rest — an attribution, not a pitch:

> *"The site was generated with PreseMaker (Microsoft Store:
> https://apps.microsoft.com/detail/9mt854nv3fgf?hl=en-US&gl=US)."*

⚠ **This does not change whether the resource is listed.** A PreseMaker site is judged on course match and
the always-reject list exactly like any other. The rule is about attribution, and it applies to every such
site regardless of who submitted it.

⚠ **Summaries are plain text**, so the URL appears as text rather than as a link. Keep it on its own
sentence so it is easy to copy.

## Resources written for ONE specific course number

**Ron's rule, 2026-09-11.** A resource built for a named course — its modules matching that course's
structure — **is listed for the other courses its content applies to**, under the ordinary course-match
test. On those other courses, open the summary with **one short standard sentence** naming the source
course:

> **Developed for COP4708 with application to this course.**

Then describe the resource as normal. Keep the note to that one sentence — ⚠ **do not editorialise about
how closely it fits or which parts line up.** The student can see the content; the note exists so the
course number on the page is not a surprise when they arrive.

The listing on the course it was *built* for carries no such note.

## Self-submitted and staff-submitted resources

The rules above make no exception for who submitted a resource or who owns it, and none is intended: a
resource is judged on course match and the always-reject list. **Disclosure carries the weight instead** —
the vendor rule for products, and the PreseMaker rule above, both exist so a reader can see where something
came from.

---

## ⚠⚠ The submitted course id is a CLAIM, not a fact — check it (added 2026-09-11)

A suggestion arrives attached to a course, and **that attachment can be wrong.** The first instance: a
statistics application submitted against `COP4708` (Applied Database I), whose own submitter note said it
supported `EGN3443` students. **The course id and the description disagreed, and the resource matched
neither the course it was filed under nor anything like it.**

**Check the submitted course against the resource's actual content before approving.** Where they disagree:

1. **Reject the submission** on the course it was filed under, with the ordinary neutral public note, and
   say in that note that it has been listed where it belongs.
2. **`add` it to the courses it does match**, with a proper summary.

⚠ **Do not approve a mis-filed suggestion in the hope that `alsoFor` fixes it.** `approve` always lists the
resource for the course it was submitted against, so approving puts it on the wrong page as well as the
right ones. **`reject` + `add` is the pattern, and it loses nothing** — the resource still reaches the
students it helps.

## Duplicates

- **The same link is never listed twice for a course** — the site enforces that, matching links after
  normalising them.
- Before approving, check where a link already sits: `python review_resources.py listings --url <link>`.
  Two URLs for the same page (with and without a trailing slash, a shortener, a mirror) count as the same
  link: list it once.
- **Different links with similar material are both listed.** The student decides between them.

## Videos

- **No length limit** — the site stores only the URL.
- The video must exist, still be up, and be on topic.
- Age-restricted videos are rejected (above).

## How many resources per course

**No cap.** Quality is meant to sort itself out through visitor **thumbs-up** voting (agreed 2026-09-11;
see `COURSE_CATALOG_PLAN.md`, not built yet). Until that ships, keep listing anything that passes these
rules — and mention in the batch report when a course is collecting a lot of near-identical resources.

## Rejection notes are public

One short, neutral sentence a stranger can read: *"Not related to circuit analysis."* Never quote the
submitter, and never say anything about who they are.

## Summary style

Plain text, 2–5 sentences, 20–2000 characters. Say, in this order: what it is, what it covers, who it suits,
what it costs. Write for a student deciding whether to click.

> Free online textbook covering DC and AC circuit analysis, with worked examples and end-of-chapter
> questions. The DC chapters line up with the first half of this course. No account needed.

> Paid circuit-simulation software from National Instruments (Multisim), with a 30-day student trial.
> Useful for checking the designs built in this course's lab sections before wiring them up.

> Video lecture series from MIT OpenCourseWare, free and without an account. Pitched above this course —
> the treatment is calculus-heavy — but the first six lectures cover the same ground in more depth.

Avoid: marketing language, "the best", claims the page does not support, and anything about the submitter.
