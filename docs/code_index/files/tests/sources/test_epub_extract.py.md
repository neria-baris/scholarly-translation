# `tests/sources/test_epub_extract.py`

- Source: [tests/sources/test_epub_extract.py](../../../../../tests/sources/test_epub_extract.py)
- Kind: python
- Lines: 295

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
- `from scholarly_translation.sources.epub_archive import EpubArchiveError, parse_xml` -> [scholarly_translation/sources/epub_archive.py](../../scholarly_translation/sources/epub_archive.py.md) (line 158, via unique basename) (inside a function)

### External (third-party)

- `tests` (lines 119)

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
- **class `EpubTextBlockTests(unittest.TestCase)`** [L115-171] - Every piece of a chapter's text is extracted once, with its own kind.
- **method `EpubTextBlockTests._blocks`** [L118-124]: `def _blocks(self, body, head='', **options)`
- **test `EpubTextBlockTests.test_line_breaks_and_ruby`** [L126-129]: `def test_line_breaks_and_ruby(self)`
- **test `EpubTextBlockTests.test_text_outside_paragraph_tags`** [L131-136]: `def test_text_outside_paragraph_tags(self)`
- **test `EpubTextBlockTests.test_nested_blocks_are_taken_once`** [L138-143]: `def test_nested_blocks_are_taken_once(self)`
- **test `EpubTextBlockTests.test_the_old_walk_is_still_available`** [L145-148]: `def test_the_old_walk_is_still_available(self)`
- **test `EpubTextBlockTests.test_a_plain_doctype_and_html_entities_are_read`** [L150-155]: `def test_a_plain_doctype_and_html_entities_are_read(self)`
- **test `EpubTextBlockTests.test_declared_entities_are_rejected_in_every_encoding`** [L157-171]: `def test_declared_entities_are_rejected_in_every_encoding(self)`
- **class `DigitalTextCandidateShapeTests(unittest.TestCase)`** [L174-207]
- **method `DigitalTextCandidateShapeTests.setUp`** [L175-180]: `def setUp(self)`
- **test `DigitalTextCandidateShapeTests.test_candidate_origin_and_geometry_absence`** [L182-190]: `def test_candidate_origin_and_geometry_absence(self)`
- **test `DigitalTextCandidateShapeTests.test_anchor_shape_has_no_bbox_and_carries_node_kind_level`** [L192-203]: `def test_anchor_shape_has_no_bbox_and_carries_node_kind_level(self)`
- **test `DigitalTextCandidateShapeTests.test_ocr_bundle_rejected_for_epub_documents`** [L205-207]: `def test_ocr_bundle_rejected_for_epub_documents(self)`
- **class `EpubStructureNodeMappingTests(unittest.TestCase)`** [L210-241]
- **method `EpubStructureNodeMappingTests.setUp`** [L211-215]: `def setUp(self)`
- **test `EpubStructureNodeMappingTests.test_node_kinds_and_levels_match_fixture_tags_not_a_classify_line_guess`** [L217-230]: `def test_node_kinds_and_levels_match_fixture_tags_not_a_classify_line_guess(self)`
- **test `EpubStructureNodeMappingTests.test_units_and_unit_node_links_are_valid_schema2`** [L232-241]: `def test_units_and_unit_node_links_are_valid_schema2(self)`
- **class `InvalidNodeKindRejectionTests(unittest.TestCase)`** [L244-257]
- **test `InvalidNodeKindRejectionTests.test_unrecognized_node_kind_raises_structure_error_not_silently_accepted`** [L245-249]: `def test_unrecognized_node_kind_raises_structure_error_not_silently_accepted(self)`
- **test `InvalidNodeKindRejectionTests.test_valid_node_kinds_from_full_vocabulary_are_accepted`** [L251-257]: `def test_valid_node_kinds_from_full_vocabulary_are_accepted(self)`
- **class `TranslationRequestAcceptanceTests(unittest.TestCase)`** [L260-291] - The concrete proof that the original blocking error -- every reading
- **method `TranslationRequestAcceptanceTests.setUp`** [L265-269]: `def setUp(self)`
- **test `TranslationRequestAcceptanceTests.test_build_translation_request_succeeds_for_epub_derived_unit`** [L271-281]: `def test_build_translation_request_succeeds_for_epub_derived_unit(self)`
- **test `TranslationRequestAcceptanceTests.test_build_translation_request_succeeds_for_every_unit`** [L283-291]: `def test_build_translation_request_succeeds_for_every_unit(self)`

