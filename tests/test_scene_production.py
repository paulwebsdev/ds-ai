import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from paul_ai.project import new_project
from paul_ai.scene import new_scene
from paul_ai.character import new_character
from paul_ai.environment import new_environment
from paul_ai.story import new_story, new_beat, add_dialogue
from paul_ai.audio import new_audio_cue
from paul_ai.scene_production import new_scene_production, add_production_shot, validate_scene_production

class SceneProductionTests(unittest.TestCase):
    def setUp(self):
        self.p=new_project("Pilot")
        self.c=new_character("Amara"); self.p["characters"].append(self.c)
        self.e=new_environment("Village"); self.p["environments"].append(self.e)
        self.s=new_scene("Opening"); self.s["character_ids"]=[self.c["character_id"]]; self.s["environment_id"]=self.e["environment_id"]; self.p["scenes"].append(self.s)
        self.story=new_story("Pilot"); beat=new_beat("Opening",1); add_dialogue(beat,self.c["character_id"],"We must go!"); line=beat["dialogue"][0]; self.story["scenes"].append(beat); self.p["story"]=self.story
        self.cue=new_audio_cue(line["dialogue_id"],self.c["character_id"],line["text"],"line.wav"); self.p["audio_cues"].append(self.cue)
        self.m=new_scene_production(self.p["project_id"],self.s["scene_id"])
        self.m["character_ids"]=[self.c["character_id"]]; self.m["environment_id"]=self.e["environment_id"]
        self.m["dialogue_ids"]=[line["dialogue_id"]]; self.m["audio_cue_ids"]=[self.cue["cue_id"]]
        add_production_shot(self.m,"Opening wide","wide",4)
    def test_valid_manifest(self): validate_scene_production(self.m,self.p)
    def test_rejects_wrong_project(self):
        self.m["project_id"]="wrong"
        with self.assertRaisesRegex(ValueError,"different project"): validate_scene_production(self.m,self.p)
    def test_rejects_character_not_in_scene(self):
        self.m["character_ids"]=["missing"]
        with self.assertRaisesRegex(ValueError,"unknown character"): validate_scene_production(self.m,self.p)
    def test_rejects_environment_mismatch(self):
        self.m["environment_id"]="missing"
        with self.assertRaisesRegex(ValueError,"environment"): validate_scene_production(self.m,self.p)
    def test_rejects_duplicate_shot(self):
        self.m["shots"].append(dict(self.m["shots"][0]))
        with self.assertRaisesRegex(ValueError,"Duplicate shot"): validate_scene_production(self.m,self.p)
    def test_rejects_audio_for_unselected_dialogue(self):
        self.m["dialogue_ids"]=[]
        with self.assertRaisesRegex(ValueError,"selected dialogue"): validate_scene_production(self.m,self.p)

if __name__=="__main__": unittest.main()
