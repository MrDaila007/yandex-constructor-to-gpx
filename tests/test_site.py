"""The GitHub Pages site and READMEs share one public visit badge."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BADGE = "https://hits.sh/mrdaila007.github.io/yandex-constructor-to-gpx.svg"


class SiteVisitCounterTests(unittest.TestCase):
    def test_readme_badges_use_a_simple_svg(self) -> None:
        en = (ROOT / "README.md").read_text(encoding="utf-8")
        ru = (ROOT / "README.ru.md").read_text(encoding="utf-8")
        self.assertIn(f"![visits]({BADGE}?label=visits)", en)
        self.assertIn(BADGE, ru)
        self.assertNotIn("img.shields.io/badge/dynamic/json", en)
        self.assertNotIn("img.shields.io/badge/dynamic/json", ru)

    def test_page_footer_uses_the_same_badge(self) -> None:
        html = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        self.assertIn('id="visit-badge-img"', html)
        self.assertIn(BADGE, html)
        js = (ROOT / "docs" / "app.js").read_text(encoding="utf-8")
        self.assertNotIn("abacus.jasoncameron.dev", js)
        self.assertNotIn("visitBadgeSvg", js)


if __name__ == "__main__":
    unittest.main()
