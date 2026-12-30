# CLEAN-TEXT-1: cleaner translated text (conductor, 2026-12-30)
Found in the saved books: Hebrew geresh typed two ways in one book (up to 483 straight apostrophes beside ׳), "..." beside "…", „ ” “ quotes beside ״, leftover ** marks (20 in one article), a Cyrillic or Arabic letter inside a Hebrew sentence, and words run together ("וןרושיין").
1. core/typography.clean: one form for each of these marks, without calling a model; applied to every new translation and correction before it is reviewed, and to the Hebrew names and notebook renderings, so that the prompts show the same spelling. Only for books planned from now on (job["clean_text"]): a book in progress keeps one style.
2. core/typography.defects: stray-script and broken-word pieces are findings, and are sent to the translator with the chapter's other corrections (a few per book).
Hebrew only. Tried on eight saved books without writing: only these marks changed; the four defects found were real.
