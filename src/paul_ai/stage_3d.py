"""Validation and resource limits for the lightweight 3D scene stage."""
from __future__ import annotations
from typing import Any
from .scene_production import validate_scene_production

def validate_stage_job(project: dict[str,Any], manifest: dict[str,Any],
                       width: int=640, fps: int=6, max_frames: int=60) -> dict[str,Any]:
    validate_scene_production(manifest,project)
    if width not in (480,640,800,960):
        raise ValueError("Stage width must be 480, 640, 800 or 960.")
    if not isinstance(fps,int) or not 1<=fps<=12:
        raise ValueError("Stage FPS must be an integer from 1 to 12.")
    if not isinstance(max_frames,int) or not 1<=max_frames<=120:
        raise ValueError("Stage frame limit must be from 1 to 120.")
    duration=sum(float(s["duration_seconds"]) for s in manifest["shots"])
    frames=int(duration*fps+0.999999)
    if frames>max_frames:
        raise ValueError("Stage render exceeds the configured frame limit.")
    return {"project_id":project["project_id"],"scene_id":manifest["scene_id"],
            "actor_count":len(manifest["character_ids"]),"width":width,"fps":fps,
            "frame_count":frames,"duration_seconds":duration}
