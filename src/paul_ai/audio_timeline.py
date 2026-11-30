"""Offline audio edit timeline contracts for dialogue, music and effects."""
from __future__ import annotations
import math, uuid
from typing import Any
AUDIO_ROLES={"dialogue","music","ambience","effect"}

def new_audio_timeline(project_id: str, name: str="Audio Mix") -> dict[str,Any]:
    if not isinstance(project_id,str) or not project_id.strip(): raise ValueError("Project ID is required.")
    return {"format":"paul-audio-timeline","format_version":1,"timeline_id":str(uuid.uuid4()),
            "project_id":project_id,"name":name.strip() or "Audio Mix","tracks":[],"duration_seconds":0.0}

def add_audio_clip(timeline: dict[str,Any], source_name: str, role: str="dialogue", start_seconds: float=0.0,
                   duration_seconds: float|None=None, gain: float=1.0, character_id: str|None=None,
                   dialogue_id: str|None=None) -> dict[str,Any]:
    if not isinstance(source_name,str) or not source_name.strip(): raise ValueError("Audio clip requires a source filename.")
    if role not in AUDIO_ROLES: raise ValueError("Unsupported audio role.")
    if not isinstance(start_seconds,(int,float)) or not math.isfinite(start_seconds) or start_seconds<0: raise ValueError("Clip start must be non-negative.")
    if duration_seconds is not None and (not isinstance(duration_seconds,(int,float)) or not math.isfinite(duration_seconds) or duration_seconds<=0): raise ValueError("Clip duration must be positive.")
    if not isinstance(gain,(int,float)) or not math.isfinite(gain) or not 0<=gain<=2: raise ValueError("Clip gain must be between 0 and 2.")
    clip={"clip_id":str(uuid.uuid4()),"source_name":source_name.strip(),"role":role,
          "start_seconds":float(start_seconds),"duration_seconds":float(duration_seconds) if duration_seconds else None,
          "gain":float(gain),"character_id":character_id,"dialogue_id":dialogue_id,"fade_in_seconds":0.0,"fade_out_seconds":0.0}
    timeline.setdefault("tracks",[]).append(clip)
    return clip

def validate_audio_timeline(timeline: dict[str,Any], project_id: str|None=None) -> None:
    if not isinstance(timeline,dict) or timeline.get("format")!="paul-audio-timeline" or timeline.get("format_version")!=1: raise ValueError("Unsupported audio timeline format.")
    if project_id is not None and timeline.get("project_id")!=project_id: raise ValueError("Audio timeline belongs to a different project.")
    ids=set()
    for c in timeline.get("tracks",[]):
        cid=c.get("clip_id")
        if not isinstance(cid,str) or not cid or cid in ids: raise ValueError("Audio clips require unique IDs.")
        ids.add(cid)
        if c.get("role") not in AUDIO_ROLES: raise ValueError("Unsupported audio role.")
        for key in ("start_seconds","gain","fade_in_seconds","fade_out_seconds"):
            v=c.get(key)
            if not isinstance(v,(int,float)) or not math.isfinite(v) or v<0: raise ValueError(f"Invalid audio clip {key}.")
        if c["gain"]>2: raise ValueError("Clip gain cannot exceed 2.")
        d=c.get("duration_seconds")
        if d is not None and (not isinstance(d,(int,float)) or not math.isfinite(d) or d<=0): raise ValueError("Clip duration must be positive.")
        if d is not None and c["fade_in_seconds"]+c["fade_out_seconds"]>d: raise ValueError("Audio fades cannot exceed clip duration.")
