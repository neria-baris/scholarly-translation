# Current state - LA HORDE REVIEWED IN FULL BY SOL THROUGH CODEX, not yet released (Claude Code conductor, 2027-01-01)
Contract audit/contracts/meaning_review.md, last section. GPT-6.2 Sol read La Horde du Contrevent on the ChatGPT Plus plan (no API cost); its 4,001 remarks were judged against the French and 2,750 merged, with 28 more by the judges. Reviewed_v4 was updated in place and the saved job is at revision 250; v3 is unchanged. Seven misplaced empty lines were removed. All of it is under outputs/, ignored by Git. No program code was changed.
Known: 149 changed paragraphs of La Horde could not be matched in the saved job, so only the EPUB has them. Gagner la guerre has had only the sample of Sol; the passages named in the section below are still unread.
Uncommitted: only the untracked comic PDF (do not commit).
User decisions: release 1.0.3 only on the user's word; whether Gagner gets the same pass through Codex; which of the eight proposals to build.
Next action: none pending; on the user's yes, the same pass for Gagner la guerre (outputs/final-reading/sol_codex.py is written for La Horde and needs its book paths changed; never send the chapter VI passages).

---
# Current state - TWO NOVELS READ IN FULL AND CORRECTED, not yet released (Claude Code conductor, 2026-12-31)
Contract audit/contracts/meaning_review.md, last section; lessons and proposals for the code: audit/contracts/final_reading_lessons_he.md. Gagner la guerre (complete copy, in place) and La Horde du Contrevent (new file Reviewed_v4; v3 is unchanged) were read against the French by Claude, corrected, and their inline formatting restored. All of it is under outputs/, ignored by Git. No program code was changed.
Paid: 0.9731 USD (GPT-6.2 Sol, a sample of 3.6% and 5.3% of the books, asked for by the user; own ceiling 1.50).
Known: in Gagner the sexual passages with a fifteen-year-old character in chapter VI were not read or corrected; 35 changed paragraphs of Gagner and 135 of La Horde could not be matched in the saved jobs, so only the EPUB files have them. The sample suggests that many small faults and some hundreds of errors of meaning are left in each book.
Uncommitted: only the untracked comic PDF (do not commit).
User decisions: release 1.0.3 only on the user's word; which of the eight proposals to build; a full Sol review of both books (about 22 USD) or none.
Next action: on the user's yes, proposals 1, 3, 4 and 5 of the lessons document (no running cost), measured on these two books.

---
# Current state - ORDINARY-WORD NAMES done, a passage of Gagner corrected, not yet released (Claude Code conductor, 2026-12-31)
Contract audit/contracts/meaning_review.md, point 10 and its last section. A name that is also an ordinary word is pointed in the name table and never replaced as text; a remark that quotes part of a bound name is held too. Chapter XII of Gagner la guerre was reviewed by GPT-6.2 Sol, read and merged into the existing translation (ignored by Git; backups in outputs/french-fantasy-queue/backup-before-*).
Chapters XIII and XIV were reviewed and merged the same way (last sections of the contract).
Paid: 0.2389 USD of the approved 0.50, 0.8642 USD of the approved 1.10, 0.8110 USD for chapter XIII (the user asked for it without a ceiling), 1.0608 USD for units 195-214 of chapter XIV (about 1 USD stated), and 0.3179 USD for units 215-219 (about 0.30 stated).
Not tested with a real model: the new sentence on pointing names, a whole book with the check. Known: about one automatic correction in eleven was poor; words that a model drops in a correction are put back when every remark is located (point 11); the saved job of Gagner still lacks 11 paragraphs that only its complete EPUB has.
Uncommitted: only the untracked comic PDF (do not commit).
User decisions: release 1.0.3 only on the user's word; whether to check chapter XV of Gagner (about 0.32 USD) and one chapter of La Horde du Contrevent (about 0.27 USD).
Next action: on the user's yes, chapter XV of Gagner (group 37) and the Alticcio chapter of La Horde (units 103-106). Test runs put their temp folder on X:\tmp\scholarly-translation (C: is nearly full).

---
# Current state - MEANING-REVIEW and new models done, not yet released (Claude Code conductor, 2026-12-31)
Contract audit/contracts/meaning_review.md. An optional check, off by default: GPT-6.2 Sol reviews each unit against the source, unambiguous corrections are put in place without a model, and a wrong title or term is corrected once in the whole book; names of people, places and organizations are never changed, only suggested in the notes of the book. New books translate epithets by meaning. The catalogue has the new Anthropic models, GPT-6.2 Sol and GPT-6.1 Terra.
Paid: 0.6512 USD (6.2 Sol, audit/contracts/reviewer_comparison.md, third trial): 8 of 11 known errors against 7, 224 remarks against 78.
Not tested with a real model: a whole book with the check, the new prompt sentences on exact spans. Known, older: on a phone the estimate table widens the page.
Uncommitted: only the untracked comic PDF (do not commit).
Paid too: 0.2629 USD (GPT-6.1 Terra) and 0.9720 USD (Claude Sonnet 5.6) for the fourth trial: 6.2 Sol finds the most, Terra finds as much as 6.1 Sol for 40% of its price, Sonnet is the dearest.
User decisions: release 1.0.3 only on the user's word; whether to offer Terra as a cheaper choice for the meaning review.
Next action: on the user's yes, translate one chapter of a book with the meaning review on, with a stated ceiling, and read the result.

