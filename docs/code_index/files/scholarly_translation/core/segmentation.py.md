# `scholarly_translation/core/segmentation.py`

- Source: [scholarly_translation/core/segmentation.py](../../../../../scholarly_translation/core/segmentation.py)
- Kind: python
- Lines: 446

## Module docstring

> Segmentation: turn a resolved source reading into versioned, source-linked
> translation units, plus a deterministic continuity check and revision tracking.
> Never decides translation, terminology or scholarly meaning.

## Imports

### Internal (repo files)

- `from .records import Document` -> [scholarly_translation/core/records.py](records.py.md) (line 10, via relative)
- `from .source_reading import StructureError, build_readings, fingerprint, integer, nonempty, require, sha, strings, validate_candidate, validate_decision` -> [scholarly_translation/core/source_reading.py](source_reading.py.md) (line 11, via relative)
- `from .store import deterministic_id` -> [scholarly_translation/core/store.py](store.py.md) (line 15, via relative)
- `from .document_structure import validate_structure_v2` -> [scholarly_translation/core/document_structure.py](document_structure.py.md) (line 423, via relative) (inside a function)
- `from .document_structure import build_structure_v2` -> [scholarly_translation/core/document_structure.py](document_structure.py.md) (line 435, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `__future__` (lines 5)
- `copy` (lines 7)
- `typing` (lines 8)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/__main__.py](../__main__.py.md) (line 283, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 335, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 377, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 624, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 756, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 920, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 977, import)
- [scholarly_translation/__main__.py](../__main__.py.md) (line 1047, import)
- [scholarly_translation/core/document_structure.py](document_structure.py.md) (line 19, import)
- [scholarly_translation/core/document_structure.py](document_structure.py.md) (line 947, import)
- [scholarly_translation/export/html.py](../export/html.py.md) (line 28, import)
- [scholarly_translation/export/pdf.py](../export/pdf.py.md) (line 36, import)
- [scholarly_translation/review/human_review.py](../review/human_review.py.md) (line 22, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 24, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 50, import)
- [scholarly_translation/translate/glossary.py](../translate/glossary.py.md) (line 11, import)
- [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 34, import)
- [scholarly_translation/translate/translation_memory.py](../translate/translation_memory.py.md) (line 10, import)
- [scholarly_translation/translate/translation_memory.py](../translate/translation_memory.py.md) (line 67, import)
- [scholarly_translation/ui/ui_decisions.py](../ui/ui_decisions.py.md) (line 6, import)
- [tests/_long_docs_synth.py](../../tests/_long_docs_synth.py.md) (line 4, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 29, import)
- [tests/core/test_document_state.py](../../tests/core/test_document_state.py.md) (line 20, import)
- [tests/core/test_structure.py](../../tests/core/test_structure.py.md) (line 15, import)
- [tests/core/test_structure_v2.py](../../tests/core/test_structure_v2.py.md) (line 11, import)
- [tests/export/test_export_epub.py](../../tests/export/test_export_epub.py.md) (line 13, import)
- [tests/export/test_export_pdf.py](../../tests/export/test_export_pdf.py.md) (line 15, import)
- [tests/review/test_human_review.py](../../tests/review/test_human_review.py.md) (line 22, import)
- [tests/review/test_semantic_review.py](../../tests/review/test_semantic_review.py.md) (line 22, import)
- [tests/sources/test_epub_extract.py](../../tests/sources/test_epub_extract.py.md) (line 21, import)
- [tests/translate/test_context_strategy.py](../../tests/translate/test_context_strategy.py.md) (line 22, import)
- [tests/translate/test_terminology.py](../../tests/translate/test_terminology.py.md) (line 17, import)
- [tests/translate/test_translation.py](../../tests/translate/test_translation.py.md) (line 28, import)
- [tests/ui/test_ui_decisions.py](../../tests/ui/test_ui_decisions.py.md) (line 14, import)

## Top-level constants

- `SCHEMA_VERSION`
- `STAGE`
- `_READING_FIELDS`
- `_UNIT_FIELDS`

## Classes and functions

- **function `_default_line_spans`** [L31-41]: `def _default_line_spans(text: str) -> list`
- **function `_validate_boundaries`** [L44-64]: `def _validate_boundaries(text: str, boundary_list) -> list`
- **function `_intersecting_anchors`** [L67-68]: `def _intersecting_anchors(anchors: list, start: int, end: int) -> list`
- **function `_build_units_for_reading`** [L71-113]: `def _build_units_for_reading(reading: dict, boundary_spans: Optional[list], previous_units: Optional[list], document_warnings: list) -> list`
- **function `check_continuity`** [L116-160]: `def check_continuity(reading: dict, units: list) -> list` - Deterministic typed findings: gaps, overlaps, duplicate coverage, mismatched
- **function `_validate_previous_structure`** [L163-171]: `def _validate_previous_structure(previous: Optional[dict], document: Document) -> Optional[dict]`
- **function `_build_structure_v1`** [L174-272]: `def _build_structure_v1(document: Document, ocr_bundle=None, decisions=None, boundaries=None, previous=None) -> dict`
- **function `_selected`** [L276-280]: `def _selected(reading)`
- **function `_validate_reading`** [L283-317]: `def _validate_reading(r, document_id, pdf_hash)`
- **function `_validate_snapshot`** [L320-357]: `def _validate_snapshot(readings, units, continuity, data)`
- **function `_validate_structure_v1`** [L360-413]: `def _validate_structure_v1(data)` - Validate current and historical snapshots with the same evidence checks.
- **function `validate_structure`** [L416-424]: `def validate_structure(data)` - Validate either a historical line-oriented schema-1 artifact or the
- **function `build_structure`** [L427-446]: `def build_structure(document: Document, ocr_bundle=None, decisions=None, boundaries=None, previous=None, unit_policy=None) -> dict` - Build logical nodes and semantic units (schema 2).

