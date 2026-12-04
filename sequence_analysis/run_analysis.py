#!/usr/bin/env python3
"""Execute the checked sequence notebook's scientific cells without a browser.

Only the frozen human/pig ADA2 dataset is supported. No model API is called.
"""
from __future__ import annotations
import argparse
import ast
import contextlib
import hashlib
import importlib.metadata
import io
import json
import os
from pathlib import Path
import shutil
import sys
import traceback

HERE = Path(__file__).resolve().parent
NOTEBOOK = HERE / 'Sequence_Complete_English.ipynb'
CELL_IDS = ['ada2-week2-' + s for s in ['01','03','05','06','08','10','12','14','16','17','20']]

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def prepare(notebook, inputs):
    spec = json.loads((HERE / 'execution_spec.json').read_text())
    cells = {c.get('id'): ''.join(c['source']) for c in notebook['cells'] if c['cell_type'] == 'code'}
    for ident in CELL_IDS:
        if ident not in cells or hashlib.sha256(cells[ident].encode()).hexdigest() != spec['cell_sha256'][ident]:
            raise ValueError(f'Scientific cell changed: {ident}. Review and update execution_spec.json before execution.')
    for name, expected in spec['input_sha256'].items():
        path = inputs / name
        if not path.is_file() or digest(path) != expected:
            raise ValueError(f'Frozen input missing or changed: {name}. Restore the checked reference inputs.')
    for package, expected in spec['required_versions'].items():
        actual = importlib.metadata.version(package)
        if actual != expected:
            raise ValueError(f'{package} must be {expected}; found {actual}. Install requirements.txt in a fresh environment.')
    return cells, spec

class Headless(ast.NodeTransformer):
    def visit_Call(self, node):
        node = self.generic_visit(node)
        if isinstance(node.func, ast.Attribute) and node.func.attr == 'show':
            return ast.copy_location(ast.Constant(None), node)
        return node

def source_for(ident, source):
    source = '\n'.join(l for l in source.splitlines() if not l.lstrip().startswith('%pip'))
    if ident.endswith('-03'):
        source = '\n'.join(l for l in source.splitlines() if not l.startswith(('PAYLOAD =', 'with zipfile.ZipFile(io.BytesIO')))
    if ident.endswith('-01'):
        source = source.replace("Path('/content/ADA2_week2')", 'Path(AGENT_OUTPUT)')
    if ident.endswith('-20'):
        source = source[:source.index("(OUT/'README.txt')")]
    return ast.fix_missing_locations(Headless().visit(ast.parse(source)))

def compare_tables(output):
    import pandas as pd
    from pandas.testing import assert_frame_equal
    names = []
    for baseline in sorted((HERE / 'evidence/tables').glob('*.csv')):
        actual = output / 'tables' / baseline.name
        assert_frame_equal(pd.read_csv(actual), pd.read_csv(baseline), check_dtype=False,
                           check_exact=False, rtol=1e-6, atol=1e-8)
        names.append(baseline.name)
    expected = json.loads((HERE / 'evidence/summary.json').read_text())
    actual = json.loads((output / 'summary.json').read_text())
    if actual != expected:
        raise ValueError('Recomputed summary differs from the archived baseline; review before using evidence.')
    return names

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True, help='New directory; existing paths are never overwritten')
    parser.add_argument('--inputs', type=Path, default=HERE / 'evidence/inputs', help='Frozen inputs with matching checksums')
    args = parser.parse_args(argv)
    output = args.output.expanduser().resolve()
    try:
        if sys.flags.optimize:
            raise ValueError('Run without -O: the scientific QC assertions must remain enabled.')
        if output.exists():
            raise ValueError(f'Output already exists: {output}. Use a new run directory.')
        if output.is_relative_to(HERE / 'evidence'):
            raise ValueError('Do not write runs inside the archived evidence directory.')
        notebook = json.loads(NOTEBOOK.read_text())
        cells, spec = prepare(notebook, args.inputs.expanduser().resolve())
        output.mkdir(parents=True, exist_ok=False)
    except Exception as exc:
        print(json.dumps({'status':'preflight_failed','error':str(exc)}), file=sys.stderr)
        return 2
    status = {'status':'running','output':str(output),'execution_mode':'headless notebook replay',
              'notebook_sha256':digest(NOTEBOOK),'cell_sha256':spec['cell_sha256'],
              'input_sha256':spec['input_sha256'],'scientific_baseline_date':'2026-11-09'}
    def save_status():
        (output / 'run_status.json').write_text(json.dumps(status, indent=2))
    save_status()
    os.environ['MPLBACKEND'] = 'Agg'
    os.environ['MPLCONFIGDIR'] = str(output / '.matplotlib')
    namespace = {'__name__':'__main__','AGENT_OUTPUT':str(output)}
    try:
        with (output / 'execution.log').open('w') as log, contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
            for ident in CELL_IDS:
                status['current_cell'] = ident
                save_status()
                print('Executing', ident, flush=True)
                if ident.endswith('-03'):
                    for name in spec['input_sha256']:
                        shutil.copyfile(args.inputs.expanduser().resolve()/name, output/'inputs'/name)
                exec(compile(source_for(ident, cells[ident]), ident, 'exec'), namespace)
                if ident.endswith('-01'):
                    namespace['display'] = lambda *a, **k: None
                    namespace['RUN']['runtime'] = 'headless Python CLI'
            status['regression_tables'] = compare_tables(output)
        shutil.rmtree(output / '.matplotlib', ignore_errors=True)
        (output/'README.txt').write_text('Fresh headless replay of the frozen ADA2 analysis. See run_metadata.json for this run date and environment. Scientific baseline: 9 November 2026. No LLM calls or new biological validation.\n')
        status.update(status='completed', baseline_summary_match=True)
        save_status()
        checks = {str(p.relative_to(output)):digest(p) for p in output.rglob('*') if p.is_file() and p.name!='output_checksums.json'}
        (output/'output_checksums.json').write_text(json.dumps(checks,indent=2))
        print(json.dumps({'status':'completed','output':str(output),'summary':str(output/'summary.json'),'tables_checked':len(status['regression_tables'])}))
        return 0
    except Exception as exc:
        status.update(status='failed',error=f'{type(exc).__name__}: {exc}')
        save_status()
        with (output/'execution.log').open('a') as log:
            traceback.print_exc(file=log)
        print(json.dumps({'status':'failed','output':str(output),'error':status['error']}),file=sys.stderr)
        return 1

if __name__ == '__main__':
    raise SystemExit(main())
