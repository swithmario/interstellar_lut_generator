"""The demo must not leave its fixture images and cube inside the checkout."""

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "examples" / "generate_demo.py"


def run(*args):
    return subprocess.run([sys.executable, str(SCRIPT), *args], cwd=ROOT,
                          capture_output=True, text=True)


class DemoOutputTests(unittest.TestCase):
    def test_output_dir_is_required(self):
        result = run()
        self.assertEqual(result.returncode, 2)
        self.assertIn("--output-dir", result.stderr)
        self.assertFalse((ROOT / "examples" / "output").exists())

    def test_output_dir_inside_checkout_is_refused(self):
        for inside in ("examples/output", ".", "docs/scrap"):
            result = run("--output-dir", inside)
            self.assertNotEqual(result.returncode, 0, inside)
            self.assertIn("outside the repository", result.stderr, inside)
        self.assertFalse((ROOT / "examples" / "output").exists())
        self.assertFalse((ROOT / "docs" / "scrap").exists())


if __name__ == "__main__":
    unittest.main()
