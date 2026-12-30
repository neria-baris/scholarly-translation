# `scholarly_translation/review/review_salvage.py`

- Source: [scholarly_translation/review/review_salvage.py](../../../../../scholarly_translation/review/review_salvage.py)
- Kind: python
- Lines: 122

## Module docstring

> REVIEW-EFFECT salvage (contract: audit/contracts/review_effect.md).

## Imports

### Internal (repo files)

- `from ..translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 14, via relative)
- `from . import review_qa` -> [scholarly_translation/review/review_qa.py](review_qa.py.md) (line 15, via relative)
- `from ..models.adapter import TextGenerationResult` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 16, via relative)
- `from ..models.config import ModelConfiguration` -> [scholarly_translation/models/config.py](../models/config.py.md) (line 17, via relative)
- `from ..core.source_reading import fingerprint` -> [scholarly_translation/core/source_reading.py](../core/source_reading.py.md) (line 18, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 9)
- `json` (lines 11)
- `time` (lines 12)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 40, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 27, import)
- [tests/review/test_review_salvage.py](../../tests/review/test_review_salvage.py.md) (line 13, import)

## Top-level constants

- `RECHECKABLE`
- `_CHAPTER_EXCEPTIONS`
- `_PARSE_CAP`

## Classes and functions

- **function `_frozen`** [L26-27]: `def _frozen(records)`
- **function `candidates`** [L30-34]: `def candidates(job)` - Saved results that an older parser left for a human: (unit reviews, chapter QA).
- **function `recheck_saved_reviews`** [L37-122]: `def recheck_saved_reviews(job, journal)` - Mutates and returns a report; the caller persists ``job``.

