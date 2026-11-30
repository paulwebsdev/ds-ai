import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from paul_ai.production import new_shot, validate_shot
from paul_ai.audio import new_dialogue_line, new_voice_profile, new_audio_cue, add_viseme, validate_dialogue_line
class ProductionTests(unittest.TestCase):
 def test_shot_contract(self):
  shot=new_shot("Village reveal","establishing",4); validate_shot(shot); self.assertEqual(shot["duration_seconds"],4.0)
 def test_invalid_shot_type(self):
  with self.assertRaises(ValueError): new_shot("Bad","impossible")
class AudioMetadataTests(unittest.TestCase):
 def test_dialogue_and_viseme_metadata(self):
  line=new_dialogue_line("amara-id","We must go!","determined"); add_viseme(line,.2,"open",.12); add_viseme(line,0,"closed",.08); validate_dialogue_line(line); self.assertEqual(line["visemes"][0]["shape"],"closed")
 def test_rejects_empty_dialogue(self):
  with self.assertRaises(ValueError): new_dialogue_line("","")
 def test_voice_profile_contract(self):
  p=new_voice_profile("amara-id","Amara voice",rate=1,volume=85); self.assertEqual(p["engine"],"windows_sapi")
  with self.assertRaises(ValueError): new_voice_profile("amara-id","Bad",rate=20)
 def test_audio_cue_contract(self):
  cue=new_audio_cue("line-1","amara-id","We must go!","0001-amara.wav","determined"); self.assertEqual(cue["output_filename"],"0001-amara.wav")
  with self.assertRaises(ValueError): new_audio_cue("x","y","hello","x.wav",rate=11)
if __name__=="__main__": unittest.main()
