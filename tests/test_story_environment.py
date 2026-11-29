import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from paul_ai.story import new_story, new_beat, add_beat, add_dialogue
from paul_ai.environment import new_environment, add_prop, validate_environment

class StoryTests(unittest.TestCase):
    def test_story_and_beat(self):
        story=new_story("The Lost Drum")
        beat=new_beat("The call to adventure","A mysterious sound crosses the village.")
        add_beat(story,beat)
        add_dialogue(beat,"amara-id","Did you hear that?")
        self.assertEqual(len(story["scenes"]),1)
        self.assertEqual(beat["dialogue"][0]["text"],"Did you hear that?")
    def test_invalid_act(self):
        with self.assertRaises(ValueError): new_beat("Bad",act=4)

class EnvironmentTests(unittest.TestCase):
    def test_environment_with_prop(self):
        env=new_environment("Village Square")
        prop=add_prop(env,"Ancient Drum","prop",(1,0,2))
        validate_environment(env)
        self.assertEqual(prop["position"],[1,0,2])
    def test_invalid_prop_name(self):
        with self.assertRaises(ValueError): add_prop(new_environment("Set")," ")

if __name__=="__main__": unittest.main()
