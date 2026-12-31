"""Translated EPUB export (Session X).

There is currently no canonical ``document_structure`` producer for EPUB
input: ``segmentation.build_readings``/``document_structure.py`` hard-
require a schema-3 *PDF* ``Document`` (``source_reading.build_readings``
asserts ``document.source_kind == "pdf"``). Building a PDF-style, heuristic
line classifier for EPUB content would itself be exactly the "second
independent interpretation of chapters/headings" the contract forbids --
and would be the wrong tool besides, since EPUB already encodes its block
structure unambiguously in its own XHTML markup (h1..h6/p/li/blockquote).

So this module treats the EPUB's own existing HTML block structure as the
(only) source of truth for EPUB "nodes": :func:`extract_epub_structure`
discovers it directly from the archive's spine chapters -- reusing the
same defensive zipfile/XML parsing posture as
``document_draft.py``'s existing EPUB spine reader (reject entity declarations,
reject encrypted content, reject out-of-archive/out-of-bounds references,
require real XHTML chapter media types) -- and produces a small,
EPUB-specific structure (schema ``epub-structure@1``, *not* claiming to be
``document_structure`` schema 2) with the same conceptual shape (nodes,
units, unit_node_links, unit_id/node_id traceability) so
:func:`export_epub` can substitute translated text into the existing
elements exactly, then :func:`export_epub` rebuilds the archive, copying
every other file (package metadata, CSS, images, fonts) through byte-for-byte
unchanged, but for the labels of a table of contents.
"""
from __future__ import annotations

import copy
import io
import itertools
import posixpath
import re
import unicodedata
import zipfile
from dataclasses import dataclass, field
from xml.etree import ElementTree as ET

from ..sources.epub_archive import (
    EpubArchiveError,
    HEADING_TAGS as _HEADING_TAGS,
    INLINE_LINK_TAG as _INLINE_LINK_TAG,
    MATH_CLOSE,
    MATH_OPEN,
    MEDIA_TAGS as _MEDIA_TAGS,
    WALK_VERSION,
    archive_path as _archive_path,
    block_text as _block_text,
    chapter_body as _chapter_body,
    local_tag as _local,
    open_validated_archive as _open_validated_archive,
    parse_xml as _xml,
    resolve_package as _resolve_package,
    resolve_reading_order as _resolve_reading_order,
    text_blocks as _text_blocks,
)
from .common import ExportError, validate_translations_mapping
from ..core.store import deterministic_id
from ..core import target_languages

SCHEMA = "epub-structure@1"


def extract_epub_structure(path_or_bytes, walk: int = WALK_VERSION) -> dict:
    """Discover translatable blocks directly from an EPUB's own spine
    XHTML structure. Returns a dict shaped like (but not claiming to be)
    the canonical ``document_structure``: ``nodes`` (one per translatable
    block element, kind in ``heading``/``paragraph``/``list``/``quotation``,
    in document order across the whole spine), ``units`` (one per node --
    EPUB HTML blocks are already natural translation-unit boundaries, so
    no further word-count grouping is applied), and ``unit_node_links``.
    Also returns ``spine`` (ordered chapter paths) and ``package_path`` for
    :func:`export_epub` to reuse without re-parsing the archive, and the
    ``walk`` (epub_archive.WALK_VERSION) that found the blocks.

    Raises :class:`ExportError` (never a raw internal traceback) for an
    invalid, encrypted, oversized or otherwise unreadable EPUB archive.
    """
    try:
        archive = _open_validated_archive(path_or_bytes)
        with archive:
            package_path, package, base = _resolve_package(archive)
            spine_paths, _ = _resolve_reading_order(archive, package, base)

            nodes, units, links = [], [], []
            order = 0
            for chapter_index, chapter_path in enumerate(spine_paths):
                _, body = _chapter_body(archive.read(chapter_path))
                for element_index, (el, tag, text) in enumerate(_text_blocks(body, walk)):
                    kind = "heading" if tag in _HEADING_TAGS else (
                        "quotation" if tag == "blockquote" else ("list" if tag == "li" else "paragraph"))
                    level = _HEADING_TAGS.get(tag)
                    has_media = any(_local(child.tag) in _MEDIA_TAGS for child in el.iter())
                    order += 1
                    node_id = deterministic_id("epub-node", chapter_path, str(element_index), tag)
                    unit_id = deterministic_id("epub-unit", chapter_path, str(element_index), tag)
                    nodes.append({
                        "node_id": node_id, "kind": kind, "level": level, "order": order,
                        "chapter_path": chapter_path, "chapter_index": chapter_index,
                        "element_index": element_index, "tag": tag, "text": text,
                        "has_media": has_media,
                    })
                    units.append({"unit_id": unit_id, "text": text, "order": order})
                    links.append({"unit_id": unit_id, "node_ids": [node_id]})

            return {
                "schema": SCHEMA,
                "walk": walk,
                "package_path": package_path,
                "spine": spine_paths,
                "nodes": nodes,
                "units": units,
                "unit_node_links": links,
            }
    except ExportError:
        raise
    except EpubArchiveError as exc:
        raise ExportError(str(exc)) from None
    except KeyError as exc:
        raise ExportError(f"EPUB archive is missing an expected member: {exc}") from None
    except Exception as exc:
        raise ExportError(f"EPUB could not be read ({exc.__class__.__name__})") from None


