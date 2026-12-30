# `tests/learning/test_learning_render.py`

- Source: [tests/learning/test_learning_render.py](../../../../../tests/learning/test_learning_render.py)
- Kind: python
- Lines: 117

## Module docstring

> Offline fixtures for learning_render; pure string transforms, no model calls.

## Imports

### Internal (repo files)

- `from scholarly_translation.learning.contracts import LearningError` -> [scholarly_translation/learning/contracts.py](../../scholarly_translation/learning/contracts.py.md) (line 4, via unique basename)
- `from scholarly_translation.learning.render import render_chunk, render_recap` -> [scholarly_translation/learning/render.py](../../scholarly_translation/learning/render.py.md) (line 5, via unique basename)

### External (third-party)

- none

### Standard library

- `unittest` (lines 2)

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

- none

## Classes and functions

- **function `source_units`** [L8-12]: `def source_units()`
- **function `generated_chunk`** [L15-24]: `def generated_chunk(edits=None)`
- **class `RenderChunkTests(unittest.TestCase)`** [L27-89]
- **test `RenderChunkTests.test_yiddish_direction_and_combining_marks_preserved`** [L28-34]: `def test_yiddish_direction_and_combining_marks_preserved(self)`
- **test `RenderChunkTests.test_source_mismatch_refused_even_at_renderer_boundary`** [L36-40]: `def test_source_mismatch_refused_even_at_renderer_boundary(self)`
- **test `RenderChunkTests.test_renders_escaped_fragment_with_occurrence_id`** [L41-47]: `def test_renders_escaped_fragment_with_occurrence_id(self)`
- **test `RenderChunkTests.test_source_text_outside_edit_rendered_verbatim`** [L49-51]: `def test_source_text_outside_edit_rendered_verbatim(self)`
- **test `RenderChunkTests.test_no_edits_renders_plain_escaped_units`** [L53-56]: `def test_no_edits_renders_plain_escaped_units(self)`
- **test `RenderChunkTests.test_heading_unit_rendered_as_heading_tag`** [L58-60]: `def test_heading_unit_rendered_as_heading_tag(self)`
- **test `RenderChunkTests.test_escapes_html_special_characters_in_source`** [L62-66]: `def test_escapes_html_special_characters_in_source(self)`
- **test `RenderChunkTests.test_escapes_malicious_gloss_and_replacement`** [L68-74]: `def test_escapes_malicious_gloss_and_replacement(self)`
- **test `RenderChunkTests.test_click_support_mode_marks_class_and_no_inline_gloss_span`** [L76-79]: `def test_click_support_mode_marks_class_and_no_inline_gloss_span(self)`
- **test `RenderChunkTests.test_invalid_support_mode_rejected`** [L81-83]: `def test_invalid_support_mode_rejected(self)`
- **test `RenderChunkTests.test_edit_referencing_unknown_unit_rejected`** [L85-89]: `def test_edit_referencing_unknown_unit_rejected(self)`
- **class `RenderRecapTests(unittest.TestCase)`** [L92-113]
- **test `RenderRecapTests.test_empty_recap_renders_plain_hebrew_note`** [L93-96]: `def test_empty_recap_renders_plain_hebrew_note(self)`
- **test `RenderRecapTests.test_populated_recap_renders_items`** [L98-106]: `def test_populated_recap_renders_items(self)`
- **test `RenderRecapTests.test_escapes_malicious_recap_content`** [L108-113]: `def test_escapes_malicious_recap_content(self)`

