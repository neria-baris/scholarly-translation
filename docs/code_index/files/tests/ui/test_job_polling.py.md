# `tests/ui/test_job_polling.py`

- Source: [tests/ui/test_job_polling.py](../../../../../tests/ui/test_job_polling.py)
- Kind: python
- Lines: 84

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
- **class `AutoRetryPollingTests(unittest.TestCase)`** [L19-44] decorators: @unittest.skipUnless(shutil.which('node'), 'node not installed')
- **method `AutoRetryPollingTests.poll`** [L20-30]: `def poll(self, job)`
- **test `AutoRetryPollingTests.test_waiting_for_an_automatic_retry_keeps_polling`** [L32-36]: `def test_waiting_for_an_automatic_retry_keeps_polling(self)`
- **test `AutoRetryPollingTests.test_pause_button_is_offered_while_waiting`** [L38-44]: `def test_pause_button_is_offered_while_waiting(self)`
- **class `DecisionBoxTests(unittest.TestCase)`** [L48-58] decorators: @unittest.skipUnless(shutil.which('node'), 'node not installed')
- **test `DecisionBoxTests.test_same_decision_is_drawn_again_after_the_box_was_cleared`** [L49-58]: `def test_same_decision_is_drawn_again_after_the_box_was_cleared(self)`
- **class `LearningKeyTests(unittest.TestCase)`** [L62-80] decorators: @unittest.skipUnless(shutil.which('node'), 'node not installed')
- **method `LearningKeyTests.save`** [L63-71]: `def save(self, value)`
- **test `LearningKeyTests.test_blank_key_is_not_sent_so_the_saved_key_survives`** [L73-77]: `def test_blank_key_is_not_sent_so_the_saved_key_survives(self)`
- **test `LearningKeyTests.test_real_key_is_sent`** [L79-80]: `def test_real_key_is_sent(self)`

