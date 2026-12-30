# REVIEW-FIXES-3 — the rest of the 2026-12-30 code review: small bugs and superfluous code

User-directed, 2026-12-30 ("continue to the rest of the list ... bugs and slowness, superfluous code, all of it",
and "when you finish, make a new version"), after CLEAN-TEXT-1. Each behaviour change has a test or a browser check.

| Part | Behaviour after the fix |
|---|---|
| `document_draft` | One automation path: the old per-unit configured path is gone. `job.json` is replaced with retries on a Windows sharing violation. Pause and resume read the job inside the lock. The journal exists before planning, so a plan over the budget asks the user instead of ending. |
| `runtime_controls.mark_interrupted` | Provider calls whose answer the journal already holds are not marked unknown. |
| `chapter_pipeline` | Passthrough-only plans are not planned again on every resume; one JSON object is accepted where a one-item list is expected. |
| `job_blocks` | A failed optional step (name table, cross-chapter check) is not blamed for a later stop. |
| `ui.js` | Late answers for a document the user left are dropped; "translate another document" is offered on a stopped job; a failed connection is named; the same file can be chosen again; open details stay open. |
| `web_ui._job_view` | Every answer that replaces the page's job carries the same fields, so offers do not vanish after an edit. |
| `/upload` | A refused file name or a full disk gets an answer and leaves no partial file. |
| `learning.js` | Polling keeps an open form, menu or focused field, and goes on after a failed answer; the arrows return when a chapter fails to load. |
| removed | The step dashboard (`/run`, `/settings`, `/preview`, `/library`, `/open`, source and glossary decision routes, `gui.py`, `ui_decisions.py`), the sprite book, unread `/document-config` fields, unused styles and cat lines. |

- parallel parts, one builder each: learning + comics; sources + export + core; review + terminology; updater + account + budget.
- invariants: saved jobs of earlier versions stay readable, resumable and exportable; no provider calls.
- out of scope: the documented command-line approval chain (user decision), abandoning a prepared learning book,
  old upload folders (never deleted without asking).
