import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from paul_ai.rig import new_humanoid_rig
from paul_ai.scene_runtime import evaluate_rig,new_scene_layout,add_scene_actor,validate_scene_layout

class SceneRuntimeTests(unittest.TestCase):
    def project(self):
        return {"project_id":"p1","scenes":[{"scene_id":"s1","character_ids":["hero","friend"],"environment_id":"env1"}],
                "characters":[{"character_id":"hero"},{"character_id":"friend"}],"environments":[{"environment_id":"env1"}]}
    def test_parent_rotation_moves_child_offset(self):
        p=evaluate_rig(new_humanoid_rig("hero"),{"hips":[0,0,90]})
        self.assertAlmostEqual(p["spine"]["position"][0],-.18,places=5)
        self.assertAlmostEqual(p["spine"]["position"][1],.9,places=5)
    def test_all_bones_resolved(self):
        rig=new_humanoid_rig("hero")
        self.assertEqual(set(evaluate_rig(rig)),{b["bone_id"] for b in rig["bones"]})
    def test_layout_validates_cast_and_environment(self):
        p=self.project();l=new_scene_layout("p1","s1");l["environment_id"]="env1"
        add_scene_actor(l,"hero",[-1,0,0]);add_scene_actor(l,"friend",[1,0,0],scale=.9)
        validate_scene_layout(l,p)
    def test_unknown_actor_rejected(self):
        p=self.project();l=new_scene_layout("p1","s1");add_scene_actor(l,"villain")
        with self.assertRaisesRegex(ValueError,"not a character"):validate_scene_layout(l,p)
    def test_bad_action_and_scale_rejected(self):
        p=self.project();l=new_scene_layout("p1","s1");a=add_scene_actor(l,"hero");a["animation"]="teleport"
        with self.assertRaisesRegex(ValueError,"animation"):validate_scene_layout(l,p)
        a["animation"]="idle";a["scale"]=0
        with self.assertRaisesRegex(ValueError,"scale"):validate_scene_layout(l,p)
    def test_wrong_environment_rejected(self):
        p=self.project();l=new_scene_layout("p1","s1");l["environment_id"]="wrong"
        with self.assertRaisesRegex(ValueError,"environment"):validate_scene_layout(l,p)

if __name__=="__main__":unittest.main()
