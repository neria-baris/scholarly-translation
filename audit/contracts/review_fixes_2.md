# REVIEW-FIXES-2 — the remaining bugs and slowness of the 2026-12-30 code review

User-directed, 2026-12-30 ("continue to the other bugs and the slowness"), after REVIEW-FIXES-1.
Each behaviour has a test that failed before the fix. Unused code is not removed here.

| Component | Behaviour after the fix |
|---|---|
| `core/article_layout.footnotes` | A note is moved to the foot of the page only when the text actually shown holds its `[^n]` mark; otherwise it stays where it stood (partial downloads, translations older than the marks). |
| `core/document_structure.classify_line` | "Part/Chapter/Section ..." is a heading only with a number, or with a capitalised title; numbered headings take at most three digits per level and a title that does not start in lower case. "part of the reason", "Chapter 3 shows that", "1938 the army" are body text. |
| `document_draft._detect_language` | By share: Japanese from 10% of the letters, French from 3% of the words (and at least 3). |
| `chapter_pipeline._run_cross_window` | The located corrections are saved with the window (`issues_by_id`), so a pause between a correction and its recheck no longer loses the recheck. |
| `chapter_pipeline` chapter QA groups | A group that does not fit the reviewer with its real prompt (notebook, names, source units) is halved. Groups that fit keep their index and saved results. |
| `review_qa._issue_slices`, both review parsers and the cross-chapter parser | A malformed issue drops only itself and is counted. An empty field no longer swallows the next line. |
| `ui.js renderDecision` | The same decision is drawn again after the box was cleared. |
| `DocumentJobs.delete` | Also removes byte-identical copies of the source under `uploads/`. |
| `name_table._occurs` | Plain text search first, pattern only when the name is present (same results). |
| `source_reading.build_readings` | The document is hashed once per call, not once per page (same hashes). |
| `/document-job` | Leaves out `structure`, `chapter_contexts`, `qa_notebooks`, `document_state`, and `units` while the job runs. Other routes are unchanged. |

- invariants: hashes, prompts and journal identities unchanged; jobs already segmented keep their saved
  structure (the heading and language rules apply to new documents only); no provider calls.
- limits: uploads that never became a job (preview only) are still kept; a numbered heading with a
  lower-case title ("3.1 p-adic numbers") is now body text; a window that an older version left between
  a correction and its recheck is not repaired.
- out of scope: translation-logic questions (listed for discussion with the user), unused code, a release.
