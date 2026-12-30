# `tests/comics/test_comic_model.py`

- Source: [tests/comics/test_comic_model.py](../../../../../tests/comics/test_comic_model.py)
- Kind: python
- Lines: 390

## Module docstring

> COMIC model stages (audit/contracts/comic_translation.md): prompts, validators,
> reconciliation and notebook merge. Offline; no model is called.

## Imports

### Internal (repo files)

- `from scholarly_translation.comics import model` -> [scholarly_translation/comics/model.py](../../scholarly_translation/comics/model.py.md) (line 11, via unique basename)
- `from scholarly_translation.comics import records` -> [scholarly_translation/comics/records.py](../../scholarly_translation/comics/records.py.md) (line 12, via unique basename)

### External (third-party)

- `PIL` (lines 9)
- `tests` (lines 13)

### Standard library

- `__future__` (lines 3)
- `io` (lines 5)
- `json` (lines 6)
- `unittest` (lines 7)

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

- **function `candidate`** [L16-20]: `def candidate(box, **extra)`
- **function `entry`** [L23-27]: `def entry(mark=1, text='Hello', **extra)`
- **function `answer`** [L30-31]: `def answer(*entries, **extra)`
- **function `make_comic_page`** [L34-37]: `def make_comic_page(image, count=2)`
- **function `translated_page`** [L40-46]: `def translated_page(image)`
- **class `MarkedImageTests(unittest.TestCase)`** [L49-64]
- **test `MarkedImageTests.test_long_edge_limit_and_marks_drawn`** [L50-60]: `def test_long_edge_limit_and_marks_drawn(self)`
- **test `MarkedImageTests.test_small_image_not_enlarged`** [L62-64]: `def test_small_image_not_enlarged(self)`
- **class `RecognitionPromptTests(unittest.TestCase)`** [L67-87]
- **test `RecognitionPromptTests.test_contents`** [L68-80]: `def test_contents(self)`
- **test `RecognitionPromptTests.test_manga_reads_right_to_left`** [L82-87]: `def test_manga_reads_right_to_left(self)`
- **class `ParseRecognitionTests(unittest.TestCase)`** [L90-141]
- **test `ParseRecognitionTests.test_good_answer_with_fences_and_added_box`** [L91-99]: `def test_good_answer_with_fences_and_added_box(self)`
- **test `ParseRecognitionTests.test_order_missing_or_tied_keeps_list_position`** [L101-105]: `def test_order_missing_or_tied_keeps_list_position(self)`
- **test `ParseRecognitionTests.test_empty_page_is_valid`** [L107-108]: `def test_empty_page_is_valid(self)`
- **test `ParseRecognitionTests.test_rejects`** [L110-133]: `def test_rejects(self)`
- **test `ParseRecognitionTests.test_non_text_input`** [L135-138]: `def test_non_text_input(self)`
- **test `ParseRecognitionTests.test_few_hebrew_letters_in_source_are_fine`** [L140-141]: `def test_few_hebrew_letters_in_source_are_fine(self)`
- **class `ReconcileTests(unittest.TestCase)`** [L144-226]
- **test `ReconcileTests.test_origins_ids_order_and_unanswered_mark`** [L145-169]: `def test_origins_ids_order_and_unanswered_mark(self)`
- **test `ReconcileTests.test_marks_list_joins_marks_and_model_box`** [L171-199]: `def test_marks_list_joins_marks_and_model_box(self)`
- **test `ReconcileTests.test_marks_win_over_a_misplaced_model_box`** [L201-213]: `def test_marks_win_over_a_misplaced_model_box(self)`
- **test `ReconcileTests.test_failed_snap_falls_back_to_the_box`** [L215-226]: `def test_failed_snap_falls_back_to_the_box(self)`
- **class `WordlessTranslationTests(unittest.TestCase)`** [L230-236]
- **test `WordlessTranslationTests.test_words_need_words`** [L231-236]: `def test_words_need_words(self)`
- **class `TranslationPromptTests(unittest.TestCase)`** [L238-272]
- **test `TranslationPromptTests.test_contents`** [L239-263]: `def test_contents(self)`
- **test `TranslationPromptTests.test_ltr_target_and_first_page`** [L265-272]: `def test_ltr_target_and_first_page(self)`
- **function `reply`** [L275-279]: `def reply(ids, texts=None, **extra)`
- **class `ParseTranslationTests(unittest.TestCase)`** [L282-335]
- **test `ParseTranslationTests.test_good_answer`** [L285-295]: `def test_good_answer(self)`
- **test `ParseTranslationTests.test_answer_in_other_order_is_returned_in_request_order`** [L297-300]: `def test_answer_in_other_order_is_returned_in_request_order(self)`
- **test `ParseTranslationTests.test_rejects`** [L302-320]: `def test_rejects(self)`
- **test `ParseTranslationTests.test_sfx_may_stay_in_source_letters_and_short_names_pass`** [L322-328]: `def test_sfx_may_stay_in_source_letters_and_short_names_pass(self)`
- **test `ParseTranslationTests.test_english_target_check_uses_latin`** [L330-335]: `def test_english_target_check_uses_latin(self)`
- **class `ShortenTests(unittest.TestCase)`** [L338-354]
- **test `ShortenTests.test_prompt_and_parse`** [L339-354]: `def test_prompt_and_parse(self)`
- **class `NotebookMergeTests(unittest.TestCase)`** [L357-386]
- **test `NotebookMergeTests.test_new_entries_added_and_earlier_names_win`** [L358-371]: `def test_new_entries_added_and_earlier_names_win(self)`
- **test `NotebookMergeTests.test_agreeing_update_is_silent_and_gender_conflict_warns`** [L373-381]: `def test_agreeing_update_is_silent_and_gender_conflict_warns(self)`
- **test `NotebookMergeTests.test_invalid_result_raises`** [L383-386]: `def test_invalid_result_raises(self)`

