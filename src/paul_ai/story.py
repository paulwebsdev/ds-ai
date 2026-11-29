"""Structured screenplay/story data helpers."""
from __future__ import annotations
import uuid
from typing import Any

def new_story(title: str, genre: str = "adventure", logline: str = "") -> dict[str, Any]:
    return {"story_id": str(uuid.uuid4()), "title": title.strip() or "Untitled Story",
            "genre": genre, "logline": logline, "characters": [], "scenes": [],
            "format_version": 1}

def new_beat(title: str, description: str = "", act: int = 1) -> dict[str, Any]:
    if act not in (1, 2, 3):
        raise ValueError("Act must be 1, 2, or 3.")
    return {"beat_id": str(uuid.uuid4()), "title": title.strip() or "New Beat",
            "description": description, "act": act, "dialogue": []}

def add_beat(story: dict[str, Any], beat: dict[str, Any]) -> None:
    if not isinstance(beat.get("title"), str) or not beat["title"].strip():
        raise ValueError("Story beat requires a title.")
    if beat.get("act") not in (1, 2, 3):
        raise ValueError("Story beat act must be 1, 2, or 3.")
    if any(b.get("beat_id") == beat.get("beat_id") for b in story["scenes"]):
        raise ValueError("Duplicate story beat ID.")
    story["scenes"].append(beat)

def add_dialogue(beat: dict[str, Any], character_id: str, text: str, emotion: str = "neutral") -> None:
    if not character_id or not text.strip():
        raise ValueError("Dialogue requires a character ID and spoken text.")
    beat.setdefault("dialogue", []).append({
        "dialogue_id": str(uuid.uuid4()), "character_id": character_id,
        "text": text.strip(), "emotion": emotion
    })
