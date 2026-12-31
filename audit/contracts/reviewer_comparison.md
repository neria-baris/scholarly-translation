# REVIEWER-COMPARISON: which reviewer finds errors of meaning (2026-12-31, trial only; no product change)
User decision: compare Luna and Sol as reviewers on the same known errors, ceiling 1.29 USD. Paid: 0.6599 USD.

Nine units (about 11,000 characters each; Gagner la guerre 7, La Horde du Contrevent 2), the final text of the books, through the
program's own unit review. "Meaning" is a paragraph added to the review prompt (compare sentence by sentence; reversed relations,
idioms, rare words, dropped qualifiers, gender, words that do not exist). The answer key (11 places, 5 units) was written first.

| Reviewer | Known errors found | Remarks | Correct | Doubtful | Wrong | Paid | First reviews of a book like Gagner |
|---|---|---|---|---|---|---|---|
| Luna, low, prompt of today | 2 of 11 | 13 | 9 | 2 | 2 | 0.024 | 0.22 |
| Luna, high, meaning | 2 of 11 | 41 | 33 | 6 | 2 | 0.063 | 1.12 |
| gpt-6.1-sol, medium, meaning | 7 of 11 | 78 | 68 | 8 | 2 | 0.572 | 6.08 |

Correct / doubtful / wrong is the conductor's reading of every remark beside the source, not a blind or independent judgement.
- The four units taken as free of errors were not: Sol found 37 correct remarks in them. The earlier sample reading missed most errors.
- Not found by any reviewer: "Main d'Argent" (the name table makes the transliteration binding, so a reviewer may not object),
  the dropped "des Etourdis", "frileuses", "deconcerta".
- Limits: two books, one language, one run each; the meaning paragraph was written after the error types were known; model, reasoning
  and prompt changed together, so their shares are not separated. The rechecks after corrections are not in the cost of a book.
- Not tested: whether the correction (Luna) applies these remarks well, and Sol as the translator.

## Second trial (same day): a chapter in one request, and Luna correcting by the remarks of Sol
User approval: both, ceiling 1.15 USD. Paid: 0.2793 USD (0.2558 Sol, 0.0235 Luna). The books were not changed.

**Chapter window.** Sol, the same prompt, three whole chapters of Gagner (4 or 5 long units each).
- Of the 30 correct remarks it had made on three of these units alone, it repeated 21 (4 of 10, 11 of 12, 6 of 8), and it added none there.
- 81 remarks for 13 long units: about 6 a unit, against 12 a unit alone. Remarks on the other units were only sampled.
- Cost for a long unit 0.0197 USD against 0.0282 alone (both with the chapter text cached): 30% less for 30% fewer errors found.
- 100 to 150 seconds a request; single units run in parallel, so no time is saved.
Decision proposed: one unit a request stays.

**Correction by Luna.** All 78 remarks sent through the program's own plan and prompt, one request a unit.
- All 78 applied, in the right place; nothing outside the remarks changed, except the same verb once more in the next sentence (rightly).
- One loss: "flottilles" disappeared with the corrected ship type.
- **Names and terms must not be corrected in one unit.** "autoursier" is bound as "צייד העקבים" in the name table of La Horde (63 times);
  the two corrected units got two different new names. The same holds for "cyclotheisme". Such a remark belongs to the name table
  and to every occurrence in the book.

## Third trial (same day): GPT-6.2 Sol on the same nine passages
User request, ceiling 1.12 USD. Paid: 0.6512 USD (6.1 Sol: 0.5725). Same prompt, medium reasoning, same list price.

| | 6.1 Sol | 6.2 Sol |
|---|---|---|
| Known errors found, of 11 | 7 | 8 |
| Remarks | 78 | 224 (73 MAJOR or CRITICAL, 151 MINOR) |
| Remarks at a place the other marked too | 63 | 63 |
| First reviews of a whole Gagner, chapter text cached | about 5.1 USD | about 6.5 USD |

- New among the known ones: "frileuses" and "deconcerta". Lost: "cocus", which 6.1 had found. Neither can object to "Main d'Argent",
  and neither saw the dropped "des Etourdis".
- Read beside the source by the conductor (not blind, not counted one by one): most remarks are right; roughly 25 to 30 are shades
  or taste, and about 8 would make the text worse (a changed dialogue mark in one line of an exchange, a too literal image).
- Free check of the anchored correction on both sets: of 78 remarks 75 are replaced in place, 2 are the name "autoursier", 1 goes to
  the translator; of 224, 212 are replaced, 3 are names, 9 go to the translator. "Flottilles", lost by Luna, stays.
Decision: 6.2 Sol is the meaning reviewer. Not tested: the new sentences of the prompt about exact spans, and a whole book.

## Fourth trial (same day): GPT-6.1 Terra and Claude Sonnet 5.6
User approval: ceilings 0.60 and 1.40 USD. Paid: 0.2629 USD (Terra) and 0.9720 USD (Sonnet). Same prompt; both at medium thinking,
for Sonnet its own default. The ninth passage (horde/75) was not sent to Sonnet: its worst case would have passed the ceiling.
So the table is on the eight passages that all four read.

| | 6.2 Sol | 6.1 Sol | 6.1 Terra | Sonnet 5.6 |
|---|---|---|---|---|
| Known errors found, of 9 | 6 | 6 | 5 | 4 |
| Remarks (MAJOR or CRITICAL) | 203 (64) | 71 (32) | 63 (34) | 102 (30) |
| Of the places that two of the other three marked | 90% (61/68) | 58% (53/91) | 52% (46/88) | 66% (52/79) |
| Of those that one of the others called MAJOR | 89% (42/47) | 69% (40/58) | 64% (37/58) | 74% (37/50) |
| First reviews of a whole Gagner, chapter text cached | about 6.5 USD | about 5.1 USD | about 2.1 USD | about 11.3 USD |

- Terra found 7 of 11 on all nine passages, like 6.1 Sol, for less than half its price. One of its corrections holds a non-word, one changes nothing.
- Sonnet writes about 5,100 tokens a passage (6.2 Sol 2,900) and counts more tokens for the same text, hence its price. One of its
  corrections is wrong ("balancelle", a boat, turned into a swing); several are taste.
- Read by the conductor, not blind. One run each, one language, two books.
Decision: 6.2 Sol stays the meaning reviewer. Terra is the cheap alternative; it is in the catalogue but not offered in the screen's option.
