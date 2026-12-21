# zarc-labs

ZARC Labs is an independent software engineering organization building public, vendor-neutral projects for software-defined vehicles: embedded systems, engineering interfaces, and vehicle software verification. This repository holds the organization profile, community documents, organization-wide issue templates, and one optional read-only advisory workflow that repositories may call by pinned commit.

Start with the [organization profile](profile/README.md).

- Organization profile page: [profile/README.md](profile/README.md)
- Organization-wide matters: [CONTRIBUTING.md](CONTRIBUTING.md)
- Security reporting routes per repository: [SECURITY.md](SECURITY.md)
- Code of conduct: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- Issue templates for org-wide matters: [.github/ISSUE_TEMPLATE/](.github/ISSUE_TEMPLATE/)

## Community documents are org-level fallbacks, not the governing copies

GitHub serves `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md` and `LICENSE` from this repository
only where a project repository does not carry its own. All three product repositories carry their own
copy of each, so the copies published here are dormant defaults. They are **not** byte-identical to
those copies and were never intended to be: measured 2026-12-21 by blob SHA, all four versions of every
file differ.

| File | this repo | ZARC | ZARC-Studio | OAIF |
| --- | --- | --- | --- | --- |
| `CONTRIBUTING.md` | `ffc4279` | `94e29c1` | `336ba04` | `4d538b2` |
| `SECURITY.md` | `82b823e` | `162aba9` | `0ed4b86` | `65f6be3` |
| `CODE_OF_CONDUCT.md` | `c824088` | `a7fcdbd` | `4566a40` | `944a88f` |

Each project's own copy governs that project. Do not read the copy here as an org-wide standard, and do
not assume one repository's text applies to another. This is recorded rather than reconciled, because
harmonising four intentionally project-specific documents would erase the differences that make each
one correct. Re-derive any row with
`gh api repos/zarc-labs/<repo>/contents/<file>?ref=main --jq .sha`.
**Correction (finding E-12 census, 2026-12-21T21:18Z):** the `this repo` cell for `CONTRIBUTING.md`
previously read `f44c121`; further commits to this repository's `CONTRIBUTING.md` landed after that
figure was written, and at this repository's `main` tip — `e14f9a252bf28a777980379960cce6096c4b7511` at
measurement — the blob is `ffc4279` (`git hash-object CONTRIBUTING.md` at that revision). The eleven
other cells were re-measured at the same instant against the three product repositories' then-current
`main` tips and all still matched, and the "all four versions of every file differ" sentence above was
re-tested against all twelve values and holds. The superseded `f44c121` is retained in this correction
so the table's own drift stays auditable; treat every cell as a dated observation re-derivable by the
command above, not as a standing fact.

## Verification model

This repository hosts one workflow: `.github/workflows/shared-free-quality-review.yml`, a read-only
advisory quality check. Measured at `main` on 2026-12-21, `.github/workflows/` contains that single file
(5190 bytes, blob `3c0094d9d590e6c8cb2e30a5226bbe1e4ccbebe8`). The Actions API also lists a second entry,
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

Measured on 2026-12-21 at `origin/main` of ZARC `da179a54d9762988130ab70211b6005f2b565a78`,
ZARC-Studio `31109ea1621417233bd7bfd58a0125c566d003af` and OAIF `6724cbacfdce9e04fba6f257abe58d9b85117a29`.
**This corrects the previous pass**, which recorded 2026-12-20 tips and asserted that "`pre-main` now names
the same commit as `main` in each repository, so one measurement covers both branches". **That assertion is
false of all three repositories today and is retracted**: `main` and `pre-main` name different commits in
each — ZARC `da179a54` / `ae50daa6587e758b3d9e6fbc29957009bf897c48`, ZARC-Studio `31109ea1` /
`be099930c94ab5d97831c2bb529bf3003381b049`, OAIF `6724cbac` / `e7fee4a4dab414bb499fe3644e58091c53c3fe23` —
so a measurement of one branch no longer covers the other and both must be read. (OAIF `pre-main` is a
live parallel campaign's integration base and moved twice inside this measurement window, from
`9540a15524f90bdb5ca38d59b2279185bed06eec` to the value above; it is 9 commits ahead of `main`, 0 behind,
8 files changed. That pair is therefore a moving target and must be re-read, never trusted from a record.)
(ZARC-Studio's two tips
are nevertheless **tree-identical**, both `eedbcb6a1e69b5ecd0305c403b9d71c01ad08918`, because `main`'s last
three commits are merges of `pre-main` and the diff between them is 0 files; ZARC and OAIF diverge in
content, their trees being `626ab6a6`/`75044220` and `3d2dcee2`/`7d65b973` respectively.) The caller files
have moved with the tips and are no longer one shared blob:

