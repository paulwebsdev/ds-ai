"""Reusable character identity and placement contracts."""
from __future__ import annotations
import copy, uuid
from typing import Any

APPEARANCE_PRESETS = {
 "african_adventure_hero":{"skin_color":"#8b5e45","hair_color":"#211b19","body_color":"#277b69","hair_style":"natural","body_build":"average","height":1.0},
 "royal_guard":{"skin_color":"#70452f","hair_color":"#171514","body_color":"#b68a32","hair_style":"short","body_build":"broad","height":1.04},
 "mystic_mentor":{"skin_color":"#9a684c","hair_color":"#30251e","body_color":"#594b82","hair_style":"braids","body_build":"slim","height":.98},
 "comic_friend":{"skin_color":"#a66e4e","hair_color":"#241c18","body_color":"#d16c37","hair_style":"short","body_build":"average","height":.96},
 "shadow_villain":{"skin_color":"#68412f","hair_color":"#100e12","body_color":"#34364d","hair_style":"natural","body_build":"broad","height":1.08}}
def _valid_color(v: Any, field: str) -> None:
 if not isinstance(v,str) or len(v)!=7 or v[0]!="#" or any(c not in "0123456789abcdefABCDEF" for c in v[1:]): raise ValueError(f"Character {field} must be a #RRGGBB color.")
def new_character(name: str, style: str="stylized_low_poly", body_color: str="#8b6b52", preset: str="african_adventure_hero") -> dict[str,Any]:
 if preset not in APPEARANCE_PRESETS: raise ValueError(f"Unknown character preset: {preset}")
 appearance=copy.deepcopy(APPEARANCE_PRESETS[preset])
 if body_color!="#8b6b52": appearance["body_color"]=body_color
 result={"character_id":str(uuid.uuid4()),"name":name.strip() or "Unnamed Character","style":style,"appearance":appearance,"role":"Hero","description":"","rig_id":None,"voice_profile_id":None,"metadata":{"preset":preset,"schema_version":2}}
 validate_character(result); return result
def clone_character(character: dict[str,Any], name: str|None=None) -> dict[str,Any]:
 validate_character(character); result=copy.deepcopy(character); result["character_id"]=str(uuid.uuid4()); result["name"]=(name or character["name"]+" Copy").strip(); result["rig_id"]=None; result["voice_profile_id"]=None; result["metadata"]={**result["metadata"],"cloned_from":character["character_id"]}; validate_character(result); return result
def validate_character(character: dict[str,Any]) -> None:
 required=("character_id","name","style","appearance","rig_id","voice_profile_id","metadata")
 missing=[k for k in required if k not in character]
 if missing: raise ValueError("Character is missing required fields: "+", ".join(missing))
 if not isinstance(character["character_id"],str) or not character["character_id"].strip(): raise ValueError("Character ID must be a non-empty string.")
 if not isinstance(character["name"],str) or not character["name"].strip(): raise ValueError("Character name must be a non-empty string.")
 if not isinstance(character["appearance"],dict) or not isinstance(character["metadata"],dict): raise ValueError("Character appearance and metadata must be objects.")
 a=character["appearance"]
 for f in ("body_color","skin_color","hair_color"):
  if f in a: _valid_color(a[f],f)
 if "height" in a and (not isinstance(a["height"],(int,float)) or not .5<=a["height"]<=2): raise ValueError("Character height must be between 0.5 and 2.0.")
 if a.get("hair_style") not in (None,"short","natural","braids","bald"): raise ValueError("Unsupported character hair_style.")
 if a.get("body_build") not in (None,"slim","average","broad"): raise ValueError("Unsupported character body_build.")
 if "role" in character and character["role"] not in ("Hero","Friend","Villain","Mentor","Comic relief","Supporting"): raise ValueError("Unsupported character role.")
def new_character_placement(character_id: str, scene_id: str, position: list[float]|None=None, rotation: list[float]|None=None, scale: float=1.0) -> dict[str,Any]:
 position=position or [0,0,0]; rotation=rotation or [0,0,0]
 if not character_id or not scene_id: raise ValueError("Character placement requires character_id and scene_id.")
 if len(position)!=3 or len(rotation)!=3 or any(not isinstance(v,(int,float)) for v in position+rotation): raise ValueError("Placement position and rotation must each contain three numbers.")
 if not isinstance(scale,(int,float)) or not .1<=scale<=10: raise ValueError("Placement scale must be between 0.1 and 10.")
 return {"instance_id":str(uuid.uuid4()),"character_id":character_id,"scene_id":scene_id,"transform":{"position":[float(v) for v in position],"rotation":[float(v) for v in rotation],"scale":float(scale)}}
