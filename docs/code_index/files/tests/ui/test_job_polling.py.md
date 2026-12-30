# `tests/ui/test_job_polling.py`

- Source: [tests/ui/test_job_polling.py](../../../../../tests/ui/test_job_polling.py)
- Kind: python
- Lines: 134

## Module docstring

> Node checks: polling through an automatic retry, and saving an empty key on the learning page.

## Imports

### Internal (repo files)

- none

### External (third-party)

- `tests` (lines 8)

### Standard library

- `json` (lines 2)
- `re` (lines 3)
- `shutil` (lines 4)
- `subprocess` (lines 5)
- `unittest` (lines 6)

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

- **function `_node`** [L11-15]: `def _node(script)`
- **class `AutoRetryPollingTests(unittest.TestCase)`** [L19-94] decorators: @unittest.skipUnless(shutil.which('node'), 'node not installed')
- **method `AutoRetryPollingTests.poll`** [L20-31]: `def poll(self, job)`
- **test `AutoRetryPollingTests.test_waiting_for_an_automatic_retry_keeps_polling`** [L33-37]: `def test_waiting_for_an_automatic_retry_keeps_polling(self)`
- **test `AutoRetryPollingTests.test_an_answer_for_a_document_the_user_left_is_dropped`** [L39-47]: `def test_an_answer_for_a_document_the_user_left_is_dropped(self)`
- **test `AutoRetryPollingTests.test_a_dead_server_is_named_and_leaving_a_deleted_job_frees_the_form`** [L49-63]: `def test_a_dead_server_is_named_and_leaving_a_deleted_job_frees_the_form(self)`
- **test `AutoRetryPollingTests.test_the_footer_says_what_is_known_about_an_update`** [L65-76]: `def test_the_footer_says_what_is_known_about_an_update(self)`
- **test `AutoRetryPollingTests.test_the_learning_page_keeps_polling_after_one_failed_answer`** [L78-86]: `def test_the_learning_page_keeps_polling_after_one_failed_answer(self)`
- **test `AutoRetryPollingTests.test_pause_button_is_offered_while_waiting`** [L88-94]: `def test_pause_button_is_offered_while_waiting(self)`
- **class `DecisionBoxTests(unittest.TestCase)`** [L98-108] decorators: @unittest.skipUnless(shutil.which('node'), 'node not installed')
- **test `DecisionBoxTests.test_same_decision_is_drawn_again_after_the_box_was_cleared`** [L99-108]: `def test_same_decision_is_drawn_again_after_the_box_was_cleared(self)`
- **class `LearningKeyTests(unittest.TestCase)`** [L112-130] decorators: @unittest.skipUnless(shutil.which('node'), 'node not installed')
- **method `LearningKeyTests.save`** [L113-121]: `def save(self, value)`
- **test `LearningKeyTests.test_blank_key_is_not_sent_so_the_saved_key_survives`** [L123-127]: `def test_blank_key_is_not_sent_so_the_saved_key_survives(self)`
- **test `LearningKeyTests.test_real_key_is_sent`** [L129-130]: `def test_real_key_is_sent(self)`