- All three product repositories carry exactly one caller, at the same path
  `.github/workflows/shared-free-quality-review.yml`, and each pins it by full commit SHA to
  `zarc-labs/.github/.github/workflows/shared-free-quality-review.yml@c274b6b43efcc26043f8bc4026ad30e547c53c19`.
  OAIF's caller landed in zarc-labs/OAIF#226, so the adoption requested in issue #11 is complete and no
  repository's adoption remains outstanding. All three still delegate to the same pinned revision, re-read
  per repository on 2026-12-21, and no two callers are byte-identical: the ZARC-Studio file is the bare
  form (blob `83e1acfc4090cc937a9aee4be9be56b4acffce06`, 264 bytes), while the ZARC file (blob
  `62adf643890cc62d2dc26d59420e6c93f200a9e7`, 1572 bytes) and the OAIF file (blob
  `92f5d4473236b1d70d1eef099f9d6a9af3d8bfc1`, 2552 bytes) each carry their own dispatch-only explanatory
  prose. The ZARC-Studio and ZARC blobs are **unchanged** from the 2026-12-20 pass; OAIF's has moved from
  `c5884f1f403f9124dfb2a776dd3224ff970fc961` to `92f5d447…` at an unchanged 2552 bytes, and its delegated
  revision is still `c274b6b4…`, so the change is prose inside the caller, not a moved pin.
- Every other `uses:` reference is either a same-repository reusable workflow
  (`./.github/workflows/*.yml`) or a third-party action pinned to a full 40-hex commit SHA.
  Anchored reference counts at the `main` tips named above, re-measured 2026-12-21:
  ZARC 273 (59 same-repo, 1 org, 213 third-party), ZARC-Studio 129 (25 same-repo, 1 org,
  103 third-party), OAIF **19** (0 same-repo, 1 org, 18 third-party). ZARC and ZARC-Studio are
  **unchanged** from the 2026-12-20 pass; OAIF's figure moved from 9 to 19 because its workflow set grew
  from 3 files to 7, not because a pin moved. Zero unpinned third-party references
  in all three repositories; the only references without a commit SHA are the same-repository workflow
  calls, which GitHub resolves inside the same checkout. Re-derive the floating-pin test with
  `git -C <repo> grep -hoE "^[[:space:]]*-?[[:space:]]*uses:[[:space:]]*[^ {]+" origin/main -- .github/workflows | sed -E 's/.*uses:[[:space:]]*//' | grep -v '^\./' | grep -vE '@[0-9a-f]{40}$'`:
  it returns nothing in every case, so there is **no floating branch-pin in the estate**. The only non-SHA
  `uses:`-shaped text in the whole set is prose inside a comment in ZARC `verify-j1939-virtual.yml:45`,
  which the anchored pattern excludes and which GitHub never resolves. **Scope of this pass, stated
  rather than assumed:** the 2026-12-21 reference census — the 273 / 129 / 19 counts above — was run at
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
`main`. There is no org-level `CODEOWNERS` (404 from the contents API) and no commit signing:
`git log --format='%G?'` returns `N` for every agent-authored commit and `E` for GitHub's merge commits,
never `G`. The host Git identity is a human account, so an agent commit here carries that human's name
and address unless `GIT_AUTHOR_*`/`GIT_COMMITTER_*` are set explicitly — which is why the identity and
the `Provenance:` trailer below are declared by convention and cannot be verified cryptographically.
No claim in this repository should be read as independently attested on the strength of that protection.

