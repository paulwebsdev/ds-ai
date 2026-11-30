import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from paul_ai.motion_library import build_motion_clip

class MotionLibraryTests(unittest.TestCase):
 def test_builds_wave_clip_for_character(self):
  clip=build_motion_clip("hero","wave",4,1.2)
  self.assertEqual(clip["character_id"],"hero");self.assertTrue(clip["tracks"])
  self.assertEqual(max(k["time"] for t in clip["tracks"] for k in t["keyframes"]),4)
  self.assertTrue(all(t["target_id"]=="hero" for t in clip["tracks"]))
 def test_scales_intensity(self):
  a=build_motion_clip("hero","wave",2,1);b=build_motion_clip("hero","wave",2,2)
  self.assertEqual(b["tracks"][0]["keyframes"][1]["value"][2],a["tracks"][0]["keyframes"][1]["value"][2]*2)
 def test_rejects_unknown_action_and_bounds(self):
  for args in [("hero","dance",2,1),("hero","walk",.1,1),("hero","run",2,3)]:
   with self.assertRaises(ValueError):build_motion_clip(*args)

if __name__=="__main__":unittest.main()
