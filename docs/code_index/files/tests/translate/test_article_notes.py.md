# `tests/translate/test_article_notes.py`

- Source: [tests/translate/test_article_notes.py](../../../../../tests/translate/test_article_notes.py)
- Kind: python
- Lines: 340

## Module docstring

> ARTICLE-NOTES: footnotes, note marks, page furniture, reference lists and mathematics in
> PDF articles (audit/contracts/article_notes.md). Offline only: fake adapters, no network.

## Imports

### Internal (repo files)

- `import _article_pdf` -> [tests/_article_pdf.py](../_article_pdf.py.md) (line 15, via sys.path edit)
- `from scholarly_translation.core import article_layout` -> [scholarly_translation/core/article_layout.py](../../scholarly_translation/core/article_layout.py.md) (line 16, via unique basename)
- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 17, via unique basename)
- `from scholarly_translation.translate.document_draft import DocumentJobs, _auto_accept_decisions` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 18, via unique basename)
- `from scholarly_translation.export.common import reorder_bidi_line` -> [scholarly_translation/export/common.py](../../scholarly_translation/export/common.py.md) (line 19, via unique basename)
- `from scholarly_translation.export.html import export_html` -> [scholarly_translation/export/html.py](../../scholarly_translation/export/html.py.md) (line 20, via unique basename)
- `from scholarly_translation.export.pdf import export_pdf` -> [scholarly_translation/export/pdf.py](../../scholarly_translation/export/pdf.py.md) (line 21, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 22, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 23, via unique basename)
- `from scholarly_translation.models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 24, via unique basename)
- `from scholarly_translation.sources.pdf_extract import extract_pdf` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 25, via unique basename)
- `from translate.test_document_draft import MOCK_MODEL_CONFIG` -> [tests/translate/test_document_draft.py](test_document_draft.py.md) (line 27, via sys.path edit)

### External (third-party)

- `pdfplumber` (lines 11)

### Standard library

- `json` (lines 3)
- `pathlib` (lines 9)
- `re` (lines 4)
- `sys` (lines 5)
- `tempfile` (lines 6)
- `time` (lines 7)
- `unittest` (lines 8)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- line 13: `str(Path(__file__).resolve().parents[1])` -> `tests`

## Imported by

- none

## Top-level constants

- none

## Classes and functions

- **function `_kinds`** [L30-31]: `def _kinds(structure)`
- **class `_Article(unittest.TestCase)`** [L34-48]
- **method `_Article.setUpClass`** [L36-41]: `def setUpClass(cls)` decorators: @classmethod
- **method `_Article.tearDownClass`** [L44-45]: `def tearDownClass(cls)` decorators: @classmethod
- **method `_Article.unit_with`** [L47-48]: `def unit_with(self, needle)`
- **class `LayoutTests(_Article)`** [L51-102]
- **test `LayoutTests.test_furniture_notes_references_heading_and_formula`** [L52-65]: `def test_furniture_notes_references_heading_and_formula(self)`
- **test `LayoutTests.test_note_index_labels_continuation_and_passthrough`** [L67-74]: `def test_note_index_labels_continuation_and_passthrough(self)`
- **test `LayoutTests.test_note_whose_mark_is_not_shown_stays_in_place`** [L76-87]: `def test_note_whose_mark_is_not_shown_stays_in_place(self)`
- **test `LayoutTests.test_marks_skip_mathematics`** [L89-96]: `def test_marks_skip_mathematics(self)`
- **test `LayoutTests.test_two_page_documents_and_chapter_headings_are_not_furniture`** [L98-102]: `def test_two_page_documents_and_chapter_headings_are_not_furniture(self)`
- **class `MarkTests(unittest.TestCase)`** [L105-126]
- **test `MarkTests.test_find_marks_math_and_order`** [L106-110]: `def test_find_marks_math_and_order(self)`
- **test `MarkTests.test_note_label`** [L112-115]: `def test_note_label(self)`
- **test `MarkTests.test_repair_marks`** [L117-121]: `def test_repair_marks(self)`
- **test `MarkTests.test_superscript_marks_keep_digit_order_in_rtl`** [L123-126]: `def test_superscript_marks_keep_digit_order_in_rtl(self)`
- **function `_reading`** [L129-141]: `def _reading(page_id, lines, heights=None, origin='ocr')` - A resolved OCR-shaped reading: one word anchor per line, pdf_bbox geometry.
- **class `OcrShapeTests(unittest.TestCase)`** [L144-170]
- **test `OcrShapeTests.test_note_zone_from_ocr_word_geometry`** [L145-153]: `def test_note_zone_from_ocr_word_geometry(self)`
- **test `OcrShapeTests.test_a_taller_line_inside_a_note_does_not_end_the_notes`** [L155-165]: `def test_a_taller_line_inside_a_note_does_not_end_the_notes(self)`
- **test `OcrShapeTests.test_small_lines_without_label_are_body`** [L167-170]: `def test_small_lines_without_label_are_body(self)`
- **class `PipelineTests(_Article)`** [L173-204]
- **method `PipelineTests.configuration`** [L174-175]: `def configuration(self)`
- **test `PipelineTests.test_plan_leaves_passthrough_units_out`** [L177-186]: `def test_plan_leaves_passthrough_units_out(self)`
- **test `PipelineTests.test_prompt_shows_marks_and_rules`** [L188-194]: `def test_prompt_shows_marks_and_rules(self)`
- **test `PipelineTests.test_parse_repairs_marks`** [L196-204]: `def test_parse_repairs_marks(self)`
- **class `_MarkingTranslator`** [L207-232] - Translates each unit to Hebrew keeping its [^n] marks; drops mark 2 once to exercise repair.
- **method `_MarkingTranslator.__init__`** [L209-210]: `def __init__(self)`
- **method `_MarkingTranslator.generate`** [L212-232]: `def generate(self, prompt_text, model)`
- **class `_Keeper`** [L235-239]
- **method `_Keeper.generate`** [L236-239]: `def generate(self, prompt_text, model)`
- **class `JobTests(unittest.TestCase)`** [L242-283]
- **test `JobTests.test_article_job_end_to_end`** [L243-283]: `def test_article_job_end_to_end(self)`
- **class `ExportTests(_Article)`** [L286-336]
- **method `ExportTests.translations`** [L287-301]: `def translations(self, body_words=12, note_words=8, note_tail='')`
- **method `ExportTests.pages`** [L303-307]: `def pages(self, content)`
- **test `ExportTests.test_each_note_on_the_page_of_its_mark`** [L309-321]: `def test_each_note_on_the_page_of_its_mark(self)`
- **test `ExportTests.test_long_note_continues_on_next_page`** [L323-328]: `def test_long_note_continues_on_next_page(self)`
- **test `ExportTests.test_html_links_marks_and_notes`** [L330-336]: `def test_html_links_marks_and_notes(self)`

