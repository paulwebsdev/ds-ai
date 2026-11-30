"""Reusable environment, location preset and prop data contracts."""
from __future__ import annotations
import uuid
from typing import Any

BIOMES = {"village", "forest", "desert", "city", "mountains", "coast", "fantasy_realm"}
PALETTES = {"warm", "cool", "earth", "night", "mystical"}
TIMES = {"day", "dawn", "sunset", "night"}
LIGHTING_PRESETS = {"soft_daylight", "golden_hour", "moonlight", "torchlight", "mystical_glow"}
PROP_KINDS = {"primitive", "prop", "vegetation", "building", "furniture", "decoration", "rock", "water", "terrain"}

BIOME_PRESETS = {
    "village": {"palette": "warm", "time_of_day": "day", "lighting": "soft_daylight"},
    "forest": {"palette": "earth", "time_of_day": "dawn", "lighting": "soft_daylight"},
    "desert": {"palette": "warm", "time_of_day": "sunset", "lighting": "golden_hour"},
    "city": {"palette": "cool", "time_of_day": "day", "lighting": "soft_daylight"},
    "mountains": {"palette": "cool", "time_of_day": "dawn", "lighting": "soft_daylight"},
    "coast": {"palette": "warm", "time_of_day": "day", "lighting": "golden_hour"},
    "fantasy_realm": {"palette": "mystical", "time_of_day": "night", "lighting": "mystical_glow"},
}


def new_environment(name: str, biome: str = "village", palette: str | None = None) -> dict[str, Any]:
    if biome not in BIOMES:
        raise ValueError(f"Unsupported biome: {biome}")
    preset = BIOME_PRESETS[biome]
    return {
        "format_version": 1,
        "environment_id": str(uuid.uuid4()),
        "name": name.strip() or "Untitled Environment",
        "biome": biome,
        "palette": palette or preset["palette"],
        "time_of_day": preset["time_of_day"],
        "props": [],
        "lighting": {"preset": preset["lighting"]},
    }


def set_biome_preset(environment: dict[str, Any], biome: str) -> None:
    if biome not in BIOME_PRESETS:
        raise ValueError(f"Unsupported biome: {biome}")
    preset = BIOME_PRESETS[biome]
    environment["biome"] = biome
    environment["palette"] = preset["palette"]
    environment["time_of_day"] = preset["time_of_day"]
    environment.setdefault("lighting", {})["preset"] = preset["lighting"]


def add_prop(environment: dict[str, Any], name: str, kind: str = "primitive",
             position: tuple[float, float, float] = (0, 0, 0),
             geometry: str = "cube", color: str = "#c28c59",
             scale: float = 1.0, rotation_y: float = 0.0) -> dict[str, Any]:
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Prop name cannot be empty.")
    if kind not in PROP_KINDS:
        raise ValueError(f"Unsupported prop kind: {kind}")
    if geometry not in {"cube", "sphere"}:
        raise ValueError("Prop geometry must be cube or sphere.")
    if len(position) != 3 or not all(isinstance(v, (int, float)) for v in position):
        raise ValueError("Prop position must contain three numeric coordinates.")
    if not isinstance(color, str) or len(color) != 7 or not color.startswith("#"):
        raise ValueError("Prop color must be a six-digit hex color.")
    if not isinstance(scale, (int, float)) or scale <= 0:
        raise ValueError("Prop scale must be positive.")
    prop = {
        "prop_id": str(uuid.uuid4()), "name": name.strip(), "kind": kind,
        "position": [float(v) for v in position], "geometry": geometry,
        "color": color, "scale": float(scale), "rotation_y": float(rotation_y),
    }
    environment.setdefault("props", []).append(prop)
    return prop


def validate_environment(environment: dict[str, Any]) -> None:
    for key in ("environment_id", "name", "biome", "palette", "props", "lighting"):
        if key not in environment:
            raise ValueError(f"Environment is missing {key}.")
    if not isinstance(environment["props"], list) or not isinstance(environment["lighting"], dict):
        raise ValueError("Environment props must be a list and lighting must be an object.")
    if not isinstance(environment["environment_id"], str) or not environment["environment_id"]:
        raise ValueError("Environment ID must be a non-empty string.")
    if not isinstance(environment["name"], str) or not environment["name"].strip():
        raise ValueError("Environment name must be a non-empty string.")
    if environment["biome"] not in BIOMES or environment["palette"] not in PALETTES:
        raise ValueError("Environment biome or palette is unsupported.")
    if environment.get("time_of_day", "day") not in TIMES:
        raise ValueError("Environment time of day is unsupported.")
    if environment["lighting"].get("preset", "soft_daylight") not in LIGHTING_PRESETS:
        raise ValueError("Environment lighting preset is unsupported.")
    seen: set[str] = set()
    for prop in environment["props"]:
        if not isinstance(prop, dict):
            raise ValueError("Every environment prop must be an object.")
        prop_id = prop.get("prop_id")
        if not isinstance(prop_id, str) or not prop_id:
            raise ValueError("Every environment prop requires a prop_id.")
        if prop_id in seen:
            raise ValueError(f"Duplicate environment prop ID: {prop_id}")
        seen.add(prop_id)
        if not isinstance(prop.get("name"), str) or not prop["name"].strip():
            raise ValueError("Every environment prop requires a name.")
        position = prop.get("position")
        if not isinstance(position, list) or len(position) != 3 or not all(isinstance(v, (int, float)) for v in position):
            raise ValueError("Environment prop position must contain three numeric coordinates.")
