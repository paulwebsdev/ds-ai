import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from paul_ai.animation import new_track,add_keyframe
from paul_ai.character_animation import sample_joint_pose,build_frame_schedule
class CharacterAnimationTests(unittest.TestCase):
 def test_sample(self):
  t=new_track("hero","joint_rotation");t["bone_id"]="arm";add_keyframe(t,0,[0,0,0]);add_keyframe(t,1,[0,0,90]);self.assertEqual(sample_joint_pose("hero",[t],.5)["arm"],[0,0,45])
 def test_other_character_ignored(self):
  t=new_track("other","joint_rotation");t["bone_id"]="head";add_keyframe(t,0,[0,0,30]);self.assertEqual(sample_joint_pose("hero",[t],0),{})
 def test_bone_id_required(self):
  t=new_track("hero","joint_rotation");add_keyframe(t,0,[0,0,0])
  with self.assertRaisesRegex(ValueError,"bone_id"):sample_joint_pose("hero",[t],0)
 def test_schedule(self):self.assertEqual(build_frame_schedule(1,4),[0,.25,.5,.75])
 def test_limit(self):
  with self.assertRaisesRegex(ValueError,"safety limit"):build_frame_schedule(100,30)
 def test_fps(self):
  with self.assertRaisesRegex(ValueError,"FPS"):build_frame_schedule(1,0)
if __name__=="__main__":unittest.main()
