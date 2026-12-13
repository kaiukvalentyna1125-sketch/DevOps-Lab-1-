import tempfile
import unittest
from datetime import date
from pathlib import Path

from app import build_site, render_page
from main import project_info


class RenderPageTest(unittest.TestCase):

    def test_page_contains_project_info(self):
        page = render_page(project_info(), date(2026, 12, 14))
        self.assertIn("<h1>DevOps Lab 2 – GitHub Actions</h1>", page)
        self.assertIn("Валентина Мандра", page)
        self.assertIn("14.12.2026", page)

    def test_values_are_escaped(self):
        page = render_page({"назва": "<script>"}, date(2026, 12, 14))
        self.assertIn("&lt;script&gt;", page)
        self.assertNotIn("<script>", page)


class BuildSiteTest(unittest.TestCase):

    def test_build_creates_index_html(self):
        with tempfile.TemporaryDirectory() as tmp:
            index = build_site(Path(tmp) / "site")
            self.assertTrue(index.exists())
            self.assertIn("<!DOCTYPE html>", index.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
