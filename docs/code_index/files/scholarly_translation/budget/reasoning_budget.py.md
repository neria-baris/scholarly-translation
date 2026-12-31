# `scholarly_translation/budget/reasoning_budget.py`

- Source: [scholarly_translation/budget/reasoning_budget.py](../../../../../scholarly_translation/budget/reasoning_budget.py)
- Kind: python
- Lines: 42

## Module docstring

> Local review output planning: answer allowance plus reasoning headroom.

## Imports

### Internal (repo files)

- `from ..models.catalog import default_reasoning, resolve` -> [scholarly_translation/models/catalog.py](../models/catalog.py.md) (line 6, via relative)

### External (third-party)

- none

### Standard library

- none

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/comics/pipeline.py](../comics/pipeline.py.md) (line 39, import)
- [scholarly_translation/learning/service.py](../learning/service.py.md) (line 53, import)
- [scholarly_translation/review/cross_chapter_qa.py](../review/cross_chapter_qa.py.md) (line 9, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 39, import)
- [tests/budget/test_reasoning_caps.py](../../tests/budget/test_reasoning_caps.py.md) (line 15, import)

## Top-level constants

- `REASONING_HEADROOM`
- `REVIEW_CAP_VERSION`

## Classes and functions

- **function `review_reasoning_headroom`** [L15-26]: `def review_reasoning_headroom(selection)`
- **function `review_output_cap`** [L29-42]: `def review_output_cap(selection, answer_tokens, fallback_limit=4096)`

