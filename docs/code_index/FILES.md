# Files

No paths are excluded (configure `exclude` in `.code-index.json`).

The generated index itself (`docs/code_index/`) is not indexed. 576 tracked files; 254 code files (linked to their pages).

## (repo root)

| File | Kind | Size | Purpose |
|---|---|---|---|
| `.gitattributes` | other | 10 lines |  |
| `.gitignore` | other | 14 lines |  |
| `AGENTS.md` | markdown | 22 lines | Repository execution contract |
| `CLAUDE.md` | markdown | 36 lines | Claude Code in this repository |
| `Install.bat` | bat | 32 lines |  |
| `README.md` | markdown | 432 lines | Scholarly translation |
| `Run Scholarly Translation.vbs` | vbs | 23 lines |  |
| [install.ps1](files/install.ps1.md) | powershell | 491 lines |  |
| `model_config.example.json` | json | 31 lines |  |
| `requirements.txt` | text | 7 lines |  |
| [run-ui.ps1](files/run-ui.ps1.md) | powershell | 200 lines |  |

## .githooks/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `post-commit` | other | 3 lines |  |
| `post-merge` | other | 3 lines |  |

## audit/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `attempts.jsonl` | jsonl | 83 lines |  |
| `claude_integration_conductor.md` | markdown | 1133 lines | Claude Integration Conductor — Scholarly Translation Project |
| `current_state.md` | markdown | 293 lines | Current state - LA HORDE REVIEWED IN FULL BY SOL THROUGH CODEX, not yet released (Claude Code conductor, 2027-01-01) |
| `gate_10_corpus_preparation.md` | markdown | 30 lines | Gate 10 public corpus preparation — 2026-10-01 |
| `gate_10_corpus_summary.json` | json | 197 lines |  |
| `gate_10_source_candidates.md` | markdown | 18 lines | Gate 10 public source candidates (2026-10-01) |
| `gate_history.md` | markdown | 817 lines | Gate 0 \| historical 2026-09-29 (time unknown) \| imported 2026-09-29T09:24:51.806127+00:00 |
| `model_calls.jsonl` | jsonl | 41 lines |  |
| `run_history.md` | markdown | 1407 lines | Gate 0 \| historical 2026-09-29 (time unknown) \| imported 2026-09-29T09:24:51.806127+00:00 |

## audit/checkpoints/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `roman_pages_e035107.md` | markdown | 33 lines | Current state — ROMAN-PAGES fix on main (not pushed); LEARN-PARALLEL uncommitted in the working tree |

## audit/contracts/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `article_notes.md` | markdown | 73 lines | ARTICLE-NOTES — footnotes, reference lists, page furniture and mathematics in PDF articles |
| `automation_1.md` | markdown | 48 lines | AUTOMATION-1 — model-aware accounting and local token counting |
| `automation_2.md` | markdown | 50 lines | AUTOMATION-2 — planned chapter processing and resumable local work |
| `automation_3.md` | markdown | 36 lines | AUTOMATION-3 — model/key settings and visible costs in the local UI |
| `automation_4.md` | markdown | 34 lines | AUTOMATION-4 — requested PDF typography and visible progress |
| `book_reference_animation.md` | markdown | 19 lines | BOOK-REFERENCE — reference-based pixel book animation |
| `book_voice.md` | markdown | 28 lines | BOOK-VOICE — register and key words from the first source-pass step |
| `cjk_structure.md` | markdown | 52 lines | CJK-STRUCTURE: Japanese and mixed Japanese/Latin page structure |
| `clean_text.md` | markdown | 5 lines | CLEAN-TEXT-1: cleaner translated text (conductor, 2026-12-30) |
| `cloud_library.md` | markdown | 204 lines | CLOUD-LIBRARY contract — Google sign-in, Drive library, bring-your-own-key guide |
| `comic_review.md` | markdown | 33 lines | COMIC-REVIEW — the literary engine's review mechanism for comics |
| `comic_sign_edit.md` | markdown | 31 lines | COMIC-SIGNS-ERASE — balloon-wide erase, separated neighbours, signs re-lettered by an image model |
| `comic_translation.md` | markdown | 122 lines | COMIC — comic page translation (detect, recognise, translate in context, typeset in place) |
| `comics_screen.md` | markdown | 60 lines | COMICS-LOGIC, COMICS-SCREEN and WHATS-NEW |
| `data_spine.md` | markdown | 12 lines | Gate 1 data spine — current contract |
| `edge_cases.md` | markdown | 37 lines | EDGE-CASES - real files through every route of the program |
| `export_niqqud.md` | markdown | 38 lines | EXPORT-NIQQUD — merged EPUB blocks and niqqud leaking into the prose |
| `final_reading_lessons_he.md` | markdown | 113 lines | לקחים מהקריאה המלאה של שני הספרים |
| `gate_1.md` | markdown | 20 lines | Gate 1 task contract — offline skeleton |
| `gate_10.md` | markdown | 10 lines | Gate 10 contract — evidence-based quality pilot |
| `gate_10_corpus.md` | markdown | 13 lines | Gate 10 continuation: public candidate corpus preparation |
| `gate_11.md` | markdown | 15 lines | Gate 11 — persistent budget, cache and usage controls |
| `gate_11_builder_scope.json` | json | 75 lines |  |
| `gate_12.md` | markdown | 64 lines | Gate 12 contract — versioned translation profiles |
| `gate_1_fix.md` | markdown | 13 lines | G1-offline-skeleton — one targeted acceptance fix |
| `gate_2.md` | markdown | 13 lines | Gate 2 — digital PDF extraction |
| `gate_3.md` | markdown | 13 lines | Gate 3 — local OCR fallback |
| `gate_4.md` | markdown | 16 lines | Gate 4 — source resolution and versioned segmentation |
| `gate_4_fix.md` | markdown | 16 lines | Gate 4 targeted repair — G4-A2 / G4-C2 |
| `gate_5.md` | markdown | 14 lines | Gate 5 — versioned scholarly terminology and approved memory |
| `gate_6.md` | markdown | 14 lines | Gate 6 — bounded provider adapter and live access probe |
| `gate_7.md` | markdown | 14 lines | Gate 7 — first source-bound translation draft and formal checks |
| `gate_8.md` | markdown | 12 lines | Gate 8 contract — conditional semantic review and one correction |
| `gate_9.md` | markdown | 10 lines | Gate 9 contract — human review, approval and bilingual export |
| `indented_quotes.md` | markdown | 29 lines | INDENTED-QUOTES contract |
| `language_learning_prompt_package.md` | markdown | 33 lines | LEARN-PROMPTS — delivery contract |
| `learn_0.md` | markdown | 15 lines | LEARN-0 executable bootstrap |
| `learn_1.md` | markdown | 54 lines | LEARN-1 parallel component contracts |
| `learn_2.md` | markdown | 31 lines | LEARN-2 orchestration and HTTP contract |
| `learn_3.md` | markdown | 56 lines | LEARN-3 UI builder contract |
| `learn_4.md` | markdown | 62 lines | LEARN-4 user correction: cumulative reading and visible vocabulary |
| `learn_5.md` | markdown | 39 lines | LEARN-5 — optional click gloss, scoped verification and expansion direction |
| `learn_6.md` | markdown | 140 lines | LEARN-6 — same-call vocabulary growth and five-language learning |
| `learn_7.md` | markdown | 83 lines | LEARN-7 — offline learning book export |
| `learn_arabic_frontmatter.md` | markdown | 25 lines | LEARN-ARABIC-FRONTMATTER |
| `learn_parallel.md` | markdown | 48 lines | LEARN-PARALLEL — concurrent language and book learning |
| `learn_salvage.md` | markdown | 42 lines | LEARN-SALVAGE — tolerant learning answers and a book notebook |
| `learning_english_base.md` | markdown | 67 lines | LEARN-EN-BASE — language learning from an English book; learning window in English |
| `learning_grammar_lesson.md` | markdown | 47 lines | Contract: learning grammar lesson (per chapter) |
| `library_html_installer.md` | markdown | 63 lines | LIBRARY-HTML-INSTALLER contract |
| `literary_notebook.md` | markdown | 55 lines | LIT-NOTEBOOK — mandatory budget, rolling book notebook, sharper literary review |
| `long_documents_chapters.md` | markdown | 47 lines | LONG-DOCS — real chapters, size safety and planner scale |
| `manga_and_french_article.md` | markdown | 132 lines | MANGA and FRENCH-ARTICLE (2026-12-31) |
| `meaning_review.md` | markdown | 97 lines | MEANING-REVIEW: an optional review by a stronger model, and names corrected in the whole book |
| `names_cross_qa.md` | markdown | 197 lines | NAMES-CROSSQA — name table, cross-chapter QA, notebook keeper fixes |
| `openai_account_sign_in.md` | markdown | 173 lines | OPENAI-ACCOUNT: Sign in with ChatGPT, plan usage first, API key on exhaustion |
| `overlapping_chapters.md` | markdown | 12 lines | OVERLAP-1: several chapters in work together, the user's choice (conductor, 2026-12-30) |
| `paragraph_form.md` | markdown | 49 lines | PARAGRAPH-FORM: the first request of a new EPUB is a form with a field for every paragraph (2026-12-31) |
| `parallel_calls.md` | markdown | 10 lines | SPEED-1: a chapter's independent calls run together (conductor, 2026-12-30) |
| `pdf_typography.md` | markdown | 20 lines | PDF-TYPOGRAPHY contract |
| `planned_budget.md` | markdown | 35 lines | PLANNED-BUDGET - what a job must have to start, and remarks lost at a broken line |
| `profile_everywhere.md` | markdown | 57 lines | PROFILE-EVERYWHERE: a drawn profile picture and a sign-in window on every screen |
| `prompt_fixes.md` | markdown | 43 lines | PROMPT-FIXES — contradictions and gaps in the runtime prompts |
| `provider_model_selection.md` | markdown | 93 lines | Provider and model selection contract |
| `queue_and_refused_key.md` | markdown | 26 lines | QUEUE and REFUSED-KEY (2026-12-30) |
| `reasoning_caps.md` | markdown | 19 lines | REASONING-CAPS — user-directed fix, 2026-10-07 |
| `reasoning_choice.md` | markdown | 46 lines | REASONING-CHOICE — per-role reasoning effort selectable in the UI |
| `remember_keys.md` | markdown | 35 lines | REMEMBER-KEYS — opt-in local persistence of API keys, header key indicator |
| `review_effect.md` | markdown | 96 lines | REVIEW-EFFECT — unblock, grounded review that actually corrects, notebook context |
| `review_fixes_1.md` | markdown | 22 lines | REVIEW-FIXES-1 — eight bugs found by the 2026-12-30 code review |
| `review_fixes_2.md` | markdown | 25 lines | REVIEW-FIXES-2 — the remaining bugs and slowness of the 2026-12-30 code review |
| `review_fixes_3.md` | markdown | 21 lines | REVIEW-FIXES-3 — the rest of the 2026-12-30 code review: small bugs and superfluous code |
| `review_suggestions.md` | markdown | 37 lines | REVIEW-SUGGESTIONS — apply review suggestions automatically; idiomatic translation |
| `reviewer_comparison.md` | markdown | 74 lines | REVIEWER-COMPARISON: which reviewer finds errors of meaning (2026-12-31, trial only; no product change) |
| `scanned_ocr_vision.md` | markdown | 44 lines | SCANNED-OCR — scanned PDFs in the simple flow, with model vision review |
| `scholarly_parity.md` | markdown | 44 lines | SCHOLARLY-PARITY — notebook, name table and cross-chapter QA for scholarly books |
| `scholarly_profile_and_math.md` | markdown | 58 lines | SCHOLARLY-MATH — profile-aware notebook, academic triggers, mathematics |
| `session_a_structure_segmentation.md` | markdown | 86 lines | Session A contract — logical structure and semantic segmentation |
| `session_c_review_qa.md` | markdown | 14 lines | Session C — optional semantic review, candidate comparison and chapter QA |
| `session_d2_persistent_document_state.md` | markdown | 178 lines | Session D2 — Persistent Cross-Chapter Document State |
| `session_d_context_strategy.md` | markdown | 125 lines | Session D — Context Strategy |
| `session_epub_digital_text_schema.md` | markdown | 192 lines | Session EPUB-Schema — non-geometric digital-text source evidence |
| `session_f_simple_ui_integration.md` | markdown | 230 lines | Session F — Simple UI Integration |
| `session_x_export.md` | markdown | 111 lines | Session X — PDF/EPUB Reconstruction and Export |
| `single_server_instance.md` | markdown | 22 lines | SINGLE-INSTANCE — one local server per data folder |
| `target_languages.md` | markdown | 48 lines | TARGET-LANGUAGES — target-language packs, deterministic output checks, target choice in the UI |
| `topic_layout.md` | markdown | 31 lines | Contract: TOPIC-LAYOUT (package and tests by topic/role) |
| `translation_logic.md` | markdown | 42 lines | TRANSLATION-LOGIC — fixes to the translation process itself |
| `ui_decisions.md` | markdown | 9 lines | UI source and terminology decisions |
| `ui_library_redesign.md` | markdown | 14 lines | UI-LIBRARY-REDESIGN — the library design in the real application |
| `ui_local.md` | markdown | 10 lines | Local UI shell contract |
| `ui_polish.md` | markdown | 77 lines | UI-POLISH — shorter result messages, one-screen layout, clear progress, English interface |
| `ui_simple.md` | markdown | 70 lines | Simple document translation — user-directed UX correction, 2026-10-04 |
| `user_decided_blocks.md` | markdown | 97 lines | BLOCK-DECISIONS — user-decided budget/stop blocks and in-progress jobs |
| `user_terms.md` | markdown | 46 lines | USER-TERMS: personal glossary, binding user terms, term check |

