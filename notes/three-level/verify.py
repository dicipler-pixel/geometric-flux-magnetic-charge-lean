# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Jeromie Beasley
"""Reproduce the record and reject altered inputs in a temporary folder."""
from pathlib import Path
from subprocess import run
import sys,tempfile
root=Path(__file__).resolve().parent
scripts=['equator.py','matrices.py']
def execute(path):
    return run([sys.executable,'-I',str(path)],capture_output=True,text=True,timeout=120)
record=''
for script in scripts:
    step=execute(root/script)
    if step.returncode!=0 or not step.stdout:
        raise SystemExit(step.stderr or 'empty result')
    record+=step.stdout
if record!=(root/'receipt.txt').read_text():
    raise SystemExit('receipt mismatch')
with tempfile.TemporaryDirectory() as d:
    for script,original,replacement,reason in [
        ('equator.py','(0,4,0)','(0,3,0)','equal angular metric failed'),
        ('matrices.py','expected=(1-t)','expected=(t-1)','optimal location')]:
        source=(root/script).read_text()
        if source.count(original)!=1:
            raise SystemExit('mutation target changed')
        path=Path(d)/script
        path.write_text(source.replace(original,replacement))
        bad=execute(path)
        if bad.returncode==0 or 'ValueError: '+reason not in bad.stderr:
            raise SystemExit('missing intended rejection '+reason)
        print('Rejected:',reason)
print('PASS: reproduced',len(record.splitlines()),'lines and rejected 2 mutations')