@dataclass
class EpubExportResult:
    content: bytes
    manifest: list = field(default_factory=list)
    limitations: list = field(default_factory=list)


def _set_rtl_attributes(root) -> None:
    """Direction and language of the active target-language pack (Hebrew: rtl/he)."""
    pack = target_languages.current()
    for el in root.iter():
        if _local(el.tag) in ("html", "body"):
            el.set("dir", pack.direction)
            if _local(el.tag) == "html":
                el.set("lang", pack.html_lang)
                el.set("{http://www.w3.org/XML/1998/namespace}lang", pack.html_lang)


_MATH_TOKEN_RE = re.compile(MATH_OPEN + "[^" + MATH_OPEN + MATH_CLOSE + "]*" + MATH_CLOSE)
_MOVED_LINK_TEXT = "\u2197"      # what a link shows at the end of its block: an arrow


def _fill(el, text, inserts) -> None:
    """Make ``el`` hold ``text`` with each ``(start, end, child)`` standing for ``text[start:end]``."""
    el[:] = []
    el.text, last, done = "", None, 0
    for start, end, child in sorted(inserts, key=lambda insert: insert[:2]) + [(len(text), len(text), None)]:
        if last is None:
            el.text = text[done:start]
        else:
            last.tail = text[done:start]
        if child is not None:
            el.append(child)
        last, done = child, end


def _line_breaks(el, walk) -> list:
    """How many ``<br>`` stand between each two text lines of the block; 0 is a line end of the file itself."""
    marked = copy.deepcopy(el)
    for br in marked.iter():
        if _local(br.tag) == "br":
            br.tail = "\0" + (br.tail or "").lstrip()
    breaks, count = [], 0
    for line in _block_text(marked, walk).splitlines():
        count += line.count("\0")
        if line.replace("\0", "").strip():
            breaks.append(count)
            count = 0
    return breaks[1:]


