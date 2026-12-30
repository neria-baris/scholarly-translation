# `tests/sources/test_epub_extract.py`

- Source: [tests/sources/test_epub_extract.py](../../../../../tests/sources/test_epub_extract.py)
- Kind: python
- Lines: 236

## Module docstring

> Tests for the "digital-text" EPUB source-evidence schema extension
> (audit/contracts/session_epub_digital_text_schema.md): epub_extract.py's
> Document/Page/Segment construction, source_reading.py's new "digital-text"
> candidate/anchor shape, document_structure.py building nodes directly from
> EPUB-encoded node_kind/node_level, and the end-to-end acceptance proof that
> translation.build_translation_request succeeds for an EPUB-derived unit.

## Imports

### Internal (repo files)

- `from scholarly_translation.core.document_structure import NODE_KINDS` -> [scholarly_translation/core/document_structure.py](../../scholarly_translation/core/document_structure.py.md) (line 17, via unique basename)
- `from scholarly_translation.sources.epub_extract import EpubExtractionError, extract_epub` -> [scholarly_translation/sources/epub_extract.py](../../scholarly_translation/sources/epub_extract.py.md) (line 18, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 19, via unique basename)
- `from scholarly_translation.core.records import Document, Page, Segment` -> [scholarly_translation/core/records.py](../../scholarly_translation/core/records.py.md) (line 20, via unique basename)
- `from scholarly_translation.core.segmentation import build_structure, validate_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 21, via unique basename)
- `from scholarly_translation.core.source_reading import StructureError, build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 22, via unique basename)
- `from scholarly_translation.core.store import deterministic_id` -> [scholarly_translation/core/store.py](../../scholarly_translation/core/store.py.md) (line 23, via unique basename)
- `from scholarly_translation.translate.translation import build_translation_request` -> [scholarly_translation/translate/translation.py](../../scholarly_translation/translate/translation.py.md) (line 24, via unique basename)

### External (third-party)

- none

### Standard library

- `__future__` (lines 8)
- `hashlib` (lines 10)
- `pathlib` (lines 13)
- `tempfile` (lines 11)
- `unittest` (lines 12)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from export.test_export_epub import make_epub` (line 15): `scholarly_translation/export/__init__.py`, `scholarly_translation/learning/export.py`, `tests/export/test_export_epub.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- none

## Classes and functions

- **function `_human_decision`** [L27-31]: `def _human_decision(candidate, reason='verified EPUB digital-text extraction') -> dict`
- **function `_decisions_for`** [L34-41]: `def _decisions_for(document)`
- **function `_build_epub_structure`** [L44-47]: `def _build_epub_structure(path, unit_policy=None)`
- **function `_synthetic_epub_document`** [L50-79]: `def _synthetic_epub_document(language, blocks)` - blocks: list of (text, node_kind, node_level) for a single chapter/page.
- **class `EpubExtractTests(unittest.TestCase)`** [L82-112]
- **method `EpubExtractTests.setUp`** [L83-87]: `def setUp(self)`
- **test `EpubExtractTests.test_extracted_document_is_schema3_epub_with_no_geometry`** [L89-101]: `def test_extracted_document_is_schema3_epub_with_no_geometry(self)`
- **test `EpubExtractTests.test_invalid_input_raises_local_error_without_page_content`** [L103-108]: `def test_invalid_input_raises_local_error_without_page_content(self)`
- **test `EpubExtractTests.test_empty_bytes_rejected`** [L110-112]: `def test_empty_bytes_rejected(self)`
- **class `DigitalTextCandidateShapeTests(unittest.TestCase)`** [L115-148]
- **method `DigitalTextCandidateShapeTests.setUp`** [L116-121]: `def setUp(self)`
- **test `DigitalTextCandidateShapeTests.test_candidate_origin_and_geometry_absence`** [L123-131]: `def test_candidate_origin_and_geometry_absence(self)`
- **test `DigitalTextCandidateShapeTests.test_anchor_shape_has_no_bbox_and_carries_node_kind_level`** [L133-144]: `def test_anchor_shape_has_no_bbox_and_carries_node_kind_level(self)`
- **test `DigitalTextCandidateShapeTests.test_ocr_bundle_rejected_for_epub_documents`** [L146-148]: `def test_ocr_bundle_rejected_for_epub_documents(self)`
- **class `EpubStructureNodeMappingTests(unittest.TestCase)`** [L151-182]
- **method `EpubStructureNodeMappingTests.setUp`** [L152-156]: `def setUp(self)`
- **test `EpubStructureNodeMappingTests.test_node_kinds_and_levels_match_fixture_tags_not_a_classify_line_guess`** [L158-171]: `def test_node_kinds_and_levels_match_fixture_tags_not_a_classify_line_guess(self)`
- **test `EpubStructureNodeMappingTests.test_units_and_unit_node_links_are_valid_schema2`** [L173-182]: `def test_units_and_unit_node_links_are_valid_schema2(self)`
- **class `InvalidNodeKindRejectionTests(unittest.TestCase)`** [L185-198]
- **test `InvalidNodeKindRejectionTests.test_unrecognized_node_kind_raises_structure_error_not_silently_accepted`** [L186-190]: `def test_unrecognized_node_kind_raises_structure_error_not_silently_accepted(self)`
- **test `InvalidNodeKindRejectionTests.test_valid_node_kinds_from_full_vocabulary_are_accepted`** [L192-198]: `def test_valid_node_kinds_from_full_vocabulary_are_accepted(self)`
- **class `TranslationRequestAcceptanceTests(unittest.TestCase)`** [L201-232] - The concrete proof that the original blocking error -- every reading
- **method `TranslationRequestAcceptanceTests.setUp`** [L206-210]: `def setUp(self)`
- **test `TranslationRequestAcceptanceTests.test_build_translation_request_succeeds_for_epub_derived_unit`** [L212-222]: `def test_build_translation_request_succeeds_for_epub_derived_unit(self)`
- **test `TranslationRequestAcceptanceTests.test_build_translation_request_succeeds_for_every_unit`** [L224-232]: `def test_build_translation_request_succeeds_for_every_unit(self)`

