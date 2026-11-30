"""Character animation sampling and frame schedule contracts."""
from __future__ import annotations
import math
from typing import Any
from .animation import sample_track, validate_track

def sample_joint_pose(character_id: str, tracks: list[dict[str, Any]], time_seconds: float) -> dict[str, list[float]]:
    if not isinstance(character_id,str) or not character_id.strip(): raise ValueError("A character ID is required.")
    if not isinstance(time_seconds,(int,float)) or not math.isfinite(time_seconds) or time_seconds<0: raise ValueError("Sample time must be finite and non-negative.")
    pose={}
    for track in tracks:
        validate_track(track)
        if track.get("target_id")!=character_id or track.get("channel")!="joint_rotation": continue
        bone=track.get("bone_id")
        if not isinstance(bone,str) or not bone.strip(): raise ValueError("Joint rotation tracks require a bone_id.")
        value=sample_track(track,float(time_seconds))
        if value is None: continue
        if isinstance(value,(int,float)): value=[0,0,float(value)]
        if not isinstance(value,list) or len(value)!=3 or any(not isinstance(v,(int,float)) or not math.isfinite(v) for v in value): raise ValueError("Joint rotations must be a three-number vector.")
        pose[bone]=[float(v) for v in value]
    return pose

def build_frame_schedule(duration_seconds: float, fps: int, max_frames: int=1800) -> list[float]:
    if not isinstance(duration_seconds,(int,float)) or not math.isfinite(duration_seconds) or duration_seconds<=0: raise ValueError("Duration must be finite and positive.")
    if not isinstance(fps,int) or not 1<=fps<=30: raise ValueError("FPS must be an integer from 1 to 30.")
    if not isinstance(max_frames,int) or max_frames<1: raise ValueError("max_frames must be positive.")
    count=math.ceil(duration_seconds*fps)
    if count>max_frames: raise ValueError(f"Frame schedule exceeds the {max_frames}-frame safety limit.")
    return [round(i/fps,6) for i in range(count)]
