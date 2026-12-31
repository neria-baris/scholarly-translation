# `scholarly_translation/translate/term_correction.py`

- Source: [scholarly_translation/translate/term_correction.py](../../../../../scholarly_translation/translate/term_correction.py)
- Kind: python
- Lines: 242

## Module docstring

> Correct one name or term inside a book that is being, or was, translated (TRANSLATION-LOGIC D).

## Imports

### Internal (repo files)

- `from ..core import target_languages` -> [scholarly_translation/core/target_languages.py](../core/target_languages.py.md) (line 12, via relative)
- `from . import book_notebook` -> [scholarly_translation/translate/book_notebook.py](book_notebook.py.md) (line 13, via relative)
- `from . import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](chapter_pipeline.py.md) (line 14, via relative)
- `from . import name_table` -> [scholarly_translation/translate/name_table.py](name_table.py.md) (line 15, via relative)
- `from . import user_glossary` -> [scholarly_translation/translate/user_glossary.py](user_glossary.py.md) (line 16, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 8)
- `re` (lines 10)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/translate/chapter_pipeline.py](chapter_pipeline.py.md) (line 698, import)
- [scholarly_translation/translate/document_draft.py](document_draft.py.md) (line 39, import)
- [tests/translate/test_names_crossqa_integration.py](../../tests/translate/test_names_crossqa_integration.py.md) (line 14, import)
- [tests/translate/test_overlapping_chapters.py](../../tests/translate/test_overlapping_chapters.py.md) (line 19, import)
- [tests/translate/test_term_correction.py](../../tests/translate/test_term_correction.py.md) (line 8, import)

## Top-level constants

- `TEXT_KINDS`
- `_HEBREW_WORD`
- `_MARKS`
- `_PREFIX_LETTER`
- `_SNIPPET`

## Classes and functions

- **class `TermCorrectionError(ValueError)`** [L25-26] - The correction cannot be made; the (Hebrew) message is shown to the user.
- **function `_pattern`** [L29-40]: `def _pattern(form)` - ``form`` as a whole word, with or without niqqud; Hebrew prefix letters may stand before it.
- **function `_replacer`** [L43-70]: `def _replacer(old, new, others)` - ``text -> (new text, [(start, end, replacement)])``. The full form first; when old and new have
- **function `_ordinary_words`** [L73-81]: `def _ordinary_words(job, forms, old)` - The rendering, and those of its words, that are also ordinary words of the language (Zé, "זה"): they
- **function `_names_replacer`** [L84-87]: `def _names_replacer(job, plan)`
- **function `_shared_words`** [L90-98]: `def _shared_words(job, plan)` - ``{"words", "sources"}``: changed words that other names hold too (a family's surname), so
- **function `_find`** [L101-114]: `def _find(job, source)` - ``(old rendering, other source forms, kind)`` of a name or term of this book.
- **function `plan_correction`** [L117-159]: `def plan_correction(job, source, target)` - What correcting ``source`` to ``target`` would change; raises TermCorrectionError.
- **function `correction_issue`** [L162-170]: `def correction_issue(plan)` - What the translator is asked to do in one unit (sent like a review issue).
- **function `estimate`** [L173-180]: `def estimate(job, plan, configuration)` - ``{"expected_usd", "ceiling_usd"}`` of the model calls the plan needs.
- **function `apply_correction`** [L183-215]: `def apply_correction(job, plan)` - Carry out ``plan`` (made from this very job). Sends nothing.
- **function `_correct_notebook`** [L218-227]: `def _correct_notebook(notebook, forms, replace)`
- **function `_refresh_pending_contexts`** [L230-242]: `def _refresh_pending_contexts(job)` - Prompts are saved when a chapter starts. A chapter with no unit yet, or not yet reviewed, gets

