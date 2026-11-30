import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from paul_ai.scene_production import new_scene_production,add_production_shot
from paul_ai.stage_3d import validate_stage_job

class Stage3DTests(unittest.TestCase):
 def setUp(self):
  self.project={"project_id":"p","scenes":[{"scene_id":"s","character_ids":["hero"],"environment_id":"env"}],"characters":[{"character_id":"hero"}],"environments":[{"environment_id":"env"}]}
  self.manifest=new_scene_production("p","s");self.manifest["character_ids"]=["hero"];self.manifest["environment_id"]="env";add_production_shot(self.manifest,"Opening","wide",2)
 def test_valid_stage_job(self):
  job=validate_stage_job(self.project,self.manifest,640,6,60)
  self.assertEqual(job["frame_count"],12);self.assertEqual(job["actor_count"],1)
 def test_rejects_invalid_width(self):
  with self.assertRaisesRegex(ValueError,"width"):validate_stage_job(self.project,self.manifest,700)
 def test_rejects_frame_overrun(self):
  with self.assertRaisesRegex(ValueError,"frame limit"):validate_stage_job(self.project,self.manifest,640,12,10)
 def test_rejects_manifest_project_mismatch(self):
  self.manifest["project_id"]="other"
  with self.assertRaisesRegex(ValueError,"different project"):validate_stage_job(self.project,self.manifest)

if __name__=="__main__":unittest.main()
