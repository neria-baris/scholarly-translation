"""Book name table (``name-table@1``): one binding Hebrew form per name.

Pure, deterministic, no I/O (beyond reading the prompt asset) and no provider
calls. A model builds the table before translation (and the notebook keeper
adds names later); this module only extracts candidates for that prompt,
validates and bounds what the model returns (never raises on model output
except ``parse_prepass_response`` when nothing usable came back), merges
add-only and renders a table excerpt. It never checks a translation.
"""
from __future__ import annotations

import copy
import functools
import re
import unicodedata
from pathlib import Path

from ..core import target_languages
from ..core.target_languages import localize

SCHEMA = "name-table@1"
STATUSES = ("pending", "ready", "skipped")
KINDS = ("character", "person", "place", "organization", "title", "work", "term", "other")
GENDERS = ("female", "male", "plural", "none", "unknown")
ORIGINS = ("prepass", "keeper", "human")
MAX_ENTRIES = 1000
MAX_SOURCE = 300      # full titles of cited works: a cut form would be binding
MAX_ALIAS = 300
MAX_ALIASES = 12
MAX_HEBREW = 300
MAX_CANDIDATE = 80      # a longer run of capitalized words is a heading, not a name
MAX_NOTE = 300
MAX_WARNINGS = 200
MAX_WARNING_LEN = 300
HEADER = "{{T:NAMES_HEADER}}"

# Languages written in a cased (Latin) script, where a capital letter marks a name.
# Anything else (Hebrew, Arabic, CJK, Cyrillic/Greek, ...) yields no candidates.
CASED_LANGUAGES = frozenset(
    "en fr de es it pt nl ca ro sv da no nb nn fi pl cs sk sl hr hu tr id ms vi la et lv lt af sq is".split())

_PROMPT_PATH = Path(__file__).resolve().parents[1] / "runtime_prompts" / "09_name_table.md"
_CJK = "぀-ヿ㐀-䶿一-鿿가-힯豈-﫿ｦ-ﾟ"
_CJK_RE = re.compile("[" + _CJK + "]")
_SPACED_WORD_RE = re.compile("[^\\W" + _CJK + "]")   # a word character of a script written with spaces
_NIQQUD_RE = re.compile("[֑-ׇֽֿׁׂׅׄ]")
_WORD_RE = re.compile(r"(?<!\w)[^\W\d_](?:\w|['’\-](?=\w))*")
_OPENERS = "\"'“„‘‚«‹([{¿¡—"


class NameTableError(ValueError):
    pass


def _clip(value, limit):
    if value is None:
        return ""
    return " ".join(str(value).split())[:limit].strip()


def _nfc(value):
    return unicodedata.normalize("NFC", value)


def _key(value):
    return _nfc(value).casefold()


def _has_hebrew(value):
    """A letter of the active target language (Hebrew letters unless a pack is in use)."""
    return bool(target_languages.current().letters_re.search(value))


def plain_form(value):
    """``value`` without niqqud and cantillation marks (as Hebrew prose is written)."""
    return _NIQQUD_RE.sub("", unicodedata.normalize("NFD", str(value or "")))


def new_table():
    return {"schema": SCHEMA, "status": "pending", "entries": [], "warnings": []}


def _check_entry(e, i):
    if not isinstance(e, dict):
        raise NameTableError(f"entry {i} is not an object")
    src, heb = e.get("source"), e.get("hebrew")
    if not isinstance(src, str) or not src.strip() or len(src) > MAX_SOURCE:
        raise NameTableError(f"entry {i}: invalid source")
    if not isinstance(heb, str) or len(heb) > MAX_HEBREW or not _has_hebrew(heb):
        raise NameTableError(f"entry {i}: hebrew must contain a Hebrew letter (<= {MAX_HEBREW})")
    al = e.get("aliases")
    if not isinstance(al, list) or len(al) > MAX_ALIASES:
        raise NameTableError(f"entry {i}: invalid aliases")
    for a in al:
        if not isinstance(a, str) or not a.strip() or len(a) > MAX_ALIAS or a == src:
            raise NameTableError(f"entry {i}: invalid alias")
    if e.get("kind") not in KINDS:
        raise NameTableError(f"entry {i}: invalid kind")
    if e.get("gender") not in GENDERS:
        raise NameTableError(f"entry {i}: invalid gender")
    if not isinstance(e.get("note"), str) or len(e["note"]) > MAX_NOTE:
        raise NameTableError(f"entry {i}: invalid note")
    fc = e.get("first_chapter")
    if fc is not None and (type(fc) is not int or fc < 0):
        raise NameTableError(f"entry {i}: invalid first_chapter")
    if e.get("origin") not in ORIGINS:
        raise NameTableError(f"entry {i}: invalid origin")