The action-version skew recorded here on 2026-12-18 has since been normalized across the three
product repositories and is corrected as of 2026-12-19: `actions/checkout`, `setup-node`,
`setup-python`, `upload-artifact`, `upload-pages-artifact` and `deploy-pages` each resolve to a single
pinned SHA used identically by ZARC and ZARC-Studio, and the two SHAs this section previously named as
skew examples (`11bd71901bbe5b1630ceea73d27597364c9af683` and `fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09`)
have zero occurrences in the workflow sets of all three repositories. Re-measured on 2026-12-19 at
11:20Z with `git -C <repo> grep -hoE "actions/checkout@[0-9a-f]{40}" origin/main -- .github/workflows`:
all three resolve to the one SHA `3d3c42e5aac5ba805825da76410c181273ba90b1`. Every reference was pinned
before and after that normalization, so none was ever a supply-chain defect.

That normalization does **not** cover this repository, and the sentence above must not be read as
claiming it does. The shared workflow published here — `.github/workflows/shared-free-quality-review.yml`
at `main`, blob `3c0094d9d590e6c8cb2e30a5226bbe1e4ccbebe8` — still pins
`actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683` at line 17, i.e. the very revision the
product repositories retired. Re-verified 2026-12-21: all three product repositories resolve
`actions/checkout` to the single SHA `3d3c42e5aac5ba805825da76410c181273ba90b1` and this file still
resolves to `11bd71901…`, so the skew is unchanged. It is a full 40-hex SHA, so it is not a floating pin
and it is not a supply-chain defect; it is a lagging pinned version, and it is the version every product
repository executes whenever the advisory caller is dispatched. Aligning it is a change to this file's
`uses:` line and is not made here, because this workflow is consumed by all three repositories and the
programme does not authorise an agent to move a shared consumed revision unilaterally. Moving it here
alone would also be inert: the callers pin `c274b6b4…`, so they would keep executing the old revision
until each caller were re-pinned, which is a change to three other repositories. The decision is
recorded and handed back rather than taken silently.

## Cross-repository Studio pin authority (measured, 2026-12-21T21:18Z)

This section records what the estate's only cross-repo Studio pin actually is and what it actually
gates, because the authority does not live here and this repository cannot be cited as its owner.

**There is no pin register in this repository.** `git ls-files` returns 10 files and none is a
register; `git log --all --oneline -- '**zarc-studio-pin.json'` is empty, so no revision of this
repository has ever carried that path. The single canonical register is
`.github/zarc-studio-pin.json` **in `zarc-labs/ZARC`**.

**The authority is that file as read at a named ZARC ref — no SHA quoted anywhere in this document
is a live pin, and this section deliberately refuses to call any SHA "current".** Every value below
is a dated observation of the register at a ref, with the command that re-measures it; a pass that
quotes one of these SHAs without running the command is quoting a snapshot, not a pin. Measured
2026-12-21T21:18Z, ZARC `main` and `pre-main` both name `cd1940d12c44eac93dfb2e5f6f9e233c2312c22a`
(re-derive with `git ls-remote https://github.com/zarc-labs/ZARC refs/heads/main refs/heads/pre-main`),
so the register content is identical at both by identity of commit, and at that ref the register
names `studio_commit` = `5cda3b26631bc2c4fc565116d335d9ab58b26d51` (Studio merge of ZARC-Studio#867,
committer date 2026-12-21T17:40:45Z), `max_commits_behind_main` = `50`, and frozen baseline
`9ba97ed85997a7c002fce5f4be40e25dc737a5fb`. Re-derive with
`gh api repos/zarc-labs/ZARC/contents/.github/zarc-studio-pin.json?ref=main --jq .content | base64 -d`.

