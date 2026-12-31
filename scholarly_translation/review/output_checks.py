"""Deterministic output checks (audit/contracts/target_languages.md).

Cheap, offline comparisons of one translated unit with its source: they never
judge meaning and never rewrite text. Each finding uses the formal-finding
shape (``type``, ``source_token``, ``source_char_start``, ``source_char_end``,
``target_evidence``, ``severity``) so the pipeline treats it like a formal
finding: a review trigger and a visible note. ``added_dash`` is a note only
(see ``NOTE_ONLY_TYPES``).
"""
from __future__ import annotations

import math
import re

from ..core import target_languages, typography
from ..translate.name_table import _nfc, _occurs, plain_form

MIN_RATIO_CHARS = 80          # shorter units vary too much for a length ratio
RATIO_LOW, RATIO_HIGH = 0.4, 2.5   # x the pack's expected ratio
# A long unit varies less: of 691 in saved books all but five were within 0.70-1.14, and four of the five
# lacked text or had the next unit in them.
LONG_CHARS, LONG_LOW, LONG_HIGH = 600, 0.62, 1.6
MIN_SENTENCES = 4
COPY_WORDS = 8                # consecutive source words copied into the target
COPY_CJK_CHARS = 12
NAME_KINDS = {"character", "person", "place", "organization"}
NOTE_ONLY_TYPES = {"added_dash"}

_SENTENCE_END_RE = re.compile(r"[。！？]+|[.!?׃]+(?=[\"'”’)\]]*(?:\s|$))")
_CJK_RE = re.compile(r"[぀-ヿ㐀-䶿一-鿿ｦ-ﾟ]")
_WORD_RE = re.compile(r"[^\W\d_]+", re.UNICODE)
_DASHES = "—–"
_MATH_RE = re.compile("⟦[^⟦⟧]*⟧")


def _finding(kind, token=None, start=None, end=None, evidence=None):
    return {"type": kind, "source_token": token, "source_char_start": start, "source_char_end": end,
            "target_evidence": evidence, "severity": "needs_human"}


def _plain(text):
    """One spelling: no niqqud, one geresh, one gershayim, and a space for a hyphen or maqaf."""
    text = re.sub("(?<=[א-ת])['’]", "׳", _nfc(plain_form(text)))
    return re.sub(r"[\s\-‐‑־]+", " ", re.sub("(?<=[א-ת])[\"“”]", "״", text))


def _sentences(text):
    return len(_SENTENCE_END_RE.findall(_MATH_RE.sub(" ", text)))


def _length_ratio(source, target, language, pack):
    expected = pack.ratio(language)
    size = len(source.strip())
    if not expected or size < MIN_RATIO_CHARS:
        return []
    actual = len(target.strip()) / size
    low, high = (LONG_LOW, LONG_HIGH) if size >= LONG_CHARS else (RATIO_LOW, RATIO_HIGH)
    if expected * low <= actual <= expected * high:
        return []
    return [_finding("length_ratio", evidence=f"{actual:.2f} (expected about {expected:g})")]


def length_error(source, target, language):
    """How far the length of a long unit's translation is from the expected one; 0 when it is within
    the range, and for a short unit (a reference, a title), whose length says little."""
    pack = target_languages.current()
    if len(source.strip()) < LONG_CHARS or not _length_ratio(source, target, language, pack):
        return 0
    return abs(math.log(len(target.strip()) / len(source.strip()) / pack.ratio(language)))


_PARAGRAPH_END_RE = re.compile(r"[.!?\u2026:\u2014\u2013\u201d\"'\u00bb\u05f4\u2019)\]*\u3002\uff01\uff1f]\s*$")


def paragraphs(text):
    """The paragraphs of a unit: its lines, joined where a line stops before the end of a sentence."""
    found, open_ = [], False
    for line in filter(str.strip, text.splitlines()):
        if open_:
            found[-1] += "\n" + line
        else:
            found.append(line)
        open_ = not _PARAGRAPH_END_RE.search(line)
    return found


def lost_paragraphs(source, target):
    """A long unit came back with fewer lines: paragraphs are missing, or merely joined. With far fewer,
    the lines of the file are not its paragraphs (a scan) and their number says nothing."""
    before, after = (len([line for line in text.splitlines() if line.strip()]) for text in (source, target))
    return len(source.strip()) >= LONG_CHARS and before * 0.6 <= after < before


def _sentence_count(source, target):
    src, tgt = _sentences(source), _sentences(target)
    if src < MIN_SENTENCES or src * 0.5 <= tgt <= src * 2:
        return []
    return [_finding("sentence_count", evidence=f"{tgt} sentences for {src}")]


