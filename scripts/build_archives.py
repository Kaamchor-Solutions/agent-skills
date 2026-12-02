#!/usr/bin/env python3
"""Build one deterministic ZIP per skill under skills/.

Each archive holds a single top-level folder named after the skill, with only
the files Git tracks inside skills/<name>/ (or, outside a Git checkout, every
regular file there except generated ones). Modelled on the archive builder in
Kaamchor-Solutions/PowerBI-Simulator-Skills.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import stat
import subprocess
import sys
from pathlib import Path, PurePosixPath
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = REPO_ROOT / "skills"
DEFAULT_OUTPUT = REPO_ROOT / "dist"
EXCLUDED_DIRECTORIES = {".git", ".pytest_cache", "__pycache__", ".venv", "venv", "node_modules"}
EXCLUDED_NAMES = {".DS_Store", "Thumbs.db"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo"}
FIXED_TIMESTAMP = (2026, 1, 1, 0, 0, 0)


def _tracked_files(skill_dir: Path) -> list[Path] | None:
    """Return files Git tracks in skill_dir, or None outside a Git checkout."""
    try:
        result = subprocess.run(
            ["git", "ls-files", "-z", "--", "."],
            cwd=skill_dir,
            check=True,
            capture_output=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    names = [name for name in result.stdout.decode("utf-8").split("\0") if name]
    if not names:
        return None
    return [skill_dir / name for name in names]


def skill_files(skill_dir: Path) -> list[tuple[Path, PurePosixPath]]:
    skill_dir = skill_dir.resolve()
    if not (skill_dir / "SKILL.md").is_file():
        raise ValueError(f"{skill_dir.name}: SKILL.md is missing")
    candidates = _tracked_files(skill_dir)
    if candidates is None:
        candidates = [path for path in skill_dir.rglob("*") if path.is_file() or path.is_symlink()]
    files: list[tuple[Path, PurePosixPath]] = []
    for path in candidates:
        relative = PurePosixPath(path.relative_to(skill_dir).as_posix())
        if any(part in EXCLUDED_DIRECTORIES for part in relative.parts):
            continue
        if relative.name in EXCLUDED_NAMES or relative.suffix.lower() in EXCLUDED_SUFFIXES:
            continue
        if path.is_symlink():
            raise ValueError(f"Refusing to archive a symlink: {path}")
        if not path.is_file():
            continue
        files.append((path, relative))
    files.sort(key=lambda item: item[1].as_posix())
    return files


def build_skill_archive(skill_dir: Path) -> tuple[bytes, int]:
    """Return normalized ZIP bytes for one skill and the number of files in it."""
    name = skill_dir.resolve().name
    files = skill_files(skill_dir)
    buffer = io.BytesIO()
    with ZipFile(buffer, mode="w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        root = ZipInfo(f"{name}/", FIXED_TIMESTAMP)
        root.external_attr = (stat.S_IFDIR | 0o755) << 16
        archive.writestr(root, b"")
        for path, relative in files:
            info = ZipInfo(f"{name}/{relative.as_posix()}", FIXED_TIMESTAMP)
            mode = 0o755 if relative.suffix == ".py" and relative.parts[0] == "scripts" else 0o644
            info.external_attr = (stat.S_IFREG | mode) << 16
            info.compress_type = ZIP_DEFLATED
            archive.writestr(info, path.read_bytes())
    return buffer.getvalue(), len(files)


def skill_dirs(skills_root: Path = SKILLS_DIR) -> list[Path]:
    return sorted(path for path in skills_root.iterdir() if path.is_dir() and (path / "SKILL.md").is_file())


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Directory for the ZIP files (default: dist/)")
    parser.add_argument("skills", nargs="*", help="Skill folder names to build (default: every skill)")
    args = parser.parse_args(argv)

    available = {path.name: path for path in skill_dirs()}
    wanted = args.skills or sorted(available)
    unknown = [name for name in wanted if name not in available]
    if unknown:
        print(f"Error: unknown skill(s): {', '.join(unknown)}", file=sys.stderr)
        return 2

    output = args.output.expanduser().resolve()
    output.mkdir(parents=True, exist_ok=True)
    for name in wanted:
        try:
            payload, count = build_skill_archive(available[name])
        except ValueError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 2
        target = output / f"{name}.zip"
        target.write_bytes(payload)
        with ZipFile(target) as archive:
            if archive.testzip() is not None:
                print(f"Error: {target} failed verification", file=sys.stderr)
                return 2
        print(f"{target.name}: {count} files, sha256 {hashlib.sha256(payload).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
