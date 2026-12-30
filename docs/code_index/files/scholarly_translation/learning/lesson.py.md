# `scholarly_translation/learning/lesson.py`

- Source: [scholarly_translation/learning/lesson.py](../../../../../scholarly_translation/learning/lesson.py)
- Kind: python
- Lines: 207

## Module docstring

> Per-chapter grammar lesson: one Luna call after a chapter's chunks are accepted.

## Imports

### Internal (repo files)

- `from .contracts import LearningError, check_id, fingerprint, require, unwrap_json_fence` -> [scholarly_translation/learning/contracts.py](contracts.py.md) (line 17, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 10)
- `json` (lines 12)
- `pathlib` (lines 15)
- `re` (lines 13)
- `unicodedata` (lines 14)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/learning/archive.py](archive.py.md) (line 160, import)
- [scholarly_translation/learning/contracts.py](contracts.py.md) (line 338, import)
- [scholarly_translation/learning/export.py](export.py.md) (line 151, import)
- [scholarly_translation/learning/service.py](service.py.md) (line 24, import)
- [tests/learning/test_learning_arabic.py](../../tests/learning/test_learning_arabic.py.md) (line 6, import)
- [tests/learning/test_learning_lesson.py](../../tests/learning/test_learning_lesson.py.md) (line 11, import)

## Top-level constants

- `LESSON_OUTPUT_TOKENS`
- `LESSON_PROMPT_VERSION`
- `LESSON_STAGE`
- `_HEBREW_LETTER`
- `_MAX_EXAMPLES`
- `_MAX_INSERTIONS`
- `_MAX_PARAGRAPHS`
- `_MAX_UNIT_CHARS`
- `_PROMPT_ASSET`

## Classes and functions

- **function `_instructions`** [L30-34]: `def _instructions()`
- **function `_section`** [L37-38]: `def _section(label, value)`
- **function `_sentence`** [L41-46]: `def _sentence(text, start, end, limit=240)`
- **function `lesson_inputs`** [L49-82]: `def lesson_inputs(pairs, items)` - Deterministic grounding view of one chapter: insertion refs and quotable units.
- **function `build_lesson_request`** [L85-101]: `def build_lesson_request(chapter_id, language, level_id, pairs, items, prior_topics=())` - Returns (prompt, input_hash, grounding). Pure; makes no model call.
- **function `_text`** [L104-106]: `def _text(value, limit, *, empty=False)`
- **function `_example`** [L109-136]: `def _example(raw, grounding, units, language)` - One grounded example, or None when it cannot be verified against the chapter.
- **function `parse_lesson`** [L139-180]: `def parse_lesson(raw, chapter_id, language, grounding, input_hash, *, provider='openai', model='gpt-6-luna')` - Strict JSON shape; examples that are not grounded in the chapter are dropped and counted.
- **function `unavailable_lesson`** [L183-185]: `def unavailable_lesson(input_hash, reason)`
- **function `validate_lesson`** [L188-207]: `def validate_lesson(lesson)` - Storage shape of a chapter lesson (ready or honestly unavailable).

