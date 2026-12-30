# REVIEW-FIXES-1 — eight bugs found by the 2026-12-30 code review

User-directed, 2026-12-30: fix eight findings, each with a test that failed before the fix;
no removal of unused code in this step. Base: afb44eb.

| Component | Behaviour after the fix |
|---|---|
| `export/common.reorder_bidi_line` | A number or Latin word glued to a Hebrew prefix ("ב-1931", "כ-50%", "של-Kant") keeps its own order (PDF and comics). |
| `export/epub.export_epub_from_document_structure` | A block cut into several units exports all parts in source order. An untranslated part keeps its source text and is listed as `missing_translation`. The block is approved only when every part is. |
| `review/cross_chapter_qa.locate_issue_units` | Matches whole words, after up to three Hebrew prefix letters. A span that is nowhere a whole word is still located as a fragment. |
| `translate/chapter_pipeline` cross-chapter corrections | A `human_edited` unit is never sent or changed; the finding is kept as a `cross_qa_human_edited` exception. |
| `update/updater` `prepare` | While a server holds the data folder's lock the answer is `none`: the update stays staged for the next real start instead of being tried, rolled back and rejected. |
| `update/updater.reject_staged` | Never deletes the folder named by `current.txt` or `previous.txt`. |
| `DocumentJobs.auto_retry_pending`, `/document-job`, `ui.js` | The page keeps polling and offers Pause while an automatic retry is waiting. The state lives in memory, so a restart ends it. Pausing cancels it. |
| `learning.js` key form | A blank key is not sent (the server reads it as "remove the saved key"). |

- moved: `claim_single_instance` from `ui/web_ui.py` to `app_paths.py`, unchanged, so the updater can use it.
- invariants: no provider calls; saved job, journal and settings formats unchanged.
- limits: "ושברון" still matches "רון" (ו+ש+ב are all prefix letters). The updater fixes work from the
  version that contains them on; an installation that already rejected a good version stays on the old
  one until a later release or a new Setup run.
- out of scope: the other review findings, unused code, publishing a release.
