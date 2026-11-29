import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from paul_ai.production import new_shot, validate_shot
from paul_ai.audio import new_dialogue_line, add_viseme, validate_dialogue_line

class ProductionTests(unittest.TestCase):
    def test_shot_contract(self):
        shot=new_shot("Village reveal","establishing",4)
        validate_shot(shot)
        self.assertEqual(shot["duration_seconds"],4.0)
    def test_invalid_shot_type(self):
        with self.assertRaises(ValueError): new_shot("Bad","impossible")

class AudioMetadataTests(unittest.TestCase):
    def test_dialogue_and_viseme_metadata(self):
        line=new_dialogue_line("amara-id","We must go!","determined")
        add_viseme(line,.2,"open",.12)
        add_viseme(line,0,"closed",.08)
        validate_dialogue_line(line)
        self.assertEqual(line["visemes"][0]["shape"],"closed")
    def test_rejects_empty_dialogue(self):
        with self.assertRaises(ValueError): new_dialogue_line("","")
if __name__=="__main__": unittest.main()
