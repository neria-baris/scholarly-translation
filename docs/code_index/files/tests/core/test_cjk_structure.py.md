# `tests/core/test_cjk_structure.py`

- Source: [tests/core/test_cjk_structure.py](../../../../../tests/core/test_cjk_structure.py)
- Kind: python
- Lines: 142

## Module docstring

> Structure of Japanese and mixed Japanese/Latin pages (CJK-STRUCTURE).

## Imports

### Internal (repo files)

- `from scholarly_translation.core import article_layout` -> [scholarly_translation/core/article_layout.py](../../scholarly_translation/core/article_layout.py.md) (line 9, via unique basename)
- `from scholarly_translation.core import document_structure` -> [scholarly_translation/core/document_structure.py](../../scholarly_translation/core/document_structure.py.md) (line 10, via unique basename)
- `from scholarly_translation.core.document_structure import classify_line` -> [scholarly_translation/core/document_structure.py](../../scholarly_translation/core/document_structure.py.md) (line 11, via unique basename)

### External (third-party)

- none

### Standard library

- `unittest` (lines 7)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- `BODY_PAGE`

## Classes and functions

- **function `_page`** [L17-29]: `def _page(lines, page_id='p1')` - A resolved digital reading from ``[(text, x0, x1, top, height)]``.
- **function `_rows`** [L32-34]: `def _rows(spec, top=100.0, pitch=18.0)` - ``[(text, x0, x1, height)]`` stacked at a regular line pitch.
- **function `_nodes`** [L37-40]: `def _nodes(*pages)`
- **class `ClassifyLineTests(unittest.TestCase)`** [L58-74]
- **test `ClassifyLineTests.test_japanese_lines_with_latin_capitals_are_body_text`** [L59-64]: `def test_japanese_lines_with_latin_capitals_are_body_text(self)`
- **test `ClassifyLineTests.test_japanese_section_headings`** [L66-69]: `def test_japanese_section_headings(self)`
- **test `ClassifyLineTests.test_latin_case_rules_unchanged`** [L71-74]: `def test_latin_case_rules_unchanged(self)`
- **class `JapaneseParagraphTests(unittest.TestCase)`** [L77-103]
- **test `JapaneseParagraphTests.test_mixed_script_lines_are_not_headings_and_paragraphs_follow_indents`** [L78-83]: `def test_mixed_script_lines_are_not_headings_and_paragraphs_follow_indents(self)`
- **test `JapaneseParagraphTests.test_emphasis_dots_and_subscripts_stay_inside_the_paragraph`** [L85-99]: `def test_emphasis_dots_and_subscripts_stay_inside_the_paragraph(self)`
- **test `JapaneseParagraphTests.test_without_geometry_a_sentence_end_still_breaks`** [L101-103]: `def test_without_geometry_a_sentence_end_still_breaks(self)`
- **class `JapaneseNotesAndReferencesTests(unittest.TestCase)`** [L106-138]
- **method `JapaneseNotesAndReferencesTests._back_matter`** [L107-124]: `def _back_matter(self)`
- **test `JapaneseNotesAndReferencesTests.test_endnotes_and_reference_list`** [L126-129]: `def test_endnotes_and_reference_list(self)`
- **test `JapaneseNotesAndReferencesTests.test_bracketed_note_labels`** [L131-133]: `def test_bracketed_note_labels(self)`
- **test `JapaneseNotesAndReferencesTests.test_bracketed_marks_after_japanese_only`** [L135-138]: `def test_bracketed_marks_after_japanese_only(self)`

