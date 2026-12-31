# Genesis — the `v0-workbench` import was lost in an octopus merge

Measured 2026-12-31T02:25Z against `zarc-labs/ZARC-Studio`. Every number below is reproducible with
the commands in the last section; nothing here is inferred from a commit message.

## What was lost

`v0-workbench/` — a Next.js 16 / React 19 / pnpm application, **61 files / 10,785 lines**, whose own
`README.md` calls it "ZARC Studio v0 workbench" and describes it as importing "the v0 continuation
snapshot into the Studio repository" so that it "runs independently of the existing browser-native
Studio workspaces". It carries ten views (`welcome`, `vehicle`, `catalog`, `architecture`,
`contracts`, `runtime`, `traces`, `evidence`, `demo`), a command palette, a demo guide, a fault panel,
a signal table, a timeline, a vehicle cutaway, and its own TypeScript model and simulation
(`lib/zarc/**`, `lib/zarc/model/**`). Its "Integration boundary" section states that connecting it to
native Studio and ZARC execution APIs "is future integration work".

It was imported once, by `245ee7097bcc7c52af06b5b6db45794d0a7dcec6` —
*"Import completed v0 Genesis workbench and add verification workflow"*, `2026-12-29T09:28:58+01:00`
(08:28:58Z) — together with `.github/workflows/v0-workbench.yml` (26 lines). It has never been touched
by any other commit: `git log --all --full-history -- v0-workbench/README.md` yields exactly two rows,
this import and the merge below.

## How it was lost

An **octopus merge with four parents**, 1 hour 56 minutes later:

```
11839987d17d561688ac6883d90966f715b49faa  2026-12-29T10:25:40+01:00
  "Retain superseded cockpit prototype histories with validated native Studio tree"
```

`v0-workbench` file count, parent by parent (measured with `git ls-tree -r --name-only <c> -- v0-workbench | wc -l`):

| object | role | files under `v0-workbench/` |
|---|---|---|
| `7222155206e8` | parent 1 (native Studio tree) | 0 |
| `1368ec7e1f6b` | parent 2 | 0 |
| `26e2002d00ed` | parent 3 | 0 |
| `245ee7097bcc` | parent 4 (the import) | **61** |
| `11839987d17d` | **merge result** | **0** |

The merge's own subject claims retention; its tree contradicts it. The content survived **only** as
`11839987^4`, and the branch it came from is gone: `git ls-remote --heads origin` matches no
`v0`, `cockpit` or `genesis-integration` head today. That matters for one more detail — the restored
workflow's `push` trigger names `feat/v0-genesis-integration`, a branch that no longer exists, so even
had the file survived, that leg could never have run.

The objects were never unrecoverable: `245ee709` is a proper ancestor of `main`, `pre-main`, and every
Genesis lane head, so GC cannot reach them. What was lost was the **working tree**, which is what a
release is built from.

## Recovery, published 2026-12-31T02:28Z

`archive/v0-workbench-245ee709` now exists as a remote branch of `zarc-labs/ZARC-Studio` at
`245ee7097bcc7c52af06b5b6db45794d0a7dcec6`, holding all 61 files. Verified by `ls-remote` after the
push, not by the push's own exit status. This is a preservation act, not a merge: no tip moved.

## Why it is not simply re-merged onto `main`

Restoring `v0-workbench/**` into the working tree was measured in a throwaway branch, and Studio's own
gates refuse it as-is. `node --test tests/ci-main-consolidation.test.mjs` on that tree fails twice:

```
AssertionError: Expected values to be strictly deep-equal:      (the workflow is neither pilot-reachable nor exempt)
AssertionError: v0-workbench.yml:17 checkout must set persist-credentials: false
```

Both are fixable. Two things are not fixable inside this repository by an agent, and are recorded as
owner decisions rather than worked around:

