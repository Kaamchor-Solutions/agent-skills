#!/usr/bin/env python3
"""Check basic structure and accessibility hooks in a self-contained HTML companion."""
from __future__ import annotations

import argparse
from html.parser import HTMLParser
from pathlib import Path
import re
import sys


class PageInspection(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tags: list[tuple[str, dict[str, str | None]]] = []
        self.text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.tags.append((tag.lower(), dict(attrs)))

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)

    def handle_data(self, data: str) -> None:
        self.text.append(data)


def check(path: Path) -> list[str]:
    errors: list[str] = []
    if not path.is_file():
        return [f"File not found: {path}"]
    source = path.read_text(encoding="utf-8")
    parser = PageInspection()
    try:
        parser.feed(source)
        parser.close()
    except Exception as exc:  # HTMLParser is permissive; surface unexpected parser errors.
        errors.append(f"Could not parse HTML: {exc}")

    tags = parser.tags
    tag_names = [tag for tag, _ in tags]
    html_attrs = next((attrs for tag, attrs in tags if tag == "html"), {})
    if not html_attrs.get("lang"):
        errors.append("Add a lang attribute to <html>.")
    if "<meta name=\"viewport\"" not in source.lower() and "<meta name='viewport'" not in source.lower():
        errors.append("Add a viewport meta tag for mobile layouts.")
    if not any(tag == "title" for tag in tag_names):
        errors.append("Add a descriptive <title>.")
    if not any(tag in {"main", "nav", "header", "footer"} for tag in tag_names):
        errors.append("Use semantic page landmarks such as <main>, <nav>, <header> or <footer>.")
    if "focus-visible" not in source.lower():
        errors.append("Add a visible keyboard focus style (for example :focus-visible).")
    if "prefers-reduced-motion" not in source.lower():
        errors.append("Respect the prefers-reduced-motion media feature.")
    if not any(tag == "button" for tag in tag_names):
        errors.append("Use a native <button> for at least one interactive action.")
    if "<dialog" not in source.lower() and "aria-modal=\"true\"" not in source.lower():
        errors.append("Use an accessible dialog or a clearly labelled modal pattern for expanded explainers.")
    if re.search(r"<(script|link)[^>]+(?:src|href)=[\"']https?://", source, re.IGNORECASE):
        errors.append("Remove remote scripts/styles to keep the companion self-contained.")
    if "{{" in source or "}}" in source:
        errors.append("Replace all template placeholders before delivery.")
    if not re.search(r"<h1\b", source, re.IGNORECASE):
        errors.append("Add one clear page-level <h1>.")
    if not re.search(r"<meta\s+name=[\"']description[\"']", source, re.IGNORECASE):
        errors.append("Add a concise meta description.")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("html_file", type=Path, help="Path to the finished HTML file")
    args = ap.parse_args()
    errors = check(args.html_file)
    if errors:
        print("HTML companion checks: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"HTML companion checks: PASS ({args.html_file})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
