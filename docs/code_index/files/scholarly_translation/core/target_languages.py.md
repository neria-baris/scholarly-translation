# `scholarly_translation/core/target_languages.py`

- Source: [scholarly_translation/core/target_languages.py](../../../../../scholarly_translation/core/target_languages.py)
- Kind: python
- Lines: 176

## Module docstring

> Target-language packs (audit/contracts/target_languages.md).

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `__future__` (lines 11)
- `contextlib` (lines 13)
- `contextvars` (lines 14)
- `dataclasses` (lines 16)
- `pathlib` (lines 17)
- `re` (lines 15)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- [scholarly_translation/comics/model.py](../comics/model.py.md) (line 18, import)
- [scholarly_translation/comics/pipeline.py](../comics/pipeline.py.md) (line 40, import)
- [scholarly_translation/comics/review.py](../comics/review.py.md) (line 23, import)
- [scholarly_translation/comics/typeset.py](../comics/typeset.py.md) (line 19, import)
- [scholarly_translation/core/formal_checks.py](formal_checks.py.md) (line 13, import)
- [scholarly_translation/core/typography.py](typography.py.md) (line 7, import)
- [scholarly_translation/export/epub.py](../export/epub.py.md) (line 59, import)
- [scholarly_translation/export/html.py](../export/html.py.md) (line 30, import)
- [scholarly_translation/export/pdf.py](../export/pdf.py.md) (line 36, import)
- [scholarly_translation/review/cross_chapter_qa.py](../review/cross_chapter_qa.py.md) (line 10, import)
- [scholarly_translation/review/output_checks.py](../review/output_checks.py.md) (line 15, import)
- [scholarly_translation/review/review_qa.py](../review/review_qa.py.md) (line 37, import)
- [scholarly_translation/review/review_qa.py](../review/review_qa.py.md) (line 38, import)
- [scholarly_translation/translate/book_notebook.py](../translate/book_notebook.py.md) (line 18, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 42, import)
- [scholarly_translation/translate/chapter_pipeline.py](../translate/chapter_pipeline.py.md) (line 43, import)
- [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 42, import)
- [scholarly_translation/translate/name_table.py](../translate/name_table.py.md) (line 18, import)
- [scholarly_translation/translate/name_table.py](../translate/name_table.py.md) (line 19, import)
- [scholarly_translation/translate/term_correction.py](../translate/term_correction.py.md) (line 12, import)
- [scholarly_translation/translate/translation_profiles.py](../translate/translation_profiles.py.md) (line 13, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 21, import)
- [tests/comics/test_comic_pipeline.py](../../tests/comics/test_comic_pipeline.py.md) (line 706, import)
- [tests/core/test_target_languages.py](../../tests/core/test_target_languages.py.md) (line 17, import)
- [tests/core/test_typography.py](../../tests/core/test_typography.py.md) (line 4, import)
- [tests/review/test_output_checks.py](../../tests/review/test_output_checks.py.md) (line 4, import)

## Top-level constants

- `DEFAULT`
- `_ACTIVE`
- `_CACHE`
- `_CODE_RE`
- `_DIR`
- `_LONE_TOKEN_LINE_RE`
- `_REQUIRED_META`
- `_SCRIPT_CACHE`
- `_TOKEN_RE`

## Classes and functions

- **class `TargetLanguageError(ValueError)`** [L27-28] - Unknown pack, malformed pack file or unknown prompt token.
- **class `Pack`** [L32-81] decorators: @dataclass(frozen=True)
- **method `Pack.name`** [L38-39]: `def name(self)` decorators: @property
- **method `Pack.direction`** [L42-43]: `def direction(self)` decorators: @property
- **method `Pack.rtl`** [L46-47]: `def rtl(self)` decorators: @property
- **method `Pack.html_lang`** [L50-51]: `def html_lang(self)` decorators: @property
- **method `Pack.hebrew_prefixes`** [L54-55]: `def hebrew_prefixes(self)` decorators: @property
- **method `Pack.niqqud`** [L58-59]: `def niqqud(self)` decorators: @property
- **method `Pack.script_re`** [L62-63]: `def script_re(self)` decorators: @property
- **method `Pack.letters_re`** [L66-67]: `def letters_re(self)` decorators: @property
- **method `Pack.has_script`** [L69-71]: `def has_script(self, text)` - True when ``text`` contains a letter of the target script.
- **method `Pack.ratio`** [L73-76]: `def ratio(self, source_language)` - Expected target/source character ratio for a source language, or None.
- **method `Pack.fragment`** [L78-81]: `def fragment(self, key)`
- **function `_parse`** [L84-110]: `def _parse(code, text)`
- **function `load`** [L117-126]: `def load(code)`
- **function `_compiled`** [L129-134]: `def _compiled(code, key='script')`
- **function `available`** [L137-140]: `def available()` - Codes of the installed packs, Hebrew first.
- **function `current`** [L146-147]: `def current()`
- **function `use`** [L151-158]: `def use(code)` decorators: @contextlib.contextmanager - Make ``code`` the active target language inside the block.
- **function `localize`** [L161-171]: `def localize(text, pack=None)` - ``text`` (a prompt template, never book data) with its ``{{T:KEY}}`` tokens filled.
- **function `settings_code`** [L174-176]: `def settings_code(settings)` - The target language of a job's settings (jobs saved before packs are Hebrew).