def validate_table(table):
    if not isinstance(table, dict):
        raise NameTableError("table is not an object")
    if table.get("schema") != SCHEMA:
        raise NameTableError("bad schema")
    if table.get("status") not in STATUSES:
        raise NameTableError("bad status")
    entries = table.get("entries")
    if not isinstance(entries, list) or len(entries) > MAX_ENTRIES:
        raise NameTableError("bad entries")
    for i, e in enumerate(entries):
        _check_entry(e, i)
    warnings = table.get("warnings")
    if not isinstance(warnings, list) or not all(isinstance(w, str) for w in warnings):
        raise NameTableError("bad warnings")
    return True


# ---------------------------------------------------------------- candidates

def _is_sentence_initial(text, start):
    i = start
    while i > 0 and (text[i - 1].isspace() or text[i - 1] in _OPENERS):
        i -= 1
    return i == 0 or text[i - 1] in ".!?…" or "\n" in text[i:start]


def name_candidates(texts, language, limit=400, min_count=2):
    """Capitalized words/sequences for the name-table prompt; ``[]`` for uncased languages."""
    lang = re.split(r"[-_]", str(language or "").strip().lower())[0]
    if lang not in CASED_LANGUAGES:
        return []
    if isinstance(texts, str):
        texts = [texts]
    found = {}    # key -> [name, count, (text_idx, pos)]
    words = {}    # word -> [count, noninitial_count]
    lower_words = set()

    def bump(name, key, ti, start):
        found.setdefault(key, [name, 0, (ti, start)])[1] += 1

    texts = [_nfc(t) for t in texts if isinstance(t, str)]
    for text in texts:
        lower_words.update(m.group(0) for m in _WORD_RE.finditer(text) if m.group(0)[0].islower())
    for ti, text in enumerate(texts):
        run = []  # consecutive capitalized words: (word, start, initial)

        def flush():
            for w, s, init in run:
                bump(w, ("w", w), ti, s)
                rec = words.setdefault(w, [0, 0])
                rec[0] += 1
                rec[1] += 0 if init else 1
            seq = list(run)
            # A sentence-initial ordinary word ("Then Kaul Shae") is not part of the name.
            if len(seq) > 1 and seq[0][2] and seq[0][0].lower() in lower_words:
                seq = seq[1:]
            if len(seq) > 1:
                name = " ".join(w for w, _, _ in seq)
                bump(name, ("s", name), ti, seq[0][1])
            run.clear()

        prev_end = 0
        for m in _WORD_RE.finditer(text):
            w = m.group(0)
            if w[0].isupper():
                if run and re.fullmatch(r"[ \t]+", text[prev_end:m.start()]) is None:
                    flush()
                run.append((w, m.start(), _is_sentence_initial(text, m.start())))
                prev_end = m.end()
            else:
                flush()
        flush()
    out = []
    for key, (name, count, pos) in found.items():
        if count < min_count:
            continue
        if key[0] == "w" and words[name][1] == 0 and name.lower() in lower_words:
            continue
        out.append((-count, pos, {"name": name, "count": count}))
    out.sort(key=lambda t: (t[0], t[1]))
    return [o[2] for o in out[:max(int(limit), 0)]]


# -------------------------------------------------------------------- prompt

_PLACEHOLDER_RE = re.compile(
    r"\{\{(NAMES_SO_FAR|CANDIDATES|PROFILE_ID|PROFILE_GUIDANCE|SOURCE_LANGUAGE|CHAPTERS|VOICE_TASK)\}\}")
