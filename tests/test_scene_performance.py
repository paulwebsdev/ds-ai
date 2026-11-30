import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from paul_ai.scene_performance import validate_scene_performance
from paul_ai.scene_runtime import new_scene_layout,add_scene_actor
from paul_ai.scene_production import new_scene_production,add_production_shot

class ScenePerformanceTests(unittest.TestCase):
 def setUp(self):
  self.project={"project_id":"p","scenes":[{"scene_id":"s","character_ids":["hero"],"environment_id":"env"}],"characters":[{"character_id":"hero"}],"environments":[{"environment_id":"env"}]}
  self.manifest=new_scene_production("p","s");self.manifest["character_ids"]=["hero"];self.manifest["environment_id"]="env";add_production_shot(self.manifest,"Opening","wide",3)
  self.blocking=new_scene_layout("p","s");self.blocking["environment_id"]="env";add_scene_actor(self.blocking,"hero")
  self.track={"track_id":"t","target_id":"hero","channel":"joint_rotation","bone_id":"left_upper_arm","keyframes":[{"time":0,"value":[0,0,0]},{"time":1,"value":[0,0,30]}]}
 def test_valid_performance(self):validate_scene_performance(self.project,self.manifest,self.blocking,[self.track])
 def test_reject_track_for_character_outside_cast(self):
  self.track["target_id"]="villain"
  with self.assertRaisesRegex(ValueError,"outside the scene cast"):validate_scene_performance(self.project,self.manifest,self.blocking,[self.track])
 def test_reject_mismatched_blocking(self):
  self.blocking["scene_id"]="other"
  with self.assertRaises(ValueError):validate_scene_performance(self.project,self.manifest,self.blocking,[])
 def test_reject_invalid_track(self):
  self.track["keyframes"]=[{"time":-1,"value":[0,0,0]}]
  with self.assertRaises(ValueError):validate_scene_performance(self.project,self.manifest,self.blocking,[self.track])

if __name__=="__main__":unittest.main()
