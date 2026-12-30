# `tests/learning/test_learning_epub_preserve.py`

- Source: [tests/learning/test_learning_epub_preserve.py](../../../../../tests/learning/test_learning_epub_preserve.py)
- Kind: python
- Lines: 335

## Module docstring

> Asset/DOM fidelity and exact span checks for retained EPUB learning export.

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.contracts import DEFAULT_LEVELS, LearningError, fingerprint, new_learner, prepared_hash, source_hash, text_hash` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 9, via unique basename)
- `from scholarly_translation.learning.epub_preserve import build_preserved_epub` -> [scholarly_translation/learning/epub_preserve.py](../../scholarly_translation/learning/epub_preserve.py.md) (line 13, via unique basename)
- `from scholarly_translation.learning.generation import build_chapter_recap` -> [scholarly_translation/learning/generation.py](../../scholarly_translation/learning/generation.py.md) (line 14, via unique basename)
- `from scholarly_translation.learning.importer import import_hebrew_epub` -> [scholarly_translation/learning/importer.py](../../scholarly_translation/learning/importer.py.md) (line 15, via unique basename)
- `from scholarly_translation.learning.planner import plan_book` -> [scholarly_translation/learning/planner.py](../../scholarly_translation/learning/planner.py.md) (line 16, via unique basename)
- `from scholarly_translation.sources.epub_archive import MATH_OPEN` -> [scholarly_translation/sources/epub_archive.py](../../scholarly_translation/sources/epub_archive.py.md) (line 305, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `copy` (lines 2)
- `io` (lines 3)
- `re` (lines 4)
- `unittest` (lines 5)
- `xml` (lines 6)
- `zipfile` (lines 7)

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

- **function `epub`** [L24-57]: `def epub(body, *, version='3.0')`
- **function `records`** [L60-111]: `def records(raw, language='fr', source=None)`
- **function `chapter`** [L114-116]: `def chapter(payload)`
- **class `PreservedEpubTests(unittest.TestCase)`** [L119-331]
- **method `PreservedEpubTests.assert_code`** [L120-123]: `def assert_code(self, code, raw, args, **options)`
- **test `PreservedEpubTests.test_assets_original_layout_inline_media_links_and_comments_preserved`** [L125-157]: `def test_assets_original_layout_inline_media_links_and_comments_preserved(self)`
- **test `PreservedEpubTests.test_optional_notes_preserve_existing_anchor_and_avoid_nested_links`** [L159-178]: `def test_optional_notes_preserve_existing_anchor_and_avoid_nested_links(self)`
- **test `PreservedEpubTests.test_long_split_units_preserve_original_whitespace_exactly`** [L180-187]: `def test_long_split_units_preserve_original_whitespace_exactly(self)`
- **test `PreservedEpubTests.test_an_imported_book_with_line_breaks_and_entities_keeps_its_layout`** [L189-195]: `def test_an_imported_book_with_line_breaks_and_entities_keeps_its_layout(self)`
- **test `PreservedEpubTests.test_translation_canonical_ids_exact_sequence_and_extra_front_matter`** [L197-209]: `def test_translation_canonical_ids_exact_sequence_and_extra_front_matter(self)`
- **test `PreservedEpubTests.test_five_foreign_directions_and_highlight_without_inline_meaning`** [L211-222]: `def test_five_foreign_directions_and_highlight_without_inline_meaning(self)`
- **test `PreservedEpubTests.test_multiple_learning_chapters_recaps_insert_at_their_boundaries`** [L224-233]: `def test_multiple_learning_chapters_recaps_insert_at_their_boundaries(self)`
- **test `PreservedEpubTests.test_merged_chapter_cross_spine_note_links_and_backlinks_resolve`** [L235-264]: `def test_merged_chapter_cross_spine_note_links_and_backlinks_resolve(self)`
- **test `PreservedEpubTests.test_mapping_mismatch_ambiguity_and_nested_blocks_fail_without_guessing`** [L266-280]: `def test_mapping_mismatch_ambiguity_and_nested_blocks_fail_without_guessing(self)`
- **test `PreservedEpubTests.test_corrupt_archive_original_hash_incomplete_book_and_options_fail_explicitly`** [L282-292]: `def test_corrupt_archive_original_hash_incomplete_book_and_options_fail_explicitly(self)`
- **test `PreservedEpubTests.test_original_epub2_package_is_copied_without_conversion`** [L294-298]: `def test_original_epub2_package_is_copied_without_conversion(self)`
- **test `PreservedEpubTests.test_main_mathml_coordinates_preserve_formula_and_surrounding_edits`** [L300-314]: `def test_main_mathml_coordinates_preserve_formula_and_surrounding_edits(self)`
- **test `PreservedEpubTests.test_edit_crossing_protected_formula_offers_explicit_fallback`** [L316-331]: `def test_edit_crossing_protected_formula_offers_explicit_fallback(self)`

