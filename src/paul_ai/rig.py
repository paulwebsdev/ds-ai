"""Lightweight hierarchical humanoid rig contracts (renderer-independent)."""
from __future__ import annotations
import uuid
from typing import Any

# Local coordinates are relative to each bone's parent. The default rig is a
# deliberately small starter skeleton suitable for a low-poly character.
HUMANOID_BONES = (
    ("root", None, (0.0, 0.0, 0.0)),
    ("hips", "root", (0.0, 0.9, 0.0)),
    ("spine", "hips", (0.0, 0.18, 0.0)),
    ("chest", "spine", (0.0, 0.25, 0.0)),
    ("neck", "chest", (0.0, 0.22, 0.0)),
    ("head", "neck", (0.0, 0.14, 0.0)),
    ("left_shoulder", "chest", (-0.22, 0.16, 0.0)),
    ("left_upper_arm", "left_shoulder", (-0.16, -0.02, 0.0)),
    ("left_forearm", "left_upper_arm", (-0.27, -0.02, 0.0)),
    ("left_hand", "left_forearm", (-0.22, 0.0, 0.0)),
    ("right_shoulder", "chest", (0.22, 0.16, 0.0)),
    ("right_upper_arm", "right_shoulder", (0.16, -0.02, 0.0)),
    ("right_forearm", "right_upper_arm", (0.27, -0.02, 0.0)),
    ("right_hand", "right_forearm", (0.22, 0.0, 0.0)),
    ("left_upper_leg", "hips", (-0.11, -0.08, 0.0)),
    ("left_lower_leg", "left_upper_leg", (0.0, -0.38, 0.0)),
    ("left_foot", "left_lower_leg", (0.0, -0.36, 0.08)),
    ("right_upper_leg", "hips", (0.11, -0.08, 0.0)),
    ("right_lower_leg", "right_upper_leg", (0.0, -0.38, 0.0)),
    ("right_foot", "right_lower_leg", (0.0, -0.36, 0.08)),
)


def new_humanoid_rig(character_id: str, name: str = "Humanoid Starter Rig") -> dict[str, Any]:
    if not isinstance(character_id, str) or not character_id.strip():
        raise ValueError("A rig must belong to a character_id.")
    rig = {
        "rig_id": str(uuid.uuid4()),
        "character_id": character_id,
        "name": name.strip() or "Humanoid Starter Rig",
        "rig_type": "humanoid_v1",
        "bones": [
            {"bone_id": bone_id, "parent_id": parent_id,
             "rest_position": list(position), "rest_rotation": [0.0, 0.0, 0.0],
             "length": 0.0}
            for bone_id, parent_id, position in HUMANOID_BONES
        ],
        "metadata": {"units": "meters", "coordinate_system": "right_handed_y_up"},
    }
    validate_rig(rig)
    return rig


def validate_rig(rig: dict[str, Any]) -> None:
    required = ("rig_id", "character_id", "name", "rig_type", "bones")
    missing = [key for key in required if key not in rig]
    if missing:
        raise ValueError("Rig is missing required fields: " + ", ".join(missing))
    if rig["rig_type"] != "humanoid_v1":
        raise ValueError("Unsupported rig type.")
    if not isinstance(rig["bones"], list) or not rig["bones"]:
        raise ValueError("Rig bones must be a non-empty list.")
    ids: set[str] = set()
    for bone in rig["bones"]:
        bone_id = bone.get("bone_id")
        if not isinstance(bone_id, str) or not bone_id or bone_id in ids:
            raise ValueError("Every bone requires a unique bone_id.")
        ids.add(bone_id)
        for field in ("rest_position", "rest_rotation"):
            vector = bone.get(field)
            if not isinstance(vector, list) or len(vector) != 3 or any(not isinstance(v, (int, float)) for v in vector):
                raise ValueError(f"Bone {bone_id} {field} must contain three numbers.")
    roots = [bone for bone in rig["bones"] if bone.get("parent_id") is None]
    if len(roots) != 1:
        raise ValueError("A rig must have exactly one root bone.")
    parents = {bone["bone_id"]: bone.get("parent_id") for bone in rig["bones"]}
    for bone_id, parent_id in parents.items():
        if parent_id is not None and parent_id not in ids:
            raise ValueError(f"Bone {bone_id} references unknown parent {parent_id}.")
        visited = {bone_id}
        cursor = parent_id
        while cursor is not None:
            if cursor in visited:
                raise ValueError("Rig hierarchy contains a cycle.")
            visited.add(cursor)
            cursor = parents[cursor]


def new_pose(rig: dict[str, Any], name: str = "Rest Pose") -> dict[str, Any]:
    validate_rig(rig)
    return {
        "pose_id": str(uuid.uuid4()),
        "rig_id": rig["rig_id"],
        "name": name,
        "joint_rotations": {
            bone["bone_id"]: [0.0, 0.0, 0.0] for bone in rig["bones"]
        },
    }


def set_joint_rotation(pose: dict[str, Any], bone_id: str, rotation: list[float]) -> None:
    if bone_id not in pose.get("joint_rotations", {}):
        raise ValueError(f"Pose has no joint named {bone_id}.")
    if not isinstance(rotation, list) or len(rotation) != 3 or any(not isinstance(v, (int, float)) for v in rotation):
        raise ValueError("Joint rotation must contain three numeric Euler angles.")
    pose["joint_rotations"][bone_id] = [float(v) for v in rotation]


def validate_pose(rig: dict[str, Any], pose: dict[str, Any]) -> None:
    validate_rig(rig)
    if pose.get("rig_id") != rig["rig_id"]:
        raise ValueError("Pose belongs to a different rig.")
    expected = {bone["bone_id"] for bone in rig["bones"]}
    rotations = pose.get("joint_rotations")
    if not isinstance(rotations, dict) or set(rotations) != expected:
        raise ValueError("Pose must contain exactly one rotation for every rig bone.")
    for bone_id, rotation in rotations.items():
        if not isinstance(rotation, list) or len(rotation) != 3 or any(not isinstance(v, (int, float)) for v in rotation):
            raise ValueError(f"Invalid rotation for bone {bone_id}.")
