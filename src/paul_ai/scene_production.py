"""Scene assembly manifests connecting project assets for production."""
from __future__ import annotations
import uuid
from typing import Any
from .production import new_shot, validate_shot

FORMAT="paulscene-production"
FORMAT_VERSION=1

def new_scene_production(project_id: str, scene_id: str, name: str="Scene Production") -> dict[str, Any]:
    if not project_id.strip() or not scene_id.strip():
        raise ValueError("A project ID and scene ID are required.")
    return {"format":FORMAT,"format_version":FORMAT_VERSION,"manifest_id":str(uuid.uuid4()),
            "project_id":project_id,"scene_id":scene_id,"name":name.strip() or "Scene Production",
            "character_ids":[],"environment_id":None,"shots":[],"dialogue_ids":[],
            "audio_cue_ids":[],"animation_track_indices":[],"notes":""}

def add_production_shot(manifest: dict[str, Any], name: str, shot_type: str="medium",
                        duration_seconds: float=3.0) -> dict[str, Any]:
    shot=new_shot(name,shot_type,duration_seconds)
    manifest.setdefault("shots",[]).append(shot)
    return shot

def validate_scene_production(manifest: dict[str, Any], project: dict[str, Any]) -> None:
    if not isinstance(manifest,dict) or manifest.get("format")!=FORMAT or manifest.get("format_version")!=FORMAT_VERSION:
        raise ValueError("Unsupported scene production manifest format.")
    for key in ("manifest_id","project_id","scene_id","name","character_ids","environment_id",
                "shots","dialogue_ids","audio_cue_ids","animation_track_indices","notes"):
        if key not in manifest: raise ValueError(f"Manifest is missing {key}.")
    if manifest["project_id"]!=project.get("project_id"):
        raise ValueError("Manifest belongs to a different project.")
    scenes={x["scene_id"]:x for x in project.get("scenes",[])}
    if manifest["scene_id"] not in scenes: raise ValueError("Manifest references an unknown scene.")
    scene=scenes[manifest["scene_id"]]
    chars={x["character_id"] for x in project.get("characters",[])}
    envs={x["environment_id"] for x in project.get("environments",[])}
    selected=manifest["character_ids"]
    if not isinstance(selected,list) or len(selected)!=len(set(selected)):
        raise ValueError("Selected characters must be a unique list.")
    if not set(selected)<=chars: raise ValueError("Manifest references an unknown character.")
    if not set(selected)<=set(scene.get("character_ids",[])):
        raise ValueError("Every selected character must belong to the selected scene.")
    env=manifest["environment_id"]
    if env is not None and (env not in envs or scene.get("environment_id")!=env):
        raise ValueError("Selected environment must match the selected scene environment.")
    if not isinstance(manifest["shots"],list): raise ValueError("Shots must be a list.")
    shot_ids=set()
    for shot in manifest["shots"]:
        validate_shot(shot)
        if shot["shot_id"] in shot_ids: raise ValueError("Duplicate shot ID.")
        shot_ids.add(shot["shot_id"])
    if not isinstance(manifest["dialogue_ids"],list) or len(manifest["dialogue_ids"])!=len(set(manifest["dialogue_ids"])):
        raise ValueError("Dialogue IDs must be a unique list.")
    story=project.get("story") or {}
    known_dialogue=set()
    for beat in story.get("scenes",[]):
        for line in beat.get("dialogue",[]): known_dialogue.add(line.get("dialogue_id"))
    if not set(manifest["dialogue_ids"])<=known_dialogue:
        raise ValueError("Manifest references unknown screenplay dialogue.")
    cue_map={x.get("cue_id"):x for x in project.get("audio_cues",[])}
    if not isinstance(manifest["audio_cue_ids"],list) or len(manifest["audio_cue_ids"])!=len(set(manifest["audio_cue_ids"])):
        raise ValueError("Audio cue IDs must be a unique list.")
    for cue_id in manifest["audio_cue_ids"]:
        cue=cue_map.get(cue_id)
        if cue is None: raise ValueError("Manifest references an unknown audio cue.")
        if cue.get("dialogue_id") not in manifest["dialogue_ids"]:
            raise ValueError("Every audio cue must belong to selected dialogue.")
        if cue.get("character_id") not in selected:
            raise ValueError("Audio cue character must be selected for this scene.")
    tracks=project.get("animation_tracks",[])
    indices=manifest["animation_track_indices"]
    if not isinstance(indices,list) or len(indices)!=len(set(indices)):
        raise ValueError("Animation track indices must be a unique list.")
    for index in indices:
        if not isinstance(index,int) or index<0 or index>=len(tracks):
            raise ValueError("Manifest references an unknown animation track.")
        track=tracks[index]
        if track.get("target_id") not in selected:
            raise ValueError("Animation track target must be a selected character.")
    if not isinstance(manifest["name"],str) or not manifest["name"].strip():
        raise ValueError("Manifest name cannot be empty.")
