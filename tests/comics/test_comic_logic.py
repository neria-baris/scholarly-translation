"""COMICS-LOGIC (audit/contracts/comics_screen.md): one test per defect found on real pages, and
the incremental run of the comics screen. Offline: fake adapters, drawn pages."""
from __future__ import annotations

import json
import threading
import time
import unittest
from unittest import mock

from PIL import Image, ImageDraw, ImageFont

from scholarly_translation.comics import detect, model, pipeline as cp, records, review, typeset as ts
from scholarly_translation.models.adapter import TextGenerationResult
from tests.comic_fixtures import LATIN_FONT
from tests.comics.test_comic_pipeline import ConfiguredTests, FakeConfigured, png, stub_stages


def region(bbox, source="HOLA", **extra):
    return dict({"region_id": "p001-r01", "bbox": bbox, "source_box": bbox, "source_text": source, "kind": "speech",
                 "plain_background": True, "warnings": [], "translation": {"text": "שלום", "status": "ok", "note": ""}},
                **extra)


def drawn_page(*balloons, size=(900, 700)):
    """White page with ``(ellipse box, text position, lines)`` balloons in a comic's capitals."""
    image = Image.new("RGB", size, "white")
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype(str(LATIN_FONT), 26)
    for box, (x, y), lines in balloons:
        draw.ellipse(box, fill="white", outline="black", width=3)
        for k, line in enumerate(lines):
            draw.text((x, y + 34 * k), line, font=font, fill="black")
    return image


def snapped(image, box, source, **extra):
    found = detect.snap_region(image, box)
    return region(found["bbox"], source, **dict(
        {k: found.get(k) for k in ("interior", "balloon", "words", "line_height")},
        source_box=list(box), background=[255, 255, 255], **extra))


def ink(image, box):
    return sum(image.convert("L").crop(box).histogram()[:128])


