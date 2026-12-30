# OVERLAP-1: several chapters in work together, the user's choice (conductor, 2026-12-30)
User decisions: the method below was explained first and approved; the choice must be clearly visible on the start screen; off by default.
Setting `overlap_chapters` (configured model only). Without it every prompt, order and saved field stays as it was.
1. A chapter's translation starts when the whole draft of the chapter before it exists. At most 4 chapters are in work and at most 8 calls are in flight.
2. Finishing a chapter (notebook update, completion, cross-chapter window) goes strictly in chapter order; reviews, corrections and rechecks do not wait.
3. One thread at a time holds the turn and may touch the job; it gives the turn up only while it waits for an answer or for another chapter. Every thread opens its own control store and journal.
4. Resume repeats the same prompts: the chapter's translation context, QA notebook and (new) the notebook its unit reviews read are saved in the job when they are first used.
5. What the notebook lacks when a chapter starts: the source pass, which reads the whole original before chapter 1, also returns per chapter a short outline and the recurring expressions with their rendering. They are shown for exactly the earlier chapters whose notebook update has not arrived. In such a job a source-pass call takes at most 20 chapters, so that its answer is not cut.
6. After a failure or a pause no chapter sends a new call; running calls finish and are kept. The first real error is reported.
7. Money: a call reserves in the store and protects what every other unfinished chapter may still need. When that leaves no room, the first unfinished chapter goes on alone, and only a refusal there is the user's budget decision.
8. Time estimate: with four chapters or more and reviews on, .33 of the calls' sum instead of .62 (six saved books replayed with these rules: 22%-36%).
Tests: order and concurrency, same units as the chapter-by-chapter run, pause and resume without a second payment, tight budget, failure, option off = same prompts, the choice reaches the job.
