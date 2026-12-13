# SPDX-License-Identifier: MIT
"""Replay from clean temporary directories. Only run on trusted source."""
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
groups = {'orientation': ['Fold', 'BuilderCheck', 'critic_check', 'slacks'],
          'sampling': ['Sampling'],
          'round-three': ['round_pair', 'matrix_round'],
          'four-level': ['Multi-check'],
          'power-kernel': ['MultiCriticCheck']}
checks = 0
for directory in [*groups, 'review']:
    base = root/directory
    files = set()
    for row in (base/'SHA256SUMS').read_text().splitlines():
        h, key = row.split('  ',1)
        if Path(key).name != key or key in files:
            raise ValueError(key)
        files.add(key)
        if hashlib.sha256((base/key).read_bytes()).hexdigest() != h:
            raise ValueError('Changed file: '+key)
        checks += 1
    if files != {p.name for p in base.iterdir() if p.is_file() and p.name != 'SHA256SUMS'}:
        raise ValueError('Inventory mismatch: '+directory)
print('Verified', checks, 'file digests.',flush=True)
with tempfile.TemporaryDirectory() as tmp:
    for group, scripts in groups.items():
        dest = Path(tmp)/group
        shutil.copytree(root/group,dest)
        for stem in scripts:
            proc = subprocess.run([sys.executable,stem+'.py'],cwd=dest,
                    env=dict(os.environ,MPLBACKEND='Agg'),capture_output=True,text=True)
            if proc.returncode:
                raise RuntimeError(proc.stdout+proc.stderr)
            if not proc.stdout.strip():
                raise RuntimeError('Empty output: '+stem)
            output = {'Fold':'checks','matrix_round':'matrix-receipt','round_pair':'receipt'}.get(stem,stem)
            status = 'same output' if proc.stdout==(dest/(output+'.txt')).read_text() else 'output differs'
            print(group,stem,'checks passed,',status,flush=True)
            if status == 'output differs':
                print(proc.stdout)
                if '--strict' in sys.argv:
                    raise ValueError('Output mismatch: '+stem)
print('Finished Python checks only. No Lean or manifold proof is inferred.')
