"""Renderer-independent keyframe animation data contract."""
from __future__ import annotations
from typing import Any

CHANNELS = {"position", "rotation", "scale", "expression", "viseme"}

def new_track(target_id: str, channel: str) -> dict[str, Any]:
    if channel not in CHANNELS:
        raise ValueError(f"Unsupported animation channel: {channel}")
    return {"target_id": target_id, "channel": channel, "keyframes": []}

def add_keyframe(track: dict[str, Any], time_seconds: float, value: Any, interpolation: str = "linear") -> None:
    if track.get("channel") not in CHANNELS:
        raise ValueError("Track has an unsupported channel.")
    if time_seconds < 0:
        raise ValueError("Keyframe time cannot be negative.")
    if interpolation not in {"linear", "step", "smooth"}:
        raise ValueError("Interpolation must be linear, step, or smooth.")
    frames = track.setdefault("keyframes", [])
    if any(frame["time"] == float(time_seconds) for frame in frames):
        raise ValueError("A keyframe already exists at this time.")
    frames.append({"time": float(time_seconds), "value": value, "interpolation": interpolation})
    frames.sort(key=lambda frame: frame["time"])

def validate_track(track: dict[str, Any]) -> None:
    if not track.get("target_id") or track.get("channel") not in CHANNELS:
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
        previous = frame["time"]