## audit/raw/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `20260929T092338Z-claude-verification.json` | json | 117 lines |  |
| `20260929T092338Z-gate0-prior.md` | markdown | 41 lines | Gate 0 — environment and access |
| `20260929T094558Z-gate1-builder.json` | json | 175 lines |  |
| `20260929T094936Z-gate1-fix.json` | json | 303 lines |  |
| `addendum_2026-10-05_persistent_state.md` | markdown | 228 lines | User addendum, 2026-10-05: Cross-Chapter Persistent Translation State Integration |

## audit/support/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [prepare_gate10_candidates.py](files/audit/support/prepare_gate10_candidates.py.md) | python | 211 lines | Prepare unapproved, reproducible source candidates from local public PDFs. |

## docs/architecture/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `ARCHITECTURE.md` | markdown | 275 lines | Runtime architecture contracts |
| `AUTOMATION_WORK_PLAN_HE.md` | markdown | 132 lines | תוכנית עבודה: תרגום פרקים אוטומטי, מחזור הקשר ו־QA מתוקצב |

## docs/design/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `UI_LIBRARY_REDESIGN_HE.md` | markdown | 58 lines | עיצוב הספרייה באפליקציה עצמה |

## docs/governance/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `DEVELOPMENT_WORKFLOW.md` | markdown | 52 lines | Current development controls |
| `policy_astra_conductor_claude_builder_he.md` | markdown | 237 lines | מדיניות הפיתוח: הסוכן הראשי כמנצח, סוכני משנה כבונים |
| `prompt_codex_cli_astra_conductor_translation_build_he.md` | markdown | 141 lines | פרומפט להפעלה ב־Codex CLI — מערכת תרגום מחקרי |
| `scholarly_translation_model_strategy_he.md` | markdown | 176 lines | אסטרטגיית מודלים לסביבת תרגום מחקרי |

## docs/history/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `GATE_0.md` | markdown | 41 lines | Gate 0 - current verification |

## docs/user/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `INSTALL_HE.md` | markdown | 30 lines | התקנה ראשונית (Windows, ללא שורת פקודה) |
| `LEARNING_README_HE.md` | markdown | 108 lines | למידת שפה — מדריך קצר |
| `MODEL_COSTS_HE.md` | markdown | 60 lines | טוקנים ועלויות המודלים |
| `README_START_HERE_HE.md` | markdown | 30 lines | התחילו כאן — תרגום מסמכים לעברית |
| `UI_README_HE.md` | markdown | 62 lines | תרגום PDF או EPUB לעברית |

## prompts/language_learning/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `00_conductor.md` | markdown | 136 lines | Conductor prompt — LEARN extension |
| `01_shared_contract.md` | markdown | 187 lines | LEARN shared contract — freeze before parallel work |
| `02_builder_state.md` | markdown | 60 lines | Builder A — deterministic curriculum, learner state and storage |
| `03_builder_ingestion.md` | markdown | 50 lines | Builder B — Hebrew EPUB and immutable translation-library import |
| `04_builder_generation.md` | markdown | 59 lines | Builder C — one Luna role, deterministic validation and reading render |
| `05_builder_ui.md` | markdown | 62 lines | Builder D — separate learning window and translation-library bridge |
| `06_runtime_generation.md` | markdown | 87 lines | Learning generation prompt — runtime asset source, version learning-generation@1 |
| `LANGUAGE_LEARNING_PROMPTS_HE.md` | markdown | 72 lines | חבילת פרומפטים: קריאה הדרגתית ללמידת שפה |

