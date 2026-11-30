"""Structured story, screenplay and storyboard data helpers."""
from __future__ import annotations
import uuid
from typing import Any

GENRES = {"adventure", "comedy", "fantasy", "supernatural", "sci-fi", "romance", "action", "drama", "mystery", "thriller"}
EMOTIONS = {"neutral", "happy", "sad", "angry", "afraid", "curious", "determined", "surprised", "whispering"}
SHOT_TYPES = {"establishing", "wide", "medium", "close_up", "extreme_close_up", "over_shoulder", "point_of_view", "two_shot"}


def new_story(title: str, genre: str = "adventure", logline: str = "") -> dict[str, Any]:
    return {"format_version": 1, "story_id": str(uuid.uuid4()),
            "title": title.strip() or "Untitled Story", "genre": genre.lower(),
            "logline": logline, "theme": "", "setting": "", "tone": "",
            "characters": [], "scenes": []}


def new_beat(title: str, description: str = "", act: int = 1) -> dict[str, Any]:
    if act not in (1, 2, 3):
        raise ValueError("Act must be 1, 2, or 3.")
    return {"beat_id": str(uuid.uuid4()), "title": title.strip() or "New Beat",
            "description": description, "act": act, "scene_heading": "",
            "location": "", "time_of_day": "DAY", "action": description,
            "duration_seconds": 30, "transition": "", "dialogue": [],
            "storyboard": []}


def add_beat(story: dict[str, Any], beat: dict[str, Any]) -> None:
    if not isinstance(beat.get("title"), str) or not beat["title"].strip():
        raise ValueError("Story beat requires a title.")
    if beat.get("act") not in (1, 2, 3):
        raise ValueError("Story beat act must be 1, 2, or 3.")
    if any(b.get("beat_id") == beat.get("beat_id") for b in story["scenes"]):
        raise ValueError("Duplicate story beat ID.")
    story.setdefault("scenes", []).append(beat)


def add_dialogue(beat: dict[str, Any], character_id: str, text: str,
                 emotion: str = "neutral", parenthetical: str = "") -> None:
    if not character_id or not text.strip():
        raise ValueError("Dialogue requires a character ID and spoken text.")
    if emotion not in EMOTIONS:
        raise ValueError(f"Unsupported dialogue emotion: {emotion}")
    beat.setdefault("dialogue", []).append({
        "dialogue_id": str(uuid.uuid4()), "character_id": character_id,
        "text": text.strip(), "emotion": emotion, "parenthetical": parenthetical.strip()
    })


def add_storyboard_panel(beat: dict[str, Any], shot_type: str = "wide",
                         description: str = "", duration_seconds: float = 3.0,
                         camera_note: str = "") -> dict[str, Any]:
    if shot_type not in SHOT_TYPES:
        raise ValueError(f"Unsupported storyboard shot type: {shot_type}")
    if duration_seconds <= 0:
        raise ValueError("Storyboard panel duration must be positive.")
    panel = {"panel_id": str(uuid.uuid4()), "shot_type": shot_type,
             "description": description.strip(), "duration_seconds": float(duration_seconds),
             "camera_note": camera_note.strip()}
    beat.setdefault("storyboard", []).append(panel)
    return panel


def validate_story(story: dict[str, Any]) -> None:
    if not isinstance(story, dict) or not isinstance(story.get("title"), str) or not story["title"].strip():
        raise ValueError("Story requires a title.")
    if not isinstance(story.get("scenes", []), list):
        raise ValueError("Story scenes must be a list.")
    if story.get("genre", "adventure").lower() not in GENRES:
        raise ValueError("Unsupported story genre.")
    beat_ids: set[str] = set()
    for beat in story.get("scenes", []):
        if not isinstance(beat, dict) or beat.get("act") not in (1, 2, 3):
            raise ValueError("Every story beat must be an object with act 1, 2, or 3.")
        if not isinstance(beat.get("title"), str) or not beat["title"].strip():
            raise ValueError("Every story beat requires a title.")
        beat_id = beat.get("beat_id")
        if beat_id:
            if beat_id in beat_ids:
                raise ValueError(f"Duplicate story beat ID: {beat_id}")
            beat_ids.add(beat_id)
        duration = beat.get("duration_seconds", 30)
        if not isinstance(duration, (int, float)) or duration <= 0:
            raise ValueError("Story scene duration must be positive.")
        dialogue_ids: set[str] = set()
        for line in beat.get("dialogue", []):
            if not line.get("character_id") or not isinstance(line.get("text"), str) or not line["text"].strip():
                raise ValueError("Dialogue requires a character ID and spoken text.")
            if line.get("emotion", "neutral") not in EMOTIONS:
                raise ValueError("Unsupported dialogue emotion.")
            did = line.get("dialogue_id")
            if did and did in dialogue_ids:
                raise ValueError("Duplicate dialogue ID.")
            if did:
                dialogue_ids.add(did)
        panel_ids: set[str] = set()
        for panel in beat.get("storyboard", []):
            if panel.get("shot_type") not in SHOT_TYPES or panel.get("duration_seconds", 0) <= 0:
                raise ValueError("Invalid storyboard panel.")
            pid = panel.get("panel_id")
            if pid and pid in panel_ids:
                raise ValueError("Duplicate storyboard panel ID.")
            if pid:
                panel_ids.add(pid)
