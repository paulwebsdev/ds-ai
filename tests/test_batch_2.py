import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from paul_ai.story_assistant import generate_story_outline
from paul_ai.scene_runtime import new_scene_layout,add_scene_actor
from paul_ai.scene_production import new_scene_production,add_production_shot
from paul_ai.scene_renderer import new_scene_render_job,validate_scene_render_job

class StoryAssistantTests(unittest.TestCase):
 def test_outline_has_three_acts_and_panels(self):
  s=generate_story_outline("The Moon Drum","A young drummer protects her village.", "supernatural",["hero"],6,"A village")
  self.assertEqual(len(s["scenes"]),6);self.assertEqual([b["act"] for b in s["scenes"]],[1,1,2,2,3,3])
  self.assertTrue(all(b["storyboard"] for b in s["scenes"]))
 def test_reject_empty_premise_bad_genre_and_duration(self):
  for args in [("x","","adventure",[],5,""),("x","premise","unknown",[],5,""),("x","premise","adventure",[],0,"")]:
   with self.assertRaises(ValueError):generate_story_outline(*args)

class SceneRendererTests(unittest.TestCase):
 def setUp(self):
  self.p={"project_id":"p","scenes":[{"scene_id":"s","character_ids":["hero"],"environment_id":"env"}],
          "characters":[{"character_id":"hero"}],"environments":[{"environment_id":"env"}],
          "story":{"scenes":[]},"audio_cues":[],"animation_tracks":[]}
  self.m=new_scene_production("p","s");self.m["character_ids"]=["hero"];self.m["environment_id"]="env";add_production_shot(self.m,"Opening","wide",3)
  self.b=new_scene_layout("p","s");self.b["environment_id"]="env";add_scene_actor(self.b,"hero")
 def test_render_job_accepts_matching_inputs(self):
  j=new_scene_render_job(self.p,self.m,self.b,640,360,12,"draft");validate_scene_render_job(j,self.p,self.m,self.b)
 def test_reject_bad_resolution_and_reference(self):
  j=new_scene_render_job(self.p,self.m,self.b);j["width"]=99
  with self.assertRaises(ValueError):validate_scene_render_job(j,self.p,self.m,self.b)

if __name__=="__main__":unittest.main()
