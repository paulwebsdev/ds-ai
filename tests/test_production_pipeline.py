import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from paul_ai.animation import new_track, add_keyframe
from paul_ai.project import new_project
from paul_ai.scene import new_scene
from paul_ai.rig import new_humanoid_rig, new_pose
from paul_ai.scene_production import new_scene_production, add_production_shot
from paul_ai.production_pipeline import evaluate_rig, sample_character_performance, build_production_packet


class IntegratedPipelineTests(unittest.TestCase):
    def setUp(self):
        self.project = new_project("Pipeline test")
        self.character = {
            "character_id": "hero", "name": "Hero", "description": "",
            "appearance": {"skin_color": "#996345", "hair_color": "#211a19",
                           "clothing_color": "#287c83", "hair_style": "short",
                           "body_build": "average", "height": 1.0},
            "continuity_notes": ""
        }
        # Keep the fixture contract minimal but valid for the project validator.
        from paul_ai.character import new_character
        self.character = new_character("Hero")
        self.character["character_id"] = "hero"
        self.project["characters"] = [self.character]
        self.scene = new_scene("Opening", 3)
        self.scene["character_ids"] = ["hero"]
        self.project["scenes"] = [self.scene]
        self.rig = new_humanoid_rig("hero")
        self.project["rigs"] = [self.rig]
        self.project["characters"][0]["rig_id"] = self.rig["rig_id"]
        self.project["poses"] = [new_pose(self.rig)]
        self.manifest = new_scene_production(self.project["project_id"], self.scene["scene_id"])
        self.manifest["character_ids"] = ["hero"]
        add_production_shot(self.manifest, "Opening", "wide", 2)

    def test_hierarchical_rig_evaluation(self):
        pose = new_pose(self.rig)
        pose["joint_rotations"]["hips"] = [0, 0, 90]
        result = evaluate_rig(self.rig, pose)
        self.assertAlmostEqual(result["spine"]["position"][0], -0.9, places=5)
        self.assertAlmostEqual(result["spine"]["position"][1], 0.0, places=5)

    def test_performance_samples_joint_and_viseme(self):
        joint = new_track("hero", "joint_rotation")
        joint["bone_id"] = "right_upper_arm"
        add_keyframe(joint, 0, [0, 0, 0])
        add_keyframe(joint, 2, [0, 0, 60])
        mouth = new_track("hero", "viseme")
        mouth["property"] = "mouth"
        add_keyframe(mouth, 0, "rest", "step")
        add_keyframe(mouth, 1, "open", "step")
        sampled = sample_character_performance("hero", self.rig, [joint, mouth], 1)
        self.assertEqual(sampled["joint_rotations"]["right_upper_arm"], [0, 0, 30])
        self.assertEqual(sampled["visemes"]["mouth"], "open")
        self.assertIn("head", sampled["world_bones"])

    def test_builds_bounded_production_packet(self):
        packet = build_production_packet(self.project, self.manifest, 480, 8, 120)
        self.assertEqual(packet["frame_count"], 16)
        self.assertEqual(packet["quality_profile"], "low_resource")
        self.assertEqual(packet["scene_name"], "Opening")

    def test_rejects_animation_bone_not_in_rig(self):
        track = new_track("hero", "joint_rotation")
        track["bone_id"] = "unknown"
        add_keyframe(track, 0, [0, 0, 0])
        self.project["animation_tracks"] = [track]
        self.manifest["animation_track_indices"] = [0]
        with self.assertRaisesRegex(ValueError, "unknown rig bone"):
            build_production_packet(self.project, self.manifest)

    def test_rejects_missing_rig_for_animated_character(self):
        track = new_track("hero", "joint_rotation")
        track["bone_id"] = "head"
        add_keyframe(track, 0, [0, 0, 0])
        self.project["animation_tracks"] = [track]
        self.project["rigs"] = []
        self.project["poses"] = []
        self.project["characters"][0].pop("rig_id", None)
        self.manifest["animation_track_indices"] = [0]
        with self.assertRaisesRegex(ValueError, "no rig"):
            build_production_packet(self.project, self.manifest)

    def test_rejects_render_frame_overrun(self):
        with self.assertRaisesRegex(ValueError, "frame limit"):
            build_production_packet(self.project, self.manifest, 480, 12, 10)


if __name__ == "__main__":
    unittest.main()
