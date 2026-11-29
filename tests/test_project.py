import sys
import tempfile
import unittest
from pathlib import Path

# Make the src-layout package importable without installing dependencies.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from paul_ai.project import load_project, new_project, save_project, slugify, validate_project


class ProjectTests(unittest.TestCase):
    def test_new_project_has_low_resource_defaults(self):
        project = new_project("First Story")
        self.assertEqual(project["format_version"], 1)
        self.assertEqual(project["settings"]["resource_profile"], "low")
        self.assertEqual(project["scenes"], [])

    def test_save_and_load_round_trip(self):
        with tempfile.TemporaryDirectory() as temp:
            project = new_project("My Story")
            path = save_project(Path(temp) / "story", project)
            loaded = load_project(path.parent)
            self.assertEqual(loaded["name"], "My Story")
            self.assertEqual(loaded["project_id"], project["project_id"])

    def test_rejects_missing_required_fields(self):
        with self.assertRaises(ValueError):
            validate_project({"name": "broken"})

    def test_rejects_unknown_format_version(self):
        project = new_project("Future")
        project["format_version"] = 999
        with self.assertRaises(ValueError):
            validate_project(project)

    def test_slugify(self):
        self.assertEqual(slugify("My First Story!"), "my-first-story")


if __name__ == "__main__":
    unittest.main()
