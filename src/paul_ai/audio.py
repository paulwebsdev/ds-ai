"""Dialogue, voice-profile and offline audio-render job contracts."""
from __future__ import annotations
import uuid
import math
from typing import Any

EMOTIONS={"neutral","happy","sad","angry","afraid","excited","whispering","determined","curious","tired"}
ENGINES={"windows_sapi","browser","imported"}

def new_dialogue_line(character_id: str, text: str, emotion: str="neutral") -> dict[str, Any]:
    if not character_id.strip() or not text.strip(): raise ValueError("Dialogue requires a character ID and non-empty text.")
    if emotion not in EMOTIONS: raise ValueError("Unsupported dialogue emotion.")
    return {"dialogue_id":str(uuid.uuid4()),"character_id":character_id,"text":text.strip(),"emotion":emotion,"voice_profile_id":None,"audio_asset":None,"start_seconds":0.0,"duration_seconds":None,"visemes":[]}

def new_voice_profile(character_id: str, name: str, engine: str="windows_sapi", voice_name: str="", rate: int=0, volume: int=100, language: str="en-US") -> dict[str, Any]:
    if not character_id.strip() or not name.strip(): raise ValueError("Voice profile requires a character ID and name.")
    if engine not in ENGINES: raise ValueError("Unsupported voice engine.")
    if not -10 <= int(rate) <= 10 or not 0 <= int(volume) <= 100: raise ValueError("Voice rate or volume is outside its supported range.")
    return {"voice_profile_id":str(uuid.uuid4()),"character_id":character_id,"name":name.strip(),"engine":engine,"voice_name":voice_name.strip(),"rate":int(rate),"volume":int(volume),"language":language}

def new_audio_cue(dialogue_id: str, character_id: str, text: str, output_filename: str, emotion: str="neutral", voice_profile_id: str|None=None, rate: int=0, volume: int=100) -> dict[str, Any]:
    if not dialogue_id or not character_id or not text.strip() or not output_filename.strip(): raise ValueError("Audio cue requires dialogue, character, text and output filename.")
    if emotion not in EMOTIONS or not -10 <= int(rate) <= 10 or not 0 <= int(volume) <= 100: raise ValueError("Invalid emotion, rate or volume.")
    return {"cue_id":str(uuid.uuid4()),"dialogue_id":dialogue_id,"character_id":character_id,"voice_profile_id":voice_profile_id,"text":text.strip(),"emotion":emotion,"rate":int(rate),"volume":int(volume),"output_filename":output_filename.strip(),"audio_asset":None,"start_seconds":0.0,"duration_seconds":None}

def add_viseme(line: dict[str, Any], start_seconds: float, shape: str, duration_seconds: float=0.1) -> None:
    if start_seconds<0 or duration_seconds<=0: raise ValueError("Viseme timing must be non-negative with positive duration.")
    if not shape.strip(): raise ValueError("Viseme shape cannot be empty.")
    line.setdefault("visemes",[]).append({"start_seconds":float(start_seconds),"duration_seconds":float(duration_seconds),"shape":shape.strip()})
    line["visemes"].sort(key=lambda item:item["start_seconds"])

def validate_dialogue_line(line: dict[str, Any]) -> None:
    for key in ("dialogue_id","character_id","text","emotion","voice_profile_id","audio_asset","start_seconds","duration_seconds","visemes"):
        if key not in line: raise ValueError(f"Dialogue line is missing {key}.")
    if not isinstance(line["text"],str) or not line["text"].strip() or not isinstance(line["visemes"],list): raise ValueError("Dialogue text must be non-empty and visemes must be a list.")
    if line["emotion"] not in EMOTIONS or float(line["start_seconds"])<0: raise ValueError("Invalid dialogue emotion or start time.")


def validate_audio_cue(cue: dict[str, Any]) -> None:
    """Validate a rendered dialogue cue before it enters a project bundle."""
    required = ("cue_id", "dialogue_id", "character_id", "text", "emotion",
                "rate", "volume", "output_filename", "start_seconds", "duration_seconds")
    missing = [key for key in required if key not in cue]
    if missing:
        raise ValueError("Audio cue is missing required fields: " + ", ".join(missing))
    for key in ("cue_id", "dialogue_id", "character_id", "text", "output_filename"):
        value = cue[key]
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Audio cue {key} must be a non-empty string.")
    filename = cue["output_filename"].replace("\\\\", "/")
    if filename.startswith("/") or "/" in filename or filename in (".", "..") or ".." in filename:
        raise ValueError("Audio cue output filename must be a safe filename, not a path.")
    if cue["emotion"] not in EMOTIONS:
        raise ValueError("Audio cue has an unsupported emotion.")
    if not isinstance(cue["rate"], int) or isinstance(cue["rate"], bool) or not -10 <= cue["rate"] <= 10:
        raise ValueError("Audio cue rate must be an integer from -10 to 10.")
    if not isinstance(cue["volume"], int) or isinstance(cue["volume"], bool) or not 0 <= cue["volume"] <= 100:
        raise ValueError("Audio cue volume must be an integer from 0 to 100.")
    start = cue["start_seconds"]
    if not isinstance(start, (int, float)) or isinstance(start, bool) or not math.isfinite(start) or start < 0:
        raise ValueError("Audio cue start_seconds must be finite and non-negative.")
    duration = cue["duration_seconds"]
    if duration is not None and (not isinstance(duration, (int, float)) or isinstance(duration, bool) or not math.isfinite(duration) or duration <= 0):
        raise ValueError("Audio cue duration_seconds must be positive when provided.")
    profile_id = cue.get("voice_profile_id")
    if profile_id is not None and (not isinstance(profile_id, str) or not profile_id.strip()):
        raise ValueError("Audio cue voice_profile_id must be a non-empty string or null.")
