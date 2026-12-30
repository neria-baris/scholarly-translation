# `tests/core/test_indented_quotes.py`

- Source: [tests/core/test_indented_quotes.py](../../../../../tests/core/test_indented_quotes.py)
- Kind: python
- Lines: 105

## Module docstring

> INDENTED-QUOTES: block quotations set off by indentation alone become ``quotation`` nodes.

## Imports

### Internal (repo files)

- `from scholarly_translation.core import document_structure` -> [scholarly_translation/core/document_structure.py](../../scholarly_translation/core/document_structure.py.md) (line 8, via unique basename)

### External (third-party)

- none

### Standard library

- `unittest` (lines 6)

### Unresolved internal-looking imports

- none

### Ambiguous imports (several candidate files)

- `from core.test_cjk_structure import BODY, INDENT, LEFT, RIGHT, _nodes, _page, _rows` (line 9): `scholarly_translation/core/__init__.py`, `tests/core/test_cjk_structure.py`

### Dynamic imports

- none

### sys.path additions

- none

## Imported by

- none

## Top-level constants

- `JA`
- `JA_Q`
- `QUOTE`

## Classes and functions

- **function `_kinds`** [L16-17]: `def _kinds(*pages)`
- **function `_body`** [L20-21]: `def _body(n, x0=LEFT, text=JA)`
- **class `IndentedQuotationTests(unittest.TestCase)`** [L24-57]
- **test `IndentedQuotationTests.test_japanese_block_quotation_between_paragraphs`** [L25-30]: `def test_japanese_block_quotation_between_paragraphs(self)`
- **test `IndentedQuotationTests.test_sentence_end_inside_a_latin_quotation_does_not_split_it`** [L32-40]: `def test_sentence_end_inside_a_latin_quotation_does_not_split_it(self)`
- **test `IndentedQuotationTests.test_two_line_quotation_set_off_by_space`** [L42-47]: `def test_two_line_quotation_set_off_by_space(self)`
- **test `IndentedQuotationTests.test_two_indented_lines_without_space_stay_paragraph_text`** [L49-52]: `def test_two_indented_lines_without_space_stay_paragraph_text(self)`
- **test `IndentedQuotationTests.test_quotation_continuing_from_the_previous_page`** [L54-57]: `def test_quotation_continuing_from_the_previous_page(self)`
- **class `NotAQuotationTests(unittest.TestCase)`** [L60-101]
- **test `NotAQuotationTests.test_right_column_of_a_two_column_page`** [L61-67]: `def test_right_column_of_a_two_column_page(self)`
- **test `NotAQuotationTests.test_lines_beside_a_drop_capital`** [L69-74]: `def test_lines_beside_a_drop_capital(self)`
- **test `NotAQuotationTests.test_running_header_and_footer_in_the_margin_do_not_set_the_body_edge`** [L76-81]: `def test_running_header_and_footer_in_the_margin_do_not_set_the_body_edge(self)`
- **test `NotAQuotationTests.test_page_whose_lines_join_two_japanese_columns`** [L83-86]: `def test_page_whose_lines_join_two_japanese_columns(self)`
- **test `NotAQuotationTests.test_list_item_continuation_lines`** [L88-91]: `def test_list_item_continuation_lines(self)`
- **test `NotAQuotationTests.test_centered_display_lines_share_no_edge`** [L93-96]: `def test_centered_display_lines_share_no_edge(self)`
- **test `NotAQuotationTests.test_body_edge_needs_a_share_of_wide_lines`** [L98-101]: `def test_body_edge_needs_a_share_of_wide_lines(self)`