## prompts/language_learning/wordlists/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `README_HE.md` | markdown | 59 lines | 500 מילים לכל שפה — רשימות בסיס ללמידה |
| [build_wordlists.py](files/prompts/language_learning/wordlists/build_wordlists.py.md) | python | 165 lines | Reproduce the licensed 500-word reference lists; not a runtime dependency. |

## scholarly_translation/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/scholarly_translation/__init__.py.md) | python | 1 lines | Scholarly Translation: local document translation, learning books and comics. |
| [app_paths.py](files/scholarly_translation/app_paths.py.md) | python | 221 lines | Where the app and the user's data live (development checkout vs. installed). |

## scholarly_translation/account/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/scholarly_translation/account/__init__.py.md) | python | 1 lines | Account support: Google sign-in for the local app (no hosted backend). |
| [drive_library.py](files/scholarly_translation/account/drive_library.py.md) | python | 477 lines | Drive library sync (CLOUD-LIBRARY C2): keeps completed translation jobs in |
| [google_auth.py](files/scholarly_translation/account/google_auth.py.md) | python | 330 lines | Google installed-app OAuth 2.0 (loopback redirect, S256 PKCE), stdlib only. |
| [openai_auth.py](files/scholarly_translation/account/openai_auth.py.md) | python | 440 lines | Sign in with ChatGPT (OpenAI public client, loopback redirect, S256 PKCE), stdlib only. |

## scholarly_translation/assets/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `app.ico` | ico | 52053 bytes |  |

## scholarly_translation/assets/fonts/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `README.md` | markdown | 56 lines | Bundled PDF typefaces |
| [build_fonts.py](files/scholarly_translation/assets/fonts/build_fonts.py.md) | python | 91 lines | Offline font build, fontTools==4.62.0 (build-only, not runtime dependency). |
| `built_fonts.json` | json | 80 lines |  |
| `sources.json` | json | 180 lines |  |

## scholarly_translation/assets/fonts/culmus/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `DavidCLMPDF-Bold.ttf` | font | 36508 bytes |  |
| `DavidCLMPDF-Regular.ttf` | font | 36932 bytes |  |
| `GNU-GPL.txt` | text | 339 lines |  |
| `HadasimCLM-Bold.ttf` | font | 38076 bytes |  |
| `HadasimCLM-Regular.ttf` | font | 36768 bytes |  |
| `LICENSE-BITSTREAM.txt` | text | 11 lines |  |
| `LICENSE.txt` | text | 142 lines |  |

## scholarly_translation/assets/fonts/culmus/source/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `AAYN.fea` | fea | 22 lines |  |
| `ContextualGPOS.fea` | fea | 130 lines |  |
| `CustomPrecomp.fea` | fea | 20 lines |  |
| `Dagesh.fea` | fea | 40 lines |  |
| `David-Bold.sfd` | sfd | 8791 lines |  |
| `David-Medium.sfd` | sfd | 9090 lines |  |
| `DavidCLM-Bold.otf` | otf | 58224 bytes |  |
| `DavidCLM-Medium.otf` | otf | 55616 bytes |  |
| `HadasimCLM-Bold.sfd` | sfd | 7186 lines |  |
| `HadasimCLM-Regular.sfd` | sfd | 7183 lines |  |
| `Ladino.fea` | fea | 48 lines |  |
| `MiscSALT.fea` | fea | 13 lines |  |
| `NarrowVowels.fea` | fea | 39 lines |  |

## scholarly_translation/assets/fonts/davidlibre/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `DavidLibre-Bold.ttf` | font | 132840 bytes |  |
| `DavidLibre-Regular.ttf` | font | 127740 bytes |  |
| `OFL.txt` | text | 93 lines |  |

## scholarly_translation/assets/fonts/frankruhllibre/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `FrankRuhlLibre-Bold.ttf` | font | 71964 bytes |  |
| `FrankRuhlLibre-Regular.ttf` | font | 71908 bytes |  |
| `FrankRuhlLibre[wght].ttf` | font | 178468 bytes |  |
| `OFL.txt` | text | 105 lines |  |

## scholarly_translation/assets/fonts/notosans/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `NotoSans-Regular.ttf` | font | 646428 bytes |  |
| `NotoSans[wdth,wght].ttf` | font | 2049096 bytes |  |
| `OFL.txt` | text | 93 lines |  |

## scholarly_translation/assets/fonts/notosansmath/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `NotoSansMath-Regular.ttf` | font | 1015396 bytes |  |
| `OFL.txt` | text | 93 lines |  |

## scholarly_translation/assets/fonts/notoserifhebrew/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `NotoSerifHebrew-Bold.ttf` | font | 56272 bytes |  |
| `NotoSerifHebrew-Regular.ttf` | font | 56248 bytes |  |
| `NotoSerifHebrew[wdth,wght].ttf` | font | 183600 bytes |  |
| `OFL.txt` | text | 93 lines |  |

## scholarly_translation/assets/tessdata/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `LICENSE` | other | 202 lines |  |
| `README.md` | markdown | 6 lines | Bundled Tesseract language models |
| `eng.traineddata` | traineddata | 4113088 bytes |  |
| `fra.traineddata` | traineddata | 1130365 bytes |  |
| `jpn.traineddata` | traineddata | 2471260 bytes |  |
| `sources.json` | json | 33 lines |  |

## scholarly_translation/assets/tesseract/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `README.md` | markdown | 47 lines | Bundled Tesseract OCR engine |
| `libLerc.dll` | dll | 761261 bytes |  |
| `libarchive-13.dll` | dll | 769154 bytes |  |
| `libb2-1.dll` | dll | 34372 bytes |  |
| `libbz2-1.dll` | dll | 100964 bytes |  |
| `libcrypto-3-x64.dll` | dll | 5130880 bytes |  |
| `libdeflate.dll` | dll | 91035 bytes |  |
| `libexpat-1.dll` | dll | 188909 bytes |  |
| `libgcc_s_seh-1.dll` | dll | 150707 bytes |  |
| `libgif-7.dll` | dll | 41367 bytes |  |
| `libiconv-2.dll` | dll | 1118202 bytes |  |
| `libjbig-0.dll` | dll | 62083 bytes |  |
| `libjpeg-8.dll` | dll | 912746 bytes |  |
| `libleptonica-6.dll` | dll | 2721006 bytes |  |
| `liblz4.dll` | dll | 147105 bytes |  |
| `liblzma-5.dll` | dll | 184667 bytes |  |
| `libopenjp2-7.dll` | dll | 462194 bytes |  |
| `libpng16-16.dll` | dll | 247380 bytes |  |
| `libsharpyuv-0.dll` | dll | 57852 bytes |  |
| `libstdc++-6.dll` | dll | 2409896 bytes |  |
| `libtesseract-5.dll` | dll | 3289600 bytes |  |
| `libtiff-6.dll` | dll | 576887 bytes |  |
| `libwebp-7.dll` | dll | 743580 bytes |  |
| `libwebpmux-3.dll` | dll | 78730 bytes |  |
| `libwinpthread-1.dll` | dll | 60798 bytes |  |
| `libzstd.dll` | dll | 1179848 bytes |  |
| `sources.json` | json | 405 lines |  |
| `tesseract.exe` | exe | 66048 bytes |  |
| `zlib1.dll` | dll | 120814 bytes |  |

## scholarly_translation/assets/tesseract/LICENSES/bzip2/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `LICENSE` | other | 42 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/expat/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `COPYING` | other | 21 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/gcc-libs/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `COPYING.RUNTIME` | runtime | 73 lines |  |
| `COPYING3` | other | 674 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/giflib/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `COPYING` | other | 19 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/jbigkit/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `COPYING` | other | 339 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/leptonica/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `LICENSE` | other | 26 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/lerc/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `LICENSE` | other | 101 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/libarchive/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `LICENSE` | other | 65 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/libb2/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `LICENSE` | other | 117 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/libdeflate/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `COPYING` | other | 22 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/libiconv/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `COPYING` | other | 674 lines |  |
| `COPYING.LIB` | lib | 501 lines |  |
| `README` | other | 178 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/libiconv/libcharset/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `COPYING.LIB` | lib | 501 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/libjpeg-turbo/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `LICENSE.md` | markdown | 147 lines |  |
| `README.ijg` | ijg | 260 lines |  |
| `README.md` | markdown | 378 lines | Support for libjpeg v7 and v8 Features |

## scholarly_translation/assets/tesseract/LICENSES/libjpeg-turbo/simd/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `jsimdext.inc` | inc | 545 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/libpng/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `LICENSE` | other | 134 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/libtiff/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `LICENSE.md` | markdown | 49 lines | LibTIFF license |

## scholarly_translation/assets/tesseract/LICENSES/libwebp/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `COPYING` | other | 30 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/libwinpthread/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `COPYING` | other | 57 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/lz4/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `LICENSE` | other | 24 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/openjpeg/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `LICENSE` | other | 39 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/openssl/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `LICENSE` | other | 177 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/tesseract/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `AUTHORS` | other | 51 lines |  |
| `LICENSE` | other | 202 lines |  |
| `README.md` | markdown | 134 lines | Tesseract OCR |

