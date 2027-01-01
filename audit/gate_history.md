
## Gate 0 | historical 2026-09-29 (time unknown) | imported 2026-09-29T09:24:51.806127+00:00

**Gate 0 - environment and access: FIX (superseded)**

Historical card from the earlier session, 2026-09-29; original time-of-day unavailable.
- Prompt and both policy documents read; report and three-language synthetic text saved in GATE_0.md.
- Claude Code 2.1.268 executable; authentication reported loggedIn=true / Pro. Live inference, model availability and quota not verified.
- Python execution and UTF-8 document checks passed; Python 3.9.13 and Node 20.19.0 available; no product tests.
- Git main at caea85d; GitHub remote configured; initial tree clean; only GATE_0.md added; no commit or push; server state not checked.
- No ZIP or sample PDF; proposed ignored input paths inputs/fr/, inputs/en/, inputs/ja/.
- Zero additional model calls; conductor cost and total time not_metered.
- Proposed next step was bounded live Claude verification and PDF fixtures. Stopped without starting Gate 1.
The PDF condition is superseded by the user's explicit instruction: PDFs do not block Gate 0.

Full prior report preserved at `audit/raw/20260929T092338Z-gate0-prior.md`.

## Gate 0 | 2026-09-29T09:24:51.806127+00:00

**Gate 0 - environment and live Claude handoff: PASS WITH WARNINGS**

- Verified: Astra -> Claude Code CLI -> repository README -> independent Astra comparison. Claude used Read; returned the exact first heading; exit status 0.
- Models reported: claude-sonnet-5; CLI usage also includes claude-haiku-4-5-20251001.
- Usage: one live CLI invocation, 6.156 seconds, reported list-price cost $0.0137952 under a $0.25 CLI cap. Actual subscription charge and conductor usage: not_metered.
- Changes: updated GATE_0.md; added append-only audit histories and timestamped evidence. No product implementation, web use, or README modification.
- Git: main, baseline caea85dc16ab752658bcc5d20a4904825835bf27; no tracked source changes. Gate documentation remains uncommitted; no push. Remote freshness and ongoing push authorization remain unverified.
- Warnings: list-price usage is not proof of an actual subscription charge; the CLI reported auxiliary Haiku usage. Sample PDFs are a later-gate prerequisite, not a Gate 0 failure.
- Next step: stop for user review. Gate 1 has not started.

## Gate 0 | 2026-09-29T09:36:46.686261+00:00 | housekeeping

**Gate 0 housekeeping: PASS WITH WARNINGS**

- Live Claude verification remains PASS (exit 0, exact README heading, reported Sonnet plus auxiliary Haiku usage); no new model invocation.
- Reviewed the complete pending reports, audit evidence and instruction change; no unrelated files, credentials, private PDFs or excessive raw output found. Prior FIX is retained as a labeled diagnostic history, not a failed implementation.
- Added missing standing audit/Git rules to prompt_codex_cli_astra_conductor_translation_build_he.md; existing policy remains authoritative for existing usage fields and exclusions.
- Branch main and intended origin verified. git ls-remote and git fetch origin main succeeded; remote baseline caea85dc16ab752658bcc5d20a4904825835bf27 equals local HEAD; ancestry check passed. No remote configuration changed.
- Closure: create the Gate 0 commit, then a separate audit receipt with its hash; normal push of these two commits is user-authorized subject to final checks. Commit/push outcomes follow in the receipt and final response; this card does not claim a future push succeeded.
- Remaining warnings: reported model cost is a list-price estimate, not an actual-charge verification. Sample PDFs are a later-gate prerequisite and do not block Gate 0.
- Gate 1 has not started; stop after Git closure.

## Gate 0 | 2026-09-29T09:39:26.913106+00:00 | AGENTS.md follow-up

**Gate 0 instruction follow-up: PASS**

- Added concise root AGENTS.md: conductor/builder roles, source-of-truth links, explicit gate approval, append-only audit, conductor-owned Git, explicit remote/destructive authorization, scoped inexpensive execution, secret exclusions and conflict escalation.
- Verified all three linked policy/specification files exist. No implementation or model calls.
- Earlier housekeeping commits were already pushed before this request arrived; preserve published history. Create a separate local Gate 0 follow-up and audit receipt. Prior two-commit push authorization does not cover these new commits.
- Gate 1 has not started. Stop after local commits and clean-tree verification.

## Gate 0 | 2026-09-29T09:44:18.129968+00:00 | workflow reconciliation

**PASS (instruction review; Git closure follows).** Pending AGENTS follow-up pushed and verified at remote. Active instructions now use one canonical supervised-autonomy rule with navigational references; historical approval rules remain only as past audit evidence. Diff review and link/rule checks are required before commit. Model calls: 0; conductor usage not_metered. Next: synchronize instruction commit, then Gate 1.

## Gate 1 | 2026-09-29T09:49:11.427837+00:00 | first acceptance

**FIX.** Offline skeleton written; 18 unit tests pass, but real CLI inspect fails on Japanese output and validation/config/usage checks are incomplete. No PDF or translation-quality claim. One Sonnet invocation, reported $0.3234798 list-price estimate, actual charge not_metered. Next: one targeted fix and independent retest. No commit of failed implementation.

## Gate 1 | 2026-09-30T16:04:39.214787+00:00 | acceptance

**Gate 1 ? PASS (software acceptance; Git closure follows).**
Deliverable: runnable offline CLI, stable document/page/region/segment identity, source location/language, schema 2 stage/hash/status/warnings, explicit schema 1 reader, atomic JSON store, configurable mock provider and append-only usage.
Evidence: `python -B -m unittest discover -s tests -q` ? 41 pass; demo with config.example.json and inspect succeed including Japanese; producer/consumer source spans/hash and adapter substitution pass. No paid runtime API. Contracts: gate_1.md, data_spine.md.
Failures/fixes: G1-A1/A2 preserved; UTF-8/config/validation repairs completed, Sol corrected config echo and added current data spine (G1-A3). Synthetic fixture and mock are not scholarly/PDF quality evidence; JSON store is single-process.
Usage: Sonnet 2 observable CLI calls (G1-C1/G1-C2), 359.922 seconds, $1.0399862 total reported list-price estimate; actual subscription charge unknown. Sol usage/cumulative turns unknown; Opus/Astra 0. No additional model call for approval. CLI estimate limits do not prove a hard cap on subscription charges.
Git: intended Gate 1 files reviewed/committed/pushed through verified normal main workflow; final hash/sync is recorded at the next boundary. Next: Gate 2 digital PDF component on permissible fixture.

## Gate 2 | 2026-09-30T16:21:24.348461+00:00 | software acceptance

**PASS (construction fixture; Git closure follows).** Digital PDF CLI produces schema 3 source-linked text/bboxes/page renders and a side-by-side escaped HTML comparison; schemas 1/2 remain readable. Contract: contracts/gate_2.md. Evidence: 59 unit/negative/contract tests pass; actual two-page PDF CLI extract/inspect exit 0; both page PNGs visually checked against all expected lines, heading, footnote, citation, numbers and formulas. Stable IDs, relocated source bytes, changed versions/hash, blank/encrypted/corrupt PDF and geometry checks pass.
Fixes: G2-A1/A2; lazy dependency loading and required PDF geometry corrected directly by Sol. Limitations: basic reading order/layout_unverified; no multicolumn/Japanese vertical or real scholarly quality proof. No automatic semantic approval.
Models: Sonnet 1 call G2-C1, actual claude-sonnet-5 plus reported auxiliary Haiku, 245.828 s; $0.6193292 reported list-price estimate, actual charge unknown; Sol usage unknown, Opus/Astra 0. Builder exit 0; temporary launcher delivery printing failed cp1252 after audit capture, fixed locally (not a model failure). 25 tools exceeds soft 20 guidance, below instruction limit 60; no hard subscription cap claimed.
Git: intended diff reviewed; commit/synchronization receipt follows. Next: local OCR on image-only fixtures; real quality remains preliminary.

## Gate 3 | 2026-09-30T17:14:20.090688+00:00 | retrospective configured-engine finding

**FIX (superseded by acceptance below).** G3-C1 delivered OCR; 79 initial tests and then 80 boundary tests passed. Configured best-language directory CLI returned page-level malformed_output despite engine exit 0. A small deterministic reproduction showed plain text rather than TSV: standalone traineddata lacks configs/tsv. No Gate 3 PASS was granted on unit tests alone. Source images and needs_human guards remained intact. Next: explicit TSV renderer flag, real regression and retest (G3-A3); no extra model call.

## Gate 3 | 2026-09-30T17:14:20.094521+00:00 | construction acceptance

**PASS (software construction; Git closure follows).** Deliverable: public ocr-pdf CLI, local Tesseract fallback on selected pages, immutable base extraction plus OCR schema-1 bundle with PDF/image hashes, engine/language/model identity, image and PDF word boxes/spans, warnings and per-page errors. Contract: contracts/gate_3.md.
Evidence: 81 unit/contract/negative/integration tests exit 0, including installed real engine and standalone-weight regression; en/fr/ja CLI runs exit 0 (1.672/1.671/1.922 seconds) on six actual image-only PDF pages. Exact word span slices/PDF bounds/source preservation verified; clear sentinels recognized; degraded English/French empty and Japanese low_confidence. Rendered degraded French and clear Japanese images visually checked. Engine/timeouts/malformed/low-confidence outcomes retained for human review; digital pages skipped by default.
Fixes: G3-A1/A2/A3 preserved; finite timeout/geometry checks, explicit TSV renderer and accurate not_selected skip reason completed directly by Sol. No second model or debate.
Warnings: synthetic fixtures establish no real scholarly OCR accuracy; Japanese engine spacing is retained and no reconstruction is approved; all OCR pages needs_human and eligible_for_translation=false. Tesseract is locally installed in Program Files (requested location ignored); weights/inputs/cache/output remain uncommitted.
Models/cost: Sonnet 1 external call G3-C1, actual claude-sonnet-5 plus reported auxiliary Haiku, 264.5 seconds, exit 0, verified implementation value by tests/live CLI; $0.7346634 reported list-price estimate, actual subscription charge unknown. Sol cumulative usage/time/charge unknown; Opus/Astra 0. No paid runtime API. 22 tools exceeds soft 20 guidance, below instruction limit 60; no hard subscription-dollar cap claimed.
Git: reviewed intended diff only; verified gate commit/push and separate receipt follow. Next: STOP before Gate 4, as explicitly requested by user; no Gate 4 contract or implementation started.

## Gate 3 | 2026-09-30T17:17:05.311813+00:00 | verified Git closure

**PASS (software construction).** Acceptance evidence above: 81 tests and live en/fr/ja OCR fixtures; source preservation and human-review guards pass. Gate commit 3a1577b77cad0ad5f2552dd60ae659cc145ebf17 normally pushed and remote equality verified; intended diff/credential-pattern checks passed, tree clean. One Sonnet call, reported list estimate $0.7346634, actual charge/Sol usage unknown, Opus/Astra 0. No real scholarly accuracy claim. Next: STOP before Gate 4 as requested; Gate 4 not started.

## Gate 4 | 2026-09-30T17:50:24.151666+00:00 | preflight checkpoint

**BLOCKED (instruction ownership / Git preflight, not a software failure).** Gates 1-3 remain passed; main synchronized at a5aa8f82598d477820a7a6ebeeeeb846e233c3db. Three unexpected instruction changes reviewed (AGENTS.md, ARCHITECTURE.md, model strategy); user confirmation pending. Gate 4 contract/implementation not started; no new tests or external model calls, Sol usage unknown. Git operations stopped under repository rule; files preserved untouched. Next: clarify intentional adoption, then verified instruction commit and Gate 4 source/segmentation contract.

## Gate 4 | 2026-09-30T17:57:17.704801+00:00 | documentation preflight resolved

**PASS for documentation verification only; Gate 4 software not yet implemented.** User confirmed intended package. Exact package/baseline hashes and full proposed documentation diff checked, no discrepancies. Source handoff map adopted; profiles deferred to Gates 6-7, scholarly only. Previous preflight BLOCKED preserved. Model calls 0; Sol usage unknown. Intended documentation/audit commit and normal synchronization follow; next define smallest Gate 4 source-resolution/segmentation contract.

## Gate 4 | 2026-09-30T18:51:44.071102+00:00 | PASS (software construction)

- Deliverable: validated digital/OCR source alternatives, explicit human-selected readings, exact source-linked line/merge/split units and complete revision history. Contracts: contracts/gate_4.md, gate_4_fix.md; immutable Document schema 3/OCR schema 1 -> derived structure schema 1. No profile/literary/translation implementation.
- Evidence: 109 tests pass (12.526s); six original and 25 focused provenance/replay probes pass. Public CLI unresolved 2 pages/0 units -> synthetic human decisions 12 units -> merge 11 units -> persisted inspect with zero findings; source bytes unchanged. Gate-3 live construction bundles en/fr/ja validate and remain unresolved without human choice. Producer/consumer/current/history negatives reject bad hashes, page bindings, anchors, stale decisions, omissions/duplicates and model actors.
- Failures/fixes: G4-A1/G4-C1 passing basic suite exposed six contract gaps; G4-A2/G4-C2 repair failed (5 errors/1 failure). Reassessed locally; Sol G4-A3 shared validation and independent evidence/text hashes pass. No repeated model retry/escalation.
- Usage: Sol conductor internal model/tokens/time unknown; Sonnet 2 scoped calls (actual claude-sonnet-5) with auxiliary Haiku usage reported in both CLI invocations (internal auxiliary call count unknown), 650.453s model wall time. Observed Gate 4 work window: 49.7 minutes. Opus 0, Astra 0. Reported list-price estimate $1.894693; actual charges/quota unknown, no hard actual-charge cap claimed. IDs/usage: model_calls.jsonl and attempts.jsonl.
- Warnings: construction fixtures do not prove scholarly OCR/translation accuracy. Human fixture decisions are simulated. Pure consumer checks declared evidence/internal consistency, not image bytes or actor authentication. Default source lines do not resolve scholarly paragraph order/footnote association; real ambiguity stays human-owned.
- Git: 129debaa9f922258ae810f5a42032c30f6117115 reviewed/committed and normally pushed to the verified intended origin/main; remote hash equality and clean tree verified. Separate receipt preserves this hash without self-reference.
- Next: Gate 5 small terminology/approved-memory contract under supervised autonomy; no human decision needed for routine transition.

Receipt preflight 2026-09-30T18:53:02.444701+00:00: trailing blank-line check corrected by this append-only note; gate acceptance and synchronized code commit unchanged.

## Gate 5 | 2026-09-30T19:19:22+00:00 | software verified, Git ownership hold

