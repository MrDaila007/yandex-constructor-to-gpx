"""The GitHub Pages site and READMEs share one public visit counter."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COUNTER = "abacus.jasoncameron.dev%2Fget%2Fmrdaila007%2Fycg-site"


class SiteVisitCounterTests(unittest.TestCase):
    def test_readme_badges_read_the_same_counter(self) -> None:
        for name in ("README.md", "README.ru.md"):
            text = (ROOT / name).read_text(encoding="utf-8")
            self.assertIn(COUNTER, text, name)
            self.assertIn("img.shields.io/badge/dynamic/json", text, name)

    def test_page_footer_has_visit_slot(self) -> None:
        html = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        self.assertIn('id="visits"', html)
        self.assertIn('id="visit-badge-img"', html)
        self.assertIn("img.shields.io/badge/dynamic/json", html)
        js = (ROOT / "docs" / "app.js").read_text(encoding="utf-8")
        self.assertIn('VISITS_KEY = "ycg-site"', js)
        self.assertIn("visitBadgeSvg", js)
        self.assertIn('shouldHit ? "hit" : "get"', js)


if __name__ == "__main__":
    unittest.main()
