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
  reach its own verdict. One shared workflow is consumed: measured on 2026-12-21, ZARC `main`
  `da179a54d9762988130ab70211b6005f2b565a78`, ZARC-Studio `main`
  `31109ea1621417233bd7bfd58a0125c566d003af` and OAIF `main`
  `6724cbacfdce9e04fba6f257abe58d9b85117a29` each call
  `.github/workflows/shared-free-quality-review.yml@c274b6b43efcc26043f8bc4026ad30e547c53c19` from this
  repository, and nothing else published here. Re-derive with
  `git -C <repo> grep -n "zarc-labs/.github" origin/main -- .github/workflows`. That caller is
  advisory and `workflow_dispatch`-only, so no repository's required verdict depends on it. Whether to
  introduce further shared workflow templates is still a pending governance decision, not an available
  service. This corrects an earlier statement here that no repository yet consumed an org reusable
  workflow; it had been overtaken by the adoption recorded in [README.md](README.md).
- **Correction to the previous pass.** It recorded these tips as `main` == `pre-main` in all three
  repositories (`a47c7b3d…`, `89488aa1…`, `02753d8d…`) and concluded that one measurement covered both
  branches. **That is false today and is retracted**: `main` and `pre-main` name different commits in
  each repository — ZARC `da179a54` / `ae50daa6587e758b3d9e6fbc29957009bf897c48`, ZARC-Studio `31109ea1` /
  `be099930c94ab5d97831c2bb529bf3003381b049`, OAIF `6724cbac` / `e7fee4a4dab414bb499fe3644e58091c53c3fe23`
  — so measure each branch separately. OAIF's `pre-main` moved twice inside this measurement window (it was
  `9540a15524f90bdb5ca38d59b2279185bed06eec` earlier the same day) because it is a live campaign's
  integration base; treat that pair as a re-read target, not a stored fact. ZARC-Studio's two tips are
  nonetheless tree-identical
  (`eedbcb6a1e69b5ecd0305c403b9d71c01ad08918`, 0-file diff) because `main`'s last three commits are merges
  of `pre-main`; ZARC and OAIF diverge in content.
- **Second correction, 2026-12-21T16:31Z.** Every tip named in the two bullets above had already moved
  by the time this file was next read, which is the argument for stopping here. Re-measured with
  `git -C <repo> ls-remote --heads origin`: **ZARC** `main` and `pre-main` are both
  `deeba11b6c8b98395dc085461146a33018855e3a`, so the `da179a54` / `ae50daa6` pair above is a
  superseded snapshot and the divergence it asserted for ZARC no longer holds; **ZARC-Studio** has
  exactly one remote head, `main` `e9f31ea616313d185b40e2123490ecac05ac7633` — its `pre-main` branch
  no longer exists on the remote, so the "two tips are tree-identical" statement is void rather than
  merely stale; **OAIF** `main` `6724cbacfdce9e04fba6f257abe58d9b85117a29` and `pre-main`
  `401c0361f35ea9be7c7eb482511a5c5bd1e07b73` diverge, with `pre-main` still a live campaign's
  integration base. **This repository** carried a `pre-main` identical to `main` at
  `0e11e3dd404d707ffb73010894253dd1145048d5`; it was deleted as a stale duplicate on 2026-12-21, so
  the profile repository is single-trunk like ZARC-Studio. Consequence for contributors: the bullets
  above are retained as dated snapshots of what was measured then, not as the current branch model,
  and no future pass should transcribe a branch tip into this file without also stating the
  re-derive command in the same sentence.
- SPDX license-header coverage on workflow files is **complete in all four repositories**, re-measured 2026-12-21 by reading every workflow file at `main` and testing its first lines for `SPDX-License-Identifier:`: ZARC **59 of 59**, ZARC-Studio **27 of 27**, this repository **1 of 1**, and OAIF **7 of 7**. OAIF's workflow set grew from 3 files to 7 since the 2026-12-20 pass that recorded "OAIF 3 of 3" — coverage stayed complete across the growth, so the earlier gap (1 of 3) remains closed. The identifier split carried forward from that pass, **not** re-measured here: `Apache-2.0` in ZARC-Studio, OAIF and this repository; ZARC's set is `MIT` in 58 of 59 files, its `shared-free-quality-review.yml` caller being the single `Apache-2.0` exception, so the divergence is within ZARC's own set rather than a gap in OAIF. Neither is a defect owned by this repository: header coverage is repository-local. Follow each repository's own licensing policy when adding headers; do not assume one identifier applies estate-wide.

## Security

Use the reporting routes in [SECURITY.md](SECURITY.md). Do not open public issues for vulnerabilities.

Provenance: DELEGATED_AGENT_DOTGITHUB_PROPER_2026-12-21. Organization-wide figures were re-measured against the live remote on that date; where a figure moved, the superseded value is retained in place so the correction history stays readable. Agent authorship is a provenance label, not an independent human review; no reviewer, approver or review date is recorded here because none was supplied.