**BLOCKED for gate closure (unexpected unrelated edit).** Versioned source-bound glossary, explicit human reviews, scoped applicable-policy fingerprint and exact human-approved memory are implemented behind pure functions and the terminology CLI. Contract: contracts/gate_5.md. 125 tests pass (12.492s latest), including constructed PDF/structure/CLI round trip, negative history and actor cases, affected-rule invalidation and unrelated-unit reuse. Synthetic decisions are not real scholarly approval. One Sonnet CLI invocation with reported auxiliary Haiku usage, 356.25s and $0.9519952 list estimate; actual charge/Sol usage unknown, Opus/Astra 0. Intended Gate-5 diff reviewed; no gate commit/push yet because tests/test_structure.py contains an unattributed EOF blank line outside Gate-5 ownership. That line remains untouched. Next: obtain exact disposition of the unrelated line, then staged review and verified Git closure; advance only after clean tree.

## Gate 5 | 2026-09-30T19:21:00+00:00 | ownership resolved, construction acceptance

**PASS for software construction; Git closure follows.** User authorized exact removal of the unrelated EOF blank line; tests/test_structure.py matches HEAD, and complete unstaged diff passes whitespace check. The preceding BLOCKED card is superseded only for this ownership issue. Acceptance remains 125 passing tests and scoped memory invalidation; real glossary/translation judgments remain human-owned. One Sonnet invocation as recorded above, actual charge unknown; no additional model call. Stage only Gate-5 code, tests, contract, documentation and audit, then verified commit and normal push before Gate 6.

## Gate 5 | 2026-09-30T19:26:42.341486+00:00 | BLOCKED (concurrent writer / integration and Git closure)

This-session checkpoint supersedes no historical evidence silently. Glossary/approved-memory working implementation exists under contracts/gate_5.md; G5-A1 defects and G5-A2 local repair recorded. Last suite: 132 tests passed in 13.500s; final tree verification pending after latest CLI guard. One Sonnet CLI call, auxiliary Haiku reported, 356.25s, $0.9519952 list estimate; actual charge/Sol usage unknown, Opus/Astra 0. Another writer changed shared tests and append-only audit and claimed approval absent from this conversation. Gate-5 code/audit remain uncommitted; no PASS for gate closure, no Gate 6. Next: user assigns one active conductor, then inspect exact current diff, rerun relevant checks and perform normal verified Git closure. Real scholarly judgments remain unapproved.

## Gate 5 | 2026-09-30T19:45:31+00:00 | construction acceptance after sole-conductor verification

**PASS for software construction; Git closure follows.** User chose this session as sole conductor. The preceding concurrent-writer BLOCKED card is resolved, and both sessions' G5-A1/A2 evidence remains preserved. Complete current-tree suite passes 134 tests (13.043s), including exact source/unit/version/policy memory binding, scoped invalidation, history corruption, conflicting memory targets, and CLI protection of source PDF bytes. Public CLI uses synthetic human selections and approvals; no real scholarly quality claim. One Sonnet CLI invocation with reported auxiliary Haiku usage, 356.25s, $0.9519952 list estimate, actual charge/Sol usage unknown; Opus/Astra 0. Intended paths and staged diff require final Git review, commit and normal verified push before Gate 6.

## Gate 5 | 2026-09-30T20:01:22+00:00 | verified Git closure

**PASS (software construction).** Acceptance: 134 tests pass, source-linked versioned terminology and exact approved memory meet Gate-5 contract on synthetic fixtures. Real scholarly approvals remain human-owned. Source commit a355837f3fac92c1ab5086963f752af15a774753 and audit receipt 522bcb79d8a242b1fb54b841c339ab17b0431f10 normally pushed to verified intended origin/main; post-push remote equality and clean tree confirmed. One Sonnet CLI invocation with reported auxiliary Haiku usage, $0.9519952 list estimate; actual charge/Sol usage unknown, Opus/Astra 0. Next: Gate 6 first-translation contract; no paid runtime provider enabled.

## Gate 6 | 2026-10-01T02:53:11+00:00 | BLOCKED (required runtime credential)

**BLOCKED for Gate-6 acceptance.** Diagnostic request/result schema, mock adapter, optional `gpt-6-luna` Responses adapter and public CLI are implemented under contracts/gate_6.md. Full suite: 168 tests pass (12.610s); public mock probe succeeds with unapproved, non-billed placeholder. G6-A1/A2 preserve initial defect and local repair evidence. No real OpenAI call occurred: OPENAI_API_KEY is absent in process/user/machine environment and optional SDK is not installed. One small synthetic live call remains mandatory for PASS. One successful Sonnet builder invocation with auxiliary Haiku reported, $0.5961736 list estimate and actual charge unknown; one sandbox connection failure had no observed model use. Sol internal usage unknown; Opus/Astra 0. Intended diff remains uncommitted and unpushed under the central prompt's BLOCKED rule; Gate 5 main/origin synchronization is unchanged. Next: when key is locally available, install optional SDK, verify live-call preflight, run exactly one bounded probe, record usage, rerun acceptance and perform reviewed normal Git closure. Gate 7 has not started.

## Gate 6 | 2026-10-01T04:03:21+00:00 | PASS for software acceptance, Git closure follows

The preceding credential BLOCKED card is superseded for acceptance. G6-R1 completed exactly one real synthetic gpt-6-luna Responses probe: status completed_unapproved, 3.969s, 18 input/7 output tokens, $0.0000053 standard list estimate, actual charge unknown. The result is unapproved and proves provider access/usage plumbing only, not scholarly translation quality. Full suite 168 tests pass (13.621s); public mock and live CLIs both worked. G6-C1/C2 and G6-A1/A2/A3 retain builder failure, builder cost, local repair and live evidence. Developer reported list estimate $0.5961736 from one successful Sonnet invocation with auxiliary Haiku; Sol usage/actual charge unknown, Opus/Astra 0. Git diff review, commit and verified normal push remain before Gate 7.

## Gate 6 | 2026-10-01T04:25:38+00:00 | verified Git closure

**PASS.** Full and staged diff checks passed; 168 tests and the one G6-R1 live diagnostic meet the written software acceptance. Commit b241f67d57d04df9a5aa79811230e8310a49771e was normally pushed to verified intended origin/main; post-push fetch confirms hash equality and a clean tree. Only synthetic provider access was demonstrated; scholarly quality remains unapproved. Gate 7 may start under supervised autonomy.

## Gate 7 | 2026-10-01T05:38:41+00:00 | PASS for software acceptance, Git closure follows

Source-bound scholarly first-draft job, bounded same-reading context, applicable approved glossary prompt, mock/OpenAI text boundary, exact policy/cache identity, conservative shared runtime budget and deterministic formal findings work through a public CLI. Full suite: 213 tests pass (13.501s); public mock CLI succeeds. G7-C1 builder cost $1.3226808 reported list estimate, actual charge unknown, with auxiliary Haiku; G7-A1/A2 retain initial 203-test failure (2 failures/1 error) and focused local repair. Three real synthetic gpt-6-luna calls G7-R1/R2/R3 produced Hebrew `draft_unapproved` results for en/fr/ja, zero formal findings and no human approval; 306 input/38 output tokens total, $0.0000496 standard list estimate under $0.01, actual charge unknown. No retries; key removed after process run. These source records use synthetic PDF envelopes and simulated source/glossary decisions, so they demonstrate software construction, not real PDF extraction or scholarly meaning. Sol internal usage unknown, Opus/Astra 0. Review complete/staged diff and normally commit/push before Gate 8.

## Gate 7 | 2026-10-01T05:45:05+00:00 | verified Git closure

**PASS.** Complete and staged Gate-7 paths reviewed; whitespace and credential-prefix checks passed. The 213-test suite and three bounded synthetic language probes meet the written software acceptance. Commit 9d016fbdcc2606b55f2f95cde7eaff889ee12ff9 was normally pushed to the verified intended origin/main. Post-push fetch confirms local/remote hash equality and a clean tree. Translation meaning and human approval remain unverified. Gate 8 may start under supervised autonomy.

## Gate 8 | 2026-10-01T06:12:32+00:00 | PASS for software acceptance, Git closure follows

Conditional risk routing, canonical Gate-7 draft binding, exact source-to-target critic claims, false-positive display, one correction with formal recheck, and unresolved human handoff work through the public mock CLI. Full suite 233 tests passes (13.385s); saved synthetic en/ja drafts remain unapproved. G8-C1 builder used $1.9372894 reported list estimate, actual charge unknown, including auxiliary Haiku; G8-A1/A2 preserve the initial two failures and focused repair. Runtime provider calls 0, Opus/Astra 0, Sol usage unknown. Software construction is accepted; fake lexical review is not evidence of real semantic accuracy. Complete Git review and normal commit/push before Gate 9.

## Gate 8 | 2026-10-01T06:18:52+00:00 | verified Git closure

**PASS for software construction.** Full and staged diffs reviewed; whitespace and staged credential-pattern checks passed. Final 233-test suite and public mock CLI meet the written offline acceptance. Commit 35ba2acf33b627c53de2509e5953ebff83ba460c was normally pushed to verified intended origin/main. Post-push fetch confirms local/remote hash equality and a clean tree. Real semantic accuracy and human approval remain unverified. Gate 9 may start under supervised autonomy.

## Gate 8 | 2026-10-01T06:23:47+00:00 | architecture correction before Gate 9

The preceding PASS lacked the versioned review-policy/cache identity required by ARCHITECTURE.md. G8-A3 adds it without changing draft/source or granting approval. Targeted 21-test and full 234-test suites pass; reviewed Git closure follows. The earlier receipt remains a valid record of its then-observed checks, not evidence this dependency was already implemented.

## Gate 8 | 2026-10-01T06:26:15+00:00 | architecture correction verified Git closure

**PASS with G8-A3 correction.** Reviewed complete/staged seven-path diff, passed whitespace and credential-pattern checks, then normally pushed commit fa95651ba3463e6483c5b586775a29657c2aba43 to intended origin/main. Post-push fetch verifies hash equality and clean tree. The versioned review policy/cache identity is now in request, result and test. Gate 9 may start.

## Gate 9 | 2026-10-01T07:20:26+00:00 | PASS for offline software construction, Git closure follows

Local review page, explicit per-unit human decision with source/draft/review hashes, and escaped bilingual HTML export work through three public CLI commands. The page shows source PDF/OCR evidence, Hebrew, flags, glossary and correction history; it can download a decision JSON but cannot approve by itself. Targeted 19 and full 253 tests pass (14.429s). One ignored synthetic test-only decision was accepted and exported; no real person approved a translation. G9-C1 Sonnet builder with auxiliary Haiku reported $2.1967838 list estimate, actual charge unknown; G9-A1/A2 preserve initial duplicate-decision failure and focused repair. Runtime calls 0, Opus/Astra 0, Sol usage unknown. Browser visual inspection was blocked by automatic approval review of a personal Edge window; generated HTML and public CLI were checked offline. Real scholarly quality and human review remain pending. Review full/staged diff and normally commit/push before Gate 10.

## Gate 9 | 2026-10-01T07:26:05+00:00 | final offline recheck, Git closure follows

After adding source-evidence output protection and a source-unit anchor in export, the full 253-test suite passed again (14.203s) and the public synthetic export succeeded. The earlier software acceptance remains preliminary for real visual appearance and human judgment. Review complete/staged diff and normally commit/push.

## Gate 9 | 2026-10-01T07:29:41+00:00 | final decision-history recheck, Git closure follows

Prior and latest decision records now verify their own content hashes before supersession/export. The full 253-test suite passes again (13.387s), including tampered-history rejection. Software construction remains unapproved for real scholarly quality and visual browser appearance. Reviewed Git closure follows.

## Gate 9 | 2026-10-01T07:32:14+00:00 | verified Git closure

**PASS for offline software construction.** Complete and staged ten-path diffs reviewed; whitespace and credential-pattern checks passed. The final 253-test suite and public synthetic render/decision/export CLI meet the software acceptance. Commit bda6f337e54fd1352468515b76075116e255a5e8 was normally pushed to intended origin/main; post-push fetch confirms local/remote hash equality and a clean tree. Actual human approval, visual browser appearance and scholarly quality are not established. Gate 10 may assess real pilot prerequisites.

## Gate 10 | 2026-10-01T08:17:36+00:00 | PRELIMINARY software checkpoint; full quality gate BLOCKED

The deterministic `evaluate-pilot` CLI validates a human-labeled manifest and computes per-language/genre error, correction-time, cost and latency metrics with per-unit context/critic comparisons. Distinct fully reviewed source segments determine the 72/24 thresholds; the report never selects a model or routing policy. G10-C1 and G10-A1/A2 record the builder and focused conductor verification repair. Final full suite: 291 tests passed in 13.578s; tests use synthetic annotations and demonstrate software arithmetic only. Six licensed public source candidates are indexed, with retrieval/genre caveats. No actual source spans or Hebrew references have expert approval, and no blinded MQM labels, correction times or bounded real model comparison exist. Thus the requested Gate-10 per-language quality recommendation and transition criterion are **not met**. Sonnet builder reported $1.5686432 list estimate (actual charge unknown); runtime calls 0, Opus/Astra 0, Sol usage unknown. Commit the reviewed harness as explicitly preliminary, then pause at Gate 10 pending genuine gold evidence and human evaluation.

## Gate 10 | 2026-10-01T08:34:34+00:00 | final offline recheck; status unchanged

An approved Hebrew reference must contain Hebrew script. The added negative test passes; final full suite is 292 tests in 13.852s. This supersedes the earlier test count, not the preliminary/BLOCKED quality decision. No new paid call. Reviewed preliminary Git checkpoint follows.

## Gate 10 | 2026-10-01T08:40:23+00:00 | accounting correction; status unchanged

Staged review separated direct expert MQM findings from critic true positives and counted those findings in the critical-error metric. Targeted 40 and full 293 tests pass (14.725s); severity key order is deterministic. Prior 291/292-test results remain historical checkpoints. No real gold set or model comparison; full Gate 10 stays BLOCKED.

## Gate 10 | 2026-10-01T08:45:56+00:00 | preliminary checkpoint Git receipt

The reviewed offline harness and source-candidate index were committed as `b703dbba1b477059092165238c1e5caf4a52b038`, normally pushed to authorized origin/main, fetched, and verified equal with a clean tree before this receipt. Final full suite: 293 tests. **Gate 10 remains BLOCKED for quality acceptance**; no genuine 72-segment gold set, expert MQM evaluation, measured model comparison or routing recommendation exists. The commit is an unapproved software checkpoint, not a quality-pass version.

## Gate 10 | 2026-10-01T09:40:12+00:00 | corpus preparation complete; quality BLOCKED

Under the user request to continue, G10-A3 acquired six publisher PDFs and prepared 72 distinct local candidates (24 per language) and 18 two-page context plans. Independent checks pass for six PDF hashes, 62 re-extracted readings, 72 exact nonoverlapping spans, 18 page-bound contexts and 108 image links. Seven source-page visual spot checks informed crop geometry; all source/reference/word-count/MQM approvals remain empty. Technical mathematics, history-of-mathematics and poor-OCR coverage is absent. G10-A4 closes renamed duplicate-source-span inflation; focused 42 and full 295 tests pass (14.627s). Public real-PDF extraction succeeds; public evaluator rejects the candidate schema. Contract audit/contracts/gate_10_corpus.md; evidence audit/gate_10_corpus_preparation.md. New paid/model calls 0; Sol usage not metered. Preparation acceptance met; full Gate 10 BLOCKED on human evidence and measured comparison. Review and commit only preliminary metadata/helper/correction; no Gate 11 transition.

