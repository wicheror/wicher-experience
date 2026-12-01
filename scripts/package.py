#!/usr/bin/env python3
"""Create a deployment archive and a separate editable source archive."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import subprocess
import sys

root=Path(__file__).resolve().parents[1]
subprocess.run([sys.executable,str(root/'scripts/check.py')],check=True)
out=root/'packages';out.mkdir(exist_ok=True)
deploy=out/'wicher-experience-do-wgrania.zip'
with ZipFile(deploy,'w',ZIP_DEFLATED) as z:
    for path in sorted((root/'dist').rglob('*')):
        if path.is_file():z.write(path,path.relative_to(root/'dist'))
source=out/'wicher-experience-zrodla.zip'
with ZipFile(source,'w',ZIP_DEFLATED) as z:
    for folder in ['content','scripts','src']:
        for path in sorted((root/folder).rglob('*')):
            if path.is_file() and '__pycache__' not in path.parts:z.write(path,Path('wicher-experience')/path.relative_to(root))
    for name in ['README.md','SOURCES.md']:
        if (root/name).is_file():
            z.write(root/name,Path('wicher-experience')/name)
for p in [deploy,source]:print(f'{p} ({p.stat().st_size/1024:.0f} KiB)')