**This supersedes the same-day passage of this section, which is retained here as what it was: a
dated observation, not the pin.** That pass recorded the register as carrying
`studio_commit` = `2cb55b137729ce684b75c53cb85be717954790ef` at both ZARC tips and called it
"the live pinned revision", with lag 41 of 50 and 3 green Actions runs, and it recorded ZARC `main`
`da179a54…` and `pre-main` `ae50daa6…` as diverging. None of that is the live state at this
pass's measurement instant: the register has moved to `5cda3b26…`; `2cb55b13…` now appears in
**zero** files in the ZARC tree (`gh api "search/code?q=2cb55b137729ce684b75c53cb85be717954790ef+repo:zarc-labs/ZARC"`
returned total_count **0** at 2026-12-21T21:18Z), and against Studio `main` it sits **66** commits
back — **beyond the register's own 50-commit tolerance** — so even its "ancestor inside tolerance"
relation would no longer hold (`gh api repos/zarc-labs/ZARC-Studio/compare/2cb55b137729ce684b75c53cb85be717954790ef...main`).
`2cb55b13…` remains a reachable, real Studio commit (merge of ZARC-Studio#855, 2026-12-20T02:40:50Z);
what this document no longer asserts is that it is *what the estate pins*. The branch-relation claim
likewise moved inside the same day: at 21:18Z ZARC's two heads are equal again, as the 16:31Z
re-measurement recorded in [CONTRIBUTING.md](CONTRIBUTING.md) had already shown. Three different
"current" branch models were recorded on 2026-12-21 alone — which is why every relationship below is
an instant plus a command, and the register file is the only cited authority.

Per field, as re-read from the register at ZARC `main` = `pre-main` = `cd1940d12c44eac93dfb2e5f6f9e233c2312c22a` at 2026-12-21T21:18Z, with the gate semantics verified against `.github/scripts/verify-studio-pin.sh`, `verify_studio_pin_green.py` and `tests/test_studio_pin_shared_gate.py` — all three re-confirmed present at that ref:

| Field | What it gates |
| --- | --- |
| `studio_commit` — the field is the pin; at the ref above its value **measured** `5cda3b26631bc2c4fc565116d335d9ab58b26d51` | The Studio tree three ZARC jobs check out and run against with severity `error`: `verify-repository-inventory.yml`, `verify-studio-paired-native.yml` and the `verify-cross-repo-duplication` job of `verify-offline-review-gates.yml`. It is also the `ref:` of those Studio checkouts and the value the H-10 control asserts equals `git -C studio rev-parse HEAD`. Succession, each value a dated observation and none of them a standing pin: `5cda3b26…` (measured 2026-12-21T21:18Z) supersedes `2cb55b13…` (recorded earlier the same day by the pass this section corrects), which superseded `fbc8c8dc…` (2026-12-20 pass; survives in the dated scan-pin record below). Re-read the live value with `gh api repos/zarc-labs/ZARC/contents/.github/zarc-studio-pin.json?ref=main --jq .content | base64 -d`. |
| `max_commits_behind_main` = `50` | The lag tolerance shared by all four jobs, measured against Studio **`main`**, not `pre-main`. Exceeding it is an `::error::` for `severity=error` and an `::warning::` for `severity=warn`. Value re-read from the register at the ref above, 2026-12-21T21:18Z. |
| `frozen_baselines["verify-studio-journeys.yml:legacy-browser"]` = `9ba97ed85997a7c002fce5f4be40e25dc737a5fb` | The Studio tree `verify-studio-journeys.yml` checks out instead of `studio_commit` (its legacy/portal tree was retired by Studio `122205d0b2056c87cc09400a0437cbd3e91b8b1a`, so no current `main` revision can supply those scripts). Invoked with severity `warn`, so drift cannot fail a job. The key and value are unchanged in the register at the ref above (2026-12-21T21:18Z). Measured lag against Studio `main 6c5e8bd8811b950df7252a5e7bb46bd9cebf5b34`: **2706**, re-derive with `gh api "repos/zarc-labs/ZARC-Studio/compare/9ba97ed85997a7c002fce5f4be40e25dc737a5fb...main"`; the same day's earlier passes recorded 2628 and 2681 at then-current tips and are superseded by the command, not by this number. |

The gate encoded in the script is ancestry plus lag only. `verify-studio-pin.sh` performs a
`merge-base --is-ancestor <studio_commit> FETCH_HEAD` test against Studio `main` and a `rev-list --count`;
it never calls the Actions API, and **a green verdict is not part of the rule encoded in the register**,
whatever is expected of it in prose elsewhere. ZARC enforces greenness separately, beside that rule:
`.github/scripts/verify_studio_pin_green.py` queries the Actions API for the pinned revision, and
`verify-offline-review-gates.yml`, `verify-repository-inventory.yml` and `verify-studio-paired-native.yml`
each run it as an additional step (`verify-studio-journeys.yml` audits a frozen historical baseline and
warns by design); `tests/test_studio_pin_shared_gate.py` pins that fan-out.

Measured results for the value the register names at the ref above, 2026-12-21T21:18Z (each figure
below re-measures in one command; none should be trusted from this file):

- `5cda3b26631bc2c4fc565116d335d9ab58b26d51` is an ancestor of Studio `main`
  `6c5e8bd8811b950df7252a5e7bb46bd9cebf5b34` — re-derive the head with
  `git ls-remote https://github.com/zarc-labs/ZARC-Studio refs/heads/main`, the relation with
  `gh api repos/zarc-labs/ZARC-Studio/compare/5cda3b26631bc2c4fc565116d335d9ab58b26d51...main`
  (`status: ahead`, `behind_by 0`, `ahead_by 10` at the instant) — so lag **10** of the 50 tolerance.
  The margin re-widened from the 41 the corrected pass recorded because the register was refreshed
  toward Studio `main` the same day; as the earlier pass's own note stands, the margin is a
  decaying measured quantity, and only the command states it live.
- `gh api "repos/zarc-labs/ZARC-Studio/actions/runs?head_sha=5cda3b26631bc2c4fc565116d335d9ab58b26d51"`:
  **3** runs, all `completed/success` — "Consolidated main verification", "Push on main" and
  "Generated-surface drift gate". Greenness at the pinned revision is a separate, re-runnable
  measurement, not part of the register's encoded rule (above). The corrected pass recorded 3 runs
  at the then-recorded `2cb55b13…`, and the 2026-12-20 pass 4 at `fbc8c8dc…`; different revisions
  have different run sets — none of those counts describes the current pin.
- Studio `pre-main` names the **same** commit as `main` at this instant (`6c5e8bd8…` for both,
  re-derive with `git ls-remote https://github.com/zarc-labs/ZARC-Studio refs/heads/main refs/heads/pre-main`).
  The corrected pass recorded the two as diverging-but-tree-identical (`31109ea1…` / `be099930…`,
  tree `eedbcb6a…`), and the 16:31Z pass in CONTRIBUTING.md recorded `pre-main` as absent — all three
  states were observed the same day, which is the standing proof that a branch-relation sentence
  without its command is a snapshot. The register measures against `main` in any case.

Consequence, stated plainly: **the register needs no update and was not changed by this
repository.** At the measured instant the value it names is an ancestor of Studio `main`, inside
tolerance, and green on the separate check. Whether ZARC's own consolidated verdict has settled at
`cd1940d12c44eac93dfb2e5f6f9e233c2312c22a` is a ZARC-side measurement this document does not assert
(re-derive with `gh api "repos/zarc-labs/ZARC/actions/runs?head_sha=cd1940d12c44eac93dfb2e5f6f9e233c2312c22a"`);
the corrected pass's statement that the ZARC ladder was in flight between `da179a54…` and
`ae50daa6…` is superseded at this instant by the two heads naming one commit, as the commands show.
That is a reason to leave the pin alone from here, and in any case this worktree could not have
edited the register even if a change were warranted: the file is in ZARC, and the delegated scope
here is this repository only. Re-derive the live pin and its lag with
`gh api repos/zarc-labs/ZARC/contents/.github/zarc-studio-pin.json?ref=main --jq .content | base64 -d`
followed by the compare command above, substituting the value the register names.

Two related registers are deliberately left alone. `docs/governance/component-ownership-registry.json`
(in ZARC) carries a `bound_revisions` block whose `zarc_studio_main` is `9944724da405417140c670660f76036323dab529`
— a still-ancestor commit, re-measured 2026-12-21 at **368** behind Studio `main` `31109ea1…` (the
previous pass recorded 315). It is a dated binding snapshot, not a live pin, and advancing it
mechanically would destroy what it records; the register's own `recorded` field is `2026-12-18`. That
same block carries `oaif_2_0_0_frozen_review_candidate` = `932cdee7…`, which is a historical anchor
rather than the revision ZARC consumes now that OAIF carries a 3.0.0 baseline — see
[profile/README.md](profile/README.md). Duplication was re-checked on the Studio-pin axis by code search
at ZARC `main` on 2026-12-21T21:18Z: the value the register names — `5cda3b26…` — appears in exactly
**one** file, the register `.github/zarc-studio-pin.json` itself (`gh api "search/code?q=5cda3b26631bc2c4fc565116d335d9ab58b26d51+repo:zarc-labs/ZARC"`
→ total_count 1); `2cb55b13…`, which the corrected pass published as "the live pinned revision", now
appears in **zero** files — it left the ZARC tree entirely between the two passes, which is exactly
how a prose pin rots silently: the register moved and the document did not; the superseded `fbc8c8dc…`
appears in exactly **one** file, `docs/governance/prog-e/duplication-cross-repo-baseline.json`, where
it is a dated scan-pin record of the 2026-12-19 duplication extension and not a second live pin. The
2026-12-20 pass recorded the live pin as appearing in two files; that was true while `fbc8c8dc…` was
live and the duplication baseline carried it, and no pass should state a duplication count without
naming the revision measured. Re-run any of these with
`gh api "search/code?q=<40-hex-studio-sha>+repo:zarc-labs/ZARC"`. The earlier pin
`ff791807d560bf997780f740a1fa5927b6fa16d4` — which remains what the ZARC-Studio `v1.0.0` tag object
`cd41a66e719867bf0ab287bfec2d82cb34292615` peels to (re-verified 2026-12-21T21:18Z with
`gh api repos/zarc-labs/ZARC-Studio/git/tags/cd41a66e719867bf0ab287bfec2d82cb34292615 --jq .object.sha`)
— survives only in dated governance records and `tests/test_studio_pin_shared_gate.py`. No third
Studio-pin register was added here.

Further org-wide CI beyond this read-only advisory check remains an open scope question. No decision
to adopt more shared CI has been taken, and none should be inferred from this section.

Provenance: DELEGATED_AGENT_EXECUTED_2026-12-18, measurements refreshed by
DELEGATED_AGENT_ESTATE_CONSOLIDATION_2026-12-19 and DELEGATED_AGENT_CROSSREPO_AUTHORITY_AUDIT_2026-12-19,
stale claims re-measured by DELEGATED_AGENT_DOTGITHUB_DOCS_REFRESH_2026-12-20, the 2026-12-21 pass
re-measured by DELEGATED_AGENT_DOTGITHUB_PROPER_2026-12-21, and finding E-12 (a superseded
`studio_commit` value published as live) re-measured and restated by
DELEGATED_AGENT_DOTGITHUB_STUDIO_PIN_AUTHORITY_2026-12-21.
Agent authorship is a provenance label, not an independent human review; no reviewer, approver or
review date is recorded here because none was supplied.
