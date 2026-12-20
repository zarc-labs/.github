# zarc-labs

ZARC Labs is an independent software engineering organization building public, vendor-neutral projects for software-defined vehicles: embedded systems, engineering interfaces, and vehicle software verification. This repository holds the organization profile, community documents, organization-wide issue templates, and one optional read-only advisory workflow that repositories may call by pinned commit.

Start with the [organization profile](profile/README.md).

- Organization profile page: [profile/README.md](profile/README.md)
- Organization-wide matters: [CONTRIBUTING.md](CONTRIBUTING.md)
- Security reporting routes per repository: [SECURITY.md](SECURITY.md)
- Code of conduct: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- Issue templates for org-wide matters: [.github/ISSUE_TEMPLATE/](.github/ISSUE_TEMPLATE/)

## Verification model

This repository hosts one workflow: `.github/workflows/shared-free-quality-review.yml`, a read-only
advisory quality check. Measured at `main` on 2026-12-19, `.github/workflows/` contains that single file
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

Measured on 2026-12-20 at `origin/main` of ZARC `a47c7b3d35bf0d994e8e7ca3cf392ce9650a7b92`,
ZARC-Studio `89488aa12039b866cdf0a2eb81c331fd1f3d40f2` and OAIF `02753d8d63fcf219393ca31e1faf582eb343d764`
(all three tips have moved since the 2026-12-19 pass recorded here, and `pre-main` now names the same
commit as `main` in each repository, so one measurement covers both branches; the caller files have moved
with the tips and are no longer one shared blob):

- All three product repositories carry exactly one caller, at the same path
  `.github/workflows/shared-free-quality-review.yml`, and each pins it by full commit SHA to
  `zarc-labs/.github/.github/workflows/shared-free-quality-review.yml@c274b6b43efcc26043f8bc4026ad30e547c53c19`.
  OAIF's caller landed in zarc-labs/OAIF#226, so the adoption requested in issue #11 is complete and no
  repository's adoption remains outstanding. All three delegate to the same pinned revision, and no two
  callers are now byte-identical: the ZARC-Studio file is the bare form (blob
  `83e1acfc4090cc937a9aee4be9be56b4acffce06`, 264 bytes), while the ZARC file (blob
  `62adf643890cc62d2dc26d59420e6c93f200a9e7`, 1572 bytes) and the OAIF file (blob
  `c5884f1f403f9124dfb2a776dd3224ff970fc961`, 2552 bytes) each carry their own dispatch-only
  explanatory prose.
- Every other `uses:` reference is either a same-repository reusable workflow
  (`./.github/workflows/*.yml`) or a third-party action pinned to a full 40-hex commit SHA.
  Anchored reference counts at those revisions, re-measured 2026-12-20:
  ZARC 273 (59 same-repo, 1 org, 213 third-party), ZARC-Studio 129 (25 same-repo, 1 org,
  103 third-party), OAIF 9 (0 same-repo, 1 org, 8 third-party). Zero unpinned third-party references
  in all three repositories; the only references without a commit SHA are the same-repository workflow
  calls, which GitHub resolves inside the same checkout. Re-derive the floating-pin test with
  `git -C <repo> grep -hoE "^[[:space:]]*-?[[:space:]]*uses:[[:space:]]*[^ {]+" origin/main -- .github/workflows | sed -E 's/.*uses:[[:space:]]*//' | grep -v '^\./' | grep -vE '@[0-9a-f]{40}$'`,
  run at both `main` and `pre-main` of all three repositories (the two branches currently name the same
  commit in each, so one measurement per repository covers both): it returns nothing in every case, so
  there is **no floating branch-pin in the estate**. The only non-SHA `uses:`-shaped text in the whole
  set is prose inside a comment in ZARC `verify-j1939-virtual.yml:45`, which the anchored pattern
  excludes and which GitHub never resolves.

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
product repositories retired. It is a full 40-hex SHA, so it is not a floating pin and it is not a
supply-chain defect; it is a lagging pinned version, and it is the version every product repository
executes whenever the advisory caller is dispatched. Aligning it is a change to this file's `uses:`
line and is not made here, because this workflow is consumed by all three repositories and the
programme does not authorise an agent to move a shared consumed revision unilaterally.

## Cross-repository Studio pin authority (measured, 2026-12-19)

This section records what the estate's only cross-repo Studio pin actually is and what it actually
gates, because the authority does not live here and this repository cannot be cited as its owner.

**There is no pin register in this repository.** `git ls-files` returns 10 files and none is a
register; `git log --all --oneline -- '**zarc-studio-pin.json'` is empty, so no revision of this
repository has ever carried that path. The single canonical register is
`.github/zarc-studio-pin.json` **in `zarc-labs/ZARC`** (identical at ZARC `main` and `pre-main`, which
both name `a47c7b3d35bf0d994e8e7ca3cf392ce9650a7b92` at measurement time). Re-derive with
`MSYS_NO_PATHCONV=1 git -C ZARC show origin/pre-main:.github/zarc-studio-pin.json`.

