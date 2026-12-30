# zarc-labs

ZARC Labs is an independent software engineering organization building public, vendor-neutral projects for software-defined vehicles: embedded systems, engineering interfaces, and vehicle software verification. This repository holds the organization profile, community documents, organization-wide issue templates, and one optional read-only advisory workflow that repositories may call by pinned commit.

Start with the [organization profile](profile/README.md).

- Organization profile page: [profile/README.md](profile/README.md)
- Organization-wide matters: [CONTRIBUTING.md](CONTRIBUTING.md)
- Security reporting routes per repository: [SECURITY.md](SECURITY.md)
- Code of conduct: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- Issue templates for org-wide matters: [.github/ISSUE_TEMPLATE/](.github/ISSUE_TEMPLATE/)

## Genesis: the coordinated release initiative

**Status: RC1 engineering evaluation candidate. Not a production release, not an authorization, and not a
supported release of any component.** Genesis is an initiative name; it renumbers no component version.

Six repositories, with their relationship measured on 2026-12-31 rather than asserted — a declared version
and a published release are different facts, and in this estate they disagree:

| Repository | Role | Declared | Published release | Tested | Approved |
|---|---|---|---|---|---|
| [OAIF](https://github.com/zarc-labs/OAIF) | interface specification | release 6.0.1, format `oaif/6.0.0` | **v6.0.1, v6.0.0, v4.0.0** | green at `main` | **no** — `publication: blocked`, review/rights/owner `pending` |
| [zarc-master-srs](https://github.com/zarc-labs/zarc-master-srs) | master requirements | 5.0.0 | v5.0.0 (3 assets) | green at `main` | **no** — 15 of 1,183 rows classified, `approved: false` |
| [ZARC](https://github.com/zarc-labs/ZARC) | evidence tooling / runtime | **6.0.0** | **v1.0.0 only** (8 assets) | suite in progress at `main` | **no** — baseline is `3.0.0-draft.1` |
| [ZARC-Studio](https://github.com/zarc-labs/ZARC-Studio) | visual workbench | **6.0.0** | **v1.0.0 only** (8 assets) | green at `main` | **no** |
| [OAIF-verification](https://github.com/zarc-labs/OAIF-verification) | reference verifier | **no version string exists** | **none** | green at `main` only; 0 runs ever on `pre-main` | **no** |
| [.github](https://github.com/zarc-labs/.github) (this repository) | coordination, presentation | n/a | none | citation gate path-filtered | n/a |

Compatibility matrix, `NOT_VERIFIED` overall. Byte-identical carried files are not interoperability
evidence, and a shared version label is not a working interchange:

| Pair | Measured state | Basis |
|---|---|---|
| Studio embedded sources ↔ OAIF | match on 4 of 5 files | text reconstructed and compared at the recorded revisions |
| ZARC carried contract ↔ OAIF | **divergent** | `edition6/release.json` is OAIF `8e0c4abc0b44…` vs ZARC `3869a4c4eac2…`; Studio reconstructs to ZARC's variant |
| Verifier ↔ OAIF release | declared only | `source-lock.json` pins OAIF `375c3186…`, **260 commits behind** `main`, dated before `v6.0.0` |
| ZARC ↔ srs requirements | declared only | ZARC names `3.0.0-draft.1`; srs is at 5.0.0; no measured mapping located |
| Ecosystem ↔ hardware | **none** | no qualified platform exists anywhere; only `linux-x64` has execution evidence, and it disclaims installation |

Entry points, all in [`genesis/`](genesis/):

- [Ecosystem release manifest](genesis/ecosystem-release-manifest.json) — exact revisions, artifacts with
  digests, verification run ids, and declared/tested/approved/published as four separate states per component.
- [How it was measured](genesis/ecosystem-release-manifest-method.md) — the command set behind every value.
- [Kickoff corrections 2026-12-31](genesis/kickoff-corrections-2026-12-31.md) — eleven dated corrections to
  the 2026-12-30 register, with the superseded values left in place.
- [Gate assessment](genesis/gate-assessment.md) — 15 gates: 3 FAIL, 11 INCOMPLETE, 1 EXTERNAL DECISION REQUIRED, **0 PASS**.
- [Maturity assessment](genesis/maturity-assessment.md) — M3 is the highest measured level; **M4 is the
  target, not a result of this document**; M5/M6 are unassigned because they need external evidence.
- [Hardware roadmap](genesis/hardware-roadmap.md) · [Evaluator / sponsorship package](genesis/sponsorship-package.md).

**The manifest is checkable, not aspirational.** `node genesis/compare-reference.mjs --self-test` and
`node genesis/compare-reference.mjs --check-manifest genesis/ecosystem-release-manifest.json <dir>` return
`PASS — 28 pass, 0 fail, 0 skip`. The source comparison returns `DIFFERENT` and exits 1, which is the
accurate result rather than a green one; see the reconciliation item in
[genesis/README.md](genesis/README.md).

Nothing on this page, and no GitHub Actions badge anywhere in the estate, makes a repository
production-ready. A successful workflow run proves that a recorded workflow executed at a revision — not
that it covered Genesis scope, not that a human reviewed it, and not that anything is installable. This
initiative is reviewed by internal engineering only, including by AI agents; that is not independent
qualification, and `skipped` is not `passed`.

## Community documents are org-level fallbacks, not the governing copies

GitHub serves `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md` and `LICENSE` from this repository
only where a project repository does not carry its own. All three product repositories carry their own
copy of each, so the copies published here are dormant defaults. They are **not** byte-identical to
those copies and were never intended to be: measured 2026-12-21 by blob SHA, all four versions of every
file differ.

| File | ZARC | ZARC-Studio | OAIF |
| --- | --- | --- | --- |
| `CONTRIBUTING.md` | re-derive | re-derive | re-derive |
| `SECURITY.md` | re-derive | re-derive | re-derive |
| `CODE_OF_CONDUCT.md` | re-derive | re-derive | re-derive |

**This grid deliberately carries no stored digests, and the reason is measured rather than asserted.** It
used to publish nine short blob SHAs and the sentence "the three project digests above are stable to record
because this repository does not edit those files". Re-derived 2026-12-24 with that section's own command,
**5 of the 9 cells no longer matched the blob at `main`** — the record of what the previous revision
published, kept here as a dated sibling so the correction history stays readable, not as a current value:

| File | Repository | published value | live at `main` 2026-12-24 | matched? |
| --- | --- | --- | --- | --- |
| `CONTRIBUTING.md` | ZARC | `94e29c1` | `9d678cd9f128d53f7e67d812dbb3a1c8a74a7188` | **no** |
| `SECURITY.md` | ZARC | `162aba9` | `0d1e7390c36ccee1c6c8e30964174ad7106560fa` | **no** |
| `CODE_OF_CONDUCT.md` | ZARC | `a7fcdbd` | `a7fcdbdfe61eb75dca62740a81f898e39c886fde` | yes |
| `CONTRIBUTING.md` | ZARC-Studio | `336ba04` | `40955b12d357119caece68babf8fca4b3b767343` | **no** |
| `SECURITY.md` | ZARC-Studio | `0ed4b86` | `0ed4b86024e2fc6f4a914c272f674eabc8082b13` | yes |
| `CODE_OF_CONDUCT.md` | ZARC-Studio | `4566a40` | `4566a404b225e41b25f80e1bd156e77bce50f09e` | yes |
| `CONTRIBUTING.md` | OAIF | `4d538b2` | `495575ab358ded42765c6201bcd05f104deddc98` | **no** |
| `SECURITY.md` | OAIF | `65f6be3` | `d2026628d4986c4e160b4463557b3cb492f6ea03` | **no** |
| `CODE_OF_CONDUCT.md` | OAIF | `944a88f` | `944a88fc0f489ca4552e15b9bde05e5a0e58566b` | yes |

**One cell in that table had already moved before this page was published.** Re-running the printed
nine-cell loop in the merged tree at 2026-12-24T22:48Z returned the eight other values unchanged and
ZARC `CONTRIBUTING.md` as `115e2651b995244ea745ef6b8cf60e83fbec983b`, not `9d678cd9f128…`: ZARC commit
`0020f98703aa4b9850fdccbd03a377af6d08818f` — "docs(contributing): state the branch-protection and ruleset
enforcement the platform actually applies", committed 2026-12-24T18:21:50Z — replaced that blob hours after
the morning read the table records. The fourth column is therefore a dated observation about one revision,
not a live value, and a reader who needs the current blob runs the loop; the mismatch is kept visible here
rather than quietly refreshed, because a table that only ever shows matching cells proves nothing.

The stability premise was wrong on both halves of its own wording: the digests were properties of moving
branch tips, and the files move because the product repositories **do** edit them — five of the nine blobs
changed on `main` in the three days between the two reads (this pass did not open those commits, so it
records that they moved, not who moved them). The four cells that still matched are not a vindication
of the method; an undecayed snapshot is still a snapshot, and a short prefix cannot be compared with a full
SHA without a rule for which one wins. What this section publishes instead is the probe: re-derive any one
cell with `gh api repos/zarc-labs/<repo>/contents/<file>?ref=main --jq .sha`, or all nine with
`for f in CONTRIBUTING.md SECURITY.md CODE_OF_CONDUCT.md; do for r in ZARC ZARC-Studio OAIF; do printf '%-12s %-19s ' "$r" "$f"; gh api "repos/zarc-labs/$r/contents/$f?ref=main" --jq .sha; done; done`.
Two claims survive that change and both are inequalities rather than stored values: all three product
repositories **carry** their own copy of each of the three files (the loop above returns a blob for all
nine reads, re-run 2026-12-24), and none of those nine is byte-identical to this repository's copy —
re-confirmed 2026-12-24 by reading both sides with the same command on `zarc-labs/.github` and comparing,
never by storing either digest here.

**This table deliberately carries no column for this repository's own copies.** A digest of a file in
the same document that quotes it stales on the next edit to either one, so it is not a fact that can be
maintained here — it is a re-measurement target. The previous revision published such a cell for
`CONTRIBUTING.md` as `f44c121` while the blob at `main` was
`ffc4279c69107d2ad25727e0f3e240c5bda098bc` (measured via
`gh api repos/zarc-labs/.github/contents/CONTRIBUTING.md?ref=main --jq .sha`), and that cell was already
wrong when it was written. Read this repository's copy with the same command rather than from a stored
digest.

Each project's own copy governs that project. Do not read the copy here as an org-wide standard, and do
not assume one repository's text applies to another. This is recorded rather than reconciled, because
harmonising four intentionally project-specific documents would erase the differences that make each
one correct. Re-derive any row with
`gh api repos/zarc-labs/<repo>/contents/<file>?ref=main --jq .sha`.

## Verification model

This repository hosted one workflow until 2026-12-25: `.github/workflows/shared-free-quality-review.yml`, a
read-only advisory quality check. Measured at `main` on 2026-12-21, `.github/workflows/` contained that single
file
(5190 bytes; blob `3c0094d9d590e6c8cb2e30a5226bbe1e4ccbebe8` before the pin bump described below,
`20baec94ce2f162b48da88817e9a4442ff3f6bd4` after it — same byte length, since only the 40-hex revision
in one `uses:` line changed). Re-derive with
`gh api repos/zarc-labs/.github/contents/.github/workflows/shared-free-quality-review.yml?ref=main --jq '{sha,size}'.
**Superseded 2026-12-25 by the pass that closed X2-025: the directory now carries two workflows.** The second is
`.github/workflows/security-citation-integrity.yml`, which runs `scripts/check-security-citations.py` against
`security/citations.json` to resolve every path, revision, blob digest, byte size, line anchor and quotation
that [SECURITY.md](SECURITY.md) publishes — read-only `GET` requests, `permissions: contents: read`, checkout
with `persist-credentials: false`, and the only file written is the job summary. Its trigger set is the opposite
of the advisory workflow's: `push` to `main` and `pull_request` against `main`, both path-filtered to the five
files it gates, a weekly `schedule`, and `workflow_dispatch`; it declares **no** `workflow_call`, so no other
repository can invoke it and nothing published here changes another repository's verdict on its account.
Re-derive the directory listing with
`gh api repos/zarc-labs/.github/contents/.github/workflows?ref=main --jq '[.[] | {name, sha, size}]'` and read
the trigger list from the file itself rather than from this sentence.
The Actions API also lists a second entry,
"One-time verified merged branch cleanup", whose file no longer exists in any branch tree; that entry is
leftover workflow metadata, not a published workflow, and the same lingering-entry effect is
observed in the OAIF repository.

Its trigger set is `workflow_call` **and** `workflow_dispatch` — lines 4-6 of that blob — so it is
callable, and it is called: that is exactly how the three product repositories consume it. An earlier
sentence here described it as "`workflow_dispatch`-only", which is false of this file and is corrected;
what is true is narrower and is the point. It declares no `push`, `pull_request`, `schedule`,
`workflow_run` or `repository_dispatch` trigger, so it cannot start on its own, and it cannot gate or
alter any repository's verification verdict. Each of the three callers is itself `workflow_dispatch`-only
(re-derive with `MSYS_NO_PATHCONV=1 git -C <repo> show origin/main:.github/workflows/shared-free-quality-review.yml`;
ZARC's wrapper states the same under its `ZARC-DISPATCH-EXECUTES` note), `permissions:` is
`contents: read`, and the job is a single pinned `uses:`. Nothing published here reaches a verdict.

That supersedes an earlier record rather than contradicting it. Issue #6 verified that no repository
referenced an org workflow and that sharing was not adopted; issue #11 then requested
zero-additional-cost shared engineering checks, and the advisory workflow above is that change.
Each estate repository still runs its own self-contained verification independently, and no
repository's required verdict depends on anything hosted here.

Measured on 2026-12-21 at `origin/main` of ZARC `cd1940d12c44eac93dfb2e5f6f9e233c2312c22a`,
ZARC-Studio `6c5e8bd8811b950df7252a5e7bb46bd9cebf5b34` and OAIF `fbdf6ccce781694cf2b264454613baedb583bb62`.
**The branch model recorded here twice in one day is wrong again, which is the finding worth keeping.**
The previous pass retracted an earlier "`main` == `pre-main`" claim and asserted instead that `main` and
`pre-main` name different commits in each repository, publishing six specific SHAs
(ZARC `da179a54`/`ae50daa6…`, ZARC-Studio `31109ea1`/`be099930…`, OAIF `6724cbac`/`e7fee4a4…`). Re-measured
on 2026-12-21 with `git ls-remote --heads https://github.com/zarc-labs/<repo>`, **all three pairs are now
equal**: ZARC `main` and `pre-main` are both `cd1940d12c44eac93dfb2e5f6f9e233c2312c22a`, ZARC-Studio both
`6c5e8bd8811b950df7252a5e7bb46bd9cebf5b34`, OAIF both `fbdf6ccce781694cf2b264454613baedb583bb62`. ZARC-Studio
still carries **two** remote heads, so its `pre-main` was not deleted. Nothing about the relation between
those two branches is stable enough to transcribe here: the durable rule is *read both heads every time,
and never infer one from the other*. Every SHA in this paragraph is a snapshot of a moving branch and is
only as fresh as the command printed beside it; re-derive with
`git ls-remote --heads https://github.com/zarc-labs/<repo>` rather than from this text. The tree-identity
and ahead/behind figures the previous pass published for those superseded tips (Studio's
`eedbcb6a…` pair, OAIF's "9 ahead / 8 files", the `626ab6a6`/`75044220` and `3d2dcee2`/`7d65b973` tree
pairs) are withdrawn rather than restated, because each was a property of a revision that is no longer
the tip. This repository is the exception and the claim is **confirmed**: `zarc-labs/.github` has a single
trunk, `main` at `e14f9a252bf28a777980379960cce6096c4b7511` with no `pre-main` head. The caller files
have moved with the tips and are not one shared blob:

- All three product repositories carry exactly one caller, at the same path
  `.github/workflows/shared-free-quality-review.yml`, and each pins it by full commit SHA. As
  re-measured 2026-12-22 each delegates to
  `zarc-labs/.github/.github/workflows/shared-free-quality-review.yml@bdde780e70b84889f577b91e06fbb768715ab2cb`;
  the 2026-12-21 pass recorded that same single-pin property at
  `c274b6b43efcc26043f8bc4026ad30e547c53c19`, and that value is kept here as the superseded sibling rather
  than deleted. OAIF's caller landed in zarc-labs/OAIF#226, so the adoption requested in issue #11 is
  complete and no repository's adoption remains outstanding. All three still delegate to the same pinned
  revision, and no two callers are byte-identical. Caller blobs and sizes at the tips above, each read with
  `git rev-parse <tip>:<path>` and `git cat-file -s`: the ZARC-Studio file is the bare form (blob
  `bcbb8bc6ac53e98f0ed4862685f3b071ec54591b`, 264 bytes — the same 264 bytes as the previous pass, because
  advancing a pin replaces 40 hex characters with 40 hex characters), while the ZARC file (blob
  `818f3072b1ea27098f2a3aff4d0bd8e68cc7d5a1`, 2191 bytes) and the OAIF file (blob
  `18f8d6800aba9d7c1316e57d22e8c5fe5601a9b0`, 2842 bytes) each carry their own dispatch-only explanatory
  prose, which grew when the advance was annotated. Superseded values from the 2026-12-21 pass, retained
  as history: ZARC `62adf643890cc62d2dc26d59420e6c93f200a9e7` at 1572 bytes, ZARC-Studio
  `83e1acfc4090cc937a9aee4be9be56b4acffce06` at 264 bytes, OAIF `92f5d4473236b1d70d1eef099f9d6a9af3d8bfc1`
  at 2552 bytes (itself an advance from `c5884f1f403f9124dfb2a776dd3224ff970fc961`). The prior sentence
  here said a caller's delegated "revision is still `c274b6b4…`, so the change is prose inside the caller,
  not a moved pin"; that was true of the 2026-12-20 to 2026-12-21 interval and is no longer — the pin moved
  on 2026-12-22 and the prose moved with it.
- Every other `uses:` reference is either a same-repository reusable workflow
  (`./.github/workflows/*.yml`) or a third-party action pinned to a full 40-hex commit SHA.
  Anchored reference counts at the `main` tips named above, re-measured 2026-12-21:
  ZARC 273 (59 same-repo, 1 org, 213 third-party), ZARC-Studio 129 (25 same-repo, 1 org,
  103 third-party), OAIF **21** (0 same-repo, 1 org, 20 third-party). ZARC and ZARC-Studio are
  **unchanged** from the 2026-12-20 pass; OAIF's figure moved from 9 to 21 because its workflow set grew
  from 3 files to **8**, not because a pin moved. Zero unpinned third-party references
  in all three repositories; the only references without a commit SHA are the same-repository workflow
  calls, which GitHub resolves inside the same checkout. Re-derive the floating-pin test with
  `git -C <repo> grep -hoE "^[[:space:]]*-?[[:space:]]*uses:[[:space:]]*[^ {]+" origin/main -- .github/workflows | sed -E 's/.*uses:[[:space:]]*//' | grep -v '^\./' | grep -vE '@[0-9a-f]{40}$'`:
  it returns nothing in every case, so there is **no floating branch-pin in the estate**. The anchored
  pattern does exclude comment prose, and there **is** `uses:`-shaped text inside comments — re-measured
  2026-12-21 as **seven** such lines in ZARC (`verify-architecture.yml:58`, `verify-free-quota-gate.yml:6`,
  `verify-hosting-capacity.yml:6`, `verify-j1939-virtual.yml:45`, `verify-outreach-review.yml:6`,
  `verify-physical-readiness-inventory.yml:6`, `verify-profiling-capture-integration.yml:6`), not the
  single line previously named here. Re-derive with
  `git -C ZARC grep -nE "uses:[[:space:]]*[^ {]" origin/main -- .github/workflows | grep -vE '@[0-9a-f]{40}' | grep -v "uses: \./"`.
  None is a step GitHub resolves, so the conclusion stands; only the exclusivity claim was wrong.
  **Scope of this pass, stated
  rather than assumed:** the 2026-12-21 reference census — the 273 / 129 / 21 counts above — was run at
  `main` only and was **not** re-run against `pre-main`. The branch tips named above are recorded because
  the retraction depends on them, but recording a tip is not measuring the census at that tip. The previous
  pass claimed to cover both branches on the premise that "`pre-main` currently name[s] the same commit in
  each" — false today, so that premise is retracted. Note also that an empty result
  from the `grep -vc` form reads as 1, not 0, when no non-same-repo reference exists; the counts above were
  taken with an explicit non-empty guard and a positive control that resolves a known org reference.

Verification stays content-specific per repository — OAIF's conformance grammar and binary vectors,
ZARC's platform matrix and cross-repo duplication baseline, ZARC-Studio's regeneration chain and
SDK freshness gate. The shared workflow is advisory precisely so that those independent gates stay
uncoupled: one repository's CI change cannot break another's verdict, and the adoption is a
cross-repository dependency only for an optional read-only report. Supply-chain integrity is carried
by SHA-pinning actions rather than by sharing.

What protects this repository is weaker than what protects the products, and it is recorded rather
than glossed. Measured 2026-12-19 at 11:20Z,
`gh api repos/zarc-labs/.github/branches/main/protection` reports `required_approving_review_count` 1
with `required_status_checks.contexts` **empty** and `strict` false: a PR here needs one human approval
but **zero** passing checks, so nothing machine-verifies an edit to these documents before it reaches
`main`. There is no org-level `CODEOWNERS` (404 from the contents API) and no commit signing. The honest
form of that statement is the measured one, not a rule: across this repository's 39 commits,
`git log --format='%G?'` yields `N` (unsigned) 22 times and `E` 17 times, and **never `G`**. The previous
sentence here asserted `E` means "GitHub's merge commits", which the same history refutes — re-measured
with `git log --format='%h %G? %p'`: **3 of the 17 `E` commits are not merges** (`e14f9a2`, a GitHub
squash-merge with one parent; `c00147b`; `cf6d5fd`, the initial commit) and **1 of the 15 merges is `N`**
(`3ea0ad5`, a locally-created merge of `origin/main` into `pre-main`). So `E` marks commits GitHub wrote
or re-wrote under a key this host trusts, and `N` marks everything authored locally — the mapping is not
exclusive, and no commit here is cryptographically attested. The host Git identity is a human account, so
an agent commit carries that human's name and address unless
`GIT_AUTHOR_*`/`GIT_COMMITTER_*` are set explicitly — which is why the identity and the `Provenance:`
trailer below are declared by convention and cannot be verified cryptographically.
No claim in this repository should be read as independently attested on the strength of that protection.

The action-version skew recorded here on 2026-12-18 was normalized across the three product
repositories as of 2026-12-19, and **that normalization now covers this repository too** — see the
paragraph below. The durable facts, re-measured 2026-12-21: every third-party action reference in the
estate is pinned to a full 40-hex commit SHA (`git -C <repo> grep -hoE "^[[:space:]]*-?[[:space:]]*uses:[[:space:]]*[^ {]+" origin/main -- .github/workflows | sed -E 's/.*uses:[[:space:]]*//' | grep -v '^\./' | grep -vE '@[0-9a-f]{40}$'`
returns nothing in all three), and each action resolves to exactly one revision. Specifically for
`actions/checkout`: `git -C <repo> grep -hoE "actions/checkout@[0-9a-f]{40}" origin/main -- .github/workflows`
gives ZARC 90 uses, ZARC-Studio 28 and OAIF 7 — **125 uses across the 94 consumer workflows
(59 + 27 + 8 files), all at the single SHA
`3d3c42e5aac5ba805825da76410c181273ba90b1`**. Every reference was pinned before and after that
normalization, so none was ever a supply-chain defect.

That shared workflow published here — `.github/workflows/shared-free-quality-review.yml` — was the
estate's **only** lagging action pin until this repository aligned it. Before the bump its `main` copy
(blob `3c0094d9d590e6c8cb2e30a5226bbe1e4ccbebe8`) pinned `actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683`
at line 17, i.e. the revision the product repositories had retired; the earlier paragraph here that said
aligning it "is not made here" and handed the decision back is **superseded by the change that has now
landed on this branch**. Tag-to-SHA mapping was verified upstream rather than asserted —
`gh api repos/actions/checkout/git/ref/tags/v7.0.1` → `3d3c42e5aac5ba805825da76410c181273ba90b1` and
`gh api repos/actions/checkout/git/ref/tags/v4.2.2` → `11bd71901bbe5b1630ceea73d27597364c9af683`, both
pointing at commit objects, so the bump is v4.2.2 → v7.0.1.

Two limits on what that achieves, stated rather than glossed. First, the bump **was** inert for existing
consumers and **no longer is**: the 2026-12-21 pass recorded all three callers pinned to the org *revision*
`c274b6b43efcc26043f8bc4026ad30e547c53c19`, whose copy of the file is immutable and still names
`11bd71901…`, so each product repository kept executing the older checkout version when its advisory wrapper
was dispatched. That inertness ended on 2026-12-22, when all three callers were advanced to
`bdde780e70b84889f577b91e06fbb768715ab2cb` — measured at the live tips ZARC
`b4b5377a581ea8c3efc3fcb6d2bddc6450350cb0`, ZARC-Studio `fa0444b7fe961452581d42aa6e1ffef66db2dd36` and OAIF
`ecc57329…`, each by grepping the caller for `shared-free-quality-review.yml@[0-9a-f]{40}` rather than by
trusting a branch ref. The three-repository act described below as outstanding is therefore complete; the
tips quoted here move constantly and must be re-read, not recalled. Second, no coordinated digest re-pin was
needed to land
this: it was verified that no consumer pins **this file's** digest. ZARC's registers pin its own wrapper
(blob `818f3072b1ea27098f2a3aff4d0bd8e68cc7d5a1` at 2191 bytes as of 2026-12-22, previously
`62adf643890cc62d2dc26d59420e6c93f200a9e7` at 1572 bytes) and OAIF's `governance/baseline-3.0.0.json`
pins its own wrapper (`sha256 f0ec11fa8c697759869e571a48694af3151d26b68eb4372059a6030094dccced` at 2842
bytes as of 2026-12-22, previously `168c3161…` at 2552 bytes) — both are the callers' files, not this one.
Note the digests are recorded in *different* forms and a search that assumes one returns a false absence:
ZARC's snapshot register is a Git **blob SHA-1 plus byte length** inventory, while OAIF's freeze manifest is
a **sha256 plus byte length** inventory. Neither carries the org file's blob or sha256 (searching all three
tips for `20baec94ce2f` and `3c0094d9d590` returns only ZARC-Studio's
`docs/dependency-change-gate.md:471`, which *quotes* the older blob inside a dated 2026-12-19 re-measurement
paragraph; a quotation in prose is not a pin and it is left there as history).
ZARC's `tests/test_action_pin_consistency.py` asserts the *shape* of the caller's pin (full SHA, one
revision, org-owned, inside `.github/workflows/`) rather than the content or digest of the org file.
Re-derive with `git -C ZARC grep -oE '"[^"]*shared-free-quality-review[^"]*","[0-9a-f]{40}",[0-9]+' origin/main -- '*.json'`.

## Cross-repository Studio pin authority (measured, 2026-12-21)

This section records what the estate's only cross-repo Studio pin actually is and what it actually
gates, because the authority does not live here and this repository cannot be cited as its owner.

**There is no pin register in this repository.** `git ls-files` returns 10 files and none is a
register; `git log --all --oneline -- '**zarc-studio-pin.json'` is empty, so no revision of this
repository has ever carried that path. The single canonical register is
`.github/zarc-studio-pin.json` **in `zarc-labs/ZARC`**. Its `studio_commit` at `main` is
`5cda3b26631bc2c4fc565116d335d9ab58b26d51` (re-read 2026-12-21 with
`gh api repos/zarc-labs/ZARC/contents/.github/zarc-studio-pin.json?ref=main --jq .content | base64 -d`),
and the register is byte-identical at `pre-main`. **The value this section previously published,
`2cb55b137729ce684b75c53cb85be717954790ef`, is no longer in the register at all** — a code search for it
in `zarc-labs/ZARC` returns `total_count` **0**, not the "exactly one file" this document claimed. The
previous pass also asserted that `main` and `pre-main` "no longer name the same commit"; re-measured with
`git ls-remote --heads https://github.com/zarc-labs/ZARC` both are `cd1940d12c44eac93dfb2e5f6f9e233c2312c22a`,
so that retraction was itself overtaken and is withdrawn. Re-derive the register with
`git -C ZARC show origin/main:.github/zarc-studio-pin.json`.

**The authority is that file as read at a named ZARC ref — no SHA quoted anywhere in this document is a
live pin, and this section deliberately refuses to call any SHA "current".** Every value below is a dated
observation of the register at a ref, with the command that re-measures it; a pass that quotes one of
these SHAs without running the command is quoting a snapshot, not a pin. This is the standing form of
finding E-12: a superseded `studio_commit` was once published here as live, and the register moved while
the document did not.

Per field, measured against `.github/scripts/verify-studio-pin.sh` at the same revision:

| Field | What it gates |
| --- | --- |
| `studio_commit` — the field is the pin; at the ref above its value **measured** `5cda3b26631bc2c4fc565116d335d9ab58b26d51` | The Studio tree three ZARC jobs check out and run against with severity `error`: `verify-repository-inventory.yml`, `verify-studio-paired-native.yml` and the `verify-cross-repo-duplication` job of `verify-offline-review-gates.yml`. It is also the `ref:` of those Studio checkouts and the value the H-10 control asserts equals `git -C studio rev-parse HEAD`. This value **moved** twice since this section was written: from `fbc8c8dc0ed481b3e023985865a0938e8145cd10` to `2cb55b137729ce684b75c53cb85be717954790ef` (recorded by the previous pass) and thence to the value above. `2cb55b13…` is now **66** commits behind Studio `main` — past the 50 tolerance, which is why a stale register fails the gate rather than merely reading badly — and survives in **no** ZARC file. `fbc8c8dc…` survives in exactly **1** file, `docs/governance/prog-e/duplication-cross-repo-baseline.json`, as a dated scan-pin record. |
| `max_commits_behind_main` = `50` | The lag tolerance shared by all four jobs, measured against Studio **`main`**, not `pre-main`. Exceeding it is an `::error::` for `severity=error` and an `::warning::` for `severity=warn`. Value re-read from the register at the ref above, 2026-12-21T21:18Z. |
| `frozen_baselines["verify-studio-journeys.yml:legacy-browser"]` = `9ba97ed85997a7c002fce5f4be40e25dc737a5fb` | The Studio tree `verify-studio-journeys.yml` checks out instead of `studio_commit` (its legacy/portal tree was retired by Studio `122205d0`, so no current `main` revision can supply those scripts). Invoked with severity `warn`, so drift cannot fail a job. Measured lag against Studio `main` at this revision: **2706**, re-measured 2026-12-21 against Studio `main 6c5e8bd8811b950df7252a5e7bb46bd9cebf5b34` with `gh api repos/zarc-labs/ZARC-Studio/compare/9ba97ed85997a7c002fce5f4be40e25dc737a5fb...main --jq .ahead_by`; the figure is a property of a moving tip, so re-derive it rather than trusting the number. |

The gate encoded in the script is ancestry plus lag only. `verify-studio-pin.sh` performs a
`merge-base --is-ancestor <studio_commit> FETCH_HEAD` test against Studio `main` and a `rev-list --count`;
it never calls the Actions API, and **a green verdict is not part of the rule encoded in the register**,
whatever is expected of it in prose elsewhere. ZARC enforces greenness separately, beside that rule:
`.github/scripts/verify_studio_pin_green.py` queries the Actions API for the pinned revision, and
`verify-offline-review-gates.yml`, `verify-repository-inventory.yml` and `verify-studio-paired-native.yml`
each run it as an additional step (`verify-studio-journeys.yml` audits a frozen historical baseline and
warns by design); `tests/test_studio_pin_shared_gate.py` pins that fan-out.

Measured results for the pinned revision, 2026-12-21:

- `5cda3b26…` is an ancestor of Studio `main 6c5e8bd8811b950df7252a5e7bb46bd9cebf5b34`: **yes**; lag
  **10** of the 50 tolerance, inside it. Re-derive with
  `gh api repos/zarc-labs/ZARC-Studio/compare/5cda3b26631bc2c4fc565116d335d9ab58b26d51...main --jq '{ahead_by,behind_by,status}'`.
  The figure printed here decays as Studio `main` advances; the tolerance does not. The previously
  published `2cb55b13…` sits at **66** by the same command, i.e. outside tolerance.
- `gh api "repos/zarc-labs/ZARC-Studio/actions/runs?head_sha=5cda3b26631bc2c4fc565116d335d9ab58b26d51"`:
  **3** runs, all `completed/success` — "Consolidated main verification", "Push on main" and
  "Generated-surface drift gate". So the pinned revision is green on its own terms as well. Run counts
  belong to a revision, not to a branch, so this one is stable; the previous pass's "4 runs" described
  the superseded `fbc8c8dc…`.
- Studio `main` and `pre-main` now name the **same** commit, both `6c5e8bd8811b950df7252a5e7bb46bd9cebf5b34`
  (`git ls-remote --heads https://github.com/zarc-labs/ZARC-Studio`; two heads, both equal). The previous
  pass's claim that they diverged is withdrawn. The register measures against `main` in any case.

Consequence, stated plainly: **the register was updated in ZARC, not here, and this repository changed
none of it.** It is an ancestor, inside tolerance, and green at the value it now carries. ZARC `pre-main`
equals `main` at `cd1940d1…`, so the "two governance-only lanes ahead of main" ladder recorded in the
previous pass has closed. That is a reason to leave the pin alone from here, and in
any case this worktree could not have edited the register even if a change were warranted: the file is
in ZARC, and the delegated scope here is this repository only. Re-derive the lag with
`gh api repos/zarc-labs/ZARC-Studio/compare/5cda3b26631bc2c4fc565116d335d9ab58b26d51...main`.

Two related registers are deliberately left alone. `docs/governance/component-ownership-registry.json`
(in ZARC) carries a `bound_revisions` block whose `zarc_studio_main` is `9944724da405417140c670660f76036323dab529`
— a still-ancestor commit, re-measured 2026-12-21 at **393** behind Studio `main`
`6c5e8bd8811b950df7252a5e7bb46bd9cebf5b34` (the previous pass recorded 368, before that 315; every figure
is a snapshot of a moving tip, re-derive with
`gh api repos/zarc-labs/ZARC-Studio/compare/9944724da405417140c670660f76036323dab529...main --jq .ahead_by`).
It is a dated binding snapshot, not a live pin, and advancing it
mechanically would destroy what it records; the register's own `recorded` field is `2026-12-18`. That
same block carries `oaif_2_0_0_frozen_review_candidate` = `932cdee7…`, which is a historical anchor
rather than the revision ZARC consumes now that OAIF carries a 3.0.0 baseline — see
[profile/README.md](profile/README.md). Duplication was re-checked on the Studio-pin axis by code search
at ZARC `main` on 2026-12-21, and the result contradicts the previous record: the live pinned revision
`5cda3b26631bc2c4fc565116d335d9ab58b26d51` appears in exactly **1** file, the register
`.github/zarc-studio-pin.json` itself; `fbc8c8dc…` appears in exactly **1** file,
`docs/governance/prog-e/duplication-cross-repo-baseline.json`, where it is a dated scan-pin record
of the 2026-12-19 duplication extension and not a second live pin; and the revision this section
previously called live, `2cb55b13…`, appears in **0** files — the claim that it "appears in exactly one
file, the register itself" was false when next read. Re-derive each with
`gh api -X GET "search/code?q=<sha>+repo:zarc-labs/ZARC" --jq '{total_count,paths:[.items[].path]}'`.
The earlier pin `ff791807d560bf997780f740a1fa5927b6fa16d4` survives in **4** files — dated governance
records `docs/governance/delegated-decisions-2026-12-18.md`, `docs/governance/release-1.0.0-baseline-2026-12-18.md`,
`docs/governance/prog-e/duplication-cross-repo-baseline.json` and `tests/test_studio_pin_shared_gate.py`
— measured by the same search. That revision is also what the ZARC-Studio `v1.0.0` tag object
`cd41a66e719867bf0ab287bfec2d82cb34292615` peels to (re-verified 2026-12-21T21:18Z with
`gh api repos/zarc-labs/ZARC-Studio/git/tags/cd41a66e719867bf0ab287bfec2d82cb34292615 --jq .object.sha`),
so it is a historical anchor rather than a duplicate of anything live. No pass should state a
duplication count without naming the revision measured: the 2026-12-20 pass recorded the live pin as
appearing in two files, which was true while `fbc8c8dc…` was live and the duplication baseline carried
it, and no longer describes the register. No third Studio-pin register was added here.

Further org-wide CI beyond this read-only advisory check remains an open scope question. No decision
to adopt more shared CI has been taken, and none should be inferred from this section.

Provenance: DELEGATED_AGENT_EXECUTED_2026-12-18, measurements refreshed by
DELEGATED_AGENT_ESTATE_CONSOLIDATION_2026-12-19 and DELEGATED_AGENT_CROSSREPO_AUTHORITY_AUDIT_2026-12-19,
stale claims re-measured by DELEGATED_AGENT_DOTGITHUB_DOCS_REFRESH_2026-12-20, the 2026-12-21 pass
re-measured by DELEGATED_AGENT_DOTGITHUB_PROPER_2026-12-21, and the 2026-12-21 correctness pass
(branch model, Studio register, action pin alignment, signature and coverage counts) by
DELEGATED_AGENT_OPT_2026-12-21, and finding E-12 (a superseded `studio_commit` value published as
live) re-measured and restated by DELEGATED_AGENT_DOTGITHUB_STUDIO_PIN_AUTHORITY_2026-12-21.
Agent authorship is a provenance label, not an independent human review; no reviewer, approver or
review date is recorded here because none was supplied.
A maintenance hazard specific to this file: several of its statements are transcriptions of volatile
platform state (branch tips, lag counts, register values, run counts), and this pass demonstrated that
such a transcription can be falsified within hours — twice in one day in the branch-model case. Where a
number is kept here it is published with the command that re-derives it, so a reader can tell whether it
has decayed; a number in this repository without such a command beside it should be treated as
unverified. Statements about modal, certification or intent states ("advisory precisely so that",
"remains an open scope question") have no measurable referent, are neither true nor false as recorded,
and were deliberately left unedited rather than reworded.

## Dated correction 2026-12-28 — OAIF is at 6.0.0 and no freeze manifest path in this file resolves

This file's OAIF-facing passages describe the estate at 2026-12-21/22/24 revisions and are kept
unchanged above as dated observations. Two of their present-tense limbs no longer hold, and the
commands below are the claim:

- **`OAIF`'s published release is 6.0.0, not 2.0.0, 3.0.0 or 4.0.0.** Re-read 2026-12-28:
  `gh api repos/zarc-labs/OAIF/contents/VERSION?ref=main` is the 6-byte blob `6.0.0`, `main` is
  `8db91c4f068f02be5e23f890462ee686e042eb05` with tree `2118c0bc6ff61712f27c89dd71e4e1429db40672`, and
  `gh api repos/zarc-labs/OAIF/releases --jq '[.[].tag_name]'` returns `["v6.0.0","v4.0.0"]`. Both
  consumers now name that same commit: ZARC
  `src/engineering/integration/oaif/authority.json` carries `release: 6.0.0` and
  `source_commit: 8db91c4f068f02be5e23f890462ee686e042eb05`, and ZARC-Studio
  `docs/oaif-6.0.0-release-pin.json` carries the same commit and tree. The cross-repository divergence
  this file recorded — ZARC on a 2.0.0 freeze while OAIF `main` carried a 3.0.0 then 4.0.0 candidate —
  is closed by that migration, and it closed with the authorization gates still fail-closed
  (`consumer_cutover: NOT_AUTHORIZED`, `normative_admission: NOT_APPROVED`,
  `release_authorization: NOT_GRANTED`, `independent_review: NOT_RUN`, `rights_clearance: NOT_RECORDED`),
  so alignment on a revision is not admission of a contract.
- **Every `governance/baseline-<version>.json` path cited in this file is dead.** This file names
  `OAIF`'s `governance/baseline-3.0.0.json` (with a sha256 digest recorded 2026-12-22) and
  [profile/README.md](profile/README.md) names `governance/baseline-4.0.0.json` as current as read
  2026-12-24. At today's `main`, **neither resolves**:
  `gh api "repos/zarc-labs/OAIF/contents/governance?ref=main" --jq '.[].name' | grep -c baseline` returns
  **0**. The probe that replaces both sentences is that same listing command; the edition declaration
  now lives at `edition6/release.json`. The positive control that the probe resolves at all is
  `gh api repos/zarc-labs/OAIF/contents/governance/release-gates.json?ref=main --jq .size`, which returns
  1081 in the same block.
- **The organization holds six repositories, two of which this file never counted.** `OAIF-verification`
  and `zarc-master-srs` are both public with `main` as their default branch. `OAIF-verification`
  `main` is `e3abfa19259351655c8884bd89a5faec5eea93ac`; its `source-lock.json` pins OAIF
  `375c31866d393bcd2ff56307db25efa4daa2400f` for the *historical* reference job (a revision whose own
  `VERSION` read 4.0.0), while its separate `edition-six-main` job checks out OAIF `main` and refuses to
  run unless `VERSION` is `6.0.0` and `edition6/release.json` is `version 6.0.0` / `format oaif/6.0.0`;
  that workflow is `completed/success` at its own tip (run `52265273985`). So the demonstration edition
  is executed there rather than only named.
- **Two OAIF release tags and one OAIF release are no longer on the remote.**
  `git ls-remote --tags https://github.com/zarc-labs/OAIF` returns exactly three refs (`v4.0.0`,
  `v5.0.0`, `v6.0.0`) and **no peeled `^{}` line for any of them**, so unlike the annotated tags this
  file and [profile/README.md](profile/README.md) describe, the current OAIF release tags are
  **lightweight**. `refs/tags/v1.0.0` and `refs/tags/v3.0.0` are absent, and release `488208468`
  (`v1.0.0`, 7 assets as recorded 2026-12-21) returns 404. Their tag *objects* still resolve
  (`git/tags/3ddcf0054d429db7dd034725ee8e94c7d607147b` → commit `234a1cda7b0d42c626701588124e78bac6c4bc66`;
  `git/tags/1ffb4759d2ac4b617117cea832369ca5490dd888` → `ecc5732910b31f8d948769e92dbae208250ad9d4`, both
  re-derived with `gh api repos/zarc-labs/OAIF/git/tags/<object>`), so the historical citations in this
  file remain
  reachable by SHA even though no tag name reaches them. The `v1.0.0` tags in ZARC (`f71a559f…`) and
  ZARC-Studio (`cd41a66e…`) were re-read the same day and remain annotated refs peeling to the recorded
  commits; the loss is confined to the OAIF namespace. This pass created, moved, restored or deleted no
  tag and no release, and restoring any of them is an owner act, not a documentation act.

Provenance: DELEGATED_AGENT_GENESIS_2026-12-28. Review status NOT_RECORDED; an agent review cannot
satisfy a human review requirement. No release, tag, approval, sign-off or qualification was created or
implied by this correction.

## Dated correction 2026-12-28 (later revision) — OAIF publishes 6.0.1, its two consumers no longer agree, and the verifier's edition predicate changed

The section above was merged at 2026-12-28T20:43Z and is retained unchanged as a dated observation. Three of its
limbs were overtaken inside the following two hours, all of them consequences of the OAIF `v6.0.1` publication
recorded in [zarc-labs/OAIF issue #513](https://github.com/zarc-labs/OAIF/issues/513). Re-derived from the
remote, not from a clone:

- **The published release is `6.0.1`, not `6.0.0`.** `gh api repos/zarc-labs/OAIF/contents/VERSION?ref=main` is
  the 6-byte blob `6.0.1`; `main` is `199f84ab896dd1eb1951c6a864948dd8dff081de` with tree
  `00510ab67acf21a4affe20ae2d5c22d07e85c22f`; `gh api repos/zarc-labs/OAIF/releases --jq '[.[].tag_name]'`
  returns `["v6.0.1","v6.0.0","v4.0.0"]` and `releases/latest` is `v6.0.1`. The tag points at
  `1114e5a2ac7ad6d445b9a4d613cb460302673de8`, which is **behind `main`** — the released subject is a revision,
  not a moving tip. `v6.0.0` still resolves to `b78f386513d1b143edf129ffbe020ed0db838687` with its original
  315,134-byte asset: neither retargeted nor rebuilt. The lightweight-tag finding above stands, and its count is
  now four refs with still no peeled `^{}` line — probe `git ls-remote --tags https://github.com/zarc-labs/OAIF`.
- **Consumer alignment is gone, in the measuring, not in the tree.** ZARC
  `src/engineering/integration/oaif/authority.json` at `main` still states `release: 6.0.0` with
  `source_commit: 8db91c4f068f02be5e23f890462ee686e042eb05`, while ZARC-Studio
  `docs/oaif-6.0.0-release-pin.json` at `main` states `commit: 154a7585881b06a0e45547a9b7536eec277e62d3` /
  `tree: 6b3383249af01d112cf28739d8de2ceb5b4786de` with `release_version: 6.0.0`. So "both consumers now name
  that same commit" no longer holds: the two pins name **different** OAIF revisions and neither names the
  released subject `1114e5a`. Both are revision-bound pins, so `v6.0.1` breaks neither — it leaves each
  describing an older subject, and Studio's `154a758` was the review subject that the release merge voided.
  Re-adoption in either repository is an owner decision owned by those repositories' lanes; this pass wrote
  nothing to either.
- **The verifier stopped hard-coding the edition.** `OAIF-verification` `main` is
  `e46f7f6dbc4040c0819d9e005172fd458fe095f4` (the reading above, `e3abfa19259351655c8884bd89a5faec5eea93ac`, is
  superseded) and is green at its own tip: run `52379339607`, `OAIF external reference verification`, `push`,
  completed/success. Its `edition-six-main` job no longer refuses unless `VERSION` is the literal `6.0.0`: it
  reads the edition from `edition6/release.json` and requires `VERSION == version`,
  `proposedTag == "v" + version`, the version inside the band derived from `format`, and
  `format == "oaif/6.0.0"` (`.github/workflows/reference-verification.yml:128-133`). The literal survives only on
  the contract-identity limb, which is what consumers validate — so a patch release moves `VERSION` without
  moving the interface identity. Synthetic refusal controls in that repo went nine → thirteen with the change.
- **What did not move, and is the point.** `edition6/release.json` at OAIF `main` still reads
  `publication: "blocked"` with `independentReview`, `rights` and `owner` all `"pending"`, and the shipped
  `OAIF-6.0.1.zip` (349,333 B, `sha256:a37e22fa042b4631cbefda4a3c47fb61465ff70d16333039b9f01f60cdffeb8a`) carries
  the same values. `v6.0.1` is an owner-directed waiver, not an independent review and not a rights decision, so
  the five `NOT_*` / `NOT_AUTHORIZED` limbs quoted above remain exactly as recorded. The review subject bound to
  `154a758` was voided by the merge that made the release; the live subject is `1114e5a` with
  `subjectDigest sha256:b3b29df1448932049885b23bc1cc971b35b39e52a4263d8d169054102738067f`.

Provenance: DELEGATED_AGENT_GENESIS_2026-12-28. Review status NOT_RECORDED; an agent review cannot satisfy a
human review requirement. No release, tag, approval, sign-off or qualification was created or implied by this
correction.
