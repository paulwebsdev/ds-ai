import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from paul_ai.rig import new_humanoid_rig, new_pose, set_joint_rotation, validate_pose, validate_rig


class RigTests(unittest.TestCase):
    def test_creates_humanoid_hierarchy(self):
        rig = new_humanoid_rig("character-1")
        validate_rig(rig)
        self.assertEqual(len(rig["bones"]), 20)
        self.assertEqual(rig["bones"][0]["bone_id"], "root")

    def test_pose_contains_every_joint(self):
        rig = new_humanoid_rig("character-1")
        pose = new_pose(rig)
        set_joint_rotation(pose, "left_upper_arm", [0, 0, 35])
        validate_pose(rig, pose)
        self.assertEqual(pose["joint_rotations"]["left_upper_arm"], [0.0, 0.0, 35.0])

    def test_rejects_missing_parent(self):
        rig = new_humanoid_rig("character-1")
        rig["bones"][1]["parent_id"] = "ghost"
        with self.assertRaisesRegex(ValueError, "unknown parent"):
            validate_rig(rig)

    def test_rejects_hierarchy_cycle(self):
        rig = new_humanoid_rig("character-1")
        rig["bones"][1]["parent_id"] = "spine"
        with self.assertRaisesRegex(ValueError, "cycle"):
            validate_rig(rig)

    def test_rejects_pose_for_another_rig(self):
        rig = new_humanoid_rig("character-1")
        other = new_humanoid_rig("character-1")
        pose = new_pose(rig)
        with self.assertRaisesRegex(ValueError, "different rig"):
            validate_pose(other, pose)


if __name__ == "__main__":
    unittest.main()
