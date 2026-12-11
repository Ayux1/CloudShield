import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class IntegrityTests(unittest.TestCase):
    def test_baseline_and_changes(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder, "data")
            root.mkdir()
            manifest = root.parent / "baseline.json"
            def run(mode):
                return subprocess.run([sys.executable, str(Path(__file__).with_name("cloudshield.py")), mode, root, manifest], capture_output=True, text=True)
            (root / "edited").write_text("v1")
            (root / "gone").touch()
            self.assertEqual(run("baseline").returncode, 0)
            self.assertEqual(run("baseline").returncode, 2)
            self.assertEqual(run("check").returncode, 0)
            (root / "edited").write_text("v2")
            (root / "gone").unlink()
            (root / "new").touch()
            result = run("check")
            self.assertEqual(result.returncode, 1)
            self.assertEqual(json.loads(result.stdout), {"added": ["new"], "removed": ["gone"], "modified": ["edited"]})
