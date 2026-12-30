# `tests/core/test_document_state.py`

- Source: [tests/core/test_document_state.py](../../../../../tests/core/test_document_state.py)
- Kind: python
- Lines: 368

## Module docstring

> Cross-chapter persistent translation state (Session D extension).

## Imports

### Internal (repo files)

- `from scholarly_translation.core import document_state` -> [scholarly_translation/core/document_state.py](../../scholarly_translation/core/document_state.py.md) (line 16, via unique basename)
- `from scholarly_translation.translate.glossary import new_store` -> [scholarly_translation/translate/glossary.py](../../scholarly_translation/translate/glossary.py.md) (line 17, via unique basename)
- `from scholarly_translation.models.config import ModelCapabilities` -> [scholarly_translation/models/config.py](../../scholarly_translation/models/config.py.md) (line 18, via unique basename)
- `from scholarly_translation.sources.pdf_extract import extract_pdf` -> [scholarly_translation/sources/pdf_extract.py](../../scholarly_translation/sources/pdf_extract.py.md) (line 19, via unique basename)
- `from scholarly_translation.core.segmentation import build_structure` -> [scholarly_translation/core/segmentation.py](../../scholarly_translation/core/segmentation.py.md) (line 20, via unique basename)
- `from scholarly_translation.core.source_reading import build_readings` -> [scholarly_translation/core/source_reading.py](../../scholarly_translation/core/source_reading.py.md) (line 21, via unique basename)
- `from scholarly_translation.translate.translation import TranslationRequestError, build_translation_request` -> [scholarly_translation/translate/translation.py](../../scholarly_translation/translate/translation.py.md) (line 22, via unique basename)
- `from scholarly_translation.translate.translation import run_translation` -> [scholarly_translation/translate/translation.py](../../scholarly_translation/translate/translation.py.md) (line 356, via unique basename) (inside a function)

### External (third-party)

- `reportlab` (lines 13, 14)

### Standard library

- `pathlib` (lines 11)
- `tempfile` (lines 9)
- `unittest` (lines 10)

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

- `CHAPTER_LINES`

## Classes and functions

- **function `_human_decision`** [L25-29]: `def _human_decision(candidate, reason='verified against page image') -> dict`
- **function `_single_page_structure`** [L32-48]: `def _single_page_structure(tmp_path, lines, unit_policy=None)`
- **function `_source_ref`** [L59-63]: `def _source_ref(structure, unit, document_id, chapter_node_id)`
- **class `DocumentStateShapeTests(unittest.TestCase)`** [L66-93]
- **test `DocumentStateShapeTests.test_new_store_is_empty_and_valid`** [L67-71]: `def test_new_store_is_empty_and_valid(self)`
- **test `DocumentStateShapeTests.test_bad_document_id_rejected`** [L73-75]: `def test_bad_document_id_rejected(self)`
- **test `DocumentStateShapeTests.test_propose_rejects_unsupported_category`** [L77-84]: `def test_propose_rejects_unsupported_category(self)`
- **test `DocumentStateShapeTests.test_propose_rejects_bad_certainty`** [L86-93]: `def test_propose_rejects_bad_certainty(self)`
- **class `CommitUpdateTests(unittest.TestCase)`** [L96-216]
- **method `CommitUpdateTests.setUp`** [L97-100]: `def setUp(self)`
- **test `CommitUpdateTests.test_commit_single_item_bumps_revision_and_version`** [L102-116]: `def test_commit_single_item_bumps_revision_and_version(self)`
- **test `CommitUpdateTests.test_model_derived_item_cannot_be_established`** [L118-127]: `def test_model_derived_item_cannot_be_established(self)`
- **test `CommitUpdateTests.test_model_derived_item_can_be_likely_or_unresolved`** [L129-138]: `def test_model_derived_item_can_be_likely_or_unresolved(self)`
- **test `CommitUpdateTests.test_updating_same_key_creates_new_version_not_a_new_item_id`** [L140-165]: `def test_updating_same_key_creates_new_version_not_a_new_item_id(self)`
- **test `CommitUpdateTests.test_contradiction_is_detected_and_blocks_silent_overwrite`** [L167-194]: `def test_contradiction_is_detected_and_blocks_silent_overwrite(self)`
- **test `CommitUpdateTests.test_source_reference_is_required_and_validated`** [L196-203]: `def test_source_reference_is_required_and_validated(self)`
- **test `CommitUpdateTests.test_commit_requires_at_least_one_candidate`** [L205-210]: `def test_commit_requires_at_least_one_candidate(self)`
- **test `CommitUpdateTests.test_store_stays_small_not_a_growing_story_bible`** [L212-216]: `def test_store_stays_small_not_a_growing_story_bible(self)`
- **class `TranslationIntegrationTests(unittest.TestCase)`** [L219-364] - document_state wired into build_translation_request's PERSISTENT
- **method `TranslationIntegrationTests.setUp`** [L223-233]: `def setUp(self)`
- **method `TranslationIntegrationTests.tearDown`** [L235-236]: `def tearDown(self)`
- **method `TranslationIntegrationTests._state_with_one_item`** [L238-251]: `def _state_with_one_item(self)`
- **test `TranslationIntegrationTests.test_no_document_state_is_unchanged_default`** [L253-260]: `def test_no_document_state_is_unchanged_default(self)`
- **test `TranslationIntegrationTests.test_document_state_appears_as_its_own_labelled_layer`** [L262-277]: `def test_document_state_appears_as_its_own_labelled_layer(self)`
- **test `TranslationIntegrationTests.test_document_state_must_belong_to_the_same_document`** [L279-285]: `def test_document_state_must_belong_to_the_same_document(self)`
- **test `TranslationIntegrationTests.test_provenance_records_document_state_version_and_fingerprint`** [L287-296]: `def test_provenance_records_document_state_version_and_fingerprint(self)`
- **test `TranslationIntegrationTests.test_cache_key_changes_when_document_state_changes_but_not_otherwise`** [L298-314]: `def test_cache_key_changes_when_document_state_changes_but_not_otherwise(self)`
- **test `TranslationIntegrationTests.test_later_state_revision_does_not_disturb_earlier_revisions_cache_key`** [L316-353]: `def test_later_state_revision_does_not_disturb_earlier_revisions_cache_key(self)` - A later persistent-state update must not retroactively change the
- **test `TranslationIntegrationTests.test_run_translation_round_trips_with_document_state`** [L355-364]: `def test_run_translation_round_trips_with_document_state(self)`

