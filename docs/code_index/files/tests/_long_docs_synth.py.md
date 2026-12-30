# `tests/_long_docs_synth.py`

- Source: [tests/_long_docs_synth.py](../../../../tests/_long_docs_synth.py)
- Kind: python
- Lines: 72

## Module docstring

> Synthetic long-document builders for planner tests (no files, no network).

## Imports

### Internal (repo files)

- `from scholarly_translation.core import segmentation` -> [scholarly_translation/core/segmentation.py](../scholarly_translation/core/segmentation.py.md) (line 4, via unique basename)
- `from scholarly_translation.core.records import Document, Page, Segment` -> [scholarly_translation/core/records.py](../scholarly_translation/core/records.py.md) (line 5, via unique basename)
- `from scholarly_translation.models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../scholarly_translation/models/config.py.md) (line 6, via unique basename)

### External (third-party)

- none

### Standard library

- `random` (lines 2)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [tests/models/test_timing.py](models/test_timing.py.md) (line 8, import)
- [tests/translate/test_long_docs_planner.py](translate/test_long_docs_planner.py.md) (line 14, import)

## Top-level constants

- `_WORDS`

## Classes and functions

- **function `synthetic_document`** [L12-43]: `def synthetic_document(chapters=50, chars_per_chapter=16000, seed=7, headings=True)`
- **function `synthetic_structure`** [L46-59]: `def synthetic_structure(unit_policy=None, **kwargs)`
- **function `configuration`** [L62-72]: `def configuration(translator_output=128000, context=400000, qa_context=400000, qa_output=8192)`

