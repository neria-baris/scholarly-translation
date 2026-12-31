# `tests/learning/test_learning_export.py`

- Source: [tests/learning/test_learning_export.py](../../../../../tests/learning/test_learning_export.py)
- Kind: python
- Lines: 291

## Module docstring

> Offline learning export fidelity/coverage checks without model or network.

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.contracts import DEFAULT_LEVELS, LearningError, fingerprint, new_learner, prepared_hash, source_hash` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 8, via unique basename)
- `from scholarly_translation.learning.export import export_learning_book` -> [scholarly_translation/learning/export.py](../../scholarly_translation/learning/export.py.md) (line 12, via unique basename)
- `from scholarly_translation.learning.generation import build_chapter_recap` -> [scholarly_translation/learning/generation.py](../../scholarly_translation/learning/generation.py.md) (line 13, via unique basename)
- `from scholarly_translation.learning.planner import plan_book` -> [scholarly_translation/learning/planner.py](../../scholarly_translation/learning/planner.py.md) (line 14, via unique basename)
- `from scholarly_translation.learning.vocabulary import proposal_item` -> [scholarly_translation/learning/vocabulary.py](../../scholarly_translation/learning/vocabulary.py.md) (line 15, via unique basename)
- `from scholarly_translation.learning.export import _recap` -> [scholarly_translation/learning/export.py](../../scholarly_translation/learning/export.py.md) (line 175, via unique basename) (inside a function)

### External (third-party)

- `tests` (lines 16)

### Standard library

- `copy` (lines 2)
- `io` (lines 3)
- `unittest` (lines 4)
- `xml` (lines 5)
- `zipfile` (lines 6)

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

- `EPUB_TYPE`
- `FORMS`
- `NS`

## Classes and functions

- **function `records`** [L25-94]: `def records(language='fr', *, dynamic=False, long=False, policy='learning-policy@3')`
- **function `refresh_chunk`** [L97-101]: `def refresh_chunk(chunk)`
- **function `refresh_prepared`** [L104-105]: `def refresh_prepared(args)`
- **class `LearningExportTests(unittest.TestCase)`** [L108-287]
- **method `LearningExportTests.assert_code`** [L109-112]: `def assert_code(self, code, args, **options)`
- **test `LearningExportTests.test_epub_structure_navigation_xml_notes_and_determinism`** [L114-148]: `def test_epub_structure_navigation_xml_notes_and_determinism(self)`
- **test `LearningExportTests.test_exact_long_units_and_unicode_preserved_with_no_adjacent_glosses`** [L150-172]: `def test_exact_long_units_and_unicode_preserved_with_no_adjacent_glosses(self)`
- **test `LearningExportTests.test_a_preparation_note_shared_by_passages_is_written_once`** [L174-178]: `def test_a_preparation_note_shared_by_passages_is_written_once(self)`
- **test `LearningExportTests.test_all_languages_dynamic_definitions_and_actual_examples`** [L180-195]: `def test_all_languages_dynamic_definitions_and_actual_examples(self)`
- **test `LearningExportTests.test_format_and_options_strict_and_incomplete_sessions_refused`** [L197-209]: `def test_format_and_options_strict_and_incomplete_sessions_refused(self)`
- **test `LearningExportTests.test_missing_duplicate_reordered_or_changed_source_units_refused`** [L211-225]: `def test_missing_duplicate_reordered_or_changed_source_units_refused(self)`
- **test `LearningExportTests.test_hashes_examples_definitions_and_source_spans_refused`** [L227-242]: `def test_hashes_examples_definitions_and_source_spans_refused(self)`
- **test `LearningExportTests.test_xml_forbidden_controls_and_surrogates_never_silently_dropped`** [L244-248]: `def test_xml_forbidden_controls_and_surrogates_never_silently_dropped(self)`
- **test `LearningExportTests.test_malformed_prepared_fields_fail_explicitly`** [L250-255]: `def test_malformed_prepared_fields_fail_explicitly(self)`
- **test `LearningExportTests.test_html_links_have_unique_ids_and_preserve_all_prepared_labels`** [L257-277]: `def test_html_links_have_unique_ids_and_preserve_all_prepared_labels(self)`
- **test `LearningExportTests.test_legacy_policy_chunks_without_language_keep_pinned_direction`** [L279-287]: `def test_legacy_policy_chunks_without_language_keep_pinned_direction(self)`

