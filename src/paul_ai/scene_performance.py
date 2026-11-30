"""Validation for a rendered scene performance and its animation tracks."""
from __future__ import annotations
from typing import Any
from .scene_production import validate_scene_production
from .scene_runtime import validate_scene_layout
from .animation import validate_track

def validate_scene_performance(project: dict[str,Any], manifest: dict[str,Any],
                               blocking: dict[str,Any]|None, tracks: list[dict[str,Any]]) -> None:
    validate_scene_production(manifest,project)
    if blocking is not None:
        validate_scene_layout(blocking,project)
        if blocking.get("scene_id") != manifest.get("scene_id"):
            raise ValueError("Blocking and production manifest must target the same scene.")
    cast=set(manifest.get("character_ids",[]))
    if not isinstance(tracks,list):
        raise ValueError("Animation tracks must be a list.")
    for track in tracks:
        validate_track(track)
        if track.get("channel") == "joint_rotation" and track.get("target_id") not in cast:
            raise ValueError("Joint animation track targets a character outside the scene cast.")
