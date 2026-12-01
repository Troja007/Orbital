#!/usr/bin/env python3
"""Validate explicit GitHub routing for global skills before publication."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def skill_availability_table(scope_file: Path) -> tuple[list[str], list[list[str]]]:
    lines = scope_file.read_text(encoding="utf-8").splitlines()
    try:
        start = lines.index("## Skill Availability")
    except ValueError as error:
        raise ValueError("Missing '## Skill Availability' section") from error

    table_lines: list[str] = []
    for line in lines[start + 1 :]:
        if line.startswith("## "):
            break
        if line.startswith("|"):
            table_lines.append(line)

    if len(table_lines) < 2:
        raise ValueError("Skill Availability table is missing a header or rows")

    header = cells(table_lines[0])
    if header[0] != "Skill" or len(header) < 2:
        raise ValueError("Skill Availability table must start with a Skill column and target columns")

    rows = [cells(line) for line in table_lines[2:]]
    return header, rows


def global_skill_names(repo_root: Path) -> set[str]:
    return {
        skill_file.parent.name
        for skill_file in (repo_root / "global_skills").glob("*/SKILL.md")
    }


def validate(repo_root: Path, requested_skill: str | None) -> dict[str, object]:
    scope_file = repo_root / "docs" / "repository-scope.md"
    if not scope_file.is_file():
        return {"valid": False, "errors": [f"Missing scope file: {scope_file}"], "routes": {}}

    try:
        header, rows = skill_availability_table(scope_file)
    except ValueError as error:
        return {"valid": False, "errors": [str(error)], "routes": {}}

    target_names = header[1:]
    personal_columns = [
        index for index, name in enumerate(target_names) if name == "Personal GitHub"
    ]
    if len(personal_columns) != 1:
        return {
            "valid": False,
            "scope_file": str(scope_file),
            "targets": target_names,
            "routes": {},
            "errors": ["Skill Availability table must have exactly one 'Personal GitHub' target column"],
        }
    personal_index = personal_columns[0]
    routes: dict[str, list[list[str]]] = {}
    errors: list[str] = []
    for row in rows:
        if len(row) != len(header):
            errors.append(f"Malformed Skill Availability row: {' | '.join(row)}")
            continue
        skill, *targets = row
        skill = skill.strip("`")
        routes.setdefault(skill, []).append(targets)
        for target_name, selection in zip(target_names, targets):
            if selection not in {"Yes", "No"}:
                errors.append(
                    f"Skill {skill!r} has invalid {target_name!r} selection {selection!r}; use Yes or No"
                )
        if targets[personal_index] != "Yes":
            errors.append(
                f"Global skill {skill!r} must route to Personal GitHub (Yes); global definitions live in the Personal source tree"
            )

    available_skills = global_skill_names(repo_root)
    skills_to_check = {requested_skill} if requested_skill else available_skills
    for skill in sorted(skills_to_check):
        if skill not in available_skills:
            errors.append(f"Global skill folder does not exist: {skill}")
            continue
        entries = routes.get(skill, [])
        if not entries:
            errors.append(f"Unmapped global skill: {skill}")
        elif len(entries) != 1:
            errors.append(f"Global skill must have exactly one routing row: {skill}")

    for skill in sorted(routes):
        if skill not in available_skills:
            errors.append(f"Skill Availability row has no matching global skill folder: {skill}")

    selected_routes = {
        skill: dict(zip(target_names, routes[skill][0]))
        for skill in sorted(skills_to_check & routes.keys())
        if len(routes[skill]) == 1
    }
    return {
        "valid": not errors,
        "scope_file": str(scope_file),
        "targets": target_names,
        "routes": selected_routes,
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--skill", help="Validate one exact global skill name instead of all global skills")
    args = parser.parse_args()

    result = validate(args.repo_root.resolve(), args.skill)
    print(json.dumps(result, indent=2))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