class BalloonTests(unittest.TestCase):
    STAGES = cp.default_stages()

    def measured(self, image, *regions):
        page = {"index": 1, "regions": list(regions)}
        cp.measure_balloons(self.STAGES, page, image)
        return page["regions"]

    def test_the_whole_text_of_a_balloon_is_erased_when_the_model_boxed_a_part_of_it(self):
        image = drawn_page(((100, 60, 520, 340), (190, 120), ["PODEMOS LANZAR", "UN PELOTON TRAS", "ELLOS SHOGUN", "AHORA MISMO"]))
        out = image.copy()
        regions = self.measured(image, snapped(image, [185, 118, 420, 182], "PODEMOS LANZAR UN PELOTON TRAS ELLOS"))
        ts.erase_balloons(out, regions)
        self.assertGreater(ink(image, (180, 115, 440, 262)), 1000)
        self.assertEqual(ink(out, (180, 115, 440, 262)), 0)
        self.assertGreater(ink(out, (90, 50, 530, 350)), 1000)      # the outline stays

    def test_drawn_marks_near_a_text_with_no_closed_balloon_stay(self):
        image = drawn_page(((-900, -900, 2000, 2000), (190, 60), ["PODEMOS LANZAR", "UN PELOTON"]))
        draw = ImageDraw.Draw(image)
        for x in range(150, 480, 45):                               # a row of small figures under the text
            draw.line((x, 150 + x % 4 * 6, x + 9, 190), fill="black", width=3)
        out = image.copy()
        ts.erase_balloons(out, self.measured(image, snapped(image, [185, 58, 420, 122], "PODEMOS LANZAR UN PELOTON")))
        self.assertEqual(ink(out, (185, 58, 420, 125)), 0)
        self.assertEqual(ink(out, (140, 140, 500, 200)), ink(image, (140, 140, 500, 200)))

    def test_one_text_read_over_two_balloons_is_shared_between_them(self):
        image = drawn_page(((90, 60, 400, 210), (130, 100), ["INTENTA QUE NO", "SE DERRUMBE..."]),
                           ((410, 320, 710, 470), (450, 360), ["OYE NO SOY DE", "POR AQUI AMIGO"]))
        whole = region([125, 98, 700, 432], "INTENTA QUE NO SE DERRUMBE... OYE NO SOY DE POR AQUI AMIGO",
                       interior=None, balloon=None, words=None, line_height=30.0)
        parts = self.measured(image, whole)
        self.assertEqual([p["source_text"] for p in parts],
                         ["INTENTA QUE NO SE DERRUMBE...", "OYE NO SOY DE POR AQUI AMIGO"])
        self.assertEqual([p["region_id"] for p in parts], ["p001-r01", "p001-r02"])
        self.assertLess(parts[0]["bbox"][3], 250)
        self.assertGreater(parts[1]["bbox"][1], 300)

    def test_a_cry_in_a_balloon_of_its_own_is_balloon_text_and_a_sound_on_the_page_is_not(self):
        image = drawn_page(((152, 98, 268, 156), (170, 108), ["UMPF!"]))
        cry = snapped(image, [165, 104, 270, 140], "UMPF!", kind="sfx")
        self.assertEqual(self.measured(image, cry)[0]["kind"], "speech")
        open_page = drawn_page(((-900, -900, 2000, 2000), (170, 108), ["UMPF!"]))
        sound = snapped(open_page, [165, 104, 270, 140], "UMPF!", kind="sfx")
        self.assertEqual(self.measured(open_page, sound)[0]["kind"], "sfx")

    def test_a_caption_does_not_cover_the_text_of_a_balloon(self):
        def item(kind, bbox, box):
            return {"bbox": bbox, "layout": {"style": kind, "box": box, "lines": [{"y": box[1]}]}}
        balloon = item("bubble", [50, 100, 150, 200], [50, 100, 150, 200])
        sound = item("subtitle", [60, 60, 120, 90], [60, 96, 120, 116])
        cp.clear_captions([sound, balloon])
        self.assertEqual((sound["layout"]["box"], sound["layout"]["lines"][0]["y"]), ([60, 36, 120, 56], 36))
        above = item("bubble", [50, 20, 150, 58], [50, 20, 150, 58])
        sound = item("subtitle", [60, 60, 120, 90], [60, 96, 120, 116])
        cp.clear_captions([sound, balloon, above])                      # no free place: as it was
        self.assertEqual(sound["layout"]["box"], [60, 96, 120, 116])

    def test_a_shorter_text_that_only_cuts_a_word_is_not_used(self):
        answer = json.dumps({"translations": [{"id": "a", "text": "טמגו"}]}, ensure_ascii=False)
        present = {"a": "טמגוצ'י! בורחים"}
        self.assertEqual(model.parse_shorten(answer, ["a"], "he", present), present)

    def test_a_kanji_given_back_untranslated_stays_as_drawn(self):
        image = drawn_page(((100, 60, 520, 340), (190, 120), ["PODEMOS LANZAR"]))
        kanji = snapped(image, [185, 118, 420, 150], "\u79be")
        kanji["translation"]["text"] = "\u79be"
        page = {"index": 1, "status": "translated", "regions": [kanji], "warnings": [], "image_sha256": "x"}
        out = cp.finish_page(None, self.STAGES, page, image, "es", "he")
        self.assertEqual(out.tobytes(), image.tobytes())

    def test_a_glyph_the_font_lacks_is_written_out(self):
        self.assertIn("(C)", ts._visual("© 2001", False))


