#!/usr/bin/env python3
"""Validate Project Content Routing rows before publication.

Every project folder needs exactly one row with a user-confirmed scope:
`private`, `corporate`, or `per-task`. A `per-task` project sets no scope of
its own; each task states its scope or the user is asked. The active-instance
default applies only to tasks without a project.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


TASK_SCOPES = {"private", "corporate"}
ROW_SCOPES = TASK_SCOPES | {"per-task"}


def cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def project_content_routing_table(scope_file: Path) -> tuple[list[str], list[list[str]]]:
    lines = scope_file.read_text(encoding="utf-8").splitlines()
    try:
        start = lines.index("## Project Content Routing")
    except ValueError as error:
        raise ValueError("Missing '## Project Content Routing' section") from error

    table_lines: list[str] = []
    for line in lines[start + 1 :]:
        if line.startswith("## "):
            break
        if line.startswith("|"):
            table_lines.append(line)

    if len(table_lines) < 2:
        raise ValueError("Project Content Routing table is missing a header or rows")

    header = cells(table_lines[0])
    expected = ["Project", "Content scope", "Required LLM-Wiki scope"]
    if header != expected:
        raise ValueError("Project Content Routing table must have columns: " + ", ".join(expected))
    return header, [cells(line) for line in table_lines[2:]]


def project_names(repo_root: Path) -> set[str]:
    """Return project paths relative to projects/, including grouped projects.

    A directory with a root README.md is a project boundary; do not descend
    into its context, tasks, source, notes, or outputs folders. A directory
    without a README may group nested projects, such as projects/corporate/.
    """
    projects_root = repo_root / "projects"
    if not projects_root.is_dir():
        return set()

    found: set[str] = set()

    def visit(directory: Path) -> None:
        if (directory / "README.md").is_file():
            found.add(directory.relative_to(projects_root).as_posix())
            return
        for child in directory.iterdir():
            if child.is_dir():
                visit(child)

    for child in projects_root.iterdir():
        if child.is_dir():
            visit(child)
    return found


def validate(repo_root: Path, requested_project: str | None) -> dict[str, object]:
    scope_file = repo_root / "docs" / "repository-scope.md"
    if not scope_file.is_file():
        return {"valid": False, "errors": [f"Missing scope file: {scope_file}"], "routes": {}}

    try:
        _, rows = project_content_routing_table(scope_file)
    except ValueError as error:
        return {"valid": False, "errors": [str(error)], "routes": {}}

    routes: dict[str, list[tuple[str, str]]] = {}
    errors: list[str] = []
    for row in rows:
        if len(row) != 3:
            errors.append(f"Malformed Project Content Routing row: {' | '.join(row)}")
            continue
        project, content_scope, wiki_scope = row
        project = project.strip("`")
        routes.setdefault(project, []).append((content_scope, wiki_scope))
        if content_scope not in ROW_SCOPES:
            errors.append(f"Project {project!r} has invalid content scope {content_scope!r}")
        if wiki_scope not in ROW_SCOPES:
            errors.append(f"Project {project!r} has invalid required LLM-Wiki scope {wiki_scope!r}")
        elif content_scope in ROW_SCOPES and wiki_scope != content_scope:
            errors.append(f"Project {project!r} content scope and required LLM-Wiki scope must match")

    available_projects = project_names(repo_root)
    projects_to_check = {requested_project} if requested_project else available_projects
    for project in sorted(projects_to_check):
        if project not in available_projects:
            errors.append(f"Project folder does not exist: {project}")
            continue
        entries = routes.get(project, [])
        if not entries:
            errors.append(f"Project has no content routing row: {project}")
        elif len(entries) > 1:
            errors.append(f"Project must have exactly one content routing row: {project}")

    for project in sorted(routes):
        if project not in available_projects:
            errors.append(f"Project Content Routing row has no matching project folder: {project}")

    selected_routes = {
        project: {
            "content_scope": routes[project][0][0],
            "required_llm_wiki_scope": routes[project][0][1],
        }
        for project in sorted(projects_to_check & routes.keys())
        if len(routes[project]) == 1
    }
    return {
        "valid": not errors,
        "scope_file": str(scope_file),
        "routes": selected_routes,
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--project", help="Validate one exact project folder instead of all projects")
    args = parser.parse_args()

    result = validate(args.repo_root.resolve(), args.project)
    print(json.dumps(result, indent=2))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