_PROFILE_GUIDANCE = {
    "literary": (
        "- List every person, place, organization, title or rank, and invented term that appears in these "
        "chapters and is NOT already in NAMES_SO_FAR. Include lowercase invented terms and coinages. Skip "
        "ordinary words."),
    "scholarly": (
        "- This is a scholarly book or article (for an article, \"book\" means the article and \"chapter\" "
        "one of its parts). List every cited author, scholar or historical figure (kind person), "
        "cited work such as a book, article or text (kind work), school, movement or -ism, institution and "
        "place that appears in these chapters and is NOT already in NAMES_SO_FAR. List authors discussed "
        "or cited in the running text; do not list every entry of a bibliography or reference list.\n"
        "- Also list the author's key technical terms and coinages: terms the author defines, distinguishes "
        "or keeps returning to (kind term). {{T:NT_SCH_BASE}} When the original term should stay in parentheses at first "
        "use, say so in \"note\". Skip ordinary vocabulary and words capitalized only by the source "
        "language's rules (German nouns, for example).\n"
        "- A work with an established {{T:TARGET}} title uses it; otherwise translate the title and say so in "
        "\"note\". {{T:NT_SCH_GENDER}}"),
}

# BOOK-VOICE: the first source-pass step also fixes the book's register and key words.
_VOICE_TASK = (
    "- VOICE (this first step only): add to the same JSON object a field \"voice\": "
    "{{\"register\":\"\",\"key_words\":[{{\"source\":\"\",\"forms\":[],\"hebrew\":\"\",\"note\":\"\"}}]}}. "
    "Every later translation call follows it, so decide it now from the original.\n"
    "- \"register\" (written in {{T:TARGET}}, <= 1500 characters): {register}\n"
    "- \"key_words\" (at most 20): {key_words} Not names: names go in \"names\". \"source\" is the base "
    "word, \"forms\" the other source forms that occur (ascends, ascent), {{T:VOICE_KEYWORD_FORM}}, \"note\" why it fits the register "
    "(<= 300 characters).\n"
    "- In this step the output object is {{\"names\":[...],\"voice\":{{...}}}}.\n")
_VOICE_GUIDANCE = {
    "literary": {
        "register": ("the book's voice and the matching {{T:TARGET}} register: the narrator (person, distance, irony "
                     "or humor), period and flavor of the language, formality, sentence rhythm, how dialogue "
                     "sounds, and which layer of {{T:TARGET}} fits (for example literary {{T:TARGET}} with light archaic "
                     "touches and no slang)."),
        "key_words": ("recurring ordinary words, motifs and the words of the book's title whose {{T:TARGET}} choice "
                      "carries the register and must stay the same throughout (for example a title verb such as "
                      "{{T:VOICE_EXAMPLE}})."),
    },
    "scholarly": {
        "register": ("the author's voice and the matching academic {{T:TARGET}} register: first person singular or "
                     "plural or impersonal, formality, hedging habits, polemical or neutral tone, and sentence "
                     "length and structure."),
        "key_words": ("recurring non-technical words of the title, thesis and framing whose {{T:TARGET}} choice "
                      "carries the register and must stay the same throughout (technical terms go in "
                      "\"names\" as kind term)."),
    },
}
_OUTLINE_TASK = (
    "- CHAPTERS: add to the same JSON object a field \"chapters\": [{\"chapter\":1,\"outline\":\"\",\"expressions\":"
    "[{\"source\":\"\",\"hebrew\":\"\"}]}], one item for each chapter above, with its number. A later chapter may be "
    "translated before the notes on this one exist, and then it sees only this item.\n"
    "- \"outline\" (English, at most 40 words): what happens or is argued, who is present, where it ends.\n"
    "- \"expressions\" (at most 8): phrases, epithets, terms or images of the chapter that are likely to return later, "
    "each with the {{T:TARGET}} rendering every chapter should use. Not names: names go in \"names\".\n")
MAX_OUTLINE = 400
MAX_EXPRESSIONS = 8
MAX_EXPRESSION = 120
MAX_REGISTER = 1500
MAX_KEY_WORDS = 20
MAX_KEY_WORD = 80
MAX_KEY_WORD_FORMS = 8


