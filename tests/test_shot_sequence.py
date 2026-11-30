import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from paul_ai.shot_sequence import validate_shot_sequence
from paul_ai.scene_production import new_scene_production,add_production_shot

class ShotSequenceTests(unittest.TestCase):
 def setUp(self):
  self.project={"project_id":"p","scenes":[{"scene_id":"s","character_ids":["hero"],"environment_id":"env"}],"characters":[{"character_id":"hero"}],"environments":[{"environment_id":"env"}]}
  self.manifest=new_scene_production("p","s");self.manifest["character_ids"]=["hero"];self.manifest["environment_id"]="env";add_production_shot(self.manifest,"Opening","wide",3)
 def test_valid_sequence(self):validate_shot_sequence(self.manifest,self.project)
 def test_rejects_invalid_duration(self):
  self.manifest["shots"][0]["duration_seconds"]=0
  with self.assertRaisesRegex(ValueError,"duration"):validate_shot_sequence(self.manifest,self.project)
 def test_rejects_duplicate_shot_ids(self):
  self.manifest["shots"].append(dict(self.manifest["shots"][0]))
  with self.assertRaisesRegex(ValueError,"Duplicate shot ID"):validate_shot_sequence(self.manifest,self.project)

if __name__=="__main__":unittest.main()
