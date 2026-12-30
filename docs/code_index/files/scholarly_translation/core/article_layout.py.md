# `scholarly_translation/core/article_layout.py`

- Source: [scholarly_translation/core/article_layout.py](../../../../../scholarly_translation/core/article_layout.py)
- Kind: python
- Lines: 513

## Module docstring

> Article layout (ARTICLE-NOTES): footnotes, note marks, page furniture and reference lists.

## Imports

### Internal (repo files)

- `from .document_structure import classify_line` -> [scholarly_translation/core/document_structure.py](document_structure.py.md) (line 193, via relative) (inside a function)
- `from .formal_checks import has_translatable_words` -> [scholarly_translation/core/formal_checks.py](formal_checks.py.md) (line 399, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 16)
- `re` (lines 18)
- `statistics` (lines 19)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/core/document_structure.py](document_structure.py.md) (line 25, import)
- [scholarly_translation/export/html.py](../export/html.py.md) (line 23, import)
- [scholarly_translation/export/pdf.py](../export/pdf.py.md) (line 28, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 18, import)
- [tests/core/test_cjk_structure.py](../../tests/core/test_cjk_structure.py.md) (line 9, import)
- [tests/core/test_structure_v2.py](../../tests/core/test_structure_v2.py.md) (line 11, import)
- [tests/translate/test_article_notes.py](../../tests/translate/test_article_notes.py.md) (line 16, import)

## Top-level constants

- `BODY_KINDS`
- `CJK_HEADING_MAX_WIDTH`
- `EDGE_LINES`
- `FURNITURE_MIN_PAGES`
- `HEADING_HEIGHT_RATIO`
- `MARK_TOKEN_RE`
- `MIN_BODY_CJK`
- `MIN_BODY_WORDS`
- `MIXED_SCRIPT_HEIGHT`
- `NOTE_HEIGHT_RATIO`
- `PASSTHROUGH_KINDS`
- `_CJK_CLAUSE_END`
- `_CJK_RE`
- `_ENTRY_START_RE`
- `_GREEK_RE`
- `_HEADINGISH_RE`
- `_INDEX_CACHE`
- `_LABEL_RE`
- `_LATIN_GLYPH_RE`
- `_MARK_RE`
- `_MATH_CHARS`
- `_NOTES_HEADING_RE`
- `_NUMBER_BEFORE_RE`
- `_PAGE_NUMBER_RE`
- `_PAREN_MARK_RE`
- `_REFERENCES_RE`
- `_STRUCTURAL_KINDS`
- `_SUPERSCRIPT_DIGITS`
- `_YEAR_BEFORE_RE`

## Classes and functions

- **function `_text_lines`** [L61-70]: `def _text_lines(text)`
- **function `_anchor_box`** [L73-81]: `def _anchor_box(anchor)` - The anchor's box, or None. A word the vision review of a scan changed carries the box of
- **function `line_geometry`** [L84-99]: `def line_geometry(text, anchors)` - ``[{start, end, text, top, bottom, x0, x1, height}]`` for each text line; geometry
- **function `note_label`** [L102-107]: `def note_label(text)` - The note label at the start of ``text`` ('12', '*') or None.
- **function `_normalise_edge`** [L110-111]: `def _normalise_edge(text)`
- **function `_effective_height`** [L122-127]: `def _effective_height(ln)` - Line height comparable across scripts (see MIXED_SCRIPT_HEIGHT).
- **function `_body_sized`** [L130-133]: `def _body_sized(text)` - A line long enough to show the body type size: four spaced words, or ten
- **function `_column_width`** [L136-138]: `def _column_width(lines)`
- **function `_line_gap`** [L141-147]: `def _line_gap(pages, body)` - Document-wide normal gap between consecutive lines (gaps under two body heights).
- **function `_edge_lines`** [L150-167]: `def _edge_lines(lines, gap, body)` - Top and bottom blocks of at most EDGE_LINES lines set apart from the rest of the page
- **function `_selected_anchors`** [L170-175]: `def _selected_anchors(reading)`
- **function `analyze_readings`** [L178-324]: `def analyze_readings(readings)` - Per-page overrides ``{page_id: {line_start: (kind, level, group_start)}}``.
- **function `_math_context`** [L335-350]: `def _math_context(text, pos)` - True when the digits at ``pos`` follow mathematics or are part of a number or a page
- **function `find_marks`** [L353-366]: `def find_marks(text, labels)` - Marks for ``labels`` (in order, each at most once) in ``text``: ``[(start, end, label)]``.
- **function `mark_token`** [L369-370]: `def mark_token(label)`
- **function `_units_and_kinds`** [L373-383]: `def _units_and_kinds(structure)`
- **function `note_index`** [L389-436]: `def note_index(structure)` - ``{"notes": {unit_id: {"label", "page_id", "continues"}}, "marks": {unit_id: [(s, e, label)]},
- **function `marked_text`** [L439-444]: `def marked_text(structure, unit)` - Unit text with its note marks shown as ``[^n]`` (unchanged without marks).
- **function `repair_marks`** [L447-468]: `def repair_marks(source, target)` - Make ``target`` hold exactly the marks of ``source`` (each once). Returns
- **function `display_marks`** [L471-474]: `def display_marks(text)` - ``[^12]`` -> superscript ¹² for plain-text displays.
- **function `strip_note_label`** [L477-484]: `def strip_note_label(text, label)` - Hebrew note text without its leading number (the export prints the label itself).
- **function `footnotes`** [L487-513]: `def footnotes(structure, text_of)` - Notes that have a mark in the body, joined with their continuations.

