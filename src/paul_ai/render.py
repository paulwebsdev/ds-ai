"""Offline scene-frame rendering contracts and export planning."""
from __future__ import annotations
from typing import Any
import math

RENDER_FORMAT="paulframe-sequence"
RENDER_VERSION=1
QUALITY={"draft","standard","high"}

def frame_times(duration_seconds: float, fps: int, maximum_frames: int=240) -> list[float]:
    if not isinstance(duration_seconds,(int,float)) or not math.isfinite(duration_seconds) or duration_seconds<=0:
        raise ValueError("Duration must be a positive finite number.")
    if not isinstance(fps,int) or fps<1 or fps>60:
        raise ValueError("FPS must be an integer from 1 to 60.")
    if not isinstance(maximum_frames,int) or maximum_frames<1:
        raise ValueError("Maximum frames must be a positive integer.")
    count=min(int(math.ceil(duration_seconds*fps)),maximum_frames)
    return [round(i/fps,6) for i in range(count)]

def new_render_job(project_id: str, manifest_id: str, width: int=960, height: int=540,
                   fps: int=12, quality: str="draft", duration_seconds: float=5.0) -> dict[str,Any]:
    if not project_id.strip() or not manifest_id.strip():
        raise ValueError("Project and scene manifest IDs are required.")
    job={"format":RENDER_FORMAT,"format_version":RENDER_VERSION,"project_id":project_id,
         "manifest_id":manifest_id,"width":width,"height":height,"fps":fps,
         "quality":quality,"duration_seconds":duration_seconds}
    validate_render_job(job)
    return job

def validate_render_job(job: dict[str,Any]) -> None:
    if not isinstance(job,dict) or job.get("format")!=RENDER_FORMAT or job.get("format_version")!=RENDER_VERSION:
        raise ValueError("Unsupported render job format.")
    for key in ("project_id","manifest_id","width","height","fps","quality","duration_seconds"):
        if key not in job: raise ValueError(f"Render job is missing {key}.")
    if not isinstance(job["project_id"],str) or not job["project_id"] or not isinstance(job["manifest_id"],str) or not job["manifest_id"]:
        raise ValueError("Render job requires project and manifest IDs.")
    if not isinstance(job["width"],int) or not isinstance(job["height"],int) or not (160<=job["width"]<=1920 and 90<=job["height"]<=1080):
        raise ValueError("Render dimensions must be within 160x90 and 1920x1080.")
    if not isinstance(job["fps"],int) or not 1<=job["fps"]<=60:
        raise ValueError("FPS must be from 1 to 60.")
    if job["quality"] not in QUALITY: raise ValueError("Unsupported render quality.")
    if not isinstance(job["duration_seconds"],(int,float)) or not math.isfinite(job["duration_seconds"]) or not 0<job["duration_seconds"]<=120:
        raise ValueError("Render duration must be greater than zero and at most 120 seconds.")