## scholarly_translation/assets/tesseract/LICENSES/xz/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `COPYING` | other | 70 lines |  |
| `COPYING.0BSD` | 0bsd | 11 lines |  |
| `COPYING.GPLv2` | gplv2 | 338 lines |  |
| `COPYING.GPLv3` | gplv3 | 674 lines |  |
| `COPYING.LGPLv2.1` | 1 | 501 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/zlib/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `LICENSE` | other | 22 lines |  |

## scholarly_translation/assets/tesseract/LICENSES/zstd/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `LICENSE` | other | 30 lines |  |

## scholarly_translation/budget/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/scholarly_translation/budget/__init__.py.md) | python | 0 lines |  |
| [reasoning_budget.py](files/scholarly_translation/budget/reasoning_budget.py.md) | python | 42 lines | Local review output planning: answer allowance plus reasoning headroom. |
| [runtime_controls.py](files/scholarly_translation/budget/runtime_controls.py.md) | python | 769 lines | Persistent local call reservations, verified raw-result cache and usage events. |
| [token_counting.py](files/scholarly_translation/budget/token_counting.py.md) | python | 188 lines | Deterministic local token counting with explicitly labelled uncertainty. |

## scholarly_translation/comics/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/scholarly_translation/comics/__init__.py.md) | python | 0 lines |  |
| [detect.py](files/scholarly_translation/comics/detect.py.md) | python | 903 lines | COMIC-A local text/balloon detection (audit/contracts/comic_translation.md). |
| [edit.py](files/scholarly_translation/comics/edit.py.md) | python | 615 lines | COMIC sign editing (audit/contracts/comic_sign_edit.md). |
| [model.py](files/scholarly_translation/comics/model.py.md) | python | 605 lines | COMIC model stages (audit/contracts/comic_translation.md): prompts, strict validators, |
| [pipeline.py](files/scholarly_translation/comics/pipeline.py.md) | python | 1752 lines | COMIC pipeline and CLI (audit/contracts/comic_translation.md). |
| [records.py](files/scholarly_translation/comics/records.py.md) | python | 248 lines | COMIC data spine (audit/contracts/comic_translation.md). |
| [review.py](files/scholarly_translation/comics/review.py.md) | python | 319 lines | COMIC review on the literary engine's mechanism (audit/contracts/comic_review.md). |
| [service.py](files/scholarly_translation/comics/service.py.md) | python | 328 lines | Comics of the application's comics screen (audit/contracts/comics_screen.md): upload, start, |
| [typeset.py](files/scholarly_translation/comics/typeset.py.md) | python | 596 lines | COMIC-B: typeset translated text into comic regions and render the page |

## scholarly_translation/core/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `STRUCTURE_SCHEMA.md` | markdown | 117 lines | Document structure schema: logical nodes and semantic units |
| [__init__.py](files/scholarly_translation/core/__init__.py.md) | python | 0 lines |  |
| [article_layout.py](files/scholarly_translation/core/article_layout.py.md) | python | 516 lines | Article layout (ARTICLE-NOTES): footnotes, note marks, page furniture and reference lists. |
| [document_state.py](files/scholarly_translation/core/document_state.py.md) | python | 257 lines | Session D extension: small, versioned, source-backed persistent document |
| [document_structure.py](files/scholarly_translation/core/document_structure.py.md) | python | 995 lines | Logical document structure (schema 2): hierarchical nodes plus bounded |
| [formal_checks.py](files/scholarly_translation/core/formal_checks.py.md) | python | 160 lines | Gate 7: pure, deterministic formal checks over a source unit and its draft. |
| [records.py](files/scholarly_translation/core/records.py.md) | python | 328 lines | Validated record types for documents, pages and segments. |
| [segmentation.py](files/scholarly_translation/core/segmentation.py.md) | python | 318 lines | Segmentation: turn a resolved source reading into versioned, source-linked |
| [source_reading.py](files/scholarly_translation/core/source_reading.py.md) | python | 323 lines | Pure evidence validation and explicit human source selection. |
| [store.py](files/scholarly_translation/core/store.py.md) | python | 15 lines | Deterministic IDs for source records. |
| [target_languages.py](files/scholarly_translation/core/target_languages.py.md) | python | 176 lines | Target-language packs (audit/contracts/target_languages.md). |
| [typography.py](files/scholarly_translation/core/typography.py.md) | python | 94 lines | Mechanical clean-up of a translated unit (audit/contracts/clean_text.md): one form for each mark, |
| [work_journal.py](files/scholarly_translation/core/work_journal.py.md) | python | 318 lines | Durable per-job step journal for resumable automated chapter processing. |

## scholarly_translation/core/target_languages/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `en.md` | markdown | 91 lines | Target-language pack: English |
| `he.md` | markdown | 95 lines | Target-language pack: Hebrew |

## scholarly_translation/export/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/scholarly_translation/export/__init__.py.md) | python | 0 lines |  |
| [common.py](files/scholarly_translation/export/common.py.md) | python | 543 lines | Shared helpers for the Session X format-preserving export path |
| [epub.py](files/scholarly_translation/export/epub.py.md) | python | 658 lines | Translated EPUB export (Session X). |
| [html.py](files/scholarly_translation/export/html.py.md) | python | 178 lines | Translated HTML export (LIBRARY-HTML-INSTALLER B1). |
| [pdf.py](files/scholarly_translation/export/pdf.py.md) | python | 403 lines | Translated PDF export (Session X). |

## scholarly_translation/learning/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/scholarly_translation/learning/__init__.py.md) | python | 0 lines |  |
| [archive.py](files/scholarly_translation/learning/archive.py.md) | python | 283 lines | Local personal dictionary and immutable chapter grammar archive. |
| [assets.py](files/scholarly_translation/learning/assets.py.md) | python | 51 lines | Durable immutable EPUB templates, separate from learning text/state. |
| [catalog.py](files/scholarly_translation/learning/catalog.py.md) | python | 64 lines | Load the deterministic, explicit language learning catalogs (LEARN builder A). |
| [contracts.py](files/scholarly_translation/learning/contracts.py.md) | python | 349 lines | LEARN schema 1: pure contracts shared by independent learning components. |
| [controls.py](files/scholarly_translation/learning/controls.py.md) | python | 64 lines | User-adjustable learning preparation limits and explicit context accounting. |
| [dictionary.py](files/scholarly_translation/learning/dictionary.py.md) | python | 133 lines | Learner's-dictionary entries for lexical items, and their read-only views. |
| [epub_preserve.py](files/scholarly_translation/learning/epub_preserve.py.md) | python | 454 lines | Apply accepted learning edits to a retained EPUB without flattening its DOM. |
| [export.py](files/scholarly_translation/learning/export.py.md) | python | 317 lines | Deterministic offline exports of complete, immutable learning books. |
| [frontmatter.py](files/scholarly_translation/learning/frontmatter.py.md) | python | 21 lines | Local pass-through for a pinned prefix; original source remains intact. |
| [generation.py](files/scholarly_translation/learning/generation.py.md) | python | 663 lines | LEARN builder C: one Luna generation role, deterministic validation. |
| [importer.py](files/scholarly_translation/learning/importer.py.md) | python | 219 lines | Builder B: Hebrew EPUB and immutable translation-library import into an |
| [install_check.py](files/scholarly_translation/learning/install_check.py.md) | python | 23 lines | Read-only installation check; never creates a service or contacts providers. |
| [lesson.py](files/scholarly_translation/learning/lesson.py.md) | python | 207 lines | Per-chapter grammar lesson: one Luna call after a chapter's chunks are accepted. |
| [planner.py](files/scholarly_translation/learning/planner.py.md) | python | 185 lines | Pure, deterministic chunk planning for language learning (LEARN builder A). |
| [render.py](files/scholarly_translation/learning/render.py.md) | python | 70 lines | LEARN builder C: safe RTL HTML rendering for a prepared reading chunk. |
| [service.py](files/scholarly_translation/learning/service.py.md) | python | 949 lines | Isolated learning orchestration; the translation worker is never invoked. |
| [state.py](files/scholarly_translation/learning/state.py.md) | python | 106 lines | Pure learner-state transition for the single "קראתי" completion event. |
| [store.py](files/scholarly_translation/learning/store.py.md) | python | 366 lines | Small local filesystem store for language learning state (LEARN builder A). |
| [vocabulary.py](files/scholarly_translation/learning/vocabulary.py.md) | python | 97 lines | Bounded model proposals and persistent definitions; no model or file I/O. |

