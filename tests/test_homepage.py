from pathlib import Path
from unittest import TestCase

from jinja2 import Environment, FileSystemLoader, StrictUndefined


class HomepageTest(TestCase):
    def render(self, maps, authenticated=False):
        templates = Path(__file__).resolve().parents[1] / "src" / "contextualise" / "templates"
        env = Environment(loader=FileSystemLoader(templates), autoescape=True, undefined=StrictUndefined)
        return env.get_template("index.html").render(
            request={"url": "/", "url_root": "/"},
            version="test",
            current_user={"is_authenticated": authenticated},
            url_for=lambda endpoint, **kwargs: "/" + endpoint,
            maps=maps,
        )

    def test_guest_without_maps(self):
        page = self.render([])
        self.assertIn('<nav aria-label="Primary">', page)
        self.assertIn("Log in", page)
        self.assertNotIn("SHOWCASE", page)
        self.assertNotIn("<article", page)

    def test_map_showcase(self):
        topic_map = {"identifier": "demo", "image_path": "cover.png", "name": "A & B", "description": "Demo"}
        page = self.render([topic_map], authenticated=True)
        self.assertIn("My maps", page)
        self.assertIn("<h1", page)
        self.assertIn("<h2", page.split("SHOWCASE")[0])
        self.assertEqual(page.count("<article"), 1)
        self.assertIn('<h3 class="card-title h5">A &amp; B</h3>', page)
