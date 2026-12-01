import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from paul_ai.project import new_project, validate_project
from paul_ai.character import new_character
from paul_ai.environment import new_environment
from paul_ai.animation import new_track, add_keyframe
from paul_ai.rig import new_humanoid_rig, new_pose


class ProjectBundleTests(unittest.TestCase):
    def test_new_project_has_all_pipeline_collections(self):
        project = new_project("Pilot Film")
        validate_project(project)
        for key in ("characters", "environments", "scenes", "animation_tracks", "rigs", "poses", "audio_cues", "assets", "export"):
            self.assertIn(key, project)

    def test_validates_character_and_environment_collections(self):
        project = new_project("Pilot")
        project["characters"].append(new_character("Amara"))
        project["environments"].append(new_environment("Moonlit village"))
        character = new_character("Amara")
        project["characters"].append(character)
        rig = new_humanoid_rig(character["character_id"])
        project["rigs"].append(rig)
        character["rig_id"] = rig["rig_id"]
        project["poses"].append(new_pose(rig))
        validate_project(project)

    def test_rejects_character_with_unknown_rig(self):
        project = new_project("Pilot")
        character = new_character("Amara")
        character["rig_id"] = "missing-rig"
        project["characters"].append(character)
        with self.assertRaisesRegex(ValueError, "unknown rig"):
            validate_project(project)

    def test_rejects_duplicate_character_ids(self):
        project = new_project("Pilot")
        character = new_character("Amara")
        project["characters"] = [character, dict(character)]
        with self.assertRaisesRegex(ValueError, "Duplicate character ID"):
            validate_project(project)

    def test_rejects_animation_track_with_unknown_target(self):
        project = new_project("Pilot")
        track = new_track("missing-character", "position")
        add_keyframe(track, 0, [0, 0, 0])
        project["animation_tracks"].append(track)
        with self.assertRaisesRegex(ValueError, "unknown target"):
            validate_project(project)


    def test_validates_audio_cue_references_and_safe_filename(self):
        from paul_ai.audio import new_audio_cue
        from paul_ai.character import new_character
        project = new_project("Audio film")
        character = new_character("Amara")
        project["characters"].append(character)
        cue = new_audio_cue("dialogue-1", character["character_id"], "We must go!", "amara.wav")
        project["audio_cues"].append(cue)
        validate_project(project)

    def test_rejects_audio_cue_with_unknown_character(self):
        from paul_ai.audio import new_audio_cue
        project = new_project("Audio film")
        project["audio_cues"].append(new_audio_cue("dialogue-1", "missing", "Go!", "go.wav"))
        with self.assertRaisesRegex(ValueError, "unknown character"):
            validate_project(project)

    def test_rejects_audio_cue_path_traversal_and_invalid_timing(self):
        from paul_ai.audio import new_audio_cue
        from paul_ai.character import new_character
        project = new_project("Audio film")
        character = new_character("Amara")
        project["characters"].append(character)
        cue = new_audio_cue("dialogue-1", character["character_id"], "Go!", "go.wav")
        cue["output_filename"] = "../outside.wav"
        project["audio_cues"].append(cue)
        with self.assertRaisesRegex(ValueError, "safe filename"):
            validate_project(project)
        cue["output_filename"] = "go.wav"
        cue["start_seconds"] = -1
        with self.assertRaisesRegex(ValueError, "start_seconds"):
            validate_project(project)


    def test_rejects_windows_path_in_audio_filename(self):
        from paul_ai.audio import new_audio_cue
        from paul_ai.character import new_character
        project = new_project("Audio film")
        character = new_character("Amara")
        project["characters"].append(character)
        cue = new_audio_cue("dialogue-1", character["character_id"], "Go!", "go.wav")
        cue["output_filename"] = r"..\\outside.wav"
        project["audio_cues"].append(cue)
        with self.assertRaisesRegex(ValueError, "safe filename"):
            validate_project(project)

    def test_accepts_legacy_v1_project_shape(self):
        project = new_project("Legacy")
        for key in ("story", "characters", "environments", "animation_tracks", "audio_cues", "assets", "export"):
            project.pop(key)
        validate_project(project)


if __name__ == "__main__":
    unittest.main()
