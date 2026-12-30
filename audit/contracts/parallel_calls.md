# SPEED-1: a chapter's independent calls run together (conductor, 2026-12-30)
User request: the program in 20% of today's time, with better and cleaner translations; continuity and quality must not suffer.
Measured on the saved jobs: 90-97% of the working time is provider calls sent one after the other. Replaying their real durations with six calls at a time inside a chapter gives 56-78% of today's time for books and 34-37% for single-chapter articles.
Rule: only calls that do not read each other's result run together, and each prompt is exactly the one sent today.
1. Inside a chapter, in this order: translation -> unit reviews and chapter QA together -> all corrections together -> all rechecks together -> notebook. The next chapter still starts after all of it.
2. The same for the corrections and rechecks of a cross-chapter window, and for the units of a corrected term.
3. Each worker opens its own control store and journal; the job record is changed only by the main thread. Budget reservations stay atomic in the store; the calls of one group do not reserve each other twice.
4. After a failure no new call of the group starts, the running ones finish and are kept (never paid twice), and the first real error is reported. A pause works the same way.
5. When the reviewer is another model than the translator, the first review goes alone, so that the others read the chapter from the prompt cache.
Not done without the user's choice: translating several chapters at once (20-26% of today's time with four), because a chapter would no longer see the end of the previous one or its notebook update.
