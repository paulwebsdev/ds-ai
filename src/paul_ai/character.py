"""Reusable character identity data contract."""
from __future__ import annotations
import uuid
from typing import Any

def new_character(name: str, style: str = "stylized_low_poly", body_color: str = "#8b6b52") -> dict[str, Any]:
    return {
        "character_id": str(uuid.uuid4()),
        "name": name.strip() or "Unnamed Character",
        "style": style,
        "appearance": {"body_color": body_color, "height": 1.0, "preset": "starter"},
        "rig_id": None,
        "voice_profile_id": None,
        "metadata": {},
    }

def validate_character(character: dict[str, Any]) -> None:
    required = ("character_id", "name", "style", "appearance", "rig_id", "voice_profile_id", "metadata")
    missing = [key for key in required if key not in character]
    if missing:
        raise ValueError("Character is missing required fields: " + ", ".join(missing))
    if not isinstance(character["name"], str) or not character["name"].strip():
        raise ValueError("Character name must be a non-empty string.")
    if not isinstance(character["appearance"], dict) or not isinstance(character["metadata"], dict):
        raise ValueError("Character appearance and metadata must be objects.")
    color = character["appearance"].get("body_color", "#8b6b52")
    if not isinstance(color, str) or len(color) != 7 or not color.startswith("#"):
        raise ValueError("Character body_color must be a #RRGGBB color.")
