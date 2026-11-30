"""Integrated local production pipeline: rig evaluation, timeline sampling and render-job planning."""
from __future__ import annotations

import math
from typing import Any

from .animation import sample_track, validate_track
from .character_animation import build_frame_schedule
from .project import validate_project
from .rig import validate_pose, validate_rig
from .scene_production import validate_scene_production


def _rotate_xyz(vector: list[float], angles: list[float]) -> list[float]:
    """Rotate a vector by local X, then Y, then Z Euler angles (degrees)."""
    x, y, z = (math.radians(float(v)) for v in angles)
    vx, vy, vz = vector
    cy, sy = math.cos(x), math.sin(x)
    vx, vy, vz = vx, vy * cy - vz * sy, vy * sy + vz * cy
    cy, sy = math.cos(y), math.sin(y)
    vx, vy, vz = vx * cy + vz * sy, vy, -vx * sy + vz * cy
    cy, sy = math.cos(z), math.sin(z)
    return [vx * cy - vy * sy, vx * sy + vy * cy, vz]


def evaluate_rig(rig: dict[str, Any], pose: dict[str, Any] | None = None,
                 joint_overrides: dict[str, list[float]] | None = None) -> dict[str, dict[str, list[float]]]:
    """Return each bone's world position and accumulated Euler rotation."""
    validate_rig(rig)
    if pose is not None:
        validate_pose(rig, pose)
    bones = {bone["bone_id"]: bone for bone in rig["bones"]}
    rotations = dict((pose or {}).get("joint_rotations", {}))
    rotations.update(joint_overrides or {})
    for bone_id, value in rotations.items():
        if bone_id not in bones:
            raise ValueError(f"Pose references unknown bone: {bone_id}")
        if not isinstance(value, list) or len(value) != 3 or any(not isinstance(v, (int, float)) or not math.isfinite(v) for v in value):
            raise ValueError(f"Invalid rotation for bone {bone_id}.")
    result: dict[str, dict[str, list[float]]] = {}

    def visit(bone_id: str) -> None:
        if bone_id in result:
            return
        bone = bones[bone_id]
        local_rotation = [float(v) for v in rotations.get(bone_id, bone.get("rest_rotation", [0, 0, 0]))]
        parent_id = bone.get("parent_id")
        if parent_id is None:
            result[bone_id] = {"position": [0.0, 0.0, 0.0], "rotation": local_rotation}
            return
        visit(parent_id)
        parent = result[parent_id]
        offset = _rotate_xyz([float(v) for v in bone.get("rest_position", [0, 0, 0])], parent["rotation"])
        result[bone_id] = {
            "position": [parent["position"][i] + offset[i] for i in range(3)],
            "rotation": [parent["rotation"][i] + local_rotation[i] for i in range(3)],
        }

    for bone in rig["bones"]:
        visit(bone["bone_id"])
    return result


def sample_character_performance(character_id: str, rig: dict[str, Any],
                                 tracks: list[dict[str, Any]], time_seconds: float,
                                 base_pose: dict[str, Any] | None = None) -> dict[str, Any]:
    """Sample skeletal and facial performance channels at one shared timeline time."""
    if not isinstance(time_seconds, (int, float)) or not math.isfinite(time_seconds) or time_seconds < 0:
        raise ValueError("Sample time must be finite and non-negative.")
    if rig.get("character_id") != character_id:
        raise ValueError("Rig belongs to a different character.")
    validate_rig(rig)
    if base_pose is not None:
        validate_pose(rig, base_pose)
    bone_ids = {bone["bone_id"] for bone in rig["bones"]}
    joint_rotations = dict((base_pose or {}).get("joint_rotations", {}))
    expressions: dict[str, Any] = {}
    visemes: dict[str, Any] = {}
    for track in tracks:
        validate_track(track)
        if track.get("target_id") != character_id:
            continue
        value = sample_track(track, float(time_seconds))
        if value is None:
            continue
        channel = track["channel"]
        if channel == "joint_rotation":
            bone_id = track.get("bone_id")
            if bone_id not in bone_ids:
                raise ValueError(f"Animation track references unknown bone: {bone_id}")
            if isinstance(value, (int, float)):
                value = [0.0, 0.0, float(value)]
            if not isinstance(value, list) or len(value) != 3 or any(not isinstance(v, (int, float)) or not math.isfinite(v) for v in value):
                raise ValueError(f"Invalid joint rotation track for {bone_id}.")
            joint_rotations[bone_id] = [float(v) for v in value]
        elif channel == "expression":
            expressions[str(track.get("property", track.get("name", "expression")))] = value
        elif channel == "viseme":
            visemes[str(track.get("property", "mouth"))] = value
    return {
        "character_id": character_id,
        "time_seconds": float(time_seconds),
        "joint_rotations": joint_rotations,
        "expressions": expressions,
        "visemes": visemes,
        "world_bones": evaluate_rig(rig, base_pose, joint_rotations),
    }


def build_production_packet(project: dict[str, Any], manifest: dict[str, Any],
                            width: int = 480, fps: int = 8,
                            max_frames: int = 120) -> dict[str, Any]:
    """Validate and prepare a bounded, portable scene render packet."""
    validate_project(project)
    validate_scene_production(manifest, project)
    if width not in (480, 640, 800):
        raise ValueError("Production width must be 480, 640 or 800.")
    if not isinstance(fps, int) or not 1 <= fps <= 12:
        raise ValueError("Production FPS must be an integer from 1 to 12.")
    if not isinstance(max_frames, int) or not 1 <= max_frames <= 240:
        raise ValueError("Production frame limit must be from 1 to 240.")
    character_ids = set(manifest["character_ids"])
    rig_by_character = {rig["character_id"]: rig for rig in project.get("rigs", [])}
    for character_id in character_ids:
        rig = rig_by_character.get(character_id)
        if rig is not None:
            validate_rig(rig)
    for index in manifest["animation_track_indices"]:
        track = project["animation_tracks"][index]
        if track.get("channel") == "joint_rotation":
            rig = rig_by_character.get(track["target_id"])
            if rig is None:
                raise ValueError(f"Character {track['target_id']} has animation tracks but no rig.")
            if track.get("bone_id") not in {bone["bone_id"] for bone in rig["bones"]}:
                raise ValueError(f"Animation track references unknown rig bone: {track.get('bone_id')}")
    duration = sum(float(shot["duration_seconds"]) for shot in manifest["shots"])
    if duration <= 0:
        raise ValueError("A production needs at least one shot with positive duration.")
    schedule = build_frame_schedule(duration, fps, max_frames)
    scene = next(item for item in project["scenes"] if item["scene_id"] == manifest["scene_id"])
    return {
        "format": "paul-production-packet",
        "format_version": 1,
        "project_id": project["project_id"],
        "scene_id": manifest["scene_id"],
        "scene_name": scene["name"],
        "manifest_id": manifest["manifest_id"],
        "character_ids": list(manifest["character_ids"]),
        "environment_id": manifest["environment_id"],
        "shot_count": len(manifest["shots"]),
        "shots": manifest["shots"],
        "audio_cue_ids": list(manifest["audio_cue_ids"]),
        "width": width,
        "height": round(width * 9 / 16),
        "fps": fps,
        "duration_seconds": duration,
        "frame_count": len(schedule),
        "frame_times": schedule,
        "quality_profile": "low_resource",
    }
