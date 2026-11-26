import io
import json
import os
import shutil
import tempfile
import unittest
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path

from textfile_jaccard_scorer import main


class TestCLI(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = Path(tempfile.mkdtemp())
        self.file_a = self.tmp_dir / "a.txt"
        self.file_b = self.tmp_dir / "b.txt"
        self.file_a.write_text("Hello world hello", encoding="utf-8")
        self.file_b.write_text("hello there", encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.tmp_dir)

    def run_cli(self, args):
        f = io.StringIO()
        with redirect_stdout(f), redirect_stderr(f):
            try:
                main(args)
            except SystemExit as e:
                # argparse may call sys.exit; capture exit code
                return e.code, f.getvalue()
        return 0, f.getvalue()

    def test_basic(self):
        code, out = self.run_cli([str(self.file_a), str(self.file_b)])
        self.assertEqual(code, 0)
        self.assertIn("Score: 0.3333", out)
        self.assertIn("Tokens A: 2", out)
        self.assertIn("Tokens B: 2", out)
        self.assertIn("Intersection: 1", out)
        self.assertIn("Union: 3", out)

    def test_case_sensitive(self):
        code, out = self.run_cli([str(self.file_a), str(self.file_b), "--case-sensitive"])
        self.assertEqual(code, 0)
        self.assertIn("Score: 0.2500", out)

    def test_min_length(self):
        code, out = self.run_cli([str(self.file_a), str(self.file_b), "--min-length", "5"])
        self.assertEqual(code, 0)
        self.assertIn("Score: 0.3333", out)

    def test_stop_words(self):
        stop_file = self.tmp_dir / "stop.txt"
        stop_file.write_text("hello", encoding="utf-8")
        code, out = self.run_cli([str(self.file_a), str(self.file_b), "--stop-words", str(stop_file)])
        self.assertEqual(code, 0)
        self.assertIn("Score: 0.0000", out)
        self.assertIn("Tokens A: 1", out)
        self.assertIn("Tokens B: 1", out)

    def test_output_json(self):
        out_file = self.tmp_dir / "report.json"
        code, out = self.run_cli([str(self.file_a), str(self.file_b), "--output", str(out_file)])
        self.assertEqual(code, 0)
        self.assertTrue(out_file.exists())
        data = json.loads(out_file.read_text(encoding="utf-8"))
        self.assertAlmostEqual(data["score"], 1/3, places=6)
        self.assertEqual(data["tokens_a"], 2)
        self.assertEqual(data["tokens_b"], 2)
        self.assertEqual(data["intersection"], 1)
        self.assertEqual(data["union"], 3)

if __name__ == "__main__":
    unittest.main()
