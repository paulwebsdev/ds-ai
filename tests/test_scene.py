import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from paul_ai.project import new_project, save_project, load_project
from paul_ai.scene import add_scene, new_scene, validate_scene


class SceneTests(unittest.TestCase):
    def test_scene_defaults(self):
        scene = new_scene("Opening")
        self.assertEqual(scene["name"], "Opening")
        self.assertEqual(scene["duration_seconds"], 10.0)
        self.assertEqual(scene["character_ids"], [])

    def test_rejects_non_positive_duration(self):
        for duration in (0, -1):
            with self.assertRaises(ValueError):
                new_scene("Invalid", duration)

    def test_scene_is_saved_and_loaded_with_project(self):
        with tempfile.TemporaryDirectory() as temp:
            project = new_project("Episode One")
            scene = new_scene("The Village")
            add_scene(project, scene)
            save_project(Path(temp) / "episode", project)
            loaded = load_project(Path(temp) / "episode")
            self.assertEqual(loaded["scenes"][0]["scene_id"], scene["scene_id"])

    def test_rejects_invalid_scene(self):
        with self.assertRaises(ValueError):
            validate_scene({"name": "Incomplete"})


if __name__ == "__main__":
    unittest.main()
