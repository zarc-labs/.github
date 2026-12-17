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

## Collaborate with us

We welcome automotive manufacturers, suppliers, semiconductor vendors, research institutions and developers interested in requirements review, interoperability, verification, development hardware, test infrastructure and documentation.

Start with the [ZARC contribution guide](https://github.com/zarc-labs/ZARC/blob/main/CONTRIBUTING.md), [ZARC issues](https://github.com/zarc-labs/ZARC/issues), [ZARC Studio issues](https://github.com/zarc-labs/ZARC-Studio/issues) or [OAIF issues](https://github.com/zarc-labs/OAIF/issues).

Organization-wide matters use this profile repository: [contributing guide](../CONTRIBUTING.md) · [security reporting routes](../SECURITY.md).

## Organization structure and shared engineering status

Current, verified status of organization-level engineering infrastructure (measured 2026-12-17):

- **No organization teams exist.** The owner is the sole maintainer of ZARC, ZARC-Studio, OAIF, and this profile repository, and performs review and merge decisions directly.
- The `CODEOWNERS` files in ZARC and ZARC-Studio reference `@zarc-labs/maintainers`, which does not exist as an organization team; those ownership rules currently do not route review to any team. Resolving this (creating a team or rewriting the files) is an owner decision and remains pending.
- **Shared CI reuse does not exist yet.** Each repository carries self-contained GitHub Actions workflows; no repository currently calls reusable workflows from `zarc-labs/.github`. Whether to introduce shared workflow templates or reusable-workflow reuse is a pending governance decision.
- SPDX license-header coverage on workflow files is now complete within each repository, with differing identifiers across the estate (measured 2026-12-17): ZARC 57/57 (`MIT`), ZARC-Studio 23/23 (10 `MIT` + 13 `Apache-2.0`), OAIF 1/1 (`Apache-2.0`). Cross-repository normalization remains pending and must follow each repository's own licensing policy (tracked as ZARC issue #1370).

## Project status and trust

ZARC 5.0.0 engineering deliverables have a recorded maintainer decision; formal requirements signing, independent review and formal freeze remain outstanding. ZARC Studio is a separate development candidate, not an approved baseline or a claim of ZARC conformance. OAIF has an approved project direction, but no approved normative specification or production release. ZARC retains its present contract authority until an approved OAIF cutover; Studio is the engineering workbench. None of the three projects claims production qualification, certification, physical validation or partner endorsement. The OAIF experimental candidate retains its original MIT license; the Apache-2.0 default applies to eligible new OAIF material only. Consult each repository for current status and applicable licensing.

[ZARC licensing (Apache-2.0 default; legacy notices retained)](https://github.com/zarc-labs/ZARC/blob/main/LICENSING.md) · [ZARC verification status](https://github.com/zarc-labs/ZARC/blob/main/docs/verification/integration-status.md) · [Studio verification](https://github.com/zarc-labs/ZARC-Studio/blob/main/docs/verification.md) · [OAIF licensing policy amendment](https://github.com/zarc-labs/OAIF/blob/main/governance/licensing-policy-amendment.json)


Organization-owned content that is eligible for licensing uses [Apache-2.0](../LICENSE). Existing third-party and historical grants remain applicable; each project defines its own licensing scope.
