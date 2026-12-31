# PARAGRAPH-FORM: the first request of a new EPUB is a form with a field for every paragraph (2026-12-31)

Approved by the user after a paid comparison (Luna, ceiling 0.20 USD). Follows the fourth part of
`manga_and_french_article.md`.

## Why the model leaves text out
- In 11 saved answers (of 792 units of 600 characters or more, PDF-like text aside) it went on from a later paragraph and reported a complete
  answer. Asked in the same way again it often leaves out the very same paragraphs: units 38, 51 and 95 of Gagner la
  guerre did so in the comparison too. So a second request in the same words is no
  remedy. It is not certain either: units 86 and 323 of Jade City came back complete this time.
- Not shown to be the cause: the length of the unit (no omission in units under 6,000 characters, but they hold so few
  paragraphs that about one was to be expected) and the amount of reasoning (unit 86 of Jade City failed with 0 and with
  5,839 reasoning tokens). Losing its place in a long text without marks is the likely cause, not a proven one.

## Contract
- New jobs only (`job['by_paragraphs']`); a job begun earlier keeps its requests, byte for byte.
- `_asked_by_paragraphs`: EPUB only, some unit has more than one paragraph, the lines of the file are its paragraphs
  (at least 80 percent), at most 4,000 fields, and the request fits; otherwise the request by units, as before.
- Keys `unit.paragraph` (`2.5`). `CacheablePrompt.answer_keys` becomes a strict JSON schema at OpenAI: all keys required, no
  others. Other providers are asked for the same in words; an answer by units passes to the checks of such an answer.
- Accepted when no key is unknown, repeated or out of order. A unit with a blank or missing field is asked for once more by
  itself (the whole answer is not rejected). A field may still hold too little, so the length check, the second request (now the same form) and the comparison at the end stay.
- No translator's note comes with such an answer; notes were only a flag for the reviewer.
- An omission (CRITICAL or MAJOR) that only the recheck reports is corrected and rechecked once more (`_omissions`,
  `omission_sent`); before, it stayed a note. The wording of the correction request is unchanged.

## Comparison (0.1298 USD): the batches in which text had been lost, first answer only
| | by units | form |
|---|---|---|
| complete answers | 3 of 7 | 12 of 12 (8 different units, some twice) |
| failures | units 38, 51, 95: exactly the paragraphs lost in the book (2, 20 and 9); Horde 340: broken JSON | none |

- Form: 896 paragraphs, none doubled or nearly empty. Style read side by side in two units: equal.
- Planned cost of Gagner la guerre (a sample of its chapters): 3 percent more. Unit 196 by the form was tried alone, not in its batch.
- The extra correction, on the two saved cases: unit 323 complete; unit 86 got back what the reviewer named, but two paragraphs
  and the start of a third, which it had not named, stayed out. A safety net, not the remedy.
- Not tried live: a whole book by the form, another provider, a PDF (not used there).

# SHORT-NAMES: no review makes a short name the full one (same day, on the user's word)
- Found in the second translation of Jade City (translated 2026-10-07): "קאול הילו" 624 times for 34 in the source, and 1,647
  lengthened names in all. The reviewers asked for "the binding form", and the correction between chapters replaced the
  short name everywhere in a unit, also inside other names (an organisation, a person called Eiten, Kaul Sen).
- Cause already removed on 2026-12-30 (`cbe41a3`, wording of the prompts). Measured on the books translated since: Gagner la
  guerre 0 such remarks of 389 (15 more full names than in the source); La Horde 2 of 404.
- Added: `name_table.lengthens_name`. A remark that adds a full name where the text already has it as often as the source
  is kept as a note and not sent, in the chapter and between chapters. Terms are exempt. On the saved remarks it stops 109 in
  that Jade City, 0 in Gagner, 2 in La Horde (both rightly).
- The book: 87 segments corrected paragraph by paragraph beside the source, without a model; the count of full names now
  equals the source for nearly every character. The earlier text is kept as a revision and in `outputs/jade-city/library-backup`.
