#!/usr/bin/env python3
"""Validate a release tag against the root Cargo package and Keep a Changelog."""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path


def fail(message: str) -> int:
    print(f"RELEASE CHECK: FAIL: {message}", file=sys.stderr)
    return 1


def main() -> int:
    if len(sys.argv) != 2:
        return fail("usage: python scripts/check-release.py vMAJOR.MINOR.PATCH[-PRERELEASE]")

    tag = sys.argv[1]
    semver = re.compile(
        r"^v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)"
        r"(?:-([0-9A-Za-z.-]+))?(?:\+([0-9A-Za-z.-]+))?$"
    )
    match = semver.fullmatch(tag)
    if not match:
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
    heading = re.compile(rf"^## \[{re.escape(version)}\](?: - .*)?$", re.MULTILINE)
    if not heading.search(content):
        return fail(f"CHANGELOG.md has no section for [{version}]")
    if not re.search(r"^## \[Unreleased\]$", content, re.MULTILINE):
        return fail("CHANGELOG.md must retain an [Unreleased] section")

    print(f"RELEASE CHECK: PASS: {package['name']} {version} matches {tag}")
    print("CHANGELOG CHECK: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
