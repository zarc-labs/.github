# ZARC Labs | Automotive software engineering

ZARC Labs develops public engineering projects for software-defined vehicles (SDVs), embedded systems, vendor-neutral engineering interfaces and vehicle software verification.

## Explore our projects

| Project | Purpose | Start here |
| --- | --- | --- |
| [ZARC](https://github.com/zarc-labs/ZARC) | Vendor-neutral automotive engineering evidence exchange, portable runtime development and verification | [Engineering portal](https://zarc-labs.github.io/ZARC/) · [5.0.0 requirements](https://github.com/zarc-labs/ZARC/tree/main/docs/requirements/5.0.0) · [Architecture](https://github.com/zarc-labs/ZARC/tree/main/docs/architecture/5.0.0) |
| [ZARC Studio](https://github.com/zarc-labs/ZARC-Studio) | Local-first visual vehicle engineering, synthetic vehicle simulation, signal analysis and extension development | [Getting started](https://github.com/zarc-labs/ZARC-Studio#readme) · [Feature status](https://github.com/zarc-labs/ZARC-Studio/blob/main/docs/feature-status.md) · [Architecture](https://github.com/zarc-labs/ZARC-Studio/blob/main/docs/architecture.md) |
| [OAIF](https://github.com/zarc-labs/OAIF) | Proposed vendor-neutral automotive interface specifications and independently executable conformance contracts | [Project overview](https://github.com/zarc-labs/OAIF#readme) · [Experimental review candidate (MIT, pinned revision)](https://github.com/zarc-labs/OAIF/blob/9040bd3f0000dbefe908f42ac562205a54b2f9c0/candidates/0.1.0-candidate.1/README.md) |

## Engineering focus

- Software-defined vehicles, embedded software and portable runtime interfaces.
- Automotive systems engineering, requirements traceability and supplier interoperability.
- Virtual vehicle engineering, vehicle signals, electrical/electronic (E/E) architecture exploration and reproducible software verification.
- Transparent development, documented limitations and independent evaluation.
- Engineering processes informed by, but not certified against, ISO 26262 / ASPICE.

## Collaborate with us

We welcome automotive manufacturers, suppliers, semiconductor vendors, research institutions and developers interested in requirements review, interoperability, verification, development hardware, test infrastructure and documentation.

Start with the [ZARC contribution guide](https://github.com/zarc-labs/ZARC/blob/main/CONTRIBUTING.md), [ZARC issues](https://github.com/zarc-labs/ZARC/issues), [ZARC Studio issues](https://github.com/zarc-labs/ZARC-Studio/issues) or [OAIF issues](https://github.com/zarc-labs/OAIF/issues).

Organization-wide matters use this profile repository: [contributing guide](../CONTRIBUTING.md) · [security reporting routes](../SECURITY.md).

## Organization structure and shared engineering status

Single-maintainer project in formation: a closed `maintainers` organization team has been created and referenced by `CODEOWNERS`, but it currently has one member, and review routing and team structure are being formalized — see [SECURITY.md](../SECURITY.md) for reporting routes.

A shared, manually dispatched, read-only advisory workflow is published in this repository at `.github/workflows/shared-free-quality-review.yml`, and every caller pins it by commit: `zarc-labs/.github/.github/workflows/shared-free-quality-review.yml@c274b6b43efcc26043f8bc4026ad30e547c53c19`, which is one commit behind this repository's `main` at `01c4d647926e58850015604d4ac96a7f6fc44f86` (measured 2026-12-18, `compare` reports `behind 1 / ahead 0`, so the pinned revision is an ancestor of the default branch). Adoption is measured per repository rather than asserted estate-wide: ZARC `main 30db685b5337e01063f9bcd12db84e5e2d01eb66` and ZARC-Studio `main 539d1196a5d22b25d22a75361821060807714752` each carry a `workflow_dispatch`-only caller under the same path, while OAIF `main 8af4edc2aaf531e87776a5a41fa8abbafacbea2f` carries `.github/workflows/verify.yml` alone. The remaining adoption is tracked in zarc-labs/.github#11. License-header normalization is repository-local, and each repository follows its own licensing policy. Current status is documented in [CONTRIBUTING.md](../CONTRIBUTING.md).

Documentation is maintained in English; translations are welcome and non-normative.

## Project status and trust

Each of the three repositories declares one engineering baseline at version **1.0.0**, stated once per repository and derived or validated against that single declaration elsewhere: `zarc-engineering 1.0.0` from ZARC `pyproject.toml` (`version = "1.0.0"`, measured at `main 30db685b5337e01063f9bcd12db84e5e2d01eb66`), ZARC Studio `1.0.0` from `package.json` (measured at `main 539d1196a5d22b25d22a75361821060807714752`), and the OAIF interface library `1.0.0` from `CMakeLists.txt` at the revision its tag names (`234a1cda7b0d42c626701588124e78bac6c4bc66`).

Each repository now carries exactly one annotated `v1.0.0` tag and one published GitHub Release whose assets are CI-built artifacts of the certified revision. Measured on the remote on 2026-12-18: ZARC tag object `f71a559f178c2609c7400c80824e4b560c476496` peeling to `30db685b5337e01063f9bcd12db84e5e2d01eb66`, release [488611360](https://github.com/zarc-labs/ZARC/releases/tag/v1.0.0) with 8 assets; ZARC-Studio tag object `cd41a66e719867bf0ab287bfec2d82cb34292615` peeling to `ff791807d560bf997780f740a1fa5927b6fa16d4`, release [488400521](https://github.com/zarc-labs/ZARC-Studio/releases/tag/v1.0.0) with 8 assets; OAIF tag object `3ddcf0054d429db7dd034725ee8e94c7d607147b` peeling to `234a1cda7b0d42c626701588124e78bac6c4bc66`, release [488208468](https://github.com/zarc-labs/OAIF/releases/tag/v1.0.0) with 7 assets. No release is a draft and none is flagged as a pre-release; every tagged commit is an ancestor of its repository's default branch (`compare main...v1.0.0` reports ZARC `identical`, Studio `ahead 14`, OAIF `ahead 53`, with `behind 0` in each case, so nothing was orphaned); and tags are never moved after publication — a correction adds a new tag naming a new commit.

A version, a tag and a release page are not an approval, and the platform `prerelease: false` label is a GitHub label rather than an assurance state. All three tags are annotated but **unsigned**: signing is recorded as NOT RUN, not NOT_REQUIRED, because no durable signing identity is provisioned and the CI build gate signs only with an ephemeral key it discards. Independent review is NOT RUN and no reviewer, approver or review date is recorded for any of the three releases. Product acceptance is NOT RUN and conformance remains C0. Target ECU, board, host and production hardware qualification remains open; runtime evidence in these trees is synthetic, fixture, simulated or host-reference only, and a skipped test is not a passed test. The pre-1.0.0 tag namespace was retired on 2026-12-18, so historical baselines are cited by immutable commit rather than by tag name. ZARC's requirements revision `5.0.0` is a separate namespace that the product version does not renumber: engineering deliverables there have a recorded maintainer decision, while formal requirements signing, independent review and formal freeze remain outstanding. ZARC Studio 1.0.0 is the engineering workbench at its own baseline, not an approved ZARC conformance baseline. OAIF's default branch is in a different state than its tag records: `main 8af4edc2aaf531e87776a5a41fa8abbafacbea2f` is a clean-sheet **specification candidate 2.0.0** (`format: oaif/2.0.0`, review only) whose tree no longer carries the CMake-based interface library, so the single-source statement above holds at the `v1.0.0` revision and not at the current tip. OAIF has an approved project direction; no normative admission, production release or publication authorisation is approved, and the `0.1.0-candidate.1` review candidate identity remains distinct from both `1.0.0` and `2.0.0`. ZARC retains its present contract authority until an approved OAIF cutover. None of the three projects claims production qualification, certification, physical validation or partner endorsement. The OAIF experimental candidate retains its original MIT license; the Apache-2.0 default applies to eligible new OAIF material only. Consult each repository for current status and applicable licensing.

[ZARC licensing (Apache-2.0 default; legacy notices retained)](https://github.com/zarc-labs/ZARC/blob/main/LICENSING.md) · [ZARC verification status](https://github.com/zarc-labs/ZARC/blob/main/docs/verification/integration-status.md) · [Studio verification](https://github.com/zarc-labs/ZARC-Studio/blob/main/docs/verification.md) · [OAIF licensing policy amendment](https://github.com/zarc-labs/OAIF/blob/main/governance/licensing-policy-amendment.json)


Organization-owned content that is eligible for licensing uses [Apache-2.0](../LICENSE). Existing third-party and historical grants remain applicable; each project defines its own licensing scope.
