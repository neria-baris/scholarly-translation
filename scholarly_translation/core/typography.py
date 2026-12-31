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
_TURNED_GUILLEMETS = re.compile(r"(?<!\S)»\S[^«»]*(?<=\S)«")           # »so« and not « so »
_OPENING_SIGN = re.compile(r"(?!(?:[–—…-]+|[.?!]+|[\"'“”„‘’«»*•·†‡]|[§¶№&#%$€£¥©+=]+)\s)[^\w\s]{1,3}(?=\s)")
_DOTS = re.compile(r"(?<!\.)(?:\.\.\.|(?<=\w) ?\. \. \.)(?!\.)")
_STRAY = re.compile(r"[^\s]*[\u0400-\u052f\u0600-\u06ff][^\s]*")      # Cyrillic, Arabic
_BROKEN = re.compile(f"[\\w\u0591-\u05c7]*[ךםןףץ]{_MARK}{_H}[\\w\u0591-\u05c7]*")


def _hebrew_guillemets(line):
    """« » as Hebrew quotation marks, one inside another too, and also where a speech goes on in the next
    paragraph and only one of the two is here. A pair around foreign words stays; around a sign or one
    word in a Hebrew sentence it does not."""
    if _TURNED_GUILLEMETS.search(line):
        line = line.translate({ord("«"): "»", ord("»"): "«"})
    opened, opening, closing = [], set(), set()
    for mark in re.finditer("[«»]", line):
        at = mark.start()
        if mark.group() == "«":
            opened.append(at)
        elif opened:
            start = opened.pop()
            inside = line[start + 1:at].strip()
            short = not re.search(r"[^\W\d_].*\s.*[^\W\d_]", inside) and not re.search(r"[A-Za-z0-9]\s*$", line[:start])
            if re.search(_H, inside) or short and re.search(_H, line):       # not the « of "a « b"
                opening.add(start)
                closing.add(at)
        elif not line[:at].strip():                  # » that opens each paragraph of a long speech
            opened.append(at)
        elif re.search(f"(?:{_H}{_MARK}|[.,!?…:;״])\\s*$", line[:at]):
            closing.add(at)
    opening.update(at for at in opened if re.match(f"\\s*[—–-]?\\s*[״«]?\\s*{_H}", line[at + 1:]))
    line = "".join("\1" if at in opening else "\2" if at in closing else char for at, char in enumerate(line))
    return re.sub("\1\\s*|\\s*\2", "״", line)


def _with_signs(source, text):
    """A sign that opens a paragraph of the source (a novel's mark of who speaks) and was left out."""
    lines = text.split("\n")
    here = [i for i, line in enumerate(lines) if line.strip()]
    there = [line.strip() for line in source.split("\n") if line.strip()]
    if len(here) != len(there):
        return text
    for i, line in zip(here, there):
        sign, line = _OPENING_SIGN.match(line), lines[i].strip()
        if not sign or line.startswith(sign.group()):
            continue
        if re.sub("[׳']", "’", line).startswith(sign.group()):      # ¿’ and not ¿׳
            lines[i] = sign.group() + line[len(sign.group()):]
        elif not _OPENING_SIGN.match(line) and sign.group() not in line:
            lines[i] = sign.group() + " " + line
    return "\n".join(lines)


def clean(source, text):
    """``text`` with Hebrew geresh, gershayim and quotation marks, one ellipsis character, and without
    leftover markdown emphasis, soft hyphens or doubled spaces that ``source`` does not have."""
    if not isinstance(text, str) or not target_languages.current().hebrew_prefixes:
        return text
    text = _with_signs(source, text.replace("\u00ad", ""))
    if "**" not in source:
        text = re.sub(r"\*\*(?=\S)([^*\n]+?)(?<=\S)\*\*", r"\1", text)
    if "  " not in source:
        text = re.sub(r"(?<=\S) {2,}(?=\S)", " ", text)
    text = _INNER_GERESH.sub(r"\1׳", text)
    text = "\n".join(line if _OPENING_SINGLE.search(line) else _END_GERESH.sub(r"\1׳", line)
                     for line in text.split("\n"))
    text = _GERSHAYIM.sub(r"\1״", text)
    text = _QUOTED.sub(lambda m: f"״{m.group(1)}״" if re.search(_H, m.group(1)) else m.group(0), text)
    if "«" in text or "»" in text:
        text = "\n".join(_hebrew_guillemets(line) for line in text.split("\n"))
    return _DOTS.sub("…", text)


def defects(source, text):
    """``[(type, piece of text)]``: letters of a script the source does not use, and a final-form
    letter inside a word (two words run together, or a misspelling). Each needs a new translation."""
    if not target_languages.current().hebrew_prefixes:
        return []
    found = [] if _STRAY.search(source) else [("stray_script", m.group(0)) for m in _STRAY.finditer(text)]
    return found + [("broken_word", m.group(0)) for m in _BROKEN.finditer(text)]
