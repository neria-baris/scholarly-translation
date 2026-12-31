# MEANING-REVIEW: an optional review by a stronger model, and names corrected in the whole book
User decision 2026-12-31: build it, off by default. Evidence: audit/contracts/reviewer_comparison.md.

1. **Setting** `meaning_review` (true only with a configured model and a quality that reviews). `validate_settings` adds the role
   `meaning_reviewer` = gpt-6.2-sol, its default reasoning (medium), at the native OpenAI provider. No role, no change: every other job
   keeps its prompts, calls and journal identities.
2. **First review** of each unit goes to that role, with the MEANING paragraph; one unit a request. The recheck after the
   corrections stays with the ordinary reviewer, and chapter QA is unchanged.
3. **Corrections by anchor.** A remark of the meaning review whose translation span stands exactly once in the unit, as whole words
   (Hebrew prefix letters may stand before it) and apart from the other spans, with as many quotation marks as its correction, is replaced in place, without a model. The rest go to
   the translator as before. The earlier text is kept as a version; the recheck follows in both cases.
4. **Names.** A remark that gives a bound name or term another form (source span = the entry, translation span = its binding form) is
   never corrected in one unit. When the book is finished, a form that at least two units asked for (or the only unit that has the
   name) goes through `term_correction`: the table, the notebook and every unit. Entries set by the user are never changed. A clash
   with another name, or too few remarks, leaves the remark as a note. A correction is reported in the notes of the book.
5. **Epithets.** The name-table prompt: a nickname or epithet made of ordinary words is translated by its meaning (all new books).
6. **Estimate**: the first reviews by their measured output and with the chapter text cached; ceilings stay at the worst case.
7. Not included: finished books (a new translation is needed), a choice of another model, chapter windows.
8. **Models** (user request, same day): catalogue entries for gpt-6.2-sol, gpt-6.1-terra, claude-fable-5-2, claude-opus-5-6,
   claude-sonnet-5-6 and claude-haiku-5-5 (five times dearer above 100,000 input tokens). New Claude models always think, so a
   review by them reserves room for thinking. claude-sonnet-5-5 keeps its old caps; only its cache-read rate was corrected.
