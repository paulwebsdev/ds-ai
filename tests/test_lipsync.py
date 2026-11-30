import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from paul_ai.lipsync import text_to_visemes, visemes_to_track, build_lipsync_bundle
from paul_ai.animation import sample_track, validate_track
class LipSyncTests(unittest.TestCase):
 def test_visemes_cover_audio_duration(self):
  v=text_to_visemes("Hello world",2.0)
  self.assertAlmostEqual(v[0]["start_seconds"],0)
  self.assertAlmostEqual(v[-1]["start_seconds"]+v[-1]["duration_seconds"],2.0,places=3)
  self.assertTrue(all(x["duration_seconds"]>0 for x in v))
 def test_start_offset_is_preserved(self):
  v=text_to_visemes("Hi",1.5,3.0)
  self.assertEqual(v[0]["start_seconds"],3.0)
  self.assertAlmostEqual(v[-1]["start_seconds"]+v[-1]["duration_seconds"],4.5,places=3)
 def test_repeated_shapes_are_merged(self):
  v=text_to_visemes("MMM",1.0)
  self.assertEqual(len(v),1);self.assertEqual(v[0]["shape"],"closed")
 def test_builds_valid_viseme_track(self):
  b=build_lipsync_bundle("dlg1","hero1","Amara!",1.2)
  t=b["animation_tracks"][0];validate_track(t)
  self.assertEqual(t["channel"],"viseme")
  self.assertEqual(sample_track(t,0),b["visemes"][0]["shape"])
  self.assertEqual(sample_track(t,1.3),"rest")
 def test_rejects_bad_duration_or_empty_text(self):
  with self.assertRaises(ValueError):text_to_visemes("hello",0)
  with self.assertRaises(ValueError):text_to_visemes("  ",1)
 def test_rejects_empty_character_id(self):
  with self.assertRaises(ValueError):visemes_to_track("",[{"start_seconds":0,"duration_seconds":1,"shape":"A"}])
if __name__=="__main__":unittest.main()