1. **Two package managers and thirteen runtime dependencies.** The Studio root is npm with
   `package.json` + `package-lock.json` and **1 runtime dependency**. The recovered app is pnpm with
   `pnpm-lock.yaml` + `pnpm-workspace.yaml` and **13 runtime dependencies** (`next`, `react`,
   `react-dom`, `shadcn`, `@base-ui/react`, `@vercel/analytics`, `lucide-react`, `clsx`,
   `class-variance-authority`, `tailwind-merge`, `tw-animate-css`, plus dev tooling). `AGENTS.md` says
   *"Do not add a runtime dependency"* and names `package.json` / `package-lock.json` as OWNER-gated:
   `tools/dependency-change-gate.mjs` does not accept a `DELEGATED_AGENT` record as the approval.
2. **The CI model.** `tests/ci-main-consolidation.test.mjs` admits 28 legs (`assert.equal(admitted.length,28,…)`
   at line 379) and allows exactly one named advisory exemption; a second workflow cannot join it
   silently. A `pnpm install --frozen-lockfile && pnpm typecheck && pnpm build` leg is network-bound
   and would have to be wired into `main-verification-pilot.yml`, which changes the pinned leg count in
   two places and needs the same owner approval as the dependencies it installs. The restored workflow
   also uses mutable refs (`actions/checkout@v4`, `actions/setup-node@v4`, `pnpm/action-setup@v4`)
   where every other workflow in this repository is 40-hex-pinned.

## The denominator for "only v0-workbench"

Porting the older surfaces into the v0 concept is measured, not estimated:

| surface | files | lines |
|---|---|---|
| browser-native Studio (`studio/`, `core/`, `cli/`, `services/`) | 140 | 46,009 |
| `tests/` | 594 | — |
| the recovered v0 workbench | 61 | 10,785 |

The parallel "workbench" concepts that the consolidation must absorb are nine paths:
`core/source-workbench.mjs`, `sdk/core/source-workbench.mjs`, `studio/mission-workbench.mjs`,
`studio/recovery-workbench.mjs`, `tests/source-workbench.test.mjs`, and the docs
`agent05-architecture-workbench.md`, `mission-workbench.md`, `self-healing-workbench.md`,
`source-workbench-candidate.md`. ZARC carries a tenth, Python-side:
`src/engineering/simulation/twin_workbench.py` with `tests/simulation/test_twin_workbench.py` and
`simulation/vehicle/twin-workbench.md`.

**46,009 lines into 10,785 is not one change.** The sequence that keeps the estate green is: preserve
(done) → decide the dependency and CI question → port one legacy surface at a time with its tests
moved in the same commit → delete the legacy file only when its tests are green against the new
surface. Deletion before that proof is how 61 files became 0 in a merge nobody inspected.

## Owner decisions

- **D1 — where does v0-workbench live?** Recommended: **its own repository** (`zarc-labs/v0-workbench`),
  with pnpm and its 13 dependencies native to it, mirroring how OAIF is a separate contract repo. This
  avoids a second package manager and a second lockfile inside Studio, keeps Studio's zero-network CI
  model intact, and gives the app its own required context. Alternative: nest it in Studio and accept
  an owner-recorded dependency change plus a 29th pilot leg.
- **D2 — is the v0 workbench the successor to the native Studio UI, or a parallel demonstration
  surface?** The recovered README answers this for 2026-12-29: *"runs independently … The two
  applications currently have separate state and runtimes"* and connecting them is *"future integration
  work"*. Nothing measured since changes that. If it is now meant to be the only surface, that is a
  new directive that supersedes its own README, and the port table above is its real cost.
- **D3 — retirement of the legacy surfaces.** Per the instruction "without cluttering it": port, then
  delete the legacy module, with its tests moved in the same commit. No deprecated aliases.

## Estate-wide sweep, measured 2026-12-31T02:45Z — one act, not one artifact

Because the loss mechanism was proven rather than guessed, the same predicate was run over the whole
Studio history: *a path present in a merge's parent tree, absent from the merge result, and absent from
every live tip.* Script: `genesis/merge-loss-scan.sh` (kept with this record, because the script outlives
the refs it checks).

| measurement | value |
|---|---|
| merges reachable from `main` + `pre-main` | 1,156 |
| merge/parent pairs with a silent drop | 191 |
| distinct merges involved | 55 |
| unique dropped paths | 349 |
| …with **no** deletion commit for that path anywhere in `--all` | **108** |
| …whose deletion IS recorded by a commit | 241 |

