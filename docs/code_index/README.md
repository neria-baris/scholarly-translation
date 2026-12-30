# Code index

Generated, deterministic index of the tracked code. Do not edit by hand; the generator is `X:/shared-tools/code-index/python/build_code_index.py` (settings: `.code-index.json` in the repository root, optional).

No paths are excluded (configure `exclude` in `.code-index.json`).

## Regenerate and check

```text
python X:/shared-tools/code-index/python/build_code_index.py          # regenerate
python X:/shared-tools/code-index/python/build_code_index.py --check  # exit 1 if stale, no write
```

Input: `git ls-files` minus the excluded prefixes and minus `docs/code_index/` itself. No code is imported or executed (Python is parsed with `ast`). Output is sorted, has no timestamps, uses `/` separators, LF newlines and UTF-8.

Sources digest: `f61e415a6f588b9856de06fba5a010a9bd787c914074e6e8bb028bd7ae3b5e94`

## Layout

- [FILES.md](FILES.md): every indexed tracked file by directory (kind, size, purpose).
- `files/<path>.md`: one page per code file (`.py`, `.ps1`, `.sh`, `.ipynb`): imports, imported-by, constants, classes and functions with signatures and line ranges.
- [DEPENDENCIES.md](DEPENDENCIES.md): package graph, per-file adjacency, trees per entry-point group, cycles, unresolved and ambiguous imports.
- [FUNCTIONS.md](FUNCTIONS.md): alphabetical function/method/class key (several parts).
- [index.json](index.json): machine-readable data and `sources_digest`.

## Resolution rules and caveats

- Package roots (none: no `src/<pkg>/__init__.py`): `pkg...` resolves under its folder (`pkg/__init__.py` for packages). For `from pkg.x import y`, the edge goes to submodule `y` when it exists, otherwise to `x`.
- Relative imports resolve from the importing file's directory.
- Bare names (`import c1_config`) are resolved in this order, stopping at the first step that finds a file: (1) the importing file's directory; (2) directories added by `sys.path.insert/append/extend` or `sys.path[...] =` when statically evaluable (literals, `Path(__file__).parents[n]`, `/` joins, `os.path.join`, module-level names and literal loop variables; otherwise the longest string-literal prefix that is a repo directory); (3) the paired `tests/<n>` <-> `tools/<m>` directory (same name, or one name ends with `_` plus the other); (4) a unique tracked basename elsewhere (excluding `conftest` and `test_*`). Standard-library names skip steps 3 and 4. Several candidates are reported as ambiguous; nothing is guessed.
- Imports not found anywhere are `stdlib` (`sys.stdlib_module_names`), `external` (third party), or `unresolved` when the name starts with a digit-bearing token shared with tracked modules (such as `c1`, `x6s1`).
- Dynamic imports record string literals of `importlib.import_module`, `__import__` and `spec_from_file_location`; everything else is shown as `dynamic: <expr>`.
- Edges also include shell/PowerShell script invocations (`invoke`) and resolved dynamic imports (`dynamic`). Imports inside functions are marked.
- Notebook code cells are parsed as Python on a best-effort basis; line numbers refer to the concatenated code cells.

## Counts at generation time

- files indexed: 568
- code files: 258
- python files: 255
- classes: 579
- functions and methods (incl. tests): 4292
- internal edges (file to file, with kind and line): 1016
- import statements, internal resolved: 1005
- import statements, internal ambiguous: 40
- import statements, internal unresolved: 0
- import statements, standard library: 1346
- import statements, external: 151
- dynamic imports, internal: 0
- dynamic imports, stdlib/external literal: 2
- dynamic imports, dynamic expression or unresolved: 1
- import cycles (strongly connected components): 4
