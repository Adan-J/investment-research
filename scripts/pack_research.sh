#!/bin/bash
# Pack the requested role's current investment-research workspace.
set -e
root="$(cd "$(dirname "$0")/.." && pwd)"
usage='USAGE: pack_research.sh [--chatgpt|--assist]'
[[ $# -le 1 ]] || { echo "$usage" >&2; exit 2; }
case "${1:---chatgpt}" in
    --chatgpt) role=chatgpt ;;
    --assist) role=assist ;;
    *) echo "$usage" >&2; exit 2 ;;
esac
# Before the initial publication there is no upstream. After publication,
# use normal Git fast-forward; unresolved divergence is handled by the owner/AI.
if git -C "$root" rev-parse --verify --quiet '@{upstream}' >/dev/null; then
    git -C "$root" pull --ff-only
fi
outdir="$HOME/xx/quant_course/research-output-temp"
mkdir -p "$outdir"
output="$outdir/investment-research-$role-$(date '+%m%d-%H%M').zip"
python3 - "$root" "$output" "$role" <<'PY'
import os
import stat
import sys
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root, output = map(Path, sys.argv[1:3])
role = sys.argv[3]
with ZipFile(output, 'w', compression=ZIP_DEFLATED) as archive:
    def add(path):
        if path.name == '.git':
            return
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
                    add(child)
    if role == 'assist':
        add(root)
    else:
        add(root / 'RESEARCH_WORK.md')
        add(root / 'RESEARCH_EXECUTION.md')
        add(root / 'chatgpt-rd')
        add(root / 'shared')
        add(root / '.agents/skills/rd-research-io/scripts/research_io.py')
print(f'INVESTMENT RESEARCH ZIP ({role}): {output}')
PY