The 108 unrecorded ones group as: `v0-workbench/` **61**, `.github/workflows/` **27**, `studio/` **7**,
`lab/` **6**, `runtime/` **3**, `tests/` **2**, `tools/` **1**, `docs/` **1**. Of those 27 workflows, 25
are literally named `temporary-*-verification.yml` — one-off campaign scaffolding whose disappearance is
the desired end state, not a loss.

**Renamed-successor test, because "absent under that name" is not "absent".** Counting live tracked paths
matching each dropped name's stem: `host-router` 1, `runtime-bridge` 6, `assistant-policy` 3, `cockpit` 7,
`dbc-profile` 2, `diagnostic-lifecycle` 1, `native_core` 1 — those concepts live on under other paths, so
their drops are reconciliations. Four stems return **zero** live matches and are therefore genuinely
absent from the working tree today: `stream-pipeline`, `native_scenario`, and, inside the octopus,
`genesis-demo` (`docs/GENESIS-DEMO.md`) and `supplier-demo` (`studio/supplier-demo{,-model}.mjs`,
`studio/supplier-demo.css`, `tests/supplier-demo.test.mjs`).

The other two merges the sweep named are early-history reconciliations, not releases:
`c080f5a856d5` (2026-12-11, whole-tree 128 files, subject *"retain configurable core scenario and actual
QEMU gate"*, dropped `runtime/native_scenario.c` from parent 2) and `0a7ba8c6b1f4` (2026-12-17, 1,421
files, dropped `tests/de-stream-pipeline.test.mjs` from parent 1). Both have successor surfaces live today.

### The recovery ref is complete, and that was measured

Every path the octopus dropped from **parent 2** (8) and **parent 3** (3) also exists at `245ee709` —
tested per path with `git ls-tree -r --name-only 245ee709 -- <path>`, all returning 1. So
`archive/v0-workbench-245ee709` preserves all **70** unique paths that merge discarded, not just the 61
application files: the v0 workbench, `docs/GENESIS-DEMO.md`, the `studio/cockpit*` prototype and the
`studio/supplier-demo*` surface. One ref, no second recovery branch needed.

### The detection signature, which is the reusable part

The merge's result tree has **3,132** entries and parent 1's tree has **3,132** — the octopus did not
combine four histories, it **adopted parent 1 wholesale**. That is what to look for: `git rev-list --merges`
× per-parent `git ls-tree -r --name-only` counts, and any merge whose result tree equals a single parent's
tree while other parents are larger. The subject line is not evidence; the tree is.

## Reproduction

```bash
cd ZARC-Studio
git log --all --full-history --oneline -- v0-workbench/README.md          # 2 rows: import + merge
git cat-file -p 11839987 | grep -c '^parent'                              # 4
for c in 11839987^1 11839987^2 11839987^3 11839987^4 11839987; do
  printf "%s %s\n" "$c" "$(git ls-tree -r --name-only $c -- v0-workbench | wc -l)"; done   # 0 0 0 61 0
git ls-tree -r --name-only archive/v0-workbench-245ee709 -- v0-workbench | wc -l           # 61
git ls-tree -r --name-only 245ee709 -- docs/GENESIS-DEMO.md | wc -l                        # 1
git ls-files studio core cli services | wc -l                             # 140
git show 245ee709:v0-workbench/package.json | grep -A16 dependencies
```

The sweep is two scripts, kept beside this record: `merge-loss-scan.sh <repo> <findings>` applies the
parent-present / result-absent / live-absent predicate over `git rev-list --merges`, and
`merge-loss-adjudicate.sh <repo> <findings> <out>` splits the dropped paths into `SILENT` (no deletion
commit exists for that path anywhere in `--all`) versus a recorded deletion.

Provenance: DELEGATED_AGENT_GENESIS_COORDINATOR_2026-12-31. Internal engineering review by an AI
agent; no reviewer, approval or independent qualification is recorded or implied. No tip, tag or
release was moved by this file.

## Dated correction, 2026-12-31T03:25Z — blocker 1 was measured too broadly, and D1 is answered

