# MANGA and FRENCH-ARTICLE (2026-12-31)

User request: fix the small defects left in the French article (a drop cap read as a passage of its own, a note
mark glued to a word left as a plain digit, awkward wording), and test the comics program on real Japanese manga.

## French article
- `sources/pdf_extract.py`: a letter at least 1.8 times its line, with two lines or more beside it, joins the first
  of them ("O" + "N L'A dit" -> "ON L'A dit"; a one-letter word keeps its space). Over the 17 different PDFs at hand
  only the page with the drop cap changed.
- `core/article_layout.py`: a slightly taller line (small capitals) between two small lines does not end the notes.
  Note 1 was lost for that reason, and with it the mark "philosophique1".
- `core/typography.py`: guillemets around Hebrew text become Hebrew quotation marks (new books only).
- `translate/chapter_pipeline.py`: the correction prompt asks for the agreement that a changed word requires around it
  (gender, number, one definite article). Tried with a real model: see the second part.

## Manga
Source: volume 1 of "Give My Regards to Black Jack" by SHUHO SATO, free to use and translate, from the author's page
(https://densho810.com/free/). Kept in outputs/comics/source-ja, ignored by Git; no page of it is in the repository.
Pages 7-14 were marked by hand (47 texts), pages 7, 9 and 13 also translated by hand and run through the whole program.
No model was called. Reading in columns, erasing, Hebrew lettering, page order, PDF and CBZ (right to left) work.
Fixed, one test each (tests/comics/test_comic_logic.py, MangaTests):
- A letter made of flat strokes was taken for specks and stayed on the page.
- A column of tall letters beside small strokes or readings was not taken as part of the text.
- The dots of an ellipsis and a long dash after the last letter stayed.
- Dots of the art's shading just outside a balloon were erased.
- With shading inside the model's box the letters looked too large to be letters (also on a Spanish page).
- Kanji fall apart into small strokes, so the search for the next letter of a column stopped too early.
- On a page of pure black and white, with no greys, nothing was erased: the threshold was the black itself.
Seen after the fixes: no source letter is left in the 47 places. With every box moved at random by up to 1.2% of
the page, twice (94 texts), one mark is left: the long dash after a single "de". On the Spanish pages (91 balloon
measurements) a few boxes changed by some pixels, two of them to hold more of their text; nothing was lost.

## Not checked
- How well a model reads and translates Japanese, and how exact its boxes are.
- Text on dark art, sound effects by an image model, a whole volume of 209 pages.

# Second part (2026-12-31)
User requests: enlarged first letters on scanned pages; are quotation marks handled in literary mode too; try the
correction prompt with a real model; a tick box for the reading direction in the manga window.
- `sources/ocr.py`: Tesseract leaves an enlarged letter out, at times with the line beside it. The letter is found by
  the lines set in beside it, read by itself, painted over, and the page is read again. Unreadable letter, or a page
  that then has fewer words: nothing changes. Eight scans (four fonts, two to four lines, the French article): all
  right, before 0. Single letters: 120 of 120 in four fonts. 36 ordinary pages of three PDFs as scans: only the page
  with the letter changed. Costs one more reading of that page, about a second. English and French; not Japanese.
  "A" stands alone before a word unless the page or a short list of common words says otherwise ("A man", "About");
  a name such as "Alice" can come out as "A lice".
- `core/typography.py`: the clean-up runs for every profile, but it knew only a pair inside one paragraph. Now also
  speech over several paragraphs, a quotation inside a quotation, and marks turned outwards. A pair around a foreign
  word stays, and so does a sign between Latin letters.
- `translate/chapter_pipeline.py`, correction prompt, Luna, 105 calls, 0.013 USD: the earlier wording left "אותם מסות
  קצרים" and "ה«החוקה החדשה»" wrong each time (2 of 2 each); the new one was right in both, but once in two changed
  a pronoun of another noun. The last wording says that such a word stays: 0 slips in 32 answers; the one before it
  had 1 in 32 in the same run, so the gain of the last step is not proven.
- Literary run with Luna, a scanned page of a story written for the test: 0.0035 USD. Letter, dialogue and quotation
  marks right; the reviewer had no remark about them.
- Manga window: "read from right to left", ticked by itself for Japanese, fixed at the first start. It sets the order
  of reading and whether pages are mirrored. Checked through the real server with a fake model: ticked English is not
  mirrored, unticked is. A comic begun before goes by its language.

# Third part (2026-12-31)
User requests: signs of the speakers (omega and others) stand in wrong places in the last French novel; is the help
up to date with the list of changes, whose wording the user supplied.
- Cause, `export/epub.py`: a `<br>` of the source became a blank (148 in the novel, 29 left), and where the
  translation had another number of lines than the source, paragraphs were joined into one. Now the breaks come back
  where the source has them, and each line stays a line. A sign or row of signs that right-to-left text would turn
  round is held by U+200E.
- `core/typography.py`: a sign that opens a paragraph and that the model left out, or wrote with a geresh, comes back
  when the number of lines is equal (5 units of the novel). Section, number and currency marks are not such signs.
  Guillemets around a sign or a single foreign word in a Hebrew sentence become Hebrew marks (replaces the rule of the
  second part); around several foreign words, and in "a « b » c", they stay.
- The novel: two new files, `..._HE_v2.epub` and `..._HE_Reviewed_v2.epub`, from the saved job; no paid call, nothing
  written over. Signs that open a line match the source but for a few of x, pi and one other; none is left inside a
  paragraph; all 540 editorial changes are in. Unit 305 had translated unit 306 a second time (8 lines in French);
  the repeat is left out of the new files only.
- Not fixed: units 159 (3 of 12 paragraphs) and 340 (31 of 57) lack part of their text. Needs a paid call. The
  program flags such a unit but does not ask for it again by itself. The grey ground of a sign is lost.
- Help, both languages: reading direction, refused key, punctuation, enlarged letters, blank scanned page, what's new;
  corrected: scans are supported, and the English rule for unknown outcomes was old.
- User question, can this harm other books: the code before and after was run over all 18 saved translations. About
  4,400 texts through the clean-up: none changed. Six EPUB files: only line breaks were added, each where the source
  changes paragraph, speaker or title line; no sign mark, no other word. Found by it: a file that breaks its own lines
  in the middle of a sentence could have got a break there; now only after a full sentence, a dash or a sign.
- User question, why text is missing in units 159 and 340: the translating model stopped early by itself (status
  completed, 13,164 of 114,734 and 4,884 of 67,465 output tokens). The reviewer remarked on words of the part that is
  there, not on the missing part; the correction then changed those words only. The finding stays a remark.
- On the user's word: `dispatch_batch_translation` asks once more for a long unit (600 characters and up) whose answer
  is outside 0.62-1.6 of the expected length, for these units only, and keeps the answer that is nearer. Over the saved
  books: 5 of 691 long units would be asked again; three lacked text, one was doubled, one was in order. Units under
  600 characters are not asked again (bibliography lines gave false alarms). Budget, resume and failures go the way of
  any other call.
- Live, through that code (Luna, 0.0174 USD of the approved 0.20, review and correction included): Horde units 159 and
  340 and Jade City unit 234 (1 of 18 paragraphs, the whole scene missing) are complete, paragraph for paragraph.
  Files: `outputs/la-horde-du-contrevent/..._HE_Reviewed_v3.epub`, `outputs/jade-city/Jade_City_HE_complete.epub`. The
  saved jobs were not changed. Speaker signs in v3: 640, as in the source.

## Fourth part: the notes of the "Gagner la guerre" run (GW-01 to GW-09, 2026-12-31)
Source: `outputs/french-fantasy-queue/Gagner_la_guerre_run_incidents.md` (ignored by Git). Each note was checked against
the saved answers and the code before anything was changed.
- GW-05: the second request asked for the unit as a whole and lost the same 20 paragraphs. It now gives every paragraph
  an id of its own (`unit_id#n`, `output_checks.paragraphs`) and is refused unless each is there once, in order. It is
  also sent when a long unit has fewer lines than the source, but not under 60 percent (there the lines of the file
  are not its paragraphs): 21 of about 850 long units in the saved books. The notes missed units 38, 95, 196 and 203 of the
  same book (13 paragraphs) and unit 86 of Jade City (several paragraphs), all of a plausible length.
- GW-02: a bare quotation mark between two Hebrew letters is text, never JSON; the saved answer of the run is accepted
  without a new call. Any other broken JSON is refused as before.
- GW-03: a repeated id is still refused. An answer that fails its checks is now asked for again automatically, under the
  user's rule for cheap failures (row below 1 USD with the cost of the refused answers, at most 10).
- GW-01, GW-04: a refusal says whether it is the key, the permission or the credit; a transport error names the code word
  of the provider. GW-07: a write to a store opened for reading says so.
- GW-08: the labels of the NCX and of a navigation file outside the spine take the translated headings; a label without
  a heading of the same words stays. Links are unchanged. In six saved books nothing else in the EPUB changed.
- GW-06: 2009-2012 and 2009–2012 are the same range. A lost asterisk is reported as before, not restored.
- GW-09 is a fault of the helper script, not of the program: no change.
- Live, through the code of the program (Luna, 0.0027 USD): unit 86 of Jade City, 24 of 24 paragraphs, not reviewed by the
  model. File: `outputs/jade-city/Jade_City_HE_complete_v2.epub`.
- On the user's approval (Luna, 0.0260 USD of 0.10): units 38, 95, 196 and 203 of Gagner la guerre through the code of the
  program, each complete at the first answer. Only the 13 missing paragraphs were put into the text, five wordings in them
  edited by hand. File: `outputs/french-fantasy-queue/Gagner_la_guerre_HE_complete.epub`; against the earlier file no word
  is lost and three chapters gained text. The saved job was not changed.
- Checked over seven saved EPUB translations, about 20,000 paragraphs: no long paragraph is much shorter than its source.
  1,144 automatic corrections: none lost a paragraph. Not caught: a short sentence left out of a long paragraph; texts whose
  lines are not paragraphs (PDF). The other Jade City translation in the library (40c8ea9c) lacked text in units 86 and 323.
- On the user's request (Luna, 0.0107 USD, same ceiling): those two units, 24 of 24 and 40 of 40 paragraphs at the first
  answer. Only the missing text was put in; the terms follow the rest of the book. File:
  `outputs/jade-city/Jade_City_HE_second_translation_complete.epub`; no word lost, two chapters gained text. On the user's
  word both library translations were then completed through the edit function of the app (earlier text kept there and in
  `outputs/jade-city/library-backup/`); a download now equals the two files.
- The user's proposal, a count against the source at the end: `_note_missing_text` compares every long unit with its source
  when a run ends (texts as they are then) and one note of the document names the segments where text may be missing; it
  goes when they are completed. A unit with fewer paragraphs also gets the finding `paragraph_count`, shown in the review
  screen and given to the reviewing model. Before this a unit still short after the second request was kept without a word.
  On ten saved translations it names every unit known to lack text; some others there were only joined.
