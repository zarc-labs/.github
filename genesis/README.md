# ZARC Labs Genesis: candidate coordination register

**RC1 in progress, 2026-12-30. Not a production release or authorization.** Genesis is the coordinated initiative, not a component version.

> **Superseded on 2026-12-31 for measurement purposes.** This register is the kickoff record and is kept
> intact as written; it is no longer the authoritative value set. For current revisions, artifacts, four-state
> status per component, gate rows with named evidence, maturity levels, the hardware roadmap and the evaluator
> package, read [ecosystem-release-manifest.json](ecosystem-release-manifest.json) and its
> [method record](ecosystem-release-manifest-method.md), plus
> [kickoff-corrections-2026-12-31.md](kickoff-corrections-2026-12-31.md) for the eleven places today's
> measurement differs from what is written below. Nothing below was edited; each superseded value stays where
> it was recorded. Issue dispositions under directive §20, including four corrections — to a paged job count, to a
> conflated metric predicate, to counting a skipped job as a pass, and to one claim this act itself published — are in
> [issue-dispositions-2026-12-31.md](issue-dispositions-2026-12-31.md). Directive §12's executed cross-repository
> run, including the one leg that measurement shows does not connect, is in
> [cross-repo-demonstration-2026-12-31.md](cross-repo-demonstration-2026-12-31.md). The gate table and the release
> strategy's own premises were then re-measured against the candidate tips — five stale assertions retired, one
> over-scored FAIL corrected, and the open gaps re-ranked — in
> [gap-reevaluation-2026-12-31.md](gap-reevaluation-2026-12-31.md). The consolidated §24 report over all six
> repositories, with per-repository evidence, the CI table of run ids, the issue disposition summary, sponsorship
> readiness and the remaining owner decisions, is
> [final-report-2026-12-31.md](final-report-2026-12-31.md); it is a timestamped snapshot and carries a re-measurement
> command because the estate moves. The release act that followed those promotions — Studio `v6.0.1` tagged and
> published at the green promoted `main` tip, ZARC `v6.0.1` still waiting on its own verdict at its own SHA —
> is measured in [publication-act-2026-12-31.md](publication-act-2026-12-31.md), with the machine rows under
> `publication_act_2026_12_31T0410Z` in the manifest. Ecosystem `publication_disposition` is unchanged at
> `NOT_AUTHORIZED`.

## Starting inventory

These exact remote source revisions are the review inputs, not a tested compatible bundle.