## Gate 10 | 2026-10-01T09:47:16+00:00 | preliminary corpus checkpoint Git receipt

Complete/staged eleven-path diffs, exact staging, whitespace, credential-pattern and append-only-history checks passed. Commit `628fca1adcffbcddda775308dc83c90d34a22cd7` was normally pushed to checked intended origin/main; fetched remote equality and a clean tree verified. No PDF, excerpt, page image, gold reference or label was staged. Full 295-test software result and independent corpus checks stand; Gate 10 quality remains BLOCKED. Next required evidence is expert-approved sources/Hebrew references, representative sampling and blind measured comparison. This receipt records preparation closure, not quality acceptance.

## Gate 11 | 2026-10-01T10:52:45.290966+00:00 | Gate Card: software PASS, Git closure BLOCKED

Gate 11 independent software acceptance PASS; Git closure BLOCKED pending ownership/authorization of six concurrent UI files. Final established repository suite plus Gate 11: 338 tests passed in 17.760s (runner wall 17.766s); focused 128 previously passed in 3.563s. Earlier discovery 341 included three concurrent UI tests and is superseded for Gate-11-only accounting; the provisional two-UI-test statement was incorrect. The first explicit-module runner omitted discovery's fixture import path (three import errors, 273 tests); corrected its ignored helper only. Final integrity validation reconciles attempted/settled counts, outstanding holds, observed spending and frozen state with durable reservations/settlement events. Public CLI outputs/gate11_demo_v2: translation plus critic/corrector reserve and settle exactly three synthetic dispatches under one fixed task, repeated commands add three linked cache hits with zero current usage/cost, zero outstanding hold and zero paid provider calls. Corrected reviews remain corrected_unapproved; Gate-9 resolver accepts cached provenance without granting approval. Metadata-event privacy and public read-only status verified. Initial capitalized fixture remains superseded bypass evidence. G11-C1: one Sonnet invocation with auxiliary Haiku, 561.141s, $1.902547 reported list estimate (ceiling $3), actual charge unknown. Sol local corrections/verifications not metered; Opus/Astra 0, runtime paid calls 0. No second builder call. Input manifest gate_11_builder_scope.json is preserved as the original pre-send snapshot; its not_sent status describes the initial rejected attempt, followed by explicit user approval and actual G11-C1 recorded in histories/model events. Six unexpected files appeared around 10:30-10:35 UTC; no Git mutation performed. User clarification asks permission to preserve UI files and commit only intended Gate 11 paths. Latest known synchronized base remains a770b8316855371da04992c8c9effa5f3739cfc4; no claim of committed/clean/pushed Gate 11. Gate 10 human quality remains BLOCKED: no gold references/blind expert judgments, coverage gaps or measured model comparison. Dated list reservations are not account billing guarantees.

Unexpected paths: UI_README_HE.md, run-ui.ps1, scholarly_translation/gui.py, scholarly_translation/web_ui.py, tests/test_web_ui.py, audit/contracts/ui_local.md.


## UI-SIMPLE | 2026-10-04T13:17:34.849140+00:00 | Gate Card: software PASS, browser limitations recorded

User-directed upload-to-download flow implemented with separate unapproved/source-unreviewed document-draft@1 records. PDF text/EPUB spine input; actual model/effort/cap settings; durable reservations/raw cache; progress/recovery; immediate escaped HTML/TXT downloads; optional revisioned edits. Removed sidebar, stage tracker and generic command fields from homepage. First tall visual layout was reduced so upload/translate fit on the observed laptop viewport; 390x844 settings/result/review layout also inspected. Demo explicitly says no translation/API. Windows launcher syntax/dependency imports verified, including project runtime fallback; updated Hebrew guide and architecture boundary.

Evidence: UI-SIMPLE-A1/A2; focused 64 tests in 7.616s; full 363 tests in 27.333s; final HTTP seven tests in 4.277s after unused command-config removal. First engine Windows sharing failure and HTTP fixture indentation repair remain preserved above. Browser confirms sample completion, saved optional edit, model/effort choice, preferences and reopening a saved result. Browser extension denied automated file chooser setFiles (Allow access to file URLs unavailable); download event capture timed out. Automatic approval review rejected general Edge download-history inspection over unrelated private filenames. No workaround attempted. Uploaded bytes and both attachment formats/content are verified through guarded HTTP tests; end-to-end browser picker/download capture remains unverified. No paid quality/account-access test.

Sol single local writer; new Sonnet/Opus/Astra/runtime paid calls 0, list runtime test cost 0, Sol usage unknown. Existing Gate-11 Sonnet invocation remains separately recorded; no new builder. Gate-10 human quality BLOCKED, no model winner/research approval or OCR/layout-reconstruction claim. Complete diff, append-only logs, JSONL, credential-pattern and whitespace checks pass. Intended origin/main fetched and equal to main 2574e01; Git closure now proceeds with a focused Gate-11 dependency commit then UI commit and receipt. Prior ownership blocker is resolved by tracked UI commits and explicit user repair request; intentional UI work stays pending during dependency commit, no intermediate clean-tree claim.

## Gate 11 | 2026-10-04T13:20:00+00:00 | dependency commit receipt

Commit 912593237e8df77a057f1284461c73537e5f0ac5 records the reviewed/passing persistent controls and historical audits. Fourteen explicit staged paths matched reviewed working content; whitespace/privacy and fetched-base checks passed. Prior ownership blocker resolved; remaining UI paths are authorized intentional integration. UI documentation/commit and ordinary push follow before final clean-tree receipt. No paid runtime request or additional builder invocation.


## Gate 11 / UI-SIMPLE | 2026-10-04T13:23:18.603047+00:00 | final Git receipt

