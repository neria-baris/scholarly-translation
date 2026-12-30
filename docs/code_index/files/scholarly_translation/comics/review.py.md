# `scholarly_translation/comics/review.py`

- Source: [scholarly_translation/comics/review.py](../../../../../scholarly_translation/comics/review.py)
- Kind: python
- Lines: 317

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

- [scholarly_translation/comics/pipeline.py](pipeline.py.md) (line 33, import)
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
- **function `units`** [L78-93]: `def units(pages, scope)` - Review units: lists of (page, regions). ``panel`` groups a page's regions by panel.
- **function `_jpeg`** [L98-101]: `def _jpeg(image)`
- **function `unit_image`** [L104-122]: `def unit_image(unit, images)` - The unit's pages side by side, each with its unit regions framed and labelled.
- **function `crops_image`** [L125-151]: `def crops_image(items, images)` - Each doubted region enlarged (its box plus a margin), one under the other, labelled.
- **function `_template`** [L156-158]: `def _template(path, target_code)`
- **function `_rows`** [L161-171]: `def _rows(unit, with_translation=True)`
- **function `_panels`** [L174-181]: `def _panels(unit)`
- **function `critic_prompt`** [L184-199]: `def critic_prompt(unit, images, notebook, source_language, target_code, focus=None)` - Independent critic prompt for a unit; ``focus`` (labels) makes it a focused recheck.
- **function `_category`** [L202-207]: `def _category(value)`
- **function `parse_critique`** [L210-247]: `def parse_critique(text, labels)` - Validator for the critic: verdict and issues on known labels, spans as strings, a
- **function `apply_span`** [L250-255]: `def apply_span(text, issue)` - The translation with the issue's span replaced, when that span occurs exactly once.
- **function `correction_prompt`** [L260-275]: `def correction_prompt(unit, images, pending, notebook, source_language, target_code)` - ``pending``: label -> list of issues for regions whose spans could not be replaced.
- **function `parse_correction`** [L278-281]: `def parse_correction(text, labels, target_code, kinds=None, sources=None)`
- **function `reread_prompt`** [L284-295]: `def reread_prompt(items, images, issues, source_language)` - ``items``: [(page, region)] doubted; ``issues``: label -> the source_reading issue.
- **function `parse_reread`** [L298-317]: `def parse_reread(text, labels)`

