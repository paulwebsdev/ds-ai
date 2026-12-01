"""Versioned project bundle operations using only the Python standard library."""
from __future__ import annotations

import json
import re
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from . import PROJECT_FORMAT_VERSION
from .config import DEFAULT_SETTINGS
from .scene import validate_scene
from .character import validate_character
from .environment import validate_environment
from .animation import validate_track
from .rig import validate_rig, validate_pose
from .story import validate_story
from .audio import validate_audio_cue


def slugify(name: str) -> str:
    value = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return value or "untitled-project"


def new_project(name: str) -> dict[str, Any]:
    now = datetime.now(timezone.utc).isoformat()
    return {
        "format_version": PROJECT_FORMAT_VERSION,
        "project_id": str(uuid.uuid4()),
        "name": name.strip() or "Untitled Project",
        "created_at": now,
        "updated_at": now,
        "settings": dict(DEFAULT_SETTINGS),
        "story": None,
        "characters": [],
        "environments": [],
        "scenes": [],
        "animation_tracks": [],
        "rigs": [],
        "poses": [],
        "audio_cues": [],
        "assets": [],
        "export": {"width": 1280, "height": 720, "fps": 24, "format": "mp4"},
    }


def _unique_ids(items: list[dict[str, Any]], key: str, label: str) -> set[str]:
    found: set[str] = set()
    for item in items:
        value = item.get(key)
        if not isinstance(value, str) or not value:
            raise ValueError(f"Every {label} requires a non-empty {key}.")
        if value in found:
            raise ValueError(f"Duplicate {label} ID: {value}")
        found.add(value)
    return found


def validate_project(data: dict[str, Any]) -> None:
    required = ("format_version", "project_id", "name", "created_at", "updated_at", "settings", "scenes")
    missing = [key for key in required if key not in data]
    if missing:
        raise ValueError("Project is missing required fields: " + ", ".join(missing))
    if data["format_version"] != PROJECT_FORMAT_VERSION:
        raise ValueError(f"Unsupported project format version: {data['format_version']}")
    if not isinstance(data["settings"], dict) or not isinstance(data["scenes"], list):
        raise ValueError("Project settings must be an object and scenes must be a list.")

    # Collections added after v1's first release are optional when loading older projects.
    for key in ("characters", "environments", "animation_tracks", "rigs", "poses", "audio_cues", "assets"):
        if key in data and not isinstance(data[key], list):
            raise ValueError(f"Project {key} must be a list.")
    if "story" in data and data["story"] is not None and not isinstance(data["story"], dict):
        raise ValueError("Project story must be an object or null.")

    characters = data.get("characters", [])
    environments = data.get("environments", [])
    _unique_ids(characters, "character_id", "character")
    _unique_ids(environments, "environment_id", "environment")
    for character in characters:
        validate_character(character)
    for environment in environments:
        validate_environment(environment)

    scene_ids = _unique_ids(data["scenes"], "scene_id", "scene") if data["scenes"] else set()
    character_ids = {c["character_id"] for c in characters}
    environment_ids = {e["environment_id"] for e in environments}
    for scene in data["scenes"]:
        validate_scene(scene)
        unknown_characters = set(scene["character_ids"]) - character_ids
        if unknown_characters:
            raise ValueError("Scene references unknown character IDs: " + ", ".join(sorted(unknown_characters)))
        if scene["environment_id"] is not None and scene["environment_id"] not in environment_ids:
            raise ValueError("Scene references unknown environment: " + str(scene["environment_id"]))

    rigs = data.get("rigs", [])
    rig_ids = _unique_ids(rigs, "rig_id", "rig") if rigs else set()
    for rig in rigs:
        validate_rig(rig)
        if rig["character_id"] not in character_ids:
            raise ValueError("Rig references unknown character: " + str(rig["character_id"]))
    for character in characters:
        if character.get("rig_id") is not None and character["rig_id"] not in rig_ids:
            raise ValueError("Character references unknown rig: " + str(character["rig_id"]))
    for pose in data.get("poses", []):
        if pose.get("rig_id") not in rig_ids:
            raise ValueError("Pose references unknown rig: " + str(pose.get("rig_id")))
        rig = next(item for item in rigs if item["rig_id"] == pose["rig_id"])
        validate_pose(rig, pose)

    audio_cues = data.get("audio_cues", [])
    cue_ids = _unique_ids(audio_cues, "cue_id", "audio cue") if audio_cues else set()
    dialogue_ids: set[str] = set()
    if story := data.get("story"):
        for beat in story.get("scenes", []):
            for line in beat.get("dialogue", []):
                if isinstance(line, dict) and isinstance(line.get("dialogue_id"), str):
                    dialogue_ids.add(line["dialogue_id"])
    for cue in audio_cues:
        validate_audio_cue(cue)
        if cue["character_id"] not in character_ids:
            raise ValueError("Audio cue references unknown character: " + cue["character_id"])
        if dialogue_ids and cue["dialogue_id"] not in dialogue_ids:
            raise ValueError("Audio cue references unknown dialogue: " + cue["dialogue_id"])

    tracks = data.get("animation_tracks", [])
    for track in tracks:
        validate_track(track)
        target = track["target_id"]
        if target not in scene_ids and target not in {c["character_id"] for c in characters}:
            raise ValueError(f"Animation track references unknown target: {target}")

    story = data.get("story")
    if story is not None:
        validate_story(story)
        for beat in story.get("scenes", []):
            if not isinstance(beat, dict) or beat.get("act") not in (1, 2, 3):
                raise ValueError("Every story beat must be an object with act 1, 2, or 3.")
            for line in beat.get("dialogue", []):
                if line.get("character_id") not in character_ids:
                    raise ValueError("Story dialogue references a character not in this project.")


def save_project(folder: str | Path, data: dict[str, Any]) -> Path:
    validate_project(data)
    target_dir = Path(folder)
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "project.json"
    data["updated_at"] = datetime.now(timezone.utc).isoformat()
    temporary_name = None
    try:
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=target_dir, delete=False) as handle:
            temporary_name = handle.name
            json.dump(data, handle, indent=2, ensure_ascii=False)
            handle.write("\n")
        Path(temporary_name).replace(target)
    finally:
        if temporary_name and Path(temporary_name).exists():
            Path(temporary_name).unlink()
    return target


def load_project(folder: str | Path) -> dict[str, Any]:
    path = Path(folder) / "project.json"
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    validate_project(data)
    return data
