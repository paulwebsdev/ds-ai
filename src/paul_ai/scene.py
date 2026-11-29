"""Scene data contracts and safe project-scene operations."""
from __future__ import annotations

import uuid
from typing import Any


def new_scene(name: str, duration_seconds: float = 10.0) -> dict[str, Any]:
    if duration_seconds <= 0:
        raise ValueError("Scene duration must be greater than zero.")
    return {
        "scene_id": str(uuid.uuid4()),
        "name": name.strip() or "Untitled Scene",
        "duration_seconds": float(duration_seconds),
        "environment_id": None,
        "character_ids": [],
        "shots": [],
        "dialogue": [],
    }


def validate_scene(scene: dict[str, Any]) -> None:
    required = ("scene_id", "name", "duration_seconds", "environment_id",
                "character_ids", "shots", "dialogue")
    missing = [key for key in required if key not in scene]
    if missing:
        raise ValueError("Scene is missing required fields: " + ", ".join(missing))
    if not isinstance(scene["name"], str) or not scene["name"].strip():
        raise ValueError("Scene name must be a non-empty string.")
    if not isinstance(scene["duration_seconds"], (int, float)) or scene["duration_seconds"] <= 0:
        raise ValueError("Scene duration must be greater than zero.")
    for key in ("character_ids", "shots", "dialogue"):
        if not isinstance(scene[key], list):
            raise ValueError(f"Scene {key} must be a list.")


def add_scene(project: dict[str, Any], scene: dict[str, Any]) -> None:
    validate_scene(scene)
    if any(existing.get("scene_id") == scene["scene_id"] for existing in project["scenes"]):
        raise ValueError(f"Scene ID already exists: {scene['scene_id']}")
    project["scenes"].append(scene)
