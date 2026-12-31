"""COMIC-A local text/balloon detection (audit/contracts/comic_translation.md).

Pure Pillow + stdlib. A grayscale copy (long edge about 1200 px) is binarised into
dark ink and light fill. Glyph-sized dark components are grouped either by the
enclosed light region around them (a balloon/caption: a plain candidate with an
``interior``) or, on art, into row-aligned clusters (not plain). Coordinates are
mapped back to the original image. Candidates are the plain dicts of
``comic_records.validate_candidate``.
"""
from __future__ import annotations

import math
import re
import statistics
from bisect import bisect_right
from collections import Counter

from PIL import Image, ImageChops, ImageDraw, ImageFilter

DETECT_VERSION = "comic-detect@7"  # part of every paid call's identity: raise it when detect_candidates changes
WORK_EDGE = 1200          # long edge of the analysis copy
LIGHT = 200               # gray >= LIGHT is fill
MAX_DARK = 110            # gray < min(Otsu, MAX_DARK) is ink
GLYPH_MAX = 0.12          # glyph w/h limit as a share of the long edge
GLYPH_FILL = 0.10         # min ink area / bbox area of a glyph
REGION_SHARE = 0.25       # max share of the page for a balloon/caption
REGION_TEXT_RATIO = 60    # max region area / text bbox area
TAIL_WIDTH = 0.5          # rows narrower than this share of the widest row end the interior
ART_CLUSTER_SHARE = 0.03  # a "lettering on art" cluster larger than this share of the page is hatching
SNAP_MARGIN = 0.012       # crop margin around a model box, share of the page's long edge
SNAP_DARK = (60, 200)     # full-resolution ink threshold limits (Otsu of the crop between them)
RING_LIGHT = 0.6          # share of light pixels in a thin ring around the lettering for a plain background
RING_BALLOON = 0.35       # lower share still taken as a balloon with a busy or jagged edge (ink-only erase)
BALLOON_INK = 180         # gray below it is a drawn line or a letter when balloons are measured
LETTER_MAX = 0.05         # letter height limit there, as a share of the long edge
_RUN = re.compile(b"\xff+")


def _otsu(histogram):
    total = sum(histogram)
    weighted = sum(i * c for i, c in enumerate(histogram))
    best, threshold, w0, sum0 = -1.0, 128, 0, 0
    for i, count in enumerate(histogram):
        w0 += count
        if not w0 or w0 == total:
            continue
        sum0 += i * count
        m0, m1 = sum0 / w0, (weighted - sum0) / (total - w0)
        between = w0 * (total - w0) * (m0 - m1) ** 2
        if between > best:
            best, threshold = between, i
    if best < 0:
        return threshold
    # Ink is what is darker than the threshold: with no greys between the two (a page of pure black
    # and white) it lies halfway, not on the black itself.
    return (threshold + next(i for i in range(threshold + 1, len(histogram)) if histogram[i])) // 2


def _runs(mask):
    w, h = mask.size
    data = mask.tobytes()
    return [[(m.start(), m.end()) for m in _RUN.finditer(data[y * w:(y + 1) * w])] for y in range(h)]


def _label(rows, eight):
    """Connected components of row runs. Returns (run ids per row, {root: [x0, y0, x1, y1, area]})."""
    parent = []

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    e = 1 if eight else 0
    ids, prev, pids = [], [], []
    for runs in rows:
        cur, j = [], 0
        for a, b in runs:
            lab = len(parent)
            parent.append(lab)
            while j < len(prev) and prev[j][1] + e <= a:
                j += 1
            k = j
            while k < len(prev) and prev[k][0] < b + e:
                ra, rb = find(lab), find(pids[k])
                if ra != rb:
                    parent[rb] = ra
                k += 1
            cur.append(lab)
        ids.append(cur)
        prev, pids = runs, cur
    stats = {}
    for y, (runs, row_ids) in enumerate(zip(rows, ids)):
        for i, (a, b) in enumerate(runs):
            root = find(row_ids[i])
            row_ids[i] = root
            st = stats.get(root)
            if st is None:
                stats[root] = [a, y, b, y + 1, b - a]
            else:
                st[0] = min(st[0], a)
                st[2] = max(st[2], b)
                st[3] = y + 1
                st[4] += b - a
    return ids, stats


def _union(boxes):
    return [min(b[0] for b in boxes), min(b[1] for b in boxes),
            max(b[2] for b in boxes), max(b[3] for b in boxes)]


def _group_lines(glyphs):
    """Glyph boxes -> lines (lists) by vertical overlap, top to bottom."""
    lines = []  # [y0, y1, members]
    for g in sorted(glyphs, key=lambda g: (g[1] - g[3], g[0], g[1])):  # tall glyphs seed the lines
        height = max(1, g[3] - g[1])
        for line in lines:
            overlap = min(g[3], line[1]) - max(g[1], line[0])
            if overlap >= 0.5 * height or (overlap > 0 and height < 0.5 * (line[1] - line[0])):
                line[0], line[1] = min(line[0], g[1]), max(line[1], g[3])
                line[2].append(g)
                break
        else:
            lines.append([g[1], g[3], [g]])
    return sorted(lines, key=lambda line: line[0] + line[1])


