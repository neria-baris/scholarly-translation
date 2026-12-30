# `audit/support/prepare_gate10_candidates.py`

- Source: [audit/support/prepare_gate10_candidates.py](../../../../../audit/support/prepare_gate10_candidates.py)
- Kind: python
- Lines: 211

## Module docstring

> Prepare unapproved, reproducible source candidates from local public PDFs.

## Imports

### Internal (repo files)

- none

### External (third-party)

- `pdfplumber` (lines 15)

### Standard library

- `argparse` (lines 7)
- `collections` (lines 12)
- `hashlib` (lines 8)
- `html` (lines 9)
- `json` (lines 10)
- `pathlib` (lines 13)
- `re` (lines 11)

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

- `SPECS`

## Classes and functions

- **function `digest`** [L28-29]: `def digest(value)`
- **function `japanese_chars`** [L32-33]: `def japanese_chars(value)`
- **function `write_json`** [L36-38]: `def write_json(path, value)`
- **function `chunks`** [L41-55]: `def chunks(reading, language)` - Keep exact full-line slices; all boundaries still require human review.
- **function `prepare`** [L58-203]: `def prepare(root, output_name)`

