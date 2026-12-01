#!/usr/bin/env python3
"""Install the current Orbital project skills without historical versions."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile

SKILLS = (
    "github-sync-workflow",
    "orbital-api-access",
    "orbital-catalog-result-profiles",
    "orbital-query-method-memory",
    "orbital-run-endpoint-operation",
    "orbital-update-catalog",
)
IGNORED_PARTS = {"versions", "__pycache__"}


def _default_destination() -> Path:
    codex_home = os.environ.get("CODEX_HOME")
    home = Path(codex_home).expanduser() if codex_home else Path.home() / ".codex"
    return home / "skills"


def _source_root() -> Path:
    return Path(__file__).resolve().parents[1]


def _portable_files(skill_root: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(skill_root.rglob("*")):
        rel = path.relative_to(skill_root)
        if any(part in IGNORED_PARTS for part in rel.parts) or path.name == ".DS_Store":
            continue
        if path.is_symlink():
            raise ValueError(f"Skill package contains a symlink: {rel}")
        if path.is_file():
            files.append(path)
    return files


def _validate_package(name: str, root: Path) -> tuple[str, list[Path]]:
    if not root.is_dir():
        raise ValueError(f"Skill package is missing: {root}")
    entry = root / "SKILL.md"
    version_file = root / "VERSION"
    contract_file = root / "bootstrap-contract.json"
    for required in (entry, version_file, contract_file):
        if not required.is_file():
            raise ValueError(f"Required package file is missing: {required}")
    contract = json.loads(contract_file.read_text(encoding="utf-8"))
    if contract.get("skill") != name:
        raise ValueError(f"Bootstrap contract name mismatch for {name}")
    version = version_file.read_text(encoding="utf-8").strip()
    if not version:
        raise ValueError(f"Empty skill version: {version_file}")
    files = _portable_files(root)
    if sum(path.name == "SKILL.md" for path in files) != 1:
        raise ValueError(f"Expected one active SKILL.md for {name}")
    return version, files


def _copy_package(source: Path, destination: Path, files: list[Path]) -> None:
    destination.mkdir(parents=True, exist_ok=False)
    for source_file in files:
        relative = source_file.relative_to(source)
        target_file = destination / relative
        target_file.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source_file, target_file)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--dest",
        type=Path,
        default=_default_destination(),
        help="destination skills directory (default: CODEX_HOME/skills or ~/.codex/skills)",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="copy the current skill packages; without this flag, only preview",
    )
    args = parser.parse_args()

    source_root = _source_root() / "skills"
    destination_root = args.dest.expanduser()
    packages: list[tuple[str, Path, str, list[Path]]] = []
    try:
        for name in SKILLS:
            source = source_root / name
            version, files = _validate_package(name, source)
            target = destination_root / name
            if target.exists():
                raise ValueError(f"Destination already exists; refusing to overwrite: {target}")
            packages.append((name, source, version, files))
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Cannot install Orbital skills: {exc}", file=sys.stderr)
        return 2

    print(f"Destination: {destination_root}")
    for name, _, version, files in packages:
        print(f"{name} {version}: {len(files)} current files (historical versions excluded)")
    if not args.apply:
        print("Preview only. Re-run with --apply to install.")
        return 0

    created: list[Path] = []
    try:
        destination_root.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="orbital-skills-") as temp_name:
            staging_root = Path(temp_name)
            for name, source, _, files in packages:
                _copy_package(source, staging_root / name, files)
            for name, _, _, _ in packages:
                target = destination_root / name
                os.replace(staging_root / name, target)
                created.append(target)
    except OSError as exc:
        for target in created:
            shutil.rmtree(target, ignore_errors=True)
        print(f"Install failed and newly created skill folders were rolled back: {exc}", file=sys.stderr)
        return 3

    for target in created:
        print(f"Installed {target.name} to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
