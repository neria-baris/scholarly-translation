"""Correct one name or term inside a book that is being, or was, translated (TRANSLATION-LOGIC D).

``plan_correction`` is pure and shows what would change. ``apply_correction`` makes the form the
user's own for the chapters still to come, replaces a name in the units already translated, and
queues the units of a term for the model (it inflects, so text replacement would break the
grammar around it); the normal resume sends those. Nothing here calls a provider.
"""
from __future__ import annotations

import re

from ..core import target_languages
from . import book_notebook as bn
from . import chapter_pipeline as pipeline
from . import name_table as nt
from . import user_glossary

TEXT_KINDS = {"character", "person", "place", "organization"}
_MARKS = "[\u0591-\u05bd\u05bf-\u05c7]*"
_HEBREW_WORD = "[\\w\u0591-\u05bd\u05bf-\u05c7]"     # a maqaf ends a word
_PREFIX_LETTER = "[והבכלמש]"
_SNIPPET = 45


class TermCorrectionError(ValueError):
    """The correction cannot be made; the (Hebrew) message is shown to the user."""


def _pattern(form):
    """``form`` as a whole word, with or without niqqud; Hebrew prefix letters may stand before it."""
    hebrew = target_languages.current().hebrew_prefixes
    body = "".join(r"\s+" if ch.isspace() else "[-\u2010\u2011\u05be]" if ch in "-\u2010\u2011\u05be"
                   else "['’׳]" if hebrew and ch in "'’׳" else re.escape(ch) + (_MARKS if hebrew else "") for ch in nt.plain_form(form))
    if not hebrew:
        return re.compile(r"(?<!\w)()" + body + r"(?!\w)")
    prefix = "(?:" + _PREFIX_LETTER + _MARKS + "){1,3}?"
    # A leading vav is written twice after a prefix.
    doubled = "ו?" if form.startswith("ו") and not form.startswith("וו") else ""
    return re.compile("(?<!%s)(%s(?=%s%s)|)%s%s(?!%s)" % (
        _HEBREW_WORD, prefix, doubled, body, doubled, body, _HEBREW_WORD))


def _replacer(old, new, others):
    """``text -> (new text, [(start, end, replacement)])``. The full form first; when old and new have
    the same number of words, each word that differs is also replaced on its own (a surname alone),
    unless another name uses it."""
    pairs = [(old, new)]
    old_words, new_words = nt.plain_form(old).split(), new.split()
    if len(old_words) == len(new_words) > 1:
        pairs += [(a, b) for a, b in zip(old_words, new_words) if a != nt.plain_form(b) and a not in others]
    pairs = [(_pattern(a), b) for a, b in pairs]

    def replace(text):
        found = []
        for pattern, value in pairs:
            for match in pattern.finditer(text):
                prefix = match.group(1)
                if (any(match.start() < end and start < match.end() for start, end, _ in found)
                        or prefix and nt.plain_form(match.group(0)) in others):   # another name, not a prefix
                    continue
                double = (nt.plain_form(prefix)[-1:] not in ("", "ו") and re.match("ו(?!ו)", value)
                          and target_languages.current().hebrew_prefixes)
                found.append((match.start(), match.end(), prefix + ("ו" if double else "") + value))
        found.sort()
        parts, at = [], 0
        for start, end, value in found:
            parts += [text[at:start], value]
            at = end
        return "".join(parts) + text[at:], found
    return replace


def _ordinary_words(job, forms, old):
    """The rendering, and those of its words, that are also ordinary words of the language (Zé, "זה"): they
    stand in at least three units, and in more than 4%, of those whose source lacks the name."""
    # shortcut: needs units without the name; a short text, or a name in every unit, is not caught.
    texts = [r.get("target_text") or "" for r in job.get("units", [])
             if not any(nt._occurs(form, r["source_text"]) for form in forms)]
    plain = nt.plain_form(old)
    hits = {word: sum(bool(_pattern(word).search(text)) for text in texts) for word in {plain, *plain.split()}}
    return sorted(word for word, n in hits.items() if n >= 3 and n > 0.04 * len(texts))


def _names_replacer(job, plan):
    others = set(plan["ordinary"]) | {word for e in job["name_table"]["entries"] if nt._key(e["source"]) != nt._key(plan["source"])
              for word in nt.plain_form(e["hebrew"]).split()}
    return _replacer(plan["old"], plan["target"], others)


