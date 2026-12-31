"""Mechanical clean-up of a translated unit (audit/contracts/clean_text.md): one form for each mark,
nothing that carries meaning. Pure; Hebrew only (any other target language is returned unchanged)."""
from __future__ import annotations

import re

from . import target_languages

_H = "[א-ת]"
_MARK = "[\u0591-\u05bd\u05bf\u05c1\u05c2\u05c4\u05c5\u05c7]*"
_INNER_GERESH = re.compile(f"({_H}{_MARK})['’‘](?={_H})")
_END_GERESH = re.compile(f"(?<![\\w'’‘])((?:{_H}{_MARK}){{1,4}})['’](?![\\w'’])")
_OPENING_SINGLE = re.compile(r"(?<![\w׳])['‘](?=\w)")
_GERSHAYIM = re.compile(f"({_H}{_MARK})[\"“”](?={_H}{_MARK}(?!\\w))")     # before the last letter: בע"מ
_QUOTED = re.compile(r"[\"“„]([^\"“”„\n]*)[\"”“]")
_GUILLEMETS = re.compile(r"«\s*([^«»]*?)\s*»")
_DOTS = re.compile(r"(?<!\.)(?:\.\.\.|(?<=\w) ?\. \. \.)(?!\.)")
_STRAY = re.compile(r"[^\s]*[\u0400-\u052f\u0600-\u06ff][^\s]*")      # Cyrillic, Arabic
_BROKEN = re.compile(f"[\\w\u0591-\u05c7]*[ךםןףץ]{_MARK}{_H}[\\w\u0591-\u05c7]*")


def clean(source, text):
    """``text`` with Hebrew geresh, gershayim and quotation marks, one ellipsis character, and without
    leftover markdown emphasis, soft hyphens or doubled spaces that ``source`` does not have."""
    if not isinstance(text, str) or not target_languages.current().hebrew_prefixes:
        return text
    text = text.replace("\u00ad", "")
    if "**" not in source:
        text = re.sub(r"\*\*(?=\S)([^*\n]+?)(?<=\S)\*\*", r"\1", text)
    if "  " not in source:
        text = re.sub(r"(?<=\S) {2,}(?=\S)", " ", text)
    text = _INNER_GERESH.sub(r"\1׳", text)
    text = "\n".join(line if _OPENING_SINGLE.search(line) else _END_GERESH.sub(r"\1׳", line)
                     for line in text.split("\n"))
    text = _GERSHAYIM.sub(r"\1״", text)
    text = _QUOTED.sub(lambda m: f"״{m.group(1)}״" if re.search(_H, m.group(1)) else m.group(0), text)
    text = _GUILLEMETS.sub(lambda m: f"״{m.group(1)}״" if re.search(_H, m.group(1)) else m.group(0), text)
    return _DOTS.sub("…", text)


def defects(source, text):
    """``[(type, piece of text)]``: letters of a script the source does not use, and a final-form
    letter inside a word (two words run together, or a misspelling). Each needs a new translation."""
    if not target_languages.current().hebrew_prefixes:
        return []
    found = [] if _STRAY.search(source) else [("stray_script", m.group(0)) for m in _STRAY.finditer(text)]
    return found + [("broken_word", m.group(0)) for m in _BROKEN.finditer(text)]
