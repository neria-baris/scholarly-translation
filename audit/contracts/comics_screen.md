# COMICS-LOGIC, COMICS-SCREEN and WHATS-NEW

Authority: user request 2026-12-30: "first a screen for the manga, and a line/window of notes, what is
new in the new version; in the manga too the logic has to be checked - there are things we did not
manage to solve". Base: main 20cb27a. No paid call.

## COMICS-LOGIC - defects found on the forty saved pages (re-rendered offline) and a drawn vertical page

| Found | Fix |
|---|---|
| A page with screentone (10,000+ dots) never leaves local detection | `_row_clusters` stops at the first glyph below the current one (same result) |
| A small balloon inside a caption's box loses all its words, so its text is set at the smallest size | a word belongs to the box nested in the larger one |
| Dots and specks outnumber the letters: the lettering box shrinks to the "..." and the original stays | when the measured block is under a tenth of the given box, the height at half of the ink is used |
| The shorten call turned "La madre que..." into one letter and a whole sentence into "wait" | the call is asked for, and an answer is accepted with, at least 60% of the text; `max_chars` never asks for less than the source needs |
| Unreadable, invented or wordless lettering got an invented translation | it stays as drawn and is not sent to the translator or the reviewer |
| A sound effect whose image edit failed stayed in mirror writing; a slanted one was half turned | put back readable whenever the edit fails, whole, and only where the patch leaves no seam |
| Footnotes for numbers and "[?]"; Japanese quoted in a font without it (empty squares) | no footnote for wordless lettering; Japanese lettering is explained, not quoted |
| A full stop left under a column of kana | small punctuation beside the region's own words is erased with them |
| A text page took minutes to fit | widths are remembered and sizes that cannot hold the text are skipped |

## COMICS-BALLOONS - defects of the first paid run (pages 3, 37-40)

`detect.Balloons` finds the closed light areas between the drawn lines and the letters in each; the
model's box only says which area a text belongs to.

| Found | Fix |
|---|---|
| Spanish left in about ten balloons: the model's box held a part of the text | all the letters that follow the box inside the same area belong to the text. Marks that are scattered or of another size are art; in an area open to the art only the text's own place is erased |
| Heavy letters that touch each other or the outline stayed | they are taken apart at a darker ink level |
| One text read over two balloons: one stayed empty | cut at the sentence end nearest to the letters' share; not when one balloon already holds enough letters for all of it; no sentence end there: `two_balloons` warning |
| One balloon read as two texts: the second was not drawn | the texts are joined (`joined_region`) |
| A cry in a balloon of its own was captioned outside it | it is balloon text |
| Empty squares for the copyright sign and for a quoted kanji | written "(C)"; no footnote that only repeats the original; a kanji given back untranslated stays as drawn |
| A "shortened" text that only cut a word | refused |

Open: art strokes that touch a balloon's broken outline can lose a few pixels. Real Japanese pages have
not been tried.

## COMICS-SCREEN
- `comics/pipeline.py`: `run_comic(..., incremental=True)`: every finished page is saved with the notebook
  as it stood (`.state/pages/NNN.json`), is not made again by a later run (so one failed page is repeated
  without paying for those after it), and `stop(results)` is asked before each page. The next page is
  read while the current one is translated; what its reader knows is fixed (the notebook after the page
  before last, with the characters seen on the last), so a resumed run repeats the same request.
- `comics/service.py` `ComicJobs(root)`: upload (image, CBZ/ZIP, PDF; up to 500 MB), start, pause, resume (also
  raises the budget and repeats failed pages), delete, state, page texts, page image, download (PDF/CBZ of
  the finished pages, also while work is paused). A job found running when the program starts is paused.
- `/comics` page (Hebrew; the only target is Hebrew), linked from the start screen; keys and the ChatGPT plan are
  those of the translation screen. Choices: source language, pages, model, how the page is read
  (the chosen model with a placement check, or Sol), budget with an estimate from the saved runs.
- Sound effects are captioned beside the original; image edits (paid per picture) stay a command-line option.

## WHATS-NEW
- `ui/whats_new.json`: versions, newest first, notes in Hebrew and English; a line on the start screen after
  a version changed, a window with all the notes, always reachable from the help/header area.
  `build_release.py` refuses a version that has no notes there.

## Acceptance
A test per fix and per service rule; the forty pages re-rendered before/after; browser check of the
screen with the mock model; the whole suite. Not covered: a paid run, real manga.
