# `scholarly_translation/translate/translation_profiles.py`

- Source: [scholarly_translation/translate/translation_profiles.py](../../../../../scholarly_translation/translate/translation_profiles.py)
- Kind: python
- Lines: 215

## Module docstring

> Gate 12: versioned scholarly/literary translation profile prompts.

## Imports

### Internal (repo files)

- `from ..core.target_languages import localize` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 13, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 11)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/translate/chapter_pipeline.py](chapter_pipeline.py.md) (line 34, import)
- [scholarly_translation/translate/document_draft.py](document_draft.py.md) (line 77, import)
- [scholarly_translation/translate/translation.py](translation.py.md) (line 37, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 334, import)
- [tests/_chapter_pipeline_reference.py](../../tests/_chapter_pipeline_reference.py.md) (line 19, import)
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 18, import)
- [tests/translate/test_document_draft.py](../../tests/translate/test_document_draft.py.md) (line 17, import)
- [tests/translate/test_lit_budget_prompts.py](../../tests/translate/test_lit_budget_prompts.py.md) (line 13, import)

## Top-level constants

- `CONFIG_VERSIONS`
- `MAX_APPROVED_DECISIONS`
- `MAX_APPROVED_DECISION_CHARS`
- `MAX_LOCAL_STATE_CHARS`
- `MAX_SOURCE_CONTEXT_CHARS`
- `PROMPT_VERSIONS`
- `SUPPORTED_PROFILE_IDS`
- `_LITERARY_STYLE_PROFILE`
- `_SCHOLARLY_STYLE_PROFILE`
- `_STYLE_PROFILES`

## Classes and functions

- **class `ProfileError(ValueError)`** [L133-134] - Unsupported profile_id or malformed/oversized layered context.
- **function `validate_profile_id`** [L137-139]: `def validate_profile_id(profile_id)`
- **function `_validate_bounded_text`** [L142-147]: `def _validate_bounded_text(value, max_chars, name)`
- **function `validate_approved_decisions`** [L150-158]: `def validate_approved_decisions(approved_decisions)` - Caller-supplied approved decisions: bounded data, never instructions.
- **function `validate_local_state`** [L161-164]: `def validate_local_state(local_state)`
- **function `validate_source_context`** [L167-170]: `def validate_source_context(source_context)`
- **function `style_profile_text`** [L173-175]: `def style_profile_text(profile_id)`
- **function `render_prompt`** [L178-215]: `def render_prompt(*, profile_id, style_profile, glossary_and_decisions, local_state, source_context, target_unit_text)` - Render the layered, profile-specific prompt with exact section markers.

