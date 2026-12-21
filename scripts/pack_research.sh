#!/bin/bash
# Pack the current ResearchDesk workspace, including uncommitted research assets.
set -e
root="$(cd "$(dirname "$0")/.." && pwd)"
outdir='/Users/jim/xx/quant_course/research-output-temp'
mkdir -p "$outdir"
output="$outdir/research-desk-$(date '+%m%d-%H%M').zip"
python3 - "$root" "$output" <<'PY'
import os
import stat
import sys
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root, output = map(Path, sys.argv[1:])

with ZipFile(output, 'w', compression=ZIP_DEFLATED) as archive:
    def add(path):
        name = path.relative_to(root.parent).as_posix()
        if path.is_symlink():
            entry = ZipInfo(name)
            entry.create_system = 3
            entry.external_attr = (stat.S_IFLNK | 0o777) << 16
            archive.writestr(entry, os.readlink(path))
        else:
            archive.write(path, name)
            if path.is_dir():
                for child in sorted(path.iterdir()):
                    if child != root / '.git':
                        add(child)
    add(root)
print(f'RESEARCHDESK ZIP: {output}')
PY
