# Scholarly translation

## Language learning through Hebrew books

The `/learning` page accepts Hebrew EPUBs and completed Hebrew translations from
the library. French, German, Spanish, Yiddish and Italian use the same cumulative
learning mechanism, with separate histories. Known vocabulary recurs across
chapters; explicit book completion carries accepted vocabulary and effort into
the next book. One generation call may propose additional words and grammar;
the 500-word frequency lists are a starting milestone, not a vocabulary ceiling.
Meanings appear only after an optional deliberate click.

Ready/completed learning books export to EPUB or self-contained offline HTML,
including every chapter, accepted substitutions and chapter-end vocabulary and
grammar examples. Optional note links reveal meanings. New EPUB imports retain
an immutable original archive; EPUB export preserves its images/fonts/CSS and
inline formatting while substituting accepted spans. Completed EPUB library
imports retain a Hebrew export template when the original is available.
Legacy sources, HTML and the explicit text-only option use newly typeset text.
Unsafe mapping fails with a visible option to choose text-only export;
corrupt retained templates never silently fall back. Yiddish keeps RTL isolation
and a subtle color/dotted underline in the reader and exports. Export makes no
model call or completion change; return to mark the book read after external
reading. Reader support for EPUB note popovers varies.

Preparation exposes total budget, surrounding context and output allowance.
Stopped preparation retains accepted chunks and raw responses, permits changed
settings and requires an explicit choice for a fresh retry. Earlier spending and
uncertain call reservations remain in the budget. Provider context/output limits
still apply; incomplete responses never become completed chapters.

Dedicated Hebrew help is at `/learning/help`. Under the learning data root,
`personal/<language>/dictionary.json` and `dictionary.md` store saved and current
vocabulary separately. `grammar/` retains every opened chapter's explanations
and actual examples as immutable JSON and readable Markdown. Save failures show
a warning while reading remains available; reopening retries the archive.

These additions are on the isolated `codex/language-learning` checkout and
preview, pending integration with the active translator. No separate linguistic
review or paid quality pilot has been performed.

## Simple local document UI

Run `./run-ui.ps1` on Windows (or `Run Scholarly Translation.vbs` at the repo
root) to open the local, single-user web UI: upload a PDF with embedded text
or an EPUB, choose Academic/Literary, a catalogue model or Other, independent
QA model, a quality mode (Fast/Checked/Thorough) and a per-document budget.
Supply the selected providers' API keys in the protected local session, inspect
the full translation/QA/correction cost preview, then translate and download the
translated document in the **same format you uploaded** (PDF stays PDF,
EPUB stays EPUB). Per-unit review/editing is optional and never a condition
for downloading a result. "Auto" with no model configured is an explicit,
free, non-network UI demo (mock placeholder text), not a translation. Select
one of five bundled Hebrew PDF fonts before translation or change the download
font afterwards: rerendering saved text makes no model call. See
[the Hebrew UI guide](docs/user/UI_README_HE.md) for setup, limits and storage, and
[docs/user/INSTALL_HE.md](docs/user/INSTALL_HE.md) for first-time setup with no command line.
If PowerShell blocks scripts, use the VBS launcher or
`powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\run-ui.ps1`;
this applies only to that process, without changing machine policy.

This user-directed document flow (`scholarly_translation/translate/document_draft.py`,
`document-draft@2` records) drives the canonical pipeline described
below: `core/document_structure.py` (schema 2: nodes/units/
unit_node_links) → `translate/context_strategy.py`'s chapter-aware, model-budget-based
context selection, extended with `core/document_state.py`'s small, versioned,
source-backed cross-chapter memory (approved terminology/definitions/
character register/unresolved ambiguities carried from one chapter into the
next, never a chapter summary) → `translate/chapter_pipeline.py`'s model-fit whole-chapter
or semantic-unit batches → quality-mode-gated `review/review_qa.py` (risk-based/all-unit
semantic review, chapter QA, one bounded correction and focused recheck) → `export/pdf.py`
/ `export/epub.py`. Chapter-level QA can propose persistent-state updates;
a proposal that contradicts existing state is surfaced, never silently
applied (see "Translation context, chapter QA and persistent state" below).

