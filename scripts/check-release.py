#!/usr/bin/env python3
"""Validate a release tag against the root Cargo package and Keep a Changelog."""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

_NUMBER = r"(?:0|[1-9][0-9]*)"
_PRERELEASE_ID = r"(?:0|[1-9][0-9]*|[0-9A-Za-z-]*[A-Za-z-][0-9A-Za-z-]*)"
_BUILD_ID = r"[0-9A-Za-z-]+"
SEMVER_TAG = re.compile(
    r"^v" + _NUMBER + r"\." + _NUMBER + r"\." + _NUMBER
    + r"(?:-" + _PRERELEASE_ID + r"(?:\." + _PRERELEASE_ID + r")*)?"
    + r"(?:\+" + _BUILD_ID + r"(?:\." + _BUILD_ID + r")*)?$"
)


def is_valid_semver_tag(tag: str) -> bool:
    """Return whether tag is a v-prefixed SemVer 2.0.0 identifier."""
    return SEMVER_TAG.fullmatch(tag) is not None


def has_changelog_section(content: str, version: str) -> bool:
    """Return whether changelog contains a heading for the exact version."""
    heading = re.compile(
        rf"^## \[{re.escape(version)}\](?: - .*)?$", re.MULTILINE
    )
    return heading.search(content) is not None


def fail(message: str) -> int:
    print(f"RELEASE CHECK: FAIL: {message}", file=sys.stderr)
    return 1


def main() -> int:
    if len(sys.argv) != 2:
        return fail("usage: python scripts/check-release.py vMAJOR.MINOR.PATCH[-PRERELEASE]")

    tag = sys.argv[1]
    if not is_valid_semver_tag(tag):
        return fail(f"tag {tag!r} is not a valid v-prefixed SemVer tag")

    root = Path(__file__).resolve().parents[1]
    try:
        metadata = subprocess.run(
            ["cargo", "metadata", "--no-deps", "--format-version", "1"],
            cwd=root,
            check=True,
            capture_output=True,
            text=True,
        )
        data = json.loads(metadata.stdout)
    except (OSError, subprocess.CalledProcessError, json.JSONDecodeError) as exc:
        return fail(f"could not read Cargo metadata: {exc}")

    manifest = (root / "Cargo.toml").resolve()
    packages = [
        package for package in data.get("packages", [])
        if Path(package.get("manifest_path", "")).resolve() == manifest
    ]
    if len(packages) != 1:
        return fail("expected exactly one root package in Cargo metadata")

    package = packages[0]
    version = package["version"]
    tag_version = tag[1:]
    if version != tag_version:
        return fail(
            f"tag version {tag_version} does not match "
            f"{package['name']} version {version} in Cargo.toml"
        )

    changelog = root / "CHANGELOG.md"
    if not changelog.is_file():
        return fail("CHANGELOG.md is missing")
    content = changelog.read_text(encoding="utf-8")
    if not has_changelog_section(content, version):
        return fail(f"CHANGELOG.md has no section for [{version}]")
    if not re.search(r"^## \[Unreleased\]$", content, re.MULTILINE):
        return fail("CHANGELOG.md must retain an [Unreleased] section")

    print(f"RELEASE CHECK: PASS: {package['name']} {version} matches {tag}")
    print("CHANGELOG CHECK: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
