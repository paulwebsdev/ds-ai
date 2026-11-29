"""Versioned project file operations using only the Python standard library."""
from __future__ import annotations

import json
import re
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from . import PROJECT_FORMAT_VERSION
from .config import DEFAULT_SETTINGS
from .scene import validate_scene


def slugify(name: str) -> str:
    value = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return value or "untitled-project"


def new_project(name: str) -> dict[str, Any]:
    now = datetime.now(timezone.utc).isoformat()
    return {
        "format_version": PROJECT_FORMAT_VERSION,
        "project_id": str(uuid.uuid4()),
        "name": name.strip() or "Untitled Project",
        "created_at": now,
        "updated_at": now,
        "settings": dict(DEFAULT_SETTINGS),
        "scenes": [],
    }


def validate_project(data: dict[str, Any]) -> None:
    required = ("format_version", "project_id", "name", "created_at", "updated_at", "settings", "scenes")
    missing = [key for key in required if key not in data]
    if missing:
        raise ValueError("Project is missing required fields: " + ", ".join(missing))
    if data["format_version"] != PROJECT_FORMAT_VERSION:
        raise ValueError(f"Unsupported project format version: {data['format_version']}")
    if not isinstance(data["settings"], dict) or not isinstance(data["scenes"], list):
        raise ValueError("Project settings must be an object and scenes must be a list.")
    for scene in data["scenes"]:
        if not isinstance(scene, dict):
            raise ValueError("Every scene must be an object.")
        validate_scene(scene)


def save_project(folder: str | Path, data: dict[str, Any]) -> Path:
    validate_project(data)
    target_dir = Path(folder)
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "project.json"
    data["updated_at"] = datetime.now(timezone.utc).isoformat()
    temporary_name = None
    try:
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=target_dir, delete=False) as handle:
            temporary_name = handle.name
            json.dump(data, handle, indent=2, ensure_ascii=False)
            handle.write("\n")
        Path(temporary_name).replace(target)
    finally:
        if temporary_name and Path(temporary_name).exists():
            Path(temporary_name).unlink()
    return target


def load_project(folder: str | Path) -> dict[str, Any]:
    path = Path(folder) / "project.json"
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    validate_project(data)
    return data
