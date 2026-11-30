import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from paul_ai.movie import new_movie_timeline, add_movie_scene, validate_movie_timeline

class MovieTimelineTests(unittest.TestCase):
    def setUp(self):
        self.movie=new_movie_timeline("Pilot")
        add_movie_scene(self.movie,"Opening",["0001.png","0002.png"])
    def test_valid_movie(self): validate_movie_timeline(self.movie)
    def test_rejects_empty_scene(self):
        self.movie["scenes"][0]["frame_files"]=[]
        with self.assertRaisesRegex(ValueError,"at least one frame"): validate_movie_timeline(self.movie)
    def test_rejects_duplicate_scene_ids(self):
        self.movie["scenes"].append(dict(self.movie["scenes"][0]))
        with self.assertRaisesRegex(ValueError,"unique scene ID"): validate_movie_timeline(self.movie)
    def test_rejects_bad_fps(self):
        self.movie["fps"]=60
        with self.assertRaisesRegex(ValueError,"FPS"): validate_movie_timeline(self.movie)
    def test_rejects_non_webm_export(self):
        self.movie["video_format"]="mp4"
        with self.assertRaisesRegex(ValueError,"WebM"): validate_movie_timeline(self.movie)
    def test_accepts_fade_transition(self):\n        self.movie["scenes"][0]["transition"]="fade"\n        validate_movie_timeline(self.movie)\n    def test_rejects_unknown_transition(self):\n        self.movie["scenes"][0]["transition"]="wipe"\n        with self.assertRaisesRegex(ValueError,"transition"): validate_movie_timeline(self.movie)\n    def test_rejects_negative_audio_fade(self):\n        self.movie["audio_tracks"]=[{"audio_id":"a1","file":"music.wav","fade_in_seconds":-1}]\n        with self.assertRaisesRegex(ValueError,"fade_in_seconds"): validate_movie_timeline(self.movie)\n    def test_rejects_invalid_audio_volume(self):
        self.movie["audio_tracks"]=[{"audio_id":"a1","file":"music.wav","start_seconds":0,"volume":3}]
        with self.assertRaisesRegex(ValueError,"volume"): validate_movie_timeline(self.movie)

if __name__=="__main__": unittest.main()
