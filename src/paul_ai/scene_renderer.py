"""Validated render plans for a project scene and its blocking layout."""
from __future__ import annotations
import math
from typing import Any
from .scene_production import validate_scene_production
from .scene_runtime import validate_scene_layout

def new_scene_render_job(project: dict[str,Any], manifest: dict[str,Any], blocking: dict[str,Any]|None=None,
                         width: int=640, height: int=360, fps: int=12, quality: str="draft") -> dict[str,Any]:
    validate_scene_production(manifest,project)
    if blocking is not None: validate_scene_layout(blocking,project)
    job={"format":"paul-scene-render","format_version":1,"project_id":project["project_id"],
         "scene_id":manifest["scene_id"],"manifest_id":manifest["manifest_id"],
         "blocking_id":blocking.get("layout_id") if blocking else None,
         "width":width,"height":height,"fps":fps,"quality":quality,
         "duration_seconds":sum(float(s["duration_seconds"]) for s in manifest["shots"])}
    validate_scene_render_job(job,project,manifest,blocking)
    return job

def validate_scene_render_job(job: dict[str,Any], project: dict[str,Any], manifest: dict[str,Any],
                              blocking: dict[str,Any]|None=None) -> None:
    if not isinstance(job,dict) or job.get("format")!="paul-scene-render" or job.get("format_version")!=1:
        raise ValueError("Unsupported scene render job format.")
    if job.get("project_id")!=project.get("project_id") or job.get("scene_id")!=manifest.get("scene_id") or job.get("manifest_id")!=manifest.get("manifest_id"):
        raise ValueError("Render job references do not match the loaded project and manifest.")
    if blocking is not None and job.get("blocking_id")!=blocking.get("layout_id"):
        raise ValueError("Render job blocking reference does not match.")
    if not isinstance(job.get("width"),int) or not isinstance(job.get("height"),int) or not (160<=job["width"]<=1920 and 90<=job["height"]<=1080):
        raise ValueError("Render dimensions must be within 160x90 and 1920x1080.")
    if not isinstance(job.get("fps"),int) or not 1<=job["fps"]<=30: raise ValueError("Render FPS must be from 1 to 30.")
    if job.get("quality") not in {"draft","standard","high"}: raise ValueError("Unsupported render quality.")
    d=job.get("duration_seconds")
    if not isinstance(d,(int,float)) or not math.isfinite(d) or not 0<d<=600: raise ValueError("Render duration must be greater than zero and at most 600 seconds.")
    validate_scene_production(manifest,project)
    if blocking is not None: validate_scene_layout(blocking,project)