def _shared_words(job, plan):
    """``{"words", "sources"}``: changed words that other names hold too (a family's surname), so
    the user can correct those names first."""
    old, new = nt.plain_form(plan["old"]).split(), nt.plain_form(plan["target"]).split()
    changed = {a for a, b in zip(old, new) if a != b} if len(old) == len(new) else set()
    rows = [(e["source"], changed & set(nt.plain_form(e["hebrew"]).split())) for e in job["name_table"]["entries"]
            if nt._key(e["source"]) != nt._key(plan["source"])]
    return {"words": [w for w in old if any(w in words for _, words in rows)],
            "sources": [source for source, words in rows if words]}


def _find(job, source):
    """``(old rendering, other source forms, kind)`` of a name or term of this book."""
    key = nt._key(source)
    for e in job["name_table"]["entries"]:
        if nt._key(e["source"]) == key:
            return e["hebrew"], e["aliases"], e["kind"]
    for e in job["name_table"]["entries"]:
        if key in map(nt._key, e["aliases"]):
            raise TermCorrectionError("זו צורה נוספת של %s. תקנו את %s." % (e["source"], e["source"]))
    for e in job["book_notebook"]["entries"]:
        if e["status"] == "active" and e["match_terms"] and nt._key(e["match_terms"][0]) == key \
                and {"key-word", bn.USER_TERM_TAG} & set(e["tags"]):
            return e["hebrew_rendering"], e["match_terms"][1:], "term"
    return "", [], "term"


def plan_correction(job, source, target):
    """What correcting ``source`` to ``target`` would change; raises TermCorrectionError."""
    if not (job.get("settings", {}).get("automation") and job.get("name_table") and job.get("book_notebook")):
        raise TermCorrectionError("תיקון בתוך הספר זמין רק לתרגום אוטומטי עם טבלת שמות.")
    source = nt._clip(source, nt.MAX_SOURCE + 1) if isinstance(source, str) else ""
    target = nt._clip(target, nt.MAX_HEBREW + 1) if isinstance(target, str) else ""
    if not source or not target or len(source) > user_glossary.MAX_SOURCE or len(target) > nt.MAX_HEBREW:
        raise TermCorrectionError("יש להזין מונח מקור ותרגום קצרים.")
    if not nt._has_hebrew(target):
        raise TermCorrectionError("התרגום החדש אינו בשפת היעד.")
    target = pipeline._clean(job, source, target)
    old, forms, kind = _find(job, source)
    if nt._nfc(old) == nt._nfc(target):
        raise TermCorrectionError("זה כבר התרגום המחייב.")
    plan = {"source": source, "forms": [f for f in forms if len(f) <= user_glossary.MAX_SOURCE], "old": old,
            "target": target, "kind": kind, "mode": "model", "ordinary": [],
            "changes": [], "edited_by_hand": [],
            "same_as": next((e["source"] for e in job["name_table"]["entries"] if nt._key(e["source"]) != nt._key(source)
                             and nt.plain_form(e["hebrew"]) == nt.plain_form(target)), None)}
    if old and kind in TEXT_KINDS:
        plan["ordinary"] = _ordinary_words(job, [source, *forms], old)
        if nt.plain_form(old) not in plan["ordinary"]:      # else only the translator can tell the name from the word
            plan["mode"] = "text"
    replace = _names_replacer(job, plan) if plan["mode"] == "text" else None
    plan["shared"] = _shared_words(job, plan) if replace else {"words": [], "sources": []}
    for index, record in enumerate(job.get("units", [])):
        text = record.get("target_text") or ""
        if pipeline._untranslatable_passthrough(record) or not any(
                nt._occurs(form, record["source_text"]) for form in [source, *plan["forms"]]):
            continue
        change = {"unit_index": index, "unit_id": record["unit_id"]}
        if replace:
            _, found = replace(text)
            if not found:
                continue
            start, end, value = found[0]
            before, after = text[max(0, start - _SNIPPET):start], text[end:end + _SNIPPET]
            change.update(count=len(found), before=before + text[start:end] + after, after=before + value + after)
        elif (nt._nfc(target) in nt._nfc(text) if nt.plain_form(target) == nt.plain_form(old)     # vowel points added
              else nt.plain_form(target) in nt.plain_form(text)):
            continue
        plan["edited_by_hand" if record.get("human_edited") else "changes"].append(change)
    return plan


