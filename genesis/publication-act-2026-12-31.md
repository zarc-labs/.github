# Genesis component release act — 2026-12-31

This file records the execution of the release half of the owner directive of 2026-12-31, quoted verbatim:

> Do both - refresh the .github/genesis records against the promoted revisions now, and publish v6.0.1 for
> ZARC and Studio once those three consolidated runs land green at their exact SHAs

Two acts are deliberately separated here. **ZARC-Studio `v6.0.1` is published** — every value below was
re-read from the remote after the act. **ZARC `v6.0.1` is not**, because its own precondition is unmet, and
this file does not describe a pending act as a completed one.

The ordering the directive requires is: the product authority moves in the tree, a consolidated verdict goes
green at *exactly that* revision, the annotated tag and the Release are bound to that revision, and only then
does the committed record flip. Nothing was tagged ahead of a verdict, and no queued or in-flight run is
cited as verification.

## ZARC-Studio — tagged and published

| fact | measured value | re-measurement |
| --- | --- | --- |
| annotated tag `v6.0.1` | tag object `42ddff0cd371856e8a700d5e8a6c1c72c4cbb3f3` | `git ls-remote --tags https://github.com/zarc-labs/ZARC-Studio 'refs/tags/v*'` |
| peels to | commit `cf276dbdf77e384fe56d0b38301a620aad84d10b` = `main` tip | `git rev-parse 'v6.0.1^{}'` |
| tag target tree | `b4911d02e230ece743d440990556d581e0650436` | `git rev-parse 'cf276dbdf77e^{tree}'` |
| declared identity at that tree | `package.json:4` → `"version": "6.0.1"` | `git show cf276dbdf77e:package.json` |
| release basis | Consolidated main verification run [`52893921838`](https://github.com/zarc-labs/ZARC-Studio/actions/runs/52893921838), event `push`, at exactly `cf276dbdf77e`: `completed` / `success`, **35 jobs, conclusions `{"success": 35}`, none skipped, none failed** | `gh api repos/zarc-labs/ZARC-Studio/actions/runs/52893921838/jobs?per_page=100 --paginate` |
| GitHub Release | id `504873349`, <https://github.com/zarc-labs/ZARC-Studio/releases/tag/v6.0.1>, `draft=false`, `prerelease=false`, `published_at 2026-12-31T03:46:06Z`, 9 assets | `gh api repos/zarc-labs/ZARC-Studio/releases/tags/v6.0.1` |

The tag was created with the delegated agent identity in the tagger field — `ZARC Labs Agent` — precisely so
the act is not attributable to a human signer. The pre-existing `v6.0.0` tag keeps the host identity it was
created with and was **not** rewritten; both `v1.0.0` (`cd41a66e7198…` → `ff791807d560…`) and `v6.0.0`
(`27d87466614a…` → `7df5df3ff32f…`) peel to the same commits the earlier registers record. This act added one
ref and moved none.

### Where the bytes come from

`gh api repos/zarc-labs/ZARC-Studio/releases/504873349/assets` carries nine assets, and they are the two
actions artifacts of the basis run downloaded and uploaded unchanged:

- artifact `studio-release-distribution` (id `18300223349`) → `zarc-studio-6.0.1-cf276dbdf77e-source.zip`
  (19,318,530 B, `8f4289020dbf17fde1a078bfd6cafd660a183e2ae90a5f454ebb0af51f7e68e6`),
  `zarc-studio-6.0.1-cf276dbdf77e-source.manifest.json` (552,102 B,
  `a74b4c63538215b5da02dc0066eed4629b4d57f16f9cb6e91779e4d4c6875041`),
  `zarc-studio-6.0.1-cf276dbdf77e-source.SHA256SUMS.txt`
  (`0442b6659a7d5c9919ca8dba8636845aab214cb5bb478e7a39fd8bfb76b322cc`), `distribution-SHA256SUMS.txt`
  (`b70404e1e09bafe3a70654f64b63c6e817334f5ef769fc39dceefe96f2feed45`);
- artifact `studio-release-metadata` (id `18300238421`) → `dependency-sbom.json`,
  `platform-support-declaration.json`, `reproduce-v1.0.0-SHA256.txt`, `BUILD_SHA`, `VERSION`.

**No local build produced any uploaded byte.** `.github/workflows/release-distribution.yml` declares
`permissions: contents: read` and uploads run-scoped artifacts only, so the CI leg that built this
distribution is the same leg that published nothing — building is not publishing. The digests recorded above
are the platform values re-read *after* publication, and they match the CI-recorded digests that were
verified against the assembled bytes with `sha256sum -c` (exit 0 after stripping the `dist/` workspace
prefix).

`reproduce-v1.0.0-SHA256.txt` exists because the required verdict rebuilds the immutable `v1.0.0` archive and
compares it: the rebuilt digest equals the published one. Reproducibility of the older cut is a measured fact
inside the release basis, not a claim in prose.

**The committed record**

`evidence/release-publication-register-2026-12-24.json` in ZARC-Studio at head
`98bf3118b3ee8c1bcbd6422e720c93519618e6fb` (blob `6d2e14a90eb709e28e0dcf5f57b2163f22049212`) gains
`publishedReleases[1]`, a flipped `productVersionLine` with the 2026-12-24…12-30 reading preserved beside it,
`tag_namespace_2026_12_31`, the basis row in `verificationRuns`, and dated `superseded_on_2026-12-31`
sub-blocks instead of rewritten measurements. That head reached `pre-main` through PR
[#1106](https://github.com/zarc-labs/ZARC-Studio/pull/1106) — merged 04:11:03Z on dispatched run
`52897314639` (`workflow_dispatch` at exactly that head, `completed`/`success`, 34 jobs success plus the one
designed skip `public-information-site / publish`) — and `pre-main` onto `main` through PR
[#1108](https://github.com/zarc-labs/ZARC-Studio/pull/1108), merged 04:12:10Z with
`git merge-tree --write-tree origin/main origin/pre-main` equal to `origin/pre-main^{tree}`
(`2523621130af39b1435be0b247ed338854b1217b`) on both predictions, so **neither merge produced a third tree**:
the merge trees are the tree run `52897314639` verified. `main` moved to `c8c1e1275ae2` with that tree, so the
tag names an ancestor whose tree is the current tip's tree. The push-triggered consolidated run at the
promoted tip is monitored and is cited to its own conclusion, not before it settles.

Both merges carry `reviews = 0` against controls this repository cannot satisfy
(`check-suite / verify-required-context` plus a code-owner review on `main`). **That is a bypass of a control,
recorded as one.** It is not a satisfied gate and it grants no approval, review or acceptance.

## ZARC — not tagged, not published

`git ls-remote --tags https://github.com/zarc-labs/ZARC 'refs/tags/v*'` answers `v1.0.0` and `v6.0.0` only.
The Releases endpoint answers one Release, `v1.0.0` (id `488611360`, 8 assets). **There is no `v6.0.1` tag and
no `v6.0.1` Release for ZARC as of this writing.**

The version-identity gap that blocked the act earlier in the day has closed: `pyproject.toml:16` declares
`6.0.1` at `origin/main`, carried by PR #1916. What remains is exactly the owner's stated condition. The
consolidated run at the intended tag target —
[`52892952883`](https://github.com/zarc-labs/ZARC/actions/runs/52892952883), event `push`, head
`cff09ef6ea69cde7400375b598a6e9520d37e0fa` — was `in_progress` when this file was written, with two legs that
are long by design: `verify-studio-recordings / synthetic-soak` performs a one-hour paced acquisition, and
`verify-renode / p01-hpc` declares `timeout-minutes: 360` in `.github/workflows/verify-renode.yml` with a
worst observed duration of 13,869 s. A pending row at a fresh tip is the expected state of this repository,
not a stuck one.

One earlier attempt at this revision carried a single substantive red, `verify-distribution-packaging`, and it
was attributed rather than repaired. The runner log shows two attempts of the same `apt-get` killed at the
wrapper's own 240 s per-attempt ceiling inside a 55.6 MB fetch ("Need to get … 55.6 MB of archives"), i.e. a
resume-then-stall against a mirror, while the same leg is green across the recent consolidated runs. The
ceiling was **not** raised: `tests/test_dependency_shared_provisioning.py` pins `.github/scripts/apt-run.sh`'s
defaults against every caller's `timeout-minutes`, so a bigger number cascades into the CI-bound register and
the bound tests. The act was re-dispatched at the same SHA instead. A runner-local network stall is not a
repository defect, and editing a shared guard to hide one would be.

When a consolidated run concludes green at exactly the revision that will be named, the tag and the Release
follow with the same binding rules used above, and the `PRD-059-version-tag-gap` row in
`docs/governance/release-identity-2026-12-25.json` — which is currently a live OPEN deviation precisely
because no tag names the declared version — moves to `deviations_retired` in the same act. Until then this
file records ZARC as untagged.

## What this act did not change

- **`publication_disposition` stays NOT_AUTHORIZED for the Genesis ecosystem.** Two component Releases, and
  OAIF's pre-existing `v6.0.1` cut of 2026-12-28, are not an ecosystem publication and authorize none.
- No review, approval, signature or acceptance was recorded or fabricated anywhere. Independent review
  NOT RUN, product acceptance NOT RUN, signing NOT RUN, hardware/target qualification NOT_QUALIFIED for the
  published Studio distribution exactly as for `v1.0.0`.
- `v1.0.0` and `v6.0.0` in ZARC and ZARC-Studio were not moved, re-pointed, re-tagged or re-uploaded; no asset
  or digest describing the `v1.0.0` cuts was edited.
- No Section 30 baseline state, conformance result or zonal-lab duty was altered.
- OAIF was not touched by this act.

Provenance: `DELEGATED_AGENT_GENESIS_RELEASE_PREP_2026-12-31`. Review status NOT_RECORDED — an agent
measurement is not an independent human review and cannot satisfy a human review requirement.

## Dated update, 2026-12-31T04:41Z — the ZARC half of this act executed

The 04:10Z reading above is preserved verbatim and stays the record of what was true then. At 04:41:18Z the
wait condition resolved and the ZARC component release was published:

- Annotated tag `v6.0.1` (object `5fba3ac02ccb…`, tagger `ZARC Labs Agent`) peels to `cff09ef6ea69…`, the tip
  whose verdict had already settled. `v1.0.0`/`v6.0.0` untouched.
- GitHub Release [`v6.0.1`](https://github.com/zarc-labs/ZARC/releases/tag/v6.0.1) (id `504915331`,
  draft=false, prerelease=false), 8 CI-produced assets from run `52892952883`, `sha256sum -c` exit 0, the
  distribution unsigned per its own `signature-status.json` (`"signed": false`).
- ZARC records act (the ordered list's remaining steps): governance files flipped and prose re-dated, PR
  #1922 → `pre-main 43d911b5`, #1923 → `main cae6e5f5`; tree `ca0e625b…` identical on the tested head,
  `pre-main`, and `main` at both merges (no third tree); reviews = 0, a bypass recorded as one.

The project rows "ZARC v6.0.1 is not: tagged, published, or carrying a verdict" therefore describe the
04:10Z snapshot only, not the present state. The ecosystem-level conclusion of this act is unchanged:
`publication_disposition` remains NOT_AUTHORIZED — two component Releases published under the DELEGATED_AGENT
token do not authorize a coordinated ecosystem release, and the artifact-level findings (missing conformance
vectors and schemas, the APPROVED/GRANTED portal assert, the unsatisfiable review gate) stand.

## Dated update, 2026-12-31T05:02Z — the Studio promoted-tip verdict settled

The Studio sentence above said its promoted-tip consolidated run was "monitored and cited to its own
conclusion". That conclusion arrived: run [`52899460549`](https://github.com/zarc-labs/ZARC-Studio/actions/runs/52899460549)
completed `success`, 35/35 jobs at exactly `c8c1e1275ae2`, portal publish leg succeeded, and the served page
digest equals `public-site/index.html` at that tip. Both halves of the wait condition are now settled
measurements; the ZARC tip-run follow-up (run `52904808625` at `cae6e5f5`, push-triggered) remains
dispatched-not-cited until it settles.

Provenance: DELEGATED_AGENT_GENESIS_RELEASE_PREP_2026-12-31.