## scholarly_translation/learning/data/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `ar_starter.json` | json | 54 lines |  |
| `fr_common_v1.json` | json | 528 lines |  |
| `fr_common_v2.json` | json | 6613 lines |  |

## scholarly_translation/learning/prompts/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `08_learning_generation.md` | markdown | 102 lines | Learning generation prompt — runtime asset, version learning-generation@1 |
| `09_learning_cumulative_generation.md` | markdown | 117 lines | Learning generation prompt — runtime asset, version learning-generation@2 |
| `10_learning_open_vocabulary.md` | markdown | 71 lines | Learning generation runtime asset — learning-generation@3 |
| `11_learning_grammar_lesson.md` | markdown | 53 lines | Learning grammar lesson runtime asset — learning-lesson@1 |
| `12_learning_dictionary_entries.md` | markdown | 27 lines | Learning dictionary entries runtime asset — learning-dictionary@1 |
| `13_learning_book_notebook.md` | markdown | 87 lines | Learning generation runtime asset — learning-generation@4 |

## scholarly_translation/learning/wordlists/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `ar_starter.md` | markdown | 54 lines | ערבית ספרותית — רשימת התחלה |
| `de_500.md` | markdown | 515 lines | גרמנית: 500 צורות מילים נפוצות |
| `es_500.md` | markdown | 515 lines | ספרדית: 500 צורות מילים נפוצות |
| `european_500.json` | json | 15106 lines |  |
| `fr_500.md` | markdown | 515 lines | צרפתית: 500 צורות מילים נפוצות |
| `it_500.md` | markdown | 515 lines | איטלקית: 500 צורות מילים נפוצות |
| `yi_500.md` | markdown | 515 lines | יידיש: 500 צורות מילים נפוצות |

## scholarly_translation/models/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/scholarly_translation/models/__init__.py.md) | python | 0 lines |  |
| [adapter.py](files/scholarly_translation/models/adapter.py.md) | python | 749 lines | Provider-independent text-generation adapters (provider plumbing only). |
| [catalog.py](files/scholarly_translation/models/catalog.py.md) | python | 268 lines | Secret-free model catalogue: dated list pricing and context/output limits. |
| [chatgpt_plan.py](files/scholarly_translation/models/chatgpt_plan.py.md) | python | 350 lines | Plan-first text generation through "Sign in with ChatGPT" plan usage. |
| [config.py](files/scholarly_translation/models/config.py.md) | python | 245 lines | Versioned, secret-free provider/model configuration. |
| [key_store.py](files/scholarly_translation/models/key_store.py.md) | python | 116 lines | Opt-in persistent storage for provider API keys. |
| [settings.py](files/scholarly_translation/models/settings.py.md) | python | 204 lines | UI-facing model/QA settings: catalogue listing and a config-from-selections |
| [timing.py](files/scholarly_translation/models/timing.py.md) | python | 45 lines | Wall-time planning estimate for provider calls: a hypothesis, not a provider promise. |

## scholarly_translation/review/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/scholarly_translation/review/__init__.py.md) | python | 0 lines |  |
| [cross_chapter_qa.py](files/scholarly_translation/review/cross_chapter_qa.py.md) | python | 202 lines | Cross-chapter QA: windows of consecutive chapters, prompt, response parsing, unit location. |
| [output_checks.py](files/scholarly_translation/review/output_checks.py.md) | python | 207 lines | Deterministic output checks (audit/contracts/target_languages.md). |
| [review_qa.py](files/scholarly_translation/review/review_qa.py.md) | python | 704 lines | Session C: optional semantic review and chapter QA. |
| [review_salvage.py](files/scholarly_translation/review/review_salvage.py.md) | python | 123 lines | REVIEW-EFFECT salvage (contract: audit/contracts/review_effect.md). |
| [semantic_review.py](files/scholarly_translation/review/semantic_review.py.md) | python | 180 lines | Deterministic risk flags over a source unit. |

## scholarly_translation/runtime_prompts/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `04_independent_semantic_review.md` | markdown | 83 lines | Independent Semantic Review Runtime Prompt |
| `06_chapter_level_qa.md` | markdown | 102 lines | Chapter-Level QA Runtime Prompt |
| `07_book_notebook_keeper.md` | markdown | 45 lines | Book Notebook Keeper Runtime Prompt |
| `08_ocr_vision_review.md` | markdown | 21 lines | OCR Vision Review Runtime Prompt |
| `09_name_table.md` | markdown | 34 lines |  |
| `10_cross_chapter_qa.md` | markdown | 47 lines | Cross-Chapter QA Runtime Prompt |
| `14_comic_recognition.md` | markdown | 28 lines | Comic Text Recognition Runtime Prompt |
| `15_comic_translation.md` | markdown | 54 lines | Comic Translation Runtime Prompt |
| `16_comic_shorten.md` | markdown | 11 lines | Comic Shortening Runtime Prompt |
| `17_comic_review.md` | markdown | 50 lines | Comic Independent Review Runtime Prompt |
| `18_comic_correction.md` | markdown | 17 lines | Comic Correction Runtime Prompt |
| `19_comic_reread.md` | markdown | 11 lines | Comic Source Re-reading Runtime Prompt |
| `20_comic_placement.md` | markdown | 11 lines | Comic Placement Check Runtime Prompt |

## scholarly_translation/sources/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/scholarly_translation/sources/__init__.py.md) | python | 0 lines |  |
| [epub_archive.py](files/scholarly_translation/sources/epub_archive.py.md) | python | 427 lines | Shared, defensive EPUB-archive-reading primitives. |
| [epub_extract.py](files/scholarly_translation/sources/epub_extract.py.md) | python | 177 lines | Digital-text EPUB extraction: pure archive/XHTML-block extraction into |
| [ocr.py](files/scholarly_translation/sources/ocr.py.md) | python | 404 lines | Local Tesseract OCR fallback for image-only or failed-text pages. |
| [pdf_extract.py](files/scholarly_translation/sources/pdf_extract.py.md) | python | 280 lines | Digital PDF extraction: pdfplumber-based text and geometry extraction into Document records. |
| [scanned_ocr.py](files/scholarly_translation/sources/scanned_ocr.py.md) | python | 260 lines | SCANNED-OCR (audit/contracts/scanned_ocr_vision.md): scanned PDF pages in the |

## scholarly_translation/translate/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/scholarly_translation/translate/__init__.py.md) | python | 0 lines |  |
| [book_notebook.py](files/scholarly_translation/translate/book_notebook.py.md) | python | 717 lines | Rolling, model-maintained book notebook (``book-notebook@1``). |
| [chapter_pipeline.py](files/scholarly_translation/translate/chapter_pipeline.py.md) | python | 3063 lines | Chapter planning and bounded, journalled execution. All outputs are drafts. |
| [context_strategy.py](files/scholarly_translation/translate/context_strategy.py.md) | python | 299 lines | Session D: semantic-unit, chapter-aware translation context selection. |
| [document_draft.py](files/scholarly_translation/translate/document_draft.py.md) | python | 1255 lines | Automated whole-document drafts, driven by the canonical translation |
| [glossary.py](files/scholarly_translation/translate/glossary.py.md) | python | 271 lines | Versioned scholarly terminology glossary. |
| [job_blocks.py](files/scholarly_translation/translate/job_blocks.py.md) | python | 343 lines | User-decided blocks for automation jobs (contract: audit/contracts/user_decided_blocks.md). |
| [name_table.py](files/scholarly_translation/translate/name_table.py.md) | python | 627 lines | Book name table (``name-table@1``): one binding Hebrew form per name. |
| [term_correction.py](files/scholarly_translation/translate/term_correction.py.md) | python | 242 lines | Correct one name or term inside a book that is being, or was, translated (TRANSLATION-LOGIC D). |
| [translation.py](files/scholarly_translation/translate/translation.py.md) | python | 696 lines | Gate 7: smallest source-bound scholarly translation job. |
| [translation_profiles.py](files/scholarly_translation/translate/translation_profiles.py.md) | python | 215 lines | Gate 12: versioned scholarly/literary translation profile prompts. |
| [user_glossary.py](files/scholarly_translation/translate/user_glossary.py.md) | python | 150 lines | Personal glossary (USER-TERMS): term choices the user keeps across documents. |

