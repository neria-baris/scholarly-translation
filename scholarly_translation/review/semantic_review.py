"""Deterministic risk flags over a source unit.

The flags route a unit to semantic review and tell the reviewer what to
check; they are never a semantic verdict by themselves.
"""
from __future__ import annotations

import re

NEGATION_WORDS = {
    "en": ["not", "no", "never", "none", "cannot", "without", "neither", "nor",
           "nothing", "nobody", "nowhere"],
    "fr": ["ne", "pas", "jamais", "rien", "aucun", "aucune", "personne", "guère", "ni", "n'", "n’"],
}
_CONTRACTED_NOT_RE = re.compile(r"\b\w+n['’]t\b", re.IGNORECASE)     # don't, isn't
QUANTIFIER_WORDS = {
    "en": ["all", "every", "some", "any", "none", "only", "each", "most"],
    "fr": ["tous", "toutes", "chaque", "quelques", "seulement"],
}
MODALITY_WORDS = {
    "en": ["must", "should", "may", "might", "can", "shall", "could"],
    "fr": ["doit", "devrait", "peut", "pourrait", "faut"],
}
OCR_WARNING_TYPES = {"ocr_unreviewed", "low_confidence"}
# Academic triggers (opt-in via ``academic=True``, used by the scholarly chapter
# pipeline). Deterministic flags only; they route a unit to review and tell the
# reviewer what to check, never assert an error.
ACADEMIC_TRIGGER_TYPES = {
    "citation", "number_unit", "formula_math", "definition", "contrast_concession",
    "conditional_causal", "hedge", "comparative_degree", "original_term", "footnote_marker",
}
MAX_LITERARY_TRIGGERS_PER_TYPE = 20
MAX_ACADEMIC_TRIGGERS_PER_TYPE = 20
ACADEMIC_PHRASES = {
    "definition": {
        "en": ["is defined as", "are defined as", "defined as", "we define", "we call", "is called", "are called",
               "i.e.", "that is to say", "refers to", "denotes", "so-called", "in the sense of", "we mean"],
        "fr": ["on appelle", "nous appelons", "c'est-à-dire", "désigne", "se définit", "est défini", "est définie",
               "au sens de", "dit aussi", "entendons par"],
    },
    "contrast_concession": {
        "en": ["however", "although", "though", "whereas", "nevertheless", "nonetheless", "despite", "yet",
               "rather than", "on the contrary", "instead", "conversely", "on the other hand"],
        "fr": ["cependant", "pourtant", "bien que", "quoique", "alors que", "néanmoins", "malgré", "toutefois",
               "en revanche", "au contraire", "tandis que"],
    },
    "conditional_causal": {
        "en": ["if", "unless", "provided that", "only if", "because", "therefore", "thus", "hence", "since",
               "consequently", "so that", "it follows that"],
        "fr": ["si", "sauf si", "à condition que", "parce que", "donc", "ainsi", "puisque", "par conséquent",
               "car", "il s'ensuit que"],
    },
    "hedge": {
        "en": ["perhaps", "possibly", "probably", "likely", "arguably", "apparently", "seems", "appears",
               "suggests", "presumably", "roughly", "approximately", "tends to", "to some extent"],
        "fr": ["peut-être", "probablement", "semble", "paraît", "sans doute", "vraisemblablement", "environ",
               "dans une certaine mesure"],
    },
    "comparative_degree": {
        "en": ["more than", "less than", "fewer than", "greater than", "at least", "at most", "almost",
               "nearly", "as much as", "as many as", "to a lesser extent", "to a greater extent"],
        "fr": ["plus que", "moins que", "au moins", "au plus", "presque", "davantage", "autant que"],
    },
}
_ACADEMIC_PATTERNS = {
    "citation": re.compile(
        r"\[\d+(?:\s*[,–-]\s*\d+)*\]"
        r"|\([A-ZÀ-ɏ][^()\n]{0,60}?\b\d{4}[a-z]?(?:\s*[,:]\s*(?:pp?\.\s*)?\d+(?:\s*[–-]\s*\d+)?)?\)"
        r"|\b(?:ibid|op\.\s?cit|loc\.\s?cit|cf|pp?)\.(?=\s|\d)"),
    "number_unit": re.compile(
        r"\d+(?:[.,]\d+)?\s?(?:%|‰|°[CF]?|km|kg|cm|mm|ml|mol|Hz|kHz|MHz|GHz|ms)(?![A-Za-z])"
        r"|[$€£]\s?\d|\d+\s?[–—-]\s?\d+"),
    "formula_math": re.compile(
        "[≤≥≠≈±×÷∑∏∫√∂∇∞∈∉"
        "⊂⊆⊃∪∩→⇒⇔↔∀∃α-ωΑ-Ω]"
        r"|(?<![\w])[A-Za-z]\s?[=<>]\s?[\w(\-]"),
    "original_term": re.compile(
        "(?<![\\w*])\\*[^\\s*][^*\\n]{0,40}\\*(?![\\w*])|<i>[^<\\n]{1,60}</i>"
        "|[‘“\"«]\\s?[\\wÀ-ɏ'\\-]+(?:\\s[\\wÀ-ɏ'\\-]+){0,2}\\s?[’”\"»]"),
    "footnote_marker": re.compile(
        "[¹²³⁰⁴-⁹†‡]|(?<=[a-z\\.,;:\\)”\"])(?<!\\d[.,])\\d{1,3}(?=\\s|$)"),
}
_QUOTE_RES = tuple(re.compile(pattern) for pattern in (
    "\u201c[^\u201d\n]+\u201d", '"[^"\n]+"', "\u00ab[^\u00bb\n]+\u00bb",
    "\u300c[^\u300d\n]+\u300d", "\u300e[^\u300f\n]+\u300f",
))
_DASH_DIALOGUE_RE = re.compile("(?m)^[ \t]*[\u2014\u2015\u2013][^\n]+")
_EXCLAIM_RE = re.compile("[!?\uff01\uff1f]+")
_ITALIC_RE = re.compile(r"(?<![\w*])\*[^\s*][^*\n]{0,40}\*(?![\w*])|(?<![\w_])_[^\s_][^_\n]{0,40}_(?![\w_])|<i>[^<\n]{1,60}</i>")
def _word_hits(words, text):
    hits = []
    for word in words:
        for match in re.finditer(rf"\b{re.escape(word)}\b", text, flags=re.IGNORECASE):
            hits.append((match.start(), match.end(), match.group(0)))
    return hits


