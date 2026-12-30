# `scholarly_translation/comics/review.py`

- Source: [scholarly_translation/comics/review.py](../../../../../scholarly_translation/comics/review.py)
- Kind: python
- Lines: 319

## Module docstring

> COMIC review on the literary engine's mechanism (audit/contracts/comic_review.md).

## Imports

### Internal (repo files)

- `from . import model` -> [scholarly_translation/comics/model.py](model.py.md) (line 22, via relative)
- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 23, via relative)
- `from .model import ComicModelError` -> [scholarly_translation/comics/model.py](model.py.md) (line 24, via relative)
- `from ..models.adapter import ImagePrompt` -> [scholarly_translation/models/adapter.py](../models/adapter.py.md) (line 25, via relative)

### External (third-party)

- `PIL` (lines 20)

### Standard library

- `__future__` (lines 15)
- `io` (lines 17)
- `re` (lines 18)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/comics/pipeline.py](pipeline.py.md) (line 35, import)
- [tests/comics/test_comic_logic.py](../../tests/comics/test_comic_logic.py.md) (line 13, import)
- [tests/comics/test_comic_review.py](../../tests/comics/test_comic_review.py.md) (line 8, import)

## Top-level constants

- `CATEGORIES`
- `COHERENCE`
- `CORRECTION_PROMPT`
- `CORRECTION_VERSION`
- `CRITIC_PROMPT`
- `CRITIC_VERSION`
- `FIDELITY`
- `NOTE_ONLY`
- `QUALITY`
- `REREAD_PROMPT`
- `REREAD_VERSION`
- `SEVERITIES`
- `SOURCE_READING`
- `UNIT_SCOPES`
- `_ALIASES`
- `_MAX_IMAGE_EDGE`

## Classes and functions

- **function `parse_scope`** [L53-60]: `def parse_scope(scope)` - ``panel``, ``page`` or ``pages:N`` (N >= 2) -> (kind, pages per unit).
- **function `label`** [L63-65]: `def label(region)`
- **function `applies`** [L68-75]: `def applies(issue)` - The review-suggestions rule for automatic application.
- **function `units`** [L78-95]: `def units(pages, scope)` - Review units: lists of (page, regions). ``panel`` groups a page's regions by panel.
- **function `_jpeg`** [L100-103]: `def _jpeg(image)`
- **function `unit_image`** [L106-124]: `def unit_image(unit, images)` - The unit's pages side by side, each with its unit regions framed and labelled.
- **function `crops_image`** [L127-153]: `def crops_image(items, images)` - Each doubted region enlarged (its box plus a margin), one under the other, labelled.
- **function `_template`** [L158-160]: `def _template(path, target_code)`
- **function `_rows`** [L163-173]: `def _rows(unit, with_translation=True)`
- **function `_panels`** [L176-183]: `def _panels(unit)`
- **function `critic_prompt`** [L186-201]: `def critic_prompt(unit, images, notebook, source_language, target_code, focus=None)` - Independent critic prompt for a unit; ``focus`` (labels) makes it a focused recheck.
- **function `_category`** [L204-209]: `def _category(value)`
- **function `parse_critique`** [L212-249]: `def parse_critique(text, labels)` - Validator for the critic: verdict and issues on known labels, spans as strings, a
- **function `apply_span`** [L252-257]: `def apply_span(text, issue)` - The translation with the issue's span replaced, when that span occurs exactly once.
- **function `correction_prompt`** [L262-277]: `def correction_prompt(unit, images, pending, notebook, source_language, target_code)` - ``pending``: label -> list of issues for regions whose spans could not be replaced.
- **function `parse_correction`** [L280-283]: `def parse_correction(text, labels, target_code, kinds=None, sources=None)`
- **function `reread_prompt`** [L286-297]: `def reread_prompt(items, images, issues, source_language)` - ``items``: [(page, region)] doubted; ``issues``: label -> the source_reading issue.
- **function `parse_reread`** [L300-319]: `def parse_reread(text, labels)`

