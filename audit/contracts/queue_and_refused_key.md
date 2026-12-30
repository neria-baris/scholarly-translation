# QUEUE and REFUSED-KEY (2026-12-30)

User request: several books or files, translated one after another; and a check of how much the review levels differ.

## REFUSED-KEY
Found by the first live try of the comics window: OpenAI answered 401 for the saved key and the job was resent up to ten
times, with waits, holding the worst-case price of each attempt.
- A 401, a 403 or `insufficient_quota` before any output raises `ProviderRefusedError` (models/adapter.py), a configuration
  error: the reservation is released, nothing is resent, and documents, learning and comics stop with words for the user.

## QUEUE
- `DocumentJobs` and `ComicJobs` keep one worker each. A job started or continued meanwhile gets status `waiting` and starts
  by itself. The line and the keys are in memory only: after a restart a waiting job is `interrupted` / `paused` and is
  continued by the user.
- A stopped document that is about to resume by itself keeps the slot. A paused or failed one gives it up; when continued
  it joins the end of the line.
- Several files can be chosen together. Documents: same settings, an estimate per file, the budget applies to each file.
  Comics: each file is started from its own form.

## Review levels: measured on eight saved translations (no new calls)
- `thorough` differs from `checked` only in units of up to three words: at most 0.4% of the words
  of a book; 2%-6% in two short Japanese articles.
- `checked` against `fast`: 31%-92% of the reviewed units were corrected, 2.7-6.6 edits per 1000 words in books
  (part of them only add a name's other half); 2.2-6.2 times the price.
- The profiles (scholarly, literary) differ only in the style text of the prompt; no pair of runs exists to measure them.
No level was changed.