---
# Current state - PARAGRAPH-FORM and SHORT-NAMES done, not yet released (Claude Code conductor, 2026-12-31)
Contract audit/contracts/paragraph_form.md. The first request of a new EPUB is a form with a required field for every paragraph (strict schema at OpenAI); an omission that only the recheck reports is corrected once more. A review remark that lengthens a short name is not sent. Names in the second Jade City translation corrected. Both library translations of Jade City are complete.
Paid: 0.1298 USD (Luna) for the form comparison; 0.6599 USD (Luna, Sol) for the reviewer comparison, audit/contracts/reviewer_comparison.md: Sol found 7 of 11 known errors, Luna 2; 0.2793 USD for the chapter window (30% cheaper, 30% fewer errors found) and the correction by Luna (78 of 78 remarks applied).
Uncommitted: only the untracked comic PDF (do not commit).
User decisions: release 1.0.3 only on the user's word.
Next action: the user decides whether to build an optional meaning review by Sol (one unit a request, Luna corrects and rechecks; remarks on bound names go to the name table and the whole book). The next new EPUB translated by the user is the first whole book by the form: check its end note and its units with fewer paragraphs.

---
# Current state - GW-NOTES done, not yet released (Claude Code conductor, 2026-12-31)
Contract audit/contracts/manga_and_french_article.md, fourth part. The notes of the Gagner la guerre run are checked and the faults of the program fixed: paragraph-by-paragraph second request, automatic resend of a refused answer, Hebrew table of contents, clearer errors, and at the end of a run a note of the segments where text may be missing. The new book and Jade City have complete copies (ignored by Git).
Paid (Luna): 0.0027 USD (Jade City, together 0.0201 of 0.20) and 0.0367 USD of the approved 0.10 (Gagner la guerre 0.0260, second Jade City translation 0.0107).
Uncommitted: only the untracked comic PDF (do not commit).
User decisions: release 1.0.3 only on the user's word.
Next action: none pending; on the user's word, publish 1.0.3 by the recipe of 1.0.2 (run_history).

---
# Current state - SECOND-REQUEST done, missing passages of two books completed, not yet released (Claude Code conductor, 2026-12-31)
Contract audit/contracts/manga_and_french_article.md, third part. A long unit whose translation is much too short or too long is asked for once more. The French novel and Jade City have complete new copies (ignored by Git); the saved jobs were not changed. The export was compared before and after on all saved books.
Paid (Luna): 0.0174 USD of the approved 0.20.
Uncommitted: only the untracked comic PDF (do not commit).
User decisions: release 1.0.3 only on the user's word.
Next action: none pending; on the user's word, publish 1.0.3 by the recipe of 1.0.2 (run_history).

---
# Current state - SPEAKER-SIGNS and HELP done, not yet released (Claude Code conductor, 2026-12-31)
Contract audit/contracts/manga_and_french_article.md, third part. EPUB keeps the line breaks of the source and the signs that open a paragraph; two corrected copies of the French novel were made (ignored by Git); the update window has the user's wording; the help follows it in both languages.
No paid call was made. Known: units 159 and 340 of the novel lack part of their text; a unit much too short or too long is flagged but not asked for again.
Uncommitted: only the untracked comic PDF (do not commit).
User decisions: translate the two short units again (paid, a few cents) and have the program ask again by itself for such units; release 1.0.3 only on the user's word.
Next action: on the user's yes, translate units 159 and 340 again and make the copies anew.

---
# Current state - SCANNED-DROP-CAPS, DIALOGUE-MARKS and READING-DIRECTION done, not yet released (Claude Code conductor, 2026-12-31)
Contract audit/contracts/manga_and_french_article.md, second part. Enlarged first letters are read on scanned pages; French quotation marks become Hebrew over several paragraphs and inside one another; the manga window has a tick box for right-to-left reading; the correction prompt was tried with Luna and made sharper.
Paid (Luna): about 0.017 USD. Not tried with a real model: Japanese comics. Not checked: installer and updater of 1.0.3.
Uncommitted: only the untracked comic PDF (do not commit).
User decisions: release 1.0.3 (recommended: 1.0.2 stops on a dropped footnote mark); a small Luna run on Japanese pages; replace or forget the refused key saved in the app; whether to merge `thorough` into `checked`; 23 old upload folders.
Next action: on the user's word, publish 1.0.3 by the recipe of 1.0.2 (run_history).

