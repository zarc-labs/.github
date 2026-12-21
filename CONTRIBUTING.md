# Contributing to the zarc-labs organization

This repository holds the organization profile and community information. Organization-wide matters (profile content, community documents, org-level governance notes) are tracked here; project work belongs in the project repositories.

## Current organization shape (honest status)

- The estate consists of [ZARC](https://github.com/zarc-labs/ZARC), [ZARC-Studio](https://github.com/zarc-labs/ZARC-Studio), [OAIF](https://github.com/zarc-labs/OAIF), and this profile repository.
- The organization has a closed `maintainers` team, currently with a single member; the owner performs review and merge decisions. Re-verified 2026-12-21 (`gh api orgs/zarc-labs/members --jq length` and `gh api orgs/zarc-labs/teams/maintainers/members --jq length` both return `1`; the previous pass measured the same values on 2026-12-19 at 11:20Z). The `CODEOWNERS` files in ZARC, ZARC-Studio **and OAIF** reference `@zarc-labs/maintainers` (re-derive with `git -C <repo> show origin/main:CODEOWNERS`), while this repository carries **no org-level `CODEOWNERS`** at all — `gh api repos/zarc-labs/.github/contents/CODEOWNERS` returns HTTP 404, re-checked 2026-12-21 — so this profile repository has no automatic reviewer and review routing is being formalized as the team grows (see the [organization profile](profile/README.md)).

## Where to contribute

- ZARC: follow the [ZARC contribution guide](https://github.com/zarc-labs/ZARC/blob/main/CONTRIBUTING.md), which targets `pre-main` with focused candidate pull requests and records requirements scope, independently derived tests, and actual results.
- ZARC-Studio: follow the [ZARC-Studio contribution guide](https://github.com/zarc-labs/ZARC-Studio/blob/main/CONTRIBUTING.md).
- OAIF: follow the [OAIF contribution guide](https://github.com/zarc-labs/OAIF/blob/main/CONTRIBUTING.md).
- This repository: open an issue first for profile or org-wide changes so the owner can confirm scope before editing.

## Shared engineering status

- Each repository carries **self-contained GitHub Actions workflows** for everything it needs to
  reach its own verdict. One shared workflow is consumed: at the `main` tips current when this line was
  re-measured on 2026-12-21 — ZARC `cd1940d12c44eac93dfb2e5f6f9e233c2312c22a`, ZARC-Studio
  `6c5e8bd8811b950df7252a5e7bb46bd9cebf5b34`, OAIF `fbdf6ccce781694cf2b264454613baedb583bb62` — each
  repository calls
  `.github/workflows/shared-free-quality-review.yml@c274b6b43efcc26043f8bc4026ad30e547c53c19` from this
  repository, and nothing else published here. Those tips move constantly; re-derive both halves with
  `git -C <repo> ls-remote --heads https://github.com/zarc-labs/<repo>` and
  `git -C <repo> grep -n "zarc-labs/.github" origin/main -- .github/workflows`. That caller is
  advisory and `workflow_dispatch`-only, so no repository's required verdict depends on it. Whether to
  introduce further shared workflow templates is still a pending governance decision, not an available
  service. This corrects an earlier statement here that no repository yet consumed an org reusable
  workflow; it had been overtaken by the adoption recorded in [README.md](README.md).
- The shared workflow's own `actions/checkout` pin was aligned to the estate revision
  (`3d3c42e5aac5ba805825da76410c181273ba90b1`, v7.0.1) on this branch. Consumers are unaffected until
  each caller is re-pinned to a revision at or after it, because `c274b6b4…` is immutable; that re-pin is
  three changes in three other repositories and is recorded as outstanding, not done. See
  [README.md](README.md).
- **The branch model is not a fact this file can hold, and two "corrections" of it in one day prove it.**
  An earlier pass here recorded `main` == `pre-main` in all three product repositories; the next pass
  retracted that and published six SHAs in which each pair diverged; a third pass then recorded that
  ZARC had re-converged and that ZARC-Studio's `pre-main` **"no longer exists on the remote"**. All three
  of those transcriptions are now false, including the last one: re-measured 2026-12-21 with
  `git ls-remote --heads https://github.com/zarc-labs/<repo>`, every repository has **two** heads and in
  all three of them the two heads name the same commit — ZARC `main` = `pre-main` =
  `cd1940d12c44eac93dfb2e5f6f9e233c2312c22a`, ZARC-Studio both
  `6c5e8bd8811b950df7252a5e7bb46bd9cebf5b34`, OAIF both `fbdf6ccce781694cf2b264454613baedb583bb62`. The
  durable rule for contributors, which is the only part worth storing: **`main` and `pre-main` are
  independent refs that may converge or diverge at any time, so target and verify the branch you are
  actually working against, and read both heads rather than inferring one from the other.** No SHA pair
  is restated here, because any pair published here would be a snapshot that decays with the next merge.
  This repository is genuinely single-trunk — `main` at `e14f9a252bf28a777980379960cce6096c4b7511` with no
  `pre-main` head, confirmed by the same command — and that is a structural property, not a measurement
  of a moving tip.
- SPDX license-header coverage on workflow files is **complete in all four repositories**, re-measured
  2026-12-21 by enumerating each repository's workflow files at `main` and testing the first five lines of
  every one for `SPDX-License-Identifier:`: ZARC **59 of 59**, ZARC-Studio **27 of 27**, this repository
  **1 of 1**, and OAIF **8 of 8**. The OAIF denominator was recorded as "7 of 7" one pass ago and as
  "3 of 3" before that; its workflow set is still growing, so treat the numerator/denominator pair as a
  re-measurement target and use the command below rather than the numbers. Re-derive with
  `git -C <repo> ls-tree -r --name-only origin/main -- .github/workflows | grep -E '\.ya?ml$' | while read f; do MSYS_NO_PATHCONV=1 git -C <repo> show "origin/main:$f" | head -5 | grep -q 'SPDX-License-Identifier:' || echo "MISSING $f"; done`
  (on Git Bash, `git show origin/main:$f` needs `MSYS_NO_PATHCONV=1` or the colon is rewritten to a path
  separator and every file silently reads as unlabelled — an earlier attempt at this measurement returned
  "0 of N" for that reason, not because headers were absent).
  The identifier split re-measured with the same enumeration: `Apache-2.0` in all of ZARC-Studio, OAIF and
  this repository; ZARC's set is `MIT` in 58 of 59 files, its `shared-free-quality-review.yml` caller being
  the single `Apache-2.0` exception, so the divergence is within ZARC's own set rather than a gap in OAIF.
  Neither is a defect owned by this repository: header coverage is repository-local. Follow each
  repository's own licensing policy when adding headers; do not assume one identifier applies estate-wide.

## Developer Certificate of Origin (required, all four repositories)

`web_commit_signoff_required` is **enabled on ZARC, ZARC-Studio, OAIF and this repository** (measured
2026-12-21 with `gh api repos/zarc-labs/<repo> --jq .web_commit_signoff_required`, returning `true` for
all four). Consequences for a contribution anywhere in the estate: every commit must carry a
`Signed-off-by:` trailer, so create it with `git commit -s`, and a push lacking signoff is **rejected by
the platform** rather than flagged in review. This document did not mention the requirement until now,
which meant a contributor could only discover it by having a push refused.

## Security

Use the reporting routes in [SECURITY.md](SECURITY.md). Do not open public issues for vulnerabilities.

Provenance: DELEGATED_AGENT_DOTGITHUB_PROPER_2026-12-21, corrected by DELEGATED_AGENT_OPT_2026-12-21. Organization-wide figures were re-measured against the live remote on those dates; where a figure moved, the superseded value is retained in place so the correction history stays readable. Note the class of defect this file twice fell into: it published a branch-tip pair as a fact, and the pair had changed before the correction landed, so branch-model statements here are now written as rules with the re-derive command rather than as stored SHAs. Agent authorship is a provenance label, not an independent human review; no reviewer, approver or review date is recorded here because none was supplied.
