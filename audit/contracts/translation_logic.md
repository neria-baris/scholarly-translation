# TRANSLATION-LOGIC — fixes to the translation process itself

User-directed, 2026-12-30: eleven items were listed, item 10 was explained, and the user answered
"do everything according to your recommendations, and also 10". Each stage is tested and pushed alone.

## Stage A
| Item | Behaviour |
|---|---|
| 1 names | NAMES fixes the spelling, the source decides the form: a surname, first name or nickname stays short. Said in the NAMES header (he, en), the name-table prompt (a nickname's own form goes in `note` as `alias = form`), the unit, chapter and cross-chapter reviewers. |
| 4 lost issues | A unit review's issue belongs to the unit it reviewed. Only chapter-QA issues are located by span; one that stays ambiguous keeps its text in the exception. |
| 5 omissions | The unit reviewer is told how to cite an omission (the words beside it, repeated with the missing text), so it survives parsing and can be corrected. Chapter-QA completeness issues are still only notes (user decision 2026-10-10). |
| 6 labels | "Checked" says what it does. A Japanese character counts as a word when headings are skipped. |
| shared alias | A new name that shares only an alias with an entry is added without that alias. A name equal to an entry's source, or any form the user set, is still refused. |

## Stage B
| Item | Behaviour |
|---|---|
| 2 notebook order | The keeper runs after the chapter's reviews and corrections and reads the corrected text; reviews use the notebook of the chapters before. Same number of calls. |
| 3 recheck | The recheck gets the unit's names and notebook entries. A correction is undone only when the recheck finds, in words the correction introduced, an issue more severe than every issue it fixed (5 of 573 saved corrections; 83 had some new material issue, mostly while fixing an equal one). A human edit is never undone. |
| 9 renderings | A keeper update does not silently replace a rendering: a single-form term keeps its rendering and a note is shown; any other entry keeps up to three earlier renderings, which prompts show. |

## Stage C
| Item | Behaviour |
|---|---|
| 7 running headers | A repeated chapter heading continues the current group; a group that is only its heading joins the next one. New jobs only. |
| 8 cuts | A later batch of a chapter sees the end of the translation so far in place of the previous chapter's end; reviewers and corrections are told that a unit may start or end mid-sentence; an oversized chapter is cut at real headings, not at notes or quotations. |
| 11 output room | Keeper and name-table calls get up to 16384 more output tokens when their role reasons. |

## Stage D — correct a name or term inside a book
- `chapter_pipeline.plan_term_correction(job, source, target)`: pure. `mode` is `text` for people, places
  and organizations and `model` for terms, titles and works. Lists the units that would change; units
  edited by hand are listed and never changed.
- `apply_term_correction(job, ...)`: the form becomes the user's (origin human) in the name table and
  notebook, so later chapters use it. `text`: replaces the old form (niqqud-tolerant, Hebrew prefixes
  kept) and keeps the previous text in `target_versions`. `model`: stores the pending units; the
  normal resume sends one bounded correction call per unit, within the job's budget.
- Routes: a preview (nothing changes; model mode returns the estimate) and an apply that must repeat the
  revision the preview saw. Refused while a job runs.

Invariants: no provider call outside the normal resume; earlier text always kept; completed translation
steps are never sent again; budget ceilings unchanged; jobs already planned keep their groups.
Out of scope: undoing cross-chapter corrections by hand, re-reviewing finished books, a release.
