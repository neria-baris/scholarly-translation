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
  (gender, number, one definite article). Not tried with a real model.
- Not fixed: a drop cap on a scanned page (the page is read by a model).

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