## scholarly_translation/ui/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/scholarly_translation/ui/__init__.py.md) | python | 0 lines |  |
| `bindery.js` | js | 35 lines |  |
| `cat.css` | css | 152 lines |  |
| `cat.js` | js | 933 lines |  |
| `comics.css` | css | 19 lines |  |
| `comics.html` | html | 50 lines |  |
| `comics.js` | js | 221 lines |  |
| `help.html` | html | 358 lines |  |
| `keys_guide.html` | html | 118 lines |  |
| `learning-theme.css` | css | 51 lines |  |
| `learning.css` | css | 136 lines |  |
| `learning.html` | html | 143 lines |  |
| `learning.js` | js | 795 lines |  |
| `learning_help.html` | html | 68 lines |  |
| `profile.css` | css | 35 lines |  |
| `profile.js` | js | 232 lines |  |
| `segments.js` | js | 63 lines |  |
| `shelf.js` | js | 167 lines |  |
| `ui-theme.css` | css | 351 lines |  |
| `ui.css` | css | 65 lines |  |
| `ui.html` | html | 184 lines |  |
| `ui.js` | js | 1716 lines |  |
| [web_ui.py](files/scholarly_translation/ui/web_ui.py.md) | python | 1395 lines | The local browser interface. No runtime service beyond localhost. |
| `whats_new.json` | json | 37 lines |  |

## scholarly_translation/update/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/scholarly_translation/update/__init__.py.md) | python | 1 lines | Signed delta self-update (contract C6). |
| [manifest.py](files/scholarly_translation/update/manifest.py.md) | python | 227 lines | Release manifest: schema, Ed25519 signature check, path/URL/version rules. |
| [updater.py](files/scholarly_translation/update/updater.py.md) | python | 511 lines | Background update check, staging, switch and rollback. |

## scripts/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [handoff_to_claude.ps1](files/scripts/handoff_to_claude.ps1.md) | powershell | 36 lines |  |

## scripts/design/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [serve_ui_sandbox.py](files/scripts/design/serve_ui_sandbox.py.md) | python | 41 lines | Serve the real web UI from this checkout against a throwaway data folder, for design checks. |
| `verify_ui_redesign.mjs` | mjs | 189 lines |  |

## scripts/release/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [build_release.py](files/scripts/release/build_release.py.md) | python | 290 lines | Prepare a release of the runtime files for the public distribution repo. |
| [sign_manifest.py](files/scripts/release/sign_manifest.py.md) | python | 95 lines | Sign manifest.json with the owner's offline Ed25519 key, or create a key. |

## scripts/release/dist/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `.gitattributes` | other | 3 lines |  |
| `.gitignore` | other | 6 lines |  |
| `README.md` | markdown | 319 lines | מה זה? |

## scripts/release/dist/assets/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `banner.png` | png | 152041 bytes |  |
| `library-cat.png` | png | 27231 bytes |  |

## scripts/release/setup_exe/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `SetupLauncher.cs` | cs | 121 lines |  |
| `app.ico` | ico | 52053 bytes |  |
| `app.manifest` | manifest | 17 lines |  |

## scripts/release/tesseract/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [build_bundle.py](files/scripts/release/tesseract/build_bundle.py.md) | python | 84 lines | Rebuild scholarly_translation/assets/tesseract/ from the official installer. |
| [strip_pe.py](files/scripts/release/tesseract/strip_pe.py.md) | python | 94 lines | Remove debug information from MinGW-built 64-bit Windows PE files. |

## site/

| File | Kind | Size | Purpose |
|---|---|---|---|
| `index.html` | html | 82 lines |  |
| `keys.html` | html | 85 lines |  |
| `privacy.html` | html | 51 lines |  |
| `site.css` | css | 18 lines |  |

## tests/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [_article_pdf.py](files/tests/_article_pdf.py.md) | python | 84 lines | Synthetic journal article PDF for ARTICLE-NOTES tests (reportlab, no network). |
| [_chapter_pipeline_reference.py](files/tests/_chapter_pipeline_reference.py.md) | python | 742 lines | FROZEN reference copy of the pre-LONG-DOCS planner (regression oracle). Do not edit. |
| [_long_docs_synth.py](files/tests/_long_docs_synth.py.md) | python | 72 lines | Synthetic long-document builders for planner tests (no files, no network). |
| [comic_fixtures.py](files/tests/comic_fixtures.py.md) | python | 161 lines | Synthetic comic pages for the COMIC tests (audit/contracts/comic_translation.md). |
| [ocr_fixture.py](files/tests/ocr_fixture.py.md) | python | 139 lines | Tiny original image-only PDF and fake-engine fixtures for Gate 3 OCR tests. |
| [pdf_fixture.py](files/tests/pdf_fixture.py.md) | python | 54 lines | Tiny original PDF fixtures for Gate 2 digital extraction tests (reportlab-generated, never committed). |
| `test_learning_ui_compat.js` | js | 16 lines |  |

## tests/account/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/tests/account/__init__.py.md) | python | 0 lines |  |
| [test_drive_library.py](files/tests/account/test_drive_library.py.md) | python | 373 lines | Offline tests for the Drive library sync (in-memory fake Drive, no network). |
| [test_google_auth.py](files/tests/account/test_google_auth.py.md) | python | 275 lines | Offline tests for Google sign-in (injected transport, store and clock). |
| [test_openai_auth.py](files/tests/account/test_openai_auth.py.md) | python | 482 lines |  |

## tests/budget/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/tests/budget/__init__.py.md) | python | 0 lines |  |
| [test_reasoning_caps.py](files/tests/budget/test_reasoning_caps.py.md) | python | 168 lines | Offline regression for review reasoning starving the visible answer. |
| [test_runtime_controls.py](files/tests/budget/test_runtime_controls.py.md) | python | 754 lines |  |

## tests/comics/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/tests/comics/__init__.py.md) | python | 0 lines |  |
| [test_comic_chain.py](files/tests/comics/test_comic_chain.py.md) | python | 69 lines | COMIC integration: local detection feeds typesetting and rendering |
| [test_comic_detect.py](files/tests/comics/test_comic_detect.py.md) | python | 144 lines | COMIC-A (audit/contracts/comic_translation.md): local text/balloon detection on synthetic |
| [test_comic_edit.py](files/tests/comics/test_comic_edit.py.md) | python | 238 lines | COMIC sign editing (audit/contracts/comic_sign_edit.md): offline, fake image client. |
| [test_comic_logic.py](files/tests/comics/test_comic_logic.py.md) | python | 410 lines | COMICS-LOGIC (audit/contracts/comics_screen.md): one test per defect found on real pages, and |
| [test_comic_model.py](files/tests/comics/test_comic_model.py.md) | python | 391 lines | COMIC model stages (audit/contracts/comic_translation.md): prompts, validators, |
| [test_comic_pipeline.py](files/tests/comics/test_comic_pipeline.py.md) | python | 732 lines | COMIC pipeline (audit/contracts/comic_translation.md): input loading, mock end-to-end, |
| [test_comic_records.py](files/tests/comics/test_comic_records.py.md) | python | 79 lines | COMIC-0 data spine and fixture (audit/contracts/comic_translation.md). |
| [test_comic_review.py](files/tests/comics/test_comic_review.py.md) | python | 107 lines | COMIC review on the literary mechanism (audit/contracts/comic_review.md). |
| [test_comic_service.py](files/tests/comics/test_comic_service.py.md) | python | 243 lines | COMICS-SCREEN (audit/contracts/comics_screen.md): the service behind the comics window and its |
| [test_comic_typeset.py](files/tests/comics/test_comic_typeset.py.md) | python | 239 lines | COMIC-B acceptance tests (audit/contracts/comic_translation.md), offline. |

## tests/core/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/tests/core/__init__.py.md) | python | 0 lines |  |
| [test_cjk_structure.py](files/tests/core/test_cjk_structure.py.md) | python | 142 lines | Structure of Japanese and mixed Japanese/Latin pages (CJK-STRUCTURE). |
| [test_data_spine.py](files/tests/core/test_data_spine.py.md) | python | 40 lines |  |
| [test_document_state.py](files/tests/core/test_document_state.py.md) | python | 368 lines | Cross-chapter persistent translation state (Session D extension). |
| [test_indented_quotes.py](files/tests/core/test_indented_quotes.py.md) | python | 105 lines | INDENTED-QUOTES: block quotations set off by indentation alone become ``quotation`` nodes. |
| [test_skeleton.py](files/tests/core/test_skeleton.py.md) | python | 151 lines |  |
| [test_structure.py](files/tests/core/test_structure.py.md) | python | 569 lines |  |
| [test_structure_v2.py](files/tests/core/test_structure_v2.py.md) | python | 419 lines |  |
| [test_target_languages.py](files/tests/core/test_target_languages.py.md) | python | 358 lines | TARGET-LANGUAGES (audit/contracts/target_languages.md): packs, localized prompts, validators, |
| [test_typography.py](files/tests/core/test_typography.py.md) | python | 56 lines | CLEAN-TEXT-1: mechanical clean-up of a translated unit. |
| [test_work_journal.py](files/tests/core/test_work_journal.py.md) | python | 133 lines |  |

