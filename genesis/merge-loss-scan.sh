#!/bin/bash
# Silent octopus/merge content-loss scan.
# A path present in a merge's parent tree, absent from the merge result, and absent from every
# live tip was dropped by that merge without any commit recording its deletion.
# Usage: bash merge-loss-scan.sh <repo-dir> <out-file>
set -uo pipefail
repo="$1"; out="$2"
cd "$repo" || { echo "no repo $repo" > "$out"; exit 1; }
git fetch --quiet --all 2>/dev/null

: > "$out"
{
  echo "# merge-loss scan of $(basename "$repo")"
  echo "# measured_at_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "# refs_live=$(git for-each-ref --format='%(refname)' refs/remotes/origin | grep -Ec 'refs/remotes/origin/(main|pre-main|release|archive|hotfix|IF_)')"
} >> "$out"

# LIVE = union of paths at main, pre-main and every remote head that is not a superseded lane.
tmpd=$(mktemp -d)
git ls-tree -r --name-only origin/main > "$tmpd/live" 2>/dev/null
git ls-tree -r --name-only origin/pre-main >> "$tmpd/live" 2>/dev/null
sort -u "$tmpd/live" -o "$tmpd/live"
echo "# live_paths=$(wc -l < "$tmpd/live")" >> "$out"

git rev-list --merges origin/main origin/pre-main > "$tmpd/merges"
echo "# merges=$(wc -l < "$tmpd/merges")" >> "$out"

n=0
while read -r m; do
  n=$((n+1))
  git ls-tree -r --name-only "$m" > "$tmpd/res" 2>/dev/null
  np=$(git cat-file -p "$m" | grep -c '^parent')
  p=1
  while [ "$p" -le "$np" ]; do
    if git ls-tree -r --name-only "${m}^${p}" 2>/dev/null | comm -23 - "$tmpd/res" | comm -23 - "$tmpd/live" > "$tmpd/drop"; then
      cnt=$(wc -l < "$tmpd/drop")
      if [ "$cnt" -gt 0 ]; then
        subj=$(git log -1 --format='%s' "$m")
        {
          echo "## ${m} parent ${p}/${np} dropped ${cnt} path(s) | ${subj}"
          echo "   date=$(git log -1 --format=%aI "$m")"
          head -6 "$tmpd/drop" | sed 's/^/   /'
          [ "$cnt" -gt 6 ] && echo "   ... (+$((cnt-6)) more)"
        } >> "$out"
      fi
    fi
    p=$((p+1))
  done
  if [ $((n % 50)) -eq 0 ]; then echo "# progress ${n} merges scanned at $(date -u +%H:%M:%SZ)" >> "$out"; fi
done < "$tmpd/merges"

rm -rf "$tmpd"
echo "# DONE scanned=${n} at $(date -u +%H:%M:%SZ)" >> "$out"
