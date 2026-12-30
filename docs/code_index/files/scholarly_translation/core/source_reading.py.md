# `scholarly_translation/core/source_reading.py`

- Source: [scholarly_translation/core/source_reading.py](../../../../../scholarly_translation/core/source_reading.py)
- Kind: python
- Lines: 323

## Module docstring

> Pure evidence validation and explicit human source selection.

## Imports

### Internal (repo files)

- `from .records import Document` -> [scholarly_translation/core/records.py](records.py.md) (line 15, via relative)
- `from .store import deterministic_id` -> [scholarly_translation/core/store.py](store.py.md) (line 16, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 6)
- `copy` (lines 9)
- `hashlib` (lines 8)
- `json` (lines 10)
- `math` (lines 11)
- `re` (lines 12)
- `urllib` (lines 13)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/__main__.py](../__main__.py.md) (line 255, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 284, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 336, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 378, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 625, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 763, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 921, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 978, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 1016, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 1048, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 1110, import)
- [scholarly_translation/budget/runtime_controls.py](../budget/runtime_controls.py.md) (line 20, import)
- [scholarly_translation/core/document_state.py](document_state.py.md) (line 25, import)
- [scholarly_translation/core/document_structure.py](document_structure.py.md) (line 22, import)
- [scholarly_translation/core/segmentation.py](segmentation.py.md) (line 10, import)
- [scholarly_translation/core/work_journal.py](work_journal.py.md) (line 27, import)
- [scholarly_translation/export/html.py](../export/html.py.md) (line 29, import)
- [scholarly_translation/export/pdf.py](../export/pdf.py.md) (line 35, import)
- [scholarly_translation/review/evaluation.py](../review/evaluation.py.md) (line 16, import)
- [scholarly_translation/review/human_review.py](../review/human_review.py.md) (line 30, import)
- [scholarly_translation/review/review_qa.py](../review/review_qa.py.md) (line 36, import)
- [scholarly_translation/review/review_salvage.py](../review/review_salvage.py.md) (line 18, import)
- [scholarly_translation/review/semantic_review.py](../review/semantic_review.py.md) (line 34, import)
- [scholarly_translation/sources/scanned_ocr.py](../sources/scanned_ocr.py.md) (line 28, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 32, import)
- [scholarly_translation/translate/context_strategy.py](../translate/context_strategy.py.md) (line 31, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 50, import)
- [scholarly_translation/translate/glossary.py](../translate/glossary.py.md) (line 12, import)
- [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 35, import)
- [scholarly_translation/translate/translation_memory.py](../translate/translation_memory.py.md) (line 11, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 16, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 34, import)
- [tests/core/test_document_state.py](../../tests/core/test_document_state.py.md) (line 21, import)
- [tests/core/test_structure.py](../../tests/core/test_structure.py.md) (line 16, import)
- [tests/core/test_structure.py](../../tests/core/test_structure.py.md) (line 50, import)
- [tests/core/test_structure.py](../../tests/core/test_structure.py.md) (line 140, import)
- [tests/core/test_structure.py](../../tests/core/test_structure.py.md) (line 325, import)
- [tests/core/test_structure.py](../../tests/core/test_structure.py.md) (line 552, import)
- [tests/core/test_structure.py](../../tests/core/test_structure.py.md) (line 563, import)
- [tests/core/test_structure.py](../../tests/core/test_structure.py.md) (line 591, import)
- [tests/core/test_structure.py](../../tests/core/test_structure.py.md) (line 606, import)
- [tests/core/test_structure_v2.py](../../tests/core/test_structure_v2.py.md) (line 13, import)
- [tests/core/test_structure_v2.py](../../tests/core/test_structure_v2.py.md) (line 27, import)
- [tests/core/test_structure_v2.py](../../tests/core/test_structure_v2.py.md) (line 103, import)
- [tests/core/test_structure_v2.py](../../tests/core/test_structure_v2.py.md) (line 382, import)
- [tests/export/test_export_epub.py](../../tests/export/test_export_epub.py.md) (line 16, import)
- [tests/export/test_export_pdf.py](../../tests/export/test_export_pdf.py.md) (line 15, import)
- [tests/review/test_evaluation.py](../../tests/review/test_evaluation.py.md) (line 14, import)
- [tests/review/test_human_review.py](../../tests/review/test_human_review.py.md) (line 26, import)
- [tests/review/test_semantic_review.py](../../tests/review/test_semantic_review.py.md) (line 29, import)
- [tests/sources/test_epub_extract.py](../../tests/sources/test_epub_extract.py.md) (line 22, import)
- [tests/sources/test_scanned_ocr.py](../../tests/sources/test_scanned_ocr.py.md) (line 28, import)
- [tests/translate/test_context_strategy.py](../../tests/translate/test_context_strategy.py.md) (line 23, import)
- [tests/translate/test_context_strategy.py](../../tests/translate/test_context_strategy.py.md) (line 344, import)
- [tests/translate/test_context_strategy.py](../../tests/translate/test_context_strategy.py.md) (line 494, import)
- [tests/translate/test_long_docs_planner.py](../../tests/translate/test_long_docs_planner.py.md) (line 21, import)
- [tests/translate/test_terminology.py](../../tests/translate/test_terminology.py.md) (line 18, import)
- [tests/translate/test_terminology.py](../../tests/translate/test_terminology.py.md) (line 19, import)
- [tests/translate/test_terminology.py](../../tests/translate/test_terminology.py.md) (line 47, import)
- [tests/translate/test_terminology.py](../../tests/translate/test_terminology.py.md) (line 293, import)
- [tests/translate/test_translation.py](../../tests/translate/test_translation.py.md) (line 29, import)

