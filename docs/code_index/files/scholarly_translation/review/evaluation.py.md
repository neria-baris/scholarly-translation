# `scholarly_translation/review/evaluation.py`

- Source: [scholarly_translation/review/evaluation.py](../../../../../scholarly_translation/review/evaluation.py)
- Kind: python
- Lines: 496

## Module docstring

> Gate 10: offline evidence-based quality pilot manifest validator and report.

## Imports

### Internal (repo files)

- `from ..core.source_reading import fingerprint, text_hash` -> [scholarly_translation/core/source_reading.py](../core/source_reading.py.md) (line 16, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 11)
- `math` (lines 13)
- `re` (lines 14)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/__main__.py](../__main__.py.md) (line 1109, import)
- [tests/review/test_evaluation.py](../../tests/review/test_evaluation.py.md) (line 7, import)

## Top-level constants

- `ANNOTATION_FIELDS`
- `APPROVAL_FIELDS`
- `ARM_FIELDS`
- `ERROR_TYPES`
- `EXPERT_REVIEW_FIELDS`
- `LANGUAGES`
- `MANIFEST_FIELDS`
- `MIN_PER_LANGUAGE_SEGMENTS`
- `MIN_TOTAL_SEGMENTS`
- `OCR_LEVELS`
- `REPORT_STAGE`
- `SCHEMA_VERSION`
- `SEVERITIES`
- `STAGE`
- `UNIT_FIELDS`
- `VERDICTS`

## Classes and functions

- **class `EvaluationError(ValueError)`** [L54-55] - Invalid pilot manifest input; messages contain no private source/reference text.
- **function `_require`** [L58-60]: `def _require(condition, message)`
- **function `_nonempty`** [L63-64]: `def _nonempty(value)`
- **function `_finite`** [L67-68]: `def _finite(value)`
- **function `_nonneg`** [L71-72]: `def _nonneg(value)`
- **function `_positive`** [L75-76]: `def _positive(value)`
- **function `_integer`** [L79-80]: `def _integer(value, minimum=0)`
- **function `_validate_approval`** [L83-88]: `def _validate_approval(approval, text, field_name)`
- **function `_validate_annotation`** [L91-109]: `def _validate_annotation(annotation, unit, seen_annotation_ids)`
- **function `_validate_arm`** [L112-146]: `def _validate_arm(arm, unit, seen_annotation_ids)`
- **function `_validate_unit`** [L149-188]: `def _validate_unit(unit, seen_unit_ids, seen_annotation_ids)`
- **function `validate_manifest`** [L191-217]: `def validate_manifest(manifest: dict) -> None` - Strictly validate a schema-1 pilot manifest; raises `EvaluationError` on any defect.
- **function `_percentile`** [L220-231]: `def _percentile(values, pct)`
- **function `_arm_pair`** [L234-240]: `def _arm_pair(unit, fixed_keys, varying_key)` - True if `unit` has two arms sharing `fixed_keys` but differing on `varying_key`.
- **function `_critical_count`** [L243-249]: `def _critical_count(arm)`
- **function `_paired_comparisons`** [L252-275]: `def _paired_comparisons(units, kind, fixed_keys, varying_key)`
- **function `_empty_arm_metrics`** [L278-287]: `def _empty_arm_metrics()`
- **function `_accumulate_arm_metrics`** [L290-335]: `def _accumulate_arm_metrics(pairs)` - Compute one metrics block from a list of (unit, arm) pairs sharing an arm_id (optionally one language).
- **function `build_report`** [L338-496]: `def build_report(manifest: dict) -> dict` - Validate `manifest` and compute a deterministic schema-1 `pilot-report@1`.

