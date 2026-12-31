# Genesis — maturity assessment (directive §19)

Measured 2026-12-31 by lane L9-dotgithub, against the revisions in
[ecosystem-release-manifest.json](ecosystem-release-manifest.json).

## Framework as applied

The six-level ladder used here, stated so that every assignment below is falsifiable:

| Level | Meaning | Test this lane applied |
|---|---|---|
| **M0** | Concept only | Nothing exists in a repository |
| **M1** | Documented design | Written intent, no executing code |
| **M2** | Working code in the authoring context | Executes in a checkout; no release object, no reproducibility contract |
| **M3** | Integrated candidate | Reproducibly executed by a hosted pipeline at a named revision; scope and limitations written down; **not installable, not released at its declared version** |
| **M4** | **Supported engineering release** | **All four** present: (1) installation on a named platform actually performed, (2) a defined supported scope with behaviour specified, (3) release verification tied to the published artifact, (4) known limitations documented. Target level for Genesis's explicitly supported scope |
| **M5** | Externally validated | Independent third-party review or qualification with an identifiable external reviewer |
| **M6** | Production / field accepted | Deployed in production or a real vehicle, accepted by a party outside the organization |

**M5 and M6 are not assignable to anything in this estate.** They require evidence that must come from
outside the organization, and the estate's own records state the opposite position: `independent_review:
NOT_RUN`, `rights_clearance: NOT_RECORDED`, and `self_attested: true` / `external_pinned_record: false`
in OAIF's gate register. An AI-agent engineering pass — including this one — is internal review and
cannot supply the external limb at any level.

## Component classifications

| Component | Measured level | Why that level and not the next one |
|---|---|---|
| **OAIF** (specification) | **M3** | Has the most M4-shaped evidence in the estate: two published releases with assets and digests (v6.0.0, v6.0.1), a stable interface identity `oaif/6.0.0`, hosted checks green at `main` (`Edition 6 contract checks` 52846293332), and unusually good limitation documentation. Blocked on the third M4 limb: release verification tied to the artifact is contradicted by the artifact's own contents — `edition6/release.json` inside the published `OAIF-6.0.1.zip` still reads `publication: blocked` with review, rights and owner `pending`. A released object that declares itself unauthorized is a published identity, not a supported release. |
| **zarc-master-srs** (requirements) | **M3** | `v5.0.0` published with 3 assets, annotated tag, `Consolidated verification` 52638771114 green at `main`, `SHA256SUMS.txt` for the archive. Not M4 because the *content* scope is undefined rather than verified: 15 of 1,183 rows classified at the kickoff reading, 1,168 untriaged, `approved: false`. A register cannot be a supported release of requirements while 98.7% of them are unclassified. |
| **OAIF-verification** (verifier) | **M2** | Genuinely executes — `OAIF external reference verification` 52641528535 completed/success — and carries a real reproducibility contract in `source-lock.json` with per-file SHA-256 and byte counts, which is more than most M2 harnesses have. Held at M2 by publication state, not quality: **0 tags, 0 releases, no `package.json`, no version string of any kind**. It cannot be named, only quoted by raw SHA. Its own scope line also caps it: "Not a qualification decision or separate independent implementation." |
| **ZARC** (tooling/runtime) | **M3** | 3,389 tracked files, `pyproject.toml` declaring `zarc-engineering 6.0.0`, an annotated `v6.0.0` tag, suite runs at `main` tips (last settled 52813946240; 52847353103 in progress at measurement), a vendored contract tree with a 512-entry manifest. Not M4 on two limbs at once: **installation** (no clean-install evidence; the only "SDK" artifacts are 4.5 KB text bundles whose own `scope.txt` says "no desktop installer, signing or physical acceptance") and **release verification at the declared version** (6.0.0 has no release object; every artifact is 1.0.0). |
| **ZARC-Studio** (front end) | **M3** | The best-hosted-testing posture in the estate: `Consolidated main verification` 52846794524 completed/success at the current `main` tip, plus a published platform declaration that *distinguishes verified from declared targets* — a documentation practice most M4 projects skip. Not M4 for the same reason in the project's own words: `linux-x64` is the only VERIFIED target, that row notes "Installation, signing, upgrade and qualification remain unassessed", the other five are `PENDING` with `"evidence": []`, and the document's `refusal` field states "no target is QUALIFIED by this document". Published artifacts are again 1.0.0 against a declared 6.0.0. |
| **.github** (coordination/presentation) | **n/a — not maturity-bearing** | Documents, issue templates and two read-only advisory workflows. It publishes no artifact, has no version and gates nothing: the citation workflow declares no `workflow_call`, so nothing here changes another repository's verdict. Classifying it M0–M6 would misuse the scale. |

## Capability classifications (where the component level hides the real position)

Component levels average away the differences that matter to an evaluator:

| Capability | Level | Evidence / gap |
|---|---|---|
| Interface contract specification | **M3** | Format `oaif/6.0.0` stable across a patch release; three of five carried consumer inputs byte-identical to source |
| Carried-contract integrity (ZARC/Studio ← OAIF) | **M2** | The release identity file itself diverges (`8e0c4abc…` vs `3869a4c4…`); Studio reconstructs to the divergent variant. Measured, unresolved for two days |
| Verifier↔specification pairing | **M2** | `source-lock.json` pins OAIF `375c3186…` = **260 commits behind** `main`, predating `v6.0.0`. Historical-reference lock, not a release pairing |
| Requirements baseline traceability | **M1** | ZARC names `3.0.0-draft.1`; srs is at 5.0.0; no measured mapping document located by this lane between them |
| Hosted verification execution | **M3** | Five of six repositories green at `main`; **zero** runs ever on `pre-main` for srs, verifier, .github; no candidate revision has a suite run. **Both clauses after the first are superseded:** re-measured 2026-12-31T00:50Z five of six candidate heads carry green runs at the exact head (srs including `Required consolidated verification verdict`), and 01:05Z re-measurement adds `.github` (`52875481887` push, `52875487348` pull_request at `f9df1c4`), leaving srs and the verifier push-uncovered on `pre-main`. Re-read 01:48Z: `.github` is green on both triggers at its **records head** `b133f0529861` too (6 runs on its `pre-main`, 3 push, all success), so the push-uncovered pair is still exactly srs and the verifier — 5 and 4 `pre-main` runs, all `pull_request`. The M3 ceiling holds: coverage is still partial-class (ZARC's candidate run is the pre-merge subset), unsigned, and un-integrated across one candidate set |
| Distribution artifact integrity | **M2** | Digests and sizes are recorded and correct, which is the good half; the names and versions contradict the declarations, which is the disqualifying half |
| Installation on a named platform | **M1** | Declared targets exist; performed installations do not |
| Limitation documentation | **M4-quality within an M3 component** | The estate documents its own gaps better than most releases document theirs — dated corrections, `refusal` fields, "Skipped is not passed", agent-provenance labels. Credit where measured; it still does not constitute a supported release |
| Independent qualification | **M0** | `independent_review: NOT_RUN`, signing NOT RUN, no external reviewer identity anywhere |

## The M4 target

**Genesis RC1 does not currently meet M4 for any component.** The highest measured level is M3, reached
by four of the five product repositories. That is the honest reading of the evidence, and it is a
narrower gap than it sounds: what separates M3 from M4 here is concentrated in two limbs.

1. **Installation evidence.** One clean install per installable component on one named platform, recorded
   with pre/post state, converts ZARC and Studio from M3 toward M4. Nothing else on the list substitutes;
   CI-green is M3 evidence, and the estate already has it.
2. **Release verification tied to the published artifact at the declared version.** Either publish a
   `v6.0.0` release for ZARC and Studio with artifacts built from that revision, or declare 1.0.0 as the
   supported line. Right now the tag advanced and the release did not.

OAIF additionally needs its authorization limbs (`publication`, `independentReview`, `rights`, `owner`)
resolved by an owner decision, which is outside engineering scope. The verifier needs *a version and a
release* before the compatible-verifier field in any manifest can hold a name instead of a SHA.

**M4 must not be asserted for Genesis on the strength of these documents.** Targeting a level and
reaching it are different claims; the kickoff register's `maturity_achieved: NOT_ASSESSED` was correct
and is superseded by this file's per-component assignments, each of which names the limb that caps it.

## Provenance

Provenance: DELEGATED_AGENT_GENESIS_L9_DOTGITHUB_2026-12-31. Internal engineering review by an AI agent;
this is not independent or third-party qualification and cannot satisfy a human review requirement. No
level above was assigned on document evidence alone; where a component's only claim was a document, that
is recorded in the row. M5/M6 were deliberately left unassigned rather than marked as pending.
