"""Renderer-independent keyframe animation and procedural action helpers."""
from __future__ import annotations
from typing import Any

CHANNELS = {"position", "rotation", "scale", "expression", "viseme", "joint_rotation"}
INTERPOLATIONS = {"linear", "step", "smooth"}


def new_track(target_id: str, channel: str) -> dict[str, Any]:
    if not isinstance(target_id, str) or not target_id.strip():
        raise ValueError("Animation track requires a target_id.")
    if channel not in CHANNELS:
        raise ValueError(f"Unsupported animation channel: {channel}")
    return {"target_id": target_id, "channel": channel, "keyframes": []}


def add_keyframe(track: dict[str, Any], time_seconds: float, value: Any, interpolation: str = "linear") -> None:
    if track.get("channel") not in CHANNELS:
        raise ValueError("Track has an unsupported channel.")
    if not isinstance(time_seconds, (int, float)) or time_seconds < 0:
        raise ValueError("Keyframe time cannot be negative.")
    if interpolation not in INTERPOLATIONS:
        raise ValueError("Interpolation must be linear, step, or smooth.")
    frames = track.setdefault("keyframes", [])
    if any(frame["time"] == float(time_seconds) for frame in frames):
        raise ValueError("A keyframe already exists at this time.")
    frames.append({"time": float(time_seconds), "value": value, "interpolation": interpolation})
    frames.sort(key=lambda frame: frame["time"])


def validate_track(track: dict[str, Any]) -> None:
    if not isinstance(track, dict) or not track.get("target_id") or track.get("channel") not in CHANNELS:
        raise ValueError("Animation track requires a target_id and supported channel.")
    frames = track.get("keyframes")
    if not isinstance(frames, list):
        raise ValueError("Animation keyframes must be a list.")
    previous = -1.0
    for frame in frames:
        if not isinstance(frame, dict) or "time" not in frame or "value" not in frame:
            raise ValueError("Each keyframe requires time and value.")
        if not isinstance(frame["time"], (int, float)) or frame["time"] < 0 or frame["time"] <= previous:
            raise ValueError("Keyframe times must be non-negative and strictly increasing.")
        if frame.get("interpolation", "linear") not in INTERPOLATIONS:
            raise ValueError("Keyframe interpolation is invalid.")
        previous = frame["time"]


def sample_track(track: dict[str, Any], time_seconds: float) -> Any:
    """Evaluate a track at a time, using the outgoing interpolation of its left key."""
    validate_track(track)
    frames = track["keyframes"]
    if not frames:
        return None
    if time_seconds <= frames[0]["time"]:
        return frames[0]["value"]
    if time_seconds >= frames[-1]["time"]:
        return frames[-1]["value"]
    for left, right in zip(frames, frames[1:]):
        if left["time"] <= time_seconds <= right["time"]:
            mode = left.get("interpolation", "linear")
            if mode == "step":
                return left["value"]
            amount = (time_seconds - left["time"]) / (right["time"] - left["time"])
            if mode == "smooth":
                amount = amount * amount * (3.0 - 2.0 * amount)
            a, b = left["value"], right["value"]
            if isinstance(a, (int, float)) and isinstance(b, (int, float)):
                return a + (b - a) * amount
            if (isinstance(a, list) and isinstance(b, list) and len(a) == len(b)
                    and all(isinstance(v, (int, float)) for v in a + b)):
                return [x + (y - x) * amount for x, y in zip(a, b)]
            return a
    return frames[-1]["value"]


def make_action_tracks(character_id: str, action: str) -> list[dict[str, Any]]:
    """Create small repeatable humanoid actions as joint-rotation tracks in degrees."""
    if not character_id or not isinstance(character_id, str):
        raise ValueError("A character ID is required.")
    if action not in {"idle", "walk", "run", "wave", "turn"}:
        raise ValueError("Unknown action preset.")
    patterns = {
        "idle": {"spine": [(0, 0), (1, 2), (2, 0)], "head": [(0, 0), (1, -2), (2, 0)]},
        "walk": {
            "left_upper_arm": [(0, 25), (0.5, -25), (1, 25)],
            "right_upper_arm": [(0, -25), (0.5, 25), (1, -25)],
            "left_upper_leg": [(0, -28), (0.5, 28), (1, -28)],
            "right_upper_leg": [(0, 28), (0.5, -28), (1, 28)],
            "left_lower_leg": [(0, 8), (0.5, 2), (1, 8)],
            "right_lower_leg": [(0, 2), (0.5, 8), (1, 2)],
        },
        "run": {
            "left_upper_arm": [(0, 55), (0.25, -55), (0.5, 55)],
            "right_upper_arm": [(0, -55), (0.25, 55), (0.5, -55)],
            "left_upper_leg": [(0, -48), (0.25, 48), (0.5, -48)],
            "right_upper_leg": [(0, 48), (0.25, -48), (0.5, 48)],
            "left_lower_leg": [(0, 45), (0.25, 5), (0.5, 45)],
            "right_lower_leg": [(0, 5), (0.25, 45), (0.5, 5)],
        },
        "wave": {
            "right_upper_arm": [(0, 0), (0.3, -115), (1.5, -115), (1.8, -100), (2.1, -115), (2.4, -100), (2.7, -115), (3, 0)],
            "right_forearm": [(0, 0), (0.3, -25), (1.5, 25), (1.8, -25), (2.1, 25), (2.4, -25), (2.7, 25), (3, 0)],
            "head": [(0, 0), (0.3, 5), (2.7, 5), (3, 0)],
        },
        "turn": {
            "spine": [(0, 0), (0.5, 35), (1, 90), (1.5, 145), (2, 180)],
            "head": [(0, 0), (0.5, 15), (1, 30), (1.5, 15), (2, 0)],
        },
    }
    tracks = []
    for bone_id, points in patterns[action].items():
        track = new_track(character_id, "joint_rotation")
        track["bone_id"] = bone_id
        for t, degrees in points:
            add_keyframe(track, t, [0.0, 0.0, float(degrees)], "smooth")
        tracks.append(track)
    return tracks
