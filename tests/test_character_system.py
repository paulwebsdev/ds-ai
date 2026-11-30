import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from paul_ai.character import new_character,clone_character,validate_character,new_character_placement,APPEARANCE_PRESETS
class CharacterSystemTests(unittest.TestCase):
 def test_all_presets(self):
  for preset in APPEARANCE_PRESETS:
   c=new_character("Test",preset=preset); validate_character(c); self.assertEqual(c["metadata"]["preset"],preset)
 def test_clone_keeps_look_but_gets_new_identity(self):
  a=new_character("Amara"); b=clone_character(a,"Amara Alt")
  self.assertNotEqual(a["character_id"],b["character_id"]); self.assertEqual(a["appearance"],b["appearance"]); self.assertIsNone(b["rig_id"])
 def test_invalid_color_and_height(self):
  c=new_character("A"); c["appearance"]["skin_color"]="brown"
  with self.assertRaises(ValueError): validate_character(c)
  c=new_character("A"); c["appearance"]["height"]=9
  with self.assertRaises(ValueError): validate_character(c)
 def test_placement_references_character_and_scene(self):
  p=new_character_placement("char-1","scene-1",[1,0,2],scale=1.2)
  self.assertEqual(p["character_id"],"char-1"); self.assertEqual(p["scene_id"],"scene-1"); self.assertEqual(p["transform"]["scale"],1.2)
 def test_invalid_placement_scale(self):
  with self.assertRaises(ValueError): new_character_placement("c","s",scale=0)
if __name__=="__main__": unittest.main()
