import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from paul_ai.animation import (
    add_keyframe, make_action_tracks, new_track, sample_track, validate_track,
)


class AnimationEngineTests(unittest.TestCase):
    def test_interpolates_numeric_vectors(self):
        track = new_track("character-1", "joint_rotation")
        add_keyframe(track, 0, [0, 0, 0])
        add_keyframe(track, 2, [0, 0, 90])
        self.assertEqual(sample_track(track, 1), [0.0, 0.0, 45.0])

    def test_smooth_interpolation_midpoint(self):
        track = new_track("character-1", "rotation")
        add_keyframe(track, 0, 0)
        add_keyframe(track, 2, 10, "smooth")
        self.assertEqual(sample_track(track, 1), 5.0)

    def test_step_interpolation_holds_left_value(self):
        track = new_track("character-1", "viseme")
        add_keyframe(track, 0, "A", "step")
        add_keyframe(track, 1, "O")
        self.assertEqual(sample_track(track, 0.7), "A")

    def test_action_presets_are_repeatable_and_character_scoped(self):
        tracks = make_action_tracks("amara-1", "wave")
        self.assertTrue(tracks)
        self.assertTrue(all(t["target_id"] == "amara-1" for t in tracks))
        self.assertTrue(all(t["channel"] == "joint_rotation" for t in tracks))
        for track in tracks:
            validate_track(track)
        self.assertIn("right_upper_arm", {t["bone_id"] for t in tracks})

    def test_rejects_unknown_action(self):
        with self.assertRaises(ValueError):
            make_action_tracks("amara-1", "fly")


if __name__ == "__main__":
    unittest.main()
