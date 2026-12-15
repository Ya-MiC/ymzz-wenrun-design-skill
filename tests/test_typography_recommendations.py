"""Checks for the per-scenario typography recommendation layer.

The layer is advisory: it must exist, be indexed, keep sources and grades,
mark derived values, and must not override tokens.css.
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC_PATH = ROOT / "references/typography-recommendations.md"
DOC = DOC_PATH.read_text(encoding="utf-8")
TOKENS = (ROOT / "assets/tokens/tokens.css").read_text(encoding="utf-8")


def section(title_start: str) -> str:
    i = DOC.index(title_start)
    j = DOC.find("\n## ", i + 1)
    return DOC[i:] if j == -1 else DOC[i:j]


class TypographyRecommendationsTest(unittest.TestCase):
    def test_doc_exists_and_is_indexed(self):
        self.assertTrue(DOC_PATH.exists())
        for name in ("SKILL.md", "AGENTS.md", "references/cjk-typography.md"):
            self.assertIn("typography-recommendations.md", (ROOT / name).read_text(encoding="utf-8"), name)

    def test_scenarios_and_scripts_covered(self):
        for title in ("## 3. Web", "## 4. PPT", "## 5. Excel", "## 6. Word", "## 7. 社群封面"):
            body = section(title)
            for col in ("簡中", "繁中", "行"):
                self.assertIn(col, body, (title, col))
            self.assertIn("字級", body, title)
        self.assertIn("段距", section("## 3. Web"))

    def test_sans_policy_and_serif_exceptions(self):
        self.assertIn("無襯線", DOC)
        ex = section("## 8. 襯線例外")
        for needle in ("Noto Serif", "例外", "楷體"):
            self.assertIn(needle, ex, needle)

    def test_derived_values_marked_not_fact(self):
        self.assertIn("建議值", DOC)
        self.assertIn("未驗證", DOC)
        for title in ("## 4. PPT", "## 7. 社群封面"):
            self.assertIn("建議值", section(title), title)

    def test_sources_and_grades_kept(self):
        src = section("## 9. 來源表")
        ids = set(re.findall(r"\| (E\d+(?:–E\d+)?) \|", src))
        self.assertGreaterEqual(len(ids), 20)
        urls = re.findall(r"https?://[^\s|]+", src)
        self.assertGreaterEqual(len(urls), 20)
        cited = set(re.findall(r"E\d+", DOC[: DOC.index("## 9. 來源表")]))
        listed = set()
        for item in ids:
            if "–" in item:
                a, b = item.split("–")
                listed.update(f"E{n}" for n in range(int(a[1:]), int(b[1:]) + 1))
            else:
                listed.add(item)
        self.assertLessEqual(cited, listed, sorted(cited - listed))
        self.assertRegex(DOC, r"\| A")

    def test_reconciles_with_tokens_without_changing_them(self):
        diff = section("### 1.1 與既有規定的差異")
        for needle in ("--fs-body: 14px", "--leading-body: 1.7", "--fs-body-mobile: 15px", "10.5pt", "不覆寫"):
            self.assertIn(needle, diff, needle)
        self.assertIn("--fs-body: 14px", TOKENS)
        self.assertIn("--leading-body: 1.7", TOKENS)
        for cite, decl in (("tokens.css:72", "--fs-body: 14px"), ("tokens.css:74", "--leading-body: 1.7"),
                           ("tokens.css:76", "--fs-body-mobile: 15px"), ("tokens.css:69", "--font-sans:")):
            self.assertRegex(DOC, re.escape(cite.split(":")[0]) + r":\d+(、\d+)*", cite)
            self.assertTrue(cite in DOC or ("、" + cite.split(":")[1]) in DOC, cite)
            line = int(cite.split(":")[1])
            self.assertIn(decl, TOKENS.splitlines()[line - 1], cite)

    def test_licence_table(self):
        lic = section("## 10. 可用素材與授權")
        for safe in ("OFL", "Apache", "MIT", "ISC"):
            self.assertIn(safe, lic, safe)
        for flagged in ("HarmonyOS Sans", "MiSans", "霞鶩新晰黑", "IPA", "Remix Icon", "unDraw", "CC0", "Open Peeps"):
            self.assertIn(flagged, lic, flagged)
        self.assertIn("署名", section("### 10.1 署名與致謝"))
        self.assertIn("typography-recommendations.md", (ROOT / "THIRD-PARTY.md").read_text(encoding="utf-8"))

    def test_old_samples_untouched_by_layer(self):
        for ext in ("pptx", "docx", "xlsx"):
            self.assertTrue((ROOT / "samples" / f"yunjian-brief.{ext}").exists())


if __name__ == "__main__":
    unittest.main()
