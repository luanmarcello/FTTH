import json
import subprocess
import sys
import unittest
from pathlib import Path

class CLITests(unittest.TestCase):
    def test_demo(self):
        root = Path(__file__).resolve().parents[1]
        result = subprocess.run([sys.executable,"-m","ftth_toolkit.cli","examples/demo.json"],
                                cwd=root,capture_output=True,text=True,check=True)
        data=json.loads(result.stdout)
        self.assertEqual(data["productivity"]["total"],"2.00")
        self.assertEqual(data["roster"]["active"],2)
        self.assertEqual(data["route"]["route"],["S01","S03","S04"])
    def test_missing_file_exits_cleanly(self):
        result=subprocess.run([sys.executable,"-m","ftth_toolkit.cli","missing.json"],
                              capture_output=True,text=True)
        self.assertEqual(result.returncode,2)
        self.assertIn("Invalid input",result.stderr)
