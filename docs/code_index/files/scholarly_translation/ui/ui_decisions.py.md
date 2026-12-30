# `scholarly_translation/ui/ui_decisions.py`

- Source: [scholarly_translation/ui/ui_decisions.py](../../../../../scholarly_translation/ui/ui_decisions.py)
- Kind: python
- Lines: 145

## Module docstring

> Validated action builders for local human source and glossary forms.

## Imports

### Internal (repo files)

- `from ..translate.glossary import fingerprint, propose_rule, review_rule, validate_glossary` -> [scholarly_translation/translate/glossary.py](../translate/glossary.py.md) (line 5, via relative)
- `from ..core.segmentation import validate_structure` -> [scholarly_translation/core/segmentation.py](../core/segmentation.py.md) (line 6, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 3)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/ui/web_ui.py](web_ui.py.md) (line 23, import)
- [tests/ui/test_ui_decisions.py](../../tests/ui/test_ui_decisions.py.md) (line 15, import)

## Top-level constants

- none

## Classes and functions

- **class `UIDecisionError(ValueError)`** [L9-10]
- **function `_human_text`** [L13-16]: `def _human_text(value: object, label: str) -> str`
- **function `source_options`** [L19-38]: `def source_options(structure: dict) -> dict`
- **function `source_decisions`** [L41-60]: `def source_decisions(structure: dict, request: dict) -> dict`
- **function `glossary_options`** [L63-81]: `def glossary_options(structure: dict, glossary: dict) -> dict`
- **function `glossary_action`** [L84-145]: `def glossary_action(structure: dict, glossary: dict, request: dict) -> dict`

