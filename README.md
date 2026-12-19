# zarc-labs

ZARC Labs is an independent software engineering organization building public, vendor-neutral projects for software-defined vehicles: embedded systems, engineering interfaces, and vehicle software verification. This repository holds the organization profile, community documents, organization-wide issue templates, and one optional read-only advisory workflow that repositories may call by pinned commit.

Start with the [organization profile](profile/README.md).

- Organization profile page: [profile/README.md](profile/README.md)
- Organization-wide matters: [CONTRIBUTING.md](CONTRIBUTING.md)
- Security reporting routes per repository: [SECURITY.md](SECURITY.md)
- Code of conduct: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- Issue templates for org-wide matters: [.github/ISSUE_TEMPLATE/](.github/ISSUE_TEMPLATE/)

## Verification model

This repository hosts one workflow: `.github/workflows/shared-free-quality-review.yml`, a manually
dispatched, read-only advisory quality check. It is `workflow_dispatch`-only, so it cannot gate or
alter any repository's verification verdict, and it is the only workflow published here.

That supersedes an earlier record rather than contradicting it. Issue #6 verified that no repository
referenced an org workflow and that sharing was not adopted; issue #11 then requested
zero-additional-cost shared engineering checks, and the advisory workflow above is that change.
Each estate repository still runs its own self-contained verification independently, and no
repository's required verdict depends on anything hosted here.

Measured on 2026-12-19 at `origin/main` of ZARC `4acf89859f2972c096fc9a5a772660f6811e62e6`,
ZARC-Studio `539d1196a5d22b25d22a75361821060807714752` and OAIF `932cdee7d47ff94adbf844ca27daca90bb932a30`:

- ZARC and ZARC-Studio each carry exactly one caller, at the same path
  `.github/workflows/shared-free-quality-review.yml`, and each pins it by full commit SHA to
  `zarc-labs/.github/.github/workflows/shared-free-quality-review.yml@c274b6b43efcc26043f8bc4026ad30e547c53c19`.
  OAIF carries no caller; its only workflow at that revision is `.github/workflows/verify.yml`.
  Remaining OAIF adoption is tracked in zarc-labs/.github#11 rather than asserted as complete.
- Every other `uses:` reference is either a same-repository reusable workflow
  (`./.github/workflows/*.yml`) or a third-party action pinned to a full 40-hex commit SHA.
  Anchored reference counts at those revisions: ZARC 273 (59 same-repo, 1 org, 213 third-party),
  ZARC-Studio 125 (24 same-repo, 1 org, 100 third-party), OAIF 2 (0 same-repo, 0 org, 2 third-party).
  Zero unpinned references in all three repositories.

Verification stays content-specific per repository — OAIF's conformance grammar and binary vectors,
ZARC's platform matrix and cross-repo duplication baseline, ZARC-Studio's regeneration chain and
SDK freshness gate. The shared workflow is advisory precisely so that those independent gates stay
uncoupled: one repository's CI change cannot break another's verdict, and the adoption is a
cross-repository dependency only for an optional read-only report. Supply-chain integrity is carried
by SHA-pinning actions rather than by sharing.

The action-version skew recorded here on 2026-12-18 has since been normalized and is corrected as of
2026-12-19: `actions/checkout`, `setup-node`, `setup-python`, `upload-artifact`,
`upload-pages-artifact` and `deploy-pages` each resolve to a single pinned SHA used identically by
ZARC and ZARC-Studio, and the two SHAs this section previously named as skew examples
(`11bd71901bbe5b1630ceea73d27597364c9af683` and `fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09`) have zero
occurrences in the workflow sets of all three repositories. Every reference was pinned before and
after that normalization, so none was ever a supply-chain defect.

Further org-wide CI beyond this read-only advisory check remains an open scope question. No decision
to adopt more shared CI has been taken, and none should be inferred from this section.

Provenance: DELEGATED_AGENT_EXECUTED_2026-12-18