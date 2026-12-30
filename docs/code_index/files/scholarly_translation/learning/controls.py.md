# `scholarly_translation/learning/controls.py`

- Source: [scholarly_translation/learning/controls.py](../../../../../scholarly_translation/learning/controls.py)
- Kind: python
- Lines: 64

## Module docstring

> User-adjustable learning preparation limits and explicit context accounting.

## Imports

### Internal (repo files)

- `from .contracts import require` -> [scholarly_translation/learning/contracts.py](contracts.py.md) (line 4, via relative)
- `from ..models.settings import catalogue` -> [scholarly_translation/models/settings.py](../models/settings.py.md) (line 37, via relative) (inside a function)

### External (third-party)

- none

### Standard library

- `math` (lines 2)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/comics/service.py](../comics/service.py.md) (line 46, import)
- [scholarly_translation/comics/service.py](../comics/service.py.md) (line 57, import)
- [scholarly_translation/learning/service.py](service.py.md) (line 17, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 330, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 352, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 375, import)
- [tests/learning/test_learning_frontmatter.py](../../tests/learning/test_learning_frontmatter.py.md) (line 10, import)
- [tests/learning/test_learning_integration.py](../../tests/learning/test_learning_integration.py.md) (line 231, import)
- [tests/learning/test_learning_integration.py](../../tests/learning/test_learning_integration.py.md) (line 253, import)

## Top-level constants

- `DEFAULT_LEARNING_MODEL`

## Classes and functions

- **function `validate_options`** [L7-10]: `def validate_options(budget, context_chars, output_tokens)`
- **function `surrounding_context`** [L13-27]: `def surrounding_context(plans, index, requested)`
- **function `learning_model_options`** [L33-42]: `def learning_model_options()` - Catalogue models for learning preparation, cheapest output first, with
- **function `learning_model_selection`** [L45-54]: `def learning_model_selection(model=None, reasoning=None)` - Validated translator-role selection for a learning preparation.
- **function `auto_context_chars`** [L60-64]: `def auto_context_chars(plan)` - Surrounding text for one passage, sized like the passage itself: enough

