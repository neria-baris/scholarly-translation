# `scholarly_translation/learning/dictionary.py`

- Source: [scholarly_translation/learning/dictionary.py](../../../../../scholarly_translation/learning/dictionary.py)
- Kind: python
- Lines: 133

## Module docstring

> Learner's-dictionary entries for lexical items, and their read-only views.

## Imports

### Internal (repo files)

- `from .contracts import LearningError, check_id, require` -> [scholarly_translation/learning/contracts.py](contracts.py.md) (line 13, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 8)
- `pathlib` (lines 10)
- `unicodedata` (lines 11)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/learning/archive.py](archive.py.md) (line 77, import)
- [scholarly_translation/learning/contracts.py](contracts.py.md) (line 323, import)
- [scholarly_translation/learning/generation.py](generation.py.md) (line 43, import)
- [scholarly_translation/learning/generation.py](generation.py.md) (line 150, import)
- [scholarly_translation/learning/generation.py](generation.py.md) (line 585, import)
- [scholarly_translation/learning/service.py](service.py.md) (line 26, import)
- [tests/learning/test_learning_dictionary.py](../../tests/learning/test_learning_dictionary.py.md) (line 8, import)

## Top-level constants

- `DICTIONARY_VERSION`
- `GENDERS`
- `PARTS_OF_SPEECH`
- `_ENTRY_FIELDS`
- `_MAX_EXAMPLES`
- `_PROMPT_ASSET`

## Classes and functions

- **function `instructions`** [L24-27]: `def instructions()`
- **function `_clean`** [L30-34]: `def _clean(value, limit, *, empty=False)`
- **function `_hebrew`** [L37-38]: `def _hebrew(text)`
- **function `_foreign_form`** [L41-45]: `def _foreign_form(text, language)`
- **function `dictionary_entry`** [L48-66]: `def dictionary_entry(raw, language)` - Normalized entry without item_id, or LearningError('invalid_dictionary_entry').
- **function `parse_entries`** [L69-86]: `def parse_entries(raw_entries, *, language, aliases, eligible_ids)` - Entries for eligible lexical ids (first one wins); invalid rows are dropped.
- **function `validate_entries`** [L89-98]: `def validate_entries(entries, language)`
- **function `woven_sentence`** [L101-107]: `def woven_sentence(text, start, end, replacement, limit=240)` - The Hebrew sentence around an edit, with the foreign replacement in place.
- **function `dictionary_view`** [L110-133]: `def dictionary_view(sources)` - Entries (first wins) and up to three book examples per item.