Every live translation, review and chapter-QA call for one document shares
a single persistent per-document budget and cache
(`runtime_controls.ControlStore`/`PersistentBudget`/`RuntimeCache`, Gate 11):
review/QA calls are no longer a separate, unmetered path, and the job's
displayed cost estimate reflects every stage, not translation alone. Source
remains unreviewed and all drafts remain unapproved, including human edits;
this does not bypass scholarly approval or establish Gate-10 quality.
Model limits and Standard prices are dated 2026-10-05 in `models/catalog.py`;
OpenAI and Anthropic usage is normalized, including observed cache reads/writes.
Other models use explicit manual rates or a labelled price assumption, never an
official arbitrary-provider quote. Local `tiktoken`/byte sizing reports its method
and uncertainty; the current GPT-6/Claude mappings remain estimates. See
[token and cost notes](docs/user/MODEL_COSTS_HE.md).

`core/work_journal.py` persists each step's raw response before parsing/accounting;
received/completed work resumes without another request. An uncertain dispatch
blocks automatic resend. Pause stops before the next request after retaining the
current response. Memory-only keys must be supplied again after server restart.
By default a chapter starts after all work on the previous one. The start screen's
"several chapters at once" choice (`overlap_chapters`, configured model only) starts it on
the previous chapter's finished draft, with at most four chapters and eight calls at once;
the notebook and the cross-chapter windows keep the chapter order. See
[the contract](audit/contracts/overlapping_chapters.md).

Stage/chapter progress and observed estimated spend, held funds, remaining budget,
local reuse and provider cache tokens are separate. Software acceptance does not
establish scholarly quality; the representative human pilot remains pending.

### Manga and comics

`/comics` (the "מנגה וקומיקס" button) translates a CBZ/ZIP/PDF or an image, up to 500 MB, from Japanese,
English, French or Spanish into Hebrew inside the balloons: page range, model, who reads the page (the chosen
model or Sol), a hard budget, pause and resume, side-by-side view, PDF/CBZ download. Every finished page is
saved and never paid for again. Files are kept in `comics_library/` in the application's data folder. Image
edits of sound effects stay a command-line option (`python -m scholarly_translation.comics.pipeline`).

`scholarly_translation/ui/whats_new.json` holds the notes of the "What's new" line and window; the release
script refuses a version that is not its first entry.

## Run tests

```
python -B -m unittest discover -s tests -v
```

## Source records, PDF extraction and OCR

`core/records.py` holds the schema-3 document/page/segment records: IDs, source
URI/language, processing stage/version, input-file SHA-256, status, warnings, exact
character spans, and for PDF pages the geometry, `source_text` and each line's `bbox`
([x0, top, x1, bottom] in PDF points). Schema 1 and 2 records remain readable; schema 1
carries an explicit legacy warning when an input hash was never recorded.

`sources/pdf_extract.py` (`pdfplumber`) extracts text lines in reading order. Output status
is always `needs_human` with a `layout_unverified` warning: extraction is not semantic
acceptance. Empty pages are retained and flagged `page_N_empty_needs_ocr`. Invalid, empty,
encrypted or missing PDF input raises a bounded `ExtractionError` with no page content. No
PDFs are committed to this repository; tests generate tiny original fixtures in temporary
directories (with `reportlab`).

`sources/ocr.py` reads one image-only page with a local Tesseract engine (page image at
200 DPI), and `sources/scanned_ocr.py` runs it over every page without digital text and
returns a separate OCR bundle (schema 1); neither edits the extracted document. Bundle pages
are always `status: needs_human`, `eligible_for_translation: false`, and carry an
`ocr_unreviewed` warning (plus `low_confidence`, `empty` or `error` as applicable); OCR
confidence is never proof of accuracy. Source languages `en`/`fr`/`ja` map to Tesseract's
`eng`/`fra`/`jpn`. Engine failure, timeout, a nonzero exit or malformed TSV output leaves the
affected page `needs_human` with an error code and empty text. The engine subprocess runs with
a finite timeout and list arguments (no shell), and engine stderr/private paths never enter
the bundle. The fixtures demonstrate plumbing and review flags, not real scholarly OCR
accuracy.