## tests/export/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/tests/export/__init__.py.md) | python | 0 lines |  |
| [test_export_epub.py](files/tests/export/test_export_epub.py.md) | python | 603 lines |  |
| [test_export_pdf.py](files/tests/export/test_export_pdf.py.md) | python | 226 lines |  |
| [test_library_html.py](files/tests/export/test_library_html.py.md) | python | 305 lines | LIBRARY-HTML-INSTALLER B1: HTML export, html render_download, the |
| [test_pdf_font_selection.py](files/tests/export/test_pdf_font_selection.py.md) | python | 106 lines | Public export contract: selecting/rerendering fonts never translates text. |
| [test_pdf_typography.py](files/tests/export/test_pdf_typography.py.md) | python | 127 lines | PDF-TYPOGRAPHY: justified body text, two-sided quotation indents, paragraph |

## tests/learning/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/tests/learning/__init__.py.md) | python | 0 lines |  |
| [fixtures.py](files/tests/learning/fixtures.py.md) | python | 12 lines | Shared synthetic records for the learning tests. |
| [test_learning_arabic.py](files/tests/learning/test_learning_arabic.py.md) | python | 25 lines |  |
| [test_learning_archive.py](files/tests/learning/test_learning_archive.py.md) | python | 206 lines | Personal learning artifacts retain evidence without granting completion. |
| [test_learning_assets.py](files/tests/learning/test_learning_assets.py.md) | python | 91 lines | Retained archives are immutable, hash-pinned and never silently discarded. |
| [test_learning_catalog_v2.py](files/tests/learning/test_learning_catalog_v2.py.md) | python | 56 lines | Frequency coverage, compatibility and honest eligibility of the teaching catalog. |
| [test_learning_contracts.py](files/tests/learning/test_learning_contracts.py.md) | python | 46 lines |  |
| [test_learning_controls.py](files/tests/learning/test_learning_controls.py.md) | python | 159 lines | Explicit budget/context/output changes preserve data and previous accounting. |
| [test_learning_cumulative.py](files/tests/learning/test_learning_cumulative.py.md) | python | 195 lines | Cumulative learning invariants, exercised offline with accepted edit fixtures. |
| [test_learning_dictionary.py](files/tests/learning/test_learning_dictionary.py.md) | python | 175 lines |  |
| [test_learning_epub_preserve.py](files/tests/learning/test_learning_epub_preserve.py.md) | python | 335 lines | Asset/DOM fidelity and exact span checks for retained EPUB learning export. |
| [test_learning_export.py](files/tests/learning/test_learning_export.py.md) | python | 291 lines | Offline learning export fidelity/coverage checks without model or network. |
| [test_learning_export_service.py](files/tests/learning/test_learning_export_service.py.md) | python | 120 lines | Export is a read-only learning operation using the pinned prepared edition. |
| [test_learning_frontmatter.py](files/tests/learning/test_learning_frontmatter.py.md) | python | 168 lines | Prefix exclusion is durable and free, while retaining complete book coverage. |
| [test_learning_generation.py](files/tests/learning/test_learning_generation.py.md) | python | 306 lines | Offline fixtures for learning_generation; no network, fakes only. |
| [test_learning_http.py](files/tests/learning/test_learning_http.py.md) | python | 166 lines |  |
| [test_learning_import.py](files/tests/learning/test_learning_import.py.md) | python | 204 lines | Tests for learning_import.py (LEARN-1 builder B): Hebrew EPUB and |
| [test_learning_integration.py](files/tests/learning/test_learning_integration.py.md) | python | 355 lines |  |
| [test_learning_lesson.py](files/tests/learning/test_learning_lesson.py.md) | python | 225 lines |  |
| [test_learning_multilingual.py](files/tests/learning/test_learning_multilingual.py.md) | python | 200 lines | Five-language lifecycle fixtures; one controlled fake call per chunk. |
| [test_learning_open_vocabulary.py](files/tests/learning/test_learning_open_vocabulary.py.md) | python | 130 lines | Proposal admission, grounding, legacy prompts and immutable definitions. |
| [test_learning_parallel.py](files/tests/learning/test_learning_parallel.py.md) | python | 338 lines | Parallel learning through real local service/store, with offline fake adapters. |
| [test_learning_planner.py](files/tests/learning/test_learning_planner.py.md) | python | 150 lines |  |
| [test_learning_render.py](files/tests/learning/test_learning_render.py.md) | python | 93 lines | Offline fixtures for learning_render; pure string transforms, no model calls. |
| [test_learning_salvage.py](files/tests/learning/test_learning_salvage.py.md) | python | 275 lines | LEARN-SALVAGE: miscounted spans, partial acceptance, the book notebook and |
| [test_learning_state.py](files/tests/learning/test_learning_state.py.md) | python | 149 lines |  |
| [test_learning_store.py](files/tests/learning/test_learning_store.py.md) | python | 214 lines |  |
| [test_learning_ui.py](files/tests/learning/test_learning_ui.py.md) | python | 200 lines | LEARN builder D: offline static contract checks for the learning UI. |

## tests/models/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/tests/models/__init__.py.md) | python | 0 lines |  |
| [test_chatgpt_plan.py](files/tests/models/test_chatgpt_plan.py.md) | python | 451 lines |  |
| [test_key_store.py](files/tests/models/test_key_store.py.md) | python | 185 lines | Opt-in persistent API keys ("remember on this computer"). |
| [test_model_adapter.py](files/tests/models/test_model_adapter.py.md) | python | 85 lines |  |
| [test_model_config.py](files/tests/models/test_model_config.py.md) | python | 261 lines |  |
| [test_reasoning_choice.py](files/tests/models/test_reasoning_choice.py.md) | python | 132 lines | REASONING-CHOICE: a per-role reasoning effort chosen in the UI reaches the |
| [test_timing.py](files/tests/models/test_timing.py.md) | python | 69 lines | Time estimate beside the cost estimate: pure planning, no provider calls. |

## tests/public_site/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/tests/public_site/__init__.py.md) | python | 0 lines |  |
| [test_site_static.py](files/tests/public_site/test_site_static.py.md) | python | 137 lines | Static checks for the public site (C5). |

## tests/review/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/tests/review/__init__.py.md) | python | 0 lines |  |
| [test_cross_chapter_qa.py](files/tests/review/test_cross_chapter_qa.py.md) | python | 195 lines |  |
| [test_cross_review_action.py](files/tests/review/test_cross_review_action.py.md) | python | 140 lines | Cross-chapter review action for an existing book: backend, HTTP, UI and help text. |
| [test_output_checks.py](files/tests/review/test_output_checks.py.md) | python | 52 lines | False and missed findings of the deterministic output checks. |
| [test_review_qa.py](files/tests/review/test_review_qa.py.md) | python | 427 lines |  |
| [test_review_salvage.py](files/tests/review/test_review_salvage.py.md) | python | 129 lines | REVIEW-EFFECT salvage: saved review answers an older parser rejected are re-read |
| [test_review_suggestions.py](files/tests/review/test_review_suggestions.py.md) | python | 194 lines | REVIEW-SUGGESTIONS: review suggestions (any unit-review issue, chapter-QA Hebrew quality) are |
| [test_semantic_review.py](files/tests/review/test_semantic_review.py.md) | python | 49 lines |  |

## tests/sources/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/tests/sources/__init__.py.md) | python | 0 lines |  |
| [test_bundled_tesseract.py](files/tests/sources/test_bundled_tesseract.py.md) | python | 94 lines | The bundled Tesseract engine: pinned files, licenses, lookup order and a real run. |
| [test_epub_extract.py](files/tests/sources/test_epub_extract.py.md) | python | 295 lines | Tests for the "digital-text" EPUB source-evidence schema extension |
| [test_long_docs_input.py](files/tests/sources/test_long_docs_input.py.md) | python | 270 lines | LONG-DOCS layers 1, 2, 4 (plumbing) and 5: EPUB diagnosis/fallbacks, |
| [test_ocr.py](files/tests/sources/test_ocr.py.md) | python | 263 lines |  |
| [test_pdf_extract.py](files/tests/sources/test_pdf_extract.py.md) | python | 366 lines |  |
| [test_scanned_ocr.py](files/tests/sources/test_scanned_ocr.py.md) | python | 264 lines | SCANNED-OCR (audit/contracts/scanned_ocr_vision.md): scanned PDFs in the simple |

