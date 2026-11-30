"""Deterministic text-timed viseme generation for dialogue lip-sync.

This is a lightweight approximation, not phoneme recognition or forced alignment.
Audio duration is supplied by the user after importing a rendered WAV clip.
"""
from __future__ import annotations
from typing import Any
from .animation import new_track, add_keyframe, validate_track

# Broad mouth-shape groups. Shapes are renderer-independent labels.
VISeme_MAP = {
    "A":"A","E":"E","I":"E","O":"O","U":"U",
    "M":"closed","B":"closed","P":"closed",
    "F":"teeth","V":"teeth",
    "W":"round","Q":"round",
    "L":"tongue","T":"tongue","D":"tongue","N":"tongue","S":"teeth","Z":"teeth",
    "C":"teeth","G":"open","K":"open","X":"teeth","J":"open","H":"open",
    "R":"round","Y":"E",
}
NEUTRAL="rest"

def text_to_visemes(text: str, duration_seconds: float, start_seconds: float=0.0) -> list[dict[str, Any]]:
    """Approximate mouth shapes by grapheme, distributed across a known audio duration."""
    if not isinstance(text,str) or not text.strip():
        raise ValueError("Lip-sync requires non-empty dialogue text.")
    if duration_seconds <= 0 or start_seconds < 0:
        raise ValueError("Audio duration must be positive and start time non-negative.")
    chars=[c.upper() for c in text if c.isalpha()]
    if not chars:
        raise ValueError("Dialogue must contain letters to create visemes.")
    # Give vowel sounds slightly more screen time than short consonant closures.
    weights=[1.35 if c in "AEIOU" else 0.72 if c in "MBP" else 1.0 for c in chars]
    total=sum(weights)
    cursor=float(start_seconds)
    result=[]
    for char,weight in zip(chars,weights):
        span=float(duration_seconds)*weight/total
        shape=VISeme_MAP.get(char,"open")
        # Merge adjacent identical shapes to avoid unnecessary keyframes.
        if result and result[-1]["shape"]==shape:
            result[-1]["duration_seconds"]+=span
        else:
            result.append({"start_seconds":round(cursor,4),"duration_seconds":round(span,4),"shape":shape})
        cursor+=span
    # Correct accumulated rounding so the last event ends exactly at clip end.
    end=start_seconds+duration_seconds
    if result:
        result[-1]["duration_seconds"]=round(end-result[-1]["start_seconds"],4)
    return result

def visemes_to_track(character_id: str, visemes: list[dict[str,Any]], start_seconds: float=0.0) -> dict[str,Any]:
    """Convert timed mouth shapes to a step-interpolated viseme animation track."""
    if not character_id.strip():
        raise ValueError("Lip-sync track requires a character ID.")
    if not isinstance(visemes,list) or not visemes:
        raise ValueError("At least one viseme is required.")
    track=new_track(character_id,"viseme")
    for item in visemes:
        start=float(item["start_seconds"])
        duration=float(item["duration_seconds"])
        if start<0 or duration<=0 or not str(item.get("shape","")).strip():
            raise ValueError("Invalid viseme event.")
        add_keyframe(track,start,str(item["shape"]),"step")
        end=round(start+duration,4)
        # Do not create duplicate keyframe timestamps where adjacent shapes touch;
        # the next event's shape takes over at that boundary.
        if item is visemes[-1]:
            add_keyframe(track,end,NEUTRAL,"step")
    validate_track(track)
    return track

def build_lipsync_bundle(dialogue_id: str, character_id: str, text: str, duration_seconds: float, start_seconds: float=0.0) -> dict[str,Any]:
    if not dialogue_id.strip():
        raise ValueError("Dialogue ID is required.")
    visemes=text_to_visemes(text,duration_seconds,start_seconds)
    track=visemes_to_track(character_id,visemes)
    return {"format":"paullipsync","format_version":1,"dialogue_id":dialogue_id,
            "character_id":character_id,"text":text,"audio_duration_seconds":float(duration_seconds),
            "start_seconds":float(start_seconds),"visemes":visemes,"animation_tracks":[track]}
