#!/usr/bin/env bash
# Deterministic whole-tree distribution archive for an OAIF revision.
#
# Why this exists: the review bundle that edition6/distribute.py produces is a closed 34-path scope, pinned
# twice in the verifier (candidate.py INVENTORY, distribute.py SCOPE), so it cannot carry the schema
# collection, the conformance corpus or the specification text. This script produces the complementary
# asset: every tracked path at one revision, byte-reproducible, with an independent verification step.
# It never touches a release, a tag or an existing asset.
set -euo pipefail

if [ "$#" -ne 3 ]; then
  echo "usage: $(basename "$0") <revision> <version> <output-dir>" >&2
  exit 2
fi
REV="$1"; VER="$2"; OUT="$3"
case "$VER" in
  *[!0-9A-Za-z.]*) echo "refusing: version '$VER' is not a plain version token" >&2; exit 2 ;;
esac
if [ ! -d .git ] && [ ! -f .git ]; then
  echo "refusing: run this inside an OAIF checkout" >&2; exit 2
fi
git cat-file -e "${REV}^{commit}" || { echo "refusing: $REV is not a commit here" >&2; exit 2; }
TOPLEVEL="$(git rev-parse --show-toplevel)"
mkdir -p "$OUT"
NAME="OAIF-${VER}-tree.tar.gz"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

# Do NOT add --mtime to this command. git writes a pax_global_header whose own header stamp is the
# wall clock, so --mtime makes the digest change second to second; without it every entry takes the
# commit time, which is fixed by the revision. gzip -n strips the name and timestamp from the gzip
# header for the same reason.
git archive --format=tar --prefix="OAIF-${VER}/" "$REV" | gzip -n -9 > "$TMP/$NAME"
cp "$TMP/$NAME" "$OUT/$NAME"
(cd "$OUT" && sha256sum "$NAME" > "${NAME}.sha256")
cd "$OUT"

# Verification is not a size check: unpack and compare every path and every blob against the git tree.
# git runs with -C because the archive directory is not the repository.
python - "$REV" "$OUT/$NAME" "$VER" "$TOPLEVEL" <<'PY'
import hashlib, os, subprocess, sys, tarfile
rev, archive, ver, repo = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
def git(*args, binary=False):
    out = subprocess.run(["git", "-C", repo, *args], capture_output=True, check=True).stdout
    return out if binary else out.decode()
want = {}
raw = git("ls-tree", "-r", "-z", rev, binary=True)
for row in raw.split(b"\0"):
    if not row:
        continue
    meta, path = row.split(b"\t", 1)
    mode, kind, oid = meta.split()
    if kind != b"blob":
        continue
    want[os.fsdecode(path)] = hashlib.sha256(
        git("cat-file", "blob", oid.decode(), binary=True)).hexdigest()
got = {}
with tarfile.open(archive, "r:gz") as tf:
    for member in tf.getmembers():
        if not member.isfile():
            continue
        assert member.name.startswith(f"OAIF-{ver}/"), f"unexpected prefix: {member.name}"
        got[member.name[len(f"OAIF-{ver}/"):]] = hashlib.sha256(tf.extractfile(member).read()).hexdigest()
missing = sorted(set(want) - set(got))
extra = sorted(set(got) - set(want))
drift = sorted(p for p in want if p in got and want[p] != got[p])
if missing or extra or drift:
    raise SystemExit(f"archive does not match the tree: missing={missing[:5]} extra={extra[:5]} drift={drift[:5]}")
print(f"verified: {len(got)} tracked paths, every blob byte-identical to git at {rev[:12]}")
print("coverage:", ", ".join(f"{d}={sum(1 for p in got if p.startswith(d + '/'))}"
                             for d in ("conformance", "schemas", "specification", "governance", "edition6")))
PY

echo "artifact: $OUT/$NAME"
echo "digest:   $(cat "$OUT/${NAME}.sha256" | cut -d' ' -f1)"
