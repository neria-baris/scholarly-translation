const {token}=window.UI_CONFIG;
const $=id=>document.getElementById(id);
function esc(value){return String(value??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
let uploaded=null,alsoUploaded=[],currentJob=null,unitIndex=0,busy=false,pollTimer=null,modelConfigAvailable=false;
let modelCatalog=[],pdfFonts=[],keyProvidersAvailable={},keyProvidersSaved={},keyProvidersExternal={},keyRememberSupported=false;
let resolvedProviders=[];
let roleSelections={translator:null,semantic_reviewer:null,chapter_qa:null};
let qaTouched=false,chapterQaTouched=false;
let previewCounter=0,previewTimer=null;
let previewState={fingerprint:null,valid:false,withinBudget:false};
function uploadedFiles(){return uploaded?[uploaded,...alsoUploaded]:[]}
function previewFingerprint(chosen){
  return JSON.stringify([uploadedFiles().map(file=>file.path),chosen.use_server_config,chosen.role_selections,chosen.quality,chosen.profile,chosen.budget_usd,chosen.language,chosen.ocr_review,chosen.target_language,chosen.overlap_chapters,chosen.meaning_review]);
}
function isReal(){return $('model').value!=='auto'}
function isServer(){return $('model').value==='server'}
const defaults={profile:'scholarly',quality:'fast',language:'auto',budget_usd:null,model:'auto',target_language:'he'};
// Target languages offered (each needs a pack in scholarly_translation/core/target_languages/).
const TARGET_CODES=['he','en'];
function targetOf(job){const code=job&&job.settings&&job.settings.target_language;return TARGET_CODES.includes(code)?code:'he'}
function targetName(code){return code==='en'?t('אנגלית','English'):t('עברית','Hebrew')}
function targetTo(code){return code==='en'?t('לאנגלית','to English'):t('לעברית','to Hebrew')}
let preferences={...defaults};
try{const stored=JSON.parse(localStorage.getItem('document-preferences')||'null');if(stored)preferences={...defaults,...stored}}catch(_){}
function remember(key,value){try{localStorage.setItem(key,value)}catch(_){}}
function forget(key){try{localStorage.removeItem(key)}catch(_){}}
// ---- interface language (he default / en) ----
let LANG='he';
try{if(localStorage.getItem('ui-language')==='en')LANG='en'}catch(_){}
const t=(he,en)=>LANG==='en'?en:he;
// The library cat (cat.js) reacts to app events; decorative and optional.
const catReact=(type,detail)=>{try{window.libraryCat?.react(type,detail)}catch(_){}};let catJobKey='';
// Default target follows the interface language; a choice holds until the language switches.
let targetWanted=LANG==='en'?'en':'he';
let previewView=null,manualEdit=false,resultError='',reviewSaved=false,libraryData=null,recentName=null;
/*I18N-BEGIN*/
const EN={ "grpHow": "How to translate", "grpModel": "Model and cost", "grpScan": "Scanned books and font", "grpTerms": "My terms", "brandAria": "Document translation — home", "brand": "Document translation", "help": "Help", "learning": "Language learning", "comics": "Manga and comics", "whatsNew": "What's new", "library": "Library", "heroEyebrow": "PDF / EPUB · to English", "heroTitle": "The document - <span>in English</span>", "heroText": "Upload a PDF or EPUB, choose how to translate it, and download it translated in the same format.<br class=\"desktop-break\"> You can review and edit it — if you want.", "fileAria": "Choose a PDF or EPUB", "dropAria": "Choose a PDF or EPUB file, or drag it here", "dropTitle": "Choose a file or drag it here", "chooseFile": "Choose a file <span aria-hidden=\"true\">→</span>", "uploadNote": "PDF with embedded text, or EPUB · up to 25 MB · several files are translated one after another", "changeFile": "Change", "optionsLabel": "Options <span class=\"chevron\" aria-hidden=\"true\">⌄</span>", "lblProfile": "Translation profile", "optScholarly": "Academic (precise; notes and terminology preserved)", "optLiterary": "Literary (fluent, faithful to style)", "lblQuality": "Review level", "optFast": "Fast — no extra review", "optChecked": "Checked — every segment except short headings + chapter review (recommended)", "optThorough": "In-depth — every segment + chapter review", "lblModel": "Model", "optAuto": "Auto — trial preview (simulated), no cost and no real translation", "optConfigured": "My own model (API key)", "lblTarget": "Target language", "optTgtHe": "Hebrew", "optTgtEn": "English", "noteTarget": "English is available with your own model (API key). Auto mode previews Hebrew.", "lblLanguage": "Source language", "optLangAuto": "Detect automatically", "optEn": "English", "optFr": "French", "optJa": "Japanese", "lblBudget": "Maximum budget per document ($)", "phBudget": "e.g. 5", "meaningTitle": "Meaning check against the source", "meaningNote": "A stronger model, OpenAI’s Sol, compares every segment with the source and looks for errors of meaning: a sentence turned around, an idiom translated word for word, a rare word misunderstood. An unambiguous correction is put in its place as it is, with the rest of the segment untouched, and a wrong title or term is corrected in the whole book. Names of people and places are not changed; a remark about them is shown to you. The check makes the translation dearer; the added price is shown in the estimate, before you start.", "meaningNeedsModel": "Available with your own model (an OpenAI API key), at the Checked or In-depth review level; choose them under Options.", "overlapTitle": "Fast translation for books: several chapters at once", "overlapNote": "At the Checked or In-depth review level, a book of four chapters or more should take about half the time, at almost the same cost. Each chapter starts once the draft of the previous one is ready, and sees its ending, the name table and an outline of the last chapters; all reviews and corrections stay. The price: a new expression from the last chapters may be translated less consistently.", "overlapNeedsModel": "Available with your own model (API key); choose it under Options.", "noteBudget": "Required with my own model: there is no built-in cap; your limit is enforced as a hard stop.", "lblOcr": "Scanned books (OCR)", "optOcrVision": "Local recognition + model check against the page image", "optOcrOff": "Local recognition only (free)", "noteOcr": "Pages without embedded text are recognized with Tesseract on your computer. The model check compares each page with its image and fixes mistakes and formulas; it needs a model that reads images.", "lblFontBefore": "PDF font (before translation)", "noteFontBefore": "Relevant to PDF files only; an EPUB keeps its original design.", "noteKeys": "Own model: API keys are entered, saved on this computer and deleted only in the key window (the key icon in the header). A key saved on this computer is stored encrypted in the Windows Credential Manager under your user account, not in project files, the settings file or the browser.", "rememberKeys": "Remember on this computer (Windows Credential Manager)", "forgetKeys": "Delete the saved keys from this computer", "keyDlgTitle": "API key", "keysGuideLink": "How do I get a key? <span aria-hidden=\"true\">↗</span>", "roleTranslator": "Translator", "roleQa": "Quality review (QA) <small>— Luna with extra-high reasoning by default</small>", "advRoles": "Advanced chapter reviewer selection (chapter_qa)", "saveKeys": "Save API keys", "accessKeys": "Manage keys", "accessProfile": "Profile window", "resumeEnterKey": "Enter a key…", "previewTitle": "Cost estimate (before anything is sent)", "sampleBtn": "Try a sample PDF, free", "libraryStart": "Library: all finished translations <span aria-hidden=\"true\">→</span>", "formatNote": "We translate the document structure (paragraphs, headings). A PDF is rebuilt and does not reproduce the original layout; an EPUB keeps its original chapter structure and design.", "progressAria": "Translation progress", "noteResumeKeys": "The server restarted and lost the temporary API keys held in memory. To continue, enter them again in the key window (tick \"Remember on this computer\" there so you will not need to next time).", "decisionTitle": "A decision from you is needed to continue", "decisionNote": "The decision is recorded in the cost log. No call is sent to the provider until the work continues.", "recheckTitle": "Saved review answers that were not used", "recheckBtn": "Re-check them (no provider call)", "recheckNote": "The check re-reads the saved answers. Chapters with substantive findings are reopened, and the fixes themselves are sent to the provider only when the work continues.", "crossTitle": "Cross-chapter review of the book", "crossText": "First a name table is built: the model reads the original book, passage by passage, and collects invented names, titles and terms; in a scholarly book also thinkers and authors, cited works and key terms (vowel marks allowed); the table is locked. Then the review compares the source with the translation in windows of 8 chapters with one overlapping chapter (1–8, 8–15, 15–22 …); the overlapping chapter, which has already been reviewed, is the authority. Inconsistent names, terms, references and continuity are corrected automatically and re-checked, and the previous Hebrew text is kept.", "crossNote": "Paid provider calls start only when you click Resume. A re-run re-sends only text that changed.", "crossDone": "The review was prepared. Click Resume to run it.", "sugTitle": "The review's suggested corrections", "sugBtn": "Prepare applying the corrections", "sugNote": "The previous text is kept, and segments you edited yourself are not changed. Paid provider calls start only when you click Resume.", "sugDone": "Applying was prepared. Click Resume to run it.", "pauseBtn": "Pause", "resumeBtn": "Resume", "draftBadge": "Draft", "detailsSummary": "Details about the review and the file", "nbTitle": "Book notebook (optional)", "nbText": "During translation the model records names, terms and translation choices to keep them consistent. You don't need to do anything; you can download it for reference. The download also includes the table of names and terms.", "nbDownload": "Download the notebook (Markdown) <span aria-hidden=\"true\">↓</span>", "nbTermsText": "The terms in this document. Click \"Correct\" to change a term in this book, and in future translations.", "termFixBtn": "Correct a name or term", "termDlgTitle": "Correct a name or term in this book", "termDlgText": "The correction applies to the chapters not translated yet and to what is already translated. You first see what will change.", "termSource": "The name or term in the source language", "termTarget": "The translation you want", "termRemember": "Also save in My terms, for future translations", "termCheck": "What will change?", "termApply": "Apply the correction", "lblTerms": "My terms (binding in every translation)", "phTerms": "無尽蔵性 | inexhaustibility = non-exhaustibility", "noteTerms": "One term per line: source = translation. Separate other source forms of the term with |, and write a note after #. The list is stored on this computer, separately for each target language. A term that occurs in the document binds the model, overrides the model's choices, and is checked in the translation.", "saveTerms": "Save the terms", "lblFontAfter": "PDF font (after translation)", "noteFontAfter": "Changing the font rebuilds the PDF only; it sends no call to the model.", "downloadBtn": "Download the translated file <span aria-hidden=\"true\">↓</span>", "reviewBtn": "Review and edit (optional) <span aria-hidden=\"true\">→</span>", "reviewTitle": "Source beside translation", "unitAria": "Choose a segment to review", "closeReviewAria": "Close the review", "srcHead": "Source", "tgtHead": "Translation · editable", "editAria": "Edit the translation", "saveEditBtn": "Save changes", "reviewNote": "Saving updates the downloadable file.", "newDoc": "← Translate another document", "draftNote": "An automatic draft; you can download it right away, or review it first.", "libTitle": "Your translations", "libTabsAria": "Type of documents in the library", "tabDone": "Ready", "tabProgress": "In progress", "back": "← Back", "footerNote": "The file and the result are stored on your computer.", "consentTitle": "Approve sending to providers", "consentText": "The translation and the checks share one budget per document. This is a local estimate limit based on the price list, not a billing limit on the provider account.", "consentOk": "Approve and start translating", "cancel": "Cancel", "connTitle": "Translation model", "closeAria": "Close", "close": "Close", "roleChoose": "Choose a model…", "roleOther": "Other (custom model/provider)…", "roleCompat": "OpenAI-compatible (custom address)", "phModelId": "Model ID", "phBaseUrl": "https://… (OpenAI-compatible only)", "phContext": "Context window (tokens)", "phMaxOut": "Output cap (up to 128,000 tokens)", "phUsable": "Usable window (optional)", "phRateIn": "Input rate ($/1M, optional)", "phRateOut": "Output rate ($/1M, optional)", "phRateCached": "Cache read ($/1M, optional)", "phRateWrite": "Short cache write ($/1M, optional)", "phRateWrite1h": "Hourly cache write ($/1M, optional)", "roleRateNote": "If no rate is entered, a conservative assumption marked \"unofficial\" is used for estimation only.", "signIn": "Sign in with Google", "accountAria": "Google account", "syncNow": "Sync now", "signOut": "Sign out",  "autoUpdate": "Automatic updates" };
const STAGE_EN={"ממתין בתור": "Waiting in the queue","תיקון מונח בספר": "Correcting a term in the book","ממתין לתיקון מונח": "Waiting to correct a term","קריאת המסמך": "Reading the document", "מתרגם": "Translating", "בניית המסמך המתורגם": "Building the translated document", "הושלם": "Completed", "מושהה — התוצאות נשמרו": "Paused — results saved", "זיהוי טקסט (OCR) בעמודים סרוקים": "Recognizing text (OCR) on scanned pages", "בדיקת ה־OCR בעזרת המודל": "Checking the OCR with the model", "בבדיקה": "Reviewing", "בבדיקת פרקים": "Reviewing chapters", "ממתין לבדיקה רוחבית": "Waiting for the cross-chapter review", "הופסק": "Stopped", "בניית טבלת השמות של הספר": "Building the book's name table", "בניית טבלת השמות והמונחים": "Building the table of names and terms", "תרגום פרק / קבוצת יחידות": "Translating a chapter / group of units", "ביקורת מקטעים ו־QA פרקי": "Segment review and chapter QA"};
const IN_PROGRESS_EN={"failed": "Stopped", "paused": "Paused", "interrupted": "Interrupted", "waiting": "In the queue", "queued": "Waiting", "reading": "Reading", "translating": "Translating now", "reviewing": "Reviewing", "rebuilding": "Building the file"};
const LIMITATION_EN={"missing_translation": "Segments left in the source language", "inline_markup_flattened": "Inline formatting (emphasis/links) simplified", "units_merged_multiple_blocks": "Segments merged from several paragraphs", "missing_glyphs": "Characters the available fonts cannot draw"};
const SERVER_EN={
"החיבור לחשבון OpenAI אינו זמין בגרסה זו.": "OpenAI account sign-in is not available in this version.",
"תקציב חשבון OpenAI (ChatGPT) נגמר. אפשר להמשיך עם מפתח API או להמתין לחידוש התקציב.": "The OpenAI (ChatGPT) account budget has run out. Continue with an API key or wait for the budget to renew.",
"חשבון ה־ChatGPT המחובר אינו מורשה לשימוש במכסת התוכנית. אפשר להתחבר מחדש או להשתמש במפתח API.": "The connected ChatGPT account is not allowed to use plan usage. Reconnect, or use an API key.",
"החשבון של OpenAI אינו מחובר. התחברו מחדש או השתמשו במפתח API.": "The OpenAI account is not connected. Reconnect, or use an API key.",
"מכסת התוכנית אינה יכולה לשרת בקשה זו. נדרש מפתח API.": "Plan usage cannot serve this request. An API key is required.",
"מכסת התוכנית אינה זמינה כרגע. נסו שוב מאוחר יותר או השתמשו במפתח API.": "Plan usage is not available right now. Try again later, or use an API key.",
"לא ניתן להתחיל התחברות ל־OpenAI.": "Could not start the OpenAI sign-in.",
"הגדרת ההמשך האוטומטי אינה תקינה.": "The automatic-continue setting is not valid.",
"שמירת ההגדרה נכשלה.": "Saving the setting failed.",
"מחברת הספר לא עודכנה אחרי פרק {1} (תקציב או כשל בקריאה); ההמשך לא הושפע.": "The book notebook was not updated after chapter {1} (budget or call failure); later work was not affected.",
"בדיקת המשמעות תיקנה תואר או מונח בכל הספר: ״{1}״ הוחלף ב־״{2}״.": "The meaning check corrected a title or term in the whole book: “{1}” became “{2}”.",
"בדיקת המשמעות מציעה לכתוב ״{1}״ במקום השם ״{2}״. השם לא שונה; אם ההצעה נכונה, אפשר להחליף אותו בכל הספר בחלון ״תיקון שם או מונח״.": "The meaning check suggests “{1}” in place of the name “{2}”. The name was not changed; if the suggestion is right, you can replace it in the whole book in the “Correct a name or term” window.",
"השוואה למקור: ייתכן שחסר טקסט במקטעים {1}. אפשר לפתוח אותם במסך הבדיקה והעריכה.": "Comparison with the source: text may be missing in segments {1}. You can open them in the review and editing screen.",
"הבדיקה הרוחבית של פרקים {1}–{2} לא בוצעה ({3}); אפשר להפעיל אותה שוב מכפתור הבדיקה הרוחבית.": "The cross-chapter review of chapters {1}–{2} did not run ({3}); you can run it again from the cross-chapter review button.",
"בדיקה רוחבית של פרקים {1}–{2}": "Cross-chapter review of chapters {1}–{2}",
"תקציב או כשל בקריאה": "budget or call failure",
"בחרו שפת יעד נתמכת.": "Choose a supported target language.",
"תרגום לשפת יעד שאינה עברית זמין רק עם מודל מוגדר (API).": "Translating into a language other than Hebrew needs your own configured model (API).",
"שפת המקור זהה לשפת היעד.": "The source language is the same as the target language.",
"העלאת התקציב ל־${1}": "Raise the budget to ${1}",
"לרשום {1} ולנסות שוב": "Record {1} and retry",
"החיבור לספק נותק; ניסיון חוזר אוטומטי בעוד {1} שניות": "The connection to the provider dropped; automatic retry in {1} seconds",
"תשובת הספק נכשלה; ניסיון חוזר אוטומטי בעוד {1} שניות": "The provider's response failed; automatic retry in {1} seconds",
"משלב וקול הספר": "Book register and voice",
"מילת מפתח: {1}": "Keyword: {1}",
"טבלת השמות לא נבנתה לפני התרגום (תקציב, כשל בקריאה או תשובה לא תקינה); השמות יירשמו פרק אחר פרק.": "The name table was not built before translation (budget, call failure or invalid response); names will be recorded chapter by chapter.",
"טבלת השמות: אותה צורה עברית לשמות שונים ({1}); הבדיקה הרוחבית תבדוק זאת.": "Name table: the same Hebrew form for different names ({1}); the cross-chapter review will check this.",
"מחברת הספר לא עודכנה אחרי פרק {1}: הפרק גדול מדי עבור מודל המחברת.": "The book notebook was not updated after chapter {1}: the chapter is too large for the notebook model.",
"זו צורה נוספת של {1}. תקנו את {2}.": "This is another form of {1}. Correct {2} instead.",
"תיקון בתוך הספר זמין רק לתרגום אוטומטי עם טבלת שמות.": "Correcting inside the book is available only for an automatic translation with a name table.",
"יש להזין מונח מקור ותרגום קצרים.": "Enter a short source term and translation.",
"התרגום החדש אינו בשפת היעד.": "The new translation is not in the target language.",
"ממתין לתיקון מונח": "Waiting to correct a term",
"תיקון מונח בספר": "Correcting a term in the book",
"זה כבר התרגום המחייב.": "This is already the binding translation.",
"מחברת הספר, פרק {1}: ל״{2}״ נשמר התרגום הקודם ({3}); הוצע: {4}.": "Book notebook, chapter {1}: \"{2}\" keeps its earlier rendering ({3}); proposed: {4}.",
"מחברת הספר: עדכון פרק {1} חלקי או לא תקין; ההמשך לא הושפע.": "Book notebook: the update for chapter {1} was partial or invalid; later work was not affected.",
"הפרקים גדולים מדי עבור מודל הבדיקה": "The chapters are too large for the review model",
"בניית טבלת השמות של הספר": "Building the book's name table",
"בניית טבלת השמות והמונחים": "Building the table of names and terms",
"טבלת השמות והמונחים לא נבנתה לפני התרגום (תקציב, כשל בקריאה או תשובה לא תקינה); שמות ומונחים יירשמו במהלך התרגום.": "The table of names and terms was not built before translation (budget, call failure or invalid response); names and terms will be recorded during translation.",
"תרגום פרק / קבוצת יחידות": "Translating a chapter / group of units",
"ביקורת מקטעים ו־QA פרקי": "Segment review and chapter QA",
"שלב {1} נכשל ({2}). ניסיון חוזר ישלח קריאה חדשה לספק.": "Step {1} failed ({2}). A retry will send a new call to the provider.",
"תשובת הספק נכשלה או נקטעה ({1}). השימוש ידוע: {2} לפי המחירון. אפשר לרשום את העלות ולנסות שוב את אותו שלב.": "The provider's response failed or was cut off ({1}). Known usage: {2} by the price list. You can record the cost and retry the same step.",
"הגעתם למספר הקריאות המרבי לעבודה זו ({1}).": "You have reached the maximum number of calls for this job ({1}).",
"התקציב שהוגדר ({1}) אינו מספיק להמשך. הוצאה עד כה: {2}.": "The configured budget ({1}) is not enough to continue. Spent so far: {2}.",
"קריאה לספק הסתיימה בלי מידע ודאי על השימוש (למשל ניתוק). ייתכן שהספק חייב עליה. אפשר לרשום את מלוא הסכום השמור ({1}) ולנסות שוב; ייתכן חיוב כפול.": "A provider call ended without reliable usage information (for example, a disconnect). The provider may have charged for it. You can record the full reserved amount ({1}) and retry; you may be charged twice.",
"מחברת הספר הגיעה לגודל המרבי: תשובת המודל נקטעה אחרי {1} טוקנים. הקריאה עלתה {2} לפי המחירון. בחרו איך להמשיך.": "The book notebook reached its maximum size: the model's response was cut off after {1} tokens. The call cost {2} by the price list. Choose how to continue.",
"שלב {1} נכשל בבדיקת התשובה ({2}). התשובה של הספק נשמרה והקוד עודכן מאז: אפשר לבדוק אותה שוב בלי קריאה חדשה, או לשלוח את השלב מחדש.": "Step {1} failed the response check ({2}). The provider's response was saved and the code has been updated since: you can check it again without a new call, or resend the step.",
"שלב {1} נכשל בבדיקת התשובה ({2}). התשובה השמורה כבר נבדקה בקוד הנוכחי ונדחתה; ניסיון חוזר ישלח קריאה חדשה לספק.": "Step {1} failed the response check ({2}). The saved response was already checked with the current code and rejected; a retry will send a new call to the provider.",
"התקציב שהוגדר ({1}) אינו מספיק לתכנון העבודה.": "The configured budget ({1}) is not enough to plan the job.",
"התקציב שהוגדר ({1}) אינו מספיק לתכנון העבודה. נדרשים לפחות {2}.": "The configured budget ({1}) is not enough to plan the job. At least {2} is needed.",
"להעלות ל־{1} קריאות": "Raise to {1} calls",
"להגדיל את חלון הפלט של המחברת ל־{1} טוקנים": "Increase the notebook's output window to {1} tokens",
"לקצר את סיכום הספר ל־{1} מילים לכל היותר": "Shorten the book summary to at most {1} words",
"להמשיך בלי בדיקת המודל (טקסט ה־OCR המקומי בלבד)": "Continue without the model check (local OCR text only)",
"עלות קריאה חרגה מהסכום שנשמר לה או מהתקציב. בדקו את ההוצאה לפני שממשיכים.": "A call's cost exceeded the amount reserved for it or the budget. Check the spending before continuing.",
"העבודה נעצרה לבטיחות התקציב.": "The job was stopped to protect the budget.",
"האפשרות שנבחרה אינה זמינה עבור החסימה הנוכחית.": "The selected option is not available for the current block.",
"תקציב אחר (בדולרים)": "A different budget (in dollars)",
"לשלוח את השלב מחדש (קריאה חדשה לספק)": "Resend the step (new call to the provider)",
"לדלג על עדכון המחברת בפרק זה": "Skip the notebook update for this chapter",
"להמשיך": "Continue",
"ראיתי, להמשיך": "Understood, continue",
"להמשיך עם התשובה השמורה (בלי קריאה חדשה)": "Continue with the saved response (no new call)",
"לרשום ולדלג על עדכון המחברת בפרק זה": "Record and skip the notebook update for this chapter",
"יש להזין תקציב גבוה מהתקציב הנוכחי.": "Enter a budget higher than the current budget.",
"מנהל האישורים של Windows: {1} נכשל (קוד {2}).": "Windows Credential Manager: {1} failed (code {2}).",
"קריאה": "read",
"המפתח ארוך מדי לשמירה במנהל האישורים של Windows.": "The key is too long to store in Windows Credential Manager.",
"שמירה": "save",
"מחיקה": "delete",
"מודל ה־OCR לשפה {1} אינו מותקן.": "The OCR model for language {1} is not installed.",
"אין מודל OCR לשפת המקור שנבחרה.": "There is no OCR model for the selected source language.",
"Tesseract לא נמצא במחשב. התקינו אותו כדי לתרגם ספרים סרוקים.": "Tesseract was not found on this computer. Install it to translate scanned books.",
"לא הוגדר קובץ תצורת מודל בשרת.": "No model configuration file is set on the server.",
"הגדרות המסמך אינן תקינות.": "The document settings are invalid.",
"מפתח הספק אינו זמין לעבודה זו; הזינו אותו לפני המשך.": "The provider key is not available for this job; enter it before continuing.",
"הגדרות המודל או המסמך אינן תקינות; בדקו מזהה, מגבלות, תעריפים וכתובת ספק.": "The model or document settings are invalid; check the ID, limits, rates and provider address.",
"הקובץ גדול מדי.": "The file is too large.",
"לא ניתן לקלוט את הספר. בדקו שזה EPUB בעברית ללא הגנה.": "The book could not be imported. Check that it is an unprotected Hebrew EPUB.",
"בחרו קובץ שהועלה דרך הממשק.": "Choose a file uploaded through the interface.",
"בחרו קובץ PDF או EPUB עד 25 MB.": "Choose a PDF or EPUB file up to 25 MB.",
"הגדרות המסמך חסרות.": "The document settings are missing.",
"פעולת הלמידה לא הושלמה.": "The learning action did not complete.",
"הפעולה לא הושלמה.": "The action did not complete.",
"ערך ההחלטה אינו תקין.": "The decision value is invalid.",
"המחיקה דורשת אישור.": "Deletion requires confirmation.",
"בקשת מפתחות אינה תקינה.": "The key request is invalid.",
"מפתח API אינו תקין.": "The API key is invalid.",
"פורמט ההורדה אינו נתמך.": "The download format is not supported.",
"יש לשמור מפתח API עבור: {1} לפני התחלת עבודה אמיתית.": "Save an API key for {1} before starting a real job.",
"המסמך מוגבל כרגע ל־{1} עמודים/פרקים.": "The document is currently limited to {1} pages/chapters.",
"המסמך ארוך מדי כרגע. המגבלה היא {1} תווי מקור.": "The document is too long for now. The limit is {1} source characters.",
"לא ניתן לקרוא את הקובץ: {1}": "Cannot read the file: {1}",
"לא ניתן לפתוח את קובץ ה־PDF. ייתכן שהוא פגום, ריק או מוגן בסיסמה.": "Cannot open the PDF. It may be damaged, empty or password-protected.",
"מבנה המסמך אינו תקין: {1}": "The document structure is invalid: {1}",
"בנייית ה-PDF נכשלה: {1}": "Building the PDF failed: {1}",
"קובץ תצורת המודל אינו תקין: {1}": "The model configuration file is invalid: {1}",
"בניית ה-HTML נכשלה: {1}": "Building the HTML failed: {1}",
"בנייית ה-EPUB נכשלה: {1}": "Building the EPUB failed: {1}",
"התרגום נעצר: {1}": "The translation stopped: {1}",
"התרגום האוטומטי נעצר: {1}": "The automatic translation stopped: {1}",
"תצורת הספק שגויה: {1}": "The provider configuration is wrong: {1}",
"הספק דחה את המפתח, או שאין לחשבון הרשאה או יתרה לשימוש במודל. בדקו את מפתח ה־API ואת החשבון אצל הספק והמשיכו; על הקריאה הזו לא חויבתם.": "The provider refused the key, or the account has no permission or credit for this model. Check the API key and the account at the provider, then continue; you were not charged for this call.",
"הספק דחה את מפתח ה־API: הוא שגוי, בוטל או פג תוקפו. הזינו מפתח תקף והמשיכו; על הקריאה הזו לא חויבתם.": "The provider refused the API key: it is wrong, revoked or expired. Enter a valid key and continue; you were not charged for this call.",
"למפתח ה־API או לחשבון אין הרשאה להשתמש במודל. בדקו את ההרשאות אצל הספק או בחרו מודל אחר והמשיכו; על הקריאה הזו לא חויבתם.": "The API key or the account has no permission to use this model. Check the permissions at the provider or choose another model, then continue; you were not charged for this call.",
"אין בחשבון אצל הספק יתרה לשימוש במודל. הוסיפו יתרה והמשיכו; על הקריאה הזו לא חויבתם.": "The account at the provider has no credit for this model. Add credit and continue; you were not charged for this call.",
"בקרת התקציב/המטמון נכשלה: {1}": "The budget/cache control failed: {1}",
"לא ניתן לתכנן את התרגום עם המודלים שנבחרו: {1}": "Cannot plan the translation with the selected models: {1}",
"יש להגדיר תקציב מרבי למסמך (מספר חיובי) לפני תרגום בתשלום.": "Set a maximum budget per document (a positive number) before a paid translation.",
"קובץ ה־EPUB פגום: קובצי הפרקים בתוכו ריקים (נראה שהומר באופן חלקי). השתמשו בקובץ ה־EPUB המקורי.": "The EPUB file is corrupt: its chapter files are empty (it seems to have been converted only partially). Use the original EPUB file.",
"קובץ ה־EPUB פגום: רשימת הפרקים (spine) ריקה ולא נמצאו בו קובצי פרקים. השתמשו בקובץ ה־EPUB המקורי.": "The EPUB file is corrupt: its chapter list (spine) is empty and no chapter files were found in it. Use the original EPUB file.",
"קובץ ה־EPUB מוגן בהגנת DRM ולא ניתן לתרגום. השתמשו בגרסה ללא הגנה.": "The EPUB file is DRM-protected and cannot be translated. Use an unprotected version.",
"קובץ ה־EPUB פגום: רשימת הפרקים מפנה לקובץ חסר או שאינו XHTML. השתמשו בקובץ ה־EPUB המקורי.": "The EPUB file is corrupt: its chapter list points to a file that is missing or is not XHTML. Use the original EPUB file.",
"קובץ ה־EPUB אינו מכיל טקסט הניתן לתרגום.": "The EPUB file contains no translatable text.",
"ניתן לתרגם קובצי PDF או EPUB בלבד כרגע.": "Only PDF or EPUB files can be translated for now.",
"זיהוי טקסט (OCR) בעמודים סרוקים": "Recognizing text (OCR) on scanned pages",
"בדיקת ה־OCR בעזרת המודל": "Checking the OCR with the model",
"בחרו קובץ תקין עד 25 MB.": "Choose a valid file up to 25 MB.",
"שפת מקור לא נתמכת.": "Unsupported source language.",
"לא נמצא טקסט בעמודי ה־PDF, גם אחרי זיהוי הטקסט (OCR).": "No text was found on the PDF's pages, even after text recognition (OCR).",
"ה־PDF מכיל עמודים סרוקים ללא טקסט. נדרש OCR לפני התרגום.": "The PDF contains scanned pages without text. OCR is required before translation.",
"הגדרת בדיקת ה־OCR אינה תקינה.": "The OCR check setting is invalid.",
"הגדרת האוטומציה חייבת להיות בוליאנית.": "The automation setting must be a boolean.",
"בחרו פרופיל תרגום נתמך (אקדמי/ספרותי).": "Choose a supported translation profile (scholarly/literary).",
"בחרו רמת בדיקה נתמכת.": "Choose a supported review level.",
"הגדרות תרגום לא תקינות.": "Invalid translation settings.",
"בחרו מודל נתמך.": "Choose a supported model.",
"סוג הורדה לא תואם את קובץ המקור.": "The download type does not match the source file.",
"בחרו פונט PDF זמין מהרשימה.": "Choose an available PDF font from the list.",
"יש לצרף קובץ תצורת מודל כדי להשתמש במודל מוגדר.": "Attach a model configuration file to use a configured model.",
"קובץ תצורת המודל חייב להגדיר תפקיד translator.": "The model configuration file must define a translator role.",
"אין תרגום חלקי להורדה.": "There is no partial translation to download.",
"עדיין אין תוצאה להורדה.": "There is no result to download yet.",
"קובץ ה־EPUB המקורי אינו זמין להורדה.": "The original EPUB file is not available for download.",
"מסמך לא נמצא.": "Document not found.",
"ההרצה הופסקה. התוצאות שכבר נשמרו זמינות; לא בוצע ניסיון אוטומטי נוסף.": "The run was stopped. Results already saved are available; no further automatic attempt was made.",
"נדרש אישור לשליחת המסמך לספק המודל המוגדר.": "Approval is required to send the document to the configured model provider.",
"קריאת המסמך": "Reading the document",
"מתרגם": "Translating",
"בניית המסמך המתורגם": "Building the translated document",
"הושלם": "Completed",
"בבדיקה": "Reviewing",
"בבדיקת פרקים": "Reviewing chapters",
"מצב Auto/ללא ספק מוגדר: בדיקת פרקים נדלגה (אין תרגום עברי אמיתי לבדוק).": "Auto mode / no configured provider: the chapter review was skipped (there is no real Hebrew translation to check).",
"מצב Auto/ללא ספק מוגדר: בדיקת מקטעים נדלגה (אין תרגום עברי אמיתי לבדוק).": "Auto mode / no configured provider: the segment review was skipped (there is no real Hebrew translation to check).",
"תפקיד semantic_reviewer אינו מוגדר; בדיקת מקטעים נדלגה.": "The semantic_reviewer role is not configured; the segment review was skipped.",
"תקציב המסמך הגיע למגבלה; בדיקת פרקים נוספת נדלגה.": "The document budget reached its limit; further chapter reviews were skipped.",
"ממתין לבדיקה רוחבית": "Waiting for the cross-chapter review",
"השהיה זמינה במסלול האוטומטי בלבד.": "Pause is available in the automatic track only.",
"ניתן להמשיך רק עבודת אוטומציה שהתחילה עם מודל מוגדר.": "Only an automation job that started with a configured model can be resumed.",
"לא נמצא יומן עבודה להמשך.": "No job log was found to resume.",
"תצוגה מקדימה של עלות דורשת מודל מוגדר.": "A cost preview requires a configured model.",
"מקטע זה אינו זמין לעריכה.": "This segment is not available for editing.",
"המסמך השתנה. רעננו את התוצאה לפני שמירה.": "The document has changed. Refresh the result before saving.",
"יש להזין טקסט תקין עד 30,000 תווים למקטע.": "Enter valid text of up to 30,000 characters per segment.",
"ממתין בתור": "Waiting in the queue",
"המסמך כבר מתורגם או ממתין בתור.": "This document is already being translated or waiting in the queue.",
"התוכנה נסגרה לפני שהגיע תורו של המסמך. המשיכו אותו, והוא ייכנס שוב לתור.": "The program was closed before this document's turn came. Continue it, and it joins the queue again.",
"מושהה — התוצאות נשמרו": "Paused — results saved",
"התרגום לא הושלם. בדקו חיבור, הרשאת המודל ומפתח API. התוצאה החלקית נשמרה.": "The translation did not complete. Check your connection, the model's permission and your API key. The partial result was saved.",
"תפקיד chapter_qa אינו מוגדר; בדיקת פרקים נדלגה.": "The chapter_qa role is not configured; the chapter review was skipped.",
"תקציב המסמך הגיע למגבלה; בדיקות מקטעים נוספות נדלגו.": "The document budget reached its limit; further segment reviews were skipped.",
"מסמך מתורגם כרגע. המתינו לסיום או השהו אותו.": "A document is being translated right now. Wait for it to finish, or pause it.",
"אין חסימה שדורשת החלטה בעבודה זו.": "There is no blocker in this job that requires a decision.",
"אין תשובות בקורת שמורות לבדיקה בעבודה זו.": "There are no saved review answers to check in this job.",
"הבדיקה הרוחבית זמינה רק לעבודה אוטומטית עם מחברת ספר.": "The cross-chapter review is available only for an automatic job with a book notebook.",
"אין בעבודה זו הצעות תיקון שעוד לא הוחלו.": "This job has no suggested corrections that were not applied yet.",
"המסמך מתורגם כרגע. השהו אותו לפני המחיקה.": "The document is being translated right now. Pause it before deleting.",
"הופסק": "Stopped",
"לא נמצאה בקרת התקציב המקורית; ההמשך נעצר ללא שליחה.": "The original budget control was not found; the resume stopped without sending anything.",
"המתינו לסיום התרגום לפני עריכה.": "Wait for the translation to finish before editing.",
"אין מחיר ידוע למודל עבור בדיקת ה־OCR.": "The model has no known price for the OCR check.",
"תעריף {1} חייב להיות מספר סופי ואי-שלילי.": "The {1} rate must be a finite, non-negative number.",
"בחרו מקור מודל תקין (קטלוג או מודל אחר).": "Choose a valid model source (catalog or other model).",
"הגדרת מודל 'אחר' חסרה.": "The 'other' model setting is missing.",
"בחרו סוג ספק נתמך (OpenAI / Anthropic / תואם-OpenAI).": "Choose a supported provider type (OpenAI / Anthropic / OpenAI-compatible).",
"יש להזין מזהה מודל תקין.": "Enter a valid model ID.",
"ספק תואם-OpenAI דורש כתובת endpoint.": "An OpenAI-compatible provider requires an endpoint address.",
"יש להזין חלון הקשר (מספר שלם חיובי).": "Enter a context window (a positive integer).",
"יש להזין תקרת פלט (מספר שלם חיובי).": "Enter an output cap (a positive integer).",
"תקרת הפלט הנתמכת כרגע היא עד 128,000 טוקנים לקריאה.": "The output cap currently supported is up to 128,000 tokens per call.",
"חלון השימוש חייב להיות מספר שלם חיובי שלא עולה על חלון ההקשר.": "The usable window must be a positive integer that does not exceed the context window.",
"בחירת מודל לתפקיד אינה תקינה.": "The model selection for the role is invalid.",
"הגדרת המודל כוללת שדות שאינם נתמכים.": "The model setting includes unsupported fields.",
"יש לבחור מודל מתרגם.": "Select a translator model.",
"בחירת תפקידים אינה תקינה.": "The role selection is invalid.",
"כתובת ה-endpoint אינה תקינה.": "The endpoint address is invalid.",
"כתובת ה-endpoint חייבת HTTPS (HTTP מותר רק ל-localhost).": "The endpoint address must use HTTPS (HTTP is allowed only for localhost).",
"כתובת ה-endpoint לא יכולה לכלול אישורים, פרמטרים או מזהה.": "The endpoint address cannot include credentials, parameters or an identifier.",
"תמחור מותאם אינו תקין.": "The custom pricing is invalid.",
"תמחור מותאם כולל שדות לא מוכרים.": "The custom pricing includes unrecognized fields.",
"תמחור מותאם חייב לכלול לפחות input ו-output.": "Custom pricing must include at least input and output.",
"אין לשלוח מפתחות/אישורים בתוך הגדרת המודל.": "Do not send keys/credentials inside the model setting.",
"בחרו מודל קיים מהקטלוג.": "Choose an existing model from the catalog.",
"המודל שנבחר אינו בקטלוג.": "The selected model is not in the catalog.",
"למודל שנבחר אין רמות חשיבה לבחירה.": "The selected model has no reasoning levels to choose from.",
"רמת החשיבה שנבחרה אינה נתמכת במודל זה.": "The selected reasoning level is not supported by this model.",
"הגדרת המודל שהוזנה אינה תקינה.": "The model setting entered is invalid.",
"מונח מחייב: {1}": "Binding term: {1}",
"{1} ארוך מ־{2} תווים: {3}": "{1} is longer than {2} characters: {3}",
"אפשר לשמור עד {1} מונחים.": "At most {1} terms can be saved.",
"אפשר עד {1} צורות נוספות למונח {2}.": "At most {1} other forms for the term {2}.",
"שורה {1}: כתבו את המונח בצורה  מקור = תרגום": "Line {1}: write the term as  source = translation",
"שורה {1}: חסר מונח המקור.": "Line {1}: the source term is missing.",
"רשימת המונחים אינה תקינה.": "The list of terms is invalid.",
"מונח המקור": "The source term",
"התרגום": "The translation",
"ההתחברות ל־Google פגה. התחברו שוב.": "Your Google sign-in expired. Sign in again.",
"ספר עם המזהה הזה כבר קיים במחשב; לא בוצעה דריסה.": "A book with this id already exists on this computer; nothing was overwritten.",
"האחסון ב־Google Drive מלא.": "Google Drive storage is full.",
"אין חיבור ל־Google Drive כרגע. נסו שוב מאוחר יותר.": "Google Drive is not reachable right now. Try again later.",
"הפעולה מול Google Drive נכשלה.": "The Google Drive action failed.",
"מזהה הספר אינו תקין.": "The book id is not valid.",
"לא מחוברים ל־Google.": "Not signed in to Google.",
"ההתחברות לא הושלמה": "Sign-in did not complete.",
"החיבור ל־Google אינו זמין בגרסה זו.": "Google sign-in is not available in this version.",
"לא ניתן להתחיל התחברות ל־Google.": "Cannot start Google sign-in.",
"ההתחברות הושלמה": "Signed in.",
"אפשר לסגור את הלשונית ולחזור ליישום.": "You can close this tab and return to the app.",
"חזרו ליישום ונסו להתחבר שוב.": "Return to the app and try again.",
"ההערה": "The note",
"קובץ המונחים האישי אינו קריא.": "The personal glossary file cannot be read.",
"לכל מונח נדרשים מונח מקור ותרגום.": "Every term needs a source term and a translation.",
"שפת היעד אינה נתמכת.": "The target language is not supported.",
"לא ניתן לשמור את הקובץ. בדקו שיש מקום פנוי בדיסק ונסו שוב.": "The file could not be saved. Check that the disk has free space and try again.",
};
/*I18N-END*/
function srvText(el,raw){el.dataset.raw=raw==null?'':String(raw);el.textContent=serverText(raw);el.dataset.shown=el.textContent}
function retranslateRaw(){document.querySelectorAll('[data-raw]').forEach(el=>{if(el.textContent===el.dataset.shown)srvText(el,el.dataset.raw)})}
let SERVER_PATTERNS=null;
function serverPatterns(){
  if(SERVER_PATTERNS)return SERVER_PATTERNS;
  const list=[];
  for(const he of Object.keys(SERVER_EN)){
    if(!/\{\d+\}/.test(he))continue;
    const order=[];
    const source=he.split(/(\{\d+\})/).map(part=>{const m=/^\{(\d+)\}$/.exec(part);if(m){order.push(m[1]);return '([\\s\\S]+?)'}return part.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')}).join('');
    list.push({he,order,literal:he.replace(/\{\d+\}/g,'').length,re:new RegExp('^'+source+'$')});
  }
  list.sort((a,b)=>b.literal-a.literal);
  return SERVER_PATTERNS=list;
}
function serverText(s){
  if(LANG!=='en'||typeof s!=='string'||!s)return s;
  if(Object.prototype.hasOwnProperty.call(SERVER_EN,s))return SERVER_EN[s];
  if(Object.prototype.hasOwnProperty.call(STAGE_EN,s))return STAGE_EN[s];
  for(const p of serverPatterns()){
    const m=p.re.exec(s);if(!m)continue;
    const values={};p.order.forEach((n,i)=>{values[n]=serverText(m[i+1])});
    return SERVER_EN[p.he].replace(/\{(\d+)\}/g,(all,n)=>values[n]===undefined?all:values[n]);
  }
  for(const sep of [/(\n)/,/( · )/]){
    const parts=s.split(sep);
    if(parts.length>1)return parts.map(x=>(x==='\n'||x===' · ')?x:serverText(x)).join('');
  }
  return s;
}
function stageLabel(label){return serverText(label)}
function serverUnreachable(){return Error(t('לא ניתן להתחבר לשרת המקומי. הפעילו אותו שוב.',"Cannot reach the local server. Start it again."))}
async function request(route,data={},binary=false){
  const response=await fetch(route,{method:'POST',headers:{'Content-Type':'application/json','X-UI-Token':token},body:JSON.stringify(data)}).catch(()=>{throw serverUnreachable()});
  if(!response.ok){let result;try{result=await response.json()}catch(_){throw serverUnreachable()}
    const error=Error(result.error||t('הפעולה לא הושלמה',"The action did not complete"));error.status=response.status;throw error}
  return binary?response.blob():response.json();
}
function message(text){srvText($('form-message'),text);$('form-message').hidden=!text}
function show(panel){
  const changed=$(panel).hidden;
  for(const id of ['start-panel','processing-panel','result-panel','library-panel'])$(id).hidden=id!==panel;
  document.body.dataset.route={'start-panel':'new','processing-panel':'job','result-panel':'result','library-panel':'library'}[panel];
  if(changed)catReact('route');
  if(changed&&panel==='processing-panel')window.scrollTo({top:0,behavior:'auto'});
}
function setBusy(value){busy=value;updateSettings();$('sample-button').disabled=value}

// ---- model/QA role selection UI ----
function catalogLabel(m){return m.provider+'/'+m.model+' ($'+m.rates_per_million.input+'/'+m.rates_per_million.output+' '+t('ל-1M','per 1M')+')'}
function catalogOptionsHtml(provider){
  return modelCatalog.filter(m=>provider?m.provider===provider:true)
    .map(m=>`<option value="${m.provider}:${m.model}" data-cat="1">${catalogLabel(m)}</option>`).join('');
}
function roleFieldsHtml(role){
  return `<select class="role-select" data-role="${role}"><option value="" data-i18n="roleChoose">בחרו מודל…</option>${catalogOptionsHtml()}<option value="other" data-i18n="roleOther">אחר (מודל/ספק מותאם)…</option></select>
  <select class="role-reasoning" data-role="${role}" hidden></select>
  <div class="other-fields" data-role="${role}">
    <select class="other-provider-type" data-role="${role}"><option value="openai">OpenAI</option><option value="anthropic">Anthropic</option><option value="openai_compatible" data-i18n="roleCompat">תואם-OpenAI (כתובת מותאמת)</option></select>
    <input class="other-model" data-role="${role}" placeholder="מזהה מודל" data-i18n-ph="phModelId" dir="ltr">
    <input class="other-base-url" data-role="${role}" placeholder="https://… (רק לתואם-OpenAI)" data-i18n-ph="phBaseUrl" dir="ltr">
    <input class="other-context" data-role="${role}" type="number" min="1" placeholder="חלון הקשר (טוקנים)" data-i18n-ph="phContext" dir="ltr">
    <input class="other-max-output" data-role="${role}" type="number" min="1" max="128000" placeholder="תקרת פלט (עד 128,000 טוקנים)" data-i18n-ph="phMaxOut" dir="ltr">
    <input class="other-usable" data-role="${role}" type="number" min="1" placeholder="חלון שימוש (רשות)" data-i18n-ph="phUsable" dir="ltr">
    <input class="other-rate-input" data-role="${role}" type="number" min="0" step="0.01" placeholder="תעריף קלט ($/1M, רשות)" data-i18n-ph="phRateIn" dir="ltr">
    <input class="other-rate-output" data-role="${role}" type="number" min="0" step="0.01" placeholder="תעריף פלט ($/1M, רשות)" data-i18n-ph="phRateOut" dir="ltr">
    <input class="other-rate-cached" data-role="${role}" type="number" min="0" step="0.01" placeholder="קריאת מטמון ($/1M, רשות)" data-i18n-ph="phRateCached" dir="ltr">
    <input class="other-rate-write" data-role="${role}" type="number" min="0" step="0.01" placeholder="כתיבת מטמון קצר ($/1M, רשות)" data-i18n-ph="phRateWrite" dir="ltr">
    <input class="other-rate-write1h" data-role="${role}" type="number" min="0" step="0.01" placeholder="כתיבת מטמון שעה ($/1M, רשות)" data-i18n-ph="phRateWrite1h" dir="ltr">
    <p class="advanced-note" data-i18n="roleRateNote">אם לא תוזן תעריף, תשמש הנחה שמרנית ומסומנת "אינה רשמית" לצורך אומדן בלבד.</p>
  </div>`;
}
function initRoleUI(){
  for(const role of ['translator','semantic_reviewer','chapter_qa']){
    const block=document.querySelector(`.role-block[data-role="${role}"] .role-fields`);
    if(block)block.innerHTML=roleFieldsHtml(role);
  }
  document.querySelectorAll('.role-select').forEach(select=>{
    select.addEventListener('change',()=>onRoleSelectChange(select.dataset.role,select.value));
  });
  document.querySelectorAll('.role-reasoning').forEach(select=>{
    select.addEventListener('change',()=>onReasoningChange(select.dataset.role,select.value));
  });
  document.querySelectorAll('.other-fields input,.other-provider-type')
    .forEach(input=>input.addEventListener('input',()=>onOtherFieldChange(input.dataset.role)));
  if(LANG==='en')applyStatic();
}
// Default models (user decision 2026-11-05): Luna translates with its default reasoning (low); the quality
// review and the chapter reviewer are Luna with very high reasoning (xhigh). Applied once the catalogue is known,
// and only if nothing was chosen yet.
const DEFAULT_ROLES={translator:['openai','gpt-6-luna'],semantic_reviewer:['openai','gpt-6-luna','xhigh'],chapter_qa:['openai','gpt-6-luna','xhigh']};
function applyDefaultRoles(){
  if(Object.values(roleSelections).some(Boolean))return;
  for(const [role,[provider,model,reasoning]] of Object.entries(DEFAULT_ROLES)){
    const entry=modelCatalog.find(m=>m.provider===provider&&m.model===model);if(!entry)continue;
    roleSelections[role]={source:'catalog',provider,model};
    if(reasoning&&(entry.reasoning_values||[]).includes(reasoning))roleSelections[role].reasoning=reasoning;
    syncRoleUI(role);renderReasoning(role);
  }
  // The reviewers are chosen in their own right, so they no longer follow the translator.
  if(roleSelections.semantic_reviewer)qaTouched=true;
  if(roleSelections.chapter_qa)chapterQaTouched=true;
}
function onRoleSelectChange(role,value){
  if(role==='translator')catReact('model',{id:String(value).split(':').pop()});
  if(role==='semantic_reviewer')qaTouched=true;
  if(role==='chapter_qa')chapterQaTouched=true;
  const otherFields=document.querySelector(`.other-fields[data-role="${role}"]`);
  otherFields.classList.toggle('active',value==='other');
  if(value==='other'){onOtherFieldChange(role)}
  else if(value){
    const [provider,model]=value.split(':');
    roleSelections[role]={source:'catalog',provider,model};
  } else {roleSelections[role]=null}
  renderReasoning(role);cascadeQaMirror(role);
  renderKeyFields();schedulePreview();
}
function reasoningLabel(value){
  const labels={none:t('ללא','None'),minimal:t('מזערית','Minimal'),low:t('נמוכה','Low'),medium:t('בינונית','Medium'),
    high:t('גבוהה','High'),xhigh:t('גבוהה מאוד','Extra high'),max:t('מרבית','Max')};
  return labels[value]||value;
}
function renderReasoning(role){
  const select=document.querySelector(`.role-reasoning[data-role="${role}"]`);if(!select)return;
  const selection=roleSelections[role];
  const model=selection&&selection.source==='catalog'?modelCatalog.find(m=>m.provider===selection.provider&&m.model===selection.model):null;
  const values=(model&&model.reasoning_values)||[];
  select.hidden=!values.length;
  select.setAttribute('aria-label',t('רמת חשיבה','Reasoning level'));
  select.innerHTML=values.length?`<option value="">${t('רמת חשיבה: ברירת מחדל','Reasoning: default')} (${reasoningLabel(model.default_reasoning)})</option>`+
    values.map(v=>`<option value="${v}">${t('רמת חשיבה: ','Reasoning: ')}${reasoningLabel(v)}</option>`).join(''):'';
  select.value=(selection&&selection.reasoning)||'';
}
function onReasoningChange(role,value){
  if(role==='semantic_reviewer')qaTouched=true;
  if(role==='chapter_qa')chapterQaTouched=true;
  const selection=roleSelections[role];if(!selection||selection.source!=='catalog')return;
  // A new object: an untouched QA role may share the translator's selection object.
  const next={source:'catalog',provider:selection.provider,model:selection.model};
  if(value)next.reasoning=value;
  roleSelections[role]=next;
  cascadeQaMirror(role);
  renderKeyFields();schedulePreview();
}
function onOtherFieldChange(role){
  if(role==='semantic_reviewer')qaTouched=true;
  if(role==='chapter_qa')chapterQaTouched=true;
  const q=sel=>document.querySelector(`.${sel}[data-role="${role}"]`);
  const providerType=q('other-provider-type').value,model=q('other-model').value.trim();
  const toInt=raw=>{if(raw==='')return NaN;const n=Number(raw);return Number.isInteger(n)?n:NaN};
  const contextWindow=toInt(q('other-context').value),maxOutput=toInt(q('other-max-output').value);
  const baseUrl=q('other-base-url').value.trim();
  const rateInput=q('other-rate-input').value,rateOutput=q('other-rate-output').value;
  const selection={source:'other',provider_type:providerType,model,context_window:contextWindow,max_output_tokens:maxOutput};
  if(baseUrl)selection.base_url=baseUrl;
  if(q('other-usable').value!=='')selection.usable_context_tokens=Number(q('other-usable').value);
  if(rateInput!==''||rateOutput!==''){
    selection.rates={input:rateInput===''?null:Number(rateInput),output:rateOutput===''?null:Number(rateOutput)};
    for(const [field,key] of [['other-rate-cached','cached'],['other-rate-write','cache_write'],['other-rate-write1h','cache_write_1h']]){
      if(q(field).value!=='')selection.rates[key]=Number(q(field).value);
    }
  }
  roleSelections[role]=(model&&Number.isInteger(contextWindow)&&Number.isInteger(maxOutput))?selection:null;
  renderReasoning(role);cascadeQaMirror(role);
  renderKeyFields();schedulePreview();
}
function mirrorTranslatorToQa(){
  if(!qaTouched){roleSelections.semantic_reviewer=roleSelections.translator;syncRoleUI('semantic_reviewer')}
  if(!chapterQaTouched){roleSelections.chapter_qa=roleSelections.semantic_reviewer;syncRoleUI('chapter_qa')}
}
function cascadeQaMirror(role){
  if(role==='translator')mirrorTranslatorToQa();
  else if(role==='semantic_reviewer'&&!chapterQaTouched){roleSelections.chapter_qa=roleSelections.semantic_reviewer;syncRoleUI('chapter_qa')}
}
function syncRoleUI(role){
  const selection=roleSelections[role],select=document.querySelector(`.role-select[data-role="${role}"]`);
  if(!select)return;
  if(selection&&selection.source==='catalog'){select.value=selection.provider+':'+selection.model;
    document.querySelector(`.other-fields[data-role="${role}"]`).classList.remove('active')}
  else if(selection&&selection.source==='other'){select.value='other';
    document.querySelector(`.other-fields[data-role="${role}"]`).classList.add('active');
    const q=sel=>document.querySelector(`.${sel}[data-role="${role}"]`);
    q('other-provider-type').value=selection.provider_type;
    q('other-model').value=selection.model;
    q('other-base-url').value=selection.base_url||'';
    q('other-context').value=selection.context_window;
    q('other-max-output').value=selection.max_output_tokens;
    q('other-usable').value=selection.usable_context_tokens||'';
    q('other-rate-input').value=selection.rates?selection.rates.input:'';
    q('other-rate-output').value=selection.rates?selection.rates.output:'';
    q('other-rate-cached').value=selection.rates?.cached??'';
    q('other-rate-write').value=selection.rates?.cache_write??'';
    q('other-rate-write1h').value=selection.rates?.cache_write_1h??'';}
  else select.value='';
  renderReasoning(role);
}
function requiredProviderIdsFromSelections(selections,quality){
  const roles=quality==='fast'?['translator']:['translator','semantic_reviewer','chapter_qa'];
  const ids=new Set();
  for(const role of roles){const sel=selections&&selections[role];if(!sel)continue;
    const pid=sel.source==='catalog'?sel.provider:(sel.provider_type==='openai_compatible'?'compatible':sel.provider_type);
    ids.add(pid)}
  return [...ids];
}
function requiredProviderIds(){return resolvedProviders.map(p=>p.id)}
function requiredProviderIdsForJobSettings(settingsObj){
  if(!settingsObj||settingsObj.model!=='configured')return[];
  if(settingsObj.role_selections)return [...new Set([...requiredProviderIdsFromSelections(settingsObj.role_selections,settingsObj.quality),...(settingsObj.meaning_review?['openai']:[])])];
  if(settingsObj.model_config){
    const config=settingsObj.model_config,roles=settingsObj.quality==='fast'?['translator']:['translator','semantic_reviewer','chapter_qa','meaning_reviewer'];
    return [...new Set(roles.map(r=>config.models[r]?.provider).filter(pid=>pid&&config.providers[pid]?.type!=='mock'))];
  }
  return[];
}
function keyState(pid){return keyProvidersSaved[pid]?t(' (שמור במחשב)',' (saved on this computer)'):keyProvidersAvailable[pid]?t(' (זמין)',' (available)'):''}
function renderKeyIndicator(){
  const button=$('key-indicator');if(!button)return;
  const ids=Object.keys(keyProvidersAvailable).filter(pid=>keyProvidersAvailable[pid]);
  button.classList.toggle('has-key',ids.length>0);
  button.classList.toggle('saved',ids.some(pid=>keyProvidersSaved[pid]));
  const label=ids.length?t('יש מפתח API: ','API key present: ')+ids.map(pid=>pid+(keyProvidersSaved[pid]?t(' (שמור במחשב)',' (saved on this computer)'):'')).join(', '):t('אין מפתח API','No API key');
  button.title=label;button.setAttribute('aria-label',label);
}
function renderKeyControls(){
  document.querySelectorAll('.remember-keys').forEach(el=>{el.hidden=!keyRememberSupported});
  $('forget-keys').hidden=!Object.keys(keyProvidersSaved).length;
  renderKeyIndicator();
  if($('key-dialog').open)renderKeyDialog();
}
function keySource(pid){
  if(keyProvidersSaved[pid])return t('שמור במחשב — נשאר גם אחרי סגירת התוכנית','saved on this computer — stays after the program closes');
  if(keyProvidersExternal[pid])return t('מוגדר מחוץ לממשק (משתנה סביבה או תצורת השרת)','set outside the interface (environment variable or server configuration)');
  return t('בזיכרון בלבד — יימחק כשהתוכנית תיסגר','in memory only — cleared when the program closes');
}
function renderKeyDialog(){
  const ids=Object.keys(keyProvidersAvailable).filter(pid=>keyProvidersAvailable[pid]);
  $('key-dialog-status').textContent=ids.length?t('יש מפתח API עבור:','An API key is present for:'):
    t('אין מפתח API. בלי מפתח אפשר להשתמש רק במצב Auto — תצוגת ניסיון, בלי תרגום אמיתי.','No API key. Without a key only Auto mode is available — a trial preview, with no real translation.');
  $('key-dialog-list').hidden=!ids.length;
  $('key-dialog-list').innerHTML=ids.map(pid=>`<li><bdi dir="ltr">${esc(pid)}</bdi> — ${esc(keySource(pid))}</li>`).join('');
  const unsaved=ids.some(pid=>!keyProvidersSaved[pid]&&!keyProvidersExternal[pid]);
  $('key-dialog-note').textContent=!keyRememberSupported?'':ids.length&&!unsaved?'':
    t('כדי שהמפתח יישאר אחרי סגירת התוכנית, סמנו "לזכור במחשב הזה" כשאתם שומרים אותו.','To keep the key after the program closes, tick "Remember on this computer" when you save it.');
  $('key-dialog-note').hidden=!$('key-dialog-note').textContent;
}
function showKeyDialog(){$('key-message').textContent='';renderKeyDialog();renderKeyDialogFields();if(!$('key-dialog').open)$('key-dialog').showModal();
  const first=document.querySelector('#key-dialog-fields .key-input');if(first)first.focus()}
function applyKeyResult(result){
  keyProvidersAvailable=result.available||{};
  if(result.saved)keyProvidersSaved=result.saved;
  if(result.external)keyProvidersExternal=result.external;
  if('remember_supported' in result)keyRememberSupported=!!result.remember_supported;
  renderKeyControls();
}
function rememberChoice(id){return keyRememberSupported?{remember:$(id).checked}:{}}
function savedKeysMessage(id){return keyRememberSupported&&$(id).checked?
  t('המפתחות נשמרו במחשב (מנהל האישורים של Windows) ויישארו גם אחרי סגירת התוכנית.',"Keys saved on this computer (Windows Credential Manager); they stay after the program closes."):
  t('המפתחות נשמרו בזיכרון השרת להרצה הנוכחית.',"Keys saved in the local server's memory for the current run.")}
function setRememberChecked(checked){if($('remember-keys'))$('remember-keys').checked=checked}
async function forgetSavedKeys(event){
  const target='key-message';
  try{const result=await request('/model-keys',{forget_saved:true});applyKeyResult(result);renderKeyFields();setRememberChecked(false);remember('remember-keys','0');
    $(target).textContent=t('המפתחות השמורים נמחקו מהמחשב. הם נשארים בזיכרון עד סגירת התוכנית.',"The saved keys were deleted from this computer. They stay in memory until the program closes.");
  }catch(error){srvText($(target),error.message)}
}
// Keys are entered only in the key window (the key icon in the header), never in the translation flow.
function renderKeyFields(){
  renderKeyIndicator();renderAccessSummary();
  if(!$('key-dialog').open)renderKeyDialogFields(); // never wipe what is being typed
}
function dialogProviderIds(){
  const ids=new Set(['openai','anthropic']);
  for(const pid of requiredProviderIds())ids.add(pid);
  if(currentJob&&currentJob.settings)for(const pid of requiredProviderIdsForJobSettings(currentJob.settings))ids.add(pid);
  for(const pid in keyProvidersAvailable)if(keyProvidersAvailable[pid])ids.add(pid);
  return [...ids];
}
function renderKeyDialogFields(){
  const container=$('key-dialog-fields');if(!container)return;
  container.innerHTML=dialogProviderIds().map(pid=>`<div><label for="key-${esc(pid)}">${t('מפתח API — ','API key — ')}<bdi dir="ltr">${esc(pid)}</bdi>${keyState(pid)}${openaiCoversProvider(pid)&&!keyProvidersAvailable[pid]?t(' (לא חובה: חשבון OpenAI המחובר משמש לתרגום; המפתח ישמש רק כשהתקציב ייגמר)',' (optional: the connected OpenAI account is used; the key only when its budget runs out)'):''}</label>
    <small dir="ltr">${esc(resolvedProviders.find(p=>p.id===pid)?.endpoint||t('הספק הרשמי','the official provider'))}</small>
    <input id="key-${esc(pid)}" class="key-input" type="password" data-provider="${esc(pid)}" autocomplete="off"></div>`).join('');
}
// The translation options say what covers the chosen models and open the right window; nothing is entered here.
function renderAccessSummary(){
  if(!$('access-summary'))return;
  const acc=openaiState&&openaiState.account,available=!!(acc&&acc.available),line=$('access-openai');
  line.hidden=!available;
  if(available)line.textContent=!acc.signed_in?t('חשבון OpenAI: לא מחובר. אפשר לחבר אותו בחלון הפרופיל (הציור בכותרת).','OpenAI account: not connected. Connect it in the profile window (the drawing in the header).'):
    acc.plan_usage?t('חשבון OpenAI: מחובר — מודלים של OpenAI יעבדו על חשבון המנוי.','OpenAI account: connected — OpenAI models run on the plan.')+(oaStateLine()?' '+oaStateLine():''):
    t('חשבון OpenAI: מחובר, אבל השימוש במנוי לא אושר. אפשר להתחבר מחדש בחלון הפרופיל.','OpenAI account: connected, but plan usage was not allowed. Reconnect in the profile window.');
  const open=$('access-open-profile');open.hidden=!available||!document.querySelector('.pf-button');open.textContent=t('חלון הפרופיל','Profile window');
  const required=requiredProviderIds(),missing=missingKeyProviders(),present=required.filter(pid=>keyProvidersAvailable[pid]);
  $('access-keys').textContent=!required.length?'':missing.length?t('חסר מפתח API עבור: ','Missing API key for: ')+missing.join(', ')+t('. מזינים אותו בחלון המפתח (סמל המפתח בכותרת).','. Enter it in the key window (the key icon in the header).'):
    present.length?t('יש מפתח API עבור: ','API key present for: ')+present.join(', ')+'.':t('אין צורך במפתח API: חשבון OpenAI המחובר מכסה את המודל.','No API key needed: the connected OpenAI account covers the model.');
  $('access-open-keys').textContent=missing.length?t('הזנת מפתח…','Enter a key…'):t('ניהול מפתחות','Manage keys');
}
async function saveKeys(){
  const inputs=[...document.querySelectorAll('.key-input')];
  const keys={};for(const input of inputs)if(input.value)keys[input.dataset.provider]=input.value;
  $('key-message').textContent=t('שומר…',"Saving…");
  try{const result=await request('/model-keys',{keys,...rememberChoice('remember-keys')});applyKeyResult(result);
    $('key-message').textContent=savedKeysMessage('remember-keys');renderKeyDialogFields();renderKeyFields();updateSettings();renderResumeKeyFields();
  }catch(error){srvText($('key-message'),error.message)}
  finally{for(const input of inputs)input.value=''}
}

// ---- OpenAI account (Sign in with ChatGPT): plan first, API key on exhaustion ----
let openaiState=null,openaiTimer=null,openaiSignInUntil=0,openaiLastFallbackCalls=null,openaiSig='',openaiFetchedAt=0;
// The model-settings card and the profile window (profile.js) share one account state: whichever learns of a
// change announces it, so signing in from either place is enough for the translation flow.
function openaiSignature(s){const a=(s&&s.account)||{},p=(s&&s.plan)||{};return JSON.stringify([a.available,a.signed_in,a.plan_usage,s&&s.auto_fallback,s&&s.key_available,p.state,p.fallback_calls])}
function announceOpenAI(){const sig=openaiSignature(openaiState);if(sig===openaiSig)return false;const first=!openaiSig;openaiSig=sig;
  // The first state after loading is not a change; only later differences are announced.
  if(!first){try{window.dispatchEvent(new CustomEvent('openai-account',{detail:{state:openaiState,source:'ui'}}))}catch(_){}}return true}
window.addEventListener('openai-account',event=>{const d=event.detail;if(!d||d.source==='ui'||!d.state)return;
  openaiState=d.state;openaiSig=openaiSignature(openaiState);clearTimeout(openaiTimer);openaiSignInUntil=0;
  renderOpenAI();renderOpenAIJobNotice();renderKeyFields();updateSettings()});
// Coming back from OpenAI's consent page (another tab or window): check at once.
function openaiRecheck(){if(document.hidden||Date.now()-openaiFetchedAt<3000)return;refreshOpenAI()}
window.addEventListener('focus',openaiRecheck);document.addEventListener('visibilitychange',openaiRecheck);
function oaTime(iso){if(!iso)return '';const d=new Date(iso);return isNaN(d)?'':d.toLocaleTimeString(LANG==='en'?'en-GB':'he-IL',{hour:'2-digit',minute:'2-digit'})}
function openaiPlanGranted(){return !!(openaiState&&openaiState.account&&openaiState.account.signed_in&&openaiState.account.plan_usage)}
function openaiCoversProvider(pid){return openaiPlanGranted()&&pid==='openai'}
function oaStateLine(){
  const plan=openaiState&&openaiState.plan;if(!plan||!openaiPlanGranted())return '';
  const parts=[];
  if(plan.state==='exhausted')parts.push(t('תקציב החשבון נגמר ב־','The account budget ran out at ')+oaTime(plan.since)+(plan.retry_at?t('; ניסיון הבא ב־','; next try at ')+oaTime(plan.retry_at):''));
  else if(plan.state==='not_eligible')parts.push(t('החשבון אינו זכאי לשימוש בתוכנית; התחברו מחדש.','The account is not eligible for plan usage; reconnect.'));
  else parts.push(t('החשבון מוכן לשימוש.','The account is ready to use.'));
  if(plan.fallback_calls>0)parts.push(t(plan.fallback_calls+' פעמים עברו הקריאות למפתח ה־API','Switched to the API key '+plan.fallback_calls+' times')+(plan.last_fallback_at?t(' (לאחרונה ב־',' (last at ')+oaTime(plan.last_fallback_at)+')':''));
  return parts.join(' · ');
}
function renderOpenAI(){renderAccessSummary()}
function renderOpenAIJobNotice(){
  const el=$('oa-job-notice');if(!el)return;
  const plan=openaiState&&openaiState.plan,calls=plan?plan.fallback_calls||0:0;
  const show=openaiPlanGranted()&&calls>0&&openaiLastFallbackCalls!==null&&calls>openaiLastFallbackCalls;
  if(show){el.hidden=false;el.textContent=t('תקציב חשבון OpenAI נגמר או שאינו זמין; הקריאות עברו למפתח ה־API ('+calls+' עד כה).','The OpenAI account budget ran out or is unavailable; calls switched to the API key ('+calls+' so far).')}
  else if(!openaiPlanGranted()||!plan)el.hidden=true;
}
async function refreshOpenAI(){
  openaiFetchedAt=Date.now();
  try{openaiState=await request('/openai-account')}catch(_){return}
  if(announceOpenAI())renderKeyFields();
  if(openaiLastFallbackCalls===null)openaiLastFallbackCalls=(openaiState.plan&&openaiState.plan.fallback_calls)||0;
  renderOpenAI();renderOpenAIJobNotice();
  clearTimeout(openaiTimer);
  if(openaiState.account&&openaiState.account.signed_in)openaiSignInUntil=0;
  if(openaiSignInUntil>Date.now())openaiTimer=setTimeout(refreshOpenAI,2000);
  updateSettings();
}
async function pollOpenAIDuringJob(){
  openaiFetchedAt=Date.now();
  try{openaiState=await request('/openai-account')}catch(_){return}
  announceOpenAI();
  renderOpenAI();renderOpenAIJobNotice();
}
function missingKeyProviders(){return requiredProviderIds().filter(pid=>!keyProvidersAvailable[pid]&&!openaiCoversProvider(pid))}
function renderResumeKeyFields(){
  if(!$('resume-keys'))return;
  const required=requiredProviderIdsForJobSettings(currentJob&&currentJob.settings);
  const missing=required.filter(pid=>!keyProvidersAvailable[pid]&&!openaiCoversProvider(pid));
  $('resume-keys').hidden=!missing.length;
  $('resume-missing').textContent=missing.length?t('חסר מפתח API עבור: ','Missing API key for: ')+missing.join(', ')+'.':'';
  $('resume-open-keys').textContent=t('הזנת מפתח…','Enter a key…');
  if(!missing.length&&$('resume-key-message'))$('resume-key-message').textContent='';
}

// ---- preview ----
function schedulePreview(){
  clearTimeout(previewTimer);
  previewCounter++; // invalidate any in-flight preview immediately on any relevant change
  previewState={fingerprint:null,valid:false,withinBudget:false};
  resolvedProviders=[];
  updateSettings();
  if(!isReal()){$('preview-card').hidden=true;renderKeyFields();return}
  previewTimer=setTimeout(runPreview,450);
}
function validBudget(value){return typeof value==='number'&&Number.isFinite(value)&&value>0}
async function runPreview(){
  const id=++previewCounter;
  const chosen=settings();
  if(!validBudget(chosen.budget_usd)){previewState={fingerprint:'',valid:false,withinBudget:false};$('preview-card').hidden=false;
    previewView=()=>{$('preview-body').textContent=t('יש להגדיר תקציב מרבי למסמך (מספר חיובי) כדי לקבל אומדן.','A maximum budget per document (a positive number) is required to get an estimate.')};previewView();$('translation-options').open=true;return}
  const fingerprint=previewFingerprint(chosen);
  if(!isServer()&&(!chosen.role_selections||!chosen.role_selections.translator)){$('preview-card').hidden=true;return}
  try{
    const models=await request('/document-models',{settings:chosen});
    if(id!==previewCounter||fingerprint!==previewFingerprint(settings()))return;
    resolvedProviders=models.required_providers;
    for(const provider of resolvedProviders)keyProvidersAvailable[provider.id]=provider.key_available;
    renderKeyFields();updateSettings();
    if(!uploaded){$('preview-card').hidden=true;return}
    const files=uploadedFiles(),previews=[];
    for(const file of files){previews.push(await request('/document-preview',{path:file.path,settings:chosen}));if(id!==previewCounter)return}
    if(id!==previewCounter)return; // stale response, ignore: input changed since this request started
    const currentFingerprint=previewFingerprint(settings());
    if(fingerprint!==currentFingerprint)return; // input changed mid-flight
    previewState={fingerprint,valid:previews.every(preview=>!preview.scanned||preview.ocr_ready),
      withinBudget:previews.every(preview=>preview.needed_budget_usd<=chosen.budget_usd)};
    if(previews.length>1)renderPreviews(files,previews);else renderPreview(previews[0]);
    updateSettings();
  }catch(error){if(id!==previewCounter)return;$('preview-card').hidden=false;
    const detail=error.message;previewView=()=>{$('preview-body').textContent=t('אומדן לא זמין: ','Estimate unavailable: ')+serverText(detail)};previewView()}
}
function duration(seconds){
  const minutes=Math.round(Number(seconds)/60);
  if(!(minutes>=1))return t('פחות מדקה','under a minute');
  if(minutes<60)return t(`${minutes} דק׳`,`${minutes} min`);
  const hours=Math.floor(minutes/60),rest=minutes%60;
  return t(`${hours} שע׳`+(rest?` ו־${rest} דק׳`:''),`${hours} h`+(rest?` ${rest} min`:''));
}
function timeRange(preview){
  return t(`זמן משוער: כ־${duration(preview.expected_total_seconds)} (בדרך כלל בין ${duration(preview.low_total_seconds)} ל־${duration(preview.high_total_seconds)}).`,
    `Estimated time: about ${duration(preview.expected_total_seconds)} (usually between ${duration(preview.low_total_seconds)} and ${duration(preview.high_total_seconds)}).`);
}
function renderPreviews(files,previews){
  previewView=()=>renderPreviews(files,previews);
  $('preview-card').hidden=false;
  const sum=key=>previews.reduce((total,preview)=>total+Number(preview[key]||0),0),usd4=value=>'$'+Number(value).toFixed(4);
  $('preview-body').innerHTML=`<div class="table-scroll"><table><thead><tr>${t('<th>קובץ</th><th>צפוי</th><th>תקציב נדרש</th><th>זמן צפוי</th>','<th>File</th><th>Expected</th><th>Budget needed</th><th>Expected time</th>')}</tr></thead>
    <tbody>${previews.map((preview,i)=>`<tr><td dir="auto">${esc(files[i].name)}${preview.scanned?t(' (סרוק: בלי עלות התרגום עצמו)',' (scanned: without the cost of the translation itself)'):''}${preview.scanned&&!preview.ocr_ready?'<br>'+esc(serverText(preview.ocr_problem)):''}</td>
      <td dir="ltr">${usd4(preview.expected_total_cost_usd)}</td><td dir="ltr">${usd4(preview.needed_budget_usd)}</td><td>${esc(duration(preview.expected_total_seconds))}</td></tr>`).join('')}</tbody></table></div>
    <p>${t('סה״כ צפוי: ','Expected total: ')}<bdi>${usd4(sum('expected_total_cost_usd'))}</bdi>${t(', בזה אחר זה כ־',', one after another in about ')}${esc(duration(sum('expected_total_seconds')))}.</p>
    <p class="advanced-note">${t('הקבצים יתורגמו בזה אחר זה, באותן הגדרות. התקציב שהגדרתם חל על כל קובץ בנפרד.','The files are translated one after another, with the same settings. Your budget applies to each file separately.')}</p>`;
}
function renderPreview(preview){
  previewView=()=>renderPreview(preview);
  $('preview-card').hidden=false;
  if(preview.scanned){
    const review=preview.vision_review?t(`בדיקת המודל מול תמונות העמודים: צפוי כ־$${Number(preview.expected_total_cost_usd).toFixed(4)}, תקרה $${Number(preview.conservative_total_ceiling_usd).toFixed(4)}.`,`Model check against page images: expected about $${Number(preview.expected_total_cost_usd).toFixed(4)}, ceiling $${Number(preview.conservative_total_ceiling_usd).toFixed(4)}.`)+
' '+timeRange(preview)+t(' (לא כולל הזיהוי המקומי).',' (local recognition not included).'):t('ללא בדיקת מודל (זיהוי מקומי בלבד, ללא עלות).',"No model check (local recognition only, free).");
    $('preview-body').innerHTML=`<p>${t(`<strong>קובץ סרוק:</strong> `,`<strong>Scanned file:</strong> `)}${esc(preview.scanned_pages)}${t(` מתוך ${esc(preview.total_pages)} עמודים בלי טקסט מוטמע. הטקסט יזוהה ב־OCR במחשב שלכם לפני התרגום.`,` of ${esc(preview.total_pages)} pages have no embedded text. The text will be recognized with OCR on your computer before translation.`)}</p>
      ${preview.ocr_ready?'':`<p class="message">${esc(preview.ocr_problem)}</p>`}
      <p>${review}</p>
      <p class="advanced-note">${t(`עלות התרגום עצמו תחושב אחרי זיהוי הטקסט, מול אותו תקציב. אם היא תחרוג ממנו, התרגום ייעצר ותתבקשו להחליט אם להעלות את התקציב. בחרו את שפת המקור במפורש: בקובץ סרוק אין טקסט לזיהוי השפה.`,`The cost of the translation itself is computed after the text is recognized, against the same budget. If it exceeds it, translation stops and you will be asked whether to raise the budget. Choose the source language explicitly: a scanned file has no text from which to detect the language.`)}</p>`;
    return;
  }
  const rows=[],meaning=preview.chapters.reduce((sum,c)=>sum+Number(c.role_usage.meaning_reviewer?.expected_cost_usd||0),0);
  for(const chapter of preview.chapters){
    for(const [role,usage] of Object.entries(chapter.role_usage)){
      rows.push(`<tr><td>${esc(role==='notebook_keeper'?t('מחברת הספר',"Book notebook"):role)}</td><td dir="ltr">${esc(usage.provider)}/${esc(usage.model)}</td><td dir="ltr">${esc(usage.calls)}</td>
        <td dir="ltr">${esc(usage.input_tokens_upper_bound)} / ${esc(usage.output_tokens_upper_bound)}<br>${esc(usage.count_method)} · ${usage.exact?t('ספירה לפי קידוד',"counted by encoding"):t('אומדן',"estimate")}</td>
        <td dir="ltr">$${Number(usage.expected_cost_usd).toFixed(4)}</td><td>${esc(duration(usage.expected_seconds))}</td>
        <td>${usage.pricing_basis==='unknown_conservative'?t('הנחה שמרנית (לא רשמי)',"Conservative assumption (unofficial)"):esc(usage.pricing_basis)}</td></tr>`);
    }
  }
  $('preview-body').innerHTML=`<div class="table-scroll"><table><thead><tr>${t(`<th>תפקיד</th><th>מודל</th><th>קריאות מרביות</th><th>טוקנים קלט / פלט — גבול תכנון</th><th>צפוי</th><th>זמן צפוי</th><th>בסיס תמחור</th>`,`<th>Role</th><th>Model</th><th>Max calls</th><th>Input / output tokens — planning bound</th><th>Expected</th><th>Expected time</th><th>Pricing basis</th>`)}</tr></thead>
    <tbody>${rows.join('')}</tbody></table></div>
    <p>${t(`סה״כ צפוי: `,`Expected total: `)}$${Number(preview.expected_total_cost_usd).toFixed(4)}${t(` · תקציב נדרש: `,` · Budget needed: `)}$${Number(preview.needed_budget_usd).toFixed(4)}
    (${esc(preview.chapter_count)}${t(` פרקים) · קטלוג: `,` chapters) · Catalog: `)}${esc(preview.catalog_version||'')}</p>
    ${meaning?`<p>${t('מתוך הסכום הצפוי, בדיקת המשמעות: ','Of the expected total, the meaning check: ')}<span dir="ltr">$${meaning.toFixed(2)}</span></p>`:''}
    <p>${timeRange(preview)}</p>
    <p class="advanced-note">${t(`האומדן "צפוי" מניח כ-35% ניצול תקרת הפלט, ללא תיקונים וללא הנחת פגיעה במטמון. התקציב הנדרש הוא פי אחד וחצי מהצפוי, ועוד מקום לקריאה היקרה ביותר; קריאה שעלולה לחרוג מהתקציב שלכם לא נשלחת. למודל אחר ללא תעריף משתמשים בהנחת $4 קלט / $20 פלט למיליון; זו אינה התחייבות או תקרת חיוב של הספק. הזמן כולל בדיקות חוזרות ותיקונים, ומבוסס על מהירות המודלים ועל משך תרגומים קודמים שנמדדו במחשב הזה (מודל שלא נמדד מוערך כאיטי מבין הנמדדים). קריאות שאינן תלויות זו בזו נשלחות יחד; עיכובים או תקלות אצל הספק יאריכו אותו.`,`The "expected" estimate assumes about 35% use of the output cap, with no corrections and no cache hits. The budget needed is one and a half times the expected cost, plus room for the dearest single call; a call that might pass your budget is not sent. For another model with no rate, an assumption of $4 input / $20 output per million is used; this is not a commitment or a provider billing cap. The time includes rechecks and corrections and is based on the models' speed and the duration of earlier translations measured on this computer (an unmeasured model is assumed as slow as the slowest measured one). Calls that do not depend on each other are sent together; provider delays or outages make it longer.`)}</p>`;
}

function settings(){
  const model=isReal()?'configured':'auto';
  const result={profile:$('profile').value,quality:$('quality').value,language:$('language').value,
    budget_usd:$('budget').value.trim()===''?null:Number($('budget').value),model,automation:model==='configured',
    font_id:$('font-before').value||null,ocr_review:$('ocr-review').value,
    target_language:model==='configured'?$('target-language').value:'he'};
  if(model==='configured'&&$('overlap-chapters').checked)result.overlap_chapters=true;
  if(model==='configured'&&$('quality').value!=='fast'&&$('meaning-review').checked)result.meaning_review=true;
  if(isServer())result.use_server_config=true;
  else if(model==='configured'&&roleSelections.translator)result.role_selections={...roleSelections};
  return result;
}
function updateSettings(){
  // Another target language needs the configured (chapter-pipeline) model; Auto previews Hebrew.
  const autoModel=!isReal();
  $('target-language').querySelectorAll('option').forEach(o=>{o.disabled=autoModel&&o.value!=='he'});
  $('target-language').value=autoModel?'he':targetWanted;
  const chosen=settings();preferences=chosen;remember('document-preferences',JSON.stringify(preferences));
  loadTerms();
  $('profile-summary').textContent=$('profile').selectedOptions[0].textContent.split(' (')[0];
  $('quality-summary').textContent=$('quality').selectedOptions[0].textContent.split(' —')[0];
  $('model-summary').textContent=$('model').selectedOptions[0].textContent.split(' —')[0];
  const auto=chosen.model==='auto';
  $('target-note').hidden=!auto;
  $('overlap-chapters').disabled=auto;$('overlap-needs-model').hidden=!auto;
  $('meaning-review').disabled=auto||chosen.quality==='fast';$('meaning-needs-model').hidden=!$('meaning-review').disabled;
  $('target-summary').textContent=targetName(chosen.target_language);
  $('model-settings').hidden=auto;
  document.querySelectorAll('#model-settings .role-block').forEach(block=>block.hidden=isServer());
  $('translate-label').textContent=auto?t('פתיחת תצוגת ניסיון',"Open trial preview"):busy?t('מעלה קובץ…',"Uploading file…"):t('תרגום ',"Translate ")+targetTo(chosen.target_language);
  const missing=auto?[]:missingKeyProviders();
  const previewReady=auto||(previewState.valid&&previewState.fingerprint===previewFingerprint(chosen)&&previewState.withinBudget);
  $('translate-button').disabled=!uploaded||busy||(!auto&&((!chosen.role_selections&&!isServer())||missing.length>0||!previewReady));
  $('send-note').textContent=auto?t('ללא עלות וללא תרגום אמיתי. יוצג טקסט מקום-שמור בלבד.',"No cost and no real translation. Placeholder text only."):
    missing.length?t('יש לשמור מפתח API עבור: ',"Save an API key for: ")+missing.join(', ')+t(' לפני התרגום.'," before translating."):
    !chosen.role_selections&&!isServer()?t('בחרו מודל מתרגם לפני התרגום.',"Choose a translator model before translating."):
    !previewState.valid||previewState.fingerprint!==previewFingerprint(chosen)?t('ממתינים לאומדן עדכני לפני התרגום.',"Waiting for an up-to-date estimate before translating."):
    !previewState.withinBudget?t('התקציב שנבחר קטן מהתקציב הנדרש; הגדילו תקציב או שנו הגדרות.',"The chosen budget is below the budget needed; raise the budget or change the settings."):
    t('לחיצה על תרגום תבקש אישור לשליחת הטקסט לספקים שנבחרו.',"Clicking Translate will ask you to approve sending the text to the chosen providers.");
  $('budget').disabled=auto;
  window.libraryForm?.sync();
  $('model-help').textContent=auto?t('Auto הוא תצוגת ניסיון ללא עלות וללא תרגום אמיתי.',"Auto is a trial preview with no cost and no real translation."):
    isServer()?t('משתמש בתצורת המודלים המקומית של השרת.',"Uses the server's local model configuration."):t('בחרו מודל לתרגום ול־QA והזינו מפתחות API לספקים שנבחרו.',"Choose a model for translation and QA and enter API keys for the chosen providers.");
  $('quality-help').textContent=auto?t('Auto תמיד מריץ ברמה מהירה (ללא בדיקה נוספת), ללא קשר לבחירה כאן.',"Auto always runs at the fast level (no extra review), regardless of the choice here."):
    chosen.quality==='fast'?t('ללא קריאות בדיקה נוספות; המהיר והחסכוני ביותר.',"No extra review calls; the fastest and cheapest."):
    chosen.quality==='checked'?t('בדיקת כל מקטע פרט לכותרות ותוויות של עד שלוש מילים, ובדיקת פרקים בסוף כל פרק.',"Review of every segment except headings and labels of up to three words, and a chapter review at the end of each chapter."):
    t('בדיקת כל מקטע ובדיקת פרקים; המקיף והיקר ביותר.',"Review of every segment and a chapter review; the most thorough and most expensive.");
}
function setUploaded(file,others=[]){
  uploaded=file;alsoUploaded=others;$('upload-empty').hidden=!!file;$('upload-selected').hidden=!file;
  if(file){$('filename').textContent=file.name;$('file-size').textContent=(file.size/1024/1024<1?Math.ceil(file.size/1024)+' KB':(file.size/1024/1024).toFixed(1)+' MB')+' · '+file.name.split('.').pop().toUpperCase()}
  if(others.length){$('filename').textContent=t(`${others.length+1} קבצים, בזה אחר זה`,`${others.length+1} files, one after another`);$('file-size').textContent=uploadedFiles().map(f=>f.name).join(' · ')}
  updatePdfFontVisibility();updateSettings();schedulePreview();
  if(file)catReact('file-selected',{perch:'dropzone'});
}
function updatePdfFontVisibility(){
  const isPdf=uploaded&&/\.pdf$/i.test(uploaded.name);
  $('font-before').closest('.field').hidden=!isPdf;
}
async function uploadFiles(list){
  const files=[...list];
  if(!files.length||busy)return;
  const bad=files.find(file=>!/\.(pdf|epub)$/i.test(file.name)||file.size===0||file.size>25*1024*1024);
  if(bad){message(t('בחרו קובץ PDF או EPUB עד 25 MB.',"Choose a PDF or EPUB file up to 25 MB.")+(files.length>1?' ('+bad.name+')':''));return}
  setBusy(true);message('');
  try{const done=[];
    for(const file of files){
      const response=await fetch('/upload?name='+encodeURIComponent(file.name),{method:'POST',headers:{'X-UI-Token':token},body:file}).catch(()=>{throw serverUnreachable()});
      const result=await response.json();if(!response.ok)throw Error(result.error||t('העלאת הקובץ נכשלה',"File upload failed"));
      done.push({name:file.name,size:file.size,path:result.path})}
    setUploaded(done[0],done.slice(1));
  }catch(error){message(error.message)}finally{setBusy(false)}
}
function showConnection(){if(!$('connection-dialog').open)$('connection-dialog').showModal()}
function renderConnection(){
  $('connection-label').textContent=t('מודל: ',"Model: ")+(isServer()?t('תצורת שרת',"Server configuration"):isReal()?t('משלי',"My own"):'Auto');
  $('connection-dot').classList.toggle('connected',modelConfigAvailable||Object.keys(keyProvidersAvailable).length>0);
  renderKeyIndicator();
  $('connection-detail').textContent=t('Auto הוא מצב תצוגת ניסיון בלבד, ללא עלות וללא תרגום אמיתי. "מודל משלי" משתמש במפתח ה-API שלכם, הנשמר בזיכרון השרת לאורך ההרצה, ואם סימנתם "לזכור" גם במנהל האישורים של Windows. ',"Auto is a trial preview only, with no cost and no real translation. \"My own model\" uses your API key, which is kept in the server's memory for the run and, if you ticked \"Remember\", also in the Windows Credential Manager. ")+$('key-indicator').title+'.';
}
function askProviderConsent(chosen){
  const dialog=$('provider-consent');
  const providers=resolvedProviders.map(p=>p.id+(p.endpoint?' ('+p.endpoint+')':'')).join(', ');
  $('provider-consent-detail').textContent=t('הטקסט של ',"The text of ")+uploadedFiles().map(file=>file.name).join(', ')+t(' יישלח לספקים: '," will be sent to the providers: ")+providers+
    t('. פרופיל: ',". Profile: ")+$('profile-summary').textContent+t('. רמת בדיקה: ',". Review level: ")+$('quality-summary').textContent+(chosen.overlap_chapters?t('. כמה פרקים במקביל',". Several chapters at once"):'')+(chosen.meaning_review?t('. בדיקת משמעות',". Meaning check"):'')+
    t('. תקציב מרבי לפי האומדן: $',". Maximum budget according to the estimate: $")+chosen.budget_usd+(alsoUploaded.length?t(' לכל קובץ'," for each file"):'')+'.';
  return new Promise(resolve=>{
    let accepted=false;
    $('confirm-provider-send').onclick=()=>{accepted=true;dialog.close()};
    $('cancel-provider-send').onclick=()=>dialog.close();
    dialog.addEventListener('close',()=>resolve(accepted),{once:true});
    dialog.showModal();$('cancel-provider-send').focus();
  });
}
// USER-TERMS: the personal glossary of the chosen target language, saved on the local server.
let termsTarget=null,termsDirty=false;
function termsCount(n){const el=$('terms-status');delete el.dataset.raw;el.textContent=n?t(`${n} מונחים שמורים`,`${n} saved terms`):''}
async function loadTerms(){
  const target=settings().target_language;if(target===termsTarget)return;
  if(termsDirty&&termsTarget&&!await saveTerms())return;
  try{const r=await request('/user-glossary',{target_language:target});termsTarget=target;$('user-terms').value=r.text;termsDirty=false;termsCount(r.count)}
  catch(error){srvText($('terms-status'),error.message)}
}
async function saveTerms(){
  if(!termsTarget)return true;$('save-terms').disabled=true;
  try{const r=await request('/user-glossary-save',{target_language:termsTarget,text:$('user-terms').value});$('user-terms').value=r.text;termsDirty=false;termsCount(r.count);return true}
  catch(error){srvText($('terms-status'),error.message);$('translation-options').open=true;return false}
  finally{$('save-terms').disabled=false}
}
let termPlan=null;
function resetTermPlan(){termPlan=null;$('term-message').className='message';$('term-message').textContent='';$('term-changes').hidden=true;$('term-changes').replaceChildren();$('term-apply').hidden=true;$('term-check').hidden=false}
function openTermDialog(source,rendering){
  resetTermPlan();$('term-source').value=source||'';$('term-target').value=rendering||'';$('term-remember').checked=!!source;
  $('term-sources').replaceChildren(...((currentJob.name_table||{}).entries||[]).map(e=>{const option=document.createElement('option');option.value=e.source;option.label=e.hebrew;return option}));
  if(!$('term-dialog').open)$('term-dialog').showModal();$(source?'term-target':'term-source').focus();
}
function renderTermPlan(){
  const p=termPlan,n=p.changes.length,lines=[];
  if(p.old)lines.push(t('היום: ',"Now: ")+p.old);
  lines.push(p.mode==='text'?t('יוחלף ב־',"Replaced in ")+n+t(' מקטעים, בלי קריאה למודל.'," segments, without calling the model."):
    n?n+t(' מקטעים יישלחו למודל לתיקון, כדי להתאים גם את המילים שמסביב. הם יישלחו רק אחרי ״המשך״.'," segments will be sent to the model, so that the words around the term agree. They are sent only after Resume."):
    t('אין מקטעים מתורגמים שצריך לתקן.',"No translated segment needs a correction."));
  if(p.estimate)lines.push(t('אומדן: ',"Estimate: ")+'$'+p.estimate.expected_usd.toFixed(3)+t(', לכל היותר ',", at most ")+'$'+p.estimate.ceiling_usd.toFixed(3));
  if(p.edited_by_hand.length)lines.push(t('מקטעים שערכתם בעצמכם ולא ישתנו: ',"Segments you edited yourself, which will not change: ")+p.edited_by_hand.map(c=>c.unit_index+1).join(', '));
  if(p.shared.words.length)lines.push('״'+p.shared.words.join(' ')+'״'+t(" מופיע גם בשמות האלה: "," is also part of these names: ")+p.shared.sources.join(", ")+t(". כדי שישתנה בכל הספר, תקנו קודם אותם.",". To change it everywhere in the book, correct those first."));
  if(p.same_as)lines.push(t('שימו לב: זה גם התרגום של ',"Note: this is also the translation of ")+p.same_as);
  $('term-message').className='usage-summary';$('term-message').textContent=lines.join('\n');
  $('term-changes').replaceChildren(...(p.mode==='text'?p.changes:[]).map(c=>{const li=document.createElement('li'),span=document.createElement('span');
    span.dir='auto';span.textContent=t('מקטע ','Segment ')+(c.unit_index+1)+(c.count>1?' (×'+c.count+')':'')+': …'+c.after+'…';li.append(span);return li}));
  $('term-changes').hidden=!$('term-changes').children.length;
  $('term-check').hidden=true;$('term-apply').hidden=false;$('term-apply').focus();
}
async function checkTerm(){
  const source=$('term-source').value.trim(),target=$('term-target').value.trim();$('term-check').disabled=true;
  try{resetTermPlan();termPlan=await request('/document-term-preview',{job_id:currentJob.job_id,source,target});renderTermPlan()}
  catch(error){srvText($('term-message'),error.message)}finally{$('term-check').disabled=false}
}
async function applyTerm(){
  const {source,target}=termPlan;$('term-apply').disabled=true;
  try{const job=await request('/document-term-correct',{job_id:currentJob.job_id,source,target,expected_revision:termPlan.revision});
    currentJob={...job,settings:job.settings||currentJob.settings};
    if(currentJob.status==='completed')renderResultSummary();else{show('processing-panel');renderProcessing()}
    if($('term-remember').checked){const language=targetOf(currentJob),saved=await request('/user-glossary',{target_language:language});
      await request('/user-glossary-save',{target_language:language,text:(saved.text?saved.text+'\n':'')+source+' = '+target});if(termsTarget===language)termsTarget=null}
    $('term-dialog').close();
  }catch(error){srvText($('term-message'),error.message)}finally{$('term-apply').disabled=false}
}
async function translate(event){
  if(event)event.preventDefault();if(!uploaded||busy)return;message('');
  if(termsDirty&&!await saveTerms()){message(t('רשימת המונחים לא נשמרה; תקנו אותה לפני התרגום.',"My terms were not saved; correct them before translating."));return}
  const chosen=settings(),auto=chosen.model==='auto';
  if(!auto&&!chosen.role_selections&&!isServer()){message(t('בחרו מודל מתרגם לפני התרגום.',"Choose a translator model before translating."));return}
  if(!auto){const missing=missingKeyProviders();if(missing.length){message(t('יש לשמור מפתח API עבור: ',"Save an API key for: ")+missing.join(', ')+'.');return}}
  if(!auto&&!validBudget(chosen.budget_usd)){message(t('יש להגדיר תקציב מרבי למסמך (מספר חיובי) לפני תרגום בתשלום.',"Set a maximum budget per document (a positive number) before a paid translation."));$('translation-options').open=true;$('budget').focus();return}
  if(!auto&&(!previewState.valid||previewState.fingerprint!==previewFingerprint(chosen))){message(t('ממתינים לאומדן עדכני לפני התרגום.',"Waiting for an up-to-date estimate before translating."));return}
  if(!auto&&!previewState.withinBudget){message(t('התקציב שנבחר קטן מהתקציב הנדרש; הגדילו תקציב או שנו הגדרות.',"The chosen budget is below the budget needed; raise the budget or change the settings."));$('translation-options').open=true;$('budget').focus();return}
  if(!auto&&!await askProviderConsent(chosen))return;
  setBusy(true);
  try{const result=await request('/document-translate',{path:uploaded.path,settings:chosen,paid_confirm:!auto}),first=uploaded,refused=[];
    for(const file of alsoUploaded)await request('/document-translate',{path:file.path,settings:chosen,paid_confirm:!auto}).catch(error=>refused.push(file.name+': '+serverText(error.message)));
    if(refused.length)alert(t('הקבצים האלה לא נכנסו לתור:',"These files did not enter the queue:")+'\n'+refused.join('\n'));
    remember('document-last-job',result.job_id);
    currentJob={job_id:result.job_id,filename:first.name,status:'queued',stage_label:'',completed_units:0,total_units:0,settings:chosen};show('processing-panel');renderProcessing();await poll(result.job_id);
  }catch(error){show('start-panel');message(error.message);setBusy(false)}
}
function bookPhaseFor(job){
  if(['paused','interrupted'].includes(job.status))return'paused';
  if(job.status==='failed')return'error';
  if(job.status==='completed')return'finished';
  if(['waiting','queued','reading'].includes(job.status))return'start';
  return'open';
}
function renderBook(inResult=false){
  const host=$(inResult?'result-book-host':'processing-book-host'),book=$('pixel-book');
  if(book.parentElement!==host)host.append(book,$('processing-percentage'));
  const next=bookPhaseFor(currentJob);
  book.dataset.phase=next;book.dataset.step=currentJob.status||'';
  const pct=currentJob.status==='completed'?100:Math.min(95,Math.max(0,currentJob.progress?.percentage??
    (currentJob.total_units?Math.round(95*currentJob.completed_units/currentJob.total_units):0)));
  $('processing-percentage').textContent=pct+'%';return pct;
}
const num=n=>Number(n||0).toLocaleString('en-US'),usd=n=>'$'+Number(n||0).toFixed(4),ltr=v=>'<bdi dir="ltr">'+esc(v)+'</bdi>';
const statRow=(label,value)=>'<dt>'+esc(label)+'</dt><dd>'+value+'</dd>';
function renderUsage(id){
  const container=$(id),rows=currentJob.budget_status?.provider_usage||[],replays=currentJob.local_replays||0,hits=currentJob.budget_status?.cache_hits||0;
  container.hidden=!rows.length&&!replays&&!hits;
  if(container.hidden){container.innerHTML='';return}
  const sum=key=>rows.reduce((acc,r)=>acc+(Number(r[key])||0),0),open=container.querySelector('details')?.open;
  container.innerHTML=(rows.length?t('<table class="usage-table"><thead><tr><th>מודל</th><th>קריאות</th><th>טוקנים בקלט</th><th>טוקנים בפלט</th></tr></thead><tbody>',"<table class=\"usage-table\"><thead><tr><th>Model</th><th>Calls</th><th>Input tokens</th><th>Output tokens</th></tr></thead><tbody>")+
    rows.map(r=>'<tr><td>'+ltr(r.provider+' / '+r.model)+'</td><td>'+ltr(num(r.calls))+'</td><td>'+ltr(num(r.input))+'</td><td>'+ltr(num(r.output))+'</td></tr>').join('')+'</tbody></table>':'')+
    t('<details class="usage-more"><summary>מוני משנה</summary><dl class="stat-grid">',"<details class=\"usage-more\"><summary>Secondary counters</summary><dl class=\"stat-grid\">")+
    statRow(t('קריאת מטמון ספק',"Provider cache reads"),ltr(num(sum('cached'))))+statRow(t('כתיבה למטמון ספק',"Provider cache writes"),ltr(num(sum('cache_write'))))+statRow(t('כתיבה למטמון (שעה)',"Cache writes (hourly)"),ltr(num(sum('cache_write_1h'))))+
    statRow(t('חשיבה (כלולה בפלט)',"Reasoning (included in output)"),ltr(num(sum('reasoning'))))+(sum('unmetered_calls')?statRow(t('קריאות ללא מדידה',"Unmetered calls"),ltr(num(sum('unmetered_calls')))):'')+
    statRow(t('שימוש חוזר מקומי',"Local replays"),ltr(num(replays)))+statRow(t('מטמון תוצאות מקומי',"Local result cache"),ltr(num(hits)))+'</dl></details>';
  if(open)container.querySelector('details').open=true;
}
function renderStats(){
  const job=currentJob,box=$('processing-budget'),p=job.progress,b=job.budget_status,rows=[];
  const stage=job.ocr_progress?null:(p?.phase||'');
  if(stage)rows.push(statRow(t('שלב',"Stage"),esc(stageLabel(stage))));
  if(p&&p.total_chapters)rows.push(statRow(t('פרקים',"Chapters"),ltr(num(p.completed_chapters)+' / '+num(p.total_chapters))));
  else if(job.chapter_progress)rows.push(statRow(t('פרקים',"Chapters"),ltr(num(job.chapter_progress.current)+' / '+num(job.chapter_progress.total))));
  if(p&&p.total_steps)rows.push(statRow(t('קריאות',"Calls"),ltr(num(p.completed_steps)+' / '+num(p.total_steps))));
  if(b)rows.push(statRow(t('הוצאה משוערת',"Estimated spend"),ltr(usd(b.list_estimated_spent_usd))),statRow(t('שמור/ממתין',"Held / pending"),ltr(usd(b.held_usd))),statRow(t('נותר מהתקציב',"Remaining budget"),ltr(usd(job.remaining_budget_usd))));
  box.hidden=!rows.length;box.innerHTML=rows.length?'<dl class="stat-grid">'+rows.join('')+'</dl>':'';
}
function renderProcessing(){
  const catKey=currentJob.job_id+':'+(currentJob.blocker?'decision':currentJob.status);
  if(catKey!==catJobKey){catJobKey=catKey;catReact(currentJob.blocker?'job-decision':currentJob.status==='paused'?'job-paused':['failed','interrupted'].includes(currentJob.status)?'job-error':'job-start',{perch:'bindery'})}
  $('processing-eyebrow').textContent=t('המסמך בדרך ',"Your document is on its way ")+targetTo(targetOf(currentJob));
  $('processing-title').textContent=stageLabel(currentJob.stage_label)||t('קוראים את המסמך…','Reading the document…');
  $('processing-file').textContent=currentJob.placeholder?t('המסמך האחרון','The last document'):currentJob.filename;
  const progress=$('translation-progress');
  const pct=renderBook();
  progress.value=pct;$('processing-percentage').textContent=pct+'%';
  let detail;
  if(currentJob.status==='waiting'){detail=t('מקום ',"Place ")+currentJob.queue_position+t(' בתור. התרגום יתחיל לבד כשיגיע תורו.'," in the queue. The translation starts by itself when its turn comes.");
  } else if(currentJob.ocr_progress){
    const ocr=currentJob.ocr_progress;
    detail=(ocr.phase==='vision'?t('בדיקת המודל מול תמונות העמודים: ',"Model check against page images: "):t('זיהוי טקסט בעמודים סרוקים: ',"Recognizing text on scanned pages: "))+ocr.done+t(' מתוך '," of ")+ocr.total+t(' עמודים.'," pages.");
  } else if(currentJob.progress&&currentJob.progress.total_chapters){
    detail=t('פרק ',"Chapter ")+currentJob.progress.completed_chapters+t(' מתוך '," of ")+currentJob.progress.total_chapters+t(' הושלם.'," completed.");
  } else if(currentJob.total_units){
    detail=currentJob.completed_units+t(' מתוך '," of ")+currentJob.total_units+t(' מקטעים הושלמו.'," segments completed.");
    if(currentJob.chapter_progress)detail=t('פרק ',"Chapter ")+currentJob.chapter_progress.current+t(' מתוך '," of ")+currentJob.chapter_progress.total+'. '+detail;
  } else detail=t('מחלצים את הטקסט ומכינים את התרגום.',"Extracting the text and preparing the translation.");
  if(currentJob.status!=='waiting'&&currentJob.queue_length)detail+=t(' ממתינים בתור: '," Waiting in the queue: ")+currentJob.queue_length+'.';
  const blocker=currentJob.blocker;
  $('processing-detail').textContent=(currentJob.error&&!blocker?serverText(currentJob.error)+' ':'')+detail+t(' אפשר לחזור לחלון הזה בהמשך.'," You can come back to this window later.");
  renderDecision(blocker);
  renderUsage('processing-usage');renderResumeKeyFields();
  renderStats();
  const canPauseResume=currentJob.settings&&currentJob.settings.automation;
  $('pause-button').hidden=!(canPauseResume&&(['waiting','translating','reviewing','queued','reading'].includes(currentJob.status)||currentJob.auto_retry_pending));
  $('resume-button').hidden=!(canPauseResume&&!blocker&&['paused','interrupted','failed'].includes(currentJob.status));
  $('processing-new-document').hidden=!!currentJob.placeholder;      // a document added meanwhile waits in the queue
  renderRecheck(canPauseResume);renderCrossReview(canPauseResume);renderSuggestions(canPauseResume);
  $('processing-term-button').hidden=!(canPauseResume&&currentJob.name_table&&['paused','interrupted','failed'].includes(currentJob.status));
  renderResumeKeyFields();
}
function renderRecheck(automation){
  const count=currentJob.recheck_candidates||0,report=currentJob.recheck_report;
  const idle=automation&&['paused','interrupted','failed'].includes(currentJob.status);
  $('recheck-box').hidden=!(idle&&(count>0||report));
  if(report){
    $('recheck-message').textContent=t('נקראו מחדש ',"Re-read ")+report.unit_reviews_recovered+t(' ביקורות מקטעים ו־'," segment reviews and ")+report.chapter_qa_recovered+
      t(' בדיקות פרקים. '," chapter checks. ")+(report.reopened_chapters.length?report.reopened_chapters.length+t(' פרקים נפתחו מחדש, וכ־'," chapters were reopened, and about ")+report.units_to_correct+
      t(' מקטעים יקבלו תיקון ובדיקה חוזרת כשהעבודה תמשיך.'," segments will get a correction and re-check when the work continues."):t('לא נמצאו תיקונים חדשים.',"No new corrections were found."))+
      (report.still_needs_human?' '+report.still_needs_human+t(' תשובות עדיין דורשות בדיקה אנושית.'," answers still need human review."):'');
    $('recheck-button').hidden=true;
  } else {
    $('recheck-message').textContent=count+t(' תשובות בקורת שמורות סומנו בעבר "דורש בדיקה אנושית" בגלל בדיקה מחמירה מדי של הציטוטים. אפשר לקרוא אותן שוב עם הבדיקה המעודכנת.'," saved review answers were previously marked \"needs human review\" because of an overly strict check of the quotations. They can be re-read with the updated check.");
    $('recheck-button').hidden=false;
  }
}
async function recheckReviews(){
  $('recheck-error').hidden=true;$('recheck-button').disabled=true;
  try{const result=await request('/document-recheck-reviews',{job_id:currentJob.job_id});
    currentJob={...result,settings:result.settings||currentJob.settings};renderProcessing();
  }catch(error){srvText($('recheck-error'),error.message);$('recheck-error').hidden=false}
  finally{$('recheck-button').disabled=false}
}
let suggestionsPrepared=null;
function suggestionsText(){
  const count=currentJob.review_suggestions||0;
  return t('בבדיקת התרגום הוצעו תיקונים שעוד לא הוחלו — ניסוח עברי והצעות למקטעים — ב־',"The translation review suggested corrections that were not applied yet — Hebrew wording and segment suggestions — in ")+
    count+t(' מקטעים. ההחלה שולחת כל מקטע עם ההצעות שלו לתיקון ממוקד ולבדיקה חוזרת.'," segments. Applying sends each segment with its suggestions for a focused correction and a re-check.");
}
function renderSuggestions(automation){
  const idle=automation&&['paused','interrupted','failed'].includes(currentJob.status);
  const prepared=suggestionsPrepared===currentJob.job_id&&currentJob.suggestions_report;
  $('suggestions-box').hidden=!(idle&&(currentJob.review_suggestions||prepared));
  $('suggestions-message').textContent=prepared?'':suggestionsText();
  $('suggestions-button').hidden=!!prepared;$('suggestions-done').hidden=!prepared;
}
async function prepareSuggestions(fromResult){
  const error=$(fromResult?'result-suggestions-error':'suggestions-error'),button=$(fromResult?'result-suggestions-button':'suggestions-button');
  error.hidden=true;button.disabled=true;
  try{const result=await request('/document-apply-suggestions',{job_id:currentJob.job_id});
    suggestionsPrepared=result.job_id;
    currentJob={...result,settings:result.settings||currentJob.settings};
    if(fromResult)show('processing-panel');renderProcessing();
  }catch(failure){srvText(error,failure.message);error.hidden=false}
  finally{button.disabled=false}
}
let crossReviewPrepared=null;
function crossReviewLabel(){
  const windows=Object.values((currentJob.cross_qa&&currentJob.cross_qa.windows)||{});
  return windows.length&&windows.every(w=>w&&w.status==='completed')?t('להריץ שוב בדיקה רוחבית',"Run cross-review again"):t('להכין בדיקה רוחבית',"Prepare cross-review");
}
function renderCrossReview(automation){
  const idle=automation&&['paused','interrupted','failed'].includes(currentJob.status);
  const prepared=crossReviewPrepared===currentJob.job_id&&currentJob.cross_review_report;
  $('cross-review-box').hidden=!(idle&&(currentJob.cross_review_available||prepared));
  $('cross-review-button').hidden=!!prepared;$('cross-review-button').textContent=crossReviewLabel();
  $('cross-review-done').hidden=!prepared;
}
async function prepareCrossReviewFromResult(){
  $('result-cross-review-error').hidden=true;$('result-cross-review-button').disabled=true;
  try{const result=await request('/document-cross-review',{job_id:currentJob.job_id});
    crossReviewPrepared=result.job_id;
    currentJob={...result,settings:result.settings||currentJob.settings};show('processing-panel');renderProcessing();
  }catch(error){srvText($('result-cross-review-error'),error.message);$('result-cross-review-error').hidden=false}
  finally{$('result-cross-review-button').disabled=false}
}
async function prepareCrossReview(){
  $('cross-review-error').hidden=true;$('cross-review-button').disabled=true;
  try{const result=await request('/document-cross-review',{job_id:currentJob.job_id});
    crossReviewPrepared=result.job_id;
    currentJob={...result,settings:result.settings||currentJob.settings};renderProcessing();
  }catch(error){srvText($('cross-review-error'),error.message);$('cross-review-error').hidden=false}
  finally{$('cross-review-button').disabled=false}
}
function renderDecision(blocker){
  const box=$('decision-box'),options=$('decision-options');
  const waiting=blocker&&['paused','interrupted','failed'].includes(currentJob.status);
  box.hidden=!waiting;if(!waiting){options.replaceChildren();delete box.dataset.rendered;return}
  if(box.dataset.rendered===JSON.stringify(blocker))return;
  box.dataset.rendered=JSON.stringify(blocker);
  srvText($('decision-message'),blocker.message);$('decision-error').hidden=true;
  options.replaceChildren();
  blocker.options.forEach((option,index)=>{
    const row=document.createElement('div');row.className='decision-option';
    if(option.input==='usd'){
      row.innerHTML=`<label for="decision-input-${index}">${esc(serverText(option.label))}</label><input id="decision-input-${index}" type="number" min="0" step="0.01" inputmode="decimal" dir="ltr">
        <button type="button" class="secondary-button decision-confirm">${t('אישור והמשך','Confirm and continue')}</button>`;
      row.querySelector('button').onclick=()=>decide(option,Number(row.querySelector('input').value),row.querySelector('button'));
    } else {
      row.innerHTML=`<button type="button" class="${index===0?'primary-button':'secondary-button'}">${esc(serverText(option.label))}</button>`;
      row.querySelector('button').onclick=()=>decide(option,null,row.querySelector('button'));
    }
    options.append(row);
  });
  applyAutoDirs();
}
async function decide(option,value,button){
  if(option.input==='usd'&&!(value>0)){$('decision-error').textContent=t('הזינו סכום בדולרים.',"Enter an amount in dollars.");$('decision-error').hidden=false;return}
  $('decision-error').hidden=true;
  for(const control of $('decision-options').querySelectorAll('button,input'))control.disabled=true;
  try{const result=await request('/document-decide',{job_id:currentJob.job_id,option:option.id,value:option.input?value:null});
    currentJob={...result,settings:result.settings||currentJob.settings};delete $('decision-box').dataset.rendered;
    renderProcessing();
    if(!currentJob.blocker)await resumeJob();
  }catch(error){srvText($('decision-error'),error.message);$('decision-error').hidden=false;
    for(const control of $('decision-options').querySelectorAll('button,input'))control.disabled=false}
}
async function pauseJob(){
  try{currentJob=await request('/document-pause',{job_id:currentJob.job_id});renderProcessing()}
  catch(error){srvText($('processing-detail'),error.message)}
}
async function resumeJob(){
  try{const result=await request('/document-resume',{job_id:currentJob.job_id});
    currentJob.status='translating';renderProcessing();await poll(result.job_id||currentJob.job_id);
  }catch(error){srvText($('processing-detail'),error.message);renderResumeKeyFields()}
}
// An answer that arrives after the page moved on (library, another document) is dropped.
let pollSerial=0;
function stopPolling(){clearTimeout(pollTimer);pollSerial++}
async function poll(jobId){
  stopPolling();const serial=pollSerial;
  try{const result=await request('/document-job',{job_id:jobId});if(serial!==pollSerial)return;currentJob={...result,settings:result.settings||currentJob?.settings};
    if(['waiting','queued','reading','translating','reviewing','rebuilding'].includes(result.status)){show('processing-panel');renderProcessing();pollOpenAIDuringJob();pollTimer=setTimeout(()=>poll(jobId),1400)}
    else if(['paused','interrupted','failed'].includes(result.status)&&result.settings?.automation){show('processing-panel');renderProcessing();
      if(result.auto_retry_pending)pollTimer=setTimeout(()=>poll(jobId),3000)}
    else{setBusy(false);show('result-panel');renderResult();window.scrollTo({top:0,behavior:'smooth'})}
  }catch(error){if(serial!==pollSerial)return;if(error.status===400){forget('document-last-job');currentJob=null;setBusy(false);show('start-panel');message(error.message);return}
    $('processing-detail').textContent=serverText(error.message)+t(' ננסה שוב לבדוק את מצב ההרצה.'," We will try checking the job status again.");pollTimer=setTimeout(()=>poll(jobId),5000)}
}
function sourceExt(){return (currentJob.source_kind||'pdf').toLowerCase()}
function qualityLabel(){
  if(currentJob.settings.model==='auto')return t('תצוגת ניסיון',"Trial preview");
  return ({checked_draft:t('טיוטה שבדיקתה הושלמה',"Draft, review completed"),draft_with_exceptions:t('טיוטה עם חריגים',"Draft with exceptions"),
    unreviewed_draft:t('טיוטה ללא QA',"Draft without QA"),edited_draft_review_stale:t('טיוטה ערוכה — QA קודם אינו עדכני',"Edited draft — earlier QA is out of date")})[currentJob.quality_status]||t('טיוטה אוטומטית לא מאושרת',"Unapproved automatic draft");
}
const LIMITATION_LABELS={missing_translation:'קטעים שנשארו בשפת המקור',inline_markup_flattened:'עיצוב פנימי (הדגשות/קישורים) פושט',units_merged_multiple_blocks:'מקטעים שאוחדו מכמה פסקאות',missing_glyphs:'תווים שאין להם צורה בגופנים הזמינים'};
function groupLimitations(list){
  const counts=new Map();list.forEach(l=>{const k=l.kind||'other';counts.set(k,(counts.get(k)||0)+1)});
  return [...counts.entries()].sort((a,b)=>b[1]-a[1]).map(([kind,count])=>({kind,count,label:LIMITATION_LABELS[kind]||kind}));
}
function renderResultDetails(limitations,notes,findings){
  const lim=$('result-limitations'),nt=$('result-notes'),fd=$('result-findings'),groups=groupLimitations(limitations),shown=3;
  lim.hidden=!groups.length;
  lim.innerHTML=groups.length?t('<b>הערות על בניית הקובץ</b><ul>',"<b>Notes on building the file</b><ul>")+groups.map(g=>'<li>'+esc((LANG==='en'&&LIMITATION_EN[g.kind])||g.label)+': '+ltr(num(g.count))+'</li>').join('')+'</ul>':'';
  nt.hidden=!notes.length;
  nt.innerHTML=notes.length?t('<b>הערות בדיקה</b><ul>',"<b>Review notes</b><ul>")+notes.slice(0,shown).map(n=>'<li dir="auto">'+esc(serverText(n))+'</li>').join('')+
    (notes.length>shown?'<li>'+t('ועוד '+ltr(num(notes.length-shown)),'and '+ltr(num(notes.length-shown))+' more')+'</li>':'')+'</ul>':'';
  fd.hidden=!findings;
  fd.innerHTML=findings?t('בבדיקות נרשמו ',"The checks recorded ")+ltr(num(findings))+t(' ממצאים או הערות; היסטוריית הבדיקה והתיקון מוצגת במקטעים.'," findings or notes; the review and correction history is shown per segment."):'';
  $('result-details').hidden=!(groups.length||notes.length||findings||!$('result-usage').hidden);
}
function renderResultSummary(){
  renderBook(true);renderUsage('result-usage');
  const auto=currentJob.settings.model==='auto',complete=currentJob.status==='completed',partial=!complete&&currentJob.completed_units>0;
  $('result-title').textContent=auto?t('תצוגת הניסיון מוכנה.',"The trial preview is ready."):complete?t('התרגום מוכן.',"The translation is ready."):partial?t('התרגום הושלם חלקית.',"The translation is partially complete."):t('התרגום לא הושלם.',"The translation did not complete.");
  $('result-symbol').textContent=auto?'↗':complete?'✓':'!';$('result-eyebrow').textContent=auto?t('ללא קריאה לספק',"No provider call"):t('המסמך שלכם',"Your document");
  $('result-filename').textContent=currentJob.filename;
  $('download-filename').textContent=currentJob.filename.replace(/\.[^.]+$/,'')+'.he.'+sourceExt();
  $('result-meta').textContent=qualityLabel()+' · '+currentJob.completed_units+'/'+currentJob.total_units+t(' מקטעים'," segments");
  const limitations=currentJob.export_limitations||[],notes=currentJob.review_notes||[];
  const findings=(currentJob.units||[]).reduce((sum,u)=>sum+(u.findings||[]).length+(u.unresolved?1:0),0)+(currentJob.exceptions||[]).length+
    (currentJob.chapter_qa_results||[]).reduce((sum,q)=>sum+(q.issues||[]).length,0);
  const stale=currentJob.quality_status==='edited_draft_review_stale'||(currentJob.units||[]).some(u=>u.review_stale);
  const notices=[];
  if(auto)notices.push(t('זו תצוגת ניסיון של הממשק בלבד. לא בוצע תרגום אמיתי.',"This is an interface trial preview only. No real translation was performed."));
  if(currentJob.error)notices.push(serverText(currentJob.error));
  if(resultError)notices.push(serverText(resultError));
  if(!auto&&complete&&(limitations.length||notes.length||findings))notices.push(t('הקובץ מוכן. נרשמו הערות בדיקה ובנייה — פרטים למטה.',"The file is ready. Review and build notes were recorded — details below."));
  $('result-notice').textContent=notices.join(' · ');$('result-notice').hidden=!notices.length;
  renderResultDetails(limitations,notes,findings);
  const exceptionText=manualEdit?t('הגרסה נערכה ידנית. בדיקות המודל שקדמו לעריכה אינן אישור לטקסט החדש; לא נשלחה קריאת מודל נוספת.','The version was edited manually. Model reviews that preceded the edit do not approve the new text; no further model call was sent.'):stale?t('הטקסט נערך לאחר בדיקת המודל; תוצאות ה־QA הקודמות אינן אישור לגרסה הערוכה.','The text was edited after the model review; the earlier QA results do not approve the edited version.'):'';
  $('result-exceptions').textContent=exceptionText;$('result-exceptions').hidden=!exceptionText;
  $('download-pdf').disabled=!complete;
  renderNotebook();
  $('review-button').disabled=!complete;
  $('cost-summary').textContent=currentJob.estimated_cost_usd?t('אומדן $','Estimate $')+currentJob.estimated_cost_usd.toFixed(4):auto?t('ללא עלות','No cost'):'';
}
function renderResult(){
  manualEdit=false;resultError='';renderResultSummary();
  const complete=currentJob.status==='completed';
  if(complete&&catJobKey!==currentJob.job_id+':done'){catJobKey=currentJob.job_id+':done';catReact('job-done',{perch:'result'})}
  const isPdf=sourceExt()==='pdf';
  $('font-after-field').hidden=!isPdf||!complete;
  if(isPdf&&pdfFonts.length){
    const current=currentJob.settings.font_id||'';
    $('font-after').value=current;
  }
  $('review-panel').hidden=true;$('unit-select').replaceChildren();
  for(const [index,unit] of (currentJob.units||[]).entries()){
    const option=document.createElement('option');option.value=index;option.textContent=(index+1)+' · '+(unit.status||'');$('unit-select').append(option)}
  unitIndex=0;
}
function renderNotebook(){
  const nb=currentJob.book_notebook,box=$('result-notebook'),list=$('notebook-summaries');
  list.replaceChildren();
  const summaries=nb&&nb.chapter_summaries?Object.entries(nb.chapter_summaries).sort((a,b)=>Number(a[0])-Number(b[0])):[];
  box.hidden=!nb||currentJob.status!=='completed';
  $('result-cross-review').hidden=!(currentJob.cross_review_available&&currentJob.settings&&currentJob.settings.automation);
  $('result-cross-review-button').textContent=crossReviewLabel();
  $('result-suggestions').hidden=!(currentJob.review_suggestions&&currentJob.settings&&currentJob.settings.automation&&currentJob.status==='completed');
  $('result-suggestions-message').textContent=suggestionsText();
  for(const [index,text] of summaries){const item=document.createElement('li');item.textContent=t('פרק ',"Chapter ")+(Number(index)+1)+': '+text;list.append(item)}
  renderDocumentTerms(nb);$('result-term-button').hidden=!(currentJob.name_table&&currentJob.settings&&currentJob.settings.automation);
}
function renderDocumentTerms(nb){
  // The terms the translation followed: the user's binding terms, then the model's key terms
  // (name-table terms and notebook key words); a model choice overridden by a user term is left out.
  const rows=[],seen=new Set(),add=(source,rendering,mine)=>{if(!source||!rendering||seen.has(source))return;seen.add(source);rows.push({source,rendering,mine})};
  const entries=(nb&&nb.entries)||[];
  for(const e of entries)if(e.origin==='human'&&e.status==='active'&&e.tags.includes('user-term'))add(e.match_terms[0],e.hebrew_rendering,true);
  const mineForms=new Set(entries.filter(e=>e.origin==='human'&&e.status==='active').flatMap(e=>e.match_terms));
  for(const e of ((currentJob.name_table||{}).entries||[]))if(e.kind==='term'&&e.origin!=='human'&&![e.source,...e.aliases].some(f=>mineForms.has(f)))add(e.source,e.hebrew,false);
  for(const e of entries)if(e.origin==='model'&&e.status==='active'&&e.tags.includes('key-word')&&!e.match_terms.some(f=>mineForms.has(f)))add(e.match_terms[0],e.hebrew_rendering,false);
  const list=$('notebook-terms');list.replaceChildren();$('notebook-terms-box').hidden=!rows.length;
  for(const row of rows){const item=document.createElement('li'),label=document.createElement('span');
    label.dir='auto';label.textContent=row.source+' → '+row.rendering+(row.mine?t(' · שלי'," · mine"):'');if(row.mine)label.className='term-mine';item.append(label);
    if(!row.mine){const button=document.createElement('button');button.type='button';button.className='text-button';button.textContent=t('תיקון',"Correct");button.onclick=()=>openTermDialog(row.source,row.rendering);item.append(button)}
    list.append(item)}
}
async function downloadNotebook(){
  $('download-notebook').disabled=true;
  try{const blob=await request('/document-notebook',{job_id:currentJob.job_id},true);
    const url=URL.createObjectURL(blob),link=document.createElement('a');link.href=url;link.download=currentJob.filename.replace(/\.[^.]+$/,'')+'.notebook.md';
    document.body.append(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(url),30000);
  }catch(error){resultError=error.message;renderResultSummary()}finally{$('download-notebook').disabled=false}
}
function dirty(){return !$('review-panel').hidden&&currentJob?.units[unitIndex]&&$('review-target').value!==currentJob.units[unitIndex].target_text}
function confirmDiscard(){return !dirty()||confirm(t('יש שינויים שלא נשמרו. לעבור בלי לשמור?',"You have unsaved changes. Continue without saving?"))}
function renderReview(){
  const unit=currentJob.units[unitIndex];if(!unit)return;
  $('unit-select').value=unitIndex;
  $('review-source').textContent=unit.source_text;$('review-source').dir='auto';
  $('review-target').value=unit.target_text;$('review-message').textContent='';reviewSaved=false;
  $('review-target').dir=targetOf(currentJob)==='he'?'rtl':'ltr';$('review-target').lang=targetOf(currentJob);
  renderReviewLabels(unit);
}
function renderReviewLabels(unit){
  $('review-location').textContent=t('מקטע ','Segment ')+(unitIndex+1)+t(' מתוך ',' of ')+currentJob.units.length;
  $('review-findings').textContent=reviewFindingsText(unit);
}
function reviewFindingsText(unit){
  const labels={stray_script:t('אותיות משפה אחרת בתרגום',"Letters of another script in the translation"),broken_word:t('מילה שבורה או מילים שנדבקו',"A broken word, or words run together"),missing_number:t('מספר חסר',"Missing number"),missing_footnote_marker:t('סימון הערה חסר',"Missing footnote marker"),missing_citation_reference:t('הפניה לבדיקה',"Reference to check"),missing_formula_token:t('נוסחה לבדיקה',"Formula to check"),proper_name_candidate:t('שם לבדיקה',"Name to check"),missing_hebrew_script:t('הטקסט אינו תרגום עברי',"The text is not a Hebrew translation"),missing_target_script:t('הטקסט אינו בשפת היעד',"The text is not in the target language"),length_ratio:t('אורך חריג ביחס למקור',"Unusual length compared with the source"),paragraph_count:t('פחות פסקאות מבמקור',"Fewer paragraphs than the source"),sentence_count:t('מספר משפטים שונה מהמקור',"Sentence count differs from the source"),copied_source_run:t('קטע מהמקור לא תורגם',"A source passage was left untranslated"),added_dash:t('נוסף מקף שאין במקור',"A dash the source lacks was added"),name_form_missing:t('צורת שם מטבלת השמות חסרה',"A name form from the name table is missing"),term_missing:t('מונח מאושר חסר',"An approved term is missing")};
  const findings=unit.findings||[];
  const latest=unit.recheck||unit.review;
  const review=latest?(' · '+(unit.recheck?t('בדיקה חוזרת: ',"Re-check: "):t('בדיקה: ',"Review: "))+(latest.verdict||latest.status)+
    (latest.issues&&latest.issues.length?' ('+latest.issues.length+t(' נקודות)'," points)"):'')+(unit.review_stale?t(' · נערך לאחר הבדיקה — נדרשת בדיקה מחדש'," · edited after the review — a new review is needed"):'')):'';
  const display=value=>typeof value==='string'?value:JSON.stringify(value);
  const issueText=issue=>{
    if(typeof issue!=='object'||!issue)return display(issue);
    return ['severity','type','category','status','verdict','chapter','unit_id','source_span','target_span','translation_span','span','problem','explanation','description','suggested_correction','correction','reason','error']
      .filter(key=>issue[key]!==undefined&&issue[key]!==null)
      .map(key=>key+': '+display(issue[key])).join('\n')||display(issue);
  };
  const details=[];
  for(const issue of latest?.issues||[])details.push(t('ממצא בבדיקת המקטע:\n',"Finding in the segment review:\n")+issueText(issue));
  for(const chapter of currentJob.chapter_qa_results||[]){
    if(chapter.unit_ids?.includes(unit.unit_id)){
      for(const issue of chapter.issues||[])details.push(t('ממצא בבדיקת הפרק:\n',"Finding in the chapter review:\n")+issueText(issue));
      if(chapter.verdict&&chapter.verdict!=='PASS')details.push(t('בדיקת פרק: ',"Chapter review: ")+chapter.verdict+' · '+(chapter.status||''));
    }
  }
  for(const exception of currentJob.exceptions||[]){
    if(!exception.unit_id||exception.unit_id===unit.unit_id)
      details.push(t('חריג ',"Exception ")+(exception.unit_id?t('במקטע',"in the segment"):t('במסמך',"in the document"))+':\n'+issueText(exception.issue||exception));
  }
  if(unit.unresolved)details.push(t('ממצא שלא נפתר: ',"Unresolved finding: ")+display(unit.unresolved));
  return (findings.length?t('נקודות לבדיקה: ',"Points to check: ")+findings.map(f=>(labels[f.type]||t('דורש בדיקה',"Needs review"))+(f.source_token?' ('+f.source_token+')':'')).join(' · '):'')+review+
    (details.length?'\n\n'+details.join('\n\n'):'');
}
async function saveEdit(showMessage=true){
  $('save-edit').disabled=true;
  try{currentJob=await request('/document-review',{job_id:currentJob.job_id,unit_index:unitIndex,target_text:$('review-target').value,expected_revision:currentJob.revision});
    renderReview();
    manualEdit=true;renderResultSummary();
    if(showMessage){reviewSaved=true;$('review-message').textContent=t('השינויים נשמרו. ההורדה כוללת את הגרסה המעודכנת.','Changes saved. The download includes the updated version.')}return true;
  }catch(error){srvText($('review-message'),error.message);return false}finally{$('save-edit').disabled=false}
}
async function download(){
  if(dirty()&&!await saveEdit())return;
  catReact('download');
  $('download-pdf').disabled=true;
  try{const payload={job_id:currentJob.job_id,format:sourceExt()};
    if(sourceExt()==='pdf'&&$('font-after').value)payload.font_id=$('font-after').value;
    const blob=await request('/document-download',payload,true);
    const url=URL.createObjectURL(blob),link=document.createElement('a');link.href=url;link.download=currentJob.filename.replace(/\.[^.]+$/,'')+'.he.'+sourceExt();
    document.body.append(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(url),30000);
  }catch(error){resultError=error.message;renderResultSummary()}finally{$('download-pdf').disabled=false}
}
// ---- library: all completed translations ----
let libraryReturn='start-panel',libraryCounter=0;
function visiblePanel(){return ['start-panel','processing-panel','result-panel','library-panel'].find(id=>!$(id).hidden)||'start-panel'}
function libraryDate(seconds){
  const date=new Date(Number(seconds)*1000);if(!Number.isFinite(date.getTime()))return'';
  try{return date.toLocaleString(t('he-IL','en-US'),{dateStyle:'medium',timeStyle:'short'})}catch(_){return date.toLocaleString()}
}
function libraryStem(filename){return String(filename||'document').replace(/\.[^.]+$/,'')}
function libraryFontOptions(selected){
  const fonts=pdfFonts.filter(f=>f.available);
  const chosen=fonts.some(f=>f.id===selected)?selected:'';
  return t('<option value="">גופן ברירת המחדל</option>',"<option value=\"\">Default font</option>")+fonts.map(f=>`<option value="${esc(f.id)}"${f.id===chosen?' selected':''}>${esc(f.name)}</option>`).join('');
}
function renderLibrary(documents){
  const list=$('library-list');list.replaceChildren();
  $('library-empty').hidden=documents.length>0;
  documents.forEach((doc,index)=>{
    const kind=doc.source_kind==='epub'?'epub':'pdf',detailId='library-detail-'+index;
    const item=document.createElement('li');item.className='library-item';item.dataset.jobId=doc.job_id;
    item.dataset.date=doc.completed_at||'';item.dataset.size=doc.unit_count||0;
    const fontField=kind==='pdf'?`<div class="field library-font"><label for="library-font-${index}">${t(`גופן להורדה`,`Download font`)}</label><select id="library-font-${index}" class="library-font-select">${libraryFontOptions(doc.font_id)}</select></div>`:'';
    item.innerHTML=`<button type="button" class="library-entry" aria-expanded="false" aria-controls="${detailId}">
      <span class="library-kind" data-kind="${kind}">${kind.toUpperCase()}</span>
      <span class="library-entry-text"><strong dir="auto">${esc(doc.filename)}</strong><span class="library-meta">${esc(libraryDate(doc.completed_at))}${doc.unit_count!=null?' · '+esc(doc.unit_count)+t(' מקטעים'," segments"):''}</span>${driveBadge(doc.job_id)}</span>
      <span class="chevron" aria-hidden="true">⌄</span></button>
      <div id="${detailId}" class="library-detail" hidden>${fontField}
      <div class="library-actions"><button type="button" class="primary-button library-download" data-format="${kind}">${t(`הורדת ${kind.toUpperCase()}`,`Download ${kind.toUpperCase()}`)} <span aria-hidden="true">↓</span></button>
      <button type="button" class="secondary-button library-download" data-format="html">${t('הורדת HTML','Download HTML')} <span aria-hidden="true">↓</span></button>
      <button type="button" class="text-button library-open">${t('פתיחה','Open')} <span aria-hidden="true">${t('←','→')}</span></button>
      <button type="button" class="text-button library-delete">${t('מחיקה','Delete')}</button>
      <button type="button" class="text-button library-learning">${t('העבר ללמידת שפה','Send to language learning')} <span aria-hidden="true">${t('←','→')}</span></button></div>
      <p class="message library-error" role="alert" hidden></p></div>`;
    const entry=item.querySelector('.library-entry'),detail=item.querySelector('.library-detail');
    entry.onclick=()=>{const open=entry.getAttribute('aria-expanded')!=='true';entry.setAttribute('aria-expanded',String(open));detail.hidden=!open;item.classList.toggle('open',open)};
    item.querySelectorAll('.library-download').forEach(button=>button.onclick=()=>libraryDownload(doc,button,item));
    item.querySelector('.library-open').onclick=()=>libraryOpen(doc);
    item.querySelector('.library-delete').onclick=()=>libraryDelete(doc,item,false);
    item.querySelector('.library-learning').onclick=()=>openLearningWindow(doc,item.querySelector('.library-error'));
    list.append(item);
  });
  const driveOnly=renderDriveOnly(list,documents);
  $('library-empty').hidden=documents.length>0||driveOnly>0;
  applyAutoDirs();window.libraryShelf?.build();
}
const IN_PROGRESS_STATUS={failed:'נעצר',paused:'מושהה',interrupted:'הופסק',waiting:'בתור',queued:'ממתין',reading:'קורא',translating:'מתרגם כעת',reviewing:'בבדיקה',rebuilding:'בונה את הקובץ'};
function renderInProgress(documents){
  const list=$('library-list');list.replaceChildren();
  $('library-empty').hidden=documents.length>0;
  documents.forEach((doc,index)=>{
    const kind=doc.source_kind==='epub'?'epub':'pdf',detailId='library-detail-'+index;
    const item=document.createElement('li');item.className='library-item in-progress';item.dataset.jobId=doc.job_id;
    item.dataset.date=doc.updated_at||'';item.dataset.size=doc.total_units||0;item.dataset.progress=doc.total_units?Math.round(100*doc.translated_units/doc.total_units):0;
    const parts=[(LANG==='en'?IN_PROGRESS_EN:IN_PROGRESS_STATUS)[doc.status]||doc.status];
    if(doc.queue_position)parts[0]+=t(' (מקום '," (place ")+doc.queue_position+')';
    if(doc.total_chapters)parts.push(t('פרק ',"Chapter ")+doc.completed_chapters+t(' מתוך '," of ")+doc.total_chapters);
    if(doc.total_units)parts.push(doc.translated_units+t(' מתוך '," of ")+doc.total_units+t(' מקטעים'," segments"));
    if(doc.spent_usd!=null)parts.push('$'+Number(doc.spent_usd).toFixed(4)+(doc.budget_usd?t(' מתוך $'," of $")+Number(doc.budget_usd).toFixed(2):''));
    const notice=doc.blocker?`<p class="library-blocker">${esc(serverText(doc.blocker.message))}</p>`:(doc.error?`<p class="library-blocker">${esc(serverText(doc.error))}</p>`:'');
    const fontField=kind==='pdf'&&doc.formats.length?`<div class="field library-font"><label for="library-font-${index}">${t(`גופן להורדה`,`Download font`)}</label><select id="library-font-${index}" class="library-font-select">${libraryFontOptions(null)}</select></div>`:'';
    const downloads=doc.formats.length?`<button type="button" class="secondary-button library-download" data-format="${kind}" data-partial="1">${t(`הורדה חלקית ${kind.toUpperCase()}`,`Partial download ${kind.toUpperCase()}`)} <span aria-hidden="true">↓</span></button>
      <button type="button" class="secondary-button library-download" data-format="html" data-partial="1">${t('HTML חלקי','Partial HTML')} <span aria-hidden="true">↓</span></button>`:'';
    item.innerHTML=`<button type="button" class="library-entry" aria-expanded="false" aria-controls="${detailId}">
      <span class="library-kind" data-kind="${kind}">${kind.toUpperCase()}</span>
      <span class="library-entry-text"><strong dir="auto">${esc(doc.filename)}</strong><span class="library-meta">${esc(libraryDate(doc.updated_at))} · ${esc(parts.join(' · '))}</span>${doc.blocker?t('<span class="library-flag">נדרשת החלטה</span>',"<span class=\"library-flag\">Decision required</span>"):''}</span>
      <span class="chevron" aria-hidden="true">⌄</span></button>
      <div id="${detailId}" class="library-detail" hidden>${notice}${fontField}
      <div class="library-actions"><button type="button" class="primary-button library-open">${doc.blocker?t('פתיחה והחלטה','Open and decide'):t('פתיחה והמשך','Open and continue')} <span aria-hidden="true">${t('←','→')}</span></button>${downloads}
      <button type="button" class="text-button library-delete">${t('מחיקה','Delete')}</button></div>
      ${doc.formats.length?t('<p class="library-partial-note">בהורדה חלקית, מה שעדיין לא תורגם נשאר בשפת המקור.</p>',"<p class=\"library-partial-note\">In a partial download, whatever has not been translated yet stays in the source language.</p>"):''}
      <p class="message library-error" role="alert" hidden></p></div>`;
    const entry=item.querySelector('.library-entry'),detail=item.querySelector('.library-detail');
    entry.onclick=()=>{const open=entry.getAttribute('aria-expanded')!=='true';entry.setAttribute('aria-expanded',String(open));detail.hidden=!open;item.classList.toggle('open',open)};
    item.querySelectorAll('.library-download').forEach(button=>button.onclick=()=>libraryDownload(doc,button,item));
    item.querySelector('.library-open').onclick=()=>libraryOpen(doc);
    item.querySelector('.library-delete').onclick=()=>libraryDelete(doc,item,true);
    list.append(item);
  });
  applyAutoDirs();window.libraryShelf?.build();
}
async function libraryDelete(doc,item,inProgress){
  const spent=inProgress&&doc.spent_usd?t(' העבודה שכבר שולמה ($'," The work already paid for ($")+Number(doc.spent_usd).toFixed(4)+t(') תאבד.',") will be lost."):'';
  if(!confirm(t('למחוק לצמיתות את "',"Permanently delete \"")+doc.filename+t('"? יימחקו התרגום, ההעתק של קובץ המקור, מחברת הספר ויומן העלויות שלו.',"\"? The translation, the copy of the source file, the book notebook and its cost log will be deleted.")+spent+t(' אי אפשר לבטל את המחיקה.'," This cannot be undone.")))return;
  const error=item.querySelector('.library-error');error.hidden=true;
  item.querySelectorAll('button,select').forEach(control=>control.disabled=true);
  try{await request('/document-delete',{job_id:doc.job_id,confirm:true});
    try{if(localStorage.getItem('document-last-job')===doc.job_id)forget('document-last-job')}catch(_){}
    if(currentJob?.job_id===doc.job_id)currentJob=null;
    loadLibrary();catReact('delete');
  }catch(caught){srvText(error,caught.message);error.hidden=false;item.querySelectorAll('button,select').forEach(control=>control.disabled=false)}
}
let libraryTab='done';
function setLibraryTab(tab){
  libraryTab=tab;
  $('library-tab-done').setAttribute('aria-selected',String(tab==='done'));
  $('library-tab-progress').setAttribute('aria-selected',String(tab==='progress'));
  libraryTexts();
  loadLibrary();
}
function libraryTexts(){
  const tab=libraryTab;
  $('library-intro').textContent=tab==='done'?t('כל המסמכים שתרגומם הושלם ונשמר במחשב שלכם. לחצו על מסמך כדי להוריד אותו.',"All documents whose translation is complete and saved on your computer. Click a document to download it."):
    t('תרגומים שעדיין לא הושלמו: אפשר להמשיך אותם, להחליט מה לעשות כשהם נעצרו, ולהוריד את מה שכבר תורגם.',"Translations not yet complete: you can continue them, decide what to do when they stopped, and download what has been translated so far.");
  $('library-empty').textContent=tab==='done'?t('עדיין אין בספרייה תרגומים שהושלמו. מסמך שתרגומו יושלם יופיע כאן.',"There are no completed translations in the library yet. A document whose translation completes will appear here."):t('אין כרגע תרגומים בתהליך עבודה.',"There are no translations in progress right now.");
}
async function loadLibrary(){
  const id=++libraryCounter,tab=libraryTab;
  $('library-message').hidden=true;$('library-empty').hidden=true;$('library-list').replaceChildren();
  $('library-status').textContent=t('טוען את הספרייה…',"Loading the library…");
  try{const result=await request(tab==='done'?'/document-library':'/document-in-progress',{});if(id!==libraryCounter)return;
    $('library-status').textContent='';const documents=Array.isArray(result.documents)?result.documents:[];libraryData={tab,documents};
    (tab==='done'?renderLibrary:renderInProgress)(documents);
    if(tab==='done')loadRemoteBooks(id);
  }catch(error){if(id!==libraryCounter)return;$('library-status').textContent='';srvText($('library-message'),error.message);$('library-message').hidden=false}
}
function openLibrary(){
  const current=visiblePanel();
  if(current==='library-panel'){loadLibrary();return}
  if(current==='result-panel'&&!confirmDiscard())return;
  libraryReturn=current;stopPolling();
  show('library-panel');window.scrollTo({top:0,behavior:'auto'});$('library-title').focus?.();loadLibrary();
}
function closeLibrary(){
  if(libraryReturn==='processing-panel'&&currentJob?.job_id){show('processing-panel');poll(currentJob.job_id);return}
  if(libraryReturn==='result-panel'&&currentJob){show('result-panel');return}
  if(libraryReturn!=='start-panel')setBusy(false); // its document was deleted in the library
  show('start-panel');
}
async function libraryDownload(doc,button,item){
  const format=button.dataset.format,error=item.querySelector('.library-error'),select=item.querySelector('.library-font-select');
  error.hidden=true;button.disabled=true;
  try{const payload={job_id:doc.job_id,format},partial=button.dataset.partial==='1';
    if(partial)payload.partial=true;
    if(format!=='epub'&&select&&select.value)payload.font_id=select.value;
    const blob=await request('/document-download',payload,true);
    const url=URL.createObjectURL(blob),link=document.createElement('a');link.href=url;link.download=libraryStem(doc.filename)+(partial?'.he.partial.':'.he.')+format;
    document.body.append(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(url),30000);
  }catch(caught){srvText(error,caught.message);error.hidden=false}finally{button.disabled=false}
}
function openLearningWindow(doc,errorNode){
  errorNode.hidden=true;
  const target='/learning?job_id='+encodeURIComponent(doc.job_id);
  const win=window.open(target,'scholarly-learning');
  if(!win){errorNode.innerHTML='';const link=document.createElement('a');link.href=target;link.target='scholarly-learning';link.rel='noopener';
    link.className='text-button';link.textContent=t('פתיחת למידת שפה בחלון חדש',"Open language learning in a new window");errorNode.append(link);errorNode.hidden=false;return}
  win.focus?.();
}
function libraryOpen(doc){
  remember('document-last-job',doc.job_id);
  currentJob={job_id:doc.job_id,filename:doc.filename,status:'queued',stage_label:'',total_units:0,completed_units:0};
  $('review-panel').hidden=true;setBusy(true);show('processing-panel');renderProcessing();poll(doc.job_id);
}
async function sample(){
  if(busy)return;setBusy(true);message('');
  try{const file=await request('/document-sample');$('model').value='auto';setUploaded(file);setBusy(false);await translate();}
  catch(error){message(error.message);setBusy(false)}
}
function renderRecent(){if(recentName)$('recent-button').textContent=t('חזרה ל־','Back to ')+recentName}
function populateFontSelects(){
  const options=pdfFonts.map(f=>`<option value="${f.id}" ${f.available?'':'disabled'}>${f.name}${f.available?'':t(' (לא זמין)'," (unavailable)")}</option>`).join('');
  $('font-before').innerHTML=options;$('font-after').innerHTML=t('<option value="">ללא שינוי</option>',"<option value=\"\">No change</option>")+options;
}
async function initialize(){
  for(const [key,id] of Object.entries({profile:'profile',quality:'quality',language:'language',budget_usd:'budget',model:'model',target_language:'target-language'})){
    $(id).value=key==='target_language'?targetWanted:preferences[key]??'';if($(id).value===''&&defaults[key]!=null)$(id).value=defaults[key];
    $(id).addEventListener('change',()=>{if(id==='model'&&isReal())$('quality').value='checked';if(id==='target-language')targetWanted=$(id).value;updateSettings();schedulePreview();renderConnection()});
  }
  $('overlap-chapters').checked=preferences.overlap_chapters===true;
  $('overlap-chapters').addEventListener('change',()=>{updateSettings();schedulePreview()});
  $('meaning-review').checked=preferences.meaning_review===true;
  $('meaning-review').addEventListener('change',()=>{updateSettings();schedulePreview()});
  initRoleUI();
  updateSettings();
  try{const config=await request('/document-config');modelConfigAvailable=config.model_config_available;
    modelCatalog=config.model_catalog||[];pdfFonts=config.pdf_fonts||[];keyProvidersAvailable=config.key_providers_available||{};
    keyProvidersSaved=config.key_providers_saved||{};keyProvidersExternal=config.key_providers_external||{};keyRememberSupported=!!config.key_remember_supported;
    {let pref=null;try{pref=localStorage.getItem('remember-keys')}catch(_){}setRememberChecked(pref?pref==='1':Object.keys(keyProvidersSaved).length>0)}
    renderKeyControls();refreshOpenAI();
    if(modelConfigAvailable){const option=document.createElement('option');option.value='server';option.textContent=t('תצורת המודלים שהוגדרה בשרת',"Model configuration set on the server");$('model').append(option)}
    populateFontSelects();initRoleUI();applyDefaultRoles();renderKeyFields();renderConnection();updateSettings();
  }catch(error){message(error.message)}
  let last;try{last=localStorage.getItem('document-last-job')}catch(_){}
  if(last){setBusy(true);show('processing-panel');currentJob={filename:'המסמך האחרון',placeholder:true,status:'queued',stage_label:'',total_units:0,completed_units:0};renderProcessing();await poll(last)}
  else{try{const result=await request('/document-recent');if(result.job){$('recent-button').hidden=false;recentName=result.job.filename;renderRecent();
    $('recent-button').onclick=()=>{remember('document-last-job',result.job.job_id);setBusy(true);show('processing-panel');poll(result.job.job_id)}}}catch(_){}}
}
$('drop-zone').onclick=()=>{if(!busy)$('document-file').click()};
$('drop-zone').onkeydown=event=>{if(event.key==='Enter'||event.key===' '){event.preventDefault();if(!busy)$('document-file').click()}};
// Cleared at once, so choosing the same file again after a failure is still a change.
$('document-file').onchange=()=>{const files=[...$('document-file').files];$('document-file').value='';uploadFiles(files)};
for(const kind of ['dragenter','dragover'])$('drop-zone').addEventListener(kind,event=>{event.preventDefault();$('drop-zone').classList.add('dragging')});
for(const kind of ['dragleave','drop'])$('drop-zone').addEventListener(kind,event=>{event.preventDefault();$('drop-zone').classList.remove('dragging');if(kind==='drop')uploadFiles(event.dataTransfer.files)});
$('translation-form').onsubmit=translate;$('connection-button').onclick=showConnection;
$('close-connection').onclick=()=>$('connection-dialog').close();
$('close-connection-ok').onclick=()=>$('connection-dialog').close();
$('save-terms').onclick=saveTerms;$('user-terms').oninput=()=>{termsDirty=true;const el=$('terms-status');delete el.dataset.raw;el.textContent=t('לא נשמר',"Not saved")};
$('sample-button').onclick=sample;$('download-pdf').onclick=download;$('download-notebook').onclick=downloadNotebook;
$('save-keys').onclick=saveKeys;$('access-open-keys').onclick=showKeyDialog;$('access-open-profile').onclick=()=>{const b=document.querySelector('.pf-button');if(b)b.click()};$('pause-button').onclick=pauseJob;$('resume-button').onclick=resumeJob;$('recheck-button').onclick=recheckReviews;$('cross-review-button').onclick=prepareCrossReview;$('result-cross-review-button').onclick=prepareCrossReviewFromResult;$('suggestions-button').onclick=()=>prepareSuggestions(false);$('result-suggestions-button').onclick=()=>prepareSuggestions(true);
$('resume-open-keys').onclick=showKeyDialog;$('forget-keys').onclick=forgetSavedKeys;$('key-indicator').onclick=showKeyDialog;
$('close-key-dialog').onclick=()=>$('key-dialog').close();
$('close-term-dialog').onclick=()=>$('term-dialog').close();$('term-check').onclick=checkTerm;$('term-apply').onclick=applyTerm;$('term-source').oninput=$('term-target').oninput=resetTermPlan;$('processing-term-button').onclick=$('result-term-button').onclick=()=>openTermDialog();
for(const id of ['remember-keys'])$(id).onchange=event=>{setRememberChecked(event.target.checked);remember('remember-keys',event.target.checked?'1':'0')};
$('library-button').onclick=openLibrary;$('library-start-button').onclick=openLibrary;$('library-back').onclick=closeLibrary;
$('library-tab-done').onclick=()=>setLibraryTab('done');$('library-tab-progress').onclick=()=>setLibraryTab('progress');
$('font-before').addEventListener('change',schedulePreview);
$('ocr-review').addEventListener('change',schedulePreview);
$('review-button').onclick=()=>{if($('review-panel').hidden){$('review-panel').hidden=false;renderReview();$('review-panel').scrollIntoView({behavior:'smooth',block:'start'})}else if(confirmDiscard())$('review-panel').hidden=true};
$('close-review').onclick=()=>{if(confirmDiscard())$('review-panel').hidden=true};
$('unit-select').onchange=()=>{if(confirmDiscard()){unitIndex=Number($('unit-select').value);renderReview()}else $('unit-select').value=unitIndex};
$('save-edit').onclick=()=>saveEdit();
$('new-document').onclick=$('processing-new-document').onclick=()=>{if(!confirmDiscard())return;stopPolling();forget('document-last-job');currentJob=null;uploaded=null;$('document-file').value='';$('review-panel').hidden=true;show('start-panel');setUploaded(null);setBusy(false);message('');window.scrollTo({top:0,behavior:'smooth'})};
// ---- Google account + Drive library (hidden entirely when unavailable) ----
let accountState={available:false,signed_in:false},remoteBooks=null,accountTimer=null,signInWaitUntil=0,lastSyncState='idle';
function syncErrorText(code){
  if(code==='quota')return t('אחסון Google Drive מלא','Google Drive storage is full');
  if(code==='network')return t('אין חיבור ל־Google Drive כרגע','Google Drive is not reachable right now');
  if(code==='drive')return t('הסנכרון מול Google Drive נכשל','Syncing with Google Drive failed');
  if(code==='upload_failed')return t('חלק מהספרים לא הועלו','Some books could not be uploaded');
  return t('הסנכרון נכשל','Syncing failed');
}
function needsReSignIn(){return !!(accountState.signed_in&&accountState.sync&&accountState.sync.state==='signed_out')}
function syncLine(){
  const sync=accountState.sync||{};
  if(sync.state==='running')return t('מסנכרן…','Syncing…');
  if(sync.state==='signed_out')return t('ההתחברות פגה — התחברו שוב','Sign-in expired — sign in again');
  if(sync.state==='error')return syncErrorText(sync.last_error);
  if(sync.last_sync_at)return t('סונכרן לאחרונה: ','Last synced: ')+libraryDate(sync.last_sync_at);
  return t('עדיין לא סונכרן','Not synced yet');
}
function closeAccountMenu(focusButton){
  const menu=$('account-menu');if(menu.hidden)return;
  menu.hidden=true;$('account-button').setAttribute('aria-expanded','false');if(focusButton)$('account-button').focus();
}
function renderAccount(){
  const area=$('account-area');
  if(!accountState.available){area.hidden=true;return}
  area.hidden=false;
  const signedIn=!!accountState.signed_in,again=needsReSignIn();
  $('sign-in-button').hidden=signedIn&&!again;
  $('sign-in-button').textContent=again?t('התחברות מחדש','Sign in again'):t('התחברות עם Google','Sign in with Google');
  $('account-button').hidden=!signedIn;
  if(!signedIn){closeAccountMenu(false);return}
  const label=(accountState.name||accountState.email||'?').trim();
  $('account-initial').textContent=(label.charAt(0)||'?').toUpperCase();
  $('account-email').textContent=accountState.email||accountState.name||'';
  $('account-sync-line').textContent=syncLine();
  $('account-sync-now').disabled=!!(accountState.sync&&accountState.sync.state==='running');
}
async function refreshAccount(){
  try{accountState=await request('/account')}catch(_){return}
  renderAccount();
  const sync=accountState.sync||{},running=sync.state==='running';
  clearTimeout(accountTimer);
  if(accountState.signed_in)signInWaitUntil=0;
  if(running||signInWaitUntil>Date.now())accountTimer=setTimeout(refreshAccount,2000);
  if(lastSyncState==='running'&&!running&&accountState.signed_in)reloadRemoteIfLibraryOpen();
  lastSyncState=sync.state||'idle';
  if(!accountState.signed_in)remoteBooks=null;
}
async function accountSignIn(){
  const button=$('sign-in-button');button.disabled=true;
  try{await request('/account/sign-in');signInWaitUntil=Date.now()+600000;refreshAccount()}
  catch(error){message(error.message)}
  finally{button.disabled=false}
}
async function accountSyncNow(){
  try{const result=await request('/account/sync');accountState={...accountState,sync:result.sync};renderAccount();refreshAccount()}
  catch(error){$('account-sync-line').textContent=serverText(error.message)}
}
async function accountSignOut(){
  closeAccountMenu(true);
  try{await request('/account/sign-out')}catch(_){}
  remoteBooks=null;await refreshAccount();
  if(visiblePanel()==='library-panel')loadLibrary();
}
function toggleAccountMenu(){
  const menu=$('account-menu'),open=menu.hidden;
  menu.hidden=!open;$('account-button').setAttribute('aria-expanded',String(open));
  if(open){renderAccount();refreshAccount();$('account-sync-now').focus()}
}
function driveBadge(jobId){
  return remoteBooks&&remoteBooks.some(b=>b.job_id===jobId)?`<span class="drive-badge">${esc(t('ב־Drive','In Drive'))}</span>`:'';
}
function renderDriveOnly(list,documents){
  if(!remoteBooks)return 0;
  const local=new Set(documents.map(d=>d.job_id)),only=remoteBooks.filter(b=>!local.has(b.job_id));
  only.forEach((book,index)=>{
    const kind=/\.epub$/i.test(book.filename||'')?'epub':'pdf',detailId='library-drive-detail-'+index;
    const item=document.createElement('li');item.className='library-item drive-only';item.dataset.jobId=book.job_id;item.dataset.date=book.completed_at||'';
    item.innerHTML=`<button type="button" class="library-entry" aria-expanded="false" aria-controls="${detailId}">
      <span class="library-kind" data-kind="${kind}">${kind.toUpperCase()}</span>
      <span class="library-entry-text"><strong dir="auto">${esc(book.filename||book.job_id)}</strong><span class="library-meta">${esc(libraryDate(book.completed_at))}</span><span class="drive-badge">${esc(t('רק ב־Drive','Drive only'))}</span></span>
      <span class="chevron" aria-hidden="true">⌄</span></button>
      <div id="${detailId}" class="library-detail" hidden>
      <div class="library-actions"><button type="button" class="primary-button library-restore">${t('שחזור למחשב הזה','Restore to this computer')}</button></div>
      <p class="message library-error" role="alert" hidden></p></div>`;
    const entry=item.querySelector('.library-entry'),detail=item.querySelector('.library-detail');
    entry.onclick=()=>{const open=entry.getAttribute('aria-expanded')!=='true';entry.setAttribute('aria-expanded',String(open));detail.hidden=!open;item.classList.toggle('open',open)};
    item.querySelector('.library-restore').onclick=event=>restoreRemote(book,event.currentTarget,item);
    list.append(item);
  });
  return only.length;
}
async function restoreRemote(book,button,item){
  const error=item.querySelector('.library-error');error.hidden=true;button.disabled=true;
  try{await request('/account/restore',{job_id:book.job_id});loadLibrary()}
  catch(caught){srvText(error,caught.message);error.hidden=false;button.disabled=false}
}
async function loadRemoteBooks(libraryId){
  const note=$('library-remote-message');note.hidden=true;
  if(!accountState.signed_in){remoteBooks=null;return}
  try{
    const result=await request('/account/remote-library',{});
    if(libraryId!==libraryCounter||libraryTab!=='done')return;
    remoteBooks=Array.isArray(result.books)?result.books:[];
    if(libraryData&&libraryData.tab==='done')renderLibrary(libraryData.documents);
  }catch(error){
    if(libraryId!==libraryCounter)return;
    srvText(note,error.message);note.hidden=false;
    if(error.status===401)refreshAccount();
  }
}
function reloadRemoteIfLibraryOpen(){
  if(visiblePanel()==='library-panel'&&libraryTab==='done')loadRemoteBooks(libraryCounter);
}
$('sign-in-button').onclick=accountSignIn;
$('account-button').onclick=toggleAccountMenu;
$('account-sync-now').onclick=accountSyncNow;
$('account-sign-out').onclick=accountSignOut;
document.addEventListener('click',event=>{if(!$('account-area').contains(event.target))closeAccountMenu(false)});
document.addEventListener('keydown',event=>{if(event.key==='Escape'&&!$('account-menu').hidden){event.preventDefault();closeAccountMenu(true)}});
setInterval(()=>{if(accountState.signed_in&&!document.hidden)refreshAccount()},30000);
// ---- quiet update notice + automatic-update setting (hidden when no status) ----
let updateStatus=null;
function updateNotes(status){
  const he=status.updated_notes_he||'',en=status.updated_notes_en||'';
  return LANG==='en'?(en||he):(he||en);
}
function renderUpdateNotice(){
  const status=updateStatus,box=$('update-notice');
  if(!status||!status.updated_to){box.hidden=true;return}
  let seen=null;try{seen=localStorage.getItem('update-seen')}catch(_){}
  if(seen===status.updated_to){box.hidden=true;return}
  const listed=whatsNew.some(entry=>entry.version===status.updated_to),notes=listed?'':updateNotes(status);
  $('update-notice-more').hidden=!listed;
  $('update-notice-text').textContent=t('עודכן לגרסה ','Updated to version ')+status.updated_to+(notes?' — '+notes:'');
  box.hidden=false;
}
function renderUpdateState(){
  const status=updateStatus,line=$('update-ready');if(!status)return;
  const waiting=!status.staged&&!status.last_error&&status.available&&status.available!==status.current;
  line.textContent=status.staged?t('עדכון מוכן — הוא יופעל בפעם הבאה שתפתחו את היישום.','An update is ready — it will be applied the next time you open the app.'):
    waiting?t('גרסה ','Version ')+status.available+(status.auto_update===false?t(' זמינה. סמנו עדכונים אוטומטיים כדי לקבל אותה.',' is available. Turn on automatic updates to get it.'):t(' זמינה ותורד ברקע.',' is available and will download in the background.')):
    status.last_error?t('בדיקת העדכון האחרונה לא הושלמה.','The last update check did not complete.'):'';
  line.title=waiting?(LANG==='en'?status.notes_en||status.notes_he:status.notes_he||status.notes_en)||'':status.staged?'':status.last_error||'';
  line.hidden=!line.textContent;
}
async function initUpdates(){
  try{updateStatus=(await request('/update-status')).status||null}catch(_){return}
  if(!updateStatus)return;
  $('update-settings').hidden=false;
  $('auto-update').checked=updateStatus.auto_update!==false;
  renderUpdateState();
  renderUpdateNotice();
}
// ---- what's new: a line on the start screen and a window with the notes of every version ----
let whatsNew=[];
function renderWhatsNew(){
  const [latest]=whatsNew;$('whats-new-button').hidden=!latest;if(!latest)return;
  let seen=null;try{seen=localStorage.getItem('whats-new-seen')}catch(_){}
  $('whats-new-button').classList.toggle('unread',seen!==latest.version);
  $('whats-new-version').textContent=t('מה חדש בגרסה ',"What's new in version ")+latest.version;
  const first=(LANG==='en'?latest.en:latest.he)[0];$('whats-new-first').textContent=first.slice(0,first.indexOf(':'));
  $('whats-new-list').replaceChildren(...whatsNew.map(entry=>{
    const box=document.createElement('section'),title=document.createElement('h3'),list=document.createElement('ul');
    title.textContent=t('גרסה ','Version ')+entry.version;
    for(const note of LANG==='en'?entry.en:entry.he){const item=document.createElement('li');item.textContent=note;list.append(item)}
    box.append(title,list);return box}));
}
function openWhatsNew(){
  remember('whats-new-seen',whatsNew[0].version);renderWhatsNew();
  if(!$('whats-new-dialog').open)$('whats-new-dialog').showModal();
}
async function initWhatsNew(){
  try{whatsNew=await (await fetch('/whats_new.json')).json()}catch(_){return}
  renderWhatsNew();renderUpdateNotice();
}
$('whats-new-button').onclick=openWhatsNew;$('close-whats-new').onclick=()=>$('whats-new-dialog').close();
$('update-notice-more').onclick=()=>{$('update-notice-close').onclick();openWhatsNew()};
$('update-notice-close').onclick=()=>{if(updateStatus&&updateStatus.updated_to)remember('update-seen',updateStatus.updated_to);$('update-notice').hidden=true};
$('auto-update').onchange=async event=>{
  const want=event.target.checked;
  try{await request('/update-settings',{auto_update:want});await initUpdates()}catch(_){event.target.checked=!want}
};
// ---- language switch ----
const origText=new WeakMap();
function applyStatic(){
  const attrs=[['data-i18n',null],['data-i18n-aria','aria-label'],['data-i18n-ph','placeholder']];
  for(const [data,attr] of attrs){
    document.querySelectorAll('['+data+']').forEach(el=>{
      let saved=origText.get(el);if(!saved){saved={};origText.set(el,saved)}
      const slot=attr||'html';
      if(!(slot in saved)){if(LANG!=='en')return;saved[slot]=attr?el.getAttribute(attr):el.innerHTML}
      const value=LANG==='en'?EN[el.getAttribute(data)]:saved[slot];
      if(value===undefined)return;
      if(attr)el.setAttribute(attr,value);else el.innerHTML=value;
    });
  }
}
const FREE_SEL='#processing-detail,#form-message,#result-notice,#decision-message,#decision-error,#recheck-error,#cross-review-error,#result-cross-review-error,#suggestions-error,#result-suggestions-error,#library-message,#library-remote-message,#review-findings,#key-message,#resume-key-message,#key-dialog-message,.library-blocker,.library-error,#decision-options label,#decision-options button:not(.decision-confirm)';
function applyAutoDirs(){
  document.querySelectorAll(FREE_SEL).forEach(el=>{if(LANG==='en')el.setAttribute('dir','auto');else el.removeAttribute('dir')});
}
function applyBase(){
  const root=document.documentElement;
  root.lang=LANG;root.dir=LANG==='en'?'ltr':'rtl';
  document.title=t('תרגום מסמכים לעברית','Document translation to English');
  const button=$('language-button');button.textContent=t('English','עברית');button.lang=t('en','he');
  const arrow=document.querySelector('#translate-button>span[aria-hidden="true"]');if(arrow)arrow.textContent=t('←','→');
  applyStatic();applyAutoDirs();renderConnection();
}
function keptKeyInputs(){const kept={};document.querySelectorAll('.key-input').forEach(i=>{if(i.value)kept[i.className+':'+i.dataset.provider]=i.value});return kept}
function restoreKeyInputs(kept){document.querySelectorAll('.key-input').forEach(i=>{const v=kept[i.className+':'+i.dataset.provider];if(v)i.value=v})}
function setLanguage(next){
  if(next===LANG)return;
  LANG=next;remember('ui-language',next);targetWanted=next==='en'?'en':'he';
  setTimeout(()=>catReact(next==='en'?'lang-en':'lang-he'),50);
  const kept=keptKeyInputs(),beforeFont=$('font-before').value,afterFont=$('font-after').value;
  applyBase();
  document.querySelectorAll('.role-select option[data-cat]').forEach(option=>{
    const model=modelCatalog.find(m=>m.provider+':'+m.model===option.value);if(model)option.textContent=catalogLabel(model)});
  ['translator','semantic_reviewer','chapter_qa'].forEach(renderReasoning);
  const serverOption=$('model').querySelector('option[value="server"]');
  if(serverOption)serverOption.textContent=t('תצורת המודלים שהוגדרה בשרת','Model configuration set on the server');
  if(pdfFonts.length){populateFontSelects();$('font-before').value=beforeFont;$('font-after').value=afterFont}
  updateSettings();renderConnection();renderRecent();libraryTexts();renderOpenAI();
  document.querySelectorAll('.decision-confirm').forEach(b=>b.textContent=t('אישור והמשך','Confirm and continue'));
  if(previewView&&!$('preview-card').hidden)previewView();
  const panel=visiblePanel();
  if(panel==='processing-panel'&&currentJob)renderProcessing();
  else if(panel==='result-panel'&&currentJob&&currentJob.settings){
    renderResultSummary();
    if(!$('review-panel').hidden&&currentJob.units&&currentJob.units[unitIndex]){
      renderReviewLabels(currentJob.units[unitIndex]);
      if(reviewSaved)$('review-message').textContent=t('השינויים נשמרו. ההורדה כוללת את הגרסה המעודכנת.','Changes saved. The download includes the updated version.');
    }
  } else if(panel==='library-panel'&&libraryData){
    const open=[...document.querySelectorAll('.library-item.open')].map(i=>i.dataset.jobId);
    const fonts={};document.querySelectorAll('.library-item').forEach(i=>{const s=i.querySelector('.library-font-select');if(s)fonts[i.dataset.jobId]=s.value});
    (libraryData.tab==='done'?renderLibrary:renderInProgress)(libraryData.documents);
    document.querySelectorAll('.library-item').forEach(i=>{
      const s=i.querySelector('.library-font-select');if(s&&fonts[i.dataset.jobId]!==undefined)s.value=fonts[i.dataset.jobId];
      if(open.includes(i.dataset.jobId))i.querySelector('.library-entry').click()});
  }
  renderKeyFields();restoreKeyInputs(kept);
  renderAccount();renderUpdateNotice();renderUpdateState();renderWhatsNew();
  retranslateRaw();applyAutoDirs();
}
$('language-button').onclick=()=>setLanguage(LANG==='en'?'he':'en');
applyBase();
refreshAccount();initUpdates();initWhatsNew();
initialize();