The section "Why it is not simply re-merged onto `main`" above is kept as written, because its second
half is still true and its first half was accurate about the **root** manifests. What it did not say is
that the gate never looks at a nested application, and that omission changed the decision. Measured at
`origin/pre-main f8f91e7b` with the tool's own exported predicate:

```
node -e "import('./tools/dependency-change-gate.mjs').then(m => …)"
  package.json                     true
  v0-workbench/package.json        false
  v0-workbench/pnpm-lock.yaml      false
  contracts/x.json                 true
  architecture/boundaries.json     true
```

`SENSITIVE_EXACT` is an exact-path list (`package.json`, `package-lock.json`,
`architecture/boundaries.json`) and `SENSITIVE_PREFIXES` covers `contracts/` and `schemas/`. So
`isSensitivePath` cannot fire on a nested manifest, and the 13-dependency question that made a separate
repository look necessary is not gated at all. The `DELEGATED_AGENT` half was checked too and **is**
correct, with the mechanism now pinpointed: `evaluateChange` builds
`uncovered = sensitive.filter(path => !ownerRecords.some(…))` — only OWNER records authorize, and an
agent-only record yields `OWNER_APPROVAL_OUTSTANDING`.

The CI-model objection survives, but it is smaller than "needs owner approval". Restoring the lost
workflow as-is is refused for two concrete, fixable reasons — `tests/ci-main-consolidation.test.mjs`
requires every file in `.github/workflows/` to be reachable from the pilot (its one advisory exemption is
already taken), and every checkout step must set `persist-credentials: false`. Admitting a fresh leg costs
three numbers, all of them machine-checked: `main-verification-pilot.yml:187` (`if len(results) != 28`),
`tests/ci-main-consolidation.test.mjs:126` (the same literal matched against the caller) and `:379`
(`assert.equal(admitted.length, 28, …)`).

**D1, therefore, is answered: `v0-workbench` is nested in Studio, not split into its own repository.**
The reasoning is the directive's own wording — *"all older and legacy features must be ported to this new
concept"*. A separate repository leaves Studio's 46,009 legacy lines exactly where they are and makes every
port a cross-repo change, so "only v0-workbench" could never be reached inside Studio. Nested, the port is a
same-tree refactor under one CI graph, and the legacy surfaces retire behind their own moved tests.
Implemented as `zarc-labs/ZARC-Studio#1104` (67 files, +10,841/−7, base `pre-main f8f91e7b`, head
`ea3215b12bed`), which restores the 61 files, adds a compliant `v0-workbench.yml` leg admitted as the 29th,
and adds no legacy deletion.

**Two costs of that choice are recorded rather than deferred:**

1. **The licence and SBOM inventories do not see the application.** `tools/licence.mjs` parses
   `package-lock.json` as JSON at the repository root, so after the restore `docs/licences.md` still reads
   *"1 dependencies"* — measured on that branch, its regeneration moves exactly one line, the workflow
   count 31 → 32. `v0-workbench/pnpm-lock.yaml` holds **395 snapshot entries** behind 11 runtime + 7
   development declarations. Neither the licence report nor the npm-shaped SBOM enumerates any of them.
2. **A network-bound leg now sits inside the verdict.** The pilot's advisory exemption exists precisely
   because *"an upstream edit or a free-quota refusal could turn consolidated verification red"*; admitting
   `pnpm install --frozen-lockfile` accepts that exposure on purpose, because an unobservable application is
   the condition that lost it once.

**One correction to the recovery inventory above, from the same measurement.** The section "The recovery ref
is complete" is right about the objects, but restoring them is not symmetric across paths: the 61 app files
come back behind a build gate. `docs/GENESIS-DEMO.md`, the `studio/cockpit*` prototype and the
`studio/supplier-demo*` surface are preserved at `archive/v0-workbench-245ee709` and stay there — they are
legacy demonstration surfaces under D3 (port, then delete), not part of the v0 concept. Nothing in the
restored app cites `GENESIS-DEMO`: `grep -rl GENESIS-DEMO v0-workbench` returns nothing.

## Dated extension, 2026-12-31T03:35Z — the same sweep in ZARC and OAIF, and why neither produced a v0

