# PLANNED-BUDGET - what a job must have to start, and remarks lost at a broken line

User request 2026-12-31: the worst case is out of proportion to the real price; change how it is computed.

## Before
A job started only if its budget covered every possible call, each at its byte bound (about five times the
real tokens) and its full output cap, with a correction and a recheck of every unit, and all of that was held
back during the run. On 13 finished real jobs this was 6 to 238 times the real cost.

## Now
- `needed_budget` = 1.5 x the expected cost + the dearest single call at its worst. The expected cost already
  covers corrections and rechecks in practice: the jobs of 9 units and more cost 0.26 to 1.03 of it.
- The same measure is held back for the chapters and reviews still to come. The table of names and the
  cross-chapter check may use the margin, so that the least budget does not skip them.
- Unchanged: before every call its own worst case is reserved against the budget. A job dearer than planned
  stops inside its budget and goes on from the same point after a raise.
- A refused budget says how much is needed, and no smaller sum is offered. The preview shows the budget needed.

| Job (real cost) | Before | Now |
|---|---|---|
| French article, 2 pages (0.0098) | 0.293 | 0.081 |
| Japanese article, 1 page (0.0116) | 0.263 | 0.074 |
| Novel, 349 units (1.45) | 22.69 | 4.51 |
| Book, 378 units (3.36) | 29.10 | 6.63 |
| Article with Sol, 166 units (2.18) | 71.77 | 11.08 |

## Found in the paid runs and fixed
- A reviewer's remark was dropped when the words it cites are broken at the end of a PDF line ("impor-/tance";
  Japanese with no hyphen). In the saved PDF jobs 32 of 179 remarks were lost, now 2.
- The same preparation note of a learning chapter was written once for every passage.

## Known, not changed
- A one-page document still needs several times its real cost (cents): the plan assumes a full notebook.
- The preview of a scan covers only the reading of the pages; the translation is planned after it.
- French article: the drop cap and the glued note mark are fixed, see audit/contracts/manga_and_french_article.md.
