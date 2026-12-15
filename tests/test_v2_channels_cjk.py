"""Checks for the v2 update: loop product@030f69b recipes, multi-channel assets,
and Simplified / Traditional Chinese typography as equals.

Standard library only (zipfile + xml), so the suite runs without Office libraries.
"""

import json
import re
import struct
import subprocess
import sys
import unittest
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
CSS = (ROOT / "assets/loop-editorial/loop-editorial.css").read_text(encoding="utf-8")
JS = (ROOT / "assets/loop-editorial/loop-editorial.js").read_text(encoding="utf-8")
DEMO = (ROOT / "assets/loop-editorial/demo.html").read_text(encoding="utf-8")
CH = ROOT / "assets/channels"
CJK = ROOT / "samples/cjk"

A = "http://schemas.openxmlformats.org/drawingml/2006/main"
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
S = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"

EXPECT = {
    "zh-Hans": {"ea": "Noto Sans SC", "lang": "zh-CN", "script": "Hans", "other": "Noto Sans TC"},
    "zh-Hant": {"ea": "Noto Sans TC", "lang": "zh-TW", "script": "Hant", "other": "Noto Sans SC"},
}


class LoopV2Test(unittest.TestCase):
    def test_pomodoro_recipe_present(self):
        for needle in ("le-pomo", "25:00", "--t-4xl"):
            self.assertIn(needle, CSS + DEMO, needle)
        self.assertIn("pomodoro", JS)
        self.assertIn("wenrun:pomo", JS)
        self.assertIn("focus", JS)
        self.assertIn('"escape"', JS)

    def test_footer_and_controls_present(self):
        for needle in ("le-foot", "le-huge", "le-swatches", "le-tools", "le-chip"):
            self.assertIn(needle, CSS, needle)
            self.assertIn(needle, DEMO, needle)
        for key in ("ymzz:", "startViewTransition"):
            self.assertIn(key, JS, key)
        for hexv in ("B9DDF1", "F4DDE7", "F8F6EF", "CDBFE0", "B7C8A8", "E8E3CC", "CBBF9E", "A38E7A"):
            self.assertIn(hexv, DEMO.upper(), hexv)

    def test_hit_area_rule(self):
        self.assertIn("--le-hit-min:2.75rem", CSS.replace(" ", ""))
        self.assertIn("--le-hit-primary:3rem", CSS.replace(" ", ""))
        doc = (ROOT / "references/loop-editorial.md").read_text(encoding="utf-8")
        self.assertIn("40px", doc)
        self.assertIn("44px", doc)
        self.assertIn("48px", doc)

    def test_dark_palettes(self):
        for hexv in ("#2A241D", "#352E25", "#2F2A22", "#3A3329"):
            self.assertIn(hexv, CSS, hexv)
        self.assertNotIn("8F78B8", CSS.upper())


class CjkWebTest(unittest.TestCase):
    def block(self, selector_part):
        m = re.search(r":lang\(" + selector_part + r"\)[^{]*\{([^}]*)\}", CSS)
        self.assertIsNotNone(m, selector_part)
        return m.group(1)

    def test_hans_stack(self):
        b = self.block("zh-Hans")
        for face in ("Noto Sans SC", "Source Han Sans SC", "PingFang SC", "Microsoft YaHei"):
            self.assertIn(face, b, face)
        self.assertLess(b.index("Noto Sans SC"), b.index("Noto Sans TC"))
        self.assertIn("font-family:var(--le-f-body)", b.replace(" ", ""))
        self.assertIn(":lang(zh-CN)", CSS)

    def test_hant_stack(self):
                # the v2 rule is the last zh-Hant block that sets --le-f-body
        blocks = re.findall(r":lang\(zh-Hant\)[^{]*\{([^}]*)\}", CSS)
        b = [x for x in blocks if "--le-f-body" in x][-1]
        for face in ("Noto Sans TC", "Source Han Sans TC", "PingFang TC", "Microsoft JhengHei"):
            self.assertIn(face, b, face)
        self.assertLess(b.index("Noto Sans TC"), b.index("Noto Sans SC"))
        self.assertIn("font-family:var(--le-f-body)", b.replace(" ", ""))

    def test_cjk_metrics_and_kinsoku(self):
        self.assertIn("line-break:strict", CSS.replace(" ", ""))
        self.assertIn("--lh-body:1.85", CSS.replace(" ", ""))

    def test_web_sample_has_both_scripts(self):
        html = (CJK / "wenrun-cjk-web.html").read_text(encoding="utf-8")
        self.assertIn('lang="zh-Hans"', html)
        self.assertIn('lang="zh-Hant"', html)
        self.assertIn("简体", html)
        self.assertIn("繁體", html)

    def test_doc_treats_scripts_equally(self):
        doc = (ROOT / "references/cjk-typography.md").read_text(encoding="utf-8")
        for needle in ("zh-Hans", "zh-Hant", "zh-CN", "Microsoft YaHei", "Microsoft JhengHei", "PingFang SC", "PingFang TC", "OFL"):
            self.assertIn(needle, doc, needle)