def build_source_pass_prompt(chapters, names_text, candidates, profile_id, source_language, ask_voice=False,
                             ask_outlines=False):
    """Prompt for one source-pass step: consecutive ORIGINAL chapters ``[{"index","source"}]``.
    ``ask_voice`` (the first step) also asks for the book's register and key words,
    ``ask_outlines`` for an outline and the recurring expressions of each chapter (OVERLAP-1)."""
    blocks = []
    for ch in chapters or []:
        if not isinstance(ch, dict):
            continue
        blocks.append(f"=== CHAPTER {int(ch.get('index') or 0) + 1} ===\n{ch.get('source') or ''}")
    lines = []
    for c in candidates or []:
        if not isinstance(c, dict):
            continue
        name = _clip(c.get("name"), MAX_CANDIDATE)
        if name:
            lines.append(f"- {name} ({int(c.get('count') or 0)})")
    values = {
        "NAMES_SO_FAR": str(names_text or "").strip() or "(none)",
        "CANDIDATES": "\n".join(lines) if lines else "(none)",
        "PROFILE_ID": str(profile_id or "literary"),
        "PROFILE_GUIDANCE": localize(_PROFILE_GUIDANCE["scholarly" if profile_id == "scholarly" else "literary"]),
        "SOURCE_LANGUAGE": str(source_language or "unknown"),
        "CHAPTERS": "\n\n".join(blocks),
        "VOICE_TASK": (localize(_VOICE_TASK).format(**{k: localize(v) for k, v in _VOICE_GUIDANCE[
                           "scholarly" if profile_id == "scholarly" else "literary"].items()})
                       if ask_voice else "") + (localize(_OUTLINE_TASK) if ask_outlines else ""),
    }
    template = localize(_PROMPT_PATH.read_text(encoding="utf-8"))
    # Single pass: text inserted for one placeholder is never scanned for others.
    return _PLACEHOLDER_RE.sub(lambda m: values[m.group(1)], template)


# ------------------------------------------------------------------- parsing

def _clean_entry(item, origin):
    if not isinstance(item, dict):
        return None, "not an object"
    source = _clip(item.get("source"), MAX_SOURCE)
    if not source:
        return None, "missing source"
    hebrew = _clip(item.get("hebrew"), MAX_HEBREW)
    if not _has_hebrew(hebrew):
        return None, "hebrew has no Hebrew letter"
    aliases, seen = [], {_key(source)}
    raw_aliases = item.get("aliases")
    if isinstance(raw_aliases, str):
        raw_aliases = [raw_aliases]
    for a in raw_aliases if isinstance(raw_aliases, (list, tuple)) else []:
        if not isinstance(a, str):
            continue
        a = _clip(a, MAX_ALIAS)
        if a and _key(a) not in seen:
            seen.add(_key(a))
            aliases.append(a)
        if len(aliases) >= MAX_ALIASES:
            break
    kind = str(item.get("kind") or "").strip().lower()
    gender = str(item.get("gender") or "").strip().lower()
    fc = item.get("first_chapter")
    return {
        "source": source, "aliases": aliases, "hebrew": hebrew,
        "kind": kind if kind in KINDS else "other",
        "gender": gender if gender in GENDERS else "unknown",
        "note": _clip(item.get("note"), MAX_NOTE),
        "first_chapter": fc if type(fc) is int and fc >= 0 else None,
        "origin": origin,
    }, None


def parse_names(value, origin="prepass"):
    """``value`` (model output) -> ``(entries, dropped)``; never raises."""
    if origin not in ORIGINS:
        origin = "keeper"
    entries, dropped = [], []
    if not isinstance(value, (list, tuple)):
        return entries, dropped
    for i, item in enumerate(value):
        entry, reason = _clean_entry(item, origin)
        if entry is None:
            dropped.append({"index": i, "reason": reason})
        else:
            entries.append(entry)
    return entries, dropped


def parse_prepass_response(raw):
    from . import book_notebook
    obj, _repaired = book_notebook.extract_json_object(raw, ("names",))
    if not isinstance(obj, dict) or not isinstance(obj.get("names"), list):
        raise NameTableError("no JSON object with a names list in the model response")
    return parse_names(obj["names"], "prepass")


