# `tests/sources/test_long_docs_input.py`

- Source: [tests/sources/test_long_docs_input.py](../../../../../tests/sources/test_long_docs_input.py)
- Kind: python
- Lines: 272

## Module docstring

> LONG-DOCS layers 1, 2, 4 (plumbing) and 5: EPUB diagnosis/fallbacks,
> structural chapter groups, unit_policy pass-through and size limits.

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import context_strategy` -> [scholarly_translation/translate/context_strategy.py](../../scholarly_translation/translate/context_strategy.py.md) (line 12, via unique basename)
- `from scholarly_translation.translate import document_draft` -> [scholarly_translation/translate/document_draft.py](../../scholarly_translation/translate/document_draft.py.md) (line 13, via unique basename)
- `from scholarly_translation.sources.epub_extract import EpubExtractionError, extract_epub` -> [scholarly_translation/sources/epub_extract.py](../../scholarly_translation/sources/epub_extract.py.md) (line 14, via unique basename)

### External (third-party)

- none

### Standard library

- `__future__` (lines 3)
- `io` (lines 5)
- `pathlib` (lines 10)
- `tempfile` (lines 6)
- `time` (lines 7)
- `unittest` (lines 8)
- `zipfile` (lines 9)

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

- `OPF_NS`
- `XHTML`

## Classes and functions

- **function `para_chapter`** [L20-24]: `def para_chapter(title, count)`
- **function `build_epub`** [L27-50]: `def build_epub(chapters, spine=True, extra_manifest='', ncx=None, nav=None, encryption=None)` - chapters: list of (name, xhtml str). Returns bytes of a synthetic EPUB.
- **function `three_chapters`** [L53-56]: `def three_chapters()`
- **function `texts`** [L59-60]: `def texts(document)`
- **class `EpubDiagnosisTests(unittest.TestCase)`** [L63-143]
- **test `EpubDiagnosisTests.test_ncx_fallback_order_and_warning`** [L64-72]: `def test_ncx_fallback_order_and_warning(self)`
- **test `EpubDiagnosisTests.test_nav_fallback`** [L74-80]: `def test_nav_fallback(self)`
- **test `EpubDiagnosisTests.test_manifest_fallback`** [L82-85]: `def test_manifest_fallback(self)`
- **test `EpubDiagnosisTests.test_normal_spine_has_no_warning`** [L87-88]: `def test_normal_spine_has_no_warning(self)`
- **test `EpubDiagnosisTests.test_empty_spine_no_content`** [L90-93]: `def test_empty_spine_no_content(self)`
- **test `EpubDiagnosisTests.test_all_empty_chapter_files`** [L95-100]: `def test_all_empty_chapter_files(self)`
- **test `EpubDiagnosisTests.test_all_empty_chapter_files_hebrew_message`** [L102-108]: `def test_all_empty_chapter_files_hebrew_message(self)`
- **test `EpubDiagnosisTests.test_some_empty_chapters_are_skipped`** [L110-114]: `def test_some_empty_chapters_are_skipped(self)`
- **test `EpubDiagnosisTests.test_image_only_is_no_text`** [L116-119]: `def test_image_only_is_no_text(self)`
- **test `EpubDiagnosisTests.test_drm_still_rejected`** [L121-129]: `def test_drm_still_rejected(self)`
- **test `EpubDiagnosisTests.test_bad_spine_item_code`** [L131-143]: `def test_bad_spine_item_code(self)`
- **function `structure_for`** [L146-150]: `def structure_for(chapters)`
- **function `big`** [L153-154]: `def big(title, n=30)`
- **class `ChapterGroupTests(unittest.TestCase)`** [L157-232]
- **method `ChapterGroupTests.check_partition`** [L158-161]: `def check_partition(self, structure, groups)`
- **test `ChapterGroupTests.test_one_group_per_spine_document`** [L163-169]: `def test_one_group_per_spine_document(self)`
- **test `ChapterGroupTests.test_tiny_documents_merge_forward_and_backward`** [L171-177]: `def test_tiny_documents_merge_forward_and_backward(self)`
- **test `ChapterGroupTests.test_deterministic_and_method_delegates`** [L179-184]: `def test_deterministic_and_method_delegates(self)`
- **test `ChapterGroupTests.test_all_tiny_single_group`** [L186-188]: `def test_all_tiny_single_group(self)`
- **test `ChapterGroupTests.test_pdf_like_flat_structure_single_group`** [L190-199]: `def test_pdf_like_flat_structure_single_group(self)`
- **test `ChapterGroupTests.test_running_headers_and_contents_lines_are_not_chapters`** [L201-216]: `def test_running_headers_and_contents_lines_are_not_chapters(self)`
- **test `ChapterGroupTests.test_chapter_nodes_keep_existing_grouping`** [L218-232]: `def test_chapter_nodes_keep_existing_grouping(self)`
- **class `LongBookTests(unittest.TestCase)`** [L235-260]
- **test `LongBookTests.test_800k_chars_50_documents`** [L236-248]: `def test_800k_chars_50_documents(self)`
- **test `LongBookTests.test_unit_policy_none_identical_and_narrow_smaller`** [L250-260]: `def test_unit_policy_none_identical_and_narrow_smaller(self)`
- **class `LimitTests(unittest.TestCase)`** [L263-268]
- **test `LimitTests.test_constants_and_budget`** [L264-268]: `def test_constants_and_budget(self)`