---
# Current state - MANGA and FRENCH-ARTICLE done, not yet released (Claude Code conductor, 2026-12-31)
Contract audit/contracts/manga_and_french_article.md. French article: drop cap joined to its word, note 1 and its mark recognised, Hebrew quotation marks, a correction prompt that asks for agreement. Manga: a real free Japanese volume, eight pages marked by hand, three run through the whole program with hand-written Hebrew; seven defects of erasing fixed.
No paid call was made. Not tried with a real model: Japanese comics, the new correction prompt.
Uncommitted: only the untracked comic PDF (do not commit).
User decisions: a small Luna run on Japanese pages; release 1.0.3 (recommended: 1.0.2 stops on a dropped footnote mark); replace or forget the refused key saved in the app; whether to merge `thorough` into `checked`; 23 old upload folders.
Next action: on the user's yes, translate pages 7, 9, 11, 12 and 13 of outputs/comics/source-ja/bj01.pdf with Luna within the ceiling and compare with the source; then 1.0.3 on their word.

---
# Current state - PLANNED-BUDGET done, the four paid runs done, not yet released (Claude Code conductor, 2026-12-31)
Contract audit/contracts/planned_budget.md. The budget a job must have is 1.5 x its expected cost + its dearest single call, instead of every call at its worst (novel 22.69 -> 4.51 USD, real 1.45). The reservation before each call is unchanged, so a budget is still never passed.
Paid runs (Luna, 0.0666 USD of the approved 0.50): French article, Japanese page, scan with a blank page, three learning chapters; all finished, compared with the source, good. Results: outputs/paid-trial-1 (ignored by Git). They showed that reviewer remarks citing a word broken at the end of a PDF line were dropped (32 of 179 in saved PDF jobs, now 2): fixed.
Not tried with a real model: a run after this change; no real Japanese comic; installer and updater of 1.0.3.
Uncommitted: only the untracked comic PDF (do not commit).
User decisions: release 1.0.3 (recommended: 1.0.2 stops on a dropped footnote mark); replace or forget the refused key saved in the app; whether to merge `thorough` into `checked`; 23 old upload folders.
Next action: ask the user about 1.0.3; on a yes, publish by the recipe of 1.0.2 (run_history).

---
# Current state - EDGE-CASES done, Sol reading tried on five comic pages, not yet released (Claude Code conductor, 2026-12-31)
Contract audit/contracts/edge_cases.md. Real files went through every route of the program with the real server and a fake model that also fails in every known way (no cost). Ten defects fixed, one test each; the worst: a footnote mark the model dropped stopped every document with a review ("check your connection"), since 2026-10-06 and in 1.0.2.
Sol reading of Torrezno pages 3,37-40: 0.2305 USD (Luna 0.025). Clearly better on dense and hand-lettered balloons. Source, Luna, Sol side by side: outputs/comics/trial-window/compare-sol (ignored by Git).
Not tried with a real model: everything but those comic pages; no real Japanese comic.
Uncommitted: only the untracked comic PDF (do not commit).
User decisions: a list of small paid runs with a ceiling; release 1.0.3; replace or forget the refused key saved in the app; whether to merge `thorough` into `checked`; 23 old upload folders.
Next action: on the user's yes to the paid runs, make them within the ceiling; then ask about 1.0.3 (recipe of 1.0.2 in run_history).

---
# Current state - COMICS-BALLOONS done, the five pages translated again and better, not yet released (Claude Code conductor, 2026-12-31)
Contract audit/contracts/comics_screen.md, section COMICS-BALLOONS. The texts are measured from the drawn balloons (detect.Balloons), not from the model's boxes alone.
Second paid run of Torrezno pages 3,37-40 (Luna, 0.0249 USD, about two and a half minutes). Source, first result and new result side by side: outputs/comics/trial-window/compare-2 (ignored by Git).
Left: a few letters (page 37 "iE", 38 "ES", 39 between two balloons, 40 "?", 3 ends of three credit lines); misreadings by Luna (page 39: "iconoclastas" read as "nobunaguistas", one sentence turned round). Real Japanese pages not tried. A longer reading by Sol was not tried.
Uncommitted: only the untracked comic PDF (do not commit).
User decisions: release 1.0.3; whether to try the reading by Sol on the same pages; replace or forget the refused key saved in the app; whether to merge `thorough` into `checked`; 23 old upload folders.
Next action: ask the user about 1.0.3; on a yes, publish by the recipe used for 1.0.2 (run_history).

