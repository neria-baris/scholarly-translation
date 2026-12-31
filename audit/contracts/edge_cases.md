# EDGE-CASES - real files through every route of the program

User request 2026-12-31: boundary tests on real files, in all the program's versions and options.

## Method
The real local server and the real provider adapters; only the OpenAI client is replaced, by one that
answers in the right form or fails on purpose. The network is blocked and the data folder is new, so the
runs cost nothing and touch no user data. Real files: English, French and Japanese PDFs, a whole French
novel (EPUB), Hebrew EPUBs, the Torrezno comic; from them were made cut, locked, scanned, rotated and
blank ones.

- Documents: 3 languages x 3 review levels x 2 profiles x 1-4 chapters together; English as the target;
  17 bad settings, 14 bad requests; broken files; 11 provider faults and going on after each; small
  budgets; three in line, pause, delete, reopening; edits, terms, fonts, partial download; scans with and
  without the model's check; the whole novel (349 units, no call sent twice).
- Comics: 15 bad settings, 18 kinds of file, 3 small budgets, 9 provider faults, the line of jobs.
- Learning: six languages from preparation to completion with every form of export; 15 provider faults;
  budgets; pause, two languages at once; 19 bad options and 33 bad requests; five books.

## Fixed
1. A finding without a place in the source (a footnote mark put back at the end of its unit) stopped any
   document with a review, for good, with a message about the connection.
2. Automatic resends: the limits of a row (10 resends, 1 USD, growing waits) started again whenever calls
   that ran together failed together. A row now ends only when a step is completed.
3. An empty provider account reported inside the answer's stream was taken for a lost connection.
4. A blank page in a scan stopped the document when the model checks the text: it now answers [NO TEXT].
5. The higher budgets offered for a tiny one were 0.00 or equal to it; the user's own number was rounded.
6. A PDF that cannot be opened, and a scan without any text, get a Hebrew message that says so.
7. Comics: a budget that cannot hold the room for reasoning is tried without it; a page range such as
   1-99999999 no longer hangs the server; a rewrite refused as too long or cut keeps the present text
   instead of asking up to 11 times; a sound's caption does not cover a balloon's text when there is room above.
8. Speed: a document's state is saved without indentation (three times faster to write); chapters skipped
   when a learning book is prepared are not saved one by one (13.8 s -> 4.2 s for a book started at chapter 47).

## Not covered
What a real model answers (only the comic pages were run for pay), real Japanese comics, the installer and
the updater, ChatGPT-plan sign-in, and a real loss of power.