def _with_breaks(text, breaks) -> str:
    """``text`` with a line break only where the block has one. Where the lines are not those of the
    block, each stays a line of its own; but if the file itself breaks its lines inside the block, only
    after a full sentence or before a dash or a sign, since the rest may be in the middle of a sentence."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if len(lines) != len(breaks) + 1:
        return "".join(("\n" if all(breaks) or _SENTENCE_END_RE.search(before) or _LINE_START_RE.match(line) else " ") * bool(before)
                       + line for before, line in zip([""] + lines, lines))
    return "".join(line + ("\n" * count or " ") for line, count in zip(lines, breaks + [0])).rstrip()


_WORD_RE = re.compile(r"[^\W\d_]{2}|[\u0590-\u08ff]")
_SIGN_RE = re.compile(r"(?!(?:[–—…-]+|[.?!]+)(?:\s|$))(?=\S*[()\[\]{}<>]|\S\S)[^\w\s]{1,3}(?=\s|$)")
_LRM = "\u200e"
_SENTENCE_END_RE = re.compile(r"[.!?…:][\"'“”’״»)\]]*$")
_LINE_START_RE = re.compile(r"[–—-]\s|(?![\"'“”„‘’״׳«»–—…,.:;!?-]+\s)[^\w\s]{1,3}\s|[Α-Ωα-ω]\s")


def _hold_signs(line) -> str:
    """A sign that opens the line (")", "¿’": a novel's mark of who speaks) and a row of signs keep
    the shape and order of the source; right-to-left text would turn them round."""
    if " " in line and line[0] not in "–—-" and not _WORD_RE.search(line) and any(
            unicodedata.category(char)[0] in "LS" for char in line):
        return _LRM + line + _LRM
    sign = _SIGN_RE.match(line)
    return _LRM + sign.group() + _LRM + line[sign.end():] if sign else line


def _targets(link) -> list:
    """The elements inside ``link`` that other links may point to, emptied, as inserts for :func:`_fill`."""
    kept = [e for e in link.iter() if e is not link and e.get("id") and _local(e.tag) != "math"]
    for e in kept:
        e[:], e.text = [], None
    return [(0, 0, e) for e in kept]


def _link_span(el, link, translated_text):
    """Where ``link``'s own words stand in the translation (a note number, an unchanged name), or
    None. They must occur as often as in the source; the link takes the same occurrence.
    An empty link is only a target and opens the block."""
    label = _block_text(link)
    if not label:
        return 0, 0
    if MATH_OPEN in label:
        return None
    before = r"(?<!\d)(?<!\d[.,:])" if label[0].isdigit() else r"(?<!\w)" if label[0].isalnum() else ""
    after = r"(?!\d|[.,:]\d)" if label[-1].isdigit() else r"(?!\w)" if label[-1].isalnum() else ""
    pattern = re.compile(before + re.escape(label) + after)
    lead = ET.Element("lead")
    lead.text = el.text
    lead.extend(list(el)[:list(el).index(link)])
    hits, index = list(pattern.finditer(translated_text)), len(pattern.findall(_block_text(lead)))
    return hits[index].span() if index < len(hits) == len(pattern.findall(_block_text(el))) else None


def _apply_translation_to_element(el, translated_text: str, node: dict, unit_id: str, limitations: list,
                                  walk: int) -> None:
    """Substitute ``el``'s content with ``translated_text``.

    - A block containing any media descendant (img/svg/table/audio/video/
      object/picture) is left completely untouched (original-language text
      and media both kept) rather than risk losing the embedded media --
      recorded as ``media_block_not_translated``.
    - A block with only inline formatting/link children is flattened to
      plain translated text; any *direct-child* ``<a>`` elements are kept so
      their ``href`` target keeps working: around the whole translation when
      the link was the whole block, around the link's own words when they
      stand in the translation too (a note number), else after the translated
      text as an arrow, never as a repetition of its source words. Whatever is
      moved or dropped is recorded as ``inline_markup_flattened``. A link nested more
      deeply (e.g. inside ``<em><a>...</a></em>``) is not specially
      preserved and is flattened away with the rest of that inline markup;
      this is a documented limitation of the smallest-robust-exporter scope.
    """
    if node["has_media"]:
        limitations.append({
            "kind": "media_block_not_translated", "unit_id": unit_id, "node_id": node["node_id"],
            "detail": "block contains an image/table/audio/video element; left in its original "
                      "language untouched rather than risk losing the embedded media on substitution",
        })
        return
    translated_text = _with_breaks(translated_text, _line_breaks(el, walk))
    if target_languages.current().direction == "rtl":
        translated_text = "\n".join(map(_hold_signs, translated_text.split("\n")))
    children = list(el)
    links = [child for child in children if _local(child.tag) == _INLINE_LINK_TAG]
    maths = [copy.deepcopy(m) for m in el.iter() if m is not el and _local(m.tag) == "math"]
    dropped = any(_local(child.tag) not in (_INLINE_LINK_TAG, "math", "br") for child in children)
    text, inserts, moved = translated_text, [], False
    br = el.tag[:el.tag.rfind("}") + 1] + "br"
    inserts += [(m.start(), m.end(), ET.Element(br)) for m in re.finditer("\n", text)]
    tokens = list(_MATH_TOKEN_RE.finditer(translated_text))
    for index, math in enumerate(maths):
        inserts.append((*(tokens[index].span() if index < len(tokens) else [len(text)] * 2), math))
    whole = next((link for link in links if _block_text(link) == _block_text(el)), None)
    if whole is not None:
        dropped = dropped or any(_local(child.tag) != "math" for child in whole)
        _fill(el, "", [(0, 0, link) for link in links])
        el = whole
        inserts += _targets(whole)
    else:
        for link, span in [(link, _link_span(el, link, translated_text)) for link in links]:
            if span is None or any(span[0] < end and start < span[1] for start, end, _ in inserts):
                moved = True
                _fill(link, _MOVED_LINK_TEXT, _targets(link))
                text += " "
                span = (len(text), len(text))
            inserts.append((*span, link))
    _fill(el, text, inserts)
    if len(tokens) != len(maths) and maths:
        limitations.append({
            "kind": "math_placement_uncertain", "unit_id": unit_id, "node_id": node["node_id"],
            "detail": "the translation has %d formula tokens for %d MathML formulas; formulas were kept "
                      "in source order and any extras appended" % (len(tokens), len(maths)),
        })
    if moved:
        limitations.append({
            "kind": "inline_markup_flattened", "unit_id": unit_id, "node_id": node["node_id"],
            "detail": "nested inline formatting/links inside this block were flattened to plain "
                      "translated text; link targets are preserved but relocated to the end of the block",
        })
    elif dropped:
        limitations.append({
            "kind": "inline_markup_flattened", "unit_id": unit_id, "node_id": node["node_id"],
            "detail": "nested inline formatting inside this block was dropped on substitution",
        })


def export_epub(path_or_bytes, epub_structure, translations, emptied=()) -> EpubExportResult:
    """Rebuild the EPUB at ``path_or_bytes`` with translated Hebrew text
    substituted into the blocks described by ``epub_structure`` (from
    :func:`extract_epub_structure`). Every file in the archive that is not
    a rewritten spine chapter -- package metadata, CSS, images, fonts
    -- is copied through byte-for-byte unchanged, so spine order,
    manifest, CSS links and image references all keep working. Only the labels
    of a table of contents outside the spine take the words of their headings.

    ``translations`` maps ``unit_id -> {"text", "approved", ...}``; a unit
    with no entry keeps its original (untranslated) source text and
    records a ``missing_translation`` limitation rather than being dropped.
    A unit in ``emptied`` (part of a merged unit whose text lives in a
    neighbouring block) has its block's text removed instead.

    Raises :class:`ExportError` for an invalid archive/structure/mapping.
    """
    if not isinstance(epub_structure, dict) or epub_structure.get("schema") != SCHEMA:
        raise ExportError("export_epub requires a structure produced by extract_epub_structure")
    translations = validate_translations_mapping(translations)

    nodes_by_chapter = {}
    for node in epub_structure["nodes"]:
        nodes_by_chapter.setdefault(node["chapter_path"], []).append(node)
    units_by_node_id = {link["node_ids"][0]: link["unit_id"] for link in epub_structure["unit_node_links"]}

    manifest, limitations = [], []
    package_path = epub_structure.get("package_path")
    labels = _contents_labels(epub_structure, units_by_node_id, translations)
    out_buf = io.BytesIO()
    try:
        source_archive = _open_validated_archive(path_or_bytes)
        with source_archive:
            contents = _contents_files(source_archive) - set(nodes_by_chapter)
            with zipfile.ZipFile(out_buf, "w", zipfile.ZIP_DEFLATED) as out_archive:
                for item in source_archive.infolist():
                    raw = source_archive.read(item.filename)
                    if item.filename in nodes_by_chapter:
                        raw, chapter_manifest = _rewrite_chapter(
                            raw, nodes_by_chapter[item.filename], units_by_node_id,
                            translations, limitations, epub_structure["walk"], frozenset(emptied),
                        )
                        manifest.extend(chapter_manifest)
                    elif item.filename == package_path:
                        raw = _rewrite_package_language(raw)
                    elif item.filename in contents:
                        raw = _rewrite_contents(raw, item.filename, labels)
                    out_archive.writestr(item, raw)
    except ExportError:
        raise
    except EpubArchiveError as exc:
        raise ExportError(str(exc)) from None
    except KeyError as exc:
        raise ExportError(f"EPUB archive is missing an expected member: {exc}") from None
    except Exception as exc:
        raise ExportError(f"EPUB could not be rebuilt ({exc.__class__.__name__})") from None

    return EpubExportResult(content=out_buf.getvalue(), manifest=manifest, limitations=limitations)


def _map_canonical_units_to_epub_units(structure: dict, epub_structure: dict):
    """Positionally match the canonical schema-2 ``document_structure``'s
    EPUB ("digital-text" origin) nodes to this module's own
    ``epub-structure@1`` nodes, without touching either module's node
    identity scheme (Session G: the smallest adapter reconciling the two
    independent EPUB structures named in audit/current_state.md).

    Both epub_extract.py (which produces the canonical nodes) and this
    module's own :func:`extract_epub_structure` walk the *same* spine
    chapters with the *same* ``text_blocks``, in the walk version the
    canonical structure records (:func:`_walk_of`) -- so the Kth
    block in one chapter is provably the Kth entry in the
    other's per-chapter node list. Matching therefore only needs page/chapter number
    and within-page document order (``source_char_start``), never a
    second independent interpretation of EPUB structure.

    A unit spanning more than one canonical node (segmentation.py only
    ever merges consecutive ``paragraph`` nodes -- STRUCTURE_SCHEMA.md)
    maps to more than one EPUB block; the caller spreads the translation's
    lines over those blocks (:func:`_split_across_blocks`). The
    ``units_merged_multiple_blocks`` limitation returned here is kept only
    when that spread was not line-for-line.
    """
    canonical_nodes_by_page = {}
    for node in structure.get("nodes", []):
        canonical_nodes_by_page.setdefault(node["page_id"], []).append(node)
    for nodes in canonical_nodes_by_page.values():
        nodes.sort(key=lambda n: n["source_char_start"])

    epub_nodes_by_chapter_index = {}
    for node in epub_structure["nodes"]:
        epub_nodes_by_chapter_index.setdefault(node["chapter_index"], []).append(node)
    epub_unit_by_node_id = {link["node_ids"][0]: link["unit_id"] for link in epub_structure["unit_node_links"]}

    node_id_map = {}
    for reading in structure.get("readings", []):
        selected = reading.get("selected")
        if not selected or selected.get("origin") != "digital-text":
            continue
        canonical_nodes = canonical_nodes_by_page.get(reading["page_id"], [])
        if not canonical_nodes:
            continue
        epub_nodes = epub_nodes_by_chapter_index.get(reading["page_number"] - 1, [])
        if len(canonical_nodes) != len(epub_nodes):
            raise ExportError(
                "EPUB chapter block count does not match the canonical document structure; "
                "cannot safely export"
            )
        for canonical_node, epub_node in zip(canonical_nodes, epub_nodes):
            node_id_map[canonical_node["node_id"]] = epub_node["node_id"]

    unit_id_map, limitations = {}, []
    for link in structure.get("unit_node_links", []):
        mapped_node_ids = [node_id_map[nid] for nid in link["node_ids"] if nid in node_id_map]
        mapped_unit_ids = [epub_unit_by_node_id[nid] for nid in mapped_node_ids if nid in epub_unit_by_node_id]
        if not mapped_unit_ids:
            continue
        unit_id_map[link["unit_id"]] = mapped_unit_ids
        if len(mapped_unit_ids) > 1:
            limitations.append({
                "kind": "units_merged_multiple_blocks", "unit_id": link["unit_id"],
                "node_ids": mapped_unit_ids,
                "detail": f"{len(mapped_unit_ids)} original EPUB blocks were combined into one "
                          "translation unit whose translation has a different number of lines; its "
                          "lines were spread over the blocks by position, so paragraph breaks may "
                          "move (a block without a line is left empty)",
            })
    return unit_id_map, limitations


def _walk_of(structure: dict) -> int:
    """The block walk that produced ``structure``: a job saved before walk 2 keeps its own."""
    stages = [c["provenance"]["stage"] for r in structure["readings"] for c in r["alternatives"]
              if c["origin"] == "digital-text"]
    return int(stages[0].rsplit("@", 1)[1]) if stages else WALK_VERSION


def export_epub_from_document_structure(path_or_bytes, structure, translations) -> EpubExportResult:
    """Export a translated EPUB from the *canonical* schema-2
    ``document_structure`` (as produced by ``segmentation.build_structure``
    for an EPUB's "digital-text" source, see ``epub_extract.py``) plus a
    ``unit_id -> translation`` mapping keyed by that same canonical
    ``structure``'s unit ids -- the same mapping shape
    ``export_pdf.export_pdf`` accepts, so the simple-UI job runner (or any
    other caller) needs no second translations format for EPUB.

    Internally re-keys the mapping onto this module's own
    ``epub-structure@1`` unit ids (see :func:`_map_canonical_units_to_epub_units`)
    and reuses :func:`export_epub` unchanged, so every existing export/
    rebuild guarantee (byte-for-byte copy of everything but rewritten
    chapters, RTL attributes, media/link preservation) is unaffected.
    """
    if not isinstance(structure, dict) or structure.get("schema_version") != 2:
        raise ExportError("EPUB export requires a schema-2 document_structure with nodes")
    translations = validate_translations_mapping(translations)
    epub_structure = extract_epub_structure(path_or_bytes, _walk_of(structure))
    unit_id_map, extra_limitations = _map_canonical_units_to_epub_units(structure, epub_structure)

    text_by_epub_unit = {u["unit_id"]: u["text"] for u in epub_structure["units"]}
    realigned, emptied = set(), set()
    # A long block is cut into several units: collect its parts in source order.
    parts_by_block = {}  # epub unit id -> [(canonical unit, record or None, text)]
    page_number = {r["page_id"]: r["page_number"] for r in structure["readings"]}
    for unit in sorted(structure["units"], key=lambda u: (page_number[u["page_id"]], u["source_char_start"])):
        unit_id = unit["unit_id"]
        mapped, record = unit_id_map.get(unit_id), translations.get(unit_id)
        if not mapped:
            continue
        if len(mapped) == 1:
            parts_by_block.setdefault(mapped[0], []).append((unit, record, record["text"] if record else unit["text"]))
            continue
        if record is None:
            continue
        parts, exact = _split_across_blocks(record["text"], [text_by_epub_unit.get(m, "") for m in mapped])
        if not exact:
            realigned.add(unit_id)
        for epub_unit_id, part in zip(mapped, parts):
            if part:
                parts_by_block.setdefault(epub_unit_id, []).append((unit, record, part))
            else:
                emptied.add(epub_unit_id)

    epub_translations = {}
    for epub_unit_id, block_parts in parts_by_block.items():
        records = [record for _, record, _ in block_parts if record]
        if not records:
            continue  # nothing translated: the block keeps its original markup
        # The block is only as approved as its least approved part.
        base = next((r for r in records if not r["approved"]), records[0])
        epub_translations[epub_unit_id] = {**base, "text": " ".join(text.strip() for _, _, text in block_parts)}
        extra_limitations += [{
            "kind": "missing_translation", "unit_id": unit["unit_id"],
            "detail": "no translation supplied; left in its original source language",
        } for unit, record, _ in block_parts if record is None]

    result = export_epub(path_or_bytes, epub_structure, epub_translations, emptied)
    result.limitations = list(result.limitations) + [
        l for l in extra_limitations if l["kind"] == "missing_translation" or l["unit_id"] in realigned]
    return result


def _split_across_blocks(text, block_texts):
    """Spread a merged unit's translation over its EPUB blocks: ``(parts, exact)``.

    Segmentation joins a unit's blocks with line breaks and the translation keeps
    them, so normally line K belongs to block K (``exact``). Otherwise each line goes
    to the block whose share of the source text its position falls in; a block that
    gets no line is emptied, never left in the original language."""
    def nonblank(value):
        return [line.strip() for line in str(value or "").splitlines() if line.strip()]
    lines = nonblank(text)
    n = len(block_texts)
    if len(lines) == n:
        return lines, True
    counts = [len(nonblank(t)) for t in block_texts]
    if len(lines) == sum(counts):       # blocks with line breaks of their own (<br>)
        rest = iter(lines)
        return ["\n".join(itertools.islice(rest, count)) for count in counts], True
    weights = [max(len(t or ""), 1) for t in block_texts]
    total = float(sum(weights))
    bounds, acc = [], 0
    for w in weights:
        acc += w
        bounds.append(acc / total)
    lengths = [len(line) for line in lines]
    line_total = float(sum(lengths)) or 1.0
    parts = [[] for _ in range(n)]
    pos = 0
    for line, length in zip(lines, lengths):
        mid = (pos + length / 2.0) / line_total
        pos += length
        index = next((i for i, b in enumerate(bounds) if mid <= b), n - 1)
        parts[index].append(line)
    return ["\n".join(p) for p in parts], False


def _rewrite_package_language(raw: bytes) -> bytes:
    """Set ``dc:language`` to ``he`` in the package document, since the
    whole translated book is now in Hebrew. Every other package metadata
    field (title, creator, identifiers, rights) is preserved unchanged --
    Session X translates body content only, not front-matter metadata."""
    root = _xml(raw)
    found = False
    for el in root.iter():
        if _local(el.tag) == "language":
            el.text = target_languages.current().html_lang
            found = True
    if not found:
        return raw
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


_NCX = "http://www.daisy.org/z3986/2005/ncx/"


def _contents_files(archive) -> set:
    """The tables of contents: the NCX of EPUB 2 and the navigation document of EPUB 3."""
    _, package, base = _resolve_package(archive)
    return {_archive_path(base, item.get("href")) for item in package.iter() if _local(item.tag) == "item" and (
        item.get("media-type") == "application/x-dtbncx+xml" or "nav" in (item.get("properties") or "").split())}


def _label_key(text) -> str:
    return re.sub(r"[\W_]+", "", text).casefold()


def _contents_labels(epub_structure, units_by_node_id, translations) -> dict:
    """``chapter path -> [(key of a source line, its translation)]``."""
    labels = {}
    for node in epub_structure["nodes"]:
        record = translations.get(units_by_node_id[node["node_id"]])
        if record is None:
            continue
        before, after = ([line.strip() for line in text.splitlines() if line.strip()] for text in (node["text"], record["text"]))
        if len(before) != len(after):
            before, after = [" ".join(before)], [" ".join(after)]
        labels.setdefault(node["chapter_path"], []).extend((_label_key(line), new) for line, new in zip(before, after))
    return labels


def _translated_label(label, lines):
    """The translation of one to three lines in a row whose words are those of ``label``, or None."""
    wanted = _label_key(label)
    for i in range(len(lines)) if wanted else ():
        for size in (1, 2, 3):
            run = lines[i:i + size]
            if "".join(key for key, _ in run) == wanted:
                return (": " if ":" in label and size == 2 else " ").join(new.rstrip(":") if size > 1 else new for _, new in run)
    return None


def _rewrite_contents(raw: bytes, path: str, labels: dict) -> bytes:
    """A label whose heading was translated takes its translation; links and the other labels stay."""
    root, changed = _xml(raw), False
    for entry in root.iter():
        if _local(entry.tag) == "navPoint":
            held = next((e for e in entry if _local(e.tag) == "navLabel"), None)
            held = next((e for e in held if _local(e.tag) == "text"), None) if held is not None else None
            link = next((e.get("src") for e in entry if _local(e.tag) == "content"), None)
        elif _local(entry.tag) == "a":
            held, link = entry, entry.get("href")
        else:
            continue
        try:
            target = _archive_path(posixpath.dirname(path), link or "")
        except EpubArchiveError:
            continue
        label = _translated_label("".join(held.itertext()), labels.get(target, [])) if held is not None else None
        if label:
            held[:], held.text, changed = [], label, True
    if not changed:
        return raw
    _set_rtl_attributes(root)
    if _local(root.tag) == "ncx":
        root.set("{http://www.w3.org/XML/1998/namespace}lang", target_languages.current().html_lang)
        for el in root.iter():      # written without a prefix: some readers look for the bare names
            el.tag = el.tag.replace("{%s}" % _NCX, "")
        root.set("xmlns", _NCX)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def _rewrite_chapter(raw: bytes, nodes: list, units_by_node_id: dict, translations: dict, limitations: list,
                     walk: int, emptied=frozenset()):
    root, body = _chapter_body(raw)
    blocks = _text_blocks(body, walk)

    manifest = []
    for node in nodes:
        el = blocks[node["element_index"]][0]
        unit_id = units_by_node_id[node["node_id"]]
        record = translations.get(unit_id)
        if record is None and unit_id in emptied and not node["has_media"]:
            for child in list(el):
                el.remove(child)
            el.text = None
            manifest.append({"unit_id": unit_id, "node_ids": [node["node_id"]], "kind": node["kind"],
                              "rendered": False, "translated": True, "reason": "merged_into_neighbour"})
            continue
        if record is None:
            limitations.append({
                "kind": "missing_translation", "unit_id": unit_id, "node_id": node["node_id"],
                "detail": "no translation supplied; left in its original source language",
            })
            manifest.append({"unit_id": unit_id, "node_ids": [node["node_id"]], "kind": node["kind"],
                              "rendered": True, "translated": False})
            continue
        _apply_translation_to_element(el, record["text"], node, unit_id, limitations, walk)
        manifest.append({
            "unit_id": unit_id, "node_ids": [node["node_id"]], "kind": node["kind"],
            "rendered": True, "translated": True,
            "approved": record.get("approved", False), "status": record.get("status", "unreviewed"),
        })

    _set_rtl_attributes(root)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True), manifest
