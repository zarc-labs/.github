# Contributing to the zarc-labs organization

This repository holds the organization profile and community information. Organization-wide matters (profile content, community documents, org-level governance notes) are tracked here; project work belongs in the project repositories.

## Current organization shape (honest status)

- The estate consists of [ZARC](https://github.com/zarc-labs/ZARC), [ZARC-Studio](https://github.com/zarc-labs/ZARC-Studio), [OAIF](https://github.com/zarc-labs/OAIF), and this profile repository.
- The organization currently has **no teams**. The owner is the sole maintainer of all repositories and performs review and merge decisions.
- `CODEOWNERS` files in ZARC and ZARC-Studio reference `@zarc-labs/maintainers`, a team that does not exist yet; those rules therefore do not route review to a team. Correcting this is an owner decision (see the [organization profile](profile/README.md)).

## Where to contribute

- ZARC: follow the [ZARC contribution guide](https://github.com/zarc-labs/ZARC/blob/main/CONTRIBUTING.md), which targets `pre-main` with focused candidate pull requests and records requirements scope, independently derived tests, and actual results.
- ZARC-Studio: follow the [ZARC-Studio contribution guide](https://github.com/zarc-labs/ZARC-Studio/blob/main/CONTRIBUTING.md).
- OAIF: follow the [OAIF contribution guide](https://github.com/zarc-labs/OAIF/blob/main/CONTRIBUTING.md).
- This repository: open an issue first for profile or org-wide changes so the owner can confirm scope before editing.

## Shared engineering status

- Each repository currently carries **self-contained GitHub Actions workflows**. No repository yet consumes reusable workflows from `zarc-labs/.github`; whether to introduce shared workflow templates is a pending governance decision, not an available service.
- SPDX license-header coverage on workflow files is now complete within each repository but uses differing identifiers across the estate (measured 2026-12-17: ZARC 57/57 `MIT`, ZARC-Studio 23/23 — 10 `MIT` + 13 `Apache-2.0`, OAIF 1/1 `Apache-2.0`). Follow each repository's own licensing policy when adding headers; do not assume one identifier applies estate-wide.

## Security

Use the reporting routes in [SECURITY.md](SECURITY.md). Do not open public issues for vulnerabilities.