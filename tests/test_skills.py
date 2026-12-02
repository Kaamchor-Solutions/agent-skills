"""Metadata and packaging checks for every skill under skills/.

Modelled on the metadata tests in Kaamchor-Solutions/PowerBI-Simulator-Skills
(tests/test_skill_metadata.py) and Kaamchor-Solutions/System-Design-Coach
(tests/test_skill_package.py), parametrised over every skill folder.
"""
from __future__ import annotations

import importlib.util
import io
import json
import re
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
SKILL_DIRS = sorted(path for path in SKILLS.iterdir() if path.is_dir())
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_PATTERN = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def frontmatter(skill_dir: Path) -> tuple[dict, str]:
    text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    assert text.startswith("---\n"), "SKILL.md must begin with YAML frontmatter"
    header, separator, body = text[4:].partition("\n---\n")
    assert separator, "SKILL.md frontmatter must have a closing delimiter"
    metadata = yaml.safe_load(header)
    assert isinstance(metadata, dict)
    return metadata, body


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_every_skill_folder_is_found():
    assert [path.name for path in SKILL_DIRS] == [
        "clearer-brief",
        "notes-to-next-steps",
        "presentation-pair-maker",
        "workflow-untangler",
    ]


@pytest.mark.parametrize("skill_dir", SKILL_DIRS, ids=lambda path: path.name)
class TestSkillMetadata:
    def test_name_matches_folder(self, skill_dir):
        metadata, _ = frontmatter(skill_dir)
        assert metadata.get("name") == skill_dir.name
        assert NAME_PATTERN.match(metadata["name"])
        assert len(metadata["name"]) <= 64

    def test_description_says_when_to_use_it(self, skill_dir):
        metadata, _ = frontmatter(skill_dir)
        description = metadata.get("description")
        assert isinstance(description, str) and description.strip()
        assert len(description) <= 1024
        assert "Use when" in description
        assert "<" not in description and ">" not in description

    def test_body_is_compact_and_has_no_placeholders(self, skill_dir):
        _, body = frontmatter(skill_dir)
        assert len(body.splitlines()) < 500
        assert "TODO" not in body

    def test_has_what_this_will_not_do_section(self, skill_dir):
        _, body = frontmatter(skill_dir)
        assert re.search(r"(?m)^## What this will not do$", body)

    def test_has_a_worked_example(self, skill_dir):
        examples = [path for path in (skill_dir / "examples").iterdir() if path.is_dir()]
        assert examples, "add at least one folder under examples/"
        for example in examples:
            files = {path.name for path in example.iterdir()}
            assert files & {"input.md", "brief.md"}, f"{example.name}: missing its input"
            assert files & {"expected-output.md", "index.html"}, f"{example.name}: missing its expected output"

    def test_relative_links_resolve(self, skill_dir):
        for markdown in skill_dir.rglob("*.md"):
            for raw in LINK_PATTERN.findall(markdown.read_text(encoding="utf-8")):
                target = raw.strip().split("#", 1)[0]
                if not target or "://" in target or target.startswith("mailto:"):
                    continue
                assert (markdown.parent / target).exists(), f"{markdown}: broken link {raw}"


def test_marketplace_lists_every_local_skill():
    manifest = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    assert manifest["name"] and manifest["owner"]["name"]
    local = {
        entry["name"]: entry["source"]
        for entry in manifest["plugins"]
        if isinstance(entry["source"], str)
    }
    assert local.pop("kaamchor-skills") == "./"
    assert local == {path.name: f"./skills/{path.name}" for path in SKILL_DIRS}
    names = [entry["name"] for entry in manifest["plugins"]]
    assert len(names) == len(set(names))
    for entry in manifest["plugins"]:
        assert NAME_PATTERN.match(entry["name"])
        assert entry.get("description")


def test_no_client_example_names_remain():
    retired = "guwahati" + " address"  # the example this repo replaced
    for path in SKILLS.rglob("*"):
        if path.is_file() and path.suffix in {".md", ".html", ".py", ".json"}:
            assert retired not in path.read_text(encoding="utf-8").lower(), path


PPM = SKILLS / "presentation-pair-maker"


def test_check_html_passes_the_worked_example():
    result = subprocess.run(
        [sys.executable, str(PPM / "scripts" / "check_html.py"), str(PPM / "examples" / "riverside-example-hotel" / "index.html")],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "PASS" in result.stdout


def test_check_html_flags_the_unfilled_starter():
    checker = load_module("check_html", PPM / "scripts" / "check_html.py")
    errors = checker.check(PPM / "templates" / "interactive-experience-starter.html")
    assert "Replace all template placeholders before delivery." in errors


def test_check_html_flags_a_bare_page(tmp_path):
    checker = load_module("check_html", PPM / "scripts" / "check_html.py")
    page = tmp_path / "bare.html"
    page.write_text("<html><body><p>hello</p></body></html>", encoding="utf-8")
    errors = checker.check(page)
    assert any("lang" in error for error in errors)
    assert any("viewport" in error for error in errors)


def test_archives_hold_only_skill_files_and_are_reproducible():
    builder = load_module("build_archives", ROOT / "scripts" / "build_archives.py")
    for skill_dir in SKILL_DIRS:
        first, count = builder.build_skill_archive(skill_dir)
        second, _ = builder.build_skill_archive(skill_dir)
        assert first == second
        with ZipFile(io.BytesIO(first)) as archive:
            names = archive.namelist()
            assert archive.testzip() is None
        assert names[0] == f"{skill_dir.name}/"
        assert f"{skill_dir.name}/SKILL.md" in names
        assert all(name.startswith(f"{skill_dir.name}/") for name in names)
        assert not any(part in {"tests", ".github", "__pycache__"} for name in names for part in name.split("/"))
        assert count == len(names) - 1
