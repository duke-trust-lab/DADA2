"""Safety and input-contract checks; full numerical replay is a separate smoke test."""
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('sequence_runner', HERE/'run_analysis.py')
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)

class RunnerContract(unittest.TestCase):
    def test_existing_directory_is_not_modified(self):
        with tempfile.TemporaryDirectory() as tmp:
            sentinel = Path(tmp)/'keep.txt';sentinel.write_text('keep')
            proc = subprocess.run([sys.executable,str(HERE/'run_analysis.py'),'--output',tmp],capture_output=True,text=True)
            self.assertEqual(proc.returncode,2)
            self.assertEqual(json.loads(proc.stderr)['status'],'preflight_failed')
            self.assertEqual(sentinel.read_text(),'keep')
            self.assertEqual(list(Path(tmp).iterdir()),[sentinel])

    def test_missing_inputs_fail_before_output_creation(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)/'new'
            proc = subprocess.run([sys.executable,str(HERE/'run_analysis.py'),'--inputs',tmp,'--output',str(out)],capture_output=True,text=True)
            self.assertEqual(proc.returncode,2)
            self.assertIn('Frozen input',json.loads(proc.stderr)['error'])
            self.assertFalse(out.exists())

    def test_changed_scientific_cell_is_rejected(self):
        nb = json.loads(runner.NOTEBOOK.read_text())
        cell = next(c for c in nb['cells'] if c.get('id')==runner.CELL_IDS[0])
        cell['source'].append('\nprint("edited")\n')
        with self.assertRaisesRegex(ValueError,'Scientific cell changed'):
            runner.prepare(nb,HERE/'evidence/inputs')

    def test_optimized_python_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/'new'
            p=subprocess.run([sys.executable,'-O',str(HERE/'run_analysis.py'),'--output',str(out)],capture_output=True,text=True)
            self.assertEqual(p.returncode,2)
            self.assertFalse(out.exists())

if __name__=='__main__':unittest.main()