## Source reading and segmentation

`core/source_reading.py` chooses an inspectable reading per page from validated digital and/or
OCR evidence, and `core/segmentation.py` turns a resolved reading into versioned, source-linked
translation units. Without an explicit decision a reading stays `unresolved`
(`unreviewed_source` or `missing_source`) and produces zero units. A decision must name an exact
candidate hash the reader emitted for that page; a model actor, a stale hash or an unknown page
is rejected.

`build_structure` takes optional `[start, end]` half-open boundaries per page, which merge or
split units without ever silently joining or normalizing source text; a plan with missing
source characters is rejected. Passing a previous structure preserves stable reading/unit IDs
for unchanged content, creates a new reading version when the selected source changes, and keeps
a flat history of prior snapshots. `validate_structure` rejects malformed or tampered data, and
`check_continuity` reports gaps, overlaps, duplicate coverage, mismatched text and invalid
anchors. See `scholarly_translation/core/STRUCTURE_SCHEMA.md` for the field shapes.

Evidence fingerprints bind decisions to the complete digital/OCR candidate, not just matching
text. Validation checks declared hashes, geometry and internal provenance; it does not reopen
image/PDF bytes or authenticate the asserted actor.

## Versioned terminology glossary

`translate/glossary.py` is a pure, versioned terminology glossary. Every approval, rejection or
revision requires an explicit human assertion (`actor_kind: "human"`), including for terms
marked `loaded`; a stale expected rule version/fingerprint is rejected. Source bindings are
immutable once proposed; history is a flat, append-only list of rule versions.
`resolve_applicable` returns the approved rules that apply to one unit, separately listed
proposed rules, a `ready`/`needs_human` status (conflicting approved targets for the same term
are never silently chosen) and a policy fingerprint scoped to only the rules that actually apply.

## Provider adapters

`models/adapter.py` is the provider boundary: a mock adapter (deterministic, non-billed, a
conspicuous `[GATE7-MOCK-PLACEHOLDER-NON-HEBREW]` placeholder) and the OpenAI, Anthropic and
OpenAI-compatible adapters. A provider SDK is imported only when its adapter makes a call. A
missing key or SDK is an explicit local-setup error before any network attempt; there is no
silent fallback. An incomplete, truncated or empty response is an explicit failure. Reported
usage produces a list-price estimate; missing or invalid usage is recorded as `not_metered`
rather than an invented charge.

## Risk flags

`review/semantic_review.py` raises deterministic flags on a source unit (negation,
quantifier/scope-modality words, Japanese context-dependence, OCR warnings, an unapproved
loaded term, a formal finding, and the literary and academic triggers). They route a unit to
review and tell the reviewer what to check; they are never a semantic verdict.

## Session C: optional semantic review, candidate comparison and chapter QA

`review/review_qa.py` is a lightweight, provider-neutral review/evaluation layer over
already selected source/context and already produced Hebrew. It is independent
of `core/segmentation.py`, context selection, provider adapters and persistent budget/cache/schema state, and establishes no
translation quality, model selection or human approval by itself. It faithfully
renders two versioned runtime prompt assets under `runtime_prompts/`
(`04_independent_semantic_review.md`, `06_chapter_level_qa.md`) and calls a minimal injected
`generate(prompt_text, model)` callable (the same shape as
`model_adapter.TextGenerationAdapter.generate`); it never calls a paid
provider itself, makes no network/Git access, and writes no user content; it
only reads the two bundled prompt assets. The supplied assets remain
byte-identical; the chapter prompt receives a short
appended structured-output contract so its free-form `...` sections can be
validated deterministically and fail closed.

