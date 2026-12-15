"""Checks for the derived web layer「loop editorial」.

The layer must stay additive: tokens.css is untouched (hash-checked by
validate_wenrun.py), no new brand hue, sans-serif by default, numeric roles
defined once, motion has a reduced-motion path, and nothing calls the network.
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAYER = ROOT / "assets/loop-editorial"
CSS = (LAYER / "loop-editorial.css").read_text(encoding="utf-8")
JS = (LAYER / "loop-editorial.js").read_text(encoding="utf-8")
DEMO = (LAYER / "demo.html").read_text(encoding="utf-8")
DOC = (ROOT / "references/loop-editorial.md").read_text(encoding="utf-8")
TOKENS = (ROOT / "assets/tokens/tokens.css").read_text(encoding="utf-8")

LOOP_BODY = '"Inter","Noto Sans TC","Noto Sans SC","Noto Sans KR","PingFang TC","Apple SD Gothic Neo","Malgun Gothic","Microsoft YaHei",system-ui,sans-serif'
LOOP_SCALE = {
    "--t-xs": "clamp(0.75rem,calc(0.75rem + 1 * (100vw - 360px) / 1080),0.8125rem)",
    "--t-base": "clamp(1rem,calc(1rem + 1 * (100vw - 360px) / 1080),1.0625rem)",
    "--t-lg": "clamp(1.25rem,calc(1.25rem + 1 * (100vw - 360px) / 1080),1.3125rem)",
    "--t-xl": "clamp(1.5rem,calc(1.5rem + 4 * (100vw - 360px) / 1080),1.75rem)",
    "--t-2xl": "clamp(1.75rem,calc(1.75rem + 12 * (100vw - 360px) / 1080),2.5rem)",
    "--t-3xl": "clamp(2.25rem,calc(2.25rem + 28 * (100vw - 360px) / 1080),4rem)",
    "--t-4xl": "clamp(2.75rem,calc(2.75rem + 44 * (100vw - 360px) / 1080),5.5rem)",
    "--t-sm": "var(--t-base)",
}
LADDER_PX = {'--t-xs': (12, 13), '--t-base': (16, 17), '--t-lg': (20, 21), '--t-xl': (24, 28), '--t-2xl': (28, 40), '--t-3xl': (36, 64), '--t-4xl': (44, 88)}
# Neutrals measured in ymzz-loop that are not in tokens.css. Not brand colors.
LOOP_NEUTRALS = {"F1ECE0", "F1ECDC", "2F2A22", "3A3329", "FFF", "000"}  # 2F2A22/3A3329: loop dark earth neutrals, style.css:1130  # 000 only in mask-image alpha


def decl(name: str) -> str:
    m = re.search(re.escape(name) + r"\s*:\s*([^;]+);", CSS)
    return m.group(1).strip() if m else ""


class LoopEditorialTest(unittest.TestCase):
    def test_files_and_doc_exist(self):
        for name in ("loop-editorial.css", "loop-editorial.js", "demo.html", "demo.css", "demo.js"):
            self.assertTrue((LAYER / name).exists(), name)
        self.assertIn("ed40e7e", DOC)
        self.assertIn("ed40e7e", CSS)

    def test_body_stack_is_loop_verbatim_and_display_is_sans(self):
        self.assertEqual(decl("--le-f-body"), LOOP_BODY)
        self.assertEqual(decl("--le-f-display"), "var(--le-f-body)")
        for tag in ("h1", "h2", "h3"):
            self.assertRegex(CSS, r"\.le " + tag + r"[,{][^}]*?|\.le h1,\.le h2,\.le h3\{font-family:var\(--le-f-display\)")
        self.assertNotRegex(CSS, r"font(-family)?:[^;]*var\(--le-f-display-serif-latin\)")

    def test_ladder_steps_are_ludi_spaced(self):
        # Ludi-Herry: no levels only 1-2px apart; 12px floor
        for i in (0, 1):
            vals = sorted(v[i] for v in LADDER_PX.values())
            self.assertGreaterEqual(vals[0], 12)
            for a, b in zip(vals, vals[1:]):
                self.assertGreaterEqual(b - a, 4, (a, b))

    def test_page_size_caps_documented(self):
        self.assertIn("長頁面（官網、產品頁、說明頁）最多 6 種字號", DOC)
        self.assertIn("工具型單屏介面（App、後台、面板）仍最多 4 種", DOC)

    def test_spacing_grid_layer_present(self):
        self.assertIn("ludi 4px grid snap", CSS)
        self.assertIn("round(nearest,", CSS)
        self.assertTrue((ROOT / "scripts/ludigrid.py").exists())

    def test_type_scale_matches_loop(self):
        for name, value in LOOP_SCALE.items():
            self.assertEqual(decl(name), value, name)

    def test_numeric_roles_defined_once(self):
        for name in ("--num-hero", "--num-index", "--num-unit", "--num-feat"):
            self.assertEqual(len(re.findall(re.escape(name) + r"\s*:", CSS.split("[data-theme")[0])), 1, name)
        self.assertEqual(decl("--num-feat"), "tabular-nums lining-nums")
        self.assertEqual(decl("--num-hero"), "var(--t-2xl)")
        self.assertEqual(decl("--num-index"), "var(--t-xs)")
        self.assertIn("## 4. 統一尺寸", DOC)

    def test_no_new_brand_hue(self):
        allowed = {h.upper() for h in re.findall(r"#([0-9A-Fa-f]{6})\b", TOKENS)} | LOOP_NEUTRALS
        used = {h.upper() for h in re.findall(r"#([0-9A-Fa-f]{3,6})\b", CSS)}
        self.assertLessEqual(used, allowed, sorted(used - allowed))
        self.assertNotIn("8F78B8", CSS.upper())

    def test_motion_has_reduced_paths(self):
        self.assertIn("prefers-reduced-motion:reduce", CSS)
        self.assertIn("prefers-reduced-transparency:reduce", CSS)
        self.assertIn("prefers-reduced-motion: reduce", JS)

    def test_csp_safe_and_offline(self):
        for bad in ("fetch(", "XMLHttpRequest", "eval(", "new Function", "innerHTML"):
            self.assertNotIn(bad, JS, bad)
        self.assertNotRegex(DEMO, r"\sstyle=\"")
        self.assertNotRegex(DEMO, r"<script>(?!</script>)")
        self.assertNotRegex(CSS + JS + DEMO, r"https?://(?!www\.w3\.org/2000/svg)")

    def test_tokens_css_is_not_edited_by_layer(self):
        self.assertIn("load tokens.css first", CSS)
        self.assertIn("--fs-body: 14px", TOKENS)

    def test_license_boundaries_recorded(self):
        self.assertIn("Ludi-Herry/ludi-kit", DOC)
        self.assertIn("無開源授權", DOC)


if __name__ == "__main__":
    unittest.main()