def parse_outlines(raw):
    """The optional ``chapters`` of a source-pass answer -> ``{"0": {"outline", "expressions"}}``; never raises."""
    from . import book_notebook
    try:
        obj, _repaired = book_notebook.extract_json_object(raw, ("names", "chapters"))
    except Exception:
        return {}
    rows = obj.get("chapters") if isinstance(obj, dict) else None
    outlines = {}
    for row in rows if isinstance(rows, list) else []:
        if not isinstance(row, dict) or type(row.get("chapter")) is not int or row["chapter"] < 1:
            continue
        expressions = []
        raw_expressions = row.get("expressions")
        for item in raw_expressions if isinstance(raw_expressions, list) else []:
            if not isinstance(item, dict):
                continue
            source, hebrew = _clip(item.get("source"), MAX_EXPRESSION), _clip(item.get("hebrew"), MAX_EXPRESSION)
            if source and _has_hebrew(hebrew) and len(expressions) < MAX_EXPRESSIONS:
                expressions.append({"source": source, "hebrew": hebrew})
        outline = _clip(row.get("outline"), MAX_OUTLINE)
        if outline or expressions:
            outlines[str(row["chapter"] - 1)] = {"outline": outline, "expressions": expressions}
    return outlines


def render_outline(index, row):
    said = "; ".join(f"{e['source']} = {e['hebrew']}" for e in row["expressions"])
    return f"- Chapter {index + 1}: {row['outline']}" + (f" Expressions: {said}" if said else "")


def parse_voice(raw):
    """The optional ``voice`` of a first source-pass answer -> cleaned dict or ``None``; never raises."""
    from . import book_notebook
    try:
        obj, _repaired = book_notebook.extract_json_object(raw, ("names", "voice"))
    except Exception:
        return None
    voice = obj.get("voice") if isinstance(obj, dict) else None
    if not isinstance(voice, dict):
        return None
    register = _clip(voice.get("register"), MAX_REGISTER)
    words, seen = [], set()
    raw_words = voice.get("key_words")
    for item in raw_words if isinstance(raw_words, list) else []:
        if not isinstance(item, dict):
            continue
        source, hebrew = _clip(item.get("source"), MAX_KEY_WORD), _clip(item.get("hebrew"), MAX_KEY_WORD)
        if not source or not _has_hebrew(hebrew) or _key(source) in seen:
            continue
        seen.add(_key(source))
        forms, form_keys = [], {_key(source)}
        raw_forms = item.get("forms")
        for f in raw_forms if isinstance(raw_forms, list) else []:
            f = _clip(f, MAX_KEY_WORD) if isinstance(f, str) else ""
            if f and _key(f) not in form_keys and len(forms) < MAX_KEY_WORD_FORMS:
                form_keys.add(_key(f))
                forms.append(f)
        words.append({"source": source, "forms": forms, "hebrew": hebrew, "note": _clip(item.get("note"), MAX_NOTE)})
        if len(words) >= MAX_KEY_WORDS:
            break
    if not register and not words:
        return None
    return {"register": register, "key_words": words}


# --------------------------------------------------------------------- merge

def _add_warning(table, text):
    w = _clip(text, MAX_WARNING_LEN)
    if w not in table["warnings"] and len(table["warnings"]) < MAX_WARNINGS:
        table["warnings"].append(w)