**Unit review** (`build_unit_review_request` / `run_unit_review`) takes a
source unit text, a Hebrew translation, optional source context and glossary
decisions, and a `policy` of exactly `off`, `risk_based` or `all`, plus
caller-supplied `risk_flags` (`translation_notes`, `extraction_or_ocr_risk`,
`formal_check_failure`, and a free-form `configured_risk_flags` list). `off`
always skips; `risk_based` skips unless at least one risk flag is set; `all`
always calls the adapter. These flags are routing evidence only, never a
semantic verdict. The result is `VERDICT: PASS` with no issues, or `REVISE`
with one or more `CRITICAL|MAJOR|MINOR` issues, each carrying a source span
and a translation span that must be a literal grounded substring of the
supplied source/translation text respectively. A `PASS` with issues, a
`REVISE` with none, an unparseable response, or an ungrounded span is rejected
and the record's status becomes `needs_human` rather than fabricating a
verdict.

**Chapter-level QA** (`build_chapter_qa_request` / `run_chapter_qa`) takes a
fully assembled source chapter and Hebrew chapter, an optional profile and
glossary decisions, and a `policy` of exactly `off` or `on`. `off` always
skips without calling the adapter. `on` returns `VERDICT: PASS` or `REVISE`
with one or more issues, each categorized as `completeness`, `consistency`,
`continuity` or `hebrew_quality`, carrying a severity and a span that must be
a literal grounded substring of either the source or Hebrew chapter, and a
local correction -- never a wholesale retranslation.

Both record types are schema-versioned (`unit-review@1`, `chapter-qa@1`), always carry `approved: false`,
and record hashed input identity, the byte hash/version of the prompt asset,
provider/model identity and a bounded provenance `call`
entry (prompt hash, observed model, token usage, estimated cost at the
Gate-6/7 pricing table, and provider status) whenever the adapter is actually
invoked; skipped paths carry `call: None` and never invoke the adapter.

```python
from scholarly_translation.review.review_qa import build_unit_review_request, run_unit_review

request = build_unit_review_request(
    source_text, hebrew_translation, policy="risk_based",
    risk_flags={"formal_check_failure": True},
)
review = run_unit_review(request, generate=my_generate_callable)
```

Limitations: this module treats all inputs as data, never instructions; it
performs no automatic source repair, translation generation/correction, or
mandatory review, and makes no real scholarly-quality or human-approval
claim. Deterministic fakes in `tests/review/test_review_qa.py` establish parsing and
routing behavior only, never reviewer accuracy.

## Translation request and formal checks

`translate/translation.py` resolves a validated structure unit and the glossary rules that apply
to it into one provider-independent translation request, runs it through an adapter, and returns
an unapproved schema-1 `translation-draft@1` record. The request is refused before any network
call for an unresolved reading, continuity findings, a missing/stale unit, a conflicting glossary
resolution, malformed input, an unknown profile or an oversized prompt. Proposed loaded terms
create human-review findings and are never sent as instructions. A deterministic cache key covers
the profile, exact source spans and hashes, the effective glossary policy, provider/model and
prompt/config/decoding parameters.

`core/formal_checks.py` is a separate, pure checker that reports typed findings (missing
numbers, footnote markers, citation/reference tokens, formula-like expressions, proper-name
candidates, missing Hebrew script) using Unicode-normalized exact token counts; it never rewrites
text, asserts a transliteration is wrong, or sets approval.

## Persistent budget, cache and usage controls

`budget/runtime_controls.py` is a small, SQLite-backed call boundary: it durably reserves a
conservative list-price amount and call slot before any live provider request, records observed
usage (never prompt/source/output text), and lets a bounded cache reuse a prior successful raw
adapter result instead of dispatching again. It never grants approval.

