# `tests/translate/test_scholarly_math.py`

- Source: [tests/translate/test_scholarly_math.py](../../../../../tests/translate/test_scholarly_math.py)
- Kind: python
- Lines: 253

## Module docstring

> SCHOLARLY-MATH (audit/contracts/scholarly_profile_and_math.md): profile-aware
> notebook keeper, academic risk triggers and review focus, and mathematics in
> reading, translation validation and PDF/HTML/EPUB export. Offline only.

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import book_notebook` -> [scholarly_translation/translate/book_notebook.py](../../scholarly_translation/translate/book_notebook.py.md) (line 15, via unique basename)
- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 16, via unique basename)
- `from scholarly_translation.review import cross_chapter_qa` -> [scholarly_translation/review/cross_chapter_qa.py](../../scholarly_translation/review/cross_chapter_qa.py.md) (line 17, via unique basename)
- `from scholarly_translation.translate import name_table` -> [scholarly_translation/translate/name_table.py](../../scholarly_translation/translate/name_table.py.md) (line 18, via unique basename)
- `from scholarly_translation.review import review_qa` -> [scholarly_translation/review/review_qa.py](../../scholarly_translation/review/review_qa.py.md) (line 19, via unique basename)
- `from scholarly_translation.core.document_structure import classify_line` -> [scholarly_translation/core/document_structure.py](../../scholarly_translation/core/document_structure.py.md) (line 20, via unique basename)
- `from scholarly_translation.sources.epub_archive import MATH_CLOSE, MATH_OPEN, block_text` -> [scholarly_translation/sources/epub_archive.py](../../scholarly_translation/sources/epub_archive.py.md) (line 21, via unique basename)
- `from scholarly_translation.export.common import fallback_fonts, font_runs, resolve_hebrew_font` -> [scholarly_translation/export/common.py](../../scholarly_translation/export/common.py.md) (line 22, via unique basename)
- `from scholarly_translation.export.epub import export_epub_from_document_structure` -> [scholarly_translation/export/epub.py](../../scholarly_translation/export/epub.py.md) (line 23, via unique basename)
- `from scholarly_translation.export.html import export_html` -> [scholarly_translation/export/html.py](../../scholarly_translation/export/html.py.md) (line 24, via unique basename)
- `from scholarly_translation.export.pdf import export_pdf` -> [scholarly_translation/export/pdf.py](../../scholarly_translation/export/pdf.py.md) (line 25, via unique basename)
- `from scholarly_translation.core.formal_checks import has_translatable_words` -> [scholarly_translation/core/formal_checks.py](../../scholarly_translation/core/formal_checks.py.md) (line 26, via unique basename)
- `from scholarly_translation.review.semantic_review import ACADEMIC_TRIGGER_TYPES, detect_risk_triggers` -> [scholarly_translation/review/semantic_review.py](../../scholarly_translation/review/semantic_review.py.md) (line 27, via unique basename)

### External (third-party)

- `pdfplumber` (lines 13)
- `reportlab` (lines 193)

### Standard library

- `io` (lines 4)
- `json` (lines 5)
- `pathlib` (lines 10)
- `re` (lines 6)
- `tempfile` (lines 7)
- `unittest` (lines 8)
- `xml` (lines 11)
- `zipfile` (lines 9)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from export.test_export_epub import _canonical_epub_structure` (line 29): `scholarly_translation/export/__init__.py`, `scholarly_translation/learning/export.py`, `tests/export/test_export_epub.py`
- `from export.test_export_pdf import _build_structure_from_lines` (line 30): `scholarly_translation/export/__init__.py`, `scholarly_translation/learning/export.py`, `tests/export/test_export_pdf.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- `FORMULA_CHARS`
- `MATHML`
- `XHTML`

## Classes and functions

- **function `math_epub`** [L37-52]: `def math_epub(path)`
- **class `KeeperProfileTests(unittest.TestCase)`** [L55-66]
- **test `KeeperProfileTests.test_scholarly_keeper_tracks_the_argument_and_terminology`** [L56-66]: `def test_scholarly_keeper_tracks_the_argument_and_terminology(self)`
- **class `ScholarlyParityTests(unittest.TestCase)`** [L69-117] - Name table, cross-chapter QA and keeper prompts follow the profile (SCHOLARLY-PARITY).
- **test `ScholarlyParityTests.test_keeper_literary_lines_only_in_literary`** [L72-80]: `def test_keeper_literary_lines_only_in_literary(self)`
- **test `ScholarlyParityTests.test_name_table_prompt_follows_profile`** [L82-95]: `def test_name_table_prompt_follows_profile(self)`
- **test `ScholarlyParityTests.test_name_table_accepts_person_and_work`** [L97-105]: `def test_name_table_accepts_person_and_work(self)`
- **test `ScholarlyParityTests.test_cross_qa_checks_follow_profile`** [L107-117]: `def test_cross_qa_checks_follow_profile(self)`
- **class `AcademicTriggerTests(unittest.TestCase)`** [L120-146]
- **method `AcademicTriggerTests.types`** [L124-125]: `def types(self, text, language='en', academic=True)`
- **test `AcademicTriggerTests.test_english_and_french_academic_patterns`** [L127-130]: `def test_english_and_french_academic_patterns(self)`
- **test `AcademicTriggerTests.test_opt_in_only_and_scholarly_pipeline_uses_it`** [L132-136]: `def test_opt_in_only_and_scholarly_pipeline_uses_it(self)`
- **test `AcademicTriggerTests.test_review_focus_reaches_reviewer_only_when_flagged`** [L138-146]: `def test_review_focus_reaches_reviewer_only_when_flagged(self)`
- **class `MathTextTests(unittest.TestCase)`** [L149-179]
- **test `MathTextTests.test_formula_only_units_have_nothing_to_translate`** [L150-156]: `def test_formula_only_units_have_nothing_to_translate(self)`
- **test `MathTextTests.test_roman_page_numbers_have_nothing_to_translate`** [L158-164]: `def test_roman_page_numbers_have_nothing_to_translate(self)`
- **test `MathTextTests.test_unicode_display_formulas_are_formula_nodes`** [L166-169]: `def test_unicode_display_formulas_are_formula_nodes(self)`
- **test `MathTextTests.test_protected_formula_tokens_must_survive_translation`** [L171-179]: `def test_protected_formula_tokens_must_survive_translation(self)`
- **class `MathExportTests(unittest.TestCase)`** [L182-249]
- **method `MathExportTests.setUp`** [L183-185]: `def setUp(self)`
- **test `MathExportTests.test_fallback_chain_covers_common_math_glyphs_for_every_bundled_font`** [L187-195]: `def test_fallback_chain_covers_common_math_glyphs_for_every_bundled_font(self)`
- **test `MathExportTests.test_pdf_draws_math_with_fallback_fonts_and_hides_markers`** [L197-209]: `def test_pdf_draws_math_with_fallback_fonts_and_hides_markers(self)`
- **test `MathExportTests.test_html_formula_blocks_are_ltr_and_markers_hidden`** [L211-217]: `def test_html_formula_blocks_are_ltr_and_markers_hidden(self)`
- **test `MathExportTests.test_epub_mathml_round_trip_keeps_original_formulas`** [L219-244]: `def test_epub_mathml_round_trip_keeps_original_formulas(self)`
- **test `MathExportTests.test_block_text_linearises_mathml`** [L246-249]: `def test_block_text_linearises_mathml(self)`

