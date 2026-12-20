# Contributing to the zarc-labs organization

This repository holds the organization profile and community information. Organization-wide matters (profile content, community documents, org-level governance notes) are tracked here; project work belongs in the project repositories.

## Current organization shape (honest status)

- The estate consists of [ZARC](https://github.com/zarc-labs/ZARC), [ZARC-Studio](https://github.com/zarc-labs/ZARC-Studio), [OAIF](https://github.com/zarc-labs/OAIF), and this profile repository.
- The organization has a closed `maintainers` team, currently with a single member; the owner performs review and merge decisions. Measured on 2026-12-19 at 11:20Z, `gh api orgs/zarc-labs/members --jq length` and `gh api orgs/zarc-labs/teams/maintainers/members --jq length` both return `1`. The `CODEOWNERS` files in ZARC, ZARC-Studio **and OAIF** reference `@zarc-labs/maintainers` (re-derive with `git -C <repo> show origin/main:CODEOWNERS`), while this repository carries **no org-level `CODEOWNERS`** at all — `gh api repos/zarc-labs/.github/contents/CODEOWNERS` returns HTTP 404 — so this profile repository has no automatic reviewer and review routing is being formalized as the team grows (see the [organization profile](profile/README.md)).

## Where to contribute

- ZARC: follow the [ZARC contribution guide](https://github.com/zarc-labs/ZARC/blob/main/CONTRIBUTING.md), which targets `pre-main` with focused candidate pull requests and records requirements scope, independently derived tests, and actual results.
- ZARC-Studio: follow the [ZARC-Studio contribution guide](https://github.com/zarc-labs/ZARC-Studio/blob/main/CONTRIBUTING.md).
- OAIF: follow the [OAIF contribution guide](https://github.com/zarc-labs/OAIF/blob/main/CONTRIBUTING.md).
- This repository: open an issue first for profile or org-wide changes so the owner can confirm scope before editing.

## Shared engineering status

- Each repository carries **self-contained GitHub Actions workflows** for everything it needs to
  reach its own verdict. One shared workflow is consumed: measured on 2026-12-20, ZARC
  `main` == `pre-main` `a47c7b3d35bf0d994e8e7ca3cf392ce9650a7b92`,
  ZARC-Studio `main` == `pre-main` `89488aa12039b866cdf0a2eb81c331fd1f3d40f2`
  and OAIF `main` == `pre-main` `02753d8d63fcf219393ca31e1faf582eb343d764` each call
  `.github/workflows/shared-free-quality-review.yml@c274b6b43efcc26043f8bc4026ad30e547c53c19` from this
  repository, and nothing else published here. Re-derive with
  `git -C <repo> grep -n "zarc-labs/.github" origin/<branch> -- .github/workflows`. That caller is
  advisory and `workflow_dispatch`-only, so no repository's required verdict depends on it. Whether to
  introduce further shared workflow templates is still a pending governance decision, not an available
  service. This corrects an earlier statement here that no repository yet consumed an org reusable
  workflow; it had been overtaken by the adoption recorded in [README.md](README.md).
- SPDX license-header coverage on workflow files is **complete in all four repositories**, measured 2026-12-20 with `git -C <repo> ls-tree -r --name-only origin/main .github/workflows` against `git -C <repo> grep -l "SPDX-License-Identifier:" origin/main -- .github/workflows`: ZARC 59 of 59, ZARC-Studio 27 of 27, this repository 1 of 1, and **OAIF 3 of 3** — its `publish.yml` and `verify.yml` now carry SPDX lines, closing the gap this bullet previously recorded (1 of 3). Identifiers are `Apache-2.0` in ZARC-Studio, OAIF and this repository; ZARC's set is `MIT` in 58 of 59 files, its `shared-free-quality-review.yml` caller being the single `Apache-2.0` exception, so the divergence is within ZARC's own set rather than a gap in OAIF. Neither is a defect owned by this repository: header coverage is repository-local. Follow each repository's own licensing policy when adding headers; do not assume one identifier applies estate-wide.

## Security

Use the reporting routes in [SECURITY.md](SECURITY.md). Do not open public issues for vulnerabilities.