def _trigger(trigger_type, start, end, token):
    return {"type": trigger_type, "source_char_start": start, "source_char_end": end, "source_token": token}


def _academic_triggers(text, source_language):
    found = {kind: [] for kind in sorted(ACADEMIC_TRIGGER_TYPES)}
    for kind, phrases in ACADEMIC_PHRASES.items():
        words = phrases.get(source_language, [])
        for word in words:
            # \b does not fit phrases ending in punctuation such as "i.e."
            pattern = rf"(?<!\w){re.escape(word)}(?!\w)"
            for match in re.finditer(pattern, text, flags=re.IGNORECASE):
                found[kind].append((match.start(), match.end(), match.group(0)))
    for kind, regex in _ACADEMIC_PATTERNS.items():
        for match in regex.finditer(text):
            found[kind].append((match.start(), match.end(), match.group(0)))
    triggers = []
    for kind in sorted(found):
        for start, end, token in sorted(set(found[kind]))[:MAX_ACADEMIC_TRIGGERS_PER_TYPE]:
            triggers.append(_trigger(kind, start, end, token))
    return triggers


def _literary_triggers(text, source_language):
    found = {"literary_dialogue": [], "literary_exclamation_question": [], "literary_wordplay_marker": []}
    seen = set()
    for regex in _QUOTE_RES:
        for match in regex.finditer(text):
            inner = match.group(0)[1:-1].strip()
            if not inner or (match.start(), match.end()) in seen:
                continue
            seen.add((match.start(), match.end()))
            single_word = (" " not in inner and len(inner) <= 30) if source_language != "ja" else len(inner) <= 4
            kind = "literary_wordplay_marker" if single_word else "literary_dialogue"
            found[kind].append((match.start(), match.end(), match.group(0)))
    for match in _DASH_DIALOGUE_RE.finditer(text):
        found["literary_dialogue"].append((match.start(), match.end(), match.group(0).strip()))
    for match in _ITALIC_RE.finditer(text):
        found["literary_wordplay_marker"].append((match.start(), match.end(), match.group(0)))
    for match in _EXCLAIM_RE.finditer(text):
        found["literary_exclamation_question"].append((match.start(), match.end(), match.group(0)))
    triggers = []
    for kind in ("literary_dialogue", "literary_exclamation_question", "literary_wordplay_marker"):
        for start, end, token in sorted(found[kind])[:MAX_LITERARY_TRIGGERS_PER_TYPE]:
            triggers.append(_trigger(kind, start, end, token))
    return triggers


def detect_risk_triggers(unit, source_language, draft_findings, reading_origin=None, profile=None, academic=False):
    """Deterministic flags only; never a semantic-error assertion by itself.

    ``profile="literary"`` additionally flags dialogue/quoted speech,
    exclamations/rhetorical questions and likely wordplay markers; any other
    value (including the default None) leaves scholarly behaviour unchanged.
    ``academic=True`` (scholarly chapter pipeline) adds ACADEMIC_TRIGGER_TYPES."""
    text = unit["text"]
    triggers = []
    for start, end, token in _word_hits(NEGATION_WORDS.get(source_language, []), text):
        triggers.append(_trigger("negation", start, end, token))
    if source_language == "en":
        for match in _CONTRACTED_NOT_RE.finditer(text):
            triggers.append(_trigger("negation", match.start(), match.end(), match.group(0)))
    for start, end, token in _word_hits(QUANTIFIER_WORDS.get(source_language, []), text):
        triggers.append(_trigger("quantifier", start, end, token))
    for start, end, token in _word_hits(MODALITY_WORDS.get(source_language, []), text):
        triggers.append(_trigger("scope_modality", start, end, token))
    if source_language == "ja":
        triggers.append(_trigger("japanese_context_dependence", 0, len(text), text))
    if profile == "literary":
        triggers.extend(_literary_triggers(text, source_language))
    if academic:
        triggers.extend(_academic_triggers(text, source_language))
    ocr_hits = sorted(set(unit.get("warnings", [])) & OCR_WARNING_TYPES)
    if reading_origin == "ocr":
        ocr_hits.append("selected_ocr_reading")
    if ocr_hits:
        triggers.append(_trigger("ocr_source_uncertainty", 0, len(text), ",".join(ocr_hits)))
    for finding in draft_findings:
        if finding["type"] == "unapproved_loaded_term":
            triggers.append(_trigger(
                "unapproved_loaded_term", finding["source_char_start"], finding["source_char_end"],
                finding["source_token"],
            ))
        else:
            triggers.append(_trigger(
                "formal_finding", finding["source_char_start"], finding["source_char_end"],
                finding["source_token"],
            ))
    return triggers
