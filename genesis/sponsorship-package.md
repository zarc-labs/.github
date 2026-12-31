# ZARC Labs Genesis — sponsorship and external evaluator package (directive §18)

Version: Genesis RC1, measured 2026-12-31. Author: internal engineering review (lane L9-dotgithub),
AI-agent authored. **No part of this package is an independent, third-party or human qualification.**
You should be able to evaluate the project from these fourteen sections plus the repositories, without
reading thousands of files — and without needing us to be more ready than we are.

---

## 1. What this is, in one paragraph

ZARC Labs maintains six public repositories that together describe an interface contract for
automotive engineering data, a tooling layer that records engineering evidence against that contract,
a local visual workbench, a master requirements register, and a standalone verification harness.
**Genesis** is a coordinated initiative to turn that estate into a *supported engineering release*
without changing any component's existing version identity. Genesis is an initiative name, not a
version: it does not renumber anything. This package documents **RC1 — an engineering evaluation
candidate**. It is not a product announcement, not a certified release, and not an authorization.

## 2. What we are asking for, and what we are not

**We are asking:** an external technical evaluation of the measured claims below; review of the interface
contract by implementers outside this organization; and — where a sponsor's interests align — access to
named equipment and hosts so the physical-evidence gaps in section 12 can be closed.

**We are not asking for, and will not imply:** endorsement, certification, a functional-safety claim, a
production commitment, or a statement that anything here is vehicle-ready. Nothing in this estate is
meant to run in a vehicle on a road. We are informed by, but **not certified against**, ISO 26262 or
ASPICE. If a sponsor needs a compliance claim, this is not the artifact that provides one.

## 3. The estate and its actual relationships