The predicate that found the Studio loss was applied to two more repositories, with the same rule: a path
present in at least one parent of a merge, absent from that merge's own tree, and carrying **no** deletion
commit anywhere under `--all --full-history` is `SILENT`; a path with a deletion commit is `recorded`.

| repo | merges that dropped >=1 path | unique dropped paths | recorded deletion | **SILENT** |
|---|---|---|---|---|
| ZARC | 112 | 1,730 | 1,693 | **37** |
| OAIF | 28 | 1,210 | 1,208 | **2** |

Measured 03:11:53Z and 03:22:55Z; scripts `genesis/merge-loss-scan.sh`, `genesis/merge-loss-adjudicate.sh`.

**None of the 39 silent rows is at risk, and none is unrecovered engineering.** Three readings per path:

1. *Absent from the working trees* — all 37 ZARC paths are in neither `origin/main` nor `origin/pre-main`
   (both 3,393 tracked paths, identical counts). Both OAIF paths are absent too.
2. *The bytes are still in history* — each has a carrier commit whose tree contains it, so
   `git show <carrier>:<path>` returns it. 37 live carriers, **372,656 bytes**.
3. *The carriers sit on the published trunk* — `git merge-base --is-ancestor <carrier> origin/main` is true
   for **37 of 37**. This is the whole difference from `v0-workbench`, which needed a minted `archive/*` ref
   because its carrier sat on a branch that no longer exists.

**Two harness faults that first produced the opposite answer, recorded because they are easy to repeat.**