def merge_names(table, entries, chapter_index, origin):
    """Add-only merge; returns ``(new_table, report)`` and never mutates the inputs."""
    validate_table(table)
    if origin not in ORIGINS:
        raise NameTableError("bad origin")
    new = copy.deepcopy(table)
    report = {"added": [], "ignored": [], "conflicts": []}
    taken = {}
    hebrew = {}
    firm = {_key(f) for e in new["entries"] for f in
            ([e["source"], *e["aliases"]] if e["origin"] == "human" else [e["source"]])}
    for e in new["entries"]:
        for form in [e["source"], *e["aliases"]]:
            taken.setdefault(_key(form), e)
        hebrew.setdefault(_nfc(e["hebrew"]), e["source"])
    fc = chapter_index if type(chapter_index) is int and chapter_index >= 0 else None
    for item in entries if isinstance(entries, (list, tuple)) else []:
        entry, reason = _clean_entry(item, origin)
        if entry is None:
            src = _clip(item.get("source"), MAX_SOURCE) if isinstance(item, dict) else ""
            report["ignored"].append({"source": src, "reason": reason})
            continue
        entry["first_chapter"] = fc
        forms = [entry["source"], *entry["aliases"]]
        # A form that is only an alias elsewhere (the surname of two people) does not make two
        # names one: the new entry stays, without that alias.
        clash = next((f for f in forms if _key(f) in firm or (f is entry["source"] and _key(f) in taken)), None)
        if clash is not None:
            report["ignored"].append({"source": entry["source"],
                                      "reason": f"'{clash}' already in table as '{taken[_key(clash)]['source']}'"})
            continue
        entry["aliases"] = [a for a in entry["aliases"] if _key(a) not in taken]
        forms = [entry["source"], *entry["aliases"]]
        if len(new["entries"]) >= MAX_ENTRIES:
            report["ignored"].append({"source": entry["source"], "reason": "table full"})
            _add_warning(new, f"name table full ({MAX_ENTRIES}); further names ignored")
            continue
        other = hebrew.get(_nfc(entry["hebrew"]))
        if other is not None:
            report["conflicts"].append({"source": entry["source"], "other": other, "hebrew": entry["hebrew"]})
            _add_warning(new, f"same Hebrew form {entry['hebrew']} for '{entry['source']}' and '{other}'")
        new["entries"].append(entry)
        report["added"].append(entry["source"])
        hebrew.setdefault(_nfc(entry["hebrew"]), entry["source"])
        for f in forms:
            taken[_key(f)] = entry
        firm.update(_key(f) for f in (forms if origin == "human" else [entry["source"]]))
    return new, report


# -------------------------------------------------------------------- render

def _default_count(text):
    from ..budget import token_counting
    return token_counting.count_tokens(text)["upper_bound"]


@functools.lru_cache(maxsize=8)     # one text is searched for hundreds of forms
def _search_text(text, ignore_case):
    text = _nfc(text)
    return text.casefold() if ignore_case else text


def _occurs(form, text, ignore_case=False):
    """``form`` in ``text`` as a whole word, however either writes its accents. CJK text has no
    spaces (ゲーデルの, 形式主義を), so a CJK form is found as a substring and a CJK neighbour is
    never part of the word."""
    text = _search_text(text, ignore_case)
    form = _nfc(form).casefold() if ignore_case else _nfc(form)
    start = text.find(form)
    if _CJK_RE.search(form):
        return start >= 0
    while start >= 0:
        end = start + len(form)
        if not _SPACED_WORD_RE.match(text[max(start - 1, 0):start]) and not _SPACED_WORD_RE.match(text[end:end + 1]):
            return True
        start = text.find(form, start + 1)
    return False


def lengthens_name(table, issue, source, target):
    """The correction of ``issue`` adds a full name although the text already has it as often as the
    source: the source has only a first name, a surname or a nickname there."""
    correction = _nfc(plain_form(issue.get("suggested_correction") or issue.get("correction") or ""))
    span = _nfc(plain_form(issue.get("translation_span") or issue.get("span") or ""))
    source, target = _search_text(source, False), _nfc(plain_form(target))
    for e in (table or {}).get("entries", []):
        full = _nfc(plain_form(e["hebrew"]))
        if e["kind"] == "term" or " " not in full or correction.count(full) <= span.count(full):
            continue
        forms = {_nfc(e["source"])} | {_nfc(a) for a in e["aliases"] if len(a.split()) >= len(full.split())}
        if target.count(full) >= sum(source.count(form) for form in forms):
            return True
    return False


_ARTICLE_RE = re.compile(r"^(?:l['’]|\w{1,3}\s+)?$", re.I)      # le, la, au, the, der, el: nothing else beside the name


def renames(table, issue):
    """``(entry, new form)`` when ``issue`` gives a name or term of the table another form, else None:
    its source span is the name itself and its translation span the binding form. A name changes in
    the whole book or not at all."""
    source, span = _key(issue.get("source_span") or "").strip(), _nfc(plain_form(issue.get("translation_span"))).strip()
    new = _nfc(plain_form(issue.get("suggested_correction"))).strip()
    for e in (table or {}).get("entries", []):
        bound = _nfc(plain_form(e["hebrew"]))
        letters = "[והבכלמש]{0,3}" if target_languages.current().hebrew_prefixes else ""
        prefix = re.fullmatch("(%s)%s" % (letters, re.escape(bound)), span)
        name = next((_key(form) for form in [e["source"], re.sub(r"^\w{1,3}['’\s]\s*", "", e["source"])]
                     if form and source.endswith(_key(form))), None)
        if prefix and name and _ARTICLE_RE.match(source[:-len(name)]) and bound not in new:
            return e, new[len(prefix.group(1)):] if new.startswith(prefix.group(1)) else new
    return None