| Repository | Role | Declared version | Published release | Measured level |
|---|---|---|---|---|
| [OAIF](https://github.com/zarc-labs/OAIF) | Interface specification | release 6.0.1, format `oaif/6.0.0` | v6.0.1, v6.0.0, v4.0.0 | M3 |
| [zarc-master-srs](https://github.com/zarc-labs/zarc-master-srs) | Master requirements | 5.0.0 | v5.0.0 (3 assets) | M3 |
| [ZARC](https://github.com/zarc-labs/ZARC) | Evidence tooling / runtime | 6.0.0 | **v1.0.0 only** | M3 |
| [ZARC-Studio](https://github.com/zarc-labs/ZARC-Studio) | Visual workbench | 6.0.0 | **v1.0.0 only** | M3 |
| [OAIF-verification](https://github.com/zarc-labs/OAIF-verification) | Reference verifier | **none exists** | **none** | M2 |
| [.github](https://github.com/zarc-labs/.github) | Coordination, presentation | n/a | none | not maturity-bearing |

Relationships as measured, not as marketed: OAIF defines the contract → ZARC carries a vendored copy of
it → Studio embeds contract sources in its application code → the verifier checks reference behaviour
against OAIF → srs records what the product must do. **Two of these arrows are weaker than they look:**
the copy ZARC carries is not identical to the original (section 5), and the verifier's own input lock
points at a historical OAIF revision rather than at the released one (section 6).

## 4. Authoritative release manifest

[genesis/ecosystem-release-manifest.json](ecosystem-release-manifest.json) is the machine-readable
record: every component repository, release version, exact source revision, applicable specification
format, requirements baseline identity, verifier identity, supported platforms, distribution artifacts
with sizes and SHA-256 digests, verification evidence run ids, compatibility status, release scope,
known limitations, authorization references, and publication disposition.

The manifest separates **four independent states** per component, because they are routinely conflated
and this estate is a clear illustration of why:

| State | Meaning | Weakest link found |
|---|---|---|
| **Declared** | a version string exists in the tree | the verifier has no version string at all |
| **Tested** | a hosted pipeline executed at that revision | no component has a suite run at its Genesis candidate revision |
| **Approved** | a locatable human authority decision | **nothing is approved**; `release_authorization: NOT_GRANTED` |
| **Published** | an immutable artifact is attached to a release | ZARC/Studio publish 1.0.0 while declaring 6.0.0 |

Publication disposition: **`NOT_AUTHORIZED`.** Compatibility status: **`NOT_VERIFIED`.**

## 5. Reproducing the checks yourself

Two commands, no network, no build, no credentials:

```
node genesis/compare-reference.mjs --self-test
node genesis/compare-reference.mjs --check-manifest genesis/ecosystem-release-manifest.json <dir-with-checkouts>
```

The second evaluates **30 assertions** against local git objects — revisions resolve, tags peel to the
commits recorded, blob identities match, declared version strings are present, the verifier's missing
`package.json` is genuinely absent, ancestry holds — and exits nonzero on any failure. At the 2026-12-31
revisions it returns `PASS — 36 pass, 0 fail, 0 skip of 36` (28 at the 00:05Z reading, 30 after two merge carry proofs
were added at 01:12Z, 33 after the 01:31Z refresh, 36 after the 01:44Z gate checks; the number is the register's size
and grows when new proofs are
demanded, never when an old one is relaxed). Unknown assertion kinds are a SKIP and force
the verdict to INCOMPLETE; a checker that approves what it cannot evaluate would be worthless here.

The five carried OAIF inputs are compared separately:

```
node genesis/compare-reference.mjs <OAIF> <ZARC> <Studio>
```

Result today: **`DIFFERENT`**, exit 1. Three inputs byte-match (`genesis-zonal.json`,
`bundle.schema.json`, `LANGUAGE.md`), one is inventory-only, and **`edition6/release.json` — the file
carrying the release identity — is OAIF `8e0c4abc0b44…` against ZARC `3869a4c4eac2…`**, with Studio's
embedded copy reconstructing to ZARC's variant. This has been on record as unreconciled since 2026-12-30.
We are showing you the failing check rather than the passing one, because a manifest that could not go
red would not be describing anything.

## 6. Compatibility status — measured

| Pair | Status | Evidence |
|---|---|---|
| Studio embedded sources ↔ OAIF | **measured match** on 4 of 5 files | reconstructed text compared to the OAIF bytes at the recorded revisions |
| ZARC carried contract ↔ OAIF | **measured divergence** on the release identity | two different blob ids for `edition6/release.json` — **measured cause, added 2026-12-31T00:50Z:** ZARC's copy is byte-identical to OAIF's file at ZARC's own declared pin (`154a7585881b`), so this is a **stale vendor pin naming release 6.0.0 while OAIF's canonical document names 6.0.1**, not a mis-vendored file. The vendor manifest is internally consistent (162 records, `source_tree 6b338324…`). |
| Verifier ↔ OAIF release | **declared only** | `source-lock.json` pins OAIF `375c3186…`, **260 commits behind** `main`, dated before the `v6.0.0` tag; its scope line reads "Historical reference implementation … Not a qualification decision" |
| ZARC ↔ requirements baseline | **declared only** | ZARC names `3.0.0-draft.1` (a **draft**; its own text warns a draft merge "must not be cited as evidence of approval"); srs is at 5.0.0; no measured mapping between them |
| Genesis ↔ hardware | **none** | no qualified platform exists anywhere in the estate (section 8) |

**Ecosystem compatibility status: `NOT_VERIFIED`.** Byte-identical carried files and matching version
labels are not evidence of interoperability. A shared label is not a working interchange.

## 7. Release gate assessment

[genesis/gate-assessment.md](gate-assessment.md) gives one row per gate with either the specific evidence
or the specific missing thing. Result: **3 FAIL, 11 INCOMPLETE, 1 EXTERNAL DECISION REQUIRED, 0 PASS.**

**Corrected 2026-12-31T00:50Z to 2 FAIL, 12 INCOMPLETE, 1 EXTERNAL DECISION REQUIRED, 0 PASS.** Re-measuring at the
candidate tips showed the Interfaces divergence is a stale vendor pin rather than a false claim, so it is no longer
scored FAIL; Distribution and Release evidence remain FAIL because published artifacts still contradict published
version declarations. PASS is still zero, and four other rows had stale premises retired rather than scores changed
([gap re-evaluation](gap-reevaluation-2026-12-31.md)).

FAIL is reserved for a published claim measured false: **Interfaces** (the carried release manifest
differs), **Distribution** (artifact versions and names contradict declarations; a "portable SDK" is a
4.5 KB text bundle; `certified-distribution.zip` has no certification record), and **Release evidence**
(a `v6.0.0` tag exists in ZARC and Studio with no release, notes or artifact).

The operative rule: **a repository is not production-ready because CI reports success.** Five of six
repositories are green at their `main` tips, and that fact changes none of the three FAIL verdicts.

## 8. Supported platforms — the honest list

Sourced from the estate's own published release asset, not from a CI matrix:

- **Execution-verified: `linux-x64`** — one row, in ZARC-Studio's `platform-support-declaration.json`,
  and even that row states "Installation, signing, upgrade and qualification remain unassessed."
- **Declared with zero evidence: `windows-x64`, `windows-arm64`, `linux-arm64`, `macos-x64`,
  `macos-arm64`** — all `PENDING`, all `"evidence": []`, annotated "Nothing has been run or verified
  here; do not treat as supported."
- **Qualified: none.** The same document's `refusal` field: *"no target is QUALIFIED by this document.
  Architecture-level portability is never offered as evidence."*
- ZARC names `ubuntu-24.04` and `windows-2025` in artifact filenames; the contents are text manifests,
  and their own `scope.txt` disclaims a desktop installer, signing and physical acceptance.

## 9. Maturity position

[genesis/maturity-assessment.md](maturity-assessment.md) applies a six-level ladder where **M4 requires
all four of: performed installation on a named platform, a defined supported scope, release verification
tied to the published artifact, and documented known limitations.**

**Genesis targets M4 for its explicitly supported scope. Measured today, no component reaches it.**
Highest measured level is **M3** (OAIF, srs, ZARC, Studio); the verifier sits at **M2** because it has no
version, no tag and no release; requirements traceability and installation are **M1**; independent
qualification is **M0**. The gap to M4 concentrates in two items — performed installation evidence, and a
release object at the declared version. **M5 and M6 are deliberately unassigned**; they require external
evidence that does not exist, and an AI-agent review cannot supply the external limb.

M4 is a target, not a result of this document.

## 10. Guided evaluation path (what to actually run)

1. **Requirements.** Read the srs register; note that classification coverage was 15 of 1,183 rows at the
   kickoff reading and the register's own field is `approved: false`. **Measured 2026-12-31T00:50Z:** at
   `zarc-master-srs@58d7211f4fac` classification coverage is **1,183 of 1,183** (107 genesis-mandatory, 6 optional,
   644 subsequent, 137 not-applicable, 123 hardware-dependent, 122 qualification-dependent, 44 experimental) across
   twelve derived registers, and `approved: false` **stays** — draft status is retained until the approval process is
   genuinely completed, so more rows classified is not more rows approved.
2. **Contract.** Open `edition6/release.json` and `edition6/bundle.schema.json` at the pinned revision.
   Record `format: oaif/6.0.0` and `publication: blocked` with review, rights and owner `pending`.
3. **Verifier.** Read `source-lock.json`; run the checks it describes; observe which are synthetic.
4. **ZARC.** Follow the checkout-based commands in its quickstart — and note that a checkout result is
   not an installed-product result. Installed parity is unproven.
5. **Studio.** Follow the local workspace instructions; inspect the synthetic vehicle, architecture,
   signal and evidence views; take your own screenshots rather than relying on ours.
6. **Cross-repository.** Run section 5's comparator and read the `DIFFERENT` row yourself.

This six-step sequence **has not been executed as one integrated demonstration by us.** Until it has,
treat the inter-repository story as described rather than shown (gate 13, INCOMPLETE).

## 11. Known limitations register

- No integrated Genesis campaign has been run across the six repositories. **Measured 2026-12-31T00:50Z:** one
  executed three-repository pairing run now exists
  ([cross-repo-demonstration-2026-12-31.md](cross-repo-demonstration-2026-12-31.md), `HOST_REFERENCE_PASS` at
  ZARC's own pinned OAIF/verifier revisions); an integrated campaign across all six at one candidate set still does
  not, and the srs→implementation leg measures disconnected.
- No clean-install evidence exists on any platform for any component. **Corrected 2026-12-31T00:50Z: false as
  written.** `ZARC@9ca241746342 docs/verification/clean-install-2026-12-31.json` records a PEP 517 build, an offline
  `pip install`, entry-point resolution and a residue-free uninstall for `zarc-engineering 6.0.0` on one named
  Windows host (Python 3.14.10, which the record itself flags as above every band CI proves). The same record
  measures the installed console surface failing: 139 commands probed, exit codes 0:2 / 1:51 / 2:86, **40 raw
  tracebacks**, `zarc --help` printing `python -m engineering …`, and `zarc doctor` instructing the user to read a
  `pyproject.toml` that no wheel contains. No clean-install evidence exists for Studio, for the verifier, or on any
  Linux or macOS target.
- No performance measurement exists for any component (gate 10, INCOMPLETE; the review host has no
  native toolchain, accelerator stack or browser engine). **Corrected 2026-12-31T00:50Z: both sentences are false.**
  This host has Chrome 159.0.8154.113 and Edge 159.0.4402.78 (re-measured by a concurrent lane, refuting my premise),
  and `ZARC-Studio@c5dd1ac3c3f7 docs/product-capture-and-performance-2026-12-30.md` carries the reference machine read
  from the OS (i7-1355U, 12 logical processors, 16,876,888,064 B RAM, Node v26.13.0, Intel Iris Xe), the measured
  renderer string `ANGLE (Intel, Intel(R) Iris(R) Xe Graphics … Direct3D11 …)`, and eleven SHA-256-distinct
  1600×1000 product screenshots indexed by `evidence/product-screenshots/capture-manifest.json`. Still true: no ZARC
  runtime performance measurement, no second host, and — correctly — no hardware-accelerated *qualification* claim.
- ZARC's main-tip suite record was **in progress** at measurement, not complete. **Settled 2026-12-31T00:50Z:**
  completed/success at `9144e01c9628`, 97 jobs = 96 success + 1 designed skip + 0 failure (run `52847353103`).
- `pre-main` has **zero workflow runs ever recorded** in three repositories (srs, verifier, .github);
  for srs and the verifier that is a genuine missing CI trigger, not a path filter. **Corrected 2026-12-31T00:50Z:**
  srs now has 2 `pre-main` runs and the verifier 3 — all `pull_request`-triggered and green at the candidate heads.
  The measured gap is **push**-triggered coverage: 0 push runs on `pre-main` in srs, the verifier and `.github`, and
  `.github` has no `pre-main` run of any kind. **Corrected again 2026-12-31T01:05Z:** `.github` gained
  `genesis-coordination.yml` at `f9cc293` (01:00:40Z) and now has green push and pull-request runs at its candidate
  head `f9df1c4` (`52875481887`, `52875487348`), so the push-coverage gap is srs (0 push / 2 PR) and the verifier
  (0 push / 3 PR) only.
- The published OAIF subject `v6.0.1` is **33 commits behind** `main`, and the `v6.0.1` release is an
  owner-directed waiver of pending review and rights records — not a review.
- OAIF has a `v5.0.0` tag with **no release** and a `v4.0.0` release with **no assets**; all four OAIF
  tags are **lightweight**, while ZARC's and Studio's are annotated and **unsigned**.
- All authorization limbs are open: `release_authorization: NOT_GRANTED`, `consumer_cutover:
  NOT_AUTHORIZED`, `independent_review: NOT_RUN`, `rights_clearance: NOT_RECORDED`.
- **Skipped tests are not passed tests**, and some suites are host-conditional.
- Operational cybersecurity posture was **not assessed** in this work package.
- This repository has no `CODEOWNERS`, and its `main` protection requires one human approval with
  **empty** required status checks — so no reviewer is nominated and no machine check stands between an
  approval and `main`.

## 12. Hardware and integration roadmap

[hardware-roadmap.md](hardware-roadmap.md) covers eight categories — laboratory
instruments, embedded boards, automotive reference platforms, communication lab interfaces,
GPU/accelerator platforms, controlled virtual+physical integration, engineering workstations, and HIL —
each with engineering purpose, current limitation, planned activity, expected deliverable, integration
effort, validation method, dependencies, sponsor relevance and public benefit.

Sequenced by cost-to-evidence: **workstations → GPU → instruments → comm lab → boards → virtual+physical
→ reference platforms → HIL.** No category claims compatibility with un-evaluated equipment, and no
partner, piece of owned equipment, funding source or date is asserted, because none exists in any record
we read. Categories 3 and 8 additionally depend on owner decisions and rights clearance this package
cannot make.

## 13. Governance, licensing and rights

- Default license: **Apache-2.0** per repository `LICENSE`; OAIF's historical `0.1.0-candidate.1`
  retains its original **MIT** grant at its pinned revision, and Apache-2.0 applies to eligible new
  material only. Each project defines its own licensing scope.
- ZARC vendors OAIF content under `docs/upstream/oaif-6.0.0/` with a `VENDOR-MANIFEST.json` recording
  per-file blob identities, plus `NOTICE` — an unusually good provenance practice, and the reason the
  section 5 divergence is detectable at all.
- SPDX headers are present on the files in this package.
- **`rights_clearance: NOT_RECORDED`** is the binding gap: the specification this ecosystem is built on
  has an open rights position. A licensing structure is not a rights decision.
- Review routing: the organization has 1 member and one closed 1-member `maintainers` team. Contributions
  are DCO-based. An agent-authored pass carries a provenance label and a `Review status NOT_RECORDED`
  line, and cannot satisfy a human review requirement.

## 14. What would change this assessment

In rough order of leverage:

1. **Publish a release at the declared version** for ZARC and Studio, or declare 1.0.0 as the supported
   line. Removes two FAIL gates and closes the declared-vs-published split.
2. **Reconcile `edition6/release.json`** between OAIF and ZARC, then re-pin consumers and re-run section 5
   to a non-zero-free result. Turns the Interfaces gate from FAIL to measured.
3. **Perform and record one clean installation per installable component on one named platform.** This is
   the dominant blocker between M3 and M4, and nothing else substitutes for it.
4. **Give the verifier a version and a release**, so "compatible verifier identity" is a name rather than
   a raw SHA, and re-point its lock at the released subject.
5. **Add a CI path to `pre-main`** in srs and the verifier, so the integration branch Genesis is assembled
   on is not unguarded in two of six repositories.
6. **Execute the section 10 sequence as one recorded integrated demonstration**, with named revisions,
   actual screenshots and unresolved disagreements written down.
7. **Owner authorization decisions** — independent review, rights clearance, publication, cutover. These
   are not engineering tasks and this package does not presume them.

**Until 1–6 are evidenced, Genesis is an evaluation candidate and this document is the accurate
description of an evaluation candidate.** Achieved capability: a coherent six-repository estate with real
CI, published specification archives, disciplined self-critical documentation and a reproducible
integrity check. Remaining opportunity: everything in sections 7 through 12 that a supported release
requires and this estate does not yet have.

---

## Provenance

Provenance: DELEGATED_AGENT_GENESIS_L9_DOTGITHUB_2026-12-31. Internal engineering review prepared by an
AI agent. This is not an independent, third-party or human qualification, it confers no approval,
sign-off, certification or publication authorization, and no reviewer, approver or review date is
recorded here because none exists. Quoted `actor: PROJECT_OWNER` values are strings read from the
repositories' own registers, not approvals this package granted or verified. Every command in
[ecosystem-release-manifest-method.md](ecosystem-release-manifest-method.md) re-derives every figure
above; run it rather than trusting this page.
