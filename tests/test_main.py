import unittest, subprocess, sys, json, tempfile
from pathlib import Path
from main import analyze

class Tests(unittest.TestCase):
    def test_partial(self):
        self.assertEqual(analyze({'required': [{'lot': 'a', 'quantity': 10}], 'offered': [{'lot': 'a', 'quantity': 5}]})['coverage'],0.5)
    def test_excess(self):
        self.assertEqual(analyze({'required': [{'lot': 'a', 'quantity': 2}], 'offered': [{'lot': 'a', 'quantity': 7}]})['covered_units'],2)
    def test_uncovered(self):
        self.assertEqual(analyze({'required': [{'lot': 'a', 'quantity': 2}], 'offered': []})['coverage'],0)
    def test_empty(self):
        self.assertEqual(analyze({'required': [], 'offered': []})['coverage'],None)
    def test_unknown(self):
        with self.assertRaises(ValueError): analyze({'required': [], 'offered': [{'lot': 'a', 'quantity': 1}]})
    def test_duplicate(self):
        with self.assertRaises(ValueError): analyze({'required': [{'lot': 'a', 'quantity': 1}, {'lot': 'a', 'quantity': 1}], 'offered': []})
    def test_zero(self):
        with self.assertRaises(ValueError): analyze({'required': [{'lot': 'a', 'quantity': 0}], 'offered': []})
    def test_negative(self):
        with self.assertRaises(ValueError): analyze({'required': [{'lot': 'a', 'quantity': 1}], 'offered': [{'lot': 'a', 'quantity': -1}]})
    def test_cli_demo(self):
        r=subprocess.run([sys.executable,'main.py','examples/input.json'],capture_output=True,text=True)
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout),json.loads(Path('examples/output.json').read_text()))
    def test_cli_bad_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            f=Path(tmp)/'bad.json'; f.write_text('{')
            r=subprocess.run([sys.executable,'main.py',str(f)],capture_output=True,text=True)
            self.assertEqual(r.returncode,2)
            self.assertEqual(r.stdout,'')
