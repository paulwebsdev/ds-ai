"""Command-line tools for creating and inspecting local projects."""
import argparse
import json
from pathlib import Path

from .project import load_project, new_project, save_project, slugify


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="paul-ai", description="PAUL AI STUDIOS project tools")
    commands = parser.add_subparsers(dest="command", required=True)

    create = commands.add_parser("create-project", help="Create a new local project")
    create.add_argument("name")
    create.add_argument("--output", default="projects")

    inspect = commands.add_parser("inspect-project", help="Validate and display a project")
    inspect.add_argument("folder")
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
    return 2
