# `tests/learning/test_learning_lesson.py`

- Source: [tests/learning/test_learning_lesson.py](../../../../../tests/learning/test_learning_lesson.py)
- Kind: python
- Lines: 225

## Module docstring

(none)

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.archive import _chapter_md, _chapter_record` -> [scholarly_translation/learning/archive.py](../../scholarly_translation/learning/archive.py.md) (line 9, via unique basename)
- `from scholarly_translation.learning.contracts import LearningError, validate_recap` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 10, via unique basename)
- `from scholarly_translation.learning.lesson import build_lesson_request, parse_lesson` -> [scholarly_translation/learning/lesson.py](../../scholarly_translation/learning/lesson.py.md) (line 11, via unique basename)
- `from scholarly_translation.learning.service import LearningService` -> [scholarly_translation/learning/service.py](../../scholarly_translation/learning/service.py.md) (line 12, via unique basename)
- `from scholarly_translation.models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../../scholarly_translation/models/adapter.py.md) (line 13, via unique basename)
- `from scholarly_translation.learning.contracts import source_hash` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 169, via unique basename) (inside a function)

### External (third-party)

- none

### Standard library

- `io` (lines 1)
- `json` (lines 2)
- `pathlib` (lines 4)
- `re` (lines 3)
- `tempfile` (lines 5)
- `unittest` (lines 6)
- `zipfile` (lines 7)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from learning.test_learning_integration import Adapter, configuration, is_lesson, source` (line 15): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_integration.py`
- `from learning.test_learning_epub_preserve import epub` (line 170): `scholarly_translation/learning/__init__.py`, `tests/learning/test_learning_epub_preserve.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- `ITEMS`
- `UNIT_TEXT`

## Classes and functions

- **function `visible`** [L20-21]: `def visible(markup)`
- **function `pairs`** [L24-30]: `def pairs()`
- **function `reply`** [L38-42]: `def reply(examples, **extra)`
- **class `LessonParsingTests(unittest.TestCase)`** [L45-109]
- **method `LessonParsingTests.setUp`** [L46-48]: `def setUp(self)`
- **method `LessonParsingTests.parse`** [L50-51]: `def parse(self, text)`
- **test `LessonParsingTests.test_prompt_carries_grounding_and_prior_topics`** [L53-59]: `def test_prompt_carries_grounding_and_prior_topics(self)`
- **test `LessonParsingTests.test_example_with_a_list_reference_is_dropped_not_fatal`** [L61-64]: `def test_example_with_a_list_reference_is_dropped_not_fatal(self)`
- **test `LessonParsingTests.test_insertion_text_comes_from_the_accepted_edit_and_sentence_is_quoted`** [L66-75]: `def test_insertion_text_comes_from_the_accepted_edit_and_sentence_is_quoted(self)`
- **test `LessonParsingTests.test_ungrounded_examples_are_dropped_and_counted`** [L77-85]: `def test_ungrounded_examples_are_dropped_and_counted(self)`
- **test `LessonParsingTests.test_structural_errors_reject_the_whole_answer`** [L87-91]: `def test_structural_errors_reject_the_whole_answer(self)`
- **test `LessonParsingTests.test_recap_contract_accepts_lesson_and_rejects_malformed_lesson`** [L93-99]: `def test_recap_contract_accepts_lesson_and_rejects_malformed_lesson(self)`
- **test `LessonParsingTests.test_archive_markdown_includes_the_lesson`** [L101-109]: `def test_archive_markdown_includes_the_lesson(self)`
- **class `LessonServiceTests(unittest.TestCase)`** [L112-221]
- **method `LessonServiceTests.setUp`** [L113-118]: `def setUp(self)`
- **test `LessonServiceTests.test_one_lesson_call_per_chapter_reaches_reader_and_export`** [L120-133]: `def test_one_lesson_call_per_chapter_reaches_reader_and_export(self)`
- **test `LessonServiceTests.test_invalid_lesson_answer_is_recorded_and_book_is_still_ready`** [L135-146]: `def test_invalid_lesson_answer_is_recorded_and_book_is_still_ready(self)`
- **test `LessonServiceTests.test_jobs_started_before_lessons_make_no_lesson_call`** [L148-158]: `def test_jobs_started_before_lessons_make_no_lesson_call(self)`
- **method `LessonServiceTests.assert_single_woven_copy`** [L160-166]: `def assert_single_woven_copy(self, text, chapter)` - Woven chapter once, then its lesson; never an unwoven second copy of the chapter.
- **test `LessonServiceTests.test_outputs_hold_one_woven_chapter_followed_by_its_lesson`** [L168-204]: `def test_outputs_hold_one_woven_chapter_followed_by_its_lesson(self)`
- **test `LessonServiceTests.test_pause_during_lessons_resumes_only_missing_chapters`** [L206-221]: `def test_pause_during_lessons_resumes_only_missing_chapters(self)`

