"""Command-line tools for creating and inspecting local projects."""
import argparse
import json
from pathlib import Path

from .project import load_project, new_project, save_project, slugify
from .scene import add_scene, new_scene


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="paul-ai", description="PAUL AI STUDIOS project tools")
    commands = parser.add_subparsers(dest="command", required=True)

    create = commands.add_parser("create-project", help="Create a new local project")
    create.add_argument("name")
    create.add_argument("--output", default="projects")

    inspect = commands.add_parser("inspect-project", help="Validate and display a project")
    inspect.add_argument("folder")

    add = commands.add_parser("add-scene", help="Add a scene to an existing project")
    add.add_argument("folder")
    add.add_argument("name")
    add.add_argument("--duration", type=float, default=10.0)

    listing = commands.add_parser("list-scenes", help="List scenes in a project")
    listing.add_argument("folder")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "create-project":
        folder = Path(args.output) / slugify(args.name)
        if (folder / "project.json").exists():
            raise SystemExit(f"Project already exists: {folder}")
        path = save_project(folder, new_project(args.name))
        print(f"Created project: {path}")
        return 0
    if args.command == "inspect-project":
        data = load_project(args.folder)
        print(json.dumps({
            "name": data["name"],
            "project_id": data["project_id"],
            "format_version": data["format_version"],
            "scene_count": len(data["scenes"]),
            "settings": data["settings"],
        }, indent=2))
        return 0
    if args.command == "add-scene":
        project = load_project(args.folder)
        scene = new_scene(args.name, args.duration)
        add_scene(project, scene)
        save_project(args.folder, project)
        print(f"Added scene '{scene['name']}' ({scene['scene_id']})")
        return 0
    if args.command == "list-scenes":
        project = load_project(args.folder)
        if not project["scenes"]:
            print("This project has no scenes yet.")
        for index, scene in enumerate(project["scenes"], start=1):
            print(f"{index}. {scene['name']} — {scene['duration_seconds']:g}s")
        return 0
    return 2
