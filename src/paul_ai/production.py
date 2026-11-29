"""Shot and sequence planning contracts for the future renderer."""
from __future__ import annotations
import uuid
from typing import Any

SHOT_TYPES={"wide","medium","close_up","extreme_close_up","over_shoulder","point_of_view","establishing"}
def new_shot(name: str, shot_type: str="medium", duration_seconds: float=3.0) -> dict[str, Any]:
    if shot_type not in SHOT_TYPES: raise ValueError(f"Unsupported shot type: {shot_type}")
    if duration_seconds<=0: raise ValueError("Shot duration must be positive.")
    return {"shot_id":str(uuid.uuid4()),"name":name.strip() or "Untitled Shot",
            "shot_type":shot_type,"duration_seconds":float(duration_seconds),
            "camera":{"position":[0,2,6],"target":[0,1,0],"focal_length_mm":50},
            "character_blocking":[],"notes":""}
def validate_shot(shot: dict[str, Any]) -> None:
    for key in ("shot_id","name","shot_type","duration_seconds","camera","character_blocking","notes"):
        if key not in shot: raise ValueError(f"Shot is missing {key}.")
    if shot["shot_type"] not in SHOT_TYPES: raise ValueError("Unsupported shot type.")
    if shot["duration_seconds"]<=0: raise ValueError("Shot duration must be positive.")
    if not isinstance(shot["camera"],dict) or not isinstance(shot["character_blocking"],list):
        raise ValueError("Shot camera must be an object and blocking must be a list.")
