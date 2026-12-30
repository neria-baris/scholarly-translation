# `tests/learning/test_learning_cumulative.py`

- Source: [tests/learning/test_learning_cumulative.py](../../../../../tests/learning/test_learning_cumulative.py)
- Kind: python
- Lines: 195

## Module docstring

> Cumulative learning invariants, exercised offline with accepted edit fixtures.

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.contracts import LearningError, new_learner, source_hash, validate_catalog` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 11, via unique basename)
- `from scholarly_translation.learning.catalog import load_catalog` -> [scholarly_translation/learning/catalog.py](../../scholarly_translation/learning/catalog.py.md) (line 14, via unique basename)
- `from scholarly_translation.learning.generation import build_request, parse_response` -> [scholarly_translation/learning/generation.py](../../scholarly_translation/learning/generation.py.md) (line 15, via unique basename)
- `from scholarly_translation.learning.planner import plan_book, replan_chunk` -> [scholarly_translation/learning/planner.py](../../scholarly_translation/learning/planner.py.md) (line 16, via unique basename)
- `from scholarly_translation.learning.service import LearningService` -> [scholarly_translation/learning/service.py](../../scholarly_translation/learning/service.py.md) (line 18, via unique basename)

### External (third-party)

- `tests` (lines 20)

### Standard library

- `copy` (lines 2)
- `dataclasses` (lines 3)
- `json` (lines 4)
- `math` (lines 5)
- `pathlib` (lines 7)
- `re` (lines 6)
- `tempfile` (lines 8)
- `unittest` (lines 9)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from learning.test_learning_generation import catalog, plan, valid_payload` (line 17): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_generation.py`
- `from learning.test_learning_integration import source, configuration, Adapter, is_lesson` (line 19): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_integration.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- none

## Classes and functions

- **class `CumulativePlanningTests(unittest.TestCase)`** [L23-75]
- **test `CumulativePlanningTests.test_all_relevant_known_items_survive_beyond_new_quota`** [L24-45]: `def test_all_relevant_known_items_survive_beyond_new_quota(self)`
- **test `CumulativePlanningTests.test_catalog_extensions_have_no_500_item_ceiling`** [L47-59]: `def test_catalog_extensions_have_no_500_item_ceiling(self)`
- **test `CumulativePlanningTests.test_known_density_can_grow_but_new_density_is_still_bounded`** [L61-75]: `def test_known_density_can_grow_but_new_density_is_still_bounded(self)`
- **class `CumulativeServiceTests(unittest.TestCase)`** [L78-191]
- **method `CumulativeServiceTests.setUp`** [L79-84]: `def setUp(self)`
- **method `CumulativeServiceTests.prepare`** [L86-87]: `def prepare(self)`
- **test `CumulativeServiceTests.test_repeated_accepted_occurrences_drive_later_chapters_and_next_book`** [L89-126]: `def test_repeated_accepted_occurrences_drive_later_chapters_and_next_book(self)`
- **test `CumulativeServiceTests.test_prepared_unread_is_not_displayed_as_encountered`** [L128-147]: `def test_prepared_unread_is_not_displayed_as_encountered(self)`
- **test `CumulativeServiceTests.test_reader_uses_context_even_for_legacy_support`** [L149-162]: `def test_reader_uses_context_even_for_legacy_support(self)`
- **test `CumulativeServiceTests.test_inactive_catalog_upgrade_preserves_history_and_legacy_catalog`** [L164-176]: `def test_inactive_catalog_upgrade_preserves_history_and_legacy_catalog(self)`
- **test `CumulativeServiceTests.test_click_gloss_is_display_only_and_requires_boolean_opt_in`** [L178-191]: `def test_click_gloss_is_display_only_and_requires_boolean_opt_in(self)`