## Top-level constants

- `CANDIDATE_FIELDS`
- `DECISION_FIELDS`
- `OCR_VISION_STAGE`

## Classes and functions

- **class `StructureError(ValueError)`** [L19-20] - Invalid contract input; messages contain no private input values.
- **function `require`** [L23-25]: `def require(condition, message)`
- **function `integer`** [L28-29]: `def integer(value, minimum=1)`
- **function `nonempty`** [L32-33]: `def nonempty(value)`
- **function `sha`** [L36-37]: `def sha(value)`
- **function `fingerprint`** [L40-46]: `def fingerprint(value)`
- **function `text_hash`** [L49-50]: `def text_hash(text)`
- **function `positive`** [L53-54]: `def positive(value)`
- **function `finite_number`** [L57-61]: `def finite_number(value)`
- **function `strings`** [L64-65]: `def strings(value)`
- **function `validate_image`** [L68-80]: `def validate_image(image, absent_allowed=False)`
- **function `validate_box`** [L83-88]: `def validate_box(box, width, height)`
- **function `validate_anchors`** [L91-142]: `def validate_anchors(text, anchors, origin, width, height, image)`
- **function `validate_candidate`** [L154-193]: `def validate_candidate(c)`
- **function `_candidate`** [L196-204]: `def _candidate(document, page, origin, text, anchors, warnings, image, error, provenance)`
- **function `_digital_candidate`** [L207-213]: `def _digital_candidate(document, page, document_hash)`
- **function `_digital_text_candidate`** [L216-226]: `def _digital_text_candidate(document, page, document_hash)` - Non-geometric EPUB source evidence: one 'block' anchor per discovered
- **function `validate_ocr_bundle`** [L229-271]: `def validate_ocr_bundle(document, bundle)` - Gate 3 consumer; validates declared evidence, never opens image files.
- **function `validate_decision`** [L277-281]: `def validate_decision(decision)`
- **function `build_readings`** [L284-323]: `def build_readings(document: Document, ocr_bundle=None, decisions=None, previous_readings=None)`

