# How the Genesis ecosystem manifest was measured

Every value in [ecosystem-release-manifest.json](ecosystem-release-manifest.json) came from a command,
not from a previous document. This file records the commands so a reader can re-derive or falsify any
cell. Nothing here is a runtime, installation or conformance verdict; `git` and the GitHub API report
object identity and hosted run records, and that is all any of it establishes.

Measured 2026-12-30T23:57Z → 2026-12-31T00:20Z by lane L9-dotgithub (internal engineering review).

## Machine-checkable layer

```
node genesis/compare-reference.mjs --self-test
node genesis/compare-reference.mjs --check-manifest genesis/ecosystem-release-manifest.json <dir-holding-checkouts>
```

`--self-test` prints two lines and must exit 0:

```
Genesis static comparator: 7 assertions passed
Genesis manifest checker: 20 assertions passed
```

The first line is the pre-existing contract and is unchanged: the kickoff record
[reference-source-comparison.json](reference-source-comparison.json) `comparator.self_test` block
documents it as 7 assertions, and it still is 7. The manifest checker runs offline against injected
fake `git` results, so it needs no checkout.

`--check-manifest` executes every entry in `checkable_assertions` against local git objects and prints
one verdict per row. At the revisions recorded on 2026-12-31 it returns:

```
Genesis manifest check: PASS — 28 pass, 0 fail, 0 skip of 28
```

Design decisions worth knowing before you trust it:

- An **unknown `kind` is a SKIP, never a pass**, and any SKIP makes the overall verdict `INCOMPLETE`
  rather than `PASS`. A checker that silently approves what it cannot evaluate is worse than no checker.
- **Any FAIL makes exit status 1 and the verdict FAIL.** A merge landing on any branch moves a tip and
  will legitimately redden ancestry rows; that is the manifest telling you it is stale, which is the
  intended behaviour. Refresh by re-running the commands below, never by relaxing an assertion.
- The runner is **read-only**: `rev-parse`, `cat-file`, `show`, `ls-tree`, `merge-base`. No fetch, no
  clone, no write, no network.

Assertion kinds: `revision_is_commit`, `tag_peels_to`, `tag_is_lightweight`, `blob_matches`,
`blob_differs`, `file_content_matches`, `file_absent`, `tracked_file_count_at_least`,
`revision_is_ancestor_of_revision`.

## Re-measurement commands

Branch tips and tags (this is the whole tag/release census, and it is the command the profile page
publishes for the same reason):

```
for r in ZARC ZARC-Studio OAIF zarc-master-srs OAIF-verification .github; do
  printf '%-18s main=%s pre-main=%s tags=%s releases=%s\n' "$r" \
    "$(git ls-remote https://github.com/zarc-labs/$r refs/heads/main | cut -c1-12)" \
    "$(git ls-remote https://github.com/zarc-labs/$r refs/heads/pre-main | cut -c1-12)" \
    "$(git ls-remote --tags https://github.com/zarc-labs/$r | awk '{print $2}' | sed 's|refs/tags/||' | tr '\n' ' ')" \
    "$(gh api repos/zarc-labs/$r/releases --jq '[.[].tag_name] | join(",")')"
done
```

A `^{}` line in `git ls-remote --tags` output means an annotated tag; its absence means lightweight.
That single probe is what distinguishes ZARC/ZARC-Studio (annotated) from OAIF (all four refs
lightweight) and it is worth re-running because the estate is not uniform.

Release assets, digests and byte sizes — note `digest` is populated by the platform and is the honest
integrity field, while `target_commitish` is the release's own claim about its source:

```
gh api repos/zarc-labs/<repo>/releases --jq '.[] | "\(.tag_name) published=\(.published_at) assets=\(.assets|length)"'
gh api repos/zarc-labs/<repo>/releases/tags/<tag> --jq '.assets[] | "\(.name) \(.size)B \(.digest)"'
```

Whether a candidate revision is merely historical (exists, but is not the tip):

```
git -C <repo> cat-file -e <sha>^{commit} && echo exists
git -C <repo> merge-base --is-ancestor <sha> <pre-main-tip> && echo ancestor-of-pre-main
git -C <repo> rev-list --count <tag-target>..<branch-tip>     # how far behind the release is
```

Blob identity of a carried file, which is the only cheap way to confirm a cross-repo copy claim:

```
git -C OAIF rev-parse <oaif-rev>:edition6/release.json
git -C ZARC rev-parse <zarc-rev>:src/engineering/integration/oaif/contract/edition6/release.json
```

Those two returned `8e0c4abc0b44d393b207f27a78cd4c839e6d3bdf` and `3869a4c4eac2d2e740e708253474c2d08832a4e4`.
They are not equal. That is the manifest's single most consequential measured divergence.

Declared version strings:

```
git -C OAIF show <rev>:VERSION
git -C ZARC show <rev>:pyproject.toml | grep -E '^(version|name)'
git -C ZARC-Studio show <rev>:package.json | grep -E '"version"|"name"'
git -C zarc-master-srs show <rev>:package.json | grep -E '"version"|"name"'
git -C OAIF-verification show <rev>:package.json      # returns nothing: the file does not exist
git -C OAIF-verification show <rev>:source-lock.json | head -6
git -C ZARC show <rev>:docs/architecture/27-readiness.md | grep -n 'baseline remains'
```

Hosted verification evidence:

```
gh api "repos/zarc-labs/<repo>/actions/runs?branch=main&per_page=3" \
  --jq '.workflow_runs[] | "\(.name) | head=\(.head_sha[0:12]) | \(.status)/\(.conclusion) | run=\(.id)"'
gh api "repos/zarc-labs/<repo>/actions/runs?branch=pre-main&per_page=1" --jq .total_count
```

The `total_count` probe is how the pre-main CI gap was established: **0 for zarc-master-srs,
0 for OAIF-verification and 0 for .github**, against 595 / 1094 / 682 for OAIF / ZARC / ZARC-Studio.
For this repository the zero is explained by the path filter in
`.github/workflows/security-citation-integrity.yml`; for srs and the verifier it is a genuine absent
trigger, and their own `on:` blocks are the authority:

```
git -C OAIF-verification show <rev>:.github/workflows/reference-verification.yml | sed -n '1,12p'
git -C zarc-master-srs show <rev>:.github/workflows/verify.yml | sed -n '1,12p'
```

The `portable-sdk-release-windows-2025.zip` contents were listed rather than assumed:

```
curl -sL https://github.com/zarc-labs/ZARC/releases/download/v1.0.0/portable-sdk-release-windows-2025.zip -o /tmp/psdk.zip
unzip -l /tmp/psdk.zip
unzip -p /tmp/psdk.zip revision.txt scope.txt python.txt runner.txt
```

Seven text files, 23883 B uncompressed, and its own `scope.txt` says
"Portable C/C++ SDK candidate; no desktop installer, signing or physical acceptance."

## Known limits of this method

- Branch tips move under the act of documenting them. Every SHA here was true at the timestamp above
  and a manifest assertion about a tip is expected to fail later; re-derive rather than restate.
- Asset byte sizes and OAIF digests for `OAIF-6.0.1.zip` are carried from the 2026-12-28 `README.md`
  pass; this lane listed the ZARC and Studio assets itself and did not re-download the OAIF archive.
  The distinction is marked per-field in the manifest rather than smoothed over.
- A run id proves a workflow executed. It does not prove the run was a suite, that the suite covered
  Genesis scope, or that any human reviewed the outcome.