---
# Current state - live trial of the comics window done; defects found, nothing changed (Claude Code conductor, 2026-12-31)
The key in the OPENAI_API_KEY environment variable works; the key saved in the app is refused (401), and the app prefers the saved one. Torrezno pages 3,37-40 were translated with Luna for 0.0283 USD. Side-by-side pages: outputs/comics/trial-window/compare (ignored by Git).
Defects, by weight: source letters left inside balloons; text lost when one balloon is read as two or two as one; missing glyphs; some misread words; speakers carried over from the previous scene. Details: audit/gate_history.md, "COMICS-SCREEN live trial".
User decisions: fix these before 1.0.3 or release as is; replace or forget the key saved in the app; whether to merge `thorough` into `checked`; 23 old upload folders.
Next action: if the user agrees, fix the balloon erasing and the lost text first, using the saved pages without new calls.

---
# Current state - QUEUE and REFUSED-KEY done, not yet released (Claude Code conductor, 2026-12-30)
Contract audit/contracts/queue_and_refused_key.md. Documents and comics started while another one runs wait in line; several files can be chosen together. A refused key or an empty account stops the job at once.
The approved paid try (Torrezno pages 3,37-40, Luna, ceiling 0.50 USD) did not translate anything: OpenAI refuses the saved key (401). Its folder is outputs/comics/trial-window (ignored by Git).
Review levels: `thorough` is practically `checked` (at most 0.4% of a book's words are treated differently); nothing changed, the user decides.
Uncommitted: only the untracked comic PDF (do not commit).
User decisions: a working OpenAI key; whether to merge `thorough` into `checked`; release 1.0.3; 23 old upload folders.
Next action: when the user has saved a working key, run the same five pages through the window, compare them with the source, then ask about 1.0.3.

---
# Current state - COMICS-LOGIC, COMICS-SCREEN and WHATS-NEW done, not yet released (Claude Code conductor, 2026-12-30)
Contract audit/contracts/comics_screen.md. The comics engine: a screentone page no longer hangs local detection, small balloons inside a caption keep their words, a shortened line keeps at least 60% of its text, wordless or unreadable lettering stays as drawn, failed sound-effect edits are not left in mirror writing, Japanese lettering is explained and not quoted in footnotes.
`run_comic(incremental=True)` saves every finished page with the notebook as it stood, repeats only failed pages, stops between pages, and reads the next page while the current one is translated.
The window: /comics, comics/service.py (one comic at a time, data in comics_library/), Hebrew only. What's new: ui/whats_new.json, a line on the start screen and a window; build_release.py refuses a version that is not its first entry.
Also waiting on main since 1.0.2: OVERLAP-1, CLI-CHAIN-REMOVED, faster learning saves.
Not verified: a live model through the new window (no paid calls), real Japanese manga, and the time saved by reading a page ahead. Known limit: a recognised box that covers one line of a balloon leaves the others (page 37 of the test book); the placement check, on when the chosen model reads, is there for it.
Uncommitted: only the untracked comic PDF (do not commit).
User decisions: a small paid trial of the window; release 1.0.3; 23 old upload folders; abandoning a prepared learning book.
Next action: on the user's yes, translate a few real pages through the window with a named budget, then publish 1.0.3 by the recipe used for 1.0.2 (run_history).

---
# Current state - OVERLAP-1 and CLI-CHAIN-REMOVED done, not yet released (Claude Code conductor, 2026-12-30)
OVERLAP-1 (audit/contracts/overlapping_chapters.md): a visible checkbox on the start screen, off by default and only with a configured model, translates up to four chapters together; a chapter starts on the finished draft of the one before it. The real pipeline with a slow fake provider and a ten-chapter book took 34% of the calls' sum (93% without the choice: that book has one long passage per chapter).
CLI-CHAIN-REMOVED: `python -m scholarly_translation` and the modules only it used (human approval records, translation memory, correction critic, pilot evaluation, provider probe, demo) are deleted with their tests and manual sections; commit before the removal: fecbe7a. The comics command `python -m scholarly_translation.comics.pipeline` stays.
Comics (manga): the engine ships inside the application package, so an application update brings its fixes too, but no screen offers it.
Learning reader: saving the place no longer renders the chapter and service.json is written faster; the file still grows with every book.
All of the above is on main only; installed copies (1.0.2) get it with a new release, which the user decides on.
Not verified on a live model (no paid calls): prompt wording, the outlines' usefulness, real speed, and the provider's rate limits with eight calls at once.
Uncommitted: only the untracked comic PDF (do not commit).
User decisions: release 1.0.3; a comics screen in the application; 23 old upload folders; abandoning a prepared learning book.
Next action: if the user agrees, publish 1.0.3 by the recipe used for 1.0.2 (run_history).

---
# Current state - REVIEW-FIXES-3 done, release 1.0.2 published (Claude Code conductor, 2026-12-30)
The rest of the code review is fixed and the superfluous code removed (contract audit/contracts/review_fixes_3.md, evidence in run_history and gate_history). The user asked for a new version when this is finished; 1.0.2 carries everything since 1.0.1.
Learning reader: saving the place no longer renders the chapter and service.json is written faster (after 1.0.2, on main only); the file still grows with every book. Without a control store the semantic-review command counts its default budget at Luna rates.
User decisions: several chapters at once (20-26% of the former time with four, some risk to continuity); removing the documented command-line approval chain; 23 old upload folders; abandoning a prepared learning book.
Not verified on a live model (no paid calls): prompt wording and real speed.
Uncommitted: only the untracked comic PDF (do not commit).
Release: https://github.com/neria-baris/scholarly-translation-app/releases/tag/v1.0.2 (from 0cca768; install and the 1.0.1 -> 1.0.2 update from GitHub verified, see gate_history). run-ui.ps1 fixes (launcher 2) reach users only through a new Setup.
Next action: the user approved an option for overlapping chapters but wants the method explained first; on their yes write its contract (next chapter starts after the draft of the one before it, at most four in work, notebook updates in order, chapter outlines from the source pass for chapters the notebook lacks). Also waiting: their yes to delete the command-line approval chain.

---
# Current state - TRANSLATION-LOGIC A-D, SPEED-1, CLEAN-TEXT-1 done (Claude Code conductor, 2026-12-30)
All eleven translation-logic items (contract audit/contracts/translation_logic.md), including correcting a name or term inside a book (translate/term_correction.py). SPEED-1 (audit/contracts/parallel_calls.md): the independent calls of a chapter run up to six at a time with unchanged prompts; replayed on saved call durations a book takes 56-78% of the former time, a single-chapter article 34-37%. CLEAN-TEXT-1 (audit/contracts/clean_text.md): one form for each mark in new books, typing defects corrected.
Not verified on a live model (no paid calls were made): the new prompt wording and the real speed; with ChatGPT-plan billing, six calls at once could reach the plan's limit sooner.
Installed copies get all this only from a new release (1.0.2), which the user decides on.
Waiting for the user's choice: translating several chapters at once, which is what reaching 20% of the former time needs (20-26% of it with four), because a chapter would not see the end of the previous one or its notebook update.
Still open: removing unused code, about 50 smaller findings, truststore in the updater, uploads that never became a job.
Uncommitted: only the untracked comic PDF (do not commit).
Next action: the user decides about several chapters at once; write a contract for it only on their yes.

---
# Current state - REVIEW-FIXES-1 and -2 done (Claude Code conductor, 2026-12-30)
All 19 findings of the code review are fixed with tests (contracts audit/contracts/review_fixes_1.md and review_fixes_2.md; evidence in run_history). A generated code index (docs/code_index) and its Git hooks (.githooks) were added. The user asked for main to be pushed after every tested version.
Open for discussion with the user, nothing changed yet (translation logic): short names forced to the full name; notebook written before review and never updated by corrections; corrected text kept whatever the recheck says; valid unit-review issues dropped because the unit is looked up again; no span format for omissions; "Chapter N" running headers and contents lines splitting PDFs; output room of the notebook and name-table calls; no Hebrew context across a cut; notebook updates erasing renderings; no in-book correction of a term; "checked" and "thorough" nearly equal, and short Japanese sentences skipped.
Also open: removing unused code (step 3 of the review), about 50 smaller findings, truststore in the updater, uploads that never became a job. Installed copies get the fixes only from a new release (1.0.2), which the user decides on.
Uncommitted: only the untracked comic PDF (do not commit).
Next action: the user picks which translation-logic items to change; write a contract for them first.

---
# Current state - RELEASE-DIST v1.0.1 published (Claude Code conductor, 2026-11-05)
https://github.com/neria-baris/scholarly-translation-app/releases/tag/v1.0.1 built from 39c75d3 (main 3fb5dfc + README update): OCR bundle, OpenAI account, key window, default roles, cat. Dist commit 88ebd62; GPL/LGPL sources attached. Trial install and a real 1.0.0 -> 1.0.1 self-update passed (see run_history RELEASE-DIST v1.0.1). main fast-forwarded to include 39c75d3 and pushed.
Found: the update check intermittently fails TLS verification on this PC (Python 3.10 OpenSSL, "unable to get issuer certificate"); truststore (already in the app venv) verifies fine. Updates still arrive on a later launch.
No active delegated work. Worktree .claude/worktrees/bundled-tesseract (feat/bundled-tesseract = main) and readme-cat can be removed after review.
Next action: on the user's request, make the updater use truststore when importable (fallback to the default context), test, and ship as 1.0.2; otherwise the user installs/updates from the release page.

---
# Current state — ACCOUNT-SYNC + KEYS-IN-DIALOG + DEFAULT-ROLES pushed (Claude Code conductor, session 68, 2026-11-05)
Update: at the user's request main was pushed (e66be3d..0667260, including the other sessions' cat-swat and OCR-bundle commits). 0667260 (untested at the user's request, syntax check only): the quality review and chapter reviewer now default to Luna with xhigh reasoning; the translator stays Luna (low).
User requests: signing in from the profile window must be enough for translation; Luna low / Sol medium by default; the key light blinks green when a key exists; API keys only in the key window, not in the translation flow; models preselected (user chose: Luna translates, Sol reviews; reasoning each model's default) and "Checked" marked recommended.
Branches feat/account-sync-defaults (54f76fd) and feat/keys-in-dialog (17be7ed, f74a351) merged with main 24870e0 and fast-forwarded into local main. Not pushed: main also carries other sessions' unpushed commits (cat swat, OCR bundle) whose checkpoints wait for the user's request before pushing.
Tests: full suite 1871 on the branch before the last main merge: only new failure test_preview_uses_real_chapters_quickly (65 s vs 60 s cap), which also fails on main c0298f6 without these changes (68 s) — a timing regression from another change, not from these. After the merge: tests/ui, models, budget, bundled-tesseract tests and headless-Chrome checks (cat, profile, keys window, default roles, account sync, key light) pass.
Next action: user reloads the app page and checks the defaults; investigate the slower long-document preview separately; run the UI tests that cover the reviewer defaults (0667260 was not tested).

---
# Current state - OCR-BUNDLE committed, 1.0.1 release on hold (Claude Code conductor, 2026-11-05)
Tesseract 5.4.0 is now bundled (scholarly_translation/assets/tesseract/, see run_history OCR-BUNDLE). Release 1.0.1 is on hold: the user is testing the OpenAI sign-in first and will say when to publish. At release time: build from main, trial-install, attach libiconv-1.17.tar.gz and jbigkit-2.1.tar.gz (GPL/LGPL sources; URLs and SHA-256 in assets/tesseract/sources.json) to the GitHub release, then refresh the distribution README (its OCR section now says nothing to install).
Next action: wait for the user's go-ahead after the OpenAI sign-in test, then release 1.0.1 as above.
Also on main (not pushed): CAT swat. A mouse pointer within paw's reach of the sitting cat (not over him) makes him face it and swat 2-3 times; JS rotates and stretches the near front leg every frame so the paw lands on the pointer (measured 0-1 px in headless Chrome, ahead/up/low/behind; out of reach = no swat). Cooldown 3.5-6 s; roam mode only, never while moving, napping, thinking or held. tests/ui/test_ui_redesign 17 OK.

---
# Current state — sitting cat drawing fixed (Claude Code conductor, 2026-11-05)
main = the CAT commit after f9cc218, not pushed. Sitting cat (8b19c91 + follow-up at the user's request): the belly is drawn up and back off the floor (no square corner, it no longer reads as fat), only the legs touch the floor; while grooming a cream chest shows behind the lifted paw and the other front leg steps under the chest; eyes are black (#1b1410). Checked by headless Chrome renders of sit/groom/happy; tests/ui/test_ui_redesign 17 OK.
Uncommitted: only the untracked source PDF (do not commit).
Next action: user restarts the app and watches the cat groom; on the user's request, push main to origin (gh credential).

---
# Current state — tab icon + orphaned batch-parse fix committed (Claude Code conductor, session scholarly-translation-cf, 2026-11-05)
main = b531ebb on top of bee8a1f, not pushed. fb58318: the cat logo (assets/app.ico) is served at /favicon.ico and is the tab icon on all five pages and the sign-in page; the old inline SVG icon was removed (its raw '#' colours were read as a URL fragment, so it never rendered). b531ebb: the previously staged, ownerless chapter_pipeline change (context_unit_ids: drop an extra batch item for a chapter-context unit) committed at the user's request; sessions b8, 9c and 68 each said it is not theirs.
Tests: tests/ui 242, only the pre-existing Python 3.9 write_text(newline=) error. tests/translate 430 (PYTHONPATH=tests): 1 failure, test_preview_uses_real_chapters_quickly (60 s timing limit); it also fails on HEAD without the change (63.3 s), so it is a machine-speed issue, not this change.
Uncommitted: only the untracked source PDF (do not commit).
Next action: on the user's request, push main to origin (gh credential, see below); then restart the app (session 68 runs it at http://127.0.0.1:54045/) and check the cat in the tab.

---
# Current state — PROFILE-EVERYWHERE + CAT fixes merged (Claude Code conductor, 2026-11-05)
User asked for a sign-in window and a drawn profile on every screen, and for the cat to stay visible, vary its thoughts and move after too many clicks. Contract audit/contracts/profile_everywhere.md. Branches feat/profile-everywhere (builder, 6547c61) and fix/cat-visible-lines (conductor, 67e9804) integrated on feat/profile-and-cat (wording fix 623989d) and fast-forwarded into main; pushed via the gh credential.
Tests: full suite 1862, only the 33 pre-existing Python 3.9 write_text(newline=) errors. Headless Chrome (sandbox): profile button + window on all five pages at 1280/390, Esc/focus; cat visible after scrolling (roam and nap), leaves after 12 fast clicks, 8 distinct thoughts.
Coordination: session scholarly-translation-cf holds a tab-icon patch (favicon route, <link rel=icon> on every page) to rebase onto this main.
Old OpenAI card in model settings stays; the old Google header button is hidden and driven from the window. Worktrees profile-ui, cat-fix, profile-cat-integrate (and openai-*) can be removed after review.
Uncommitted, not ours (unchanged): staged translate/chapter_pipeline.py + its test; untracked source PDF.
Next action: user restarts the app and checks the profile window and the cat; the OPENAI-ACCOUNT live sign-in test below is still pending.

---
# Current state - RELEASE-DIST v1.0.0 published (Claude Code conductor, 2026-11-05)
Public distribution repo https://github.com/neria-baris/scholarly-translation-app (runtime files + bilingual README), release v1.0.0 built from dd7f95a: ScholarlyTranslation-Setup.exe, Setup.zip, signed manifest.json(.sig). Local dist checkout C:\Users\pc2\projects\scholarly-translation-app (core.autocrlf false, '* -text'); assets in C:\Users\pc2\projects\scholarly-translation-app-release-1.0.0. Release signing private key: C:\Users\pc2\.scholarly-translation-signing\release-signing.key (outside the repo; the owner must back it up - without it no further update can be published). main = merge of release/dist-v1 with OPENAI-ACCOUNT; v1.0.0 deliberately excludes OPENAI-ACCOUNT (not verified live). Dev repo main pushed to origin/main as a fast-forward after the OPENAI-ACCOUNT push (see Git).
Next release: commit on main, then from a clean checkout `python scripts/release/build_release.py --version 1.0.1 --dist-checkout C:\Users\pc2\projects\scholarly-translation-app --notes-he-file .. --notes-en-file .. --execute`, sign with the key above, commit/tag/push the dist checkout (git push via `-c credential.helper= -c "credential.helper=!gh auth git-credential"`: the stored git credential is a different account), `gh release create`. Sophos may hold a freshly built Setup.exe; gh uploaded it fine this time.
Uncommitted, not ours (unchanged): staged translate/chapter_pipeline.py + its test; untracked source PDF.
Next action: the user downloads Setup.exe from the release page on a clean Windows account (or another PC) and installs it; separately the OPENAI-ACCOUNT checkpoint below still awaits the user's live sign-in test, after which it can ship as 1.0.1.

---
# Current state — OPENAI-ACCOUNT merged (Claude Code conductor, 2026-11-05)
Sign in with an OpenAI account (official Sign in with ChatGPT + plan usage), plan budget first, API key on exhaustion by the user's visible setting. Contract audit/contracts/openai_account_sign_in.md. main = 07e0acc, pushed to origin/main 2026-11-05 (fast-forward 7a06f80..07e0acc: feat/openai-account backend 45dea7a, UI 466d065, integration 125b24c, help page 07e0acc). The GitHub repository neria-baris/scholarly-translation is PUBLIC (verified via the API); the user chose to push as-is. Push needs the gh credential (account neria-baris): git -c credential.helper= -c 'credential.helper=!gh auth git-credential' push origin main (the default Git credential is neriabaris-lang, 403). No active delegated work; worktrees .claude/worktrees/openai-backend, openai-ui, openai-integrate can be removed after review.
Tests: full suite 1846, only the 33 pre-existing Python 3.9 write_text(newline=) errors (same as e25ea47).
Not yet verified live: real OpenAI consent screen, plan-granted scope, a plan-billed call, and the fallback on a real exhaustion. Requires the user's own sign-in (ChatGPT Plus/Pro).
Uncommitted, not ours (unchanged): staged translate/chapter_pipeline.py + its test; untracked source PDF.
Next action: user restarts the app, connects the OpenAI account in model settings (allowing plan usage on the consent screen), runs one small translation; conductor checks the job record shows observed_provider openai-chatgpt-plan and actual_charge chatgpt_plan, and fixes any request field the plan route rejects.

---
# Current state — UI-LIBRARY-REDESIGN merged (Claude Code, 2026-10-15)
The library design is now the real app UI (contract audit/contracts/ui_library_redesign.md, doc docs/design/UI_LIBRARY_REDESIGN_HE.md). Branch feat/ui-library-redesign fast-forwarded into main; worktree .claude/worktrees/ui-redesign can be removed after review. Not pushed (remote unchecked). No active delegated work. Verify locally: python scripts/design/serve_ui_sandbox.py --data outputs/ux/ui-redesign/data --port 8840, then node --experimental-websocket scripts/design/verify_ui_redesign.mjs. The running app picks up the new UI after a restart.
Uncommitted, not ours (unchanged): staged translate/chapter_pipeline.py and tests/translate/test_chapter_pipeline.py; untracked source PDF.
Next action: user reviews the redesigned app after restarting it; on approval, push with the usual remote/ancestry checks.

---
# Public release — pixel library prototype (Claude Code, 2026-10-16)
User asked to publish the pixel-library prototype with its development process, publicly, on the neria-baris GitHub account. Published: https://github.com/neria-baris/pixel-library (PUBLIC), Pages https://neria-baris.github.io/pixel-library/ (built, pages 200).
Contents: only design/pixel-library, docs/design/pixel-library, scripts/design, audit/contracts/ux_*, audit/checkpoints/ux_* from design/pixel-library-prototypes 3581774, with its 19 commits rebuilt (same messages/authors/dates, new hashes; public tip 63d588d = 3581774 tree subset) + root README/index.html/.nojekyll (2df578d). Shared audit logs and all other project files excluded; scanned for secrets/local paths (none). scholarly-translation stays PRIVATE.
Future prototype updates: republish from the design branch by the same path-subset rebuild; do not push the private repo there.

---
# Current state — COMIC on real pages (Claude Code session); other owner's checkpoint below
Updated: 2026-10-15. Claude Code primary agent (conductor) for the comic work.

Comic code: scholarly_translation/comics/. Latest commit 33e624f + receipt. Not pushed.
Output: outputs/comics/torrezno-01-a2/comic.pdf = pages 1-40 (written 17:25; page 3 credits untranslated). A rerun to fix page 3 was stopped by the user mid-way; its journal holds one 'dispatched' step of unknown outcome (a rerun of that exact step is refused: use a new --notebook or run only --pages 3 into a separate folder).
Cost so far for the quarter: text ~\$2.4 + image edits ~\$4.2. For the rest of the book recommend --edit-art-text off (~\$10 for the whole book).
Uncommitted, not ours: staged/modified translate/chapter_pipeline.py, tests/translate/test_chapter_pipeline.py, untracked models/timing.py (other owner). Untracked source PDF: do not commit.
Next action: user reviews the quarter PDF; on request, translate page 3 alone (one Luna call) and/or continue with pages 41+.

---
Previous checkpoint (other owner):
# Current state (2026-10-11T15:55:24.649211+00:00)

Main code delivery ecf7c3d86dc08e83270d8517bcaa321e19b91c66, parent e035107 ROMAN-PAGES.
Other owner reconciled math changes; former Git blocker resolved. Learning work
committed; tracked tree/index clean. Pre-existing untracked .claude/ preserved.
Contracts: learn_parallel.md and learn_arabic_frontmatter.md under audit/contracts.
Concurrent languages/books, frozen opening snapshots, additive completion for
future books, Arabic MSA/native script/RTL, and immutable start-chapter setting.
Excluded initial chapters retain Hebrew in reader/exports with no model calls,
lessons, exposure, context or allowance denominator; old sessions default 0.

User UI follow-up fixed: new static files were served by older process (five
languages, chapter arrays absent). New process/current live browser now shows
Arabic and 50 chapter choices; selector expansion/selection verified, chapter 1
restored, frontend reloaded. Added notice and disabled preparation on incompatible
summary. No real preparation/translation or provider calls started by conductor;
no server killed. Old tabs should use current URL in outputs/web_ui.url.

Validation: complete learning regression279 OK129.595s; latest focused UI29
OK0.075s, HTTP12 OK8.342s, six executed Node compatibility cases and JS syntax
PASS. Previous broad credential-manager environment failures remain recorded;
no all-repository PASS claim. Conductor only; advisers/builders/runtime calls0;
subscription usage/cost not_metered. Temporary editing script removed; screenshot
is private ignored output, never stage it. Pre-existing untracked .claude/ untouched.

Git: complete/staged intended diffs reviewed; 43 paths committed. Remote
check hung and was interrupted, no accessible remote/ancestry verification; do
not push. not_synced until network restored. Next: push only after successful remote/ancestry checks. Delivery receipt
records the code hash separately; it cannot embed its own receipt hash. No additional gate
without remote-backup warning. Real-comic quality still requires real samples.

Previous checkpoint: audit/checkpoints/roman_pages_e035107.md preserves the
other conductor's exact HEAD checkpoint and its own previous checkpoint.