class DetectionTests(unittest.TestCase):
    def test_a_screentone_page_is_read_in_seconds(self):
        image = Image.new("RGB", (1000, 1400), "white")
        draw = ImageDraw.Draw(image)
        for y in range(20, 1380, 7):
            for x in range(20 + (y % 2) * 3, 980, 7):
                draw.ellipse((x, y, x + 2, y + 2), fill=(60, 60, 60))
        started = time.monotonic()
        detect.detect_candidates(image)
        self.assertLess(time.monotonic() - started, 30)      # was minutes without end

    def test_dots_do_not_hide_the_letters(self):
        image = Image.new("L", (400, 160), 255)
        draw = ImageDraw.Draw(image)
        draw.text((40, 40), "LA MADRE", font=ImageFont.truetype(str(LATIN_FONT), 40), fill=0)
        for i in range(12):                                       # more specks than letters
            draw.rectangle((35 + 5 * (i % 4), 100 + 4 * (i // 4), 36 + 5 * (i % 4), 101 + 4 * (i // 4)), fill=0)
        dark = image.point(lambda v: 255 if v < 128 else 0)
        words, _ = detect._lettering(dark, (30, 35, 270, 115))
        self.assertGreater(max(w[2] for w in words) - min(w[0] for w in words), 150)


class RegionTests(unittest.TestCase):
    def test_a_small_balloon_inside_a_captions_box_keeps_its_words(self):
        word = [120, 120, 160, 140]
        small = region([110, 110, 170, 150], words=[word], line_height=20)
        caption = region([0, 0, 400, 300], words=[[10, 10, 90, 30], word], line_height=20)
        cp.resolve_shared_words([small, caption])
        self.assertEqual(small["words"], [word])
        self.assertEqual(caption["words"], [[10, 10, 90, 30]])

    def test_wordless_lettering_is_neither_translated_nor_reviewed(self):
        regions = [region([0, 0, 9, 9], text) for text in ("?!", "100", "[?]", "HOLA", "えっ")]
        cp.leave_wordless(regions)
        self.assertEqual([bool(r.get("as_drawn")) for r in regions], [True, True, True, False, False])
        self.assertEqual(regions[0]["translation"]["text"], "?!")
        units = review.units([{"index": 1, "regions": regions}], "page")
        self.assertEqual([r["source_text"] for _, group in units[0] for r in group], ["HOLA", "えっ"])

    def test_small_punctuation_near_the_words_is_erased(self):
        image = Image.new("RGB", (200, 200), "white")
        draw = ImageDraw.Draw(image)
        for y in (40, 67, 94):
            draw.text((82, y - 6), "H", font=ImageFont.truetype(str(LATIN_FONT), 26), fill=0)
        draw.ellipse((106, 114, 111, 119), fill=0)                 # the full stop, where the area is cut
        rows = [[y, 60, 140 if y < 108 else 100] for y in range(20, 160, 2)]
        candidate = {"bbox": [80, 40, 101, 121], "background": [255, 255, 255], "plain_background": True,
                     "line_height": 22.0, "interior": {"step": 2, "rows": rows}, "confidence": 0.9}
        item = records.new_region(candidate, 1, 1, kind="speech", source_text="はい。")
        item["words"], item["balloon"] = [[80, 40, 101, 121]], {"step": 2, "rows": rows}
        ts.erase_balloons(image, [item])
        self.assertGreater(image.convert("L").getextrema()[0], 200)


def letters(draw, *boxes):
    """Letters of a manga column: a frame with a stroke in it for each box."""
    for x0, y0, x1, y1 in boxes:
        draw.rectangle([x0, y0, x1, y1], outline="black", width=5)


class MangaTests(unittest.TestCase):
    """Defects found on real Japanese pages: lettering in columns, strokes of very uneven size."""

    def balloon(self):
        image = Image.new("RGB", (900, 1400), "white")      # pure black on white, as a scan of two levels
        draw = ImageDraw.Draw(image)
        draw.ellipse([250, 150, 650, 750], outline="black", width=5)
        return image, draw

    def dark(self, image, box):
        return sum(1 for v in image.convert("L").crop(box).tobytes() if v < 128)

    def test_a_letter_of_flat_strokes_is_lettering_and_a_speck_is_not(self):
        flat, speck, letter = [0, 0, 40, 12], [60, 0, 68, 8], [0, 30, 50, 80]
        self.assertEqual(detect._letter_words([flat, speck, letter], 74), [flat, letter])

    def test_shading_in_the_box_does_not_hide_the_letters(self):
        image, draw = self.balloon()
        letters(draw, *[(440, y, 490, y + 50) for y in range(280, 580, 60)])
        for x in range(186, 240, 10):              # the shading of the art beside the balloon
            for y in range(300, 560, 10):
                draw.rectangle([x, y, x + 4, y + 4], fill="black")
        found = detect.snap_region(image, [185, 270, 495, 590])["bbox"]
        self.assertLessEqual(found[1], 281)
        self.assertGreaterEqual(found[3], 570)

    def test_a_tall_letter_in_the_next_column_belongs_to_the_text(self):
        image, draw = self.balloon()
        for y in range(300, 420, 24):              # the column the model boxed: small strokes, one letter
            draw.rectangle([470, y, 486, y + 13], fill="black")
        letters(draw, (460, 420, 500, 460))
        letters(draw, (396, 300, 446, 350), (396, 360, 446, 416), (396, 426, 446, 476))
        found = region([460, 300, 501, 461], words=[[460, 300, 501, 461]], line_height=39.0)
        detect.Balloons(image).measure([found])
        self.assertLessEqual(found["bbox"][0], 397)
        self.assertGreaterEqual(found["bbox"][3], 476)

    def test_the_column_goes_on_past_a_letter_of_small_strokes(self):
        image, draw = self.balloon()
        letters(draw, (430, 300, 480, 350))
        for y in range(362, 412, 24):              # a letter that falls apart into small pieces
            for x in (430, 460):
                draw.rectangle([x, y, x + 20, y + 16], fill="black")
        letters(draw, (430, 446, 480, 496))        # partly below the box the model gave
        self.assertGreaterEqual(detect.snap_region(image, [425, 295, 485, 485])["bbox"][3], 496)

    def test_dots_and_a_dash_after_a_word_go_and_the_shading_outside_stays(self):
        image, draw = self.balloon()
        words = [(470, 300, 520, 350), (380, 300, 430, 350)]
        letters(draw, *words)
        for y in range(370, 500, 24):
            draw.ellipse([491, y, 499, y + 8], fill="black")                      # an ellipsis
        draw.line([(405, 362), (405, 500)], fill="black", width=5)                 # a long dash
        draw.line([(360, 270), (360, 370)], fill="black", width=5)                 # a drawn line, and shading past it
        for x in range(320, 352, 10):
            for y in range(290, 350, 10):
                draw.rectangle([x, y, x + 4, y + 4], fill="black")
        before = self.dark(image, (300, 260, 365, 380))
        rows = [[y, 372, 530] for y in range(290, 398, 12)]       # it ends between the dots
        ts._erase_balloon(image, region([380, 300, 520, 350], words=[list(w) for w in words], line_height=72.0,
                                        background=[255, 255, 255], balloon={"step": 12, "rows": rows}))
        self.assertEqual(self.dark(image, (375, 280, 530, 510)), 0)
        self.assertEqual(self.dark(image, (300, 260, 365, 380)), before)


class RenderTests(unittest.TestCase):
    def page(self):
        image = Image.new("RGB", (200, 100), "white")
        draw = ImageDraw.Draw(image)
        draw.rectangle((20, 20, 29, 39), fill=(0, 255, 0))      # green on the left of the lettering
        draw.rectangle((30, 20, 59, 39), fill=(0, 0, 255))
        return image

    def render(self, item, editor=None):
        stages = mock.Mock(render_page=lambda img, regions, erase=True: img, spec=["render_page"])
        return cp._render(stages, self.page(), [item], True, editor)

    def test_a_sound_effect_whose_edit_failed_is_readable(self):
        editor = mock.Mock()
        editor.edit.side_effect = cp.comic_edit.SignEditError("refused")
        item = region([20, 20, 60, 40], kind="sfx", plain_background=False, layout={"style": "subtitle"})
        out = self.render(item, editor)
        self.assertEqual(out.getpixel((142, 30)), (0, 255, 0))      # mirrored place, not mirrored itself
        self.assertTrue(item["warnings"][0].startswith("sign_edit_failed"))

    def test_lettering_left_as_drawn_is_readable_on_a_mirrored_page(self):
        out = self.render(region([20, 20, 60, 40], as_drawn=True, layout=None))
        self.assertEqual(out.getpixel((142, 30)), (0, 255, 0))

    def test_no_patch_where_it_would_show(self):
        base = Image.new("RGB", (200, 100), (90, 90, 90))
        before = base.tobytes()
        cp._paste_unflipped(base, self.page(), region([20, 20, 60, 40]))
        self.assertEqual(base.tobytes(), before)

    def test_a_japanese_footnote_gives_the_meaning(self):
        item = region([20, 20, 60, 40], "居酒屋")
        item["translation"]["text"] = "פונדק"
        with mock.patch.object(ts, "_wrap", wraps=ts._wrap) as wrap:
            cp.draw_footnotes(self.page(), [(item, item)])
        self.assertEqual(wrap.call_args.args[0], "* פונדק")


class ShortenTests(ConfiguredTests):
    # only this class's own test: the inherited ones run in their module
    def test_a_rewrite_that_loses_the_line_is_refused(self):
        class Terse(FakeConfigured):
            def generate(self, prompt, model):
                answer = super().generate(prompt, model)
                if self.calls[-1] != "shorten":
                    return answer
                Terse.prompt = str(prompt)
                data = json.loads(answer.text)
                for item in data["translations"]:
                    item["text"] = "א"
                return TextGenerationResult("completed", json.dumps(data), {"input": 1, "output": 1}, model, 0.0)
        line = "המשפט הזה ארוך מדי ולא נכנס לבלון הקטן"
        comic = self.run_comic(Terse(translation_text=line), stages=stub_stages(limit=10), pages="1")
        for item in comic["pages"][0]["regions"]:
            self.assertEqual(item["translation"]["text"], line)
            self.assertIn("shorten_refused", item["warnings"])
        self.assertNotIn('"max_chars": 10', Terse.prompt)


class IncrementalTests(ConfiguredTests):
    """Four pages; a finished page is saved and never made (or paid for) again."""

    def setUp(self):
        super().setUp()
        for n in (3, 4):
            (self.src / ("p%d.png" % n)).write_bytes(png(Image.new("RGB", (300 + n, 400), "white")))

    def go(self, model, budget_usd=5.0, **extra):
        return cp.run_comic(self.src, self.root / "out", "en", "he", model="configured", model_config=self.config,
                            budget_usd=budget_usd, stages=stub_stages(), adapter_factory=lambda r, d: model,
                            sleep=lambda s: None, review=False, incremental=True, **extra)

    def test_one_failed_page_is_repeated_alone(self):
        model, read = FakeConfigured(), cp.recognise_page

        def third_fails(ctx, stages, number, name, image, raw, *rest):
            if number != 3:
                return read(ctx, stages, number, name, image, raw, *rest)
            page = records.new_page(number, name, raw, image.width, image.height)
            cp._failed(page, ValueError("the reader failed"))
            return page
        with mock.patch.object(cp, "recognise_page", third_fails):
            comic = self.go(model)
        self.assertEqual([p["status"] for p in comic["pages"]], ["rendered", "rendered", "failed", "rendered"])
        before = len(model.calls)
        again = self.go(model)
        self.assertEqual([p["status"] for p in again["pages"]], ["rendered"] * 4)
        self.assertEqual(model.calls[before:], ["recognition", "translation"])

    def test_pause_and_resume_repeat_no_call(self):
        model = FakeConfigured()
        comic = self.go(model, stop=lambda pages: len(pages) == 2)
        self.assertEqual(len(comic["pages"]), 2)
        self.go(model)
        self.assertEqual(sorted(model.calls), ["recognition"] * 4 + ["translation"] * 4)
        calls = len(model.calls)
        self.go(model)
        self.assertEqual(len(model.calls), calls)

    def test_stop_while_the_next_page_is_read_pays_for_it_once(self):
        model = FakeConfigured()
        answers = iter([False, False])
        self.go(model, stop=lambda pages: next(answers, True))     # page 1 and the reading of page 2
        self.assertEqual(sorted(model.calls), ["recognition", "recognition", "translation"])
        self.go(model)
        self.assertEqual(sorted(model.calls), ["recognition"] * 4 + ["translation"] * 4)

    def test_the_next_page_is_read_while_this_one_is_translated(self):
        together = []
        translating = threading.Event()

        class Paired(FakeConfigured):
            def generate(self, prompt, model):
                kind = self.kind(str(prompt))
                if kind == "translation":
                    translating.set()
                    time.sleep(0.1)
                elif self.calls:                                     # every page after the first
                    together.append(translating.wait(3))
                    translating.clear()
                return super().generate(prompt, model)
        self.go(Paired())
        self.assertEqual(together, [True] * 3)

    def test_a_failure_does_not_drop_the_call_of_the_page_being_read(self):
        """A translation that raises while the next page is read must not declare that call lost."""
        class Slow(FakeConfigured):
            broken = False

            def generate(self, prompt, model):
                kind = self.kind(str(prompt))
                if kind == "recognition" and self.calls.count("recognition") == 1:
                    time.sleep(1.0)
                if kind == "translation" and not self.broken:
                    self.broken = True
                    time.sleep(0.3)
                    raise RuntimeError("socket")
                return super().generate(prompt, model)
        model = Slow()
        comic = self.go(model)
        self.assertEqual([p["status"] for p in comic["pages"]], ["rendered"] * 4)
        self.assertEqual(model.calls.count("recognition"), 4)

    def test_the_budget_ends_the_run_and_a_higher_one_goes_on(self):
        model = FakeConfigured()
        comic = self.go(model, budget_usd=0.0001)
        self.assertTrue(comic["stopped"])
        self.assertEqual(model.calls, [])
        self.assertEqual([p["status"] for p in self.go(model)["pages"]], ["rendered"] * 4)


def load_tests(loader, tests, pattern):
    """The classes built on ConfiguredTests add tests; those they inherit run in its own module."""
    suite = unittest.TestSuite()
    for case in (DetectionTests, BalloonTests, RegionTests, RenderTests, ShortenTests, IncrementalTests):
        names = [n for n in case.__dict__ if n.startswith("test")]
        suite.addTests(case(n) for n in names)
    return suite


if __name__ == "__main__":
    unittest.main()
