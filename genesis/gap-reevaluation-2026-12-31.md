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

> **Amended 2026-12-31T01:05Z, kept as a dated sibling rather than a rewrite of the row above.** The `.github`
> candidate advanced twice after this table was measured: `7d9d6c6` (this record's own commit), then `f9cc293`
> (01:00:40Z) and `f9df1c4` (01:03:23Z), both from outside this lane. `.github` is therefore no longer a
> zero-run repository at its candidate head — see §3 item 6 for the run ids, the re-verification of the hardened
> checker, and the limits of what the new job actually gates.
>
> **Amended again 2026-12-31T01:12Z — two of the six candidates merged, so two rows above are historical.** The owner
> merged srs PR **#6** at 01:07:04Z (`main` → `7adb9838d155`, tree `0766c9f7bc1c` = the candidate tree) and verifier PR
> **#18** at 01:07:54Z (`main` → `598dfcc7e982`, tree `ca27bdb63b04` = the candidate tree); both carry `0` reviews,
> both are tree-identical so the green verdicts carry without re-derivation, and the post-merge push runs
> (`52875988202`, `52876099772`) were still in progress when measured and are not cited as evidence. OAIF's candidate
> also advanced to `fea70f26b26c` (01:07:35Z, 12 commits / 19 files / +2,478 / −42, 185 tracked paths) with
> `Edition 6 contract checks` `52876075914`, `PR #528 dynamic` `52876069043` and `Push on pre-main dynamic`
> `52876067209` all completed/success at that head. Gate verdicts are unchanged: the merges moved publication state,
> not evidence, and PASS is still zero. The ecosystem manifest was refreshed to these tips at 01:12Z — every stale
> `pre_main`/`candidate` value replaced with its live value and the superseded one kept beside it, `.github` `tested`
> moved from `YES_AT_MAIN_TIP` to `YES_AT_CANDIDATE_HEAD` with the old row retained, the nine new run ids added to
> `verification_evidence_references.runs`, and **two carry-proof assertions added (28 → 30)**, so the register now
> machine-checks that each merged `main` contains the candidate whose suite went green.
>
> **Amended a third time 2026-12-31T01:31Z — a third merge, one red that closed itself, and one piece of evidence that
> changes what the estate can claim about its verifier.** Verifier PR **#19** merged at 01:15:25Z, so `main` is
> `67e2ba6e903bb028879295cd1bc87dbda3f7497f` with tree `7b6c23d788b6…` **identical to `pre-main`'s**, `main..pre-main`
> = 0, and its own green push run `52877120139`; the two commits in `pre-main..main` are the merges, not lost work.
> Both 01:12Z post-merge runs then settled **completed/success** (`52875988202`, `52876099772`), so all three promoted
> tips now carry a green run at their own revision instead of relying on the tree-identity argument alone.
>
> The substantive one: PR #19 put a verification run **bound to the published OAIF subject** inside the verifier's
> `main` tree —
> `verification-runs/oaif-6.0.1-release/1114e5a2ac7ad6d445b9a4d613cb460302673de8/`, 16 legs declared, 13 executed, 13
> matched, 1 measured-only, 2 `NOT_RUN`, 0 mismatch. For the first time a hosted-object claim in this estate has a
> verifier artifact naming the exact released revision. It does **not** close the published-archive gap: the run
> executed against a spec working tree (its own `reproduce` line says `--spec C:/workspace/tmp/gen-spec-601`), not the
> shipped `OAIF-6.0.1.zip`, and the same report records `result_cases_json_loaded: false` and
> `unexercised_published_corpus_vectors: 35`. Its `decision-check.json` is a negative-path record —
> `verdict: REFUSED`, `expectation_met: true`, refusal `FileNotFoundError` on a missing `decisions.json` — which is
> proof the approval gate refuses, i.e. evidence *for* the EXTERNAL DECISION REQUIRED row, not against it.
>
> srs PR **#7** went red twice and green once while I was drafting: `52876558329` at `d9ae5a265ab6` and
> `52876873331` at `fe2ba76b0073` both failed the post-suite dirty-tree gate (` M SRS.md`) with a clean Node suite
> (78 tests, 77 pass, 0 fail, 1 skipped); the lane's own commit `3c9cc72867ba` at 01:19:00Z regenerated the derived
> annex — **one line of `SRS.md`, 12 → 13 Genesis register names** — and `52877610779` is completed/success. That
> repair landed 25 seconds before my diagnostic comment `8240405751`, so it is coincidence and I record it as
> coincidence. The lesson for the checklist is the general one: in this estate a gate that refuses a stale derived
> artifact is the gate working, and fixing the artifact is the only honest response.
>
> Manifest refreshed again at 01:31Z on the same rule (live value plus superseded sibling, never an overwrite):
> verifier `main`, srs `pre_main`, ZARC `tested` (its `main`-tip consolidated row moved from `IN_PROGRESS_AT_MAIN_TIP`
> to `YES_AT_MAIN_TIP`, with the old row retained as `tested_2026_12_31T0005Z`), seven new run-register rows including
> both srs reds, and **three new assertions (30 → 33)**. `--check-manifest` returns **33 pass, 0 fail, 0 skip of 33**,
> exit 0. `--self-test` prints **8** comparator assertions, not the 7 the kickoff record documents: the two external
> hardening commits at 01:00:40Z and 01:03:23Z added the derived-versus-declared Studio blob case and changed the
> manifest-checker line to stop reporting a fake-assertion count. That is a real contract change to a tool this
> campaign's own evidence depends on, and it is why the method document now states the current output instead of the
> promised one. Two lane PRs also appeared outside this lane (ZARC #1914, Studio #1100); both were censused and left
> untouched.
>
> **Amended a fourth time 2026-12-31T01:48Z — the records themselves are now a CI-covered revision, and the merge cost
> of each pending PR turned out to differ per repository.** This report's own commit `b133f0529861` became the `.github`
> `pre-main` tip at 01:36:36Z and settled green on both triggers (push `52879910102` 01:36:46Z→01:36:55Z,
> pull_request `52879912347` 01:36:47Z→01:36:57Z), **one job each**, making the repository's `pre-main` history exactly
> 6 runs — 3 push, 3 pull_request, all completed/success — against **zero of any kind before 01:00Z**. Two things
> about that job are worth stating precisely because they bound what the green means: it runs the comparator
> `--self-test`, parses every `genesis/**/*.json` and asserts manifest *structure* (six components, six distinct
> repositories, non-empty `kind` strings), and it **never invokes `--check-manifest`** — so the 36-assertion evaluation
> against live git objects is still a local act whose command is published beside its output. The inventory step pins no
> assertion count, which is why the register grew 28 → 30 → 33 → 36 without touching CI.
>
> The measurement that changes an owner-facing recommendation: **the four blocking limbs are not the same in every
> repository.** `zarc-master-srs` and `OAIF-verification` `main` return `protected = false` with no rulesets, so the
> three merges completed in this window required neither a review nor an override — recorded here as an *absence of
> control*, not as a control exercised, and it means two of six trunks accept a direct push today. `.github` `main`
> requires 1 approving review and **zero** required contexts, so #31 needs a human signature only. OAIF, ZARC and
> Studio `main` each require `Required consolidated verification verdict` with `strict = true`, 1 approving review
> **and** code-owner review, so those three still need a disclosed admin bypass. And before recommending the merges I
> predicted them: `git merge-tree --write-tree origin/main origin/pre-main` returned rc=0 with a tree **identical to
> each candidate's own tree** for all five pending PRs (`4b8eedac123b`, `ce754df4fffb`, `d60edf988473`, `1fa3b06aec12`,
> `4324de7b17e8`), so none of them would create an unverified third tree if merged now — a prediction against refs that
> move, and the API simultaneously reads all five `mergeable = UNKNOWN` because GitHub recomputes after a base move.
> An `UNKNOWN` is a transient read, never a conflict finding. Gate verdicts are unchanged by all of this: **FAIL 2 ·
> INCOMPLETE 12 · EXTERNAL DECISION REQUIRED 1 · PASS 0.**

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
6. **Corrected 2026-12-31T01:05Z — `.github` now has `pre-main` CI, and the sixth candidate head has green evidence.**
   Two commits arrived on this repository's `pre-main` from outside the lane that wrote rows 4, 5 and the table above.
   `f9cc293` (01:00:40Z) added `.github/workflows/genesis-coordination.yml` and made the manifest checker fail closed
   on an empty or malformed assertion inventory; `f9df1c4` (01:03:23Z) rejects a `file_absent` assertion whose revision
   does not resolve — a vacuity that previously reported PASS — and derives the Studio declared blob from the
   reconstructed content instead of trusting the declaration. Re-measured at `f9df1c4`: push run `52875481887` and
   pull-request run `52875487348` both completed/success; `--self-test` reports 8 comparator assertions plus the
   manifest self-tests including empty and malformed inputs; `--check-manifest` still reports **28 pass, 0 fail,
   0 skip of 28** (the register carried two further assertions by 01:12Z, the merge carry proofs named in the second
   amendment below). So "**five of six** candidate heads have green evidence" is now **six of six**, of which two are
   partial (ZARC's is the pre-merge subset, `.github`'s gates the coordination records only). Still true:
   **0 push-triggered runs on `pre-main` for srs and the verifier** (2 and 3 pull-request runs respectively), and
   `Kilo Code Review` sits at `completed/action_required` at every one of the six candidate heads.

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
   **Partly superseded 2026-12-31T01:05Z and again at 01:48Z:** `.github` gained `genesis-coordination.yml` at
   `f9cc293` and now has green push + pull-request runs at all three of its subsequent heads — `f9cc293`, `f9df1c4`
   and the records commit `b133f0529861` (`52879910102` / `52879912347`), 6 runs on `pre-main` in total (§3 item 6).
   srs and the verifier remain push-uncovered on `pre-main` (5 and 4 runs, every one `pull_request`), though each
   *does* have a green push run at its promoted `main` tip, which is where their evidence now lives.
10. **Performance coverage is Studio-only and single-host**; no measurement exists for ZARC's runtime, and no GPU
    qualification is claimed anywhere (correctly — one unmasked ANGLE string is not qualification).
11. **Two of six trunks are unprotected, measured 01:47Z.** `zarc-master-srs` and `OAIF-verification` `main` return
    `protected = false` with an empty ruleset list, so anyone with write access can push a commit straight to the
    branch the release is assembled from — no review, no required context, no code-owner gate. That is the *mechanism*
    by which the three merges in this window landed with zero reviews, and it means those merges demonstrate nothing
    about approval discipline; the review limb is genuinely exercised only on OAIF, ZARC and Studio, which require 1
    review + code-owner review + an unsatisfiable status context, and on `.github`, which requires the review alone.
    Narrowing this asymmetry is an owner/platform act, not a code change, and it is deliberately **not** listed as a
    task an agent may perform: adding protection to a branch could invalidate the very evidence rows above.

## 5. Release-readiness checklist, re-marked against measurement

| # | checklist item | state | the measured reason |
|---|---|---|---|
| 1 | Consistent release identities / compatible component versions | **not met** | §4 items 1–2: 6.0.0-declared trees publish 1.0.0; carried identity names a superseded release |
| 2 | Every release-critical CI campaign passes on the exact release revision | **partially met** | **6/6** candidate heads green as of 01:36Z (`.github` joined at 01:00:47Z and is green at its records head), but ZARC's candidate is the pre-merge *subset* only, Studio's is the drift gate plus roll-up, and `.github`'s job checks these coordination records rather than any component — so "green at the exact revision" is true while "release-critical campaign" is not yet satisfied anywhere in the required sense |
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
   `checkable_assertions` (**PASS — 36 pass, 0 fail, 0 skip of 36** at the 01:44Z refresh; 33 at 01:31Z, 30 after the
   01:12Z refresh, and 28 before the two merges added their carry proofs), gate rows 2/3/6/8/10/13, and the drift
   figures. For srs and
   the verifier this step is now due because their tips moved under the register.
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
in-block control is that the same manifest returns the full-pass row for its whole assertion inventory from the estate
root (`28 pass, 0 fail, 0 skip of 28` at this writing, `30 of 30` after the 01:12Z carry proofs, `33 of 33` after the
01:31Z refresh and `36 of 36` after the 01:44Z `.github` gate checks — the count is the register's size, so quote it
with its revision).

---

Provenance: DELEGATED_AGENT_GENESIS_COORDINATOR_2026-12-31. Internal engineering review; no reviewer, approver or
review date is recorded because none exists. Supersedes nothing silently — [gate-assessment.md](gate-assessment.md)
keeps its original rows and carries dated updates, and
[kickoff-corrections-2026-12-31.md](kickoff-corrections-2026-12-31.md) stays as written.