def _copied_run(source, target):
    # Blanks of the same length: the reported positions are those of ``source``.
    clean_source, clean_target = (_MATH_RE.sub(lambda m: " " * len(m.group(0)), t) for t in (source, target))
    size = COPY_CJK_CHARS
    src = [(m.group(0), m.start()) for m in _CJK_RE.finditer(clean_source)]
    tgt = "".join(_CJK_RE.findall(clean_target))
    grams = {tgt[i:i + size] for i in range(len(tgt) - size + 1)}
    for i in range(len(src) - size + 1):
        window = "".join(ch for ch, _ in src[i:i + size])
        if window in grams:
            start = src[i][1]
            return [_finding("copied_source_run", window, start, src[i + size - 1][1] + 1)]
    size = COPY_WORDS
    src = [(m.group(0).casefold(), m.start(), m.end()) for m in _WORD_RE.finditer(clean_source)]
    tgt = [w.casefold() for w in _WORD_RE.findall(clean_target)]
    grams = {tuple(tgt[i:i + size]) for i in range(len(tgt) - size + 1)}
    for i in range(len(src) - size + 1):
        window = tuple(w for w, _, _ in src[i:i + size])
        if window in grams:
            start, end = src[i][1], src[i + size - 1][2]
            return [_finding("copied_source_run", source[start:end], start, end)]
    return []


def _added_dash(source, target):
    added = sum(target.count(d) for d in _DASHES) - sum(source.count(d) for d in _DASHES)
    return [_finding("added_dash", evidence=f"{added} more")] if added > 0 else []


def _target_forms(form, pack):
    plain = _plain(form)
    forms = {plain}
    if pack.hebrew_prefixes and plain.startswith("ו") and not plain.startswith("וו"):
        forms.add("ו" + plain)          # a leading vav is written twice after a prefix
    return forms


def _contains(target, form, pack):
    """``form`` appears in ``target``; for Hebrew a prefix letter may stand before it."""
    plain_target = _plain(target)
    for variant in _target_forms(form, pack):
        if pack.hebrew_prefixes:
            if variant in plain_target:
                return True
            # The article merges into a prefix: המרתף, במרתף.
            if variant.startswith("ה") and re.search(
                    "(?<![א-ת])" + "[ושמכ]{0,3}[בכל]" + re.escape(variant[1:]), plain_target):
                return True
        elif re.search(r"(?<!\w)" + re.escape(variant), plain_target, re.IGNORECASE):
            return True
    return False


def _place(form, source):
    match = re.search(re.escape(form), source) or re.search(re.escape(form), source, re.IGNORECASE)
    return match.span() if match else (None, None)      # written with other accent characters


def _names(source, target, entries, pack):
    findings = []
    for entry in entries or ():
        if entry.get("kind") not in NAME_KINDS or not entry.get("hebrew"):
            continue
        name = entry.get("source") or ""
        if name and _occurs(name, source) and not _contains(target, entry["hebrew"], pack):
            findings.append(_finding("name_form_missing", name, *_place(name, source), _nfc(plain_form(entry["hebrew"]))))
    return findings


def _contains_term(target, form, pack):
    """A term rendering appears in ``target``; for a prefixed script (Hebrew) hyphen, maqaf and
    space are equivalent (a compound written with any of them is the same term)."""
    if _contains(target, form, pack):
        return True
    squashed = _plain(target).replace(" ", "")
    return pack.hebrew_prefixes and any(variant.replace(" ", "") in squashed for variant in _target_forms(form, pack))


def _terms(source, target, terms, pack):
    findings = []
    terms = [t for t in terms or () if t.get("source_term") and t.get("target_term")]
    folded = [t["source_term"].casefold() for t in terms]
    for term in terms:
        src, tgt = term["source_term"], term["target_term"]
        # Case tells two terms apart only when both are listed ("Will", "will").
        if (_occurs(src, source, ignore_case=folded.count(src.casefold()) == 1)
                and not _contains_term(target, tgt, pack)):
            findings.append(_finding("term_missing", src, *_place(src, source), tgt))
    return findings


def run_output_checks(source_text, target_text, source_language, *, names=None, terms=None, pack=None):
    """Deterministic findings for one translated unit (``[]`` for an empty target)."""
    if not isinstance(source_text, str) or not isinstance(target_text, str) or not target_text.strip():
        return []
    pack = pack or target_languages.current()
    findings = []
    findings += _length_ratio(source_text, target_text, source_language, pack)
    if lost_paragraphs(source_text, target_text):
        findings.append(_finding("paragraph_count"))
    findings += _sentence_count(source_text, target_text)
    findings += _copied_run(source_text, target_text)
    findings += _added_dash(source_text, target_text)
    findings += [_finding(kind, evidence=piece) for kind, piece in typography.defects(source_text, target_text)]
    findings += _names(source_text, target_text, names, pack)
    findings += _terms(source_text, target_text, terms, pack)
    return findings
