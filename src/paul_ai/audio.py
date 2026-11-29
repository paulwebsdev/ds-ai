"""Offline-ready dialogue and audio cue metadata contracts; no TTS dependency."""
from __future__ import annotations
import uuid
from typing import Any

def new_dialogue_line(character_id: str, text: str, emotion: str="neutral") -> dict[str, Any]:
    if not character_id.strip() or not text.strip():
        raise ValueError("Dialogue requires a character ID and non-empty text.")
    return {"dialogue_id":str(uuid.uuid4()),"character_id":character_id,
            "text":text.strip(),"emotion":emotion,"voice_profile_id":None,
            "audio_asset":None,"start_seconds":0.0,"duration_seconds":None,
            "visemes":[]}
def add_viseme(line: dict[str, Any], start_seconds: float, shape: str, duration_seconds: float=0.1) -> None:
    if start_seconds<0 or duration_seconds<=0: raise ValueError("Viseme timing must be non-negative with positive duration.")
    if not shape.strip(): raise ValueError("Viseme shape cannot be empty.")
    line.setdefault("visemes",[]).append({"start_seconds":float(start_seconds),
        "duration_seconds":float(duration_seconds),"shape":shape.strip()})
    line["visemes"].sort(key=lambda item:item["start_seconds"])
def validate_dialogue_line(line: dict[str, Any]) -> None:
    for key in ("dialogue_id","character_id","text","emotion","voice_profile_id","audio_asset","start_seconds","duration_seconds","visemes"):
        if key not in line: raise ValueError(f"Dialogue line is missing {key}.")
    if not line["text"].strip() or not isinstance(line["visemes"],list):
        raise ValueError("Dialogue text must be non-empty and visemes must be a list.")