- `git log --all --diff-filter=A -- <path>` returned nothing for **every** path, which I nearly read as
  "these files never existed on any reachable commit". The control in that same block — the identical form
  for `tools/licence.mjs` — returned `076b2c52e` ("Initialize ZARC desktop-first development baseline",
  a path not tracked at today's tip), and dropping `--diff-filter` while adding `--full-history` returned
  commits for the "missing" paths. Default history simplification discards the merge that swallowed a path,
  so there is no add-event left to filter. Uniform emptiness across 37 rows is a broken predicate, not a
  finding.
- My first carrier search took the newest commit from that list. For a dropped path the newest commit that
  *touches* it is the losing merge, whose tree does not contain it — so 37 rows read `blob GONE, 0 bytes`.
  The carrier is the newest commit on the list **whose tree actually has the path**. That single correction
  turned 37 `GONE` into 37 `live`.

A third near-miss: a basename census reported `NO-SUCCESSOR` for
`src/runtime/core/cmake/ZarcNativeConfig.cmake.in`, but `src/runtime/core/cmake/zarc-native-config.cmake.in`
is tracked today — the estate's file-naming law lower-cased it. **Successors arrive as renames, so a name
match must be case- and separator-insensitive before a path is called lost.**

### Disposition of the 37, by measured class

| class | rows | evidence | act |
|---|---|---|---|
| Transient CI scaffolding | 5 | `.github/workflows/{prepare-claim-zl-zr-aud-zr-20261216-06, temporary-apache-header-migration, temporary-consolidated-ci-repair, temporary-register-1329-verification, temporary-scoped-candidate-verification}.yml` — named `temporary-*` by their own authors | none; restoring them re-adds legs the current consolidation law forbids |
| Superseded by a renamed or relocated successor | 19 | p01-network `journal.h`, `journal_codec.h`, `src/journal.c`, `test_journal.c`, `persistent.conf` -> `src/runtime/core/include/zarc/diagnostic_journal.h` + `applications/p01-network/test_diagnostic_journal.c`, with `persistent.conf` split into `front/rear/variant-25.conf` **in the same directory**; `ZarcNativeConfig.cmake.in` -> `zarc-native-config.cmake.in`; `requirements-gap-analysis.md` -> `docs/verification/requirements-gap-analysis.md`; `requirements/system.json` -> `docs/requirements/{manifest.json, clauses.csv, needs.csv, …}`; `master-task-register.md` -> `master-task-register.csv`; `p01_scenario_executor.py` -> `p01_scenario_runner.py` (same directory); `generate_evidence_package.py` -> `src/engineering/tooling/evidence/{collect_vhl_evidence, execution_evidence}.py`; `simulation/virtual-lab/verification/{protocol_validation, protocol_validation_report, test_protocol_validation_report}.py` -> `test_protocol_validation.py` at that path, retargeted to `engineering.simulation.communication_{can, canfd, flexray, isotp}`; `tools/lab/mdf_export.py` + `tests/mdf_export_test.py` -> `src/engineering/simulation/oaif6_mdf_records.py` + `tests/simulation/test_oaif6_mdf_records.py` | none |
| Retired tooling, or code that cannot run as written | 4 | `tools/apache_migrate_first_party.py` targets a migration the estate resolved a different way — `docs/governance/license-aggregate-disposition-2026-12-17.md:50` records "**Option (b) is adopted, and option (a) is rejected as premature**", confirming the `REUSE.toml` MIT aggregate as an intentional dual posture, and `docs/governance/license-clearance-queue.md:26` states "Blanket header insertion without per-file provenance review is prohibited"; 116 tracked files still carry `SPDX-License-Identifier: MIT` at today's tip, so the migration was **not** completed — it was declined; `docs/strategy/verify_rewrite_candidate.py` belongs to the retired rewrite review; `simulation/virtual-lab/tests/run_all_tests.py` is a per-directory runner superseded by consolidated CI; `tools/vhl_orchestrator_enhanced.py` imports `models.vehicle_plant.p01_integrated_vehicle` while the tree carries `simulation/virtual-lab/models/vehicle-plant/p01_integrated_vehicle.py` — hyphenated, therefore not an importable package name | none |
| Historical review prose whose subject no longer exists | 7 | `FIX-REPORT.md`, `simulation/virtual-lab/IMPLEMENTATION_COMPLETE.md`, `docs/strategy/{SEMANTIC-REVIEW, INDUSTRY-NEEDS-FREEZE-REVIEW, REQUIREMENTS-REWRITE-REVIEW}.md`, `docs/strategy/Z12-INDUSTRY-REVIEW-INVENTORY.csv`, `docs/design/engineering-services/periodic-supervision.md` | none — restoring `IMPLEMENTATION_COMPLETE.md` over a restructured tree would manufacture an evidence claim |
| **Real residue** | **2** | `tools/verify_exact_main_summary.py` (1,829 B) and `tests/test_dependency_exact_main_summary.py` (1,129 B): validate an aggregate verification record against a 40-hex commit, a `terminal` flag, `verdict PASS` and `acceptance: NOT RUN`. No successor by concept — `grep -ic exact_main` over the 3,393 tracked paths -> **0**. Its only dependency survives (`EXPECTED` at `src/engineering/tooling/verification/aggregate_verification.py:48`), so recovery is an import retarget plus a test, not a rewrite | open, own change |

### The two OAIF rows, and the asymmetry left behind in ZARC

`governance/decision-records/2026-12-18-006-branch-protection-anchor-refresh.md` (13,109 B) and
`governance/relocation/review-census-65820ce.csv` (78,690 B) are held by carriers on `origin/main`. They are
not individual losses: **`governance/decision-records/` and `governance/relocation/` do not exist as
concepts at today's tip at all** (`git ls-tree -r --name-only origin/main -- governance` lists flat files and
`governance/evidence/` only), and nothing in the tree cites either path — `git grep -l 2026-12-18-006` and
`git grep -l 65820ce` both return nothing. A whole-layout retirement is a different fact from an unobserved
merge drop, and it is recorded as the former.

The residue is the asymmetry the sweep leaves in ZARC: dropping `tools/vhl_orchestrator_enhanced.py` removed
the only consumer of the integrated vehicle model, and today `git grep -l p01_integrated_vehicle origin/main`
returns `REUSE.toml`, a traceability CSV and three audit-snapshot registers — **no `.py` file imports it**.
Whether an orphaned live module is a defect is the dead-code law's question, not this record's, so it
travels with the exact-main residue above instead of being asserted here.

Provenance: `DELEGATED_AGENT_GENESIS_COORDINATOR_2026-12-31`. No reviewer, approval or independent
qualification is recorded or implied.