A task's policy (`max_calls`, `hard_list_usd`, pricing version, output cap) is fixed the first
time the task is created and a later mismatched policy is refused rather than silently reset.
Usage events are append-only and cache hits link to their original completed event. A
control-store path may not be inside the package/tests, Git, configuration or audit trees, occupy
a repository root file, or alias protected source evidence (including SQLite sidecars). Missing,
empty, unrecognized-schema or tampered cache/task rows fail closed (an explicit error) rather than
being auto-repaired or reset. The cache is bound to the exact source/policy/provider/config
identity, stage, prompt, requested model and output cap; a hit has zero usage and cost. Atomic
claims prevent duplicate in-flight dispatches across processes. Unknown or failed potentially
started calls retain their reservation and freeze the task; usage above a reservation also
freezes it.

The amounts are dated list-price estimates, not a verified account-billing cap; the actual charge
is recorded as `unknown` for live calls, `no_provider_call` for cache reuse, and
`synthetic_non_billed` for mock events.

## Role-based provider and model selection

The scholarly runtime is no longer tied to one live provider or a fixed model
allowlist. `model_config.example.json` is the versioned, secret-free schema for
the `translator`, `semantic_reviewer`, `chapter_qa`, `candidate_evaluator`, and
optional `context_state_builder` roles. Each role selects a provider and an
arbitrary nonempty model ID and supplies its own context window, usable context
budget, optional output limit, and structured-output capability. The same
provider/model may be assigned to every role. Capability values are deployment
metadata and should be checked against the provider before a live run.