def alters_name(table, issue):
    """The correction drops a word of a bound name that both of its spans hold, so this one unit would
    write the name (full, first or last) differently from the rest of the book."""
    source = (issue.get("source_span") or "").casefold()      # "les Armes d'Arches" is the name "Les Armes d'Arches"
    span, new = (_nfc(plain_form(issue.get(key))) for key in ("translation_span", "suggested_correction"))
    letters = "[והבכלמש]{0,3}" if target_languages.current().hebrew_prefixes else ""
    has = lambda word, text: re.search(r"(?<!\w)%s%s(?!\w)" % (letters, re.escape(word)), text)
    for e in (table or {}).get("entries", []):
        bound = _nfc(plain_form(e["hebrew"]))
        words = [w for w in bound.split() if len(w) > 2] or [bound]
        if any(has(w, span) and not has(w, new) for w in words) and any(
                _occurs(form, source) or (source and _occurs(source, form))
                for form in (name.casefold() for name in [e["source"], *e["aliases"]])):
            return True
    return False


def _line(e, hebrew):
    also = f" (also: {', '.join(e['aliases'])})" if e["aliases"] else ""
    note = f" — {e['note']}" if e["note"] else ""
    return f"- {e['source']}{also} → {hebrew} [{e['kind']}, {e['gender']}]{note}"


def _alike_key(hebrew):
    # After a prefix a leading ו is written twice (ל + ון = לוון = ל + וון), so ון and וון read alike.
    plain = _nfc(plain_form(hebrew))
    return "ו" + plain if plain.startswith("ו") and not plain.startswith("וו") else plain


ORDINARY_WORD = "also an ordinary word"      # asked for in the note by NAMES_NIQQUD (he.md)


def _shown_forms(entries):
    """Plain forms, except where two different stored forms would read alike without niqqud, a form that
    the table's builder marked as an ordinary word too (Zé, זֵה and not "זה"), and one the user set."""
    stored_by_key = {}
    for e in entries:
        stored_by_key.setdefault(_alike_key(e["hebrew"]), set()).add(_nfc(e["hebrew"]))
    return [_nfc(e["hebrew"]) if len(stored_by_key[_alike_key(e["hebrew"])]) > 1
            or ORDINARY_WORD in e["note"] or e["origin"] == "human"
            else _nfc(plain_form(e["hebrew"])) for e in entries]


def render_names(table, text=None, token_budget=None, count_tokens=None):
    validate_table(table)
    shown = dict(zip(map(id, table["entries"]), _shown_forms(table["entries"])))
    entries = table["entries"]
    if text is not None:
        entries = [e for e in entries if any(_occurs(f, text) for f in (e["source"], *e["aliases"]))]
    if not entries:
        return ""
    counter = count_tokens or _default_count
    header = localize(HEADER)
    lines = [header]
    used = counter(header) if token_budget is not None else 0
    for i, e in enumerate(entries):
        line = _line(e, shown[id(e)])
        if token_budget is not None:
            cost = counter("\n" + line)
            if used + cost > token_budget:
                lines.append(f"(... {len(entries) - i} more names omitted)")
                break
            used += cost
        lines.append(line)
    return "\n".join(lines)


def _cell(value):
    return str(value).replace("\\", "\\\\").replace("|", "\\|")


def render_markdown(table):
    """The table as a Markdown section for the notebook download; "" when it has no entries."""
    if not isinstance(table, dict) or not table.get("entries"):
        return ""
    out = ["## Names and terms (binding Hebrew forms)", "",
           "| Source | Also | Hebrew | Kind | Note |", "| --- | --- | --- | --- | --- |"]
    for e in table["entries"]:
        out.append("| %s |" % " | ".join(_cell(v) for v in (
            e.get("source", ""), ", ".join(e.get("aliases") or []), e.get("hebrew", ""),
            e.get("kind", ""), e.get("note", ""))))
    return "\n".join(out) + "\n"
