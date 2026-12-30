# `tests/public_site/test_site_static.py`

- Source: [tests/public_site/test_site_static.py](../../../../../tests/public_site/test_site_static.py)
- Kind: python
- Lines: 137

## Module docstring

> Static checks for the public site (C5).

## Imports

### Internal (repo files)

- none

### External (third-party)

- none

### Standard library

- `html` (lines 4)
- `pathlib` (lines 5)
- `re` (lines 2)
- `unittest` (lines 3)
- `urllib` (lines 6)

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

- `DOWNLOAD`
- `PAGES`
- `PROVIDER_LINKS`
- `SITE`

## Classes and functions

- **class `Collector(HTMLParser)`** [L22-40]
- **method `Collector.__init__`** [L23-27]: `def __init__(self)`
- **method `Collector.handle_starttag`** [L29-32]: `def handle_starttag(self, tag, attrs)`
- **method `Collector.handle_endtag`** [L34-36]: `def handle_endtag(self, tag)`
- **method `Collector.handle_data`** [L38-40]: `def handle_data(self, data)`
- **function `load`** [L43-47]: `def load(name)`
- **function `is_external`** [L50-51]: `def is_external(href)`
- **class `SiteStaticTests(unittest.TestCase)`** [L54-133]
- **test `SiteStaticTests.test_pages_exist`** [L55-57]: `def test_pages_exist(self)`
- **test `SiteStaticTests.test_head_basics`** [L59-69]: `def test_head_basics(self)`
- **test `SiteStaticTests.test_english_section_present`** [L71-76]: `def test_english_section_present(self)`
- **test `SiteStaticTests.test_no_external_resources`** [L78-91]: `def test_no_external_resources(self)`
- **test `SiteStaticTests.test_external_links_noopener`** [L93-98]: `def test_external_links_noopener(self)`
- **test `SiteStaticTests.test_keys_provider_links`** [L100-106]: `def test_keys_provider_links(self)`
- **test `SiteStaticTests.test_index_download_placeholder`** [L108-111]: `def test_index_download_placeholder(self)`
- **test `SiteStaticTests.test_privacy_content`** [L113-117]: `def test_privacy_content(self)`
- **test `SiteStaticTests.test_internal_links_resolve`** [L119-133]: `def test_internal_links_resolve(self)`