Gate-11 dependency 912593237e8df77a057f1284461c73537e5f0ac5 and simple-document UI c5f754b354ff9d540476dabd6572131a2b9c2ee5 normally pushed to verified authorized origin/main (https://github.com/neria-baris/scholarly-translation.git). Complete diffs reviewed; fourteen dependency and sixteen UI staged paths matched reviewed working content. Whitespace, append-only histories/JSONL and credential-pattern checks passed; no ignored inputs/results/keys staged. Ancestry checked, no divergence or unexpected changes. Fetch verified main=origin/main=c5f754b354ff9d540476dabd6572131a2b9c2ee5 and clean tree before this receipt. Receipt's own hash is intentionally not embedded.

Software acceptance: full 363 offline tests pass (27.333s), focused 64 (7.616s), final HTTP seven (4.277s). Desktop/390x844 layout, clearly labeled demo completion, optional saved edit, model/processing preferences and saved-result reopening observed. HTTP upload/download attachment content passes. Browser file selection denied by extension permission; download-event capture timed out and general history inspection was automatically rejected over unrelated private filenames. Those browser capture limits remain recorded; no bypass or paid API test. Current-code owned preview http://127.0.0.1:54984/ (session 4937) left open as deliverable, prior previews stopped. Gate-11 software Git blocker resolved; Gate-10 human quality remains BLOCKED, no approved scholarly output/model winner/release claim. New builder/adviser/paid runtime calls 0; Sol usage not metered. Final receipt push/equality/clean verification follows without further feature work.

## Session C | 2026-10-04T14:05:43.7546992+00:00 | software PASS, Git closure follows

**PASS for offline software construction.** Optional unit review supports explicit `off`, `risk_based` and `all` modes; candidate experiments accept two or three anonymous translations and preserve `NO_CLEAR_WINNER`; chapter QA is explicitly `off`/`on` and returns only grounded local issues/corrections. Three supplied runtime prompts are versioned byte-identical assets with hashed identity; free-form sections receive appended parse contracts. Records are unapproved, input/policy/prompt/provider/model provenance is explicit, malformed or ungrounded model output fails closed, and skipped paths make no adapter call. Focused 31 tests pass in 0.094s; full 394 pass in 27.758s with one existing skip; compile, whitespace and asset-hash checks pass. SC-C1 Sonnet plus auxiliary Haiku took 294.150s and reported $0.8383876 list estimate; actual charge unknown. Runtime paid calls 0; Sol usage not metered; Opus/Astra 0. Real reviewer compliance/accuracy, scholarly quality and human approval remain unverified. Review exact/staged paths, commit and normally push before the receipt; Gate 10 remains BLOCKED on genuine expert evidence.

## Session C | 2026-10-04T17:32:09.7461546+00:00 | verified Git closure

**PASS for offline software construction.** Reviewed feature commit `fd5c852af241c6705ab4ec1bbb0d6ff5ac36b7cb` was normally fast-forward pushed to the authorized `origin/main`; a post-push fetch verified exact local/remote equality and a clean worktree. Thirteen explicitly staged paths contained only the Session C contract, module, three LF-pinned supplied prompt assets, 31-test suite, README and append-only audit/checkpoint records. Staged whitespace, JSONL, secret-pattern, prompt-hash and ancestry checks passed. Final acceptance remains 31 focused and 394 full offline tests with one existing skip. No paid runtime call, model choice, human approval or scholarly-quality claim was made. Gate 10 remains BLOCKED on genuine expert evidence. The receipt commit's own hash is verified after creation rather than embedded here.
## PROVIDER-MODEL | 2026-10-04T14:09:56.2295443Z | Gate Card: software PASS, Git closure pending

Session E contract implemented as an independent product slice. Versioned JSON assigns arbitrary model IDs and per-model capability metadata to translator, semantic reviewer, chapter QA, candidate evaluator and optional context-state roles. OpenAI Responses, Anthropic Messages, DeepSeek chat-compatible and named OpenAI-compatible adapters share one result boundary; credentials remain named environment references, custom URLs reject embedded credentials, and missing setup has no fallback. Translation and semantic-review CLI resolve role configuration, preserve legacy mock/OpenAI commands, bind provider/model/capabilities into cache identity and record requested/observed provenance. Existing prompt, segmentation, QA and context logic are unchanged.

Evidence PM-E-A1/A2: builder connection refused before execution (PM-E-C1: zero tokens/cost/value); Sol local implementation. New mocked tests cover role independence/reuse, capability override, four adapter dispatch paths, missing credentials, no fallback, cache identity and priced/unpriced durable behavior. Focused 122 pass; full 378 pass in 27.509s, one established skip; whitespace check passes. No live runtime provider call. Non-OpenAI price tables are not invented: token usage is retained, pricing is `not_metered`, the reservation remains/further calls stop, and the response is not cached. Compact whole-document browser flow remains explicitly OpenAI-only; multi-provider role configuration is exposed through JSON and scholarly CLI, without low-level API settings on the upload screen. Gate 10 quality remains BLOCKED; no model winner or release-quality claim. Reviewed commit/push receipt pending.

## PROVIDER-MODEL | 2026-10-04T17:42:41.1456277Z | upstream integration PASS

The unpublished Session E commit was rebased onto verified Session C receipt 4bf8482 after origin advanced. Both append-only histories and model/attempt events were preserved. Session C's actual optional unit review, candidate comparison and chapter QA now resolve `semantic_reviewer`, `candidate_evaluator` and `chapter_qa` through the shared configuration, can build the configured adapter only on invoked paths, and record requested/observed provider/model plus capability provenance. Prompt assets, routing, strict parsing and unapproved status are unchanged; skipped policies still make no call. PM-E-A3 focused 158 and full 412 tests pass in 24.463s with one established skip. No live runtime call. Prior 378-test Session E result is superseded for final combined acceptance. Integration commit and ordinary push remain pending.

## PROVIDER-MODEL | 2026-10-04T17:46:34.2724439Z | verified Git closure

Feature commit `a705e0a51ad8bb3b19ed9644cf7b0c69a7934631` contains the reviewed Session E contract, role configuration/example, provider adapters, translation/review/Session-C consumer integration, tests, documentation and append-only audit evidence. Eighteen paths were reviewed; staged whitespace, JSONL, append-only-prefix, credential-pattern, full-diff and ancestry checks passed. The commit was rebased only while unpublished onto verified Session C receipt `4bf8482`, then normally fast-forward pushed to authorized `origin/main`. Post-push fetch verified exact HEAD=origin/main equality `0 0` and a clean tree. Final acceptance is 158 focused and 412 full offline tests (24.463s; one established skip), zero live runtime calls, and no quality/model-winner claim. This receipt's own commit/hash is intentionally recorded by the following equality check rather than self-embedded.

## INTEGRATION-BOOTSTRAP | 2026-10-04T18:32:32.8673597Z | continuity software PASS

Minimal CLAUDE.md points to existing policy/checkpoint and the authoritative D/X/F/G file; handoff helper resolves the repository from its own path, validates required files/Claude, supports non-launching ValidateOnly and starts a separate native Claude background session only on actual handoff. Syntax and ValidateOnly pass. Existing main baseline 412 tests pass. No model call or competing audit/workflow introduced. Git closure follows; next action is sequential A integration after fresh verification, then B and independent D/X under existing limits.
## SESSION-A | 2026-10-04T17:50:29Z | Gate Card: software PASS, local Git closure follows

Default structure output is now versioned `structure@2`: conservative logical nodes for part/chapter/section/subsection/heading/subheading/paragraph/scene break/quotation/list/note/caption/formula/bibliography/page furniture, exact page-reading spans and PDF/OCR anchors, document order and parent hierarchy, explicit unit-to-node links, persisted semantic-unit policy, and source-exact paragraph reconstruction. Semantic units group adjacent paragraphs toward a 2,000-word heuristic, prefer structural boundaries and split oversized text at sentence boundaries. French/Japanese markers and non-space Japanese sizing are bounded heuristics, not semantic claims. Schema-1 artifacts remain validated and can start a fresh schema-2 lineage with a legacy fingerprint; existing unit shape and downstream terminology/memory/translation/review flows remain compatible.

Evidence: SESSION-A-A1/A2; focused structure 39 tests and final full 375 tests passed in 26.071s, with one optional OCR-weight test skipped. Negative tests reject hierarchy/order/policy/unit-node-link tampering; digital/OCR/unresolved, revision history, source continuity and local UI source/glossary paths pass. First oversized fixture exceeded page geometry and was corrected; first conductor mapping embedded node IDs in units and broke exact translation-memory shape, so links moved to a separate collection. One UI structure-stage allowlist was extended from schema 1 to schemas 1/2. No runtime provider call or scholarly quality claim.

Development calls: initial sandboxed Claude attempt failed after 179.994s with connection refused and zero tokens/cost. User then explicitly approved one restricted Claude Code invocation: Sonnet plus auxiliary Haiku, 1,336.161s, $4.6888078 reported list estimate, actual subscription charge unknown. Builder authored the first implementation without tests; Sol performed the focused repair and all verification, usage not metered. Opus/Astra 0.

Git: branch `agents/run-it`, base `36fbbf04e22bae2643b91956940c81a7cd2fc6ed`; complete diff/privacy/whitespace review passed. During the run `origin/main` advanced by four commits to `633c33d`; Session A did not merge/rebase other branches and is intentionally not pushed under the authorization limited to `origin/main`. Local focused commit and clean-tree verification follow. Gate 10 human quality remains BLOCKED and unaffected.

## SESSION-A | 2026-10-04T17:57:10Z | local Git receipt

Reviewed implementation/audit commit `8bc29b20a26f981b258fa9af91730a42ebef40c9` records the exact 15-path Session-A set after the passing 375-test suite, JSONL parsing, credential-pattern scan, staged-path equality and whitespace checks. The worktree was clean immediately after that commit. Branch `agents/run-it` is one local commit ahead and four commits behind current `origin/main=633c33d`; it has no upstream and was not pushed. No merge/rebase/force operation occurred. This short receipt's own hash is intentionally recorded only by final Git verification.

## INTEGRATION-A | 2026-10-04T18:36:48.879980+00:00 | software PASS

Validated clean A branch 8bc29b2/d7b6723 and scoped diff; isolated full 375 tests pass (31.290s, one skip). Merge into main 59235ee plus C/E produced only shared audit/checkpoint conflicts. Both append-only tails retained with base-prefix checks; no source or product conflict. Combined full 424 tests pass in 22.277s. B remains independently verified (375 tests, 29.246s, one skip), unmerged. Continuity bootstrap commit 59235ee syntax/ValidateOnly verified. Runtime/model calls 0; Sol quota/charges unknown. Reviewed A merge commit and authorized normal push follow. Source/quality limitations unchanged; Gate 10 human evidence BLOCKED.
## Gate 12 | 2026-10-04T14:09:17.6773072Z | Gate Card: software PASS, Git closure follows

**Gate and goal:** versioned `scholarly` and `literary` translation profiles from the supplied runtime prompt pack. **Built:** closed profile IDs and stable style prompts; explicit glossary/approved-decision, local-state, broader-source-context and TARGET UNIT layers; profile/context/prompt/config cache and provenance identity; structured `TRANSLATION` plus nullable `translation_note`; public CLI literary selection. Existing `translation-draft@1`/schema 1 stays compatible through additive fields, and all drafts remain unapproved. Architecture's earlier one-profile deferral is explicitly superseded only for this user-directed profile gate.

**Tests and evidence:** G12-A1/A2; baseline 88 focused tests; final 57 translation tests pass in 1.130s and full 375 tests pass in 30.922s with one unrelated existing skip. Negative coverage rejects unknown profiles and malformed/oversized supplied context; deterministic tests prove target-only instructions, glossary integration, structured uncertainty output, and cache changes for profile/prompt/config/context revisions. Runtime paid calls 0. G12-C1 was one Claude Code invocation: Sonnet with auxiliary Haiku, 631.031s, $1.3716102 reported list estimate below the $2 cap, actual charge unknown; Sol usage not metered, Opus/Astra 0. Contract wording `model_turns_hard: 1` meant one external builder invocation, but the CLI reported 48 internal turns; this accounting ambiguity is preserved as a deviation and no second call occurred.

**Limits/Git/decision:** No context selector, provider redesign, literary semantic-review policy, UI, chapter QA, real translation-quality test or human approval. Review components remain historically scholarly-oriented and are deliberately unchanged under this task's boundary. Complete six-path implementation/contract diff and added CLI correction reviewed; whitespace has only Git line-ending notices. **Decision: PASS for offline software construction;** exact staging and branch commit remain before closure. Gate 10 human quality remains BLOCKED independently.

## Gate 12 | 2026-10-04T17:35:56.2045346Z | verified branch-commit receipt

**PASS for offline software construction and requested branch closure.** Eleven explicit implementation, test, contract and audit paths were staged after complete and staged diff review; JSONL parsing, append-only-history prefixes, credential-pattern scan and whitespace checks passed. Commit `64f7ca6f77677add0c6943d25eba871f4be5cf83` records the versioned scholarly/literary profile gate on `agents/run-it-de649c23`; the worktree was clean immediately after that commit. Final evidence remains 57 focused and 375 full offline tests passing (one unrelated existing skip), with zero paid runtime provider calls. This isolated branch has no configured upstream and was not pushed; `origin/main` remains the known base at 36fbbf0. Receipt commit hash is intentionally not embedded in itself. Gate 10 human-quality BLOCKED status is unchanged.

## Gate 12 | 2026-10-04T17:38:28.8541358Z | upstream-status correction; integration stopped

The preceding receipt's `origin/main` statement was stale and is superseded only for remote status. Final verification found that another authorized session had pushed Session C commits `fd5c852`/`4bf8482` at 20:31–20:34 Asia/Jerusalem while this branch was closing. `agents/run-it-de649c23` is now two commits ahead and two behind `origin/main`; neither is an ancestor of the other. Gate-12 implementation and receipt commits remain intact and the worktree is clean, but no push, merge, rebase or guessed reconciliation was attempted. Software PASS stands; integration is stopped on the documented unexpected divergence for the later coordinated merge order.

## INTEGRATION-B | 2026-10-04T18:40:50.532460+00:00 | software PASS; reviewed Git closure follows

A merge a35d3ab normally pushed and fetched; main/origin equality 0 0 and clean tree verified. B isolated 375 tests pass (29.246s, one skip). Sequential B merge preserves both audit tails, both profiles and E role metadata. Resolved translation request signature, cache identity, canonical revalidation and result parsing by combining B context/profile inputs with E provider/capabilities and unpriced stops. CLI accepts literary and configured roles. Combined full 436 tests pass in 22.222s. Runtime/model calls 0, quota/charges unknown. Source/quality limits remain, Gate 10 BLOCKED. D/X await checked contracts/common base.

## SESSION-G | 2026-10-05T04:48:02Z | software PASS, local Git closure follows

**Scope:** final integration/repair per audit/claude_integration_conductor.md plus the 2026-10-05 persistent-state addendum; no redesign. **Fixed concrete integration defects, not features:** (1) `document_draft.py`'s per-document budget (`TranslationBudget`) covered translation only; `review_qa.py` unit-review/chapter-QA calls bypassed it entirely (unmetered, uncapped real spend) and never touched the existing persistent `runtime_controls.ControlStore`/cache at all. Replaced with one shared `ControlStore` task per document covering translate+unit-review+chapter-qa; `job["estimated_cost_usd"]` now updates from that store after every stage instead of staying frozen at `0.0`. (2) The worst-case budget reservation and `RuntimeCache`'s cache-key both hard-coded the single global `OPENAI_MAX_OUTPUT_TOKENS` constant regardless of a resolved role's own configured `capabilities.max_output_tokens` (`model_config.py`); `PersistentBudget`/`TranslationBudget.reserve()` now accept the real per-task/per-call output cap (`runtime_controls.py`, `translation.py`). (3) Wired Session C's chapter QA into Session D's `document_state.py`: extended `06_chapter_level_qa.md`/`review_qa.py` with a grounded, certainty-limited `STATE_UPDATES` structured-output section (never `established` from a model); `document_draft.py` now translates chapter-by-chapter, commits non-conflicting proposals via `document_state.find_conflicts`/`commit_update` between chapters, and threads the resulting state into the next chapter's translation requests. (4) Reconciled `export_epub.py`'s disconnected bespoke `epub-structure@1` path with the canonical schema-2 `document_structure` (new `export_epub_from_document_structure`, positional node matching, `units_merged_multiple_blocks` limitation) and wired `epub_extract.py` into `document_draft.py`/`web_ui.py`/`ui.html`/`ui.js`, so EPUB upload -> translate -> same-format download now works end-to-end (previously refused).

**Tests/evidence:** full suite 527 -> 549 tests pass (`python -B -m unittest discover -s tests`, `.venv` runtime with pdfplumber/reportlab/Pillow); new `tests.test_document_draft.ChapterQAPersistentStateTests` (10 tests, one per addendum scenario), two new budget/cache-wiring integration tests, two new real EPUB end-to-end tests (Auto and configured/thorough), five new `review_qa.py` STATE_UPDATES tests, five new `export_epub_from_document_structure` tests (translated text, multi-block merge limitation, 1:1 heading/list/quotation mapping, structure/archive-mismatch fail-closed, schema-version guard). Independently smoke-tested the live server (`scholarly_translation.web_ui`) end-to-end over HTTP: uploaded a real EPUB fixture, ran an Auto-mode job to completion, downloaded it, and confirmed the rebuilt archive is a valid zip with RTL attributes and the translated text correctly substituted into both a heading and a paragraph.

**Limits/decision:** did not build real per-model/per-provider pricing (only OpenAI is priced at all; this was already true before G and remains a documented limitation, see README.md's new "Translation context, chapter QA and persistent state" and "PDF/EPUB export and its limitations" sections); did not visually validate either exporter against real complex documents (footnotes, tables, formulas, mixed Hebrew-Latin) -- documented as an open limitation, not fixed. No redesign, no RAG/embeddings/Story Bible, no new orchestration. Runtime/model calls: 0 paid provider calls (mock/fixture-only plus the live local-server smoke test above); Claude Code usage not independently metered. **Decision: PASS for offline software construction;** staging/branch-commit and push follow. Gate 10 human quality remains BLOCKED and unaffected.

## SESSION-G | 2026-10-05T04:55:00Z | verified push receipt

Commit `55ae999c9c65a8954dd388879d6ca6a4e26db22c` records the Session-G integration set (22 paths) on `main`, built on `15426ec` (verified `origin/main` immediately before commit, no divergence). Pushed as a normal fast-forward; post-push fetch confirms `main == origin/main == 55ae999`. Working tree clean except two items intentionally left untouched and unstaged: `.claude/` (harness-managed) and `AUTOMATION_WORK_PLAN_HE.md` (a different, not-yet-owned future-phase plan that explicitly defers to this session; not authored or claimed by this session).

## 2026-10-05T05:39:57.642018+00:00 | AUTOMATION-1 | PASS (supersedes initial FIX)

- Contract: `audit/contracts/automation_1.md`; plan authorized plus model/key/cost addendum.
- Built: model catalogue/custom assumptions, offline tiktoken sizing, model-aware runtime costs, independent translation/QA fit, per-call caps, usage/truncation/credential-injection boundary.
- Verification:580 tests,33.590s, no paid runtime calls; complete diff/privacy/whitespace review. `AUTO1-SOL-VERIFY`; `AUTO-1-C1`/`AUTO-1fix-C1`.
- Cost:two observable Sonnet CLI invocations/list$4.8100636, actual subscription billing unknown; conductor not_metered; Opus0/Astra0.
- Git:main from e333fd3; intended verified origin, normal commit/push pending receipt.
- Limits: software acceptance only. UI/automation slices remain; real expert Gate10 pilot blocked. Next:commit/push receipt, then AUTOMATION-2.

## 2026-10-05T05:42:24.044620+00:00 | AUTOMATION-1 | verified push receipt

Commit f5deb4daeff2f12f69f7d1174e5da7398975e260 passed580 tests; complete and staged diffs reviewed. Normal fast-forward push to the authorized origin/main succeeded; post-push fetch verifies HEAD==origin/main and a clean tree. Receipt committed separately; next construction is AUTOMATION-2.

## 2026-10-05T06:01:30.677862+00:00 | AUTOMATION-2 | FIX / PARTIAL

Initial scoped Claude Sonnet5 builder:58 turns,789.075s, list estimate$3.2998919, actual Pro charge unknown; auxiliary Haiku reported, no subagents/Astra/Opus/runtime provider. 608-test suite has2 new invalid-fixture errors. Independent five-case contract suite after valid PDF geometry has5 substantive failures: output clamping, QA groups/counts and oversized Hebrew fit, negation risk routing, job pause/resume API. Code review additionally found late raw persistence, injected review controls bypass, insufficient QA tail protection and unstable batch prefixes. One scoped repair requested with actual-envelope planner, controlled journal lifecycle, bounded corrections/rechecks and real pause/resume. Initial result retained; acceptance pending. Sol prepared ignored isolated Python3.12 runtime and corrected launcher/installer3.10+ discovery independently for next slice; those paths not in builder scope.

## 2026-10-05T07:40:17.144712+00:00 | AUTOMATION-2 | PASS (supersedes PARTIAL/FIX)

- Contract: `audit/contracts/automation_2.md`; independent font producer part of automation_4.md.
- Delivered: full chapter/batch/QA plan, protected QA funds, local reuse/provider cache boundaries, finite correction/recheck, durable raw recovery, pause/resume, actual stage progress and observed usage.
- Acceptance:635 offline tests41.683s; independent14 recovery/streaming tests; five-font raster inspection; reviewed complete diff/privacy/whitespace. AUTO2-SOL-INTEGRATE.
- Agents:font writer then recovery-test writer isolated; UI read-only until this base accepted; no recursive agents. Sol integration sequential.
- Cost:two external Sonnet CLI calls/list$4.8185541, actual subscription billing unknown. Four automation builder calls cumulative$9.6286177; internal usage unknown. Runtime0/Astra0/Opus0.
- Git:main from5c185fc, intended remote fetched unchanged; normal commit/push pending receipt.
- Limits:software only, Gate10 representative source/credentials/expert judgment still BLOCKED. Next:verified push and UI automation_3/4.

## 2026-10-05T07:43:56.119153+00:00 | AUTOMATION-2 | pre-push font-byte correction

Implementation f929030 passed635 runtime tests, but a new staged-public-source hash check caught one David Libre OFL CRLF normalization mismatch. The commit was already local when this result was inspected; no push occurred. Scoped byte-preserving attributes and explicit restaging restore the verbatim upstream notice in a follow-up commit, without history rewrite. All staged public font hashes now match the recorded manifests; eight font tests passed again. The accepted push will include both commits, followed by its receipt. Original runtime prompt LF attribute retained.

## 2026-10-05T07:45:14.535768+00:00 | AUTOMATION-2 | verified push receipt

Implementation f9290305378e5a0ec9cf3a876a2bac752419f69c and public font-byte correction f266cb118566606999c4d8aafd8d289a3a6fd3d9 passed635 software tests plus repeated8-font/hash checks. Reviewed full and staged diffs. Normal fast-forward authorized push succeeded; post-push fetch confirms main==origin/main and clean tree. No force/history rewrite; this receipt is separate. Next UI writer starts on the accepted common base.

## 2026-10-05T10:01:40.311484+00:00 | AUTOMATION-3/4 | PASS scoped software (supersedes builder PARTIAL)

- Contracts: `audit/contracts/automation_3.md`, `automation_4.md`; accepted producer base `91f3dac4c7c1e037406553f884429d94762dd50c`.
- Delivered: selectable translation/QA/Other models, endpoint-bound memory-only keys, per-role token/cost preflight and observed usage; actual pause/resume; styled HTML help with dated prices and honest quality notes; original book logo; side-profile pixel book and real percent; all five PDF fonts before/after translation without generation. Manual edits preserve revision and explicitly stale prior QA.
- Evidence: `AUTO3-SOL-REVIEW`, `AUTO3-SOL-WINDOWS403`, `AUTO3-SOL-BROWSER`, `AUTO3-SOL-VERIFY`; final659 offline tests60.956s,9 independent HTTP-worker tests,13 focused UI tests. Real Edge upload, consent cancel/approve, model preview, pause/restart/key renewal without translator resend, completed font selection; mobile help verified. Actual public launcher and protected PDF download verified. Browser saved-file event/path not observable; no browser-policy bypass.
- Models/cost: this slice two observable Claude Code Sonnet5 calls (auxiliary Haiku reported),981.220s+230.627s=1211.847s, list estimate$4.6565572. Six automation builder calls cumulative$14.2851749. Actual subscription charge unknown; Sol/conductor and internal agents not_metered; Opus0/Astra0/paid runtime0. Builder initial and one repair were PARTIAL; local deterministic closure supersedes acceptance, not historical invocation records.
- Git: complete diff/privacy review; main and intended origin verified; explicit staging, staged review and normal authorized push follow with separate receipt. No secrets, source uploads, output evidence/caches or unrelated worktrees included.
- Limits: scoped software acceptance, not full quality/release approval. Gate10 requires approved representative inputs/references, paid runtime authorization/credentials and expert judgments. Real cache hits, Hebrew expansion and expected-output assumptions remain uncalibrated. Partial-draft export, automatic paid QA after human edit and automatic dispatch on server startup are not implemented; restart supports explicit safe resume with renewed keys. Next: commit/push receipt and genuine pilot only when prerequisites exist.

## 2026-10-05T10:04:37.062280+00:00 | AUTOMATION-3/4 | verified push receipt

Implementation `59a06d6d06320ca600b42dc38da6c099b18be3bb` passed659 offline tests60.956s and browser/HTTP acceptance recorded above. Full working and staged diffs,25 explicit paths, exact staged bytes, audit append-only prefixes, JSONL validity, privacy and whitespace reviewed. Origin URL/branch/base checked; normal fast-forward push succeeded. Post-push fetch confirms main==origin/main and a clean tree. No force/history rewrite, private source uploads, credentials, output screenshots/caches or unrelated worktrees. This separate receipt records the implementation hash without self-reference. Scoped software accepted; genuine Gate10 pilot and the plan's listed remaining gaps are unchanged.

## 2026-10-05T10:17:47.361949+00:00 | BOOK-REFERENCE | PASS visual software

- Contract: `audit/contracts/book_reference_animation.md`; base `200ec773ef63a72e46546befd16df4d2c656fc13`. Recreated gold-cover/cream-page pixel book from the user-visible reference as a deterministic local SVG strip,40 frames32x40. Not the original image bytes. Opening0-7,24-frame page loop8-31, mirrored closing32-39; actual job percent and existing phases unchanged.
- Acceptance: `BOOK-REFERENCE-SOL-VERIFY`; exact regeneration/XML/geometry/endpoints and served SVG MIME/bytes;22 existing focused HTTP tests(9 in7.667s,13 in8.440s). Edge page-turn position changes, pause/error static CSS, opposite closed endpoints, reduced-motion static demonstration and375px no overflow. Actual Auto completed page renders the new book at100%, console errors0. Prior659-test acceptance remains; no translator/QA/budget changes or new implementation-mirroring tests.
- Cost/calls: Sol internal not_metered; external Sonnet0/Opus0/Astra0/runtime0, added billed API cost0. Verification tests16.107s; conductor/browser wall time not_metered. Small deterministic correction needs no delegated builder. Prior cumulative builder estimate$14.2851749 unchanged, actual subscription charge unknown.
- Git: complete diff/asset/source/privacy/whitespace review; explicit stage and normal authorized commit/push follow; separate receipt records known sync. Screenshots and local fixture server stay ignored. No key, source document or unrelated worktree staged.
- Limits/next: visual update only, not scholarly acceptance; Gate10 and previously documented plan gaps unchanged. Existing job results rerender without paid work. Finish verified Git receipt.

## 2026-10-05T10:20:42.387338+00:00 | BOOK-REFERENCE | verified push receipt

Implementation `d695978e93e853b464cec691ebcc32e988463aaf` passed22 focused HTTP tests, reproducible40-frame XML/pixel bounds/mirrored endpoints and served asset checks, plus documented Edge visual acceptance. Reviewed complete and staged diffs, ten intended paths and exact staged bytes; no source documents, secrets, output screenshots or local fixture server committed. Normal authorized fast-forward push succeeded; post-push fetch confirms main==origin/main and clean tree. This separate receipt records the verified implementation hash; quality/pilot status unchanged.

## 2026-10-05T11:41:40+00:00 | BOOK-REFERENCE-2 | PASS visual software

- Trigger: user feedback that the closed book did not look like a book; same reference sheet. Contract `audit/contracts/book_reference_animation.md` (amended frame layout). Base `9753e61`.
- Change: `tools/build_book_sprite.py` rebuilt from the reference's palette and sequence; 48 frames 32x40: closed front cover with spine, label, page edges and back board (0); hinge cover swing with perspective lift (1-6); page block flips onto inside cover (7-11); two page turns per loop with cast shadow (12-35); mirrored reversed opening ending on back cover (36-47). `ui.css` offsets/timing updated (opening/closing 1.1s, loop 2.4s). Phases, percentage and processing unchanged.
- Acceptance: `BOOK-REFERENCE-2-VERIFY`; deterministic regeneration, XML 48 frames, Edge render and animation-time probe of every phase; full 659 offline tests 59.422s OK. Ignored preview `outputs/automation/book-reference-v2-frames.png`.
- Cost/calls: internal not_metered; external/runtime calls 0, billed cost 0. No delegated builder (small deterministic change).
- Git: explicit-path local commit; push awaits user confirmation. Gate10 and documented gaps unchanged.

## 2026-10-05T11:58:00+00:00 | GOLD-THEME | PASS visual software

- Trigger: user accepted BOOK-REFERENCE-2 and asked to adjust the website colour and push to main.
- Change: `scholarly_translation/ui.css` palette only: teal/green hues mapped to the book gold (42deg, lightness kept), parchment page background, gold-brown accent `#644d16`, warm ink/muted text; error colours unchanged.
- Acceptance: `GOLD-THEME-VERIFY`; contrast >= 5.2:1 for text, Edge home/processing render (ignored `outputs/automation/gold-theme-preview.png`), 659 offline tests OK. External/runtime calls 0, billed cost 0.
- Git: explicit-path commit; normal push of main with BOOK-REFERENCE-2 per user authorization; separate receipt follows.

## 2026-10-05T12:00:00+00:00 | BOOK-REFERENCE-2 + GOLD-THEME | verified push receipt

Implementations `3b4cdaa` (BOOK-REFERENCE-2) and `0445bde` (GOLD-THEME) passed 659 offline tests and the browser checks recorded above. Explicit-path staging, diff check and JSONL validity reviewed. Normal fast-forward push 9753e61..0445bde to origin/main per user authorization; post-push fetch confirms main==origin/main and a clean tree. No force, secrets, source documents or ignored screenshots committed. Gate10 status unchanged.

## 2026-10-05T14:20:00+00:00 | LONG-DOCS | PASS scoped software

- Contract `audit/contracts/long_documents_chapters.md` (afc6b2d). Builders A `044e473`, B `4973809`->`01e7042`; conductor integration follows.
- Diagnosis: failing EPUB is a damaged third-party file (empty spine, 0-byte chapters; no text). Valid 730k-char novel was one chapter group (EPUB never produced chapter nodes); units up to 11.7k chars; preview >10 min; 150k/200-page caps arbitrary.
- Change: EPUB error codes + Hebrew messages, NCX/nav/manifest fallback; spine-document chapters (tiny merged); size fitting (60k chars / role context) at unit boundaries; unit policy only when actual units exceed translator output; caps 3M chars / 2000 pages; planner validates structure once per plan; groups persisted, legacy plans never regrouped.
- Acceptance: LONG-DOCS-INTEGRATE; 709 offline tests OK 276.7 s; real novel 38 chapters, preview 7-25 s per mode.
- Cost (no calls): LONG-DOCS-COST. Sol 6.1 checked reserve $71.63 > MAX_BUDGET_USD $30: user decision pending. Builder usage subscription not_metered; external API calls 0.
- Next: user budget ceiling; literary continuity/quality design (separate contract) awaiting approval.

## 2026-10-05T16:10:00+00:00 | LIT-NOTEBOOK | PASS scoped software

- Contract `audit/contracts/literary_notebook.md` (e4d2166). Builders: C `fdb41c4`, D `0d6c2b0`->`1e1c366`, E `f504304` (ff). LONG-DOCS `9cc42e4` was pushed (receipt here).
- User decisions: no code budget ceiling but a required user budget for paid runs/previews; adaptive model-kept notebook with free tags and per-chapter plot summaries; human review optional only.
- Behaviour: new automation jobs keep `book_notebook` (keeper call after each chapter in all modes; relevant excerpt + previous-passage bridge in translation; notebook in chapter QA; literary risk triggers; downloadable Markdown and summaries in results). Legacy jobs stay on document_state. Nothing waits for a human.
- Acceptance: LIT-NOTEBOOK-BUILD; 760 offline tests OK 290.3 s. Cost: LIT-NOTEBOOK-COST. External API calls 0; builder usage not_metered.
- Limits: no quality claim (Gate10 still needs real judgments); unknown-outcome keeper dispatch blocks further calls like any step; keeper model follows chapter_qa unless context_state_builder configured.

## 2026-10-06T00:07:04.3531617+03:00 | LEARN-PROMPTS | PASS documentation package

- User scope: separate learning window, library translation-copy bridge, direct Hebrew EPUB upload, common vocabulary/grammar, deterministic learner/language continuity committed by explicit "קראתי", one Luna role and no linguistic critic. User authorizes >2 agents for this work; package permits three disjoint builders after frozen bootstrap, sequential A -> B -> C integration and later UI D.
- Contract: audit/contracts/language_learning_prompt_package.md. Artifacts: LANGUAGE_LEARNING_PROMPTS_HE.md and seven prompts/language_learning/*.md files (conductor, shared contract, A/B/C/D, runtime generation).
- Acceptance: LEARN-PROMPTS-CHECK passed nine UTF-8 document checks, seven local Markdown links, runtime JSON example parsing, continuity/error handoff requirements and three pairwise-disjoint parallel write sets. Manual review: source copy/EPUB paths, exactly-once completion, within-book replan, projected vs committed state, no automatic mastery/level promotion, single-model recap, ownership and merge boundaries.
- Limits: documentation acceptance only; no learning code implemented, workers dispatched or runtime/provider calls. English pilot is an explicit replaceable assumption; curated common seed is not verified frequency ranking. No linguistic/pedagogical quality claim; existing Gate10 remains blocked. No product tests rerun for documentation-only changes.
- Git: inspected clean main at 3c698126f24ca037f7c24a2d99e120e19ec620e2; fresh origin fetch confirmed zero ahead/behind. This reconciles the earlier checkpoint's pending prior push description; prior implementation test evidence remains historical, not rerun. Explicit-path reviewed documentation/audit commit and permitted push follow; separate receipt will record hash/status.
- Calls/cost: Sol internal not_metered; Sonnet/Opus/Astra/builders 0; paid runtime/provider calls 0. No imported book, source text, key, output or unrelated worktree added.
- Next: user may execute 00_conductor.md; creating prompts did not start product implementation.
## 2026-10-06T00:07:32+03:00 | LEARN-PROMPTS | Git closure stopped; documents ready

Supersedes only the planned Git closure in the preceding documentation card.
The initial tree was clean, but final inspection detected unexpected concurrent
modifications in scholarly_translation/chapter_pipeline.py,
scholarly_translation/work_journal.py, tests/test_chapter_pipeline.py and
tests/test_pipeline_recovery_contract.py. This task did not edit those files.
Per AGENTS.md stop-on-unexpected-changes, no staging, commit or push was performed.
Document checks remain passed; full gate acceptance/clean Git closure is deferred.
Prompt files are saved and delivered; product execution/worker dispatch did not start.
No product test or quality claim is attached to the concurrent changes.

## 2026-10-06T00:17:51.2437685+03:00 | LEARN-PROMPTS + WORDLISTS | verified delivery; Git reconciliation

- User selected fr/de/es/yi/it. Added 500 unique lexical surface forms per language (2500), five readable Markdown lists, one provenance-bearing JSON, attribution README and standard-library-only offline reproduction helper under prompts/language_learning/wordlists/. No Hebrew glosses/lemma senses/grammar catalog claimed; frequency is a candidate-selection proxy, not universal usefulness or CEFR. First proposed working slice changed from English to French; runtime support remains unimplemented.
- Sources: Hermit Dave FrequencyWords/OpenSubtitles2018 pinned commit 525f9b560de45753a5ea01069454e72e9aa541c6 (fr/de/es/it), Wiktionary Yiddish Newspaper top 600 oldid 71268025 (yi; 2006-2008 newspapers). CC-BY-SA-4.0 attribution/source/history/license and change notices included; raw snapshots stay ignored under outputs/. Letter/mark-safe NFC filtering and casefold dedup; surface inflections/function words retained; corpus bias/names/slang limitations documented.
- LEARN-WORDLISTS-CHECK: 5 x 500 unique forms, ranks 1..500, descending counts, original source ranks and hashes, 15 UTF-8 documents and 15 local links, Unicode Yiddish marks, and byte-identical offline regeneration all passed. No product tests or linguistic critic; no runtime/model calls or workers dispatched.
- Git-stop reconciliation: concurrent owner committed the four unrelated code/test paths plus checkpoint as b56df6b (untranslatable-unit fix). This task did not edit those paths. Fresh fetch succeeded; only this task's documentation/data/audit changes remain. Safe explicit-path documentation closure resumes; preserved prior fix and its checkpoint next action. Earlier stop receipt remains history.
- Network fetch needed sandbox escalation and was approved. One download succeeded with only a console Unicode-print error; local inspection corrected output encoding without re-fetching or changing data. Paid/model cost 0 observable external provider calls; Sol internal usage not_metered.
- Next: reviewed documentation/data/audit commit and authorized normal push, then separate receipt. Product execution starts only on user instruction.

## 2026-10-06T00:23:03.3639273+03:00 | LEARN-PROMPTS + WORDLISTS | verified push receipt

Delivery f675162c4a29a80d8ddcc6681ae31d8f81d0d02a contains exactly 20 reviewed
prompt/data/audit paths. Staged bytes matched local files; five requested languages
have 500 unique forms each; source/license metadata, links and offline reproducibility
passed. Normal authorized push b56df6b..f675162 succeeded; post-push fetch verified
main == origin/main and clean tree. Prior product fix preserved. Workers/runtime calls
0; documentation/data acceptance only. This separate receipt records that known hash.
Next: deliver links; later execution requires the user's instruction to start building.


## 2026-10-06T01:25:07.7972847+03:00 | LEARN-0 | PASS isolated bootstrap

- User authorized execution and warned about an active translation. Isolated conductor worktree/branch codex/language-learning from 9898011; active root checkout/server/data/credentials untouched. No merge/deployment while book runs.
- Contract audit/contracts/learn_0.md and learn_1.md; executable schema1/source/hash/learner/catalog/plan/generated/recap validation, numeric effort policy and Unicode fixture. Four bootstrap tests OK; 22 existing library tests OK (correct discovery; initial module invocation lacked tests path and sandbox prevented node, corrected locally).
- No model/provider calls yet; conductor usage unknown. Three Claude Code Sonnet builders will own disjoint paths in isolated common-base worktrees. Measured invocation caps 2 USD each, shared list cap10; subscription charge unknown. No runtime pilot authorized.
- Git: verified local bootstrap commit follows; push intentionally not attempted outside standing origin/main authorization, and main remains untouched. Full integration accepted only after tests and separate UI preview.

## 2026-10-06 | LEARN-1A | PASS local component
Builder A integrated first from d1f71e2.28 tests pass, including continuity, deterministic plans, stale state and receipt scope. Conductor adapted pytest-style tests to repository unittest without dependencies, repaired fixture hashes, added atomic slot acquisition and source opportunity ranking. Small French35-item starter; four other catalogs unavailable. No runtime calls; no quality claim. Commit follows, feature push not attempted; main remains untouched.

## 2026-10-06 | LEARN-1B | PASS local component
B integrated after A receipt8228b2d.43 learning tests pass. Reused safe EPUB reader and chapter grouping; conductor preserves explicit short chapters, checks Hebrew targets. Immutable source snapshots, damaged/wrong-language/unfinished input refusals, stable splits and headings. No live app changes; shared integration remains in progress, not a deploy gate.

## 2026-10-06T01:58:00+03:00 | LEARN-1C/2 | PASS software integration
C integrated after A/B;100 learning tests pass (offline). Strict source slices/words/approved forms/grammar, duplicate-key refusal, source-bound content hashes, grounded recap, RTL safe render including Yiddish marks. Conductor repaired fixture offsets and prompt shape omission, enforced complete allowed surfaces and actual rendered share. French37-item curated starter now includes2 complete phrases and applicable grammar. Service uses existing single-role controlled call, cap/cache/journal; restart/pause/orphan-budget recovery, explicit completion, idempotency, abandonment without exposures. Token/origin HTTP protection, memory-only keys, no client paths. Legacy808 tests previously passed,1 skip; UI pending. Main untouched; no paid runtime; no linguistic acceptance.

## 2026-10-05T23:04:12.6191027Z | LEARN-2 hardening | PASS
102 offline learning tests pass. Added source chapter/count completeness, prepared-file hash verification, session-bound receipts, catalog/effort pinning, local curated grammar explanations and real accepted examples. Grammar phrase and missing-chapter tests distinguish those invariants. Previous integration receipt88a94c4. No runtime call; D UI uses same API in isolated checkout. Main unchanged.


## 2026-10-06T04:30:37.313304+00:00 | LEARN-3 | PASS software and isolated browser acceptance

- D integrated from frozen learn_3 contract: separate Hebrew RTL window, library handoff, Hebrew EPUB upload, numeric effort controls, explicit-budget prepare/pause/resume/abandon, reader/gloss keyboard actions, chapter recap, persistent cursor and explicit completion. Conductor fixed preparation polling, abandoned-session selection, plain-language recap labels/examples, stale navigation handling and completion reconciliation. Existing translation controls preserved.
- Full regression:925 tests in284.829s, OK with1 skip;121 learning checks included. Node syntax checks for both UI scripts and diff whitespace check passed. No new dependencies. Complete UI files and legacy additive diff reviewed by conductor.
- Browser on synthetic isolated data: library transfer opened separate window and imported completed Hebrew snapshot; EPUB upload added queued source; Enter toggled gloss; chapter2 cursor survived reload; explicit completion recorded1 distinct item/2 encounters, level2 retained for next book. Own preview restart retained completion with0 new model calls.360px reader geometry fits viewport without horizontal overflow. Screenshot tool full-page rendering had viewport artifacts; native visible overview capture saved as outputs/learning-window-preview.png. No private source/key was copied.
- Four scoped Claude Code Sonnet builders completed, list estimates A1.0036326+B1.181225+C0.795209+D1.1052398=4.0853064 USD; actual subscription charge unknown. Observed models Sonnet5 plus auxiliary Haiku4.5. D371038ms/33 turns. No recursive delegates, Astra/Opus, fix-model invocation or paid learning runtime. Conductor internal usage not_metered.
- Initial French37-item curriculum only; all5 languages have500 frequency forms, other4 learning catalogs unavailable. One Luna generation role; deterministic storage/plans/validation/recap. No linguistic or pedagogical acceptance claimed; live generation pilot not run. Single server per learning data root; cross-process locking unsupported.
- Active main HEAD98980111425d14ab7d7c9c8b9493e9781e4eeba9 remains clean, checked read-only. No active process restart, main merge, deploy or remote push. Local feature closure follows; push intentionally not attempted outside standing origin/main permission. Backend receipt b411b82. All outputs and raw model payloads remain ignored.


## 2026-10-06T04:31:45.974175+00:00 | LEARN-3 | verified local commit receipt
Delivery64cc48231ccb67c97f94a0c6091b4c908b868355 contains exactly12 reviewed UI/documentation/audit paths, staged diff checked and matched working files. Feature worktree was clean after commit.925 tests passed(1 skip),121 learning checks; browser acceptance on synthetic data only. Backend predecessor b411b82. Remote feature push not attempted; no merge/deploy into main, which remains9898011 clean. D input-scope recorder correction appended without replacing original event. No additional model/runtime calls. This receipt commit changes audit only.


## 2026-10-06T05:11:15.744912+00:00 | LEARN-4 | PASS cumulative context-reading software
- User rejected beside-word glosses and requested growing recurrence, vocabulary status and a first500 milestone with future growth. Contract learn_4 supersedes prior support assumptions. New books use context mode; server also suppresses glosses for legacy stored modes. Legacy catalog/prompt1 remain available; inactive learner upgrade preserves IDs/history/effort before next book.
- Policy2 separates known recurrence from new-material effort quotas. All relevant known items may recur beyond new quota; targets rise65%..95% with accepted per-edit exposures. Later chapters replan from earlier accepted edits; source ambiguity never permits blanket substitution. Larger structured-output allowance for dense known-word passages uses existing budget/journal controls and fixed shared book cap. New prompt/stage/input identity versioned; old policy1 replay keeps prior prompt and6000 cap.
- Progress shows durable completed-book history versus current visited chapters; prepared-but-unread is excluded, backward navigation retains furthest visited prefix. Searchable foreign/Hebrew rows, counts, milestone and access from reader. Browser found CSS specificity bug hiding the progress view; fixed and reverified,26 UI tests repeated after fix. No new dependencies or additional runtime model role.
- French505 items:501 word records(500 eligible),2 phrases,2 grammar. All500 source forms represented; v1 records identical. Corpus ii retained but deferred min_level99, extra bibliothèque beyond500. F stopped at per-invocation cap after219/467 additions; conductor supplied remaining248 meanings locally and tests, shortened1325-char provenance basis to valid bounded metadata. Labels model-assisted, not linguistically reviewed; no universal-usefulness/CEFR claim. >500 extension fixture passes.
-138 learning tests passed21.063s; full942 tests passed305.049s with1 skip. JS syntax/diff checks passed. Synthetic cumulative test3->11->12 occurrences,26 preserved next-book encounters; older completed state survives catalog upgrade. Browser verifies context-only text, chapter2 Bonjour12/12 and je/merci9/12, saved/current word lists, uppercase French and Hebrew searches, explicit completion:2 demo books/3 saved words with35,23,23 exposures. Screenshot outputs/learning-progress-verified.png. Narrow viewport attempt did not change reported width1280; no new mobile-browser acceptance claim.
- E Sonnet626116ms/30 turns/list0.790448 USD; F1185748ms/16 turns/list1.9463108 USD, partial_at_cap despite CLI is_error=false. No fix-model call, cap increase, Astra/Opus or paid runtime;6 builder invocations total list6.8220652 USD under10, actual subscription charge unknown, Sol usage not_metered. Own synthetic preview only restarted on62144,3 fake generation calls, old history retained. Main translator never touched/restarted.
- Main HEAD9898011 unchanged, but concurrent tracked/untracked changes now observed in translation/library/job-block files, not this task's edits. Preserve them; do not reconcile/stage/push main. Isolated feature diff reviewed separately; local commit follows. Remote feature push not attempted, main merge/deploy deferred until active translation and parallel changes can be reconciled in an authorized gate.

## 2026-10-06T05:16:39+00:00 | LEARN-4 | verified local commit receipt
Delivery019d14077c7084541711924a3cda7f0272a582a3 contains exactly23 intended reviewed paths. Complete and staged diffs checked; staged bytes matched working files; diff checks passed and feature worktree clean after commit. Acceptance remains942 tests with1 skip,138 learning tests and26 post-CSS UI checks, synthetic browser evidence only. No model calls after verification. Main concurrent changes preserved; remote feature push not attempted, no merge/deploy/restart. This receipt changes audit only.


## 2026-10-06T05:28:44.276993+00:00 | LEARN-5 | PASS optional click meaning
Optional click meaning now separate from text flow and hidden until a deliberate click/Enter/Space; checkbox-off returns context-only text, Escape/close dismiss. Read endpoint optional boolean defaults false; display choice does not alter prepared hashes, source, learner, effort, budget/cache or trigger generation. Aria label names foreign word rather than revealing meaning automatically. HTML escaping and textContent retained.
54 targeted tests passed:14 renderer,26 UI,8 cumulative/service(7.530s),6 HTTP(3.323s); JS syntax and diff checks passed. Full suite deliberately not rerun: changed boundary is reader presentation plus read-only endpoint forwarding, covered by focused tests. Prior LEARN-4 full942 result remains historical, not a fresh result.
Synthetic browser verifies initially hidden meaning, merci->Hebrew gloss after click, Escape, Enter, close, checkbox-off removes focusable gloss occurrences, re-enable works. Screenshot outputs/learning-click-gloss-verified.png uses viewport capture because full-page capture was offset; DOM shows no horizontal overflow. Own preview session1410 on62144 restarted with same isolated demo data, synthetic_calls0; active translator/main never touched.
Explained other4 languages share mechanism but lack implemented teaching catalogs and service selection path. Model-proposed vocabulary direction documented in learn_5 contract: same generation call, bounded grounded proposals, stable IDs and persisted definitions, accepted edits only, book-local recurrence then explicit completion. Runtime proposal/other-language activation not implemented in this small display correction; parser still closed, no false support claim.
Sol direct small fix, no Sonnet/Opus/Astra/external development or paid runtime calls this gate; Sol not_metered. Previous6 builder list estimate6.8220652 USD unchanged, actual unknown. Isolated local reviewed commit/receipt follows; main concurrent edits preserved, feature push not attempted, no merge/deploy.


## 2026-10-06T05:29:33.699090+00:00 | LEARN-5 | verified local commit receipt
Delivery f4e0efc445dabd03b3b18e3bc02c9eb5607f39e9 contains exactly15 intended reviewed paths; staged diff check passed and index matched working files. Feature tree clean after commit.54 scoped tests and synthetic browser PASS; no full rerun or additional model calls. Main active translation/concurrent changes preserved. Push not attempted; no merge/deploy. Receipt changes audit only.


## 2026-10-06T06:11:57.338877+00:00 | LEARN-6 | PASS isolated software acceptance

Contract audit/contracts/learn_6.md plus user-directed controls/help/archive amendment.
Five languages fr/de/es/yi/it now share same-call model vocabulary proposals with
stable local IDs/provenance, accepted definitions, cumulative recurrence and
exactly-once completion.500 is an initial milestone; dynamic definitions extend
French beyond500 in the lifecycle fixture. Separate language histories/effort,
language selector and Yiddish direction; no extra dictionary or critic role.
Dedicated /learning/help. Personal per-language dictionary JSON/Markdown plus
immutable received chapter grammar/examples under personal/<language>/grammar/.
Reader archives before returning; current vs completed vocabulary distinct.
Archive write failures explicit/retryable; complete original text retained.
User budget/context/output adjustable on preparation/resume; former100 USD limit
removed. Raw incomplete responses and accepted chunks retained, explicit new
retry with prior spent/uncertain held aggregated across epochs. Physical model
limits and actual context excerpts reported. Corrupt accounting never ignored.

Evidence:166 learning tests passed35.733s; after two added scenarios and final
prompt correction,53 focused generation/proposal/control/multilingual/HTTP tests
passed16.655s (168 distinct learning tests).22 affected library tests passed4.566s.
JS syntax/diff checks passed. No blanket full translation suite rerun. Browser
verified language switch/separate yi history, budget1000/context50000/output16000
fields, model-added click meaning, actual grammar recap/progress/archive path,
help anchors and no horizontal overflow. Screenshot outputs/learning6-help-verified.png
and learning6-progress-verified.png; isolated fake demo10 calls, paid runtime0.

Ownership/cost: Sol local integration and one scoped local help_archive agent;
local usage not_metered. One external Sonnet CLI failed ConnectionRefused185.178s,
zero observed tokens/list estimate. Automatic approval review rejected escalation
before execution for possible repository-context export to Claude. Safe local
fallback completed; no further external invocation, Opus/Astra0. Prior6 successful
builders cumulative list6.8220652 USD unchanged; actual charge unknown.

Git: isolated codex/language-learning; latest known contract1a85412e404928199fae943cdba4fe3f9cdc0f75.
Reviewed intended local delivery commit and separate receipt follow. Feature push
not attempted; origin/main untouched, no merge/deploy/active translator restart.
Own preview replaces only session1410 with45742 on62144, using new synthetic
outputs/learning-browser-check-learn6; previous demo data retained.
Limits: software evidence only, real linguistic/pedagogical quality unverified;
one process per learning root and atomic individual files, no cross-file archive
transaction. User's removal of two-subagent limit recorded; no unnecessary extra
agent dispatch. Integration with running main deferred to protect active book.


## 2026-10-06T06:15:43.039844+00:00 | LEARN-6 | final explicit unknown-outcome recovery PASS

Final diff review found shared dispatcher cross-step guard still blocked an
explicit distinct retry after a lost dispatch. Learning-only supported journal
transition now records old unknown outcome as failed with user-choice reason;
original identities/events/held costs preserved. One-use authorization is saved
as consumed before another call; a later loss requires a fresh checkbox choice.
26 focused controls/integration/multilingual/HTTP tests PASS25.662s, including
two losses/no automatic resend/final explicit success/prior holds.169 unique
learning tests and22 library tests covered across scoped runs. No shared
dispatcher/journal/control module change, model invocation or full-suite rerun.
This extends earlier LEARN-6 acceptance; reviewed local Git closure follows.


## 2026-10-06T06:17:33.131705+00:00 | LEARN-6 | verified local commit receipt

Delivery cc1fc6ce0852351b2b5c077dc43e03642628b9b1 contains exactly28 reviewed intended code/test/document/audit
paths. Full and staged changes reviewed, staged diff check passed, index matched
working files, feature tree clean after commit.169 distinct learning tests and22
library tests passed across documented scoped runs; final26 recovery tests PASS.
No full translation suite rerun or additional model calls. Own preview54603 on
62144 restarted after final fix with0 fake calls; help visibly verified again,
prior demo data retained. Active main translator never changed/stopped/restarted.
Branch codex/language-learning; feature remote push not attempted, no main merge
or deploy. Actual linguistic quality unverified. This receipt changes audit only.


## 2026-10-06T09:35:32.491399+00:00 | LEARN-7 | isolated software acceptance; main integration pending
Contract audit/contracts/learn_7.md amended by user for original EPUB preservation,
Yiddish marking and main/installer integration. Deterministic EPUB/HTML export
includes complete frozen source, edits, recaps/examples and optional note links;
read-only, no completion/cursor/model effects. Source archive retained atomically
with hashes. Preservation patches XML text slots across inline tags, retains
assets/CSS/fonts/media/nav/package bytes; exact alignment only. Missing legacy
archive explicitly warns; mismatch/corruption errors offer user text-only option.
Original EPUB version retained; reader note support varies. Protected MathML /
nested overlapping blocks and ambiguous template mapping offer explicit fallback.
Installer verifies bundled UI, all five 500-word seeds and three prompt versions
without calls/state; same dependencies. Completed library handoff can retain a
Hebrew EPUB template. Active translator/root untouched. Own preview54603 replaced
by63982 at62144, restart0 fake/paid calls. Browser verified Yiddish rtl/isolate/
dotted underline, export options and binary-response success status; IAB download
event timed out, so browser saved-file completion not claimed. Screenshot
outputs/learning7-yiddish-export.png. HTTP binary length/content validated.
Acceptance across scoped runs:103 unique affected export/preservation/assets/
service/HTTP/render/UI/integration/installer tests plus22 library tests PASS.
Final new service cases5 PASS8.473s; library22 PASS4.318s using bundled Node path
(default Windows node shim denied), actual JS syntax and diff checks PASS.
Initial provisional/runtime plan-ID mismatch fixed with read-only accepted ID
view; negative test expected mapping error corrected to stronger hash rejection.
Sol owns integration; export_builder10 preservation tests, installer_integration
read-only advice; local usage not_metered, no external model calls, Opus/Astra0.
No full-suite rerun or paid linguistic pilot. Reviewed feature Git closure next;
clean main-integration worktree nowda6beb2 preserves newer math/OCR/unblock code.
Concurrent main review-effect edits remain untouched; no live restart/deploy.


## 2026-10-06T09:46:44.954122+00:00 | LEARN-7 | feature receipt and verified main integration
Feature delivery1e21a742fa9b7bf0bd4baf99ee724d76935dbfd3:23 intended paths,
full/staged changes reviewed, index matches worktree, staged check PASS, clean
feature tree. Feature push not attempted; this is its subsequent receipt.
Merged in isolated codex/learning-main-integration from main da6beb2, preserving
367d07f math,05748c8 OCR andda6beb2 unblock plus library delete/in-progress/partial
exports/decision controls. UI and handler conflicts resolved additively; learning
handoff only completed library. No live root/server/job/credential changes.
108 affected merged tests PASS across scoped runs: initial105 in42.926s had one
Windows sharing failure in service replace; unique staging+bounded PermissionError
retry fixes it.27 service/assets/HTTP/integration PASS23.302s incl deterministic
transient/persistent locks; prior JSON retained and staged full JSON on final
failure with visible learning_save_failed.12 preserved EPUB tests PASS0.087s incl
new main MathML immutable logical slots, unchanged formula DOM around edits and
explicit refusal of edits across formula. Other104 initial tests passed; no full
suite repeated. JS syntax and working/staged diff checks PASS.
Browser merged main shell/library shows learning link and both library tabs,
Yiddish rtl/isolate/dotted underline and export options. Screenshot
outputs/learning7-main-library.png plus conductor/outputs/learning7-yiddish-export.png.
Own preview86550 at62144 replaced own63982 only; same synthetic root,0 fake/paid
new calls. IAB blob download event unavailable; verified successful byte-response
status and HTTP content/length, no saved browser-file claim. Local export_builder
and read-only installer_integration only, not_metered; external model0, critic0,
Opus/Astra0. Installer checks assets/prompts/five seeds, no extra dependencies.
Remote main observed05748c82448c62dc3257a22da7485e4bd094535c at this checkpoint;
ancestor of integration. Root main has active concurrent review-effect changes,
not owned/staged here. Reviewed clean integration commit follows; main checkout
fast-forward and push require stable checked status, never forced/divergence.


## 2026-10-06T09:51:05.465352+00:00 | LEARN-7 | clean integration receipt; user-directed wait
Verified integration e70449bd8a2635ea06f39f942c71db412de83c2c, parents da6beb2 and
1e21a74.65 intended merge paths reviewed; complete/staged changes checked,
index matches files, clean integration tree after commit.108 scoped integration
tests covered across runs; no provider/full-suite call. Feature remains clean.
User confirms concurrent main work is still running and explicitly instructs
waiting until it ends. Main has overlapping UI/handler and review-effect edits;
no main checkout fast-forward/push/restart attempted. Remote main previously
observed05748c8, ancestor; publication pending. Preserve both histories and owner
changes; recheck updated main and resolve additively after a clean completed
main checkpoint. Own merged preview86550 only, paid0.


## 2026-10-06T10:54:49.702372+00:00 | LEARN-7 | completed-owner compatibility integration PASS
User confirms parallel main work finished, authorizes careful integration.
Root main and remote verified34b0b6cbfb6640e7ad907d85a9bc8b84cb8c851f, clean.
Merge latest main into isolated verified integration; shared UI/web auto-merge
preserves learning/library-delete/in-progress/recheck controls. Only audit state
and history conflicted; retain both append-only histories, refreshed checkpoint.
Incoming main code/prompts/tests outside three additive shared UI/web files match
main byte-for-byte. REVIEW-EFFECT/FORMAT-TOLERANCE remain intact.
68 targeted tests PASS46.759s: learning integration/HTTP/export service, library
UI/HTML, UI automation, web, saved-review salvage, job-block HTTP. Actual bundled
Node syntax checks PASS for ui.js/learning.js; diff check PASS. No full-suite run,
paid/provider/critic/Astra calls0, Sol local usage not_metered. No live restart,
job mutation or source-data migration. Main c69bb5fc stopped52/64 untouched.
Reviewed merge closure then verified fast-forward main/push authorized; no force.


## 2026-10-06T10:57:06.492146+00:00 | LEARN-7 | verified main delivery receipt PASS
Merge140a946f4cdd96ba0df0397508b6d6097fdbf0e2 reviewed/staged check PASS,
index matched files; isolated integration clean. Root main clean/unchanged34b0b6c
before fast-forward, ff-only advanced to140a946. Verified intended origin URL
https://github.com/neria-baris/scholarly-translation.git; remote34b0b6c ancestor;
normal push succeeded and ls-remote confirms exact140a946. Main clean after push.
68 focused compatibility tests PASS46.759s and two JS checks; no full-suite rerun
or provider calls. Complete learning/installer/export integrated with newer main
review-effect and format-tolerance code retained. No live restart/job modification.
This receipt records delivery hash (not its own hash). No cleanup of other work.
Limitations remain: linguistic quality and IAB saved-file event not verified.
Next: user can load updated UI at a safe future restart after active translation.


## 2026-10-07T16:08:21.329Z | REASONING-CAPS | post-G12 software acceptance PASS
Contract audit/contracts/reasoning_caps.md. User-directed review headroom per selected reasoning level, added to answer allowance, shared by planning/context/cost/reservation/live dispatch and unit/chapter/recheck/cross review. Preserve effort and saved results; no user budget increase. 8 new regressions; 67 focused tests PASS; full offline suite 1334 PASS (539.952s); old-cap regression oracle fails as expected; diff check PASS. Sol focused local implementation; Sonnet 1 failed connection attempt, requested network launch rejected; Opus/Astra 0, runtime providers 0; usage/actual development charge unknown. No live restart/job mutation. Experimental headroom and actual provider behavior remain unverified. Gate Git receipt pending reviewed explicit-path staging, commit and authorized fast-forward push.


## 2026-10-07T16:10:31.553Z | REASONING-CAPS | verified delivery receipt PASS
Delivery commit 35b33b144b4a0a7b6b86c7aada3419d9f3c99db2: 10 intended paths, complete/staged diff reviewed, staged check PASS, index matched worktree, clean main after commit. Full offline suite 1334 PASS 539.952s; 67 focused PASS. Exact origin URL, main branch, accessible remote and ancestry checked; ordinary push 459484b -> 35b33b1 succeeded; ls-remote equals exact delivery hash, tree clean. Prior accepted main commits synchronized too. No live restart/provider dispatch. This receipt records delivery hash, not its own hash. Next: UI server restart, user resumes saved high-effort job under unchanged dollar budget; experimental reasoning allowances remain uncalibrated.

## 2026-10-10 | REVIEW-SUGGESTIONS | software receipt PASS
User request: apply the reviewers' suggested corrections automatically, also in finished books ("at least Hebrew quality; consistency less"), and instruct the translator against over-literal renderings. Contract audit/contracts/review_suggestions.md (supersedes the 2026-10-06 chapter-QA rule for chapter/unit corrections). Every unit-review suggestion and chapter-QA hebrew_quality finding is corrected; consistency/continuity only when MAJOR/CRITICAL; completeness stays a note. Each issue is sent once (`applied_issues`; legacy corrected units count the old rule as sent); human-edited units and rewritten spans are skipped. Finished books: result-page box reopens chapters with unsent suggestions (no call); Resume corrects and rechecks. Read-only count on the 10 local jobs: 7 books, 12-118 units each; rough list estimate $0.01-0.30 per book. Prompts: scholarly v2@6, literary v2@5, Hebrew IDIOM_NOTE, reviewer and QA calque criteria. Verification: full offline suite 1486 OK (501.6s) after fixing 30 failures caused by the longer profile in tight test windows (fixture windows enlarged, as in REVIEW-EFFECT) and one test whose example (MINOR hebrew_quality as a retained note) changed meaning. Conductor only; builders/escalation 0; runtime provider calls 0. Not pushed.

## 2026-10-11T14:59:41.8567400Z | LEARN-PARALLEL | BLOCKED (preflight, no implementation)
Contract audit/contracts/learn_parallel.md fixes independent languages, frozen shared starting baseline for overlapping same-language books, additive exactly-once completion, legacy recovery, UI/progress/archive and regression acceptance. Baseline 250 learning tests OK; no feature tests/code yet. Conductor Codex (exact model not exposed); Claude Sonnet requested twice, first failed before inference, second interrupted without output; actual model/second usage/charges not_metered; Opus/Astra/Fable 0; runtime calls 0. Main 2e63128 unchanged; contract/audit updates uncommitted, pre-existing .claude/ untouched; remote unknown, no push. Blocker: required Claude builder connectivity; fallback requires user decision under central prompt. Next: authorize Codex fallback or restore Claude connectivity, then implement/verify before PASS.

## 2026-10-11T15:26:07.9193587Z | LEARN-PARALLEL | software acceptance PASS; gate closure BLOCKED
User-authorized direct Codex implementation; audit/contracts/learn_parallel.md. Concurrent languages/books, frozen opening snapshots, additive completion for future books immediately, migration/recovery, per-book progress and personal archive. Evidence: final 267 learning tests OK (130.463s), UI 28 OK, Node syntax and diff whitespace checks OK. Broad intermediate run 1503 tests: credential-manager environment errors 2, one recovery error subsequently fixed/verified; skipped 10. No runtime calls; conductor usage/cost and overall elapsed not_metered; builders/advisers this implementation 0 (prior failed Claude attempts preserved). Main 2e63128 unchanged; intended changes uncommitted. Git BLOCKED by unexpected unrelated formula/test edits; .claude/ untouched; remote unknown. Next: restart UI to load feature; resolve unrelated change ownership before authorized Git closure. No language/translation quality claim.

## 2026-10-11T15:42:15Z | LEARN-ARABIC-FRONTMATTER | software acceptance PASS; Git closure BLOCKED
Contract audit/contracts/learn_arabic_frontmatter.md. Arabic (Modern Standard Arabic/native script/RTL) added to learning catalog, selection, vocabulary/dictionary validation, reader, lessons and HTML/preserved EPUB. Local 50-word starter candidates have explicit non-corpus provenance; model can select additional contextual words. Per-book start-chapter selector pins an immutable excluded prefix: original Hebrew retained, deterministic local pass-through, no provider calls/lessons/exposure/context or allowance denominator. Legacy default is zero. Recovery and resume retain selection. Verification: 279 learning tests OK (129.595s), UI 29 OK (0.050s), Node syntax and diff whitespace OK. Scope acceptance only; no paid language-quality review. Conductor Codex only; builders/advisers/runtime calls 0; subscription usage/cost and elapsed not_metered. Main 2e63128 unchanged; no stage/commit/push due existing unrelated formal_checks.py/test_scholarly_math.py changes. Remote remains unknown. Activation: restart web_ui then refresh; real server/jobs untouched.

## 2026-10-11T15:55:24.649211+00:00 | LEARN-UI-ACTIVATION | software acceptance PASS
Live diagnosis: old localhost process returned five languages and no chapter arrays while serving new static UI. User/new launcher opened current process; six languages including Arabic and 50 chapter choices verified in live Edge, native selector expanded and selected chapter 2, restored original chapter 1 without preparation/provider dispatch. Reloaded latest frontend. Added stale-version notice, explicit disabled empty selector and blocked preparation on incompatible summaries. Tests: six executable Node compatibility cases, 29 UI tests (0.075s), 12 HTTP tests (8.342s), JS syntax PASS; earlier 279 learning tests (129.595s) remain latest complete learning regression. No runtime provider calls or agents/advisers; conductor usage/cost not_metered. ROMAN-PAGES changes reconciled and committed e035107 by their owner, removing former Git blocker. Remote ls-remote hung without result and was interrupted; remote unknown/not_synced, no push. Ready for intended local commit following diff review.

## 2026-10-11T15:56:43.838613+00:00 | LEARN delivery receipt | local commit verified; not_synced
Code/contract/test/audit commit ecf7c3d86dc08e83270d8517bcaa321e19b91c66 on main, parent e035107; 43 intended files only, complete reviewed worktree matched staged index, staged diff/check passed. Latest full learning279 PASS plus UI29/HTTP12 and Node compatibility6/syntax PASS; live browser verified Arabic and working chapter selector. Tracked tree/index clean after commit; pre-existing untracked .claude/ preserved and excluded. Screenshot remains ignored private output. Remote accessibility check hung and was interrupted, so ancestry/push/synchronization unverified; no push. No paid runtime dispatch, advisers or builders. Conductor usage/cost not_metered.

## 2026-10-15T22:03:24Z | UI-LIBRARY-REDESIGN | software acceptance PASS (presentation); not pushed
Six stages on feat/ui-library-redesign merged fast-forward into main. Behaviour, IDs and endpoints unchanged; tests revised only in the new tests/ui/test_ui_redesign.py. Evidence: UI 198 pass + 3 pre-existing errors, learning 279 no errors, 45/45 headless checks (he/en, 1440/390). Real paid translation, Google sign-in and installed-build checks not exercised. Remote not checked; no push.

## 2026-11-05T08:11:24Z | RELEASE-DIST | v1.0.0 published (software acceptance PASS for install + update channel)
Public repo https://github.com/neria-baris/scholarly-translation-app, release v1.0.0 from scholarly-translation dd7f95a (runtime allow-list only). Evidence: isolated install through the EXE wrapper code passed setup verification; installed server pages 200; signed manifest and 197/197 files verified from GitHub. Not exercised: the published Setup.exe file itself on a clean Windows profile (built identically; antivirus blocks reading it here), SmartScreen prompt, a real update round-trip to a later version, OPENAI-ACCOUNT (not in this release). Dev repo main not pushed.

## 2026-11-05T11:56:37Z | RELEASE-DIST | v1.0.1 published (software acceptance PASS: install, OCR bundle, update round-trip)
Release v1.0.1 of neria-baris/scholarly-translation-app from scholarly-translation 39c75d3. Evidence: isolated install of 1.0.1 verified and served all pages; bundled OCR runs from the installed copy; 1.0.0 -> 1.0.1 self-update staged and switched; signed manifest and 267/267 files verified from GitHub; GPL/LGPL sources attached. Open: intermittent TLS verification failure of the update check on this PC (fix candidate: truststore in the updater transport); SmartScreen prompt on a clean profile not exercised; OpenAI-account live billing evidence is the user's own check.

## 2026-12-30T15:44:52Z | REVIEW-FIXES-1 | software acceptance PASS
Base afb44eb. Every new test failed before its fix and passes after it. Full suite (Python 3.12 runtime venv, parallel parts plus the timing test alone): 1898 tests; first run had 2 failing tests, both resolved and their suites rerun green: Hebrew examples in docstrings/regex read as untranslated server messages, and test_failed_vision_offers_skip_and_resume_never_resends, which was already flaky on afb44eb (4 of 30 runs; it did not wait for the automatic-retry decision) and now waits (40 of 40). test_preview_uses_real_chapters_quickly passes alone (89 s wall for the whole test under load). Two saved PDF jobs re-rendered: numbers glued to a Hebrew prefix are now present in reading order. Not exercised: a real update round-trip on an installed copy, a live automatic retry in a browser.

## 2026-12-30T16:01:07Z | REVIEW-FIXES-2 | software acceptance PASS
Each new test failed before its fix. Full suite, Python 3.12 runtime venv: 1910 tests, 0 failures, 0 skipped (nine parallel parts plus the timing test alone, 51 s wall). On the largest saved job (read-only): name lookup 2.43 -> 0.012 s per unit; /document-job payload 23.7 -> 2.3 MB while running, 8.9 MB when idle. Language and line kinds of all saved books are unchanged. Not exercised: live provider calls, the page in a real browser.

## 2026-12-30T16:19:15Z | TRANSLATION-LOGIC A | software acceptance PASS
Full suite on a clean checkout of the stage: 1914 tests, 0 failures, 1 skipped (nine parallel parts plus the timing test). Not exercised: the effect of the new prompt wording on a live model.

## 2026-12-30T16:27:42Z | TRANSLATION-LOGIC B+C | software acceptance PASS
Full suite on a clean copy of 'TRANSLATION-LOGIC B+C': 1 failure, a recovery test that still expected the old order (the notebook call now comes after the recheck); the expectation was updated in the next commit.

## 2026-12-30T16:27:42Z | TRANSLATION-LOGIC D | software acceptance PASS
Focused suites pass; the window, preview and approval were tried in the built-in browser on a temporary book. The full-suite result is recorded with the next entry.

## 2026-12-30T16:54:13Z | SPEED-1 | software acceptance PASS
Full suite on a clean copy of 'SPEED-1': all parts pass, 0 failures (this run also covers TRANSLATION-LOGIC B-D). Replay of saved call durations: 56-78% of today's time for books, 34-37% for single-chapter articles. Not measured on a live provider.

## 2026-12-30T16:58:57Z | CLEAN-TEXT-1 | software acceptance PASS
Full suite on a clean copy: 1940 tests in nine parts, 0 failures, 1 skipped (only on the copy), and the timing test passes (45 s). Not exercised on a live model.

## 2026-12-30T17:39:25Z | REVIEW-FIXES-3 | software acceptance PASS
Full suite on a clean copy of d151e12: 1972 tests in nine parts, 0 failures, 1 skipped (only on the copy), timing test 43.5 s. Read-only against 9ef6cee: all 11 saved documents: HTML and PDF text identical, EPUB differs only where a heading was printed in both languages; 10 uploaded source files: no character lost, PDF pages unchanged, glued headings now separated. The published update manifest was fetched through the new certificate path on Python 3.12 and 3.10.

## 2026-12-30T17:52:02Z | RELEASE-DIST v1.0.2 | software acceptance PASS
https://github.com/neria-baris/scholarly-translation-app/releases/tag/v1.0.2. Full suite on 0cca768: 1973 tests, 0 failures, 1 skipped (only on the copy), timing test 45.2 s. Isolated install of the zip: verified, all pages 200, bundled OCR ready for en/fr/ja, update check without error. Isolated 1.0.1 install: updated to 1.0.2 by its own code from GitHub (75 files) and switched on launch. Published manifest signature valid, 265/265 files match, downloads 200. Setup.exe itself was built and downloads, but was not run; its SmartScreen prompt was not exercised.

## 2026-12-30T18:24:20Z | LEARNING-SPEED | software acceptance PASS
All tests/learning modules and two UI language modules pass. On a copy of the real data (7.2 MB): saving the place 0.06/0.11 s -> 0.02/0.03 s, saving service.json 0.22 s -> 0.09 s.

## 2026-12-30T18:53:21Z | OVERLAP-1, CLI-CHAIN-REMOVED, headline | software acceptance PASS
Whole suite on a clean copy of ea9f368 in nine parts (interrupted once by an application exit, the three unfinished parts run again on the same commit): 1,849 tests, 0 failures, 1 skipped (optional OCR weights), plus the 50-chapter timing test in 48 s. After it only the headline changed: ui language, redesign, fit and web_ui suites pass. Browser check on an isolated demo server: the choice is on the start screen outside the closed options, disabled with Auto, kept after a reload, both languages, phone width. Real pipeline with a slow fake provider, ten chapters: 32 s of 95 s of calls with the choice, 89 s without, 67 calls both times. Not checked: a live provider.

## 2026-12-30T19:39:43Z | COMICS-LOGIC, COMICS-SCREEN, WHATS-NEW | software acceptance PASS
One test per logic fix (tests/comics/test_comic_logic.py), service and route tests (tests/comics/test_comic_service.py), notes and release tests. Forty pages: texts that do not fit 9 -> 4; the final code changes only the footnotes of pages 35 and 37 against the reviewed render, as intended. First whole-suite run found one server text without English, corrected. Not covered: a paid run, real manga.

## 2026-12-30T20:15:22Z | QUEUE and REFUSED-KEY | software acceptance PASS
Tests: refused key (401, 403, insufficient_quota) in tests/translate/test_rejection_retry.py, and the real SDK against a local server; the documents' line in tests/translate/test_document_draft.py; the comics' line in tests/comics/test_comic_service.py. Browser, offline: three PDFs and two comics in line, refusal message, continuing joins the line. Not covered: a live translated page through the window.

## 2026-12-30T22:44:57Z | COMICS-SCREEN live trial | software acceptance PASS
Compared by eye with the source. Dialogue is readable and in the right order. Defects: source letters left in about ten balloons (the erased area is only part of the balloon); page 39: two balloons read as one, so one is empty; page 37: one balloon read as two, the second translation was skipped (overlapping_region) and the first cut to a fragment by comic-shorten; missing glyphs for the copyright sign and a kanji; ACERTIJOS misread as ACIERTOS; the speaker of the previous scene carried over to pages 39-40. No code changed. Japanese not tested.

## 2026-12-30T23:14:00Z | COMICS-BALLOONS | software acceptance PASS
Compared by eye with the source and the first result. Fixed: source letters in about ten balloons, the empty balloon of page 39, the cut and the missing text of page 37, the copyright sign, cries captioned outside their balloon. The new tests fail on the old code. Left: single letters on pages 37, 38, 39 and 40, the ends of three credit lines on page 3; misreadings by Luna on page 39. On the forty saved pages: a few pen strokes beside a balloon lost on pages 11 and 39. The square beside a kanji on page 37 was fixed after the run and is checked by a test only. Japanese not tested.

## 2026-12-31T06:06:12Z | EDGE-CASES and the Sol reading of five comic pages | software acceptance PASS
Documents, comics and learning edge cases pass after the fixes, including a whole novel of 349 units with no call sent twice. Sol reads dense and hand-lettered balloons clearly better than Luna (page 39 whole, 'iconoclastas' right, no reversed sentence), at about 4.6 cents a page against 0.5; a few letters, invented signs explained in footnotes and one mistranslation by Luna remain.

## 2026-12-31T06:42:44Z | PLANNED-BUDGET and the four paid runs | software acceptance PASS
On 13 finished real jobs the budget needed fell from 6-238 to 1.5-106 times the real cost (1.5-10 for whole documents). Through the real server with a fake model the previewed sum equals the job's own, and a budget of that sum completes. A job dearer than planned stops inside its budget and goes on after a raise. Not tried: a paid run after the change, real Japanese comics, installer and updater.

## 2026-12-31T07:12:55Z | MANGA and FRENCH-ARTICLE | software acceptance PASS
French article: drop cap, note 1 and its mark, quotation marks, correction prompt; 17 PDFs compared, only the drop-cap page changed. Manga: seven erasing defects fixed, five tests that fail on the earlier code; 47 texts erased clean, 94 with moved boxes leave one dash; Spanish pages lost nothing. Not checked: a real model on Japanese and on the new correction prompt.

## 2026-12-31T11:08:46Z | SCANNED-DROP-CAPS, DIALOGUE-MARKS, READING-DIRECTION (Claude Code) | software acceptance PASS
New tests: DropCapTests (4, real engine), dialogue marks (1), reading direction (2). Whole suite on a clean worktree: 1,904 tests, one failed (it looked for the earlier spelling of the correction prompt; test updated, passes); after the last fix of ocr.py the 403 tests of core, sources, export and review ran again and pass.

## 2026-12-31T11:38:29Z | SPEAKER-SIGNS and HELP | software acceptance PASS
Whole suite in a clean worktree: 1910 tests, 0 failures, 0 errors. All 540 editorial changes present in the reviewed copy. Known: units 159 and 340 of the novel lack text.

## 2026-12-31T12:00:54Z | SECOND-REQUEST | software acceptance PASS
Whole suite in a clean worktree: 1911 tests, 0 failures, 0 errors, after ten tests whose fake model answers a long unit with one sentence were told not to check its length. Export compared before and after on six saved EPUB jobs, clean-up on 18 saved jobs.

## 2026-12-31T14:29:39Z | Notes of the Gagner la guerre run: missing paragraphs, refused answers, Hebrew contents | software acceptance PASS
whole suite in 16 parts, no failure

## 2026-12-31T16:14:46Z | PARAGRAPH-FORM and SHORT-NAMES | software acceptance PASS
1,922 tests in 16 parts: 5 tests failed on time limits or dropped local connections while the computer was fully loaded; all 5 passed when run again on their own (two with their whole files). Contracts: audit/contracts/paragraph_form.md, audit/contracts/reviewer_comparison.md.

## 2026-12-31T17:02:31Z | MEANING-REVIEW and new models | software acceptance PASS
Whole suite in 16 parts: all passed but two. test_800k_char_50_chapter_preview_is_fast_in_every_quality went over its 60 s limit under load and passed alone (15 to 28 s); the new test_remarks_are_corrected_in_place failed because its fake reviewer looked for the source in the wrong place, was fixed and passed 6 of 6 repeats and the module run. Not run: a whole book with a real model.

## 2026-12-31T17:22:21Z | MEANING-REVIEW: names of people and places are never changed | software acceptance PASS
Whole suite in 16 parts: all passed. Simulation on two books: replacing Zé as plain text would have changed 104 ordinary words. Of 474 real remarks, 12 touch a bound name or term and none of them is applied in one unit any more.

## 2026-12-31T17:36:04Z | Names that are also ordinary words | software acceptance PASS
Whole suite in 16 parts: all passed. The rule was run on 751 names of three books and found 17.

## 2026-12-31T17:45:05Z | Part of a name in a review remark; a passage of Gagner corrected | software acceptance PASS
Whole suite in 16 parts: all passed. Merge: only one file of the EPUB changed, tags equal, counts of eight names equal.

## 2026-12-31T18:11:25Z | Names in a review remark are held whatever their capital letters; chapter XII of Gagner corrected | software acceptance PASS
Whole suite in 16 parts (temp folder on X:): all passed. Merge: 170 paragraphs, tags equal, counts of 425 names equal but for two right changes.

## 2026-12-31T19:01:09Z | Gagner: unit 171 and the epithet Main d'Argent | software acceptance PASS
Merge: 12 paragraphs, tags equal; the epithet 17 of 17 places in the saved job and in the EPUB, none left.

## 2026-12-31T19:17:24Z | Corrections keep the text's quotation marks and lose no words | software acceptance PASS
Whole suite in 16 parts: all passed. Replay: 549 corrections, 0 left for a model; 545 ordinary corrections, 1 differs.

## 2026-12-31T20:29:55Z | Quotation marks lost in a model's correction are put back | software acceptance PASS
Whole suite in 16 parts: all passed. Replay on 1,147 saved corrections: one changes outside the Gagner trial, rightly.

## 2026-12-31T20:36:44Z | An answer with an extra approval_status field is accepted | software acceptance PASS
Whole suite in 16 parts: all passed; the preserved answer was accepted without a new call.

## 2026-12-31T20:46:27Z | A single lost quotation mark beside deleted words is put back; chapter XIV of Gagner reviewed | software acceptance PASS
Whole suite in 16 parts: all passed. Replay on 1,302 saved corrections: one changes, rightly. EPUB: valid XML, same paragraph counts, two files changed.

## 2026-12-31T20:56:45Z | Chapter XIV of Gagner complete | software acceptance PASS
EPUB: valid XML, same paragraph count, one file changed; saved book and EPUB agree on these units.

## 2026-12-31T21:54:22Z | Two novels read in full and corrected; lessons for the code | software acceptance PASS
Documents only. Both EPUB files: valid XML, archive test, same files as before, no broken links, saved jobs updated. No test run: no code changed.

## 2027-01-01T03:31:41Z | La Horde du Contrevent reviewed in full by GPT-6.2 Sol through Codex | software acceptance PASS
EPUB: zip and XML valid, same file list, 110 links resolve, no Latin letter inside a Hebrew word, every correction placed once (HARD 0), pages of chapters 29, 39 and 42 looked at. No program code changed, so no test run.
