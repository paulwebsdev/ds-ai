"""Reusable environment and prop data contracts."""
from __future__ import annotations
import uuid
from typing import Any

def new_environment(name: str, biome: str = "village", palette: str = "warm") -> dict[str, Any]:
    return {"environment_id": str(uuid.uuid4()), "name": name.strip() or "Untitled Environment",
            "biome": biome, "palette": palette, "time_of_day": "day",
            "props": [], "lighting": {"preset": "soft_daylight"}}

def add_prop(environment: dict[str, Any], name: str, kind: str = "primitive",
             position: tuple[float, float, float] = (0, 0, 0)) -> dict[str, Any]:
    if not name.strip():
        raise ValueError("Prop name cannot be empty.")
    prop = {"prop_id": str(uuid.uuid4()), "name": name.strip(), "kind": kind,
            "position": list(position)}
    environment.setdefault("props", []).append(prop)
    return prop

def validate_environment(environment: dict[str, Any]) -> None:
    for key in ("environment_id", "name", "biome", "palette", "props", "lighting"):
        if key not in environment:
            raise ValueError(f"Environment is missing {key}.")
    if not isinstance(environment["props"], list) or not isinstance(environment["lighting"], dict):
        raise ValueError("Environment props must be a list and lighting must be an object.")