| Repository | Main at kickoff | Pre-main at kickoff | Responsibility |
|---|---|---|---|
| [zarc-master-srs](https://github.com/zarc-labs/zarc-master-srs/tree/ef6cad19c9208d24748ed598e08681115f039dc4) | `ef6cad19c9208d24748ed598e08681115f039dc4` | Absent | Draft requirements |
| [OAIF](https://github.com/zarc-labs/OAIF/tree/1a04f4a1c65047a312e090398404244fdf13baf9) | `1a04f4a1c65047a312e090398404244fdf13baf9` | `c0e5b33c0674079033111b6f750278abc8e0a7d9` | Contract-only specification |
| [OAIF-verification](https://github.com/zarc-labs/OAIF-verification/tree/3a569a77a05c31f4b78464d01b016cb32fe31c23) | `3a569a77a05c31f4b78464d01b016cb32fe31c23` | Absent | Reference verification |
| [ZARC](https://github.com/zarc-labs/ZARC/tree/9144e01c9628f38a42fcc83344a6c36887ae826a) | `9144e01c9628f38a42fcc83344a6c36887ae826a` | `ef3c0b133d284bda43bec0f87b6c08659bebe15b` | Engineering tooling and runtime candidate |
| [ZARC-Studio](https://github.com/zarc-labs/ZARC-Studio/tree/648f671a005265bd51a17b5a1397ea41e54b4360) | `648f671a005265bd51a17b5a1397ea41e54b4360` | `4923f1973a7fab52d38fd38fd4e55eb4ee314046` | Visual engineering and simulation |
| [.github](https://github.com/zarc-labs/.github/tree/e8e16b5ffcbead85b5fb1e5116259d5cf912aefe) | `e8e16b5ffcbead85b5fb1e5116259d5cf912aefe` | Absent | Coordination and presentation |

OAIF pre-main was one commit behind main; ZARC and Studio were two behind each, all zero ahead. Retain all history and unique work.

## Candidate boundaries

| Component | Declared identity | Evaluation entry point and limitation |
|---|---|---|
| Master SRS | 5.0.0; 1,183 draft requirements, 57 domains | [Register](https://github.com/zarc-labs/zarc-master-srs/blob/ef6cad19c9208d24748ed598e08681115f039dc4/README.md); no automatic supersession of approved authority |
| OAIF | Release 6.0.1; format oaif/6.0.0 | [Genesis declaration](https://github.com/zarc-labs/OAIF/blob/1a04f4a1c65047a312e090398404244fdf13baf9/edition6/genesis-zonal.json); publication blocked, contract only |
| Verifier | Separate revision; no release version claimed | [Execution scope](https://github.com/zarc-labs/OAIF-verification/blob/3a569a77a05c31f4b78464d01b016cb32fe31c23/README.md); synthetic reference checks, not independent proof |
| ZARC | Software 6.0.0, requirements 3.0.0 | [Quickstart](https://github.com/zarc-labs/ZARC/blob/9144e01c9628f38a42fcc83344a6c36887ae826a/README.md); checkout-based verification, installed console has narrower scope |
| Studio | Software 6.0.0 | [Quickstart](https://github.com/zarc-labs/ZARC-Studio/blob/648f671a005265bd51a17b5a1397ea41e54b4360/README.md); beta synthetic and authorized recorded data workflows, platform acceptance incomplete |

These are proposed evaluation boundaries, not a frozen scope, final compatibility matrix or M4 classification.

## Central task register

| ID | Owner | Acceptance evidence needed | Status |
|---|---|---|---|
| GEN-01 | Master SRS | Reviewed applicability, stable IDs, allocation and evidence disposition | In progress |
| GEN-02 | OAIF | Distinct version/format, normative scope, Genesis declarations and limitations | In progress |
| GEN-03 | Verifier | Exact source pairing, reproducible scoped results | In progress |
| GEN-04 | ZARC | Checkout/distribution boundary, functional reference scenario, preserved functionality | In progress |
| GEN-05 | Studio | Existing workflows inventoried; guided first-use and supported operations | In progress |
| GEN-06 | Integration | Candidate manifest and measured cross-repository compatibility | Incomplete |
| GEN-07 | Verification | Final integrated applicable campaigns and clean-install evidence | Not run |
| GEN-08 | Presentation | Evaluation guide, real screenshots, maturity evidence and hardware roadmap | Partially prepared |
| GEN-09 | Owner and applicable reviewers | Genuine applicable publication, rights and acceptance decisions | External decision required |

No task is complete on the strength of a proposed document alone. Record each implementation commit, evidence scope and disposition. Preserve roadmap issues and acceptance criteria.

## Reference evaluation sequence

1. Read the master SRS applicability and ZARC controlled baseline; record applicable requirement IDs.
2. Open OAIF Genesis zonal declaration and normative schema; record format and source revision.
3. Review verifier instructions and exact source pairing; record actual campaign scope and results.
4. Follow ZARC's checkout-based engineering commands; record scenario and evidence, without assuming installed-only parity.
5. Follow the Studio local workspace instructions; inspect synthetic vehicle, architecture, signal and evidence views. Record project identity, observations and actual screenshots.
6. Establish the data interchange and trace relationships explicitly. A shared label is not evidence that the full end-to-end interchange works.

This plan has not been executed as one integrated demonstration.

## Release gates

Architecture, requirements, interfaces, implementation, compatibility, testing, distribution, installation, documentation, performance, licensing, release evidence, demonstration and sponsorship package: **INCOMPLETE**. Authorization: **EXTERNAL DECISION REQUIRED**. Individual historical CI results do not qualify the coordinated candidate. No local build or complete Genesis campaign was performed for this kickoff. Operational cybersecurity tasks are outside this work package and unassessed here.

## Proposed sponsorship roadmap

| Equipment | Development milestone | Evidence before any compatibility claim |
|---|---|---|
| Oscilloscope and laboratory instruments | Correlate simulated signals to controlled bench measurements | Identified instrument, calibrated measurement, repeatable example |
| Embedded boards and reference platforms | Exercise sample interfaces on a named target | Target build and observed behavior |
| Communication laboratory equipment | Observe approved bench data exchange | Defined isolated lab scope and measured outcomes |
| GPU/accelerator and workstation | Profile Studio visualization and simulation | Named hardware, workload, startup/render/memory measurements |
| Hardware-in-the-loop equipment | Compare virtual behavior to permitted bench equipment | Controlled scenarios, expected and actual outcomes |

These proposals do not establish current compatibility, available equipment or partner commitments. Public benefit would be reproducible, openly documented engineering examples. Priorities and equipment selection require owner input.

## Promotion conditions

Consolidate in pre-main; preserve unique work. Record exact candidate revisions, applicable hosted verification results, observed installation behavior, interoperability and owner decisions. Do not promote incomplete engineering work. M4 is the target, not a result of this document. M5/M6 require external evidence.

## Reproducible source-alignment check

Use the exact source revisions recorded in [the source comparison record](reference-source-comparison.json), or select and record a new explicit set. From the coordination checkout, run `node genesis/compare-reference.mjs <OAIF-checkout> <ZARC-checkout> <Studio-checkout>`. Run `node genesis/compare-reference.mjs --self-test` to exercise the comparator's focused assertions without source checkouts.

The 2026-12-30 source comparison measured three matching carried inputs (Genesis declaration, bundle schema and language), one inventory-only ZARC entry (migrated temperature), and one different carried release manifest. The declared verifier pin and consumer identities must also be reconciled; matching declaration text does not authorize or verify a release. The comparator exits nonzero on difference. The record distinguishes direct remote observations from its local synthetic self-test; no integrated runtime, installation or conformance verdict follows from either. Use the [candidate manifest](candidate-manifest.json) for the current candidate status and outstanding gates.

## Genesis OAIF distribution: the two-asset route for 6.0.2

Measured 2026-12-31 against OAIF `1ed6caec127a` (the Genesis integration tip, `governance/README.md` register of
184 tracked paths): the published `OAIF-6.0.1.zip` carries **34 files**, and the paths absent from it include the
whole schema collection (13), the conformance corpus (44), the specification text (8) and the governance records
(15). Directive §8 lists the schema collection and the portable conformance vectors as Genesis contents, so the
published bundle is incomplete for an independent evaluator who installs only the release asset.

Widening that bundle is refused by the pinned verifier, not by OAIF: `edition6/candidate.py:56` requires
`artifacts` to equal exactly the tracked `edition6/` set, and `edition6/distribute.py:15` requires `distribution`
to equal a closed literal of seven paths. Either edit raises before any archive is written, so the 34-file review
bundle stays as it is and carries what it has always carried.

`genesis/oaif-tree-archive.sh` therefore produces the complementary asset: every tracked path at one revision,
verified path by path and blob by blob against `git ls-tree` rather than by size. From an OAIF checkout:

```
bash genesis/oaif-tree-archive.sh <revision> 6.0.2 <output-dir>
```

It writes `OAIF-6.0.2-tree.tar.gz` plus a `.sha256` sidecar and refuses to run outside a checkout, against an
unknown revision, or on a version token that is not a plain version string. Measured at
`1ed6caec127a`: 184 tracked paths, every blob byte-identical, coverage `conformance=44, schemas=13,
specification=8, governance=15, edition6=27`, and
`sha256 ba58b99f7f41e527caa56ac483b1dd9ab4eac57536918888350853ad3bad353c` reproduced on a second run three
seconds later and verified with `sha256sum -c`. Two runs of the same command must agree; if they do not, the
script has gained a wall-clock dependency and is wrong. Note that `git archive --mtime` is the trap: it emits a
`pax_global_header` stamped with the current time, which made the digest differ by one second in measurement.

This section records a mechanism, not a publication act. No tag, release or asset was created or changed here:
`v6.0.1` and its assets remain byte-identical with the dated bundle-completeness notice appended to release
`501442517`, `edition6/release.json` still reads `publication: blocked` with all three decisions `pending`, and
the 34-file review bundle remains a CI product because `distribute.py` needs the `evidence/` inputs that only
`.github/workflows/edition6.yml` creates. Publishing 6.0.2 requires the OAIF promotion to land, a green run at
that tip, and an owner release decision.
