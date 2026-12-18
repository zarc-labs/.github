# zarc-labs

ZARC Labs is an independent software engineering organization building public, vendor-neutral projects for software-defined vehicles: embedded systems, engineering interfaces, and vehicle software verification. This repository holds the organization profile, community documents, and organization-wide issue templates.

Start with the [organization profile](profile/README.md).

- Organization profile page: [profile/README.md](profile/README.md)
- Organization-wide matters: [CONTRIBUTING.md](CONTRIBUTING.md)
- Security reporting routes per repository: [SECURITY.md](SECURITY.md)
- Code of conduct: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- Issue templates for org-wide matters: [.github/ISSUE_TEMPLATE/](.github/ISSUE_TEMPLATE/)

## Verification model

This repository deliberately hosts **no** workflows. Each estate repository runs its own
self-contained verification, and no repository references a workflow here. That is a recorded
decision (issue #6), not an omission.

Verified at `origin/main` of ZARC `2eb68bfb`, ZARC-Studio `9944724d` and OAIF `0ca442da`:

- Zero `uses:` references to `zarc-labs/` in any workflow file across all three repositories.
- Every `uses:` is either a same-repo reusable workflow (`./.github/workflows/*.yml`) or a
  third-party action pinned to a full 40-hex commit SHA. Zero unpinned third-party references.

Verification is content-specific per repository — OAIF's conformance grammar and binary vectors,
ZARC's platform matrix and cross-repo duplication baseline, ZARC-Studio's regeneration chain and
SDK freshness gate. A shared reusable workflow would couple those, so one repository's CI change
could break the others, and would add a cross-repo dependency that the independent-repo design
exists to avoid. Supply-chain integrity is already carried by SHA-pinning actions rather than by
sharing.

One consequence is recorded rather than hidden: because each repository pins independently, the
estate currently carries action-version skew — for example `actions/checkout` at
`11bd71901bbe5b1630ceea73d27597364c9af683` in some workflows and `fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09`
in others, with the same pattern for `setup-node`, `setup-python`, `upload-artifact` and
`deploy-pages`. Every reference is pinned, so none is a supply-chain defect; normalizing the
versions is a per-repository maintenance task.

Whether to introduce org-wide shared CI in future remains open as a scope question. No decision
to adopt it has been taken, and none should be inferred from this section.

Provenance: DELEGATED_AGENT_EXECUTED_2026-12-18