## tests/translate/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/tests/translate/__init__.py.md) | python | 0 lines |  |
| [test_article_notes.py](files/tests/translate/test_article_notes.py.md) | python | 340 lines | ARTICLE-NOTES: footnotes, note marks, page furniture, reference lists and mathematics in |
| [test_book_notebook.py](files/tests/translate/test_book_notebook.py.md) | python | 459 lines |  |
| [test_chapter_pipeline.py](files/tests/translate/test_chapter_pipeline.py.md) | python | 324 lines |  |
| [test_context_strategy.py](files/tests/translate/test_context_strategy.py.md) | python | 517 lines | Session D: semantic-unit, chapter-aware translation context strategy. |
| [test_document_draft.py](files/tests/translate/test_document_draft.py.md) | python | 526 lines |  |
| [test_job_blocks.py](files/tests/translate/test_job_blocks.py.md) | python | 436 lines | BLOCK-DECISIONS: user-decided budget/stop blocks (audit/contracts/user_decided_blocks.md). |
| [test_lit_budget_prompts.py](files/tests/translate/test_lit_budget_prompts.py.md) | python | 187 lines | LIT-NOTEBOOK component D: mandatory budget, sharper literary prompts, literary risk triggers. |
| [test_lit_notebook_integration.py](files/tests/translate/test_lit_notebook_integration.py.md) | python | 423 lines | LIT-NOTEBOOK integration: rolling book notebook wired into the chapter engine, |
| [test_long_docs_integration.py](files/tests/translate/test_long_docs_integration.py.md) | python | 153 lines | LONG-DOCS integration: structural chapters + size fitting + unit policy wired |
| [test_long_docs_planner.py](files/tests/translate/test_long_docs_planner.py.md) | python | 410 lines | LONG-DOCS layers 3, 4 and 6: planner speed/equivalence, chapter size safety, unit policy. |
| [test_meaning_review.py](files/tests/translate/test_meaning_review.py.md) | python | 186 lines | MEANING-REVIEW: a stronger model's first review, corrections by anchor without a model, and names |
| [test_name_table.py](files/tests/translate/test_name_table.py.md) | python | 405 lines |  |
| [test_names_crossqa_integration.py](files/tests/translate/test_names_crossqa_integration.py.md) | python | 491 lines | NAMES-CROSSQA integration: name table before chapter 1, NAMES in every prompt, cross-chapter |
| [test_overlapping_chapters.py](files/tests/translate/test_overlapping_chapters.py.md) | python | 261 lines | OVERLAP-1: several chapters in work together (offline, fake adapter). |
| [test_parallel_calls.py](files/tests/translate/test_parallel_calls.py.md) | python | 213 lines | SPEED-1: calls that do not depend on each other run together (offline, fake adapter). |
| [test_pipeline_recovery_contract.py](files/tests/translate/test_pipeline_recovery_contract.py.md) | python | 442 lines | Offline crash, budget and pause acceptance tests for the real chapter engine. |
| [test_planner_fillers.py](files/tests/translate/test_planner_fillers.py.md) | python | 36 lines |  |
| [test_prompt_fixes.py](files/tests/translate/test_prompt_fixes.py.md) | python | 119 lines | PROMPT-FIXES (audit/contracts/prompt_fixes.md): contradictions removed from the runtime prompts. |
| [test_rejection_retry.py](files/tests/translate/test_rejection_retry.py.md) | python | 159 lines | Automatic resend only after an explicit unprocessed provider rejection (HTTP 429/5xx |
| [test_scholarly_math.py](files/tests/translate/test_scholarly_math.py.md) | python | 253 lines | SCHOLARLY-MATH (audit/contracts/scholarly_profile_and_math.md): profile-aware |
| [test_term_correction.py](files/tests/translate/test_term_correction.py.md) | python | 144 lines | TRANSLATION-LOGIC D: correcting a name or a term inside a book (pure part, offline). |
| [test_terminology.py](files/tests/translate/test_terminology.py.md) | python | 303 lines |  |
| [test_translation.py](files/tests/translate/test_translation.py.md) | python | 677 lines |  |
| [test_user_terms.py](files/tests/translate/test_user_terms.py.md) | python | 187 lines | USER-TERMS: the personal glossary, binding user terms in the notebook and the name table, |

## tests/ui/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/tests/ui/__init__.py.md) | python | 0 lines |  |
| [test_account_sync.py](files/tests/ui/test_account_sync.py.md) | python | 82 lines | One OpenAI account state across the app, project reasoning defaults, and the blinking key light |
| [test_account_ui.py](files/tests/ui/test_account_ui.py.md) | python | 412 lines | CLOUD-LIBRARY C3: account routes, background Drive sync and the account UI. |
| [test_automation_1.py](files/tests/ui/test_automation_1.py.md) | python | 269 lines | Focused tests for the AUTOMATION-1 model-catalogue/token-counting slice. |
| [test_automation_1_contract.py](files/tests/ui/test_automation_1_contract.py.md) | python | 102 lines |  |
| [test_automation_2_contract.py](files/tests/ui/test_automation_2_contract.py.md) | python | 73 lines |  |
| [test_automation_3.py](files/tests/ui/test_automation_3.py.md) | python | 313 lines | Focused HTTP/injected-client tests for the AUTOMATION-3/4 UI slice: |
| [test_help_en.py](files/tests/ui/test_help_en.py.md) | python | 65 lines | Text-level checks for the bilingual help page. |
| [test_installer_scripts.py](files/tests/ui/test_installer_scripts.py.md) | python | 178 lines | Static, offline checks of the Windows installer/launcher scripts. |
| [test_job_blocks_http.py](files/tests/ui/test_job_blocks_http.py.md) | python | 139 lines | BLOCK-DECISIONS over HTTP: in-progress listing, partial download and decide. |
| [test_job_polling.py](files/tests/ui/test_job_polling.py.md) | python | 134 lines | Node checks: polling through an automatic retry, and saving an empty key on the learning page. |
| [test_keys_guide.py](files/tests/ui/test_keys_guide.py.md) | python | 70 lines | Static checks for the C4 bring-your-own-key guide. |
| [test_keys_in_dialog.py](files/tests/ui/test_keys_in_dialog.py.md) | python | 56 lines | API keys are entered, remembered and deleted only in the key window (the key icon in the header); |
| [test_library_ui.py](files/tests/ui/test_library_ui.py.md) | python | 138 lines | Static checks for the translation library UI (LIBRARY-HTML-INSTALLER B2). |
| [test_openai_account_ui.py](files/tests/ui/test_openai_account_ui.py.md) | python | 405 lines | OPENAI-ACCOUNT builder B: server routes, credential acceptance and adapter wrapping. |
| [test_profile_everywhere.py](files/tests/ui/test_profile_everywhere.py.md) | python | 111 lines | PROFILE-EVERYWHERE: a drawn profile button and a sign-in window on every page. |
| [test_server_text_en.py](files/tests/ui/test_server_text_en.py.md) | python | 223 lines | Client-side English for server-produced Hebrew text (SERVER_EN / serverText in ui.js). |
| [test_single_instance.py](files/tests/ui/test_single_instance.py.md) | python | 43 lines |  |
| [test_ui_automation_contract.py](files/tests/ui/test_ui_automation_contract.py.md) | python | 216 lines | Real HTTP-to-worker acceptance with injected providers; no external calls. |
| [test_ui_fit.py](files/tests/ui/test_ui_fit.py.md) | python | 57 lines | Static checks for the one-screen layout (UI-POLISH / UI-FIT). Text-level only. |
| [test_ui_language.py](files/tests/ui/test_ui_language.py.md) | python | 215 lines | Static and node checks for UI-EN: English interface switch for the main UI. |
| [test_ui_redesign.py](files/tests/ui/test_ui_redesign.py.md) | python | 196 lines | UI-LIBRARY-REDESIGN: theme layer, bundled typeface, logo and the library cat (contract |
| [test_ui_status.py](files/tests/ui/test_ui_status.py.md) | python | 102 lines | Static and node checks for UI-STATUS: short result card and clear processing rows. |
| [test_update_ui.py](files/tests/ui/test_update_ui.py.md) | python | 133 lines | CLOUD-LIBRARY C6 integration in the web UI: update status route, the |
| [test_web_ui.py](files/tests/ui/test_web_ui.py.md) | python | 168 lines |  |

## tests/update/

| File | Kind | Size | Purpose |
|---|---|---|---|
| [__init__.py](files/tests/update/__init__.py.md) | python | 61 lines | Offline helpers for the C6 update tests (no network, no real keys). |
| [test_app_paths.py](files/tests/update/test_app_paths.py.md) | python | 158 lines |  |
| [test_launcher_run.py](files/tests/update/test_launcher_run.py.md) | python | 138 lines | Runs the real run-ui.ps1 on a throwaway install root with a stand-in app and pip (no network). |
| [test_launcher_scripts.py](files/tests/update/test_launcher_scripts.py.md) | python | 111 lines | Static checks of the C6 steps in run-ui.ps1 / install.ps1 / Install.bat. |
| [test_manifest.py](files/tests/update/test_manifest.py.md) | python | 104 lines |  |
| [test_release_scripts.py](files/tests/update/test_release_scripts.py.md) | python | 319 lines |  |
| [test_updater.py](files/tests/update/test_updater.py.md) | python | 367 lines |  |
