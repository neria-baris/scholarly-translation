# `scholarly_translation/learning/importer.py`

- Source: [scholarly_translation/learning/importer.py](../../../../../scholarly_translation/learning/importer.py)
- Kind: python
- Lines: 219

## Module docstring

> Builder B: Hebrew EPUB and immutable translation-library import into an
> independent LearningSource (learning_contracts.validate_source).

## Imports

### Internal (repo files)

- `from ..translate import document_draft` -> [scholarly_translation/translate/document_draft.py](../translate/document_draft.py.md) (line 17, via relative)
- `from ..sources import epub_extract` -> [scholarly_translation/sources/epub_extract.py](../sources/epub_extract.py.md) (line 18, via relative)
- `from .contracts import LearningError, MAX_CHUNK_CHARS, check_id, require, source_hash, text_hash, validate_source` -> [scholarly_translation/learning/contracts.py](contracts.py.md) (line 19, via relative)
- `from ..core.store import deterministic_id` -> [scholarly_translation/core/store.py](../core/store.py.md) (line 23, via relative)

### External (third-party)

- none

### Standard library

- `__future__` (lines 13)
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

- [scholarly_translation/learning/epub_preserve.py](epub_preserve.py.md) (line 25, import)
- [scholarly_translation/learning/service.py](service.py.md) (line 20, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 382, import)
- [scholarly_translation/ui/web_ui.py](../ui/web_ui.py.md) (line 1003, import)
- [tests/learning/test_learning_epub_preserve.py](../../tests/learning/test_learning_epub_preserve.py.md) (line 15, import)
- [tests/learning/test_learning_frontmatter.py](../../tests/learning/test_learning_frontmatter.py.md) (line 112, import)
- [tests/learning/test_learning_import.py](../../tests/learning/test_learning_import.py.md) (line 13, import)

## Top-level constants

- `_ALPHA_RE`
- `_EPUB_ERROR_CODES`
- `_HEADING_NODE_KINDS`
- `_HEBREW_RE`
- `_HEBREW_SHARE_THRESHOLD`

## Classes and functions

- **function `_hebrew_share`** [L47-51]: `def _hebrew_share(text)`
- **function `_split_paragraph`** [L54-70]: `def _split_paragraph(text, max_chars=MAX_CHUNK_CHARS)` - Deterministic whitespace split of a long paragraph into <= max_chars
- **function `_units_from_page`** [L73-86]: `def _units_from_page(page)`
- **function `_group_pages`** [L89-104]: `def _group_pages(pages)` - Merge consecutive spine pages until each group holds at least
- **function `title_from_filename`** [L107-116]: `def title_from_filename(name)` - Book title as the user knows the file: the translation library's
- **function `_finalize_source`** [L119-126]: `def _finalize_source(book_id, title, origin, chapters)`
- **function `import_hebrew_epub`** [L129-179]: `def import_hebrew_epub(path_or_bytes, book_id=None, title=None)` - Import a Hebrew EPUB into an independent LearningSource. Raises
- **function `import_translation_job`** [L182-219]: `def import_translation_job(snapshot, book_id=None)` - Import a server-resolved, completed Hebrew translation job snapshot

