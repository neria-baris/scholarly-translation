# `scholarly_translation/core/typography.py`

- Source: [scholarly_translation/core/typography.py](../../../../../scholarly_translation/core/typography.py)
- Kind: python
- Lines: 72

## Module docstring

> Mechanical clean-up of a translated unit (audit/contracts/clean_text.md): one form for each mark,
> nothing that carries meaning. Pure; Hebrew only (any other target language is returned unchanged).

## Imports

### Internal (repo files)

- `from . import target_languages` -> [scholarly_translation/core/target_languages.py](target_languages.py.md) (line 7, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 3)
- `re` (lines 5)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/review/output_checks.py](../review/output_checks.py.md) (line 14, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 20, import)
- [tests/core/test_typography.py](../../tests/core/test_typography.py.md) (line 4, import)

## Top-level constants

- `_BROKEN`
- `_DOTS`
- `_END_GERESH`
- `_GERSHAYIM`
- `_H`
- `_INNER_GERESH`
- `_MARK`
- `_OPENING_SINGLE`
- `_QUOTED`
- `_STRAY`
- `_TURNED_GUILLEMETS`

## Classes and functions

- **function `_hebrew_guillemets`** [L22-43]: `def _hebrew_guillemets(line)` - « » as Hebrew quotation marks, one inside another too, and also where a speech goes on in the next
- **function `clean`** [L46-63]: `def clean(source, text)` - ``text`` with Hebrew geresh, gershayim and quotation marks, one ellipsis character, and without
- **function `defects`** [L66-72]: `def defects(source, text)` - ``[(type, piece of text)]``: letters of a script the source does not use, and a final-form

