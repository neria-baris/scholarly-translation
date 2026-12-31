# `tests/review/test_semantic_review.py`

- Source: [tests/review/test_semantic_review.py](../../../../../tests/review/test_semantic_review.py)
- Kind: python
- Lines: 49

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.review.semantic_review import detect_risk_triggers` -> [scholarly_translation/review/semantic_review.py](../../scholarly_translation/review/semantic_review.py.md) (line 3, via unique basename)

### External (third-party)

- none

### Standard library

- `unittest` (lines 1)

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

- none

## Classes and functions

- **class `TriggerTests(unittest.TestCase)`** [L6-45]
- **method `TriggerTests.tokens`** [L7-9]: `def tokens(self, text, language, kind, **kw)`
- **test `TriggerTests.test_contracted_and_other_negations`** [L11-15]: `def test_contracted_and_other_negations(self)`
- **test `TriggerTests.test_the_end_of_a_number_is_no_footnote_mark`** [L17-18]: `def test_the_end_of_a_number_is_no_footnote_mark(self)`
- **test `TriggerTests.test_plain_sentence_has_no_flag`** [L20-22]: `def test_plain_sentence_has_no_flag(self)`
- **test `TriggerTests.test_negation_and_quantifier_in_one_unit`** [L24-27]: `def test_negation_and_quantifier_in_one_unit(self)`
- **test `TriggerTests.test_japanese_unit_is_flagged_as_context_dependent`** [L29-30]: `def test_japanese_unit_is_flagged_as_context_dependent(self)`
- **test `TriggerTests.test_a_finding_without_a_place_in_the_source_is_a_flag_too`** [L32-36]: `def test_a_finding_without_a_place_in_the_source_is_a_flag_too(self)`
- **test `TriggerTests.test_ocr_warning_and_draft_findings_become_flags`** [L38-45]: `def test_ocr_warning_and_draft_findings_become_flags(self)`

