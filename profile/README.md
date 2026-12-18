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

Shared engineering infrastructure (reusable workflow templates, license-header normalization) is not yet provided estate-wide; each repository carries self-contained workflows and follows its own licensing policy. Current status is documented in [CONTRIBUTING.md](../CONTRIBUTING.md).

Documentation is maintained in English; translations are welcome and non-normative.

## Project status and trust

Each of the three repositories declares one frozen engineering baseline at version **1.0.0**, stated once per repository and derived or validated against that single declaration everywhere else: `zarc-engineering 1.0.0` (ZARC `pyproject.toml`), ZARC Studio `1.0.0` (`package.json`) and the OAIF interface library `1.0.0` (`CMakeLists.txt`). A version declaration is not an approval: no `1.0.0` tag, GitHub Release or published artifact exists yet, publication remains a separate authorised step, and the pre-1.0.0 tag namespace was retired on 2026-12-18, so historical baselines are cited by immutable commit rather than by tag name. ZARC's requirements revision `5.0.0` is a separate namespace that the product version does not renumber: engineering deliverables there have a recorded maintainer decision, while formal requirements signing, independent review and formal freeze remain outstanding and product acceptance remains NOT RUN at conformance C0. ZARC Studio 1.0.0 is the engineering workbench at its own baseline, not an approved ZARC conformance baseline. OAIF has an approved project direction, and its interface library version `1.0.0` is distinct from the `oaif/1.0.0` specification baseline and from the `0.1.0-candidate.1` review candidate identity; no normative admission, production release or publication authorisation is approved. ZARC retains its present contract authority until an approved OAIF cutover. None of the three projects claims production qualification, certification, physical validation or partner endorsement. The OAIF experimental candidate retains its original MIT license; the Apache-2.0 default applies to eligible new OAIF material only. Consult each repository for current status and applicable licensing.

[ZARC licensing (Apache-2.0 default; legacy notices retained)](https://github.com/zarc-labs/ZARC/blob/main/LICENSING.md) · [ZARC verification status](https://github.com/zarc-labs/ZARC/blob/main/docs/verification/integration-status.md) · [Studio verification](https://github.com/zarc-labs/ZARC-Studio/blob/main/docs/verification.md) · [OAIF licensing policy amendment](https://github.com/zarc-labs/OAIF/blob/main/governance/licensing-policy-amendment.json)


Organization-owned content that is eligible for licensing uses [Apache-2.0](../LICENSE). Existing third-party and historical grants remain applicable; each project defines its own licensing scope.