def _main_text(glyphs):
    """Glyphs of the text block: the fullest line plus lines close below/above it.

    Drops stray ink inside a balloon (fragments of a faint tail outline, specks)."""
    lines = _group_lines(glyphs)
    anchor = max(lines, key=lambda line: len(line[2]))
    kept, box = [anchor], _union(anchor[2])
    reach = max(2, anchor[1] - anchor[0])
    changed = True
    while changed:
        changed = False
        for line in lines:
            if line in kept:
                continue
            gap = max(line[0] - box[3], box[1] - line[1])
            members = _union(line[2])
            if gap <= reach and min(members[2], box[2]) > max(members[0], box[0]):
                kept.append(line)
                box = _union([box, members])
                changed = True
    return [g for line in kept for g in line[2]]


class _Analysis:
    def __init__(self, image):
        self.image = image
        self.width, self.height = image.size
        gray = image.convert("L")
        self.gray = gray
        scale = min(1.0, WORK_EDGE / max(self.width, self.height))
        self.w = max(1, round(self.width * scale))
        self.h = max(1, round(self.height * scale))
        small = gray if (self.w, self.h) == gray.size else gray.resize((self.w, self.h), Image.BOX)
        self.sx, self.sy = self.width / self.w, self.height / self.h
        self.dark_threshold = max(20, min(_otsu(small.histogram()), MAX_DARK))
        threshold = self.dark_threshold
        dark = small.point(lambda v: 255 if v < threshold else 0)
        light = small.point(lambda v: 255 if v >= LIGHT else 0).filter(ImageFilter.MinFilter(3))
        self.light_rows = _runs(light)
        self.light_starts = [[r[0] for r in runs] for runs in self.light_rows]
        self.light_ids, self.light_stats = _label(self.light_rows, False)
        _, dark_stats = _label(_runs(dark), True)
        limit = GLYPH_MAX * max(self.w, self.h)
        self.glyphs = []
        for x0, y0, x1, y1, area in dark_stats.values():
            w, h = x1 - x0, y1 - y0
            if area >= 2 and max(w, h) >= 2 and w <= limit and h <= limit and area / (w * h) >= GLYPH_FILL:
                self.glyphs.append((x0, y0, x1, y1))
        self.glyphs.sort(key=lambda g: (g[1], g[0]))

    # -- light regions ----------------------------------------------------------------------
    def light_label(self, x, y):
        if not (0 <= x < self.w and 0 <= y < self.h):
            return None
        i = bisect_right(self.light_starts[y], x) - 1
        if i >= 0 and x < self.light_rows[y][i][1]:
            return self.light_ids[y][i]
        return None

    def glyph_label(self, g):
        """Light region around a glyph (majority of samples on a ring 3 px outside its box)."""
        x0, y0, x1, y1 = g[0] - 3, g[1] - 3, g[2] + 3, g[3] + 3
        votes = Counter()
        for k in range(6):
            x = x0 + (x1 - x0) * k // 5
            y = y0 + (y1 - y0) * k // 5
            for point in ((x, y0), (x, y1), (x0, y), (x1, y)):
                label = self.light_label(*point)
                if label is not None:
                    votes[label] += 1
        return votes.most_common(1)[0][0] if votes else None

    def region_ok(self, label, text=None):
        x0, y0, x1, y1, area = self.light_stats[label]
        if x0 <= 1 or y0 <= 1 or x1 >= self.w - 1 or y1 >= self.h - 1:
            return False  # leaks to the page edge
        if area > REGION_SHARE * self.w * self.h:
            return False
        return text is None or area <= REGION_TEXT_RATIO * max(1, (text[2] - text[0]) * (text[3] - text[1]))

    def row_spans(self, label):
        st = self.light_stats[label]
        spans = {}
        for y in range(st[1], st[3]):
            ids = self.light_ids[y]
            mine = [self.light_rows[y][i] for i in range(len(ids)) if ids[i] == label]
            if mine:
                spans[y] = (mine[0][0], mine[-1][1])
        return spans

    def interior(self, label, text, step):
        """Sampled light spans of the region holding ``text`` (working-copy box); None if they do not."""
        if not self.region_ok(label, text):
            return None
        spans = self.row_spans(label)
        rows = range(text[1], text[3])
        covered = sum(1 for y in rows if y in spans and spans[y][0] <= text[0] + 1 and spans[y][1] >= text[2] - 1)
        if not rows or covered < 0.9 * len(rows):
            return None
        widest = max(b - a for a, b in spans.values())
        lo, hi = text[1], text[3]
        while lo - 1 in spans and spans[lo - 1][1] - spans[lo - 1][0] >= TAIL_WIDTH * widest:
            lo -= 1
        while hi in spans and spans[hi][1] - spans[hi][0] >= TAIL_WIDTH * widest:
            hi += 1
        top = self.orig_box(text)[1]
        y, out = top, []
        while y - step >= math.ceil(lo * self.sy) + 1:
            y -= step
        while y <= math.floor(hi * self.sy) - 1:
            r0 = min(self.h - 1, int(y / self.sy))
            r1 = min(self.h - 1, r0 + 1)
            if r0 in spans and r1 in spans:
                a, b = max(spans[r0][0], spans[r1][0]), min(spans[r0][1], spans[r1][1])
                x0, x1 = math.ceil(a * self.sx) + 1, math.floor(b * self.sx) - 1
                if x1 > x0:
                    out.append([y, x0, x1])
            y += step
        return {"step": step, "rows": out} if out else None

    # -- geometry / colour ------------------------------------------------------------------
    def orig_box(self, box):
        """Working-copy box -> original pixels, tightened to the ink (dark pixels within 2 px)."""
        x0, y0 = max(0, math.floor(box[0] * self.sx)), max(0, math.floor(box[1] * self.sy))
        x1, y1 = min(self.width, math.ceil(box[2] * self.sx)), min(self.height, math.ceil(box[3] * self.sy))
        wide = (max(0, x0 - 2), max(0, y0 - 2), min(self.width, x1 + 2), min(self.height, y1 + 2))
        threshold = self.dark_threshold
        ink = self.gray.crop(wide).point(lambda v: 255 if v < threshold else 0).getbbox()
        if ink:
            x0, y0, x1, y1 = wide[0] + ink[0], wide[1] + ink[1], wide[0] + ink[2], wide[1] + ink[3]
        return [x0, y0, max(x1, x0 + 1), max(y1, y0 + 1)]

    def line_height(self, glyphs):
        lines = _group_lines(glyphs)
        full = [line for line in lines if len(line[2]) >= 2]
        if len(full) >= 2:
            centres = [(line[0] + line[1]) / 2 for line in full]
            pitch = statistics.median(b - a for a, b in zip(centres, centres[1:]))
        else:
            pitch = 1.5 * max(line[1] - line[0] for line in lines)
        return round(max(1.0, pitch * self.sy), 1)

    def _median_colour(self, points):
        pixels = self.rgb.load()
        samples = [pixels[x, y] for x, y in points if 0 <= x < self.width and 0 <= y < self.height]
        samples = [p for p in samples if (p[0] * 299 + p[1] * 587 + p[2] * 114) // 1000 >= 60]
        if not samples:
            return [255, 255, 255]
        return [int(statistics.median(p[c] for p in samples)) for c in range(3)]

    @property
    def rgb(self):
        if not hasattr(self, "_rgb"):
            self._rgb = self.image.convert("RGB")
        return self._rgb

    def fill_colour(self, interior):
        rows = interior["rows"]
        points = []
        for y, x0, x1 in rows[:: max(1, len(rows) // 30)]:
            stride = max(2, (x1 - x0) // 80)
            points.extend((x, y) for x in range(x0, x1, stride))
        return self._median_colour(points)

    def ring_colour(self, box):
        pad = max(3, (box[3] - box[1]) // 4)
        points = []
        for d in (pad, 2 * pad):
            x0, y0, x1, y1 = box[0] - d, box[1] - d, box[2] + d, box[3] + d
            stride = max(2, (x1 - x0) // 80)
            for x in range(x0, x1, stride):
                points += [(x, y0), (x, y1)]
            for y in range(y0, y1, stride):
                points += [(x0, y), (x1, y)]
        return self._median_colour(points)


def _candidate(an, glyphs, interior, background, confidence):
    return {"bbox": an.orig_box(_union(glyphs)), "interior": interior, "background": background,
            "plain_background": interior is not None, "line_height": an.line_height(glyphs),
            "confidence": confidence}


def _step(an, glyphs):
    return max(2, round(an.line_height(glyphs) / 6))


def _row_clusters(glyphs):
    """Unassigned glyphs (sorted by their top) -> clusters of row-aligned glyphs (>= 3 in a row),
    for lettering on art."""
    parent = list(range(len(glyphs)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i, a in enumerate(glyphs):
        for j in range(i + 1, len(glyphs)):
            b = glyphs[j]
            if b[1] >= a[3]:
                break         # below a, as are all that follow (a screentone page has 10,000+ dots)
            ha, hb = a[3] - a[1], b[3] - b[1]
            gap = max(a[0], b[0]) - min(a[2], b[2])
            overlap = min(a[3], b[3]) - max(a[1], b[1])
            if gap <= max(ha, hb) and overlap >= 0.5 * min(ha, hb) and max(ha, hb) <= 4 * min(ha, hb) + 4:
                parent[find(j)] = find(i)
    groups = {}
    for i, g in enumerate(glyphs):
        groups.setdefault(find(i), []).append(g)
    lines = [m for m in groups.values() if sum(1 for g in m if g[3] - g[1] >= 5) >= 3]
    # stack lines of one block (close vertically, overlapping horizontally)
    merged = []
    for line in sorted(lines, key=lambda m: min(g[1] for g in m)):
        box = _union(line)
        height = statistics.median(g[3] - g[1] for g in line)
        for block in merged:
            bb = _union(block)
            if box[1] - bb[3] <= height and min(box[2], bb[2]) > max(box[0], bb[0]):
                block.extend(line)
                break
        else:
            merged.append(list(line))
    return merged


def detect_candidates(image):
    """Text candidates of a page image, top to bottom then left to right."""
    an = _Analysis(image)
    by_label, unassigned = {}, []
    for g in an.glyphs:
        label = an.glyph_label(g)
        if label is None or not an.region_ok(label):
            unassigned.append(g)
        else:
            by_label.setdefault(label, []).append(g)
    found = []
    for label, glyphs in by_label.items():
        glyphs = _main_text(glyphs)
        interior = an.interior(label, _union(glyphs), _step(an, glyphs))
        if interior is None:
            unassigned.extend(by_label[label])
            continue
        found.append(_candidate(an, glyphs, interior, an.fill_colour(interior),
                                0.95 if len(glyphs) >= 3 else 0.8))
    for cluster in _row_clusters(sorted(unassigned, key=lambda g: (g[1], g[0]))):
        box = an.orig_box(_union(cluster))
        if (box[2] - box[0]) * (box[3] - box[1]) > ART_CLUSTER_SHARE * an.width * an.height:
            continue  # dense hatching, not lettering; missed lettering is added by the model
        found.append(_candidate(an, cluster, None, an.ring_colour(box), 0.6))
    found.sort(key=lambda c: (c["bbox"][1], c["bbox"][0]))
    return found


def _pitch(glyphs):
    """Median distance between lettering lines (1.5x the line height for a single line)."""
    lines = _group_lines(glyphs)
    full = [line for line in lines if len(line[2]) >= 2]
    if len(full) >= 2:
        centres = [(line[0] + line[1]) / 2 for line in full]
        return float(statistics.median(b - a for a, b in zip(centres, centres[1:])))
    return 1.5 * max(line[1] - line[0] for line in lines)


def _lettering(dark, box):
    """``(core, grow)``: glyph components of the lettering block in ``box`` (crop
    coordinates) and a function returning the block grown to neighbouring glyphs the box cut
    off (used on plain backgrounds only). Components touching the crop edge (balloon
    outlines, panel borders, long hatching) are never lettering."""
    cw, ch = dark.size
    _, stats = _label(_runs(dark), True)
    ink = {tuple(st[:4]): st[4] for st in stats.values()
           if st[0] > 0 and st[1] > 0 and st[2] < cw and st[3] < ch and st[4] >= 3}
    parts = list(ink)
    inside = [g for g in parts if box[0] <= (g[0] + g[2]) / 2 < box[2] and box[1] <= (g[1] + g[3]) / 2 < box[3]]
    if not inside:
        return [], None

    def block(height):
        kept = [g for g in inside if g[3] - g[1] <= 3 * height + 2]
        return _main_text(kept) if kept else []

    def share(parts):
        b = _union(parts)
        return (b[2] - b[0]) * (b[3] - b[1]) / ((box[2] - box[0]) * (box[3] - box[1]))
    height = statistics.median(g[3] - g[1] for g in inside)
    core = block(height)
    if core and (share(core) < 0.1 or sum(ink[g] for g in core) < 0.5 * sum(ink[g] for g in inside)):
        # Dots and specks (of "LA MADRE QUE...", or of the shading beside a balloon) outnumber the
        # letters and make them look too tall to be lettering; the letters hold the ink, so take
        # the height at half of it.
        half = sum(ink[g] for g in inside) / 2
        for g in sorted(inside, key=lambda g: g[3] - g[1]):
            half -= ink[g]
            if half <= 0:
                height = max(height, 0.5 * (g[3] - g[1]))
                break
        core = block(height)
    if not core:
        return [], None
    # kanji fall apart into small strokes: a letter is about as large as the largest piece
    height = max(height, 0.8 * max(g[3] - g[1] for g in core))
    # growth stays near the given box sideways (the model's split between neighbouring balloons
    # wins) but may follow stacked lines a model box cut off at its top or bottom
    near, stacked = 0.75 * height, 2.5 * height
    reachable = [g for g in parts if box[0] - near <= (g[0] + g[2]) / 2 < box[2] + near
                 and box[1] - stacked <= (g[1] + g[3]) / 2 < box[3] + stacked]
    return core, (lambda: _grow(core, reachable, height))


def _grow(core, parts, height):
    kept = set(core)
    others = [g for g in parts if g not in kept and g[3] - g[1] <= 2.5 * height + 2]
    reach = 0.6 * height + 1
    grown = True
    while grown:
        grown = False
        block = _union(list(kept))
        for g in others:
            if g in kept:
                continue
            gap = max(block[0] - g[2], g[0] - block[2], block[1] - g[3], g[1] - block[3])
            if gap <= reach:
                kept.add(g)
                grown = True
    return sorted(kept, key=lambda g: (g[1], g[0]))


def _letter_pitch(glyphs):
    """Line pitch from the letters themselves: 1.5x the median height of the letter-sized
    components (accents and specks, under 40% of the tallest, left out). Independent of how
    the lines are spaced or whether they touch."""
    heights = [g[3] - g[1] for g in glyphs]
    tallest = max(heights)
    letters = [h for h in heights if h >= 0.4 * tallest]
    pitch = 1.5 * statistics.median(letters)
    # Lower-case prose: letter height is the x-height and underestimates the pitch. With at
    # least three clear lines the measured line distance is used when it stays plausible.
    lines = [line for line in _group_lines(glyphs) if len(line[2]) >= 3]
    if len(lines) >= 3:
        measured = _pitch(glyphs)
        if pitch < measured <= 2.2 * pitch:
            return measured
    return pitch


def _words(glyphs, offset):
    """Word boxes (page coordinates) of the lettering: glyphs joined when they overlap
    vertically by half their height and are less than ~0.6 letter heights apart. Follows
    slanted and L-shaped lettering far more closely than one bounding box."""
    import statistics
    if not glyphs:
        return []
    height = statistics.median(g[3] - g[1] for g in glyphs)
    parent = list(range(len(glyphs)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for i, a in enumerate(glyphs):
        for j in range(i + 1, len(glyphs)):
            b = glyphs[j]
            overlap = min(a[3], b[3]) - max(a[1], b[1])
            gap = max(a[0], b[0]) - min(a[2], b[2])
            centres = abs((a[1] + a[3]) - (b[1] + b[3])) / 2
            if (overlap >= 0.5 * min(a[3] - a[1], b[3] - b[1], height) and gap <= 0.6 * height
                    and centres <= 0.45 * height):          # same line, also when slanted
                parent[find(j)] = find(i)
    groups = {}
    for i, g in enumerate(glyphs):
        groups.setdefault(find(i), []).append(g)
    return [[min(g[0] for g in m) + offset[0], min(g[1] for g in m) + offset[1],
             max(g[2] for g in m) + offset[0], max(g[3] for g in m) + offset[1]] for m in groups.values()]


def _letter_words(words, line_height):
    """Words of letter height only: chains of outline strokes (a jagged balloon edge) are far
    taller than a line, specks of hatching far smaller. A flat stroke counts by its width: a dash,
    or a letter made of flat strokes."""
    kept = [w for w in words
            if 0.3 * line_height <= max(w[2] - w[0], w[3] - w[1]) and w[3] - w[1] <= 2.2 * line_height]
    return kept or words


def _light_runs(row_bytes):
    return [(m.start(), m.end()) for m in _RUN.finditer(row_bytes)]


def _free_space(gray, bbox, line_height, light_level, letters=None):
    """Interior rows: per sampled row, the light run around the lettering, inside a window
    around it. Rows above/below the lettering count while their run still spans at least half
    its width (the balloon outline ends it); no closed outline is needed."""
    width, height = gray.size
    bw = bbox[2] - bbox[0]
    mh, mv = int(round(max(0.3 * bw, 1.5 * line_height))), int(round(line_height))
    window = (max(0, bbox[0] - mh), max(0, bbox[1] - mv), min(width, bbox[2] + mh), min(height, bbox[3] + mv))
    light = gray.crop(window).point(lambda v: 255 if v >= light_level else 0)
    # the lettering itself counts as free space: its word boxes, not its bounding box (slanted
    # lettering's bounding box can reach over art, e.g. a TV drawn beside the words)
    grow = int(round(0.6 * line_height)) if letters else 0     # closes the gaps between words
    for b in letters or [bbox]:
        light.paste(255, (max(0, max(bbox[0], b[0] - grow) - window[0]), max(0, max(bbox[1], b[1] - grow) - window[1]),
                          max(0, min(bbox[2], b[2] + grow) - window[0]), max(0, min(bbox[3], b[3] + grow) - window[1])))
    data, ww = light.tobytes(), light.width
    step = max(2, int(round(line_height / 6)))
    lx0, lx1 = bbox[0] - window[0], bbox[2] - window[0]

    def span(y):
        runs = _light_runs(data[(y - window[1]) * ww:(y - window[1] + 1) * ww])
        best = max(runs, key=lambda r: min(r[1], lx1) - max(r[0], lx0), default=None)
        if best is None or min(best[1], lx1) - max(best[0], lx0) < (lx1 - lx0) / 2:
            return None
        a, b = best
        a, b = (a + 2 if a > 0 else a), (b - 2 if b < ww else b)
        return [y, window[0] + a, window[0] + b] if b > a else None

    first = bbox[1] - ((bbox[1] - window[1]) // step) * step
    ys = list(range(first, window[3], step))
    inner = [i for i, y in enumerate(ys) if bbox[1] <= y < bbox[3]]
    if not inner:
        inner = [min(range(len(ys)), key=lambda i: abs(ys[i] - bbox[1]))]
    rows = {ys[i]: span(ys[i]) for i in inner}
    sampled = set(ys)
    # walk outwards one pixel row at a time so a thin outline between samples ends the interior
    for direction, limit in ((-1, window[1] - 1), (1, window[3])):
        y = (ys[inner[0]] if direction < 0 else ys[inner[-1]]) + direction
        while y != limit:
            row = span(y)
            if row is None:
                break
            if y in sampled:
                rows[y] = row
            y += direction
    out = [rows[y] for y in sorted(rows) if rows[y] is not None]
    return {"step": step, "rows": out} if out else None


def _shaped(interior, lines, line_height):
    """Interior rows narrowed to the SHAPE of the original lettering: each sampled row keeps
    the free span only within the nearest lettering line's extent (plus a margin), and rows
    more than half a line above or below the lettering are dropped. The letterer already fit
    the text to the balloon (oval, diamond, tail), so the translation follows that shape and
    never reaches an open outline. ``lines``: [(y0, y1, x0, x1)] in page coordinates."""
    margin = max(4, int(round(0.8 * line_height)))
    reach = 0.8 * line_height
    top, bottom = lines[0][0], lines[-1][1]
    rows = []
    for y, a, b in interior["rows"]:
        if y < top - reach or y > bottom + reach:
            continue
        def dist(line):
            return 0 if line[0] <= y < line[1] else min(abs(y - line[0]), abs(y - line[1]))
        best = min(dist(line) for line in lines)
        # every line about as near (a row between two lines) counts, not just the first found
        near = [line for line in lines if dist(line) <= best + 0.5 * line_height]
        a, b = max(a, min(line[2] for line in near) - margin), min(b, max(line[3] for line in near) + margin)
        if b > a:
            rows.append([y, a, b])
    return {"step": interior["step"], "rows": rows} if rows else None


def snap_region(image, bbox):
    """Candidate for a model-supplied lettering box (possibly loose or a little off): the
    bbox is tightened to the lettering's glyphs, the background is plain when the ring around
    the lettering is mostly light, and a plain region's interior is the free light space
    around the lettering (balloon outlines need not be closed)."""
    gray = image.convert("L")
    width, height = gray.size
    x0, y0 = min(max(0, int(bbox[0])), width - 1), min(max(0, int(bbox[1])), height - 1)
    x1, y1 = min(max(x0 + 1, int(bbox[2])), width), min(max(y0 + 1, int(bbox[3])), height)
    margin = max(4, int(round(SNAP_MARGIN * max(width, height))))
    crop_box = (max(0, x0 - margin), max(0, y0 - margin), min(width, x1 + margin), min(height, y1 + margin))
    crop = gray.crop(crop_box)
    threshold = max(SNAP_DARK[0], min(_otsu(crop.histogram()), SNAP_DARK[1]))
    dark = crop.point(lambda v: 255 if v < threshold else 0)
    glyphs, grow = _lettering(dark, (x0 - crop_box[0], y0 - crop_box[1], x1 - crop_box[0], y1 - crop_box[1]))
    rgb = image.convert("RGB")
    if not glyphs:
        box = [x0, y0, x1, y1]
        ring = _ring(gray, rgb, box, max(3, (y1 - y0) // 4))
        return {"bbox": box, "interior": None, "background": ring["colour"],
                "plain_background": _flat(gray, box), "line_height": float(max(1, (y1 - y0) // 2)),
                "confidence": 0.2}
    def placed(parts):
        box = _union(parts)
        return [box[0] + crop_box[0], box[1] + crop_box[1], box[2] + crop_box[0], box[3] + crop_box[1]]
    tight = placed(glyphs)
    line_height = round(max(1.0, _letter_pitch(glyphs)), 1)
    ring = _ring(gray, rgb, tight, max(2, int(round(0.2 * line_height))))
    if ring["light_share"] >= RING_BALLOON:
        grown = grow()
        tight = placed(grown)
        line_height = round(max(1.0, _letter_pitch(grown)), 1)
        level = int((threshold + sum(ring["light_colour"]) / 3) / 2)
        words = _letter_words(_words(grown, crop_box), line_height)
        interior = _free_space(gray, tight, line_height, level, words)
        balloon = interior          # the whole free light area: what is erased, and room for overflow
        if interior is not None:
            lines = [(line[0] + crop_box[1], line[1] + crop_box[1], min(g[0] for g in line[2]) + crop_box[0],
                      max(g[2] for g in line[2]) + crop_box[0]) for line in _group_lines(grown)]
            interior = _shaped(interior, lines, line_height)
        if interior is not None:
            return {"bbox": tight, "interior": interior, "background": ring["light_colour"],
                    "plain_background": True, "line_height": line_height, "confidence": 0.9,
                    "balloon": balloon, "words": words}
    return {"bbox": tight, "interior": None, "background": ring["colour"], "plain_background": False,
            "line_height": line_height, "confidence": 0.6}


class Balloons:
    """The balloons of a page, measured from the drawing itself: closed areas between the drawn
    lines, with the lettering taken as part of the area. Tells where a balloon really is, also when
    the box the model gave for its lettering is off or covers a part of it."""

    def __init__(self, image):
        gray = image.convert("L")
        self.width, self.height = gray.size
        scale = min(1.0, WORK_EDGE / max(gray.size))
        self.w, self.h = max(1, round(self.width * scale)), max(1, round(self.height * scale))
        self.sx, self.sy = self.width / self.w, self.height / self.h
        small = gray.resize((self.w, self.h), Image.BOX)
        ink = small.point(lambda v: 255 if v < BALLOON_INK else 0)
        self._divide(ink)
        heavy = self._heavy(small)
        for box, letters in heavy:             # without the grey rim that joins them to other ink
            ink.paste(0, box, letters.filter(ImageFilter.MaxFilter(5)))
        for box, letters in heavy:
            ink.paste(255, box, letters)
        if heavy:
            self._divide(ink)

    def _divide(self, ink):
        """The areas between the drawn lines of ``ink``, and the letters each of them holds."""
        runs = _runs(ink)
        ids, stats = _label(runs, True)
        edge = max(self.w, self.h)
        marks = {root: st for root, st in stats.items()
                 if st[2] - st[0] <= GLYPH_MAX * edge and st[3] - st[1] <= LETTER_MAX * edge}
        for root in [r for r, st in marks.items() if st[2] - st[0] > 20 and st[3] - st[1] > 20]:
            a = marks[root]                    # a small balloon's own (thin) outline holds its letters
            if a[4] < 0.3 * (a[2] - a[0]) * (a[3] - a[1]) and sum(
                    a[0] < b[0] and a[1] < b[1] and a[2] > b[2] and a[3] > b[3] for b in marks.values()) >= 3:
                del marks[root]
        lines = Image.new("L", (self.w, self.h), 255)
        draw = ImageDraw.Draw(lines)
        for y, (row, row_ids) in enumerate(zip(runs, ids)):
            for (a, b), root in zip(row, row_ids):
                if root not in marks:
                    draw.line([(a, y), (b - 1, y)], fill=0)
        self.rows = _runs(lines.filter(ImageFilter.MinFilter(3)))
        self.ids, self.areas = _label(self.rows, False)
        self.letters = {}                      # area -> its letters (page coordinates)
        for x0, y0, x1, y1, size in marks.values():
            area = self._area((x0 + x1) // 2, (y0 + y1) // 2)
            if area is not None and size >= 2:
                self.letters.setdefault(area, []).append(
                    (math.floor(x0 * self.sx), math.floor(y0 * self.sy),
                     min(self.width, math.ceil(x1 * self.sx)), min(self.height, math.ceil(y1 * self.sy))))

    def _heavy(self, small):
        """``[(box, mask)]`` per area: heavy letters well inside it, which ran together or into the
        outline. One next to another area may be the outline itself and is left alone."""
        runs = _runs(small.point(lambda v: 255 if v < MAX_DARK else 0))
        ids, stats = _label(runs, True)
        edge = max(self.w, self.h)
        inside = {}
        for root, (x0, y0, x1, y1, size) in stats.items():
            w, h = x1 - x0, y1 - y0
            if min(w, h) < 8 or w > GLYPH_MAX * edge or h > LETTER_MAX * edge or size < 0.28 * w * h:
                continue
            area = self._around(x0, y0, x1, y1)
            if area is not None:
                inside.setdefault(area, set()).add(root)
        found = []
        for area, roots in inside.items():
            x0, y0, x1, y1, _ = self.areas[area]
            box = (max(0, x0 - 8), max(0, y0 - 8), min(self.w, x1 + 8), min(self.h, y1 + 8))
            size = (box[2] - box[0], box[3] - box[1])
            letters, others = Image.new("L", size, 0), Image.new("L", size, 0)

            def paint(mask, rows, row_ids, wanted):
                draw = ImageDraw.Draw(mask)
                for y in range(box[1], box[3]):
                    for (a, b), i in zip(rows[y], row_ids[y]):
                        if wanted(i):
                            draw.line([(a - box[0], y - box[1]), (b - 1 - box[0], y - box[1])], fill=255)
            paint(others, self.rows, self.ids, lambda i: i != area and self.areas[i][4] >= 200)
            near = others.filter(ImageFilter.MaxFilter(7)).load()
            touching = {i for y in range(box[1], box[3]) for (a, b), i in zip(runs[y], ids[y])
                        if i in roots and any(
                            near[x - box[0], y - box[1]] for x in range(max(a, box[0]), min(b, box[2])))}
            paint(letters, runs, ids, lambda i: i in roots and i not in touching)
            found.append((box, letters))
        return found

    def _around(self, x0, y0, x1, y1):
        """The area that a box (working pixels) lies in, judged by the points around it, or None."""
        around = Counter()
        for k in range(6):
            x, y = x0 - 4 + (x1 - x0 + 7) * k // 5, y0 - 4 + (y1 - y0 + 7) * k // 5
            around.update(self._area(*p) for p in ((x, y0 - 4), (x, y1 + 3), (x0 - 4, y), (x1 + 3, y))
                          if 0 <= p[0] < self.w and 0 <= p[1] < self.h)
        around.pop(None, None)
        area = max(around, key=around.get, default=None)
        return area if around[area] >= 8 else None

    def _area(self, x, y):
        """The closed area at a point of the working copy; None on a line, for an area open to the
        page's edge and for one too large to be a balloon."""
        for (a, b), area in zip(self.rows[y], self.ids[y]):
            if a <= x < b:
                x0, y0, x1, y1, size = self.areas[area]
                closed = x0 > 1 and y0 > 1 and x1 < self.w - 1 and y1 < self.h - 1
                return area if closed and size <= REGION_SHARE * self.w * self.h else None
        return None

    def holding(self, box):
        """``{area: number of its letters in box}``."""
        found = {area: len(_within(letters, box)) for area, letters in self.letters.items()}
        return {area: n for area, n in found.items() if n}

    def text_box(self, area, least=6):
        """The lettering of an area no larger than a balloon or caption around it, else None."""
        text = _main_text(self.letters[area])
        box, sizes = _union(text), [(g[2] - g[0]) * (g[3] - g[1]) for g in text]
        room = (box[2] - box[0]) * (box[3] - box[1])
        # drawn figures: scattered marks, or one big shape among specks
        if len(text) < least or sum(sizes) < 0.42 * room or max(sizes) > 0.5 * sum(sizes):
            return None
        return list(box) if self.areas[area][4] * self.sx * self.sy <= 4 * room else None

    def length(self, area):
        """About how many letters the area holds, also when some of them touch."""
        text = _main_text(self.letters[area])
        heights = sorted(g[3] - g[1] for g in text)
        return sum(g[2] - g[0] for g in text) / max(1, heights[len(heights) * 3 // 4])

    def measure(self, regions):
        """Give every region of a balloon all the lettering that belongs to it: the letters in its
        box and those that follow them inside the same balloon, each to the nearest region. A
        region whose balloon is not found keeps its own measurement. Returns the measured ones."""
        members, measured = {}, []
        for region in regions:
            votes = self.holding(region["bbox"])
            if votes:
                members.setdefault(max(votes, key=lambda a: (votes[a], self.areas[a][4])), []).append(region)
        for area, group in members.items():
            taken = {}
            for i, region in enumerate(group):
                b = region["bbox"]
                for g in _within(self.letters[area], b):
                    away = abs(g[1] + g[3] - b[1] - b[3])
                    if g not in taken or away < taken[g][1]:
                        taken[g] = (i, away)
            taken = {g: i for g, (i, _) in taken.items()}
            sizes, tall = [], []               # tall: kanji beside kana and small readings
            for i in range(len(group)):
                heights = sorted(g[3] - g[1] for g, k in taken.items() if k == i)
                sizes.append(max(statistics.median(heights), 0.4 * heights[-1]) if heights else 0)
                tall.append(1.4 * heights[-1] if heights else 0)
            edge = list(taken)
            while edge:                        # line after line, away from the letters already held
                reached = {}
                for g in self.letters[area]:
                    if g in taken:
                        continue
                    near = [(max(t[0] - g[2], g[0] - t[2], t[1] - g[3], g[1] - t[3]), taken[t]) for t in edge]
                    near = [(gap, i) for gap, i in near
                            if gap <= sizes[i] and g[3] - g[1] <= max(3 * sizes[i] + 2, tall[i])]
                    if near:
                        reached[g] = min(near)[1]
                taken.update(reached)
                edge = list(reached)
            held = []
            for i, region in enumerate(group):
                letters = sorted(g for g, k in taken.items() if k == i)
                first = _within(letters, region["bbox"])
                added = [g for g in letters if g not in first]
                if first and added:            # scattered or uneven marks: it grew into the art
                    like = [g for g in added if 0.6 * sizes[i] <= g[3] - g[1] <= max(1.6 * sizes[i], tall[i])]
                    if _size(added) < 0.3 * (_size([_union(letters)]) - _size([_union(first)])) \
                            or _size(like) < 0.2 * _size(added):
                        letters = first
                held.append(letters)
            stray = _size(self.letters[area]) - sum(map(_size, held))
            for region, letters in zip(group, held):
                if self._apply(area, region, letters, stray > 0.1 * sum(map(_size, held))):
                    measured.append(region)
        return measured

    def _apply(self, area, region, letters, shared):
        if len(letters) < 2:
            return False
        height = round(max(1.0, _letter_pitch(letters)), 1)
        box = _union(letters)
        step = max(2, int(round(height / 6)))
        across, up = max(0.3 * (box[2] - box[0]), 1.5 * height), height
        if shared or self.areas[area][4] * self.sx * self.sy > 5 * _size([box]):   # open to the art: the text's place
            across = up = 0.3 * height
        rows = []
        for y in range(max(0, int(box[1] - up)), min(self.height, int(box[3] + up)), step):
            row = min(self.h - 1, int(y / self.sy))
            runs = [run for run, i in zip(self.rows[row], self.ids[row]) if i == area]
            if not runs:
                continue
            a, b = max(runs, key=lambda r: min(r[1] * self.sx, box[2]) - max(r[0] * self.sx, box[0]))
            a = max(math.ceil(a * self.sx) + 1, int(box[0] - across))
            b = min(math.floor(b * self.sx) - 1, int(box[2] + across))
            if b > a:
                rows.append([y, a, b])
        if not rows:
            return False
        balloon = {"step": step, "rows": rows}
        lines = [(line[0], line[1], min(g[0] for g in line[2]), max(g[2] for g in line[2]))
                 for line in _group_lines(letters)]
        interior = _shaped(balloon, lines, height)
        if interior is None:
            return False
        words = _letter_words(_words(letters, (0, 0)), height)
        # letters that touch each other or the outline are not found here: those of the first measurement stay
        words += [w for w in region.get("words") or []
                  if w[3] - w[1] <= 4 * height and _covered(w, words) < 0.9 and (_within([w], box) or self._around(
                      int(w[0] / self.sx), int(w[1] / self.sy), int(w[2] / self.sx), int(w[3] / self.sy)) == area)]
        if _size(words) < 0.5 * _size(_within(region.get("words") or [], region["bbox"])):
            return False                       # the first measurement holds more of the text
        region.update(bbox=list(_union(words + [box])), line_height=height, balloon=balloon, interior=interior,
                      words=words)
        return True


def _size(boxes):
    return sum((b[2] - b[0]) * (b[3] - b[1]) for b in boxes)


def _covered(box, others):
    """Share of ``box`` that ``others`` cover (their overlaps counted twice)."""
    return sum(max(0, min(box[2], o[2]) - max(box[0], o[0])) * max(0, min(box[3], o[3]) - max(box[1], o[1]))
               for o in others) / max(1, _size([box]))


def _within(letters, box):
    return [g for g in letters if box[0] <= (g[0] + g[2]) / 2 < box[2] and box[1] <= (g[1] + g[3]) / 2 < box[3]]


def _ring(gray, rgb, box, band):
    """Pixels in a band around ``box``: median colour, median light colour, light share."""
    width, height = gray.size
    outer = (max(0, box[0] - band), max(0, box[1] - band), min(width, box[2] + band), min(height, box[3] + band))
    stride = max(1, (outer[2] - outer[0]) // 120)
    g, c = gray.load(), rgb.load()
    samples = [(x, y) for y in range(outer[1], outer[3], stride) for x in range(outer[0], outer[2], stride)
               if not (box[0] <= x < box[2] and box[1] <= y < box[3])]
    if not samples:
        return {"colour": [255, 255, 255], "light_colour": [255, 255, 255], "light_share": 0.0}
    light = [p for p in samples if g[p] >= LIGHT]

    def median(points):
        if not points:
            return [255, 255, 255]
        return [int(statistics.median(c[p][k] for p in points)) for k in range(3)]
    return {"colour": median(samples), "light_colour": median(light), "light_share": len(light) / len(samples)}


def _flat(gray, box):
    crop = gray.crop(tuple(box))
    if crop.width < 2:
        return False
    edges = ImageChops.difference(crop.crop((1, 0, crop.width, crop.height)),
                                  crop.crop((0, 0, crop.width - 1, crop.height)))
    histogram = edges.histogram()
    return sum(histogram[25:]) / max(1, sum(histogram)) < 0.03
