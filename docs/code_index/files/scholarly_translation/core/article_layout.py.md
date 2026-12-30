# `scholarly_translation/core/article_layout.py`

- Source: [scholarly_translation/core/article_layout.py](../../../../../scholarly_translation/core/article_layout.py)
- Kind: python
- Lines: 500

## Module docstring

> Article layout (ARTICLE-NOTES): footnotes, note marks, page furniture and reference lists.

## Imports

### Internal (repo files)

- `from .document_structure import classify_line` -> [scholarly_translation/core/document_structure.py](document_structure.py.md) (line 191, via relative) (inside a function)
- `from .formal_checks import has_translatable_words` -> [scholarly_translation/core/formal_checks.py](formal_checks.py.md) (line 388, via relative) (inside a function)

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

- [scholarly_translation/core/document_structure.py](document_structure.py.md) (line 24, import)
- [scholarly_translation/export/html.py](../export/html.py.md) (line 23, import)
- [scholarly_translation/export/pdf.py](../export/pdf.py.md) (line 30, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 15, import)
- [tests/core/test_cjk_structure.py](../../tests/core/test_cjk_structure.py.md) (line 9, import)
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
- `_PAGE_NUMBER_RE`
- `_PAREN_MARK_RE`
- `_REFERENCES_RE`
- `_STRUCTURAL_KINDS`
- `_SUPERSCRIPT_DIGITS`

## Classes and functions

- **function `_text_lines`** [L61-70]: `def _text_lines(text)`
- **function `_anchor_box`** [L73-79]: `def _anchor_box(anchor)`
- **function `line_geometry`** [L82-97]: `def line_geometry(text, anchors)` - ``[{start, end, text, top, bottom, x0, x1, height}]`` for each text line; geometry
- **function `note_label`** [L100-105]: `def note_label(text)` - The note label at the start of ``text`` ('12', '*') or None.
- **function `_normalise_edge`** [L108-109]: `def _normalise_edge(text)`
- **function `_effective_height`** [L120-125]: `def _effective_height(ln)` - Line height comparable across scripts (see MIXED_SCRIPT_HEIGHT).
- **function `_body_sized`** [L128-131]: `def _body_sized(text)` - A line long enough to show the body type size: four spaced words, or ten
- **function `_column_width`** [L134-136]: `def _column_width(lines)`
- **function `_line_gap`** [L139-145]: `def _line_gap(pages, body)` - Document-wide normal gap between consecutive lines (gaps under two body heights).
- **function `_edge_lines`** [L148-165]: `def _edge_lines(lines, gap, body)` - Top and bottom blocks of at most EDGE_LINES lines set apart from the rest of the page
- **function `_selected_anchors`** [L168-173]: `def _selected_anchors(reading)`
- **function `analyze_readings`** [L176-322]: `def analyze_readings(readings)` - Per-page overrides ``{page_id: {line_start: (kind, level, group_start)}}``.
- **function `_math_context`** [L327-339]: `def _math_context(text, pos)` - True when the digits at ``pos`` follow mathematics rather than a word or punctuation.
- **function `find_marks`** [L342-355]: `def find_marks(text, labels)` - Marks for ``labels`` (in order, each at most once) in ``text``: ``[(start, end, label)]``.
- **function `mark_token`** [L358-359]: `def mark_token(label)`
- **function `_units_and_kinds`** [L362-372]: `def _units_and_kinds(structure)`
- **function `note_index`** [L378-425]: `def note_index(structure)` - ``{"notes": {unit_id: {"label", "page_id", "continues"}}, "marks": {unit_id: [(s, e, label)]},
- **function `marked_text`** [L428-433]: `def marked_text(structure, unit)` - Unit text with its note marks shown as ``[^n]`` (unchanged without marks).
- **function `repair_marks`** [L436-457]: `def repair_marks(source, target)` - Make ``target`` hold exactly the marks of ``source`` (each once). Returns
- **function `display_marks`** [L460-463]: `def display_marks(text)` - ``[^12]`` -> superscript ¹² for plain-text displays.
- **function `strip_note_label`** [L466-471]: `def strip_note_label(text, label)` - Hebrew note text without its leading number (the export prints the label itself).
- **function `footnotes`** [L474-500]: `def footnotes(structure, text_of)` - Notes that have a mark in the body, joined with their continuations.

