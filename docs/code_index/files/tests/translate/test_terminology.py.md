# `tests/translate/test_terminology.py`

- Source: [tests/translate/test_terminology.py](../../../../../tests/translate/test_terminology.py)
- Kind: python
- Lines: 534

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation import __main__` -> [scholarly_translation/__main__.py](../../scholarly_translation/__main__.py.md) (line 11, via unique basename)
- `from scholarly_translation.translate.glossary import GlossaryError, new_store, propose_rule, resolve_applicable, review_rule, validate_glossary` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 12, via unique basename)
- `from scholarly_translation.sources.pdf_extract import extract_pdf` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 16, via unique basename)
- `from scholarly_translation.core.segmentation import build_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 17, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 18, via unique basename)
- `from scholarly_translation.core.source_reading import fingerprint` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 19, via unique basename)
- `from scholarly_translation.translate.translation_memory import MemoryError, lookup, new_store, remember, validate_memory` -> [scholarly_translation/translate/translation_memory.py](../../scholarly_translation/translate/translation_memory.py.md) (line 20, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 47, via unique basename) (inside a function)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 293, via unique basename) (inside a function)

### External (third-party)

- `reportlab` (lines 8, 9)

### Standard library

- `copy` (lines 1, 3)
- `json` (lines 2)
- `pathlib` (lines 6)
- `tempfile` (lines 4)
- `unittest` (lines 5)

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

- **function `_build_fixture_pdf`** [L25-32]: `def _build_fixture_pdf(path) -> None`
- **function `_human_decision`** [L35-39]: `def _human_decision(candidate, reason='verified against page image') -> dict`
- **function `_build_structure`** [L42-55]: `def _build_structure(tmp_path)`
- **class `GlossaryProposalAndReviewTests(unittest.TestCase)`** [L58-184]
- **method `GlossaryProposalAndReviewTests.setUp`** [L59-64]: `def setUp(self)`
- **method `GlossaryProposalAndReviewTests.tearDown`** [L66-67]: `def tearDown(self)`
- **test `GlossaryProposalAndReviewTests.test_propose_is_not_effective_until_approved`** [L69-83]: `def test_propose_is_not_effective_until_approved(self)`
- **test `GlossaryProposalAndReviewTests.test_human_approval_makes_rule_applicable_and_effective`** [L85-103]: `def test_human_approval_makes_rule_applicable_and_effective(self)`
- **test `GlossaryProposalAndReviewTests.test_model_actor_cannot_approve`** [L105-115]: `def test_model_actor_cannot_approve(self)`
- **test `GlossaryProposalAndReviewTests.test_stale_expected_fingerprint_rejected`** [L117-131]: `def test_stale_expected_fingerprint_rejected(self)`
- **test `GlossaryProposalAndReviewTests.test_persisted_review_history_rejects_reordering_and_tampering`** [L133-152]: `def test_persisted_review_history_rejects_reordering_and_tampering(self)`
- **test `GlossaryProposalAndReviewTests.test_conflicting_approved_targets_need_human`** [L154-175]: `def test_conflicting_approved_targets_need_human(self)`
- **test `GlossaryProposalAndReviewTests.test_invalid_span_rejected`** [L177-180]: `def test_invalid_span_rejected(self)`
- **test `GlossaryProposalAndReviewTests.test_unresolved_unit_rejected`** [L182-184]: `def test_unresolved_unit_rejected(self)`
- **class `TranslationMemoryTests(unittest.TestCase)`** [L187-283]
- **method `TranslationMemoryTests.setUp`** [L188-199]: `def setUp(self)`
- **method `TranslationMemoryTests.tearDown`** [L201-202]: `def tearDown(self)`
- **test `TranslationMemoryTests.test_exact_reuse_after_human_approved_memory`** [L204-210]: `def test_exact_reuse_after_human_approved_memory(self)`
- **test `TranslationMemoryTests.test_same_source_and_policy_cannot_hold_conflicting_approved_targets`** [L212-217]: `def test_same_source_and_policy_cannot_hold_conflicting_approved_targets(self)`
- **test `TranslationMemoryTests.test_miss_without_prior_entry`** [L219-221]: `def test_miss_without_prior_entry(self)`
- **test `TranslationMemoryTests.test_revised_approved_rule_makes_reuse_stale`** [L223-233]: `def test_revised_approved_rule_makes_reuse_stale(self)`
- **test `TranslationMemoryTests.test_unrelated_proposal_and_scoped_rule_revision_preserve_other_unit`** [L235-262]: `def test_unrelated_proposal_and_scoped_rule_revision_preserve_other_unit(self)`
- **test `TranslationMemoryTests.test_model_actor_cannot_remember`** [L264-267]: `def test_model_actor_cannot_remember(self)`
- **test `TranslationMemoryTests.test_needs_human_resolution_cannot_be_remembered`** [L269-283]: `def test_needs_human_resolution_cannot_be_remembered(self)`
- **class `TerminologyCliTests(unittest.TestCase)`** [L286-394]
- **test `TerminologyCliTests.test_cli_refuses_to_overwrite_source_pdf`** [L287-304]: `def test_cli_refuses_to_overwrite_source_pdf(self)`
- **test `TerminologyCliTests.test_cli_propose_review_remember_resolve_round_trip`** [L306-376]: `def test_cli_propose_review_remember_resolve_round_trip(self)`
- **test `TerminologyCliTests.test_cli_rejects_invalid_action_without_traceback`** [L378-394]: `def test_cli_rejects_invalid_action_without_traceback(self)`
- **class `TerminologyContractRegressionTests(unittest.TestCase)`** [L397-530]
- **method `TerminologyContractRegressionTests.setUp`** [L398-411]: `def setUp(self)`
- **method `TerminologyContractRegressionTests._remember`** [L413-415]: `def _remember(self, structure, uid, glossary)`
- **test `TerminologyContractRegressionTests.test_source_context_history_and_aliasing`** [L417-437]: `def test_source_context_history_and_aliasing(self)`
- **test `TerminologyContractRegressionTests.test_malformed_stores_and_invalid_proposal_rejected`** [L439-454]: `def test_malformed_stores_and_invalid_proposal_rejected(self)`
- **test `TerminologyContractRegressionTests.test_scope_change_stales_only_dependent_memory`** [L456-468]: `def test_scope_change_stales_only_dependent_memory(self)`
- **test `TerminologyContractRegressionTests.test_review_metadata_and_external_view_change_do_not_invalidate`** [L470-483]: `def test_review_metadata_and_external_view_change_do_not_invalidate(self)`
- **test `TerminologyContractRegressionTests.test_boundary_round_trip_invalidates_old_unit_version_approval`** [L485-498]: `def test_boundary_round_trip_invalidates_old_unit_version_approval(self)`
- **test `TerminologyContractRegressionTests.test_malformed_policy_and_memory_source_binding_rejected`** [L500-513]: `def test_malformed_policy_and_memory_source_binding_rejected(self)`
- **test `TerminologyContractRegressionTests.test_other_language_and_document_policy_does_not_invalidate`** [L515-530]: `def test_other_language_and_document_policy_does_not_invalidate(self)`

