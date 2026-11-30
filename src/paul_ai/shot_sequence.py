"""Validation for ordered scene shot sequences."""
from __future__ import annotations
import math
from typing import Any
from .scene_production import validate_scene_production

def validate_shot_sequence(manifest: dict[str,Any], project: dict[str,Any]) -> None:
    validate_scene_production(manifest,project)
    shots=manifest.get("shots",[])
    if not shots:
        raise ValueError("A shot sequence needs at least one shot.")
    ids=set()
    total=0.0
    for shot in shots:
        sid=shot.get("shot_id")
        if not isinstance(sid,str) or not sid or sid in ids:
            raise ValueError("Every shot needs a unique shot ID.")
        ids.add(sid)
        duration=shot.get("duration_seconds")
        if not isinstance(duration,(int,float)) or not math.isfinite(duration) or not .1<=duration<=300:
            raise ValueError("Shot duration must be between 0.1 and 300 seconds.")
        total+=duration
    if total>3600:
        raise ValueError("A scene shot sequence cannot exceed one hour.")
