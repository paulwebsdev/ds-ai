"""Reusable, deterministic motion clip generation."""
from __future__ import annotations
import math
from typing import Any
from .animation import make_action_tracks, validate_track

ACTIONS={"idle","walk","run","wave","turn"}

def build_motion_clip(character_id: str, action: str, duration_seconds: float=2.0,
                      intensity: float=1.0) -> dict[str,Any]:
    if not isinstance(character_id,str) or not character_id.strip():
        raise ValueError("A character ID is required.")
    if action not in ACTIONS:
        raise ValueError("Unsupported motion action.")
    if not isinstance(duration_seconds,(int,float)) or not math.isfinite(duration_seconds) or not .2<=duration_seconds<=30:
        raise ValueError("Motion duration must be from 0.2 to 30 seconds.")
    if not isinstance(intensity,(int,float)) or not math.isfinite(intensity) or not .1<=intensity<=2:
        raise ValueError("Motion intensity must be from 0.1 to 2.")
    base=make_action_tracks(character_id,action)
    result=[]
    for index,track in enumerate(base):
        frames=[]
        last=max((f["time"] for f in track["keyframes"]),default=1)
        for frame in track["keyframes"]:
            value=frame["value"]
            if isinstance(value,(int,float)): value=value*intensity
            elif isinstance(value,list): value=[v*intensity for v in value]
            frames.append({"time":round(frame["time"]*duration_seconds/last,6),
                           "value":value,"interpolation":frame.get("interpolation","linear")})
        clip_track={"target_id":character_id,"channel":track["channel"],"bone_id":track.get("bone_id"),
                    "keyframes":frames}
        validate_track(clip_track);result.append(clip_track)
    return {"format":"paul-motion-clip","version":1,"character_id":character_id,
            "action":action,"duration_seconds":float(duration_seconds),"intensity":float(intensity),
            "tracks":result}