Per field, measured against `.github/scripts/verify-studio-pin.sh` at the same revision:

| Field | What it gates |
| --- | --- |
| `studio_commit` = `fbc8c8dc0ed481b3e023985865a0938e8145cd10` | The Studio tree three ZARC jobs check out and run against with severity `error`: `verify-repository-inventory.yml`, `verify-studio-paired-native.yml` and the `verify-cross-repo-duplication` job of `verify-offline-review-gates.yml`. It is also the `ref:` of those Studio checkouts and the value the H-10 control asserts equals `git -C studio rev-parse HEAD`. |
| `max_commits_behind_main` = `50` | The lag tolerance shared by all four jobs, measured against Studio **`main`**, not `pre-main`. Exceeding it is an `::error::` for `severity=error` and an `::warning::` for `severity=warn`. |
| `frozen_baselines["verify-studio-journeys.yml:legacy-browser"]` = `9ba97ed85997a7c002fce5f4be40e25dc737a5fb` | The Studio tree `verify-studio-journeys.yml` checks out instead of `studio_commit` (its legacy/portal tree was retired by Studio `122205d0`, so no current `main` revision can supply those scripts). Invoked with severity `warn`, so drift cannot fail a job. Measured lag against Studio `main` at this revision: **2628**. |

The gate encoded in the script is ancestry plus lag only. `verify-studio-pin.sh` performs a
`merge-base --is-ancestor <studio_commit> FETCH_HEAD` test against Studio `main` and a `rev-list --count`;
it never calls the Actions API, and **a green verdict is not part of the rule encoded in the register**,
whatever is expected of it in prose elsewhere. ZARC enforces greenness separately, beside that rule:
`.github/scripts/verify_studio_pin_green.py` queries the Actions API for the pinned revision, and
`verify-offline-review-gates.yml`, `verify-repository-inventory.yml` and `verify-studio-paired-native.yml`
each run it as an additional step (`verify-studio-journeys.yml` audits a frozen historical baseline and
warns by design); `tests/test_studio_pin_shared_gate.py` pins that fan-out.

Measured results for the pinned revision, 2026-12-20:

- ancestor of Studio `main 89488aa12039b866cdf0a2eb81c331fd1f3d40f2`: **yes**; lag **23** of 50 — inside tolerance.
- `gh api "repos/zarc-labs/ZARC-Studio/actions/runs?head_sha=fbc8c8dc0ed481b3e023985865a0938e8145cd10"`:
  4 runs, all `completed/success`, including "Consolidated main verification" #134. So the pinned
  revision is green on its own terms as well.
- Studio `pre-main` now names the same commit as `main` (`89488aa1...` at measurement time, via
  `git ls-remote --heads`), so the divergent-pre-main measurement recorded on 2026-12-19
  (`2da64103e8`, lag 83, red runs) no longer describes a live branch; the register measures against
  `main` in any case.

Consequence, stated plainly: **the register needs no update and was not changed by this
repository.** It is already an ancestor, inside tolerance, and green. ZARC `pre-main` —
`a47c7b3d35bf0d994e8e7ca3cf392ce9650a7b92`, equal to `main` at measurement time — is itself carried
by `Consolidated main verification` runs #143 `pending` and #144 `in_progress` at measurement time,
so the ladder is in flight; that is a reason to leave the pin alone from here, and in any case this
worktree could not have edited the register even if a change were warranted: the file is in ZARC, and
the delegated scope here is this repository only.

Two related registers are deliberately left alone. `docs/governance/component-ownership-registry.json`
(in ZARC) carries a `bound_revisions` block whose `zarc_studio_main` is `9944724da405417140c670660f76036323dab529`
— a still-ancestor commit now **315** behind Studio `main`. It is a dated binding snapshot, not a live
pin, and advancing it mechanically would destroy what it records; the register's own `recorded`
field is `2026-12-18`. Duplication was re-checked on the Studio-pin axis: within ZARC `main`, the live
pinned revision `fbc8c8dc0ed481b3e023985865a0938e8145cd10` appears in exactly two files — the register
itself and `docs/governance/prog-e/duplication-cross-repo-baseline.json`, where it is a dated scan-pin
record of the 2026-12-19 duplication extension, not a second live pin — and the earlier pin
`ff791807d560bf997780f740a1fa5927b6fa16d4` survives only in dated governance records and
`tests/test_studio_pin_shared_gate.py`. No third Studio-pin register was added here.

Further org-wide CI beyond this read-only advisory check remains an open scope question. No decision
to adopt more shared CI has been taken, and none should be inferred from this section.

Provenance: DELEGATED_AGENT_EXECUTED_2026-12-18, measurements refreshed by
DELEGATED_AGENT_ESTATE_CONSOLIDATION_2026-12-19 and DELEGATED_AGENT_CROSSREPO_AUTHORITY_AUDIT_2026-12-19,
and stale claims re-measured by DELEGATED_AGENT_DOTGITHUB_DOCS_REFRESH_2026-12-20.
Agent authorship is a provenance label, not an independent human review; no reviewer, approver or
review date is recorded here because none was supplied.
