# `tests/translate/test_terminology.py`

- Source: [tests/translate/test_terminology.py](../../../../../tests/translate/test_terminology.py)
- Kind: python
- Lines: 303

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.translate.glossary import GlossaryError, new_store, propose_rule, resolve_applicable, review_rule, validate_glossary` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 9, via unique basename)
- `from scholarly_translation.sources.pdf_extract import extract_pdf` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 13, via unique basename)
- `from scholarly_translation.core.segmentation import build_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 14, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 15, via unique basename)
- `from scholarly_translation.core.source_reading import fingerprint` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 16, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 41, via unique basename) (inside a function)

### External (third-party)

- `reportlab` (lines 6, 7)

### Standard library

- `copy` (lines 1)
- `pathlib` (lines 4)
- `tempfile` (lines 2)
- `unittest` (lines 3)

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

- **function `_build_fixture_pdf`** [L19-26]: `def _build_fixture_pdf(path) -> None`
- **function `_human_decision`** [L29-33]: `def _human_decision(candidate, reason='verified against page image') -> dict`
- **function `_build_structure`** [L36-49]: `def _build_structure(tmp_path)`
- **class `GlossaryProposalAndReviewTests(unittest.TestCase)`** [L52-202]
- **method `GlossaryProposalAndReviewTests.setUp`** [L53-58]: `def setUp(self)`
- **method `GlossaryProposalAndReviewTests.tearDown`** [L60-61]: `def tearDown(self)`
- **test `GlossaryProposalAndReviewTests.test_propose_is_not_effective_until_approved`** [L63-77]: `def test_propose_is_not_effective_until_approved(self)`
- **test `GlossaryProposalAndReviewTests.test_human_approval_makes_rule_applicable_and_effective`** [L79-97]: `def test_human_approval_makes_rule_applicable_and_effective(self)`
- **test `GlossaryProposalAndReviewTests.test_model_actor_cannot_approve`** [L99-109]: `def test_model_actor_cannot_approve(self)`
- **test `GlossaryProposalAndReviewTests.test_stale_expected_fingerprint_rejected`** [L111-125]: `def test_stale_expected_fingerprint_rejected(self)`
- **test `GlossaryProposalAndReviewTests.test_persisted_review_history_rejects_reordering_and_tampering`** [L127-146]: `def test_persisted_review_history_rejects_reordering_and_tampering(self)`
- **test `GlossaryProposalAndReviewTests.test_conflicting_approved_targets_need_human`** [L148-169]: `def test_conflicting_approved_targets_need_human(self)`
- **test `GlossaryProposalAndReviewTests.test_invalid_span_rejected`** [L171-174]: `def test_invalid_span_rejected(self)`
- **test `GlossaryProposalAndReviewTests.test_unresolved_unit_rejected`** [L176-178]: `def test_unresolved_unit_rejected(self)`
- **test `GlossaryProposalAndReviewTests.test_unrelated_proposal_and_scoped_rule_revision_preserve_other_unit`** [L180-202]: `def test_unrelated_proposal_and_scoped_rule_revision_preserve_other_unit(self)`
- **class `TerminologyContractRegressionTests(unittest.TestCase)`** [L205-299]
- **method `TerminologyContractRegressionTests.setUp`** [L206-219]: `def setUp(self)`
- **method `TerminologyContractRegressionTests._policy`** [L221-222]: `def _policy(self, glossary, structure, uid)`
- **test `TerminologyContractRegressionTests.test_source_context_history_and_aliasing`** [L224-244]: `def test_source_context_history_and_aliasing(self)`
- **test `TerminologyContractRegressionTests.test_malformed_stores_and_invalid_proposal_rejected`** [L246-257]: `def test_malformed_stores_and_invalid_proposal_rejected(self)`
- **test `TerminologyContractRegressionTests.test_scope_change_changes_only_the_dependent_policy`** [L259-267]: `def test_scope_change_changes_only_the_dependent_policy(self)`
- **test `TerminologyContractRegressionTests.test_review_metadata_change_keeps_the_policy`** [L269-274]: `def test_review_metadata_change_keeps_the_policy(self)`
- **test `TerminologyContractRegressionTests.test_boundary_round_trip_raises_the_unit_version`** [L276-284]: `def test_boundary_round_trip_raises_the_unit_version(self)`
- **test `TerminologyContractRegressionTests.test_other_language_and_document_policy_does_not_invalidate`** [L286-299]: `def test_other_language_and_document_policy_does_not_invalidate(self)`

