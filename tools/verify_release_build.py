"""Release-build regressions: python tools/verify_release_build.py.

Builds the runtime staging tree with a stand-in compiler (the real mpy-cross
only exists in the release workflow) and checks what ends up on the device.
"""
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools import build_runtime
from updater import github_release


def fake_compile(source, output):
    shutil.copyfile(source, output)


class ReleaseBuildTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        cls.report = build_runtime.build_staging(
            ROOT, cls.tmp / "fs-user", "v9.9.9", compile_file=fake_compile)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_scale_integration_ships_compiled(self):
        for name in ("api/scale_events.mpy", "api/generic_http_api.mpy"):
            self.assertIn(name, self.report.files)

    def test_required_files_and_exclusions(self):
        files = set(self.report.files)
        self.assertIn("config.py.example", files)
        self.assertIn("main.py", files)
        self.assertNotIn("config.py", files)
        for name in files:
            self.assertFalse(name.endswith(".md"), name)
            self.assertFalse(name.startswith(("docs/", "tools/", ".github/", "firmware/")), name)
            self.assertFalse(name.startswith("storage/scale_events/"), name)

    def test_version_file_written(self):
        text = (self.tmp / "fs-user" / build_runtime.VERSION_FILE).read_text()
        self.assertEqual(text.strip(), "v9.9.9")

    def test_updater_points_at_this_repository(self):
        # Devices update from the repository that publishes the release.
        self.assertEqual(github_release.REPO_OWNER, "CaptainCookLP")
        self.assertEqual(github_release.REPO_NAME, "UltimateHomebrewingScale")

    def test_release_workflow_has_no_hardcoded_repository(self):
        text = (ROOT / ".github/workflows/release.yml").read_text()
        self.assertNotIn("bnbbrewers", text)
        self.assertRegex(text, r"needs: test")
        self.assertIn("GITHUB_REPOSITORY", text)

    def test_ci_runs_every_verify_suite(self):
        text = (ROOT / ".github/workflows/ci.yml").read_text()
        self.assertIn("tools/verify_*.py", text)
        self.assertTrue(list((ROOT / "tools").glob("verify_*.py")))


if __name__ == "__main__":
    unittest.main(verbosity=2)
