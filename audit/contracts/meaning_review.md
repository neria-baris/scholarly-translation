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
9. **Names of people, places and organizations are never changed by the program** (user, same day: "without changing occurrences of
   full or first names, I hope"). Point 4 now holds for titles and terms, which the translator corrects unit by unit; for a name
   the suggestion is written in the notes of the book. A simulation on both books showed why: a name is replaced as plain text, so
   "Zé" would have taken 104 ordinary "זה" with it, and "Mozer" the word "מוזר". A remark that would write a bound name differently in
   one unit only (its full, first or last form) is held back as a note.
10. **Names that are also ordinary words** (user, same day: exclude them, and point them so that nothing collides). The table points
    such a name by its own sound (Zé: זֵה) and marks it "also an ordinary word"; it is then shown, and written, with the points.
    `term_correction` finds such a form without a dictionary: it stands in at least three units, and more than 4%, of those whose
    source lacks the name. It is then never replaced as text: the translator corrects it unit by unit (the price is shown first), and
    within a longer name (Di Nebbé) only the ordinary word is left alone. In three books this finds זה, מת, שמש, מוזר, דק, קיר, ארץ and 10
    more of 751 names; two or three of them (Ciudalia, Kekon) are real names, corrected rightly but not for free.

**First passage of a real book** (31.12.2026, start of chapter XII of Gagner la guerre, four units, 0.2389 USD of the approved 0.50):
Sol 6.2 made 149 remarks; 9 on names or name-like terms were held, 139 put in place without a model and 1 by Luna. Read beside the
source: about 12 were poor and were rewritten by hand, two of them broke the grammar where they met the rest of the sentence, which
the recheck did not report. One changed the name of an inn because the remark quoted only part of the source name; `alters_name` now
holds that too. The four units were merged into the saved job and the complete EPUB (60 paragraphs, all tags and names as before).

**The rest of the chapter** (same day, 14 of 15 units, 0.7965 USD of the approved 1.00): 415 remarks, 32 on names held, 383 corrected
(365 without a model, 18 by Luna). Read beside the source: about 35 were poor and rewritten by hand (a wrong sense, a name of the
inn or of a faction, modern slang, words that no longer agreed). Luna dropped half a sentence of a speech once and the recheck passed
it; it was put back. `alters_name` now ignores capital letters. Unit 171 was not sent: its worst case would have passed the ceiling.
170 paragraphs of the complete EPUB and the saved job changed; tags, and the counts of 425 names, as before but for two right changes.

**Unit 171 and the epithet** (user's approval, chapter ceiling 1.10): 28 remarks, 26 put in place, 4 places rewritten by hand; 0.0677 USD,
0.8642 with the 14 units before it. "Main d'Argent" is an epithet with a meaning, not a proper name: it is now translated in all its
17 places, in the name table and in the notebook; "Eirin" stays. The user's rule (no automatic change of full or personal names) does
not cover epithets.
Found there: Luna rewrites the whole unit when a remark cannot be put in place by the program, and lost a few words of unit 172, which
passed the recheck and the omission check (it looks for whole paragraphs or a much shorter unit).

11. **Fewer corrections by a model, and no lost words** (user, same day). All 18 remarks of the chapter that went to Luna did so only
    because their quotation marks differed from the text's. The marks and the speech dash of the text now stay and only the words are
    replaced; a remark that differs in quotation marks alone is dropped. Whatever a model still corrects (also in the ordinary review,
    the cross-chapter check and a corrected term) is compared with the text before it: words it left out, quoted by no remark, are put
    back without a call (`_keep_words`). Nothing is put back when a remark cannot be located, when a word only moved, or for one word
    next to a quoted place; words lost inside other changed words are not told apart.
    Replayed offline: 549 corrections of the chapter, none left for a model, the lost words of unit 172 back; of 545 ordinary corrections
    in saved books one would differ, by a pronoun; 408 with a remark that is not located are left as the model wrote them.

**Chapter XIII of the same book** (user, same day, without a ceiling): 15 units, 0.8110 USD. 399 remarks, 387 corrected and 12 held;
six units still went to Luna for a few remarks each. Found on reading: about 30 places rewritten by hand; the nickname "Rempailleur"
was a different word in different units and is now one word in the whole book (also in the name table).
Where a remark spans a speech and the words after it ("...?" asked X) in the dash style, Luna wrote the paragraph in that style and the
closing quotation mark was lost (two paragraphs, restored by hand). Fixed the same day (`_keep_quotes`, inside `_keep_words`): marks that
a model's correction left out beside words that stayed or were replaced are put back, for every correction by a model. Not put back:
beside deleted words, or where the other punctuation at that place changed too. Replayed on 1,147 saved corrections: the lost marks of
the Gagner units come back; outside that trial one correction changes, by the missing marks of a title.

**Chapter XIV of the same book, units 195-214** (user, same day; about 1 USD stated): 20 units, 1.0608 USD. 556 remarks, 545 corrected
and 11 held. 37 places rewritten by hand after reading every correction in its sentence. Two passages of a paragraph each that
the saved job lacked are now in it, in the wording the complete EPUB already had. Units 215-219 (group 36, about 0.28 USD) are not
reviewed. The chapter is 273 thousand characters, so the whole of it costs about 1.4 USD.
Two faults of the program found on the way: an answer with an extra field `approval_status: "unapproved"` was refused as a whole (now
dropped, like a boolean `approved`), and one closing quotation mark was lost beside deleted words; `_keep_quotes` now puts back a
single missing mark there too, since words that go with their marks take a pair. Replayed on 1,302 saved corrections: only that one changes.

**The end of chapter XIV, units 215-219** (user, same day; about 0.30 USD stated): 0.3179 USD. 180 remarks, 179 placed; 13 places
rewritten by hand, and the 14 speeches of unit 218 that opened with a dash now open with a quotation mark like the rest of the book.
Chapter XIV is complete. The run kept its ceiling of 0.60 USD: the requests went one at a time, with a shorter limit on the answer.
Estimates at this price: chapter XV, the last one (units 223-227, 55 thousand characters), about 0.32 USD; the Alticcio chapter of
La Horde du Contrevent (units 103-106, 45 thousand characters, palindromes and word games), about 0.27 USD. Neither was run.
Known: speeches in units 38, 60-67 and 153 still open with a dash (134 paragraphs).

**Both novels read in full by Claude** (user, same day): every paragraph of Gagner la guerre and La Horde du Contrevent was compared with
the French, except the sexual passages with a fifteen-year-old character in chapter VI of Gagner. About 3,650 corrections and 1,460 of
dialogue marks in Gagner, about 3,430 in La Horde (172 of them tense, parentheses and question marks), placed by exact quotation.
Afterwards GPT-6.2 Sol reviewed seven random passages of each book, 0.9731 USD: 241 and 248 remarks, of which 229 (95%) and 214 (86%)
were accepted, 14 and 23 of them major. A full pass at that rate would cost about 13 and 9.5 USD. Replaces the estimates above.
What the program should learn from it: final_reading_lessons_he.md.

**La Horde du Contrevent, the whole book by GPT-6.2 Sol through Codex** (user, 2027-01-01: "run La Horde through Codex tonight"): 133
passages, 1.11 million French characters, on the ChatGPT Plus plan, no API cost. Not sent: the prologue, the word duel 35.115-35.449,
36.4-36.36 and the 284 paragraphs of the earlier sample. 4,001 remarks (465 major), each judged against the French by Claude: 1,271
accepted, 1,479 accepted in other words, 1,251 rejected (145 of them major), 28 added by the judges. Judges, not the program, merged
them, so a third of the remarks at most could have been applied unread. Gagner la guerre has had only the sample.
