import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from paul_ai.audio_timeline import new_audio_timeline,add_audio_clip,validate_audio_timeline

class AudioTimelineTests(unittest.TestCase):
 def test_create_and_validate_mix(self):
  t=new_audio_timeline("p");c=add_audio_clip(t,"voice.wav","dialogue",1.5,2.0,.8,"hero","dlg1")
  c["fade_in_seconds"]=.2;c["fade_out_seconds"]=.3
  validate_audio_timeline(t,"p")
 def test_reject_invalid_role_gain_fade_and_project(self):
  t=new_audio_timeline("p");add_audio_clip(t,"music.wav","music")
  with self.assertRaises(ValueError):validate_audio_timeline(t,"other")
  t["tracks"][0]["gain"]=3
  with self.assertRaises(ValueError):validate_audio_timeline(t)
  t["tracks"][0]["gain"]=1;t["tracks"][0]["duration_seconds"]=1;t["tracks"][0]["fade_in_seconds"]=2
  with self.assertRaises(ValueError):validate_audio_timeline(t)

if __name__=="__main__":unittest.main()
