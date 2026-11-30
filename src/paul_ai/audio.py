"""Dialogue, voice-profile and offline audio-render job contracts."""
from __future__ import annotations
import uuid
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
