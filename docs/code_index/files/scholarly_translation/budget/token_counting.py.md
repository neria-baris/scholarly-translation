# `scholarly_translation/budget/token_counting.py`

- Source: [scholarly_translation/budget/token_counting.py](../../../../../scholarly_translation/budget/token_counting.py)
- Kind: python
- Lines: 188

## Module docstring

> Deterministic local token counting with explicitly labelled uncertainty.

## Imports

### Internal (repo files)

- none

### External (third-party)

- `tiktoken` (lines 64, 120)
- `tiktoken_ext` (lines 65)

### Standard library

- `__future__` (lines 12)
- `base64` (lines 14)
- `hashlib` (lines 15)
- `math` (lines 16)
- `os` (lines 17)
- `pathlib` (lines 20)
- `tempfile` (lines 18)
- `types` (lines 19)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/budget/runtime_controls.py](runtime_controls.py.md) (line 598, import)
- [scholarly_translation/review/review_qa.py](../review/review_qa.py.md) (line 165, import)
- [scholarly_translation/translate/book_notebook.py](../translate/book_notebook.py.md) (line 546, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 33, import)
- [scholarly_translation/translate/context_strategy.py](../translate/context_strategy.py.md) (line 25, import)
- [scholarly_translation/translate/name_table.py](../translate/name_table.py.md) (line 440, import)
- [scholarly_translation/translate/translation.py](../translate/translation.py.md) (line 21, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 17, import)
- [tests/budget/test_runtime_controls.py](../../tests/budget/test_runtime_controls.py.md) (line 284, import)
- [tests/translate/test_book_notebook.py](../../tests/translate/test_book_notebook.py.md) (line 277, import)
- [tests/translate/test_context_strategy.py](../../tests/translate/test_context_strategy.py.md) (line 183, import)
- [tests/translate/test_long_docs_planner.py](../../tests/translate/test_long_docs_planner.py.md) (line 22, import)
- [tests/translate/test_planner_fillers.py](../../tests/translate/test_planner_fillers.py.md) (line 5, import)
- [tests/ui/test_automation_1.py](../../tests/ui/test_automation_1.py.md) (line 15, import)
- [tests/ui/test_automation_1_contract.py](../../tests/ui/test_automation_1_contract.py.md) (line 7, import)

## Top-level constants

- `_BYTES_PER_TOKEN`
- `_DEFAULT_MARGIN`
- `_ENCODING_CACHE`
- `_FALLBACK_ENCODING`
- `_NO_TIKTOKEN_MAPPING`
- `_TIKTOKEN_MISSING`

## Classes and functions

- **class `TokenCountingError(ValueError)`** [L42-43] - Invalid input to the counter; never includes the text itself.
- **function `byte_upper_bound`** [L46-53]: `def byte_upper_bound(text, margin=_DEFAULT_MARGIN)` - Deterministic, dependency-free upper bound on ``text``'s token count.
- **function `_load_encoding`** [L56-84]: `def _load_encoding(name)`
- **function `_encoding_arguments`** [L87-92]: `def _encoding_arguments(name)`
- **function `_read_local_bpe`** [L95-113]: `def _read_local_bpe(url, expected_hash=None)`
- **function `_load_encoding_for_model`** [L116-127]: `def _load_encoding_for_model(model)`
- **function `count_tokens`** [L130-165]: `def count_tokens(text, model=None)` - Count ``text``'s tokens for ``model``, or a deterministic estimate.
- **function `upper_bound_tokens`** [L168-177]: `def upper_bound_tokens(text, model=None)` - ``count_tokens(text, model)["upper_bound"]`` without the fallback-encoding
- **function `fits_within`** [L180-188]: `def fits_within(text, limit_tokens, model=None)` - ``True`` iff ``text``'s conservative ``upper_bound`` fits ``limit_tokens``.

