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

`--self-test` prints two lines and must exit 0. Measured 2026-12-31T01:21Z at `f9df1c49ce07`:

```
Genesis static comparator: 8 assertions passed
Genesis manifest checker: self-tests passed (including empty and malformed inputs)
```

Those two lines are **not** what this document said at 00:05Z, and the difference is worth naming because it is the
whole reason to re-run rather than restate. The earlier block read `Genesis static comparator: 7 assertions passed`
and `Genesis manifest checker: 20 assertions passed`, and the paragraph underneath it asserted that the comparator
line was "the pre-existing contract and is unchanged: the kickoff record
[reference-source-comparison.json](reference-source-comparison.json) `comparator.self_test` block documents it as 7
assertions, and it still is 7." That sentence was true for about an hour. Two commits landed outside this lane —
`f9cc293` (01:00:40Z, fail-closed checker plus `genesis-coordination.yml`) and `f9df1c4` (01:03:23Z, revision and
blob-identity hardening) — and they made it false in both lines: the comparator gained an eighth assertion (the
derived-versus-declared Studio blob identity case, `compareRow` returning `DIFFERENT` when the Studio text matches but
its declared blob does not), and the manifest checker stopped printing an assertion count at all, because a count of
injected fakes is not a useful contract when the point is that empty and malformed inventories are refused. The
kickoff record's `comparator.self_test.assertions: 7` is a measurement of `genesis_continuation/compare-reference.mjs`
at the kickoff revision and is left alone; the current file is `genesis/compare-reference.mjs` at 8.

The manifest checker runs offline against injected fake `git` results, so it needs no checkout.

`--check-manifest` executes every entry in `checkable_assertions` against local git objects and prints
one verdict per row. At the revisions recorded on 2026-12-31 it returns:

```
Genesis manifest check: PASS — 36 pass, 0 fail, 0 skip of 36
```

The count tracks the register, not a fixed number: it was 28 at the 00:05Z measurement, 30 at 01:12Z when two carry
proofs were added for the merges of srs PR #6 and verifier PR #18 (candidate revision is an ancestor of the new
`main`), 33 at 01:31Z after verifier PR #19 merged (second-merge ancestry, the released-subject verification run
as a substring pin, and the promoted srs candidate remaining an ancestor of the live `pre-main`), and 36 at 01:44Z
when three `.github`-scoped rows were added: the external hardening commits being ancestors of the records head CI
went green on, the `file_absent` revision-guard text being present in the checker at that head, and the coordination
workflow actually invoking `node genesis/compare-reference.mjs --self-test`. A record quoting 28, 30 or 33 is quoting
an earlier, true measurement — the register's shape, not its size, is the claim.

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

## What hosted CI checks, and what this file still depends on locally

`.github/workflows/genesis-coordination.yml` (added at `f9cc293`, 01:00:40Z) triggers on `push` to `main` or
`pre-main`, on `pull_request` whose **base is `main`**, and on `workflow_dispatch` — in all three cases gated by the
paths `genesis/**` or the workflow file itself — as one job named `Genesis manifest checker self-tests`
(`ubuntu-24.04`, `timeout-minutes: 5`, `permissions: contents: read`, an SHA-pinned checkout with
`persist-credentials: false`) with three substantive steps:

1. `node genesis/compare-reference.mjs --self-test` → `Genesis static comparator: 8 assertions passed` plus
   `Genesis manifest checker: self-tests passed (including empty and malformed inputs)`;
2. a `python3` load of every `genesis/**/*.json`;
3. a `node` structural assert: `checkable_assertions` is a non-empty array whose every entry carries a non-empty
   `kind` string, `components.length === 6`, and six distinct repositories — then prints
   `Structure checks passed; no release or compatibility authorization asserted.`

**It does not run `--check-manifest`.** CI therefore proves the checker is self-consistent and the records parse; it
does not evaluate the 36 assertions against real git objects, because a hosted runner has no checkout of the other
five repositories. The full-pass line above is reproducible only from a machine holding all six clones, with the
command in §Re-measurement below. Two consequences worth stating rather than leaving implicit: the assertion count is
not frozen by CI, so the register can grow without a workflow edit (it went 28 → 30 → 33 → 36 that way), and a green
coordination run is evidence about *these documents*, never about a component release. Locally replicating the job on
this host is done in Node for steps 1 and 3 because `python3` resolves to the Windows App Execution alias here, not to
a Python.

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
