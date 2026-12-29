"""Unit tests for release tag and changelog validation."""
import unittest

from check_release import has_changelog_section, is_valid_semver_tag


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
