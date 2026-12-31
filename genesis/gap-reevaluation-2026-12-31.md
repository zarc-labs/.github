# Genesis — gap re-evaluation against the release strategy (directive §6, §22, §24)

Measured **2026-12-31T00:44–00:52Z** by the coordinator lane, against **live remote refs** (`gh api`) and
**detached worktrees at each repository's Genesis candidate tip** (`tmp/gap-{OAIF,ZARC,ZARC-Studio}`). Every figure
below was produced in this window; the re-measurement commands are at the end.

## Why this document exists

Two earlier records answered "what are the gaps": the release strategy assessment (ten-item readiness checklist,
"86 open issues", "ZARC: Running") and [gate-assessment.md](gate-assessment.md) (fifteen gates, written 2026-12-30
against **`main` tips** while the specialist lanes were still landing on `pre-main`). Since then the lanes landed,
an external alignment act merged into three repositories, and OAIF changed the one file the Interfaces gate turns
on. Re-reading those records as current would now be wrong in **both directions** — it would understate closed work
and overstate one defect's severity. This pass re-measures every gap claim rather than carrying either record.

## 1. Estate state, measured now

| repository | `main` | Genesis candidate (`pre-main`) | open PR | green suite evidence at the candidate head | open issues |
|---|---|---|---|---|---|
| OAIF | `1a04f4a1c650` | `1ed6caec127a` | #528 | `Edition 6 contract checks` success + `contracts` check-run | 24 |
| ZARC | `9144e01c9628` | `9ca241746342` | #1913 | `Required pre-merge verification verdict (subset)` success (subset, not the 97-job consolidated) | 27 |
| ZARC-Studio | `648f671a0052` | `c5dd1ac3c3f7` | #1099 | `Regenerate every published surface and compare` + `Generated-surface drift gate` success | 31 |
| OAIF-verification | `3a569a77a05c` | `97aeb11c7831` | #18 | all four reference-verification legs success | 1 |
| zarc-master-srs | `ef6cad19c920` | `58d7211f4fac` | #6 | **`Required consolidated verification verdict` success** — the only candidate head carrying the required context | 0 |
| .github | `e8e16b5ffcbe` | `2b500ecd001e` | #31 | none (only a third-party review app); 0 workflow runs on `pre-main` ever | 0 |

