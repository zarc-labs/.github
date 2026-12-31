#!/bin/bash
# Adjudicate a merge-loss scan. For every path a merge dropped silently, test whether ANY commit
# deliberately deleted it. "0 deletion commits" plus "present in a parent tree" plus "absent from every
# live tip" means content vanished with no recorded decision -- which is what a release is built from.
# Usage: bash merge-loss-adjudicate.sh <repo-dir> <scan-findings-file> <out-file>
set -uo pipefail
repo="$1"; findings="$2"; out="$3"
cd "$repo" || { echo "no repo $repo" > "$out"; exit 1; }
tmpd=$(mktemp -d); trap 'rm -rf "$tmpd"' EXIT

git ls-tree -r --name-only origin/main > "$tmpd/live" 2>/dev/null
git ls-tree -r --name-only origin/pre-main >> "$tmpd/live" 2>/dev/null
sort -u "$tmpd/live" -o "$tmpd/live"

merges=$(grep '^## ' "$findings" | awk '{print $2}' | sort -u)
{
  echo "# adjudication at $(date -u +%Y-%m-%dT%H:%M:%SZ) in $(basename "$repo")"
  echo "# merges_to_check=$(echo "$merges" | wc -l)"
} > "$out"

: > "$tmpd/dropped"
for m in $merges; do
  np=$(git cat-file -p "$m" | grep -c '^parent')
  git ls-tree -r --name-only "$m" > "$tmpd/res"
  p=1
  while [ "$p" -le "$np" ]; do
    git ls-tree -r --name-only "${m}^${p}" 2>/dev/null | comm -23 - "$tmpd/res" | comm -23 - "$tmpd/live" >> "$tmpd/dropped"
    p=$((p+1))
  done
done
sort -u "$tmpd/dropped" -o "$tmpd/dropped"
echo "# unique_dropped_paths=$(wc -l < "$tmpd/dropped")" >> "$out"

silent=0; recorded=0
while read -r f; do
  dels=$(git log --all --full-history --oneline --diff-filter=D -- "$f" | wc -l)
  adds=$(git log --all --full-history --oneline --diff-filter=A -- "$f" | wc -l)
  if [ "$dels" -eq 0 ]; then
    silent=$((silent+1)); echo "SILENT add=$adds $f" >> "$out"
  else
    recorded=$((recorded+1))
  fi
done < "$tmpd/dropped"
echo "# summary silent=$silent recorded_deletion=$recorded at $(date -u +%H:%M:%SZ)" >> "$out"
