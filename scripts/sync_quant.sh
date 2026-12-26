#!/bin/bash
# Owner-operated Mac -> Ubuntu Codex RD workspace sync; never deploys Quant.
# 这个脚本会在 research prod 进行rollout的最后被调用。
set -euo pipefail

if [[ $# -gt 1 ]]; then
    echo 'USAGE: sync_quant.sh [existing-Quant-source.zip]' >&2
    exit 2
fi
if [[ $# -eq 1 ]]; then
    archive="$1"
else
    root="$(cd "$(dirname "$0")/../.." && pwd)"
    result="$(bash "$root/quant/quant-infra/scripts/ops/quant_ops.sh" --zip)"
    printf '%s\n' "$result"
    archive="$(printf '%s\n' "$result" | sed -n 's/^SOURCE ZIP CREATED: //p')"
fi
[[ -f "$archive" ]] || { echo 'Quant source ZIP not found' >&2; exit 1; }

# Only the existing management SSH account operates this reference.
remote_work="$(ssh research1 'mktemp -d /srv/quant_remote_ops/investment-source.XXXXXX')"
printf 'REMOTE STAGING: %s\n' "$remote_work"
scp "$archive" "research1:$remote_work/quant.zip"
ssh research1 bash -s -- "$remote_work" <<'REMOTE'
set -euo pipefail
stage="$1"
dest=/srv/investment-research/quant-reference
# The owner prepares this directory once; do not create or redirect it here.
test -d "$dest"
unzip -q "$stage/quant.zip" -d "$stage"
# Update only the source reference, removing files absent from the new snapshot.
# The owner maintains write permission; Codex consumes the reference read-only.
rsync -a --delete --chmod=u+rwX,go+rX,go-w "$stage/quant/" "$dest/"
echo "QUANT SOURCE REFERENCE UPDATED: $dest"
cat "$dest/GIT_STATUS.txt"
rm -rf -- "$stage"
REMOTE

# Publish the owner's local research changes before refreshing the remote worktree.
research_repo="$(cd "$(dirname "$0")/.." && pwd)"
git -C "$research_repo" add -A
if ! git -C "$research_repo" diff --cached --quiet; then
    git -C "$research_repo" commit -m "同步 InvestmentResearch 工作区"
fi
git -C "$research_repo" push origin main

# Refresh the research repository using its own Git account and worktree.
ssh research1-codex 'cd /srv/investment-research/investment-research && git pull --ff-only && git log -1 --oneline'
echo "CODEX RD WORKSPACE UPDATED"