Tips, head counts and issue counts moved since the strategy reading; **no merge has occurred since the six
promotion PRs were opened** (all six heads equal the `pre-main` tips above). Branch estate is 24 remote heads, and
exactly **one** head is unique work not already in a candidate: ZARC `048a8d534952` (PR #1908, closed unmerged,
3 commits ahead of `pre-main`; `git cherry` marks two of the three patch-equivalent to the merged #1911, one `+`).
Its content therefore landed except for one follow-up commit; it is reported, not pruned, because the head belongs
to another lane.

## 2. The strategy assessment's premises, corrected with today's numbers

| strategy assertion (at its reading) | measured now | effect |
|---|---|---|
| "Currently, there are 86 open issues across ZARC Labs." | **83** (24 + 27 + 31 + 1 + 0 + 0), after three evidence-backed closures | stale count, not a defect |
| "ZARC — Main-branch verification: Running" | `Consolidated main verification` **completed/success** at `9144e01c9628` (97 jobs: 96 success, 1 designed skip) | the last unsettled CI row is settled |
| Checklist item "Every release-critical CI campaign passes on the exact release revision" — unchecked | **5 of 6** candidate heads have a green run at the exact head | partially met; see §4 item 3 for the residue |
| "Documentation, websites and downloadable artifacts agree" — unchecked | OAIF Pages is **HTTP 404** (unpublished, OAIF#514 closed); `.github` org profile exists on `main` | the false-authority surface is gone; artifact/declaration split remains (§4 item 1) |
| "44 simulation evidence claims … README records no in-tree artifact bindings" | confirmed at `pre-main`: `simulation/evidence-claims.json` → 44 claims, `retention_summary.in_tree_artifact_bindings = 0`, `external_ci_run_bindings = 3`, and ZARC's `README.md:46,72` states the same numbers | accurate and self-disclosed; still open (§4 item 6) |
| "Target maturity: Level 4 — supported engineering release" | unchanged as a **target**; M4 still requires performed installation per component and a release object at the declared version | see [maturity-assessment.md](maturity-assessment.md) |

## 3. Gaps that CLOSED and were not reflected in my own gate table

These were closed by concurrent lanes into `pre-main` while my gate rows were being written. Each row names the
artifact, so the closure is checkable and not a status claim.

1. **Requirements classification is complete, not 15-of-1,183.** `zarc-master-srs@58d7211f4fac`
   `registers/genesis-classification.csv` covers **all 1,183 rows**: `subsequent-product-release` 644,
   `not-applicable-to-initial-supported-release` 137, `hardware-dependent` 123,
   `external-qualification-dependent` 122, `genesis-mandatory` 107, `experimental-research` 44,
   `genesis-optional` 6 (sum = 1,183, verified by parsing the column, not by adding the record's own totals).
   Twelve `registers/genesis-*.csv` files now exist — applicability, allocation, traceability,
   verification-applicability, future-development, open-decisions, metrics, selections, sources, rules, adopted —
   which is the §7 deliverable set. Draft status is retained (`approved: false`), as §7 requires.
   **Gate 2's "completion of the requirement classification" is retired; the traceability limb below is what stays open.**
2. **Clean-install evidence now exists for one component on one named host.**
   `ZARC@9ca241746342 docs/verification/clean-install-2026-12-31.json` (`zarc.clean-install-record/1`, scope line
   "INTERNAL ENGINEERING MEASUREMENT ON ONE HOST — NOT INDEPENDENT QUALIFICATION"): PEP 517 build,
   `zarc_engineering-6.0.0-py3-none-any.whl` 2,576,287 B / `sha256 46ecb82f…` / 767 entries, `pip install --no-index`
   success, import + entry-point resolution checks, and an uninstall section concluding no residue outside the
   environment. Host `ANNA`, Windows 10.0.26300, Python **3.14.10** — deliberately above the interpreter band CI
   proves, and the record says that limits the claim rather than hiding it.
   **Gate 8 moves from "nothing is measured" to "measured for ZARC on Windows; unmeasured for Studio, the verifier
   and every non-Windows target."**
3. **Performance and real product captures exist for Studio.**
   `ZARC-Studio@c5dd1ac3c3f7 docs/product-capture-and-performance-2026-12-30.md` records the reference machine from
   the OS (hostname `ANNA`, 13th Gen i7-1355U, 12 logical processors, 16,876,888,064 B RAM, Node 26.13.0, Intel Iris
   Xe) and the renderer string `ANGLE (Intel, Iris Xe … Direct3D11 …)` classified **hardware-backed observed**, with
   its own limit stated and a test that refuses a software string classified as hardware-backed. Eleven PNGs at
   1600×1000 in `evidence/product-screenshots/`, each SHA-256-distinct, indexed by `capture-manifest.json` with the
   click path that reached each workspace. **This also falsifies the premise I wrote into gate 10** ("the review host
   has no … browser engine, so no performance number could honestly be produced here") — that host does have Chrome
   159 and Edge 159, the Studio lane measured them, and §18's "actual working product screenshots" item is therefore
   delivered rather than pending.
4. **Candidate-revision CI exists.** Five of six Genesis candidate heads have a completed/success run at the exact
   head (§1 table) — the strategy's "passes on the exact release revision" item is no longer unmet-by-default.
5. **`pre-main` is not CI-free in three repositories.** My gate-6 claim that "**zero** workflow runs have ever
   existed on `pre-main` for srs, verifier or .github" is **false for two of three**: srs has 2 runs and the verifier
   3, both `pull_request`-triggered at the candidate heads and both green. The accurate measured statement is:
   **no `push`-triggered run on `pre-main` exists for srs (0), the verifier (0) or `.github` (0)**, and `.github` has
   no run of any kind on `pre-main`. Compare OAIF 599 (357 push), ZARC 1,096 (137), Studio 684 (360).

## 4. Gaps that remain open, with the specific missing thing

Ranked by leverage, same convention as the gate table (FAIL = a published claim measured false; INCOMPLETE =
unmeasured).

1. **Declared version vs published artifact** — *FAIL, unchanged.* ZARC and Studio each publish **one** release,
   `v1.0.0` (8 assets each), while both trees declare 6.0.0. Both additionally carry a `v6.0.0` annotated tag with no
   release, notes or artifact (ZARC tag object `d165d12efc13`, Studio `27d87466614a`). OAIF has 4 lightweight tags and
   3 releases, `v4.0.0` with **0 assets** and `v5.0.0` with **no release**; the verifier has **0 tags and 0 releases**.
   *Missing:* an owner release decision. Closing this is the single highest-leverage act available (§14 item 1).
2. **Cross-repository release identity is two ages apart, and I over-scored it** — *corrected FAIL → INCOMPLETE.*
   Measured at candidate tips: `edition6/release.json` is OAIF `3f3b6f9c69d8` against ZARC `3869a4c4eac2` and Studio
   `3869a4c4eac2`. But ZARC's copy is **byte-identical to OAIF's file at ZARC's own declared pin**
   (`git -C OAIF rev-parse 154a7585881b:edition6/release.json` → `3869a4c4eac2…`), and its
   `docs/upstream/oaif-6.0.0/VENDOR-MANIFEST.json` header states `release: 6.0.0`, `source_commit: 154a7585881b`,
   `source_tree: 6b3383249af0` with 162 per-file records that match the carried bytes. ZARC's governance register even
   disclaims the stronger reading: "It is NOT a claim that ZARC publishes, targets or conforms to that edition; the
   only edition this tree binds as FORMAT is oaif/6.0.0." **So no published claim is measured false, and FAIL was the
   wrong verdict for row 3.** What remains is real but different: the carried identity document names release
   **6.0.0 / proposedTag v6.0.0 / verifier `e3abfa192593`** where OAIF's current canonical file names **6.0.1 /
   v6.0.1 / verifier `e46f7f6dbc40`** and adds an `identity.axes` block (≈219 further lines) that makes the nine
   identity axes independent and executable. *Missing:* a re-vendor + re-pin of ZARC/Studio onto the OAIF release
   that actually ships, plus the §12 compatibility matrix that states which pairing is supported. The roll-up in
   [gate-assessment.md](gate-assessment.md) moves 3 FAIL → 2 FAIL **as a severity correction from measurement, not a
   threshold change**; §3.10 was not exercised — no gate was turned from red to green by editing criteria.
3. **ZARC's candidate has subset evidence only, and no integrated campaign exists at one revision set** —
   *INCOMPLETE.* ZARC's `pre-main` head shows the *pre-merge subset* verdict, not the 97-job consolidated suite; the
   consolidated run at `9144e01c9628` is a `main`-tip fact, not a candidate fact. `.github` — which now holds the
   Genesis entry points — has **no** gate beyond a third-party review app. *Missing:* one consolidated run at the
   promoted tips, and (for `.github`) any machine check at all.
4. **Requirements traceability runs one way** — *INCOMPLETE, freshly re-measured.* `git grep -l 'ZRS-'
   origin/pre-main` → **0 files in ZARC** (control: 1,103 files cite `ZARC-`) and **0 files in ZARC-Studio**
   (control: 264). The forward direction is now substantial: the srs allocation matrix carries revision-bound
   implementation references for **67 of 113** Genesis-scoped rows (46 `NONE RECORDED`) across five distinct
   revisions, **all five verified as ancestors of their repository's current `pre-main`**, plus 109 distinct
   `Verification_Record` values. *Missing:* citations in the implementation trees, and a currency policy for
   revision-pinned references — those five SHAs are already 3–40 commits behind the tips they point into.
5. **Publication authorization and rights remain genuinely open** — *EXTERNAL DECISION REQUIRED.* `authority.json`
   in ZARC reads `release_authorization: NOT_GRANTED`, `consumer_cutover: NOT_AUTHORIZED`,
   `independent_review: NOT_RUN`, `rights_clearance: NOT_RECORDED`, `upstream_status:
   CONTRACT_REVIEW_CANDIDATE`; OAIF's `edition6/release.json` still reads `publication: blocked` with three
   decisions `pending`, and the verifier refuses any other value. 83 issues stay open, including every rights,
   independent-review and hardware item.
6. **44 simulation claims still have zero in-tree artifact bindings** (3 external CI run bindings), as ZARC's own
   README states at both line 46 and line 72 — accurate self-disclosure, unremediated substance. *Missing:* retained
   artifacts bound by tracked path + matching SHA-256, which is exactly what ZARC's own retention gate accepts.
7. **Installed-product parity has measured defects and no repair owner.** The clean-install record's console section
   probes 139 installed commands and reports exit codes 0:2 / 1:51 / 2:86, **40 raw tracebacks**, `zarc --help`
   printing `python -m engineering …` instead of `zarc …`, `zarc --version` reporting `source commit: NOT RECORDED`,
   and `zarc doctor` failing with `UNKNOWN python` while instructing the user to read `pyproject.toml` — a file no
   wheel contains. *Missing:* an implementation pass on the installed surface; §10's "do not advertise
   repository-only commands as installed-product capabilities" is now **testable** rather than rhetorical, and it
   fails today on named commands.
8. **The verifier has no version identity** — 0 tags, 0 releases, no version string. "Compatible verifier identity"
   is therefore a raw SHA in every consumer, including the carried copy in item 2.
9. **`pre-main` push-triggered CI is absent in srs, the verifier and `.github`** (§3 item 5 for the exact split), so
   the branch Genesis is assembled on is guarded by PR runs only in two of them and by nothing in `.github`.
10. **Performance coverage is Studio-only and single-host**; no measurement exists for ZARC's runtime, and no GPU
    qualification is claimed anywhere (correctly — one unmasked ANGLE string is not qualification).

## 5. Release-readiness checklist, re-marked against measurement

| # | checklist item | state | the measured reason |
|---|---|---|---|
| 1 | Consistent release identities / compatible component versions | **not met** | §4 items 1–2: 6.0.0-declared trees publish 1.0.0; carried identity names a superseded release |
| 2 | Every release-critical CI campaign passes on the exact release revision | **partially met** | 5/6 candidate heads green; ZARC candidate at subset only; `.github` ungated |
| 3 | A new user can install the supported software successfully | **partially met** | ZARC wheel installs and uninstalls cleanly on one Windows host; Studio, verifier, other OSes unmeasured |
| 4 | The complete Genesis demonstration executes end to end | **partially met** | legs 2–5 executed (`HOST_REFERENCE_PASS`); srs→implementation leg measured disconnected |
| 5 | OAIF contracts validated against the pinned verifier | **met at the pins, stale by choice** | run `52869338073` success at `97aeb11c7831`; pins 38/28 commits behind |
| 6 | Release-scope requirements mapped to verification evidence | **partially met** | 67/113 rows carry `repo@sha:path` + 109 verification records; reverse citations absent |
| 7 | Documentation, websites and downloadable artifacts agree | **partially met** | false Pages surface unpublished; artifacts still contradict declared versions |
| 8 | Known limitations explicitly published | **met** | limitation blocks in the manifest, gate table, campaign artifact and this record |
| 9 | License, review and owner authorization records complete | **not met** | every authorization limb open; `rights_clearance: NOT_RECORDED` |
| 10 | Sponsor-facing demonstration and hardware roadmap available | **met as drafts, pending merge** | package + roadmap + 11 real captures exist on `pre-main`, unmerged and unreviewed |

## 6. Close sequence, dependency-ordered, with the actor each step needs

1. **Owner: approve/merge the six promotion PRs** (srs → OAIF → verifier → ZARC → Studio → `.github`). Nothing else
   in this list is available to an agent, because the candidate tips are the merge inputs. For OAIF, ZARC and Studio
   this is an admin merge past an unsatisfiable required context (OAIF#519) and the bypass must be disclosed, per
   §23's "do not use approval substitution to conceal an unresolved blocker".
2. **Owner: the release decision** — publish at the declared version, or declare 1.0.0 as the supported line
   (§4 item 1). Either closes two gates; silence closes none.
3. **Coordinator: re-derive the affected registers once at the merged tips** — the ecosystem manifest's
   `checkable_assertions` (measured **PASS — 28 pass, 0 fail, 0 skip of 28** at today's state, so currency holds
   until the merges move the tips), gate rows 2/3/6/8/10/13, and the drift figures.
4. **Agent, after merges: re-vendor + re-pin** ZARC/Studio onto the shipped OAIF release, then re-run
   `compare-reference.mjs` expecting `MATCH` on four of five inputs rather than `DIFFERENT` (§4 item 2).
5. **Agent, after merges: the installed-surface pass** on the seven named defects in §4 item 7, since the clean-install
   record now supplies the reproducer.
6. **Agent: bind in-tree artifacts** to the highest-value simulation claims and let ZARC's own retention gate accept
   them (§4 item 6) — starting with the three that already have external CI run bindings.
7. **Agent: add `ZRS-` citations** beside the implementation evidence that satisfies them, 46 unassigned rows first,
   then let the reverse edge be measured instead of asserted (§4 item 4).
8. **Agent: give the verifier a version, a tag and a release**, then point its lock at the released subject instead of
   an OAIF revision 260 commits back.

## 7. What this re-evaluation does not establish

It is internal engineering review by an AI agent, not independent or third-party qualification, and it records no
approval, sign-off or publication authorization. Green runs prove that recorded workflows executed at revisions;
none of the closures in §3 turns a gate to PASS — the corrected roll-up is **2 FAIL, 12 INCOMPLETE, 1 EXTERNAL
DECISION REQUIRED, 0 PASS**. Two of my own published characterizations were wrong and are corrected above rather
than deleted: gate 3's severity, and gate 10's excuse for not measuring. Every number here is reproducible with the
commands in §8; if a re-run disagrees, the re-run wins and this file is the stale artifact.

## 8. Re-measurement commands

```bash
for r in OAIF ZARC ZARC-Studio OAIF-verification zarc-master-srs .github; do
  gh api "repos/zarc-labs/$r/git/ref/heads/main"     --jq '"\(.ref|split("/")|last) \(.object.sha[0:12])"'" $r"
  gh api "repos/zarc-labs/$r/actions/runs?branch=pre-main&event=push&per_page=1" --jq '.total_count'
  gh api "repos/zarc-labs/$r/issues?state=open&per_page=100" --jq '[.[]|select(.pull_request==null)]|length'
done
git -C OAIF rev-parse 154a7585881b06a0e45547a9b7536eec277e62d3:edition6/release.json   # == ZARC's carried blob
git -C OAIF rev-parse origin/pre-main:edition6/release.json                            # the current canonical blob
git -C ZARC grep -l 'ZRS-' origin/pre-main | wc -l ; git -C ZARC grep -l 'ZARC-' origin/pre-main | wc -l
node genesis/compare-reference.mjs <OAIF> <ZARC> <Studio>                              # static carried-file compare
node genesis/compare-reference.mjs --check-manifest genesis/ecosystem-release-manifest.json <dir-with-checkouts>
```

Note on `--check-manifest`: its third argument is the **directory holding the six checkouts**, not one repository.
Pointed at a single repo it resolves nothing and reports `1 pass, 27 fail` — a failed read, not a finding; the
in-block control is that the same manifest returns `28 pass, 0 fail, 0 skip of 28` from the estate root.

---

Provenance: DELEGATED_AGENT_GENESIS_COORDINATOR_2026-12-31. Internal engineering review; no reviewer, approver or
review date is recorded because none exists. Supersedes nothing silently — [gate-assessment.md](gate-assessment.md)
keeps its original rows and carries dated updates, and
[kickoff-corrections-2026-12-31.md](kickoff-corrections-2026-12-31.md) stays as written.
