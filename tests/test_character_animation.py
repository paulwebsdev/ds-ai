import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from paul_ai.character import new_character, validate_character
from paul_ai.animation import new_track, add_keyframe, validate_track

class CharacterTests(unittest.TestCase):
    def test_character_has_stable_identity_and_appearance(self):
        character = new_character("Amara")
        validate_character(character)
        self.assertTrue(character["character_id"])
        self.assertEqual(character["appearance"]["body_color"], "#8b6b52")

    def test_rejects_invalid_color(self):
        character = new_character("Amara")
        character["appearance"]["body_color"] = "brown"
        with self.assertRaises(ValueError):
            validate_character(character)

class AnimationTests(unittest.TestCase):
    def test_keyframes_are_sorted(self):
        track = new_track("character-1", "position")
        add_keyframe(track, 2, [2, 0, 0])
        add_keyframe(track, 0, [0, 0, 0])
        validate_track(track)
        self.assertEqual([f["time"] for f in track["keyframes"]], [0.0, 2.0])

    def test_rejects_duplicate_time(self):
        track = new_track("character-1", "position")
        add_keyframe(track, 1, [0, 0, 0])
        with self.assertRaises(ValueError):
            add_keyframe(track, 1, [1, 0, 0])

    def test_rejects_unknown_channel(self):
        with self.assertRaises(ValueError):
            new_track("character-1", "magic")

if __name__ == "__main__":
    unittest.main()