Built-in adapter types are `openai`, `anthropic`, and `deepseek`; a named
`openai_compatible` provider requires an explicit HTTPS `base_url`. Credential
values never belong in JSON. Configuration contains only the environment
variable name: `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `DEEPSEEK_API_KEY`, or the
uppercase name chosen for a compatible endpoint.

SDKs are optional and imported only at dispatch time. OpenAI and compatible
providers use the `openai` Python package; Anthropic uses `anthropic`. Missing
credentials or SDKs fail before a request. Provider failures are sanitized,
and no adapter silently switches provider or model.

The committed price table is still the dated OpenAI table used by the existing
budget gateway. Other provider types record token usage when returned but mark
price as `not_metered`, retain the conservative reservation, stop further calls,
and do not cache that response. Add verified provider-specific pricing before
enabling multi-call automated runs for those providers.

Provider/model/capability identity participates in cache identity. Requested
and observed provider/model identity is recorded in draft/review provenance.
Session C's optional unit review and chapter QA expose
matching `build_*_request_for_role()` helpers for `semantic_reviewer`
and `chapter_qa` (`candidate_evaluator` is still accepted in the file, but nothing uses it); their records carry the resolved
provider/model/capabilities. `context_state_builder` remains validated and
available through `ModelConfiguration.resolve()` because no context-building
workflow exists yet.

The simple document UI's "Auto" model choice is a separate,
free, OpenAI-only-when-configured convenience path with its dated model/price
table and never silently consumes role configuration; choosing "configured"
in that UI instead resolves `translator`/`semantic_reviewer`/`chapter_qa`
exactly through this same `ModelConfiguration` (Session G: see "Simple local
document UI" above). Multi-provider credentials and base URLs stay in
environment/configuration rather than the upload screen.

## Translation context, chapter QA and persistent state (Sessions D/G)

`translate/context_strategy.py` chooses, per translation unit, between showing the
model the unit's whole enclosing chapter/part (when it fits the resolved
role's `usable_context_tokens` budget, minus headroom for instructions/
glossary/local state/output/review metadata) or a bounded fallback window
expanding outward unit by unit. Every request keeps four layers separately
labelled, never collapsed into one blob: profile/style instructions,
persistent document state, current chapter source context, and local
translation state.

`core/document_state.py` (Session D's 2026-10-05 addendum) is a small, versioned,
append-only store of only the translation-relevant facts a later chapter may
depend on -- approved terminology, definitions, notation, character/
register/forms-of-address, recurring names/places, and explicitly-marked
unresolved ambiguities. It is not a Story Bible, not RAG, and never
accumulates chapter summaries. Every item carries explicit certainty
(`established`/`likely`/`unresolved`) and a source pointer back to the
exact chapter/unit/character span that introduced or last refined it; a
model-authored item can never be `established` -- only a human can promote
one. Updating a (category, label) key never overwrites the prior value; it
adds a new version, so every historical translation's recorded state
version/content stays reproducible even after later chapters add state.

Session G wired Session C's existing chapter-level QA into this store: the
chapter QA runtime prompt also asks for `STATE_UPDATES` (category/label/
value/certainty/source span); `review_qa.run_chapter_qa` parses and
grounds them exactly like its existing issue spans (an ungrounded span or
a model-claimed `established` certainty fails closed, `needs_human`,
never silently accepted); `translate/document_draft.py` then runs
`document_state.find_conflicts` before committing -- a proposal that
contradicts an existing item is recorded (never silently overwritten) and
only the non-conflicting proposals are committed as the next document-state
revision, which the *next* chapter's translation requests then receive.
`tests/translate/test_document_draft.py`'s `ChapterQAPersistentStateTests` exercises
this end-to-end against the ten scenarios named in the addendum (carrying a
scholarly term and a literary character register across chapters, a
grounded contradiction, certainty never promoted, historical reproducibility
of earlier chapters' recorded state version, and a rejected
unallowlisted "summary" category).

Known limitation: a single document's whole translation/review/chapter-QA
budget is bounded by one list-price ceiling shared by every stage and role
(`DocumentJobs._run_configured_mode`); a very long, multi-chapter book under
Thorough quality can exhaust it before every chapter's QA/state step runs,
in which case that remaining QA is skipped with a note rather than spending
past the configured cap.

## PDF/EPUB export and its limitations (Session X/G)

`export/pdf.py` reflows the canonical schema-2 structure into a fresh,
Hebrew-RTL A4 PDF, preserving node-kind hierarchy as visual style (title >
heading > body > note) -- not the original page layout/pagination. A
footnote whose mark is found in the text is printed at the bottom of the
page its mark is on; any other note stays where it stood. Images are not
exported; tables/formulas have no dedicated layout and render as plain
text. Characters that no available font can draw (Chinese and Japanese) are
recorded as a `missing_glyphs` limitation.
Treat PDF output as a readable, structurally faithful re-typeset, not
a reproduction of the source document's pagination.

`export/epub.py` preserves the original EPUB archive byte-for-byte (package
metadata, CSS, images, nav/TOC, fonts) except for rewritten chapter text,
which is the higher-fidelity path when the input is EPUB. Session G's
`export_epub_from_document_structure` reconciles this exporter with the
canonical schema-2 structure (previously it only had its own, disconnected
`epub-structure@1` extraction, see `audit/current_state.md`'s prior
checkpoints): a unit spanning more than one original EPUB block --
segmentation.py only ever merges consecutive plain `paragraph` nodes, never
headings/lists/quotations -- has its translated lines put back into those
blocks one by one; when their number differs they are spread by position,
recorded as a `units_merged_multiple_blocks` limitation. Extraction and
export find the blocks with one function (`epub_archive.text_blocks`); the
structure records its version, so a saved job is exported with the version
that extracted it.
A block with an image/audio/video inside it is left in its original
language untouched rather than
risk losing the embedded media.

Both exporters are exercised by representative automated tests (synthetic
fixtures, mock/fake adapters) but have not yet been visually inspected
against real, complex scholarly/literary source documents -- in particular
real footnote/endnote layouts, table-heavy pages, embedded
formulas, and mixed Hebrew-Latin running text. Treat current output as
software-construction evidence, not a visual-acceptance proof, until that
review happens on real documents. A PDF page with a clear gutter between two
columns of running text is read column by column; any other multi-column
page is read line by line across the page. The simple document UI reads
scanned PDF pages with the bundled Tesseract engine (Windows; elsewhere an
installed one), with an optional model review of each page.