def correction_issue(plan):
    """What the translator is asked to do in one unit (sent like a review issue)."""
    return {"severity": "MAJOR", "source_span": plan["source"], "translation_span": plan["old"],
            "problem": 'The user set the binding rendering of "%s"%s. Use it wherever this unit renders that term, '
                       "inflected and with every agreeing word adjusted as the grammar requires. Change nothing else.%s"
                       % (plan["source"], " (also: %s)" % ", ".join(plan["forms"]) if plan["forms"] else "",
                          ' "%s" is also an ordinary word: where it is not the name, leave it.' % plan["old"]
                          if plan["ordinary"] else ""),
            "suggested_correction": plan["target"]}


def estimate(job, plan, configuration):
    """``{"expected_usd", "ceiling_usd"}`` of the model calls the plan needs."""
    selection, definition = configuration.resolve("translator")
    units, records = pipeline._units_by_id(job["structure"]), job["units"]
    quotes = [pipeline._quote(selection, definition,
                              pipeline._correction_prompt(records[c["unit_index"]], [correction_issue(plan)]),
                              pipeline._translation_cap([units[c["unit_id"]]])) for c in plan["changes"]]
    return {"expected_usd": sum(q["expected"] for q in quotes), "ceiling_usd": sum(q["ceiling"] for q in quotes)}


def apply_correction(job, plan):
    """Carry out ``plan`` (made from this very job). Sends nothing."""
    source, target = plan["source"], plan["target"]
    replace = _names_replacer(job, plan) if plan["mode"] == "text" else None
    entry = next((e for e in job["name_table"]["entries"] if nt._key(e["source"]) == nt._key(source)), None)
    if entry:
        entry["hebrew"], entry["origin"] = target, "human"
    else:
        table, _ = nt.merge_names(job["name_table"], [{"source": source, "aliases": plan["forms"], "hebrew": target,
                                                       "kind": plan["kind"], "gender": "none"}], 0, "human")
        job["name_table"] = dict(job["name_table"], entries=table["entries"], warnings=table["warnings"])
    if replace:
        _correct_notebook(job["book_notebook"], [source, *plan["forms"]], replace)
        for change in plan["changes"]:
            record = job["units"][change["unit_index"]]
            pipeline.set_corrected_term(job, record, replace(record["target_text"])[0])
    else:
        # Human entries hide the model's entries for the same words: right for a term, but a
        # character's entries also hold voice and gender, so names only have their form replaced.
        if plan["kind"] in TEXT_KINDS:
            old = nt.plain_form(plan["old"])
            _correct_notebook(job["book_notebook"], [source, *plan["forms"]],
                              lambda text: (target if nt.plain_form(text) == old else text, []))
        else:
            job["book_notebook"], _ = bn.add_user_terms(job["book_notebook"], [
                {"source": source, "forms": plan["forms"], "target": target, "note": ""}])
        queue = [row for row in job.get("term_corrections", []) if nt._key(row["source"]) != nt._key(source)]
        if plan["changes"]:
            queue.append({"source": source, "issue": correction_issue(plan),
                          "unit_ids": [c["unit_id"] for c in plan["changes"]]})
        job["term_corrections"] = queue
    _refresh_pending_contexts(job)
    job["revision"] += 1


def _correct_notebook(notebook, forms, replace):
    keys = set(map(nt._key, forms))
    for e in notebook["entries"]:
        if e["origin"] != "human" and keys & set(map(nt._key, e["match_terms"])):
            for field, limit in (("title", bn.MAX_TITLE), ("note", bn.MAX_NOTE), ("hebrew_rendering", bn.MAX_RENDERING)):
                e[field] = replace(e[field])[0][:limit]
            e.pop("earlier_renderings", None)
    notebook["story_so_far"] = replace(notebook["story_so_far"])[0][:bn.MAX_STORY]
    for key, summary in notebook["chapter_summaries"].items():
        notebook["chapter_summaries"][key] = replace(summary)[0][:bn.MAX_SUMMARY]


def _refresh_pending_contexts(job):
    """Prompts are saved when a chapter starts. A chapter with no unit yet, or not yet reviewed, gets
    them again with the corrected form."""
    started = {r["unit_id"] for r in job.get("units", [])}
    for index, ids in enumerate(job.get("chapter_groups") or []):
        key = str(index)
        if job.get("chapter_completion", {}).get(key):
            continue
        if not started & set(ids):
            job.get("chapter_contexts", {}).pop(key, None)
        if not any(name.startswith(key + ":") for name in job.get("automation_qa", {})):
            job.get("qa_notebooks", {}).pop(key, None)
        job.get("review_notebooks", {}).pop(key, None)
