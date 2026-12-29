"""Unit tests for release tag and changelog validation."""
import importlib.util
import unittest
from pathlib import Path

# The production script uses a hyphenated filename for direct CLI execution.
# Load it by path so unittest discovery works consistently on every platform.
_SPEC = importlib.util.spec_from_file_location(
    "check_release", Path(__file__).with_name("check-release.py")
)
if _SPEC is None or _SPEC.loader is None:
    raise ImportError("could not load scripts/check-release.py")
_MODULE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MODULE)
has_changelog_section = _MODULE.has_changelog_section
is_valid_semver_tag = _MODULE.is_valid_semver_tag


class ReleaseTagTests(unittest.TestCase):
    def test_accepts_plain_semver_tag(self):
        self.assertTrue(is_valid_semver_tag("v1.2.3"))

    def test_accepts_prerelease_and_build_metadata(self):
        self.assertTrue(is_valid_semver_tag("v1.2.3-rc.1+build.5"))

    def test_rejects_missing_prefix_or_component(self):
        for tag in ("1.2.3", "v1.2", "v1.2.3.4"):
            with self.subTest(tag=tag):
                self.assertFalse(is_valid_semver_tag(tag))

    def test_rejects_leading_zero_numeric_components(self):
        self.assertFalse(is_valid_semver_tag("v01.2.3"))

    def test_rejects_leading_zero_numeric_prerelease(self):
        self.assertFalse(is_valid_semver_tag("v1.2.3-rc.01"))

    def test_rejects_empty_prerelease_identifier(self):
        self.assertFalse(is_valid_semver_tag("v1.2.3-alpha..1"))


class ChangelogTests(unittest.TestCase):
    def test_matches_exact_version_heading(self):
        self.assertTrue(has_changelog_section(
            "# Changelog\n\n## [Unreleased]\n\n## [1.2.3] - 2026-12-29\n",
            "1.2.3",
        ))

    def test_does_not_match_prefix_or_other_version(self):
        self.assertFalse(has_changelog_section("## [1.2.30]\n", "1.2.3"))


if __name__ == "__main__":
    unittest.main()