class CjkOfficeTest(unittest.TestCase):
    def xml(self, path, member):
        with zipfile.ZipFile(path) as z:
            return z.read(member)

    def test_pptx_fonts_and_language(self):
        for script, e in EXPECT.items():
            p = CJK / f"wenrun-cjk-{script}.pptx"
            with zipfile.ZipFile(p) as z:
                slides = [n for n in z.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)]
                self.assertTrue(slides)
                for n in slides:
                    root = ET.fromstring(z.read(n))
                    eas = {x.get("typeface") for x in root.iter(f"{{{A}}}ea")}
                    latins = {x.get("typeface") for x in root.iter(f"{{{A}}}latin")}
                    langs = {x.get("lang") for x in root.iter(f"{{{A}}}rPr")}
                    self.assertEqual(eas, {e["ea"]}, (p.name, n))
                    self.assertIn("Inter", latins)
                    self.assertIn(e["lang"], langs)
                theme = ET.fromstring(z.read("ppt/theme/theme1.xml"))
                faces = {x.get("typeface") for x in theme.iter(f"{{{A}}}font") if x.get("script") == e["script"]}
                self.assertEqual(faces, {e["ea"]}, p.name)

    def test_docx_fonts_language_and_kinsoku(self):
        for script, e in EXPECT.items():
            p = CJK / f"wenrun-cjk-{script}.docx"
            doc = ET.fromstring(self.xml(p, "word/document.xml"))
            eas = {x.get(f"{{{W}}}eastAsia") for x in doc.iter(f"{{{W}}}rFonts")}
            self.assertEqual(eas, {e["ea"]}, p.name)
            langs = {x.get(f"{{{W}}}eastAsia") for x in doc.iter(f"{{{W}}}lang")}
            self.assertEqual(langs, {e["lang"]}, p.name)
            settings = self.xml(p, "word/settings.xml").decode("utf-8")
            self.assertIn("kinsoku", settings)
            self.assertIn("overflowPunct", settings)

    def test_xlsx_fonts_and_note_not_clipped(self):
        for script, e in EXPECT.items():
            p = CJK / f"wenrun-cjk-{script}.xlsx"
            with zipfile.ZipFile(p) as z:
                styles = z.read("xl/styles.xml").decode("utf-8")
                names = set(re.findall(r'<name val="([^"]+)"', styles))
                self.assertIn(e["ea"], names, p.name)
                self.assertNotIn(e["other"], names, p.name)
                sheet = z.read("xl/worksheets/sheet1.xml").decode("utf-8")
                self.assertIn('<mergeCell ref="A7:D7"/>', sheet, p.name)

    def test_samples_exist_for_both_scripts(self):
        for script in EXPECT:
            for ext in ("pptx", "docx", "xlsx"):
                self.assertTrue((CJK / f"wenrun-cjk-{script}.{ext}").exists(), (script, ext))


def ase_colours(data: bytes):
    assert data[:4] == b"ASEF", data[:4]
    _major, _minor, count = struct.unpack(">HHI", data[4:12])
    pos, colours, groups = 12, 0, 0
    for _ in range(count):
        kind, length = struct.unpack(">HI", data[pos:pos + 6])
        pos += 6 + length
        if kind == 0x0001:
            colours += 1
        elif kind == 0xC001:
            groups += 1
    return colours, groups, pos == len(data)


def aco_colours(data: bytes):
    version, count = struct.unpack(">HH", data[:4])
    pos = 4
    for _ in range(count):
        pos += 10
        if version == 2:
            # generator writes a zero uint32 then the UTF-16 length (including NUL) as uint32
            (n,) = struct.unpack(">I", data[pos + 4:pos + 8])
            pos += 8 + 2 * n
    return version, count, pos == len(data)


class ChannelAssetTest(unittest.TestCase):
    def test_generated_assets_match_generator(self):
        r = subprocess.run([sys.executable, str(ROOT / "scripts/build_channel_assets.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_palette_sources_exist_in_tokens_or_loop_neutrals(self):
        pal = json.loads((CH / "palette.json").read_text(encoding="utf-8"))
        tokens = (ROOT / "assets/tokens/tokens.css").read_text(encoding="utf-8").upper()
        loop_neutrals = {"F1ECE0", "F1ECDC", "2A241D", "352E25", "2F2A22", "3A3329", "1F1B16"}
        self.assertEqual(len(pal["colours"]), 31)
        for c in pal["colours"]:
            h = c["hex"].lstrip("#").upper()
            self.assertTrue(h in tokens or h in loop_neutrals, c)
            r, g, b = c["rgb"]
            self.assertEqual(h, f"{r:02X}{g:02X}{b:02X}")

    def test_ase_parses(self):
        colours, groups, consumed = ase_colours((CH / "wenrun-palette.ase").read_bytes())
        self.assertEqual(colours, 31)
        self.assertGreaterEqual(groups, 1)
        self.assertTrue(consumed)

    def test_aco_parses(self):
        for name, ver in (("wenrun-palette-v1.aco", 1), ("wenrun-palette-v2.aco", 2)):
            version, count, consumed = aco_colours((CH / name).read_bytes())
            self.assertEqual(version, ver, name)
            self.assertEqual(count, 31, name)
            self.assertTrue(consumed, name)

    def test_figma_variables_parse(self):
        data = json.loads((CH / "figma-variables.json").read_text(encoding="utf-8"))
        self.assertIn("wenrun", data)
        text = json.dumps(data)
        self.assertIn("#F8F6EF", text.upper())

    def test_channels_doc_links(self):
        doc = (ROOT / "references/channels.md").read_text(encoding="utf-8")
        self.assertIn("cjk-typography.md", doc)
        self.assertTrue((ROOT / "AGENTS.md").exists())
        self.assertIn("cjk-typography.md", (ROOT / "SKILL.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
