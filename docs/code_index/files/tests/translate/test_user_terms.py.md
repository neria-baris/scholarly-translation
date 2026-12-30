# `tests/translate/test_user_terms.py`

- Source: [tests/translate/test_user_terms.py](../../../../../tests/translate/test_user_terms.py)
- Kind: python
- Lines: 172

## Module docstring

> USER-TERMS: the personal glossary, binding user terms in the notebook and the name table,
> and the deterministic check that a user term's rendering appears in the translation.

## Imports

### Internal (repo files)

- `from scholarly_translation.translate import book_notebook` -> [scholarly_translation/translate/book_notebook.py](../../scholarly_translation/translate/book_notebook.py.md) (line 12, via unique basename)
- `from scholarly_translation.translate import chapter_pipeline` -> [scholarly_translation/translate/chapter_pipeline.py](../../scholarly_translation/translate/chapter_pipeline.py.md) (line 13, via unique basename)
- `from scholarly_translation.translate import name_table` -> [scholarly_translation/translate/name_table.py](../../scholarly_translation/translate/name_table.py.md) (line 14, via unique basename)
- `from scholarly_translation.translate import user_glossary` -> [scholarly_translation/translate/user_glossary.py](../../scholarly_translation/translate/user_glossary.py.md) (line 15, via unique basename)
- `from scholarly_translation.ui import web_ui` -> [scholarly_translation/ui/web_ui.py](../../scholarly_translation/ui/web_ui.py.md) (line 16, via unique basename)

### External (third-party)

- none

### Standard library

- `http` (lines 123)
- `json` (lines 3)
- `pathlib` (lines 7)
- `tempfile` (lines 4)
- `threading` (lines 124)
- `time` (lines 5)
- `unittest` (lines 6, 8)
- `urllib` (lines 9, 10)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- none

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- `TERM`

## Classes and functions

- **class `UserGlossaryTests(unittest.TestCase)`** [L22-56]
- **test `UserGlossaryTests.test_text_form_round_trip`** [L23-27]: `def test_text_form_round_trip(self)`
- **test `UserGlossaryTests.test_invalid_lines_name_their_line`** [L29-35]: `def test_invalid_lines_name_their_line(self)`
- **test `UserGlossaryTests.test_later_duplicate_wins_and_targets_stay_apart`** [L37-40]: `def test_later_duplicate_wins_and_targets_stay_apart(self)`
- **test `UserGlossaryTests.test_save_and_load`** [L42-51]: `def test_save_and_load(self)`
- **test `UserGlossaryTests.test_applicable_matches_cjk_substrings_and_latin_words`** [L53-56]: `def test_applicable_matches_cjk_substrings_and_latin_words(self)`
- **class `NotebookTests(unittest.TestCase)`** [L59-84]
- **method `NotebookTests._notebook`** [L60-65]: `def _notebook(self)`
- **test `NotebookTests.test_user_term_is_binding_human_and_shadows_the_model_choice`** [L67-76]: `def test_user_term_is_binding_human_and_shadows_the_model_choice(self)`
- **test `NotebookTests.test_keeper_cannot_change_a_user_term`** [L78-84]: `def test_keeper_cannot_change_a_user_term(self)`
- **class `PipelineTests(unittest.TestCase)`** [L87-118]
- **method `PipelineTests._job`** [L88-89]: `def _job(self, terms)`
- **test `PipelineTests.test_seed_enters_notebook_and_name_table_first`** [L91-103]: `def test_seed_enters_notebook_and_name_table_first(self)`
- **test `PipelineTests.test_no_terms_changes_nothing`** [L105-109]: `def test_no_terms_changes_nothing(self)`
- **test `PipelineTests.test_term_missing_finding_for_a_user_term`** [L111-118]: `def test_term_missing_finding_for_a_user_term(self)`
- **class `GlossaryHTTPTests(unittest.TestCase)`** [L121-168]
- **method `GlossaryHTTPTests.setUp`** [L122-131]: `def setUp(self)`
- **method `GlossaryHTTPTests.tearDown`** [L133-138]: `def tearDown(self)`
- **method `GlossaryHTTPTests.post`** [L140-144]: `def post(self, route, payload)`
- **test `GlossaryHTTPTests.test_save_load_and_job_snapshot`** [L146-168]: `def test_save_load_and_job_snapshot(self)`

