# Genesis — consolidated final integration report (directive §24)

Measured **2026-12-31T00:44–01:25Z** by the integration coordinator; re-checked against the live tips at 01:19Z and
01:25Z after the estate moved under the draft — `.github` `pre-main` twice, three merges into two `main` tips, and the
one new red repaired by its own lane (see §2.1, §2.3, §2.6). Times are UTC; the host is `+0100`,
so every stamp below was taken from `date -u`, a filesystem mtime, or a GitHub API `created_at`, never from
local-clock arithmetic. Companion records: [gate-assessment.md](gate-assessment.md),
[gap-reevaluation-2026-12-31.md](gap-reevaluation-2026-12-31.md),
[cross-repo-demonstration-2026-12-31.md](cross-repo-demonstration-2026-12-31.md),
[issue-dispositions-2026-12-31.md](issue-dispositions-2026-12-31.md),
[ecosystem-release-manifest.json](ecosystem-release-manifest.json),
[maturity-assessment.md](maturity-assessment.md), [hardware-roadmap.md](hardware-roadmap.md),
[sponsorship-package.md](sponsorship-package.md).

## 1. Executive summary

**Overall readiness: an engineering candidate that is assembled, measured and self-critical, partially promoted, and
not authorized.** Fifteen gates: **2 FAIL, 12 INCOMPLETE, 1 EXTERNAL DECISION REQUIRED, 0 PASS.** As of 01:25Z the
owner had merged three promotion PRs — srs #6, verifier #18 and verifier #19 — each a tree-identical carry of a
green-verified head, with all three merged tips green on their own post-merge push runs. The single new red that
appeared during drafting (srs #7) was repaired by its own lane before this report was committed, by regenerating the
stale artifact rather than relaxing the assertion (§2.1); it is recorded as a red-then-green, not omitted. As of
01:45Z this report's own commit `b133f0529861` is the `.github` `pre-main` tip and is green on both triggers
(`52879910102`, `52879912347`), and PR #31 is blocked on exactly one thing: a human approval. No gate verdict moved
because of it — the coordination job validates these records, not a product.

| measured aggregate | value |
|---|---|
| repositories changed | 6 of 6, all on `pre-main` |
| candidate commits, files, churn | **70 commits · 130 paths · +19,135 / −106 lines** (re-measured **01:40:24Z**: the pending `origin/main..origin/pre-main` deltas — ZARC 9/16/+1,543/−18, Studio 11/24/+2,494/−15, OAIF 12/19/+2,478/−42, srs 3/6/+89/−4, `.github` 19/21/+3,849/−1, verifier 0/0/0 — plus the three merged PRs, srs #6 8/21/+3,782/−4 and verifier #18 7/16/+4,655/−0 and #19 1/7/+245/−22; predicate is the sum of per-repository `git diff --numstat origin/main origin/pre-main`, no cross-repository path dedup). The 01:31Z reading of the same predicate was **69 · 129 · +18,541 / −106** and the 01:10Z reading **65 · 116 · +18,207 / −80**; the difference since 01:31Z is only this report's own commit, and both earlier figures are kept here as siblings rather than rewritten. |
| promotion PRs | **3 merged** (srs #6 at 01:07:04Z, verifier #18 at 01:07:54Z, verifier #19 at 01:15:25Z) · **7 PRs open at 01:40Z** — five into `main` (srs #7, OAIF #528, ZARC #1913, ZARC-Studio #1099, `.github` #31) and two into `pre-main` from lanes outside this one (ZARC #1914, ZARC-Studio #1100) · srs #7 is a follow-up opened during drafting: red at two heads, green at its third |
| merge carry proof | every merge is **tree-identical to its certified candidate tree** (`0766c9f7bc1c…` for srs, `ca27bdb63b04…` for verifier #18) — no third tree was created; #19 merged a single follow-up commit whose parent chain contains the verified candidate |
| post-merge verification | all three promoted tips settled their **own** green push runs — srs `52875988202` at `7adb9838d155`, verifier `52876099772` at `598dfcc7e982` and `52877120139` at `67e2ba6e903b` — and ZARC's `main` tip consolidated run `52847353103` settled **completed/success** at `9144e01c9628` between the 00:05Z and 01:25Z readings |
| reviews recorded on the merged PRs | **0** (none asserted as a review; see §8) |
| candidate heads with green hosted evidence | **6 of 6** as of 01:03Z — two of those are partial: ZARC's is the pre-merge *subset*, `.github`'s covers the coordination records only |
| open issues | 83 (from 86; 3 closed with run-level evidence, none closed to shrink a count) |
| requirement rows classified | **1,183 of 1,183** (was 15 at kickoff), `approved: false` retained |
| manifest assertions machine-checked | **36 pass, 0 fail, 0 skip of 36** (`compare-reference.mjs --check-manifest`, exit 0, re-run 01:44Z against the local estate at `C:/workspace`), including the two carry proofs for the merges, three added at 01:25Z for verifier PR #19's ancestry, the released-subject verification run and the promoted srs candidate still being an ancestor of live `pre-main`, and three added at 01:44Z on the `.github` side: the hardening commits being ancestors of the records head, the `absence cannot be verified` guard being present in the checker at that head, and the coordination workflow actually invoking the comparator. The register therefore now machine-checks its own gate, which is the weakest of the three kinds of assertion in it — it proves the tool that runs in CI is the tool whose output is quoted here. The comparator's own `--self-test` prints **8** assertions, not the 7 the kickoff record documents, because `f9cc293`/`f9df1c4` hardened it outside this lane (see §2.6) |
| cross-repository demonstration | executed, `HOST_REFERENCE_PASS`, one leg measured disconnected |

Achieved in this campaign: a derived Genesis requirements baseline over the whole register; OAIF's nine identity axes
made explicit and executable; a deterministic verifier runner with an approval-collection gate; ZARC's integrated
reference scenario runnable in one command plus an honest installed-surface record; Studio's surface inventory, real
product captures and a named-host performance record; and the coordinating manifest, gate table, maturity ladder,
hardware roadmap and evaluator package. Major remaining limitations: the release-identity split, absent authorization
limbs, one-way traceability, and no integrated six-repository campaign at a single candidate set.

## 2. Per-repository report

### 2.1 zarc-master-srs — master requirements
- **Starting `main`** `ef6cad19c9208d24748ed598e08681115f039dc4` · **candidate `pre-main`**
  `58d7211f4fac69c8f00433996f58965bda67f315` (PR **#6, merged 01:07:04Z**) ·
  8 commits, 21 files, +3,782 / −4.
- **Implemented:** a *derived* Genesis baseline over all 1,183 rows — seven-class classification, a release-class
  ladder derived from the register rather than typed, checker rules and invariants, rendered Part VI, an allocation
  matrix, an applicability matrix, traceability, verification applicability, future-development and open-decision
  registers (twelve `registers/genesis-*.csv`), plus a pin gate that reads its own revisions.
- **Requirements addressed:** classification `subsequent-product-release` 644 ·
  `not-applicable-to-initial-supported-release` 137 · `hardware-dependent` 123 ·
  `external-qualification-dependent` 122 · `genesis-mandatory` 107 · `experimental-research` 44 ·
  `genesis-optional` 6. No requirement was marked approved; the register keeps `approved: false`.
- **Verification:** `Consolidated verification` **completed/success at the candidate head** (run `52867754940`,
  `pull_request`) and at the previous `main` (run `52638771114`); this candidate head is the only one of the six that
  reports the required context `Required consolidated verification verdict`.
- **PROMOTED 01:07:04Z** — PR **#6 merged by the repository owner**: `main` is now
  `7adb9838d155d37488a12ea2875e1fbe1d778417`, parents `ef6cad19c920` + `58d7211f4fac69…`, and
  `merge^{tree}` = `0766c9f7bc1c6b057500640a42a16cb5f4b05949` = the candidate's tree (empty diff, `main..pre-main` = 1
  merge commit, `pre-main..main` = 0), so the green verdict is **carried, not re-derived**. 0 review comments, 0
  reviews. `Consolidated verification` push run `52875988202` at the new tip is **completed/success** (settled 01:16Z,
  re-read 01:19Z), so the merged tip carries its own green run as well as the tree-identical candidate verdict. The
  derived baseline is on `main` and still **not published** — no tag or release exists at `7adb9838d155`, and
  `v5.0.0` is 23 commits behind it.
- **After that merge, `pre-main` moved again** (`d9ae5a2` 01:10:57Z adds `registers/genesis-reference-proposals.csv`,
  17 rows, with a 55-line test; `fe2ba76` 01:13:30Z reconciles SPDX documentation) and **PR #7 for that head is red**:
  run `52876873331` fails all four legs including `Required consolidated verification verdict`. The measured cause is
  a regeneration miss, from job `163695742012`: the Node suite is clean (`# tests 78 · # pass 77 · # fail 0 ·
  # skipped 1`) and the failing step is the post-suite dirty-tree gate, which prints ` M SRS.md` — the rendered
  document is not the byte output of its inputs now that the new register feeds it. One `npm run build && npm run
  render` commit should green all four legs. Posted to that PR as comment `8240405751` (01:19:25Z); this lane pushed
  nothing to that branch.
- **RESOLVED BY ITS OWN LANE 01:19:00Z, verified 01:25Z.** A third commit `3c9cc72867baf9e5658278d401f62097a703cb04`
  — *"Genesis: regenerate SRS annex inventory for reference proposals"* — landed **25 seconds before** my comment
  (author date `2026-12-31T02:19:00+01:00`, i.e. 01:19:00Z), so the timing is coincidence and I do not claim credit for
  it. Run `52877610779` is **completed/success** at that head and `Required consolidated verification verdict` reports
  completed/success; `Kilo Code Review` is `action_required`, which is not an approval and is not recorded as one. The
  repair went the correct way under §3 — it regenerated the derived document instead of relaxing the gate.
  Read at the object level, the fix is **one line of `SRS.md`** (`1 insertion, 1
  deletion`): the derived annex table's row G goes from "12 Genesis artifacts" to "13" and names
  `genesis-reference-proposals.csv`, which the earlier commit had added without re-rendering. The register itself is
  unchanged at 17 lines. Both red runs stay in the manifest's run register as `completed/failure`: a red that was
  fixed is not a red that never happened.
- **Distribution:** release `v5.0.0` (id 499240917, published 2026-12-27T06:14:15Z, 3 assets: `SRS.md`,
  `SHA256SUMS.txt`, `zarc-master-srs-5.0.0-machine-form.zip`); tag `v5.0.0` annotated (`f83f7374ad65`), now **23
  commits behind `main`** (14 before the 01:07Z merge). The Genesis baseline is on `main` and still **unpublished**.
- **Outstanding:** publication of the derived baseline; **0 push-triggered runs on `pre-main`** (5 pre-main runs at
  01:31Z, all `pull_request`-triggered, of which two are red heads of PR #7); consumers that cite `ZRS-` identifiers
  back into the register.
- **Maturity: M3** — the closest of the six to M4, and blocked on the same thing as the others: a release object at
  the identity that the tree actually declares.

### 2.2 OAIF — interface specification
- **Starting `main`** `1a04f4a1c65047a312e090398404244fdf13baf9` · **candidate** `fea70f26b26c7299fc52a4ed6bd29c1549001029`
  (PR **#528**, open) · 12 commits, 19 files, +2,478 / −42. The candidate moved during this write: `1ed6caec127a` was
  the head cited by the gate table, and `fea70f2` (01:07:35Z) reconciles `candidateStatus` with the published
  identity and adds `distribution/genesis-evaluation-scope.json` (185 tracked paths, was 184).
- **Implemented:** identity axes (`release.json` gained an `identity` block separating specification edition,
  interface format, release version, proposed tag, declaration version, schema identity, binding grammar,
  canonicalization profile, candidate status, published release and publication authorization, with anti-drift rules
  and four executable conformance vectors); a coverage register; distribution records; the merged tree made buildable
  by its own release bundler; a canonical-integer-domain fix for `NODE-BOUNDARY`; a deterministic whole-tree archive
  route (`genesis/oaif-tree-archive.sh`, 184 paths, `sha256 ba58b99f7f41e527caa56ac483b1dd9ab4eac57536918888350853ad3bad353c`
  reproduced across runs).
- **Verification:** at the current candidate head `fea70f2`, `Edition 6 contract checks` (run `52876075914`),
  `PR #528 dynamic` (`52876069043`) and `Push on pre-main dynamic` (`52876067209`) are all completed/success; the prior
  head `1ed6caec127a` carried `Edition 6 contract checks` `52867421014` and `contracts` check-run success, and `main`
  (run `52846293332`) is green. An earlier head `b1773f585af7` failed (run `52865823946`) and was superseded, not
  repaired around.
- **Distribution:** latest release **`v6.0.1`** (id 501442517, 2 assets, `OAIF-6.0.1.zip`
  `sha256 a37e22fa…`); `v6.0.0` (2 assets); `v4.0.0` (**0 assets**); **`v5.0.0` has a tag but no release**; all four
  tags are **lightweight**. The published 6.0.1 bundle carries **34 of 177** tracked paths — the whole schema
  collection (13), conformance corpus (44), specification text (8) and governance records (15) are absent — and
  widening it is refused by the pinned verifier's own equality checks, which is why the tree-archive route exists.
- **Outstanding:** `publication: blocked` with `independentReview` / `rights` / `owner` all `pending`; OAIF#519
  (required context no workflow on `main` can report); OAIF#513 (reconciling published 6.0.x releases with the blocked
  decision); `v6.0.1` **33 commits behind `main`, 44 behind `pre-main`**.
- **Maturity: M3.**

### 2.3 OAIF-verification — reference verifier
- **Starting `main`** `3a569a77a05c31f4b78464d01b016cb32fe31c23` · **candidate** `97aeb11c7831…` (PR **#18, merged
  01:07:54Z**) · 7 commits, 16 files, **+4,655 / −0**.
- **Implemented:** explicit verification scope, a deterministic runner, a collected release-approval gate, retained-run
  provenance that records whether the checkout was clean, and the out-directory resolution defect fixed in the right
  place (`18aa3e5f8e85` anchored to the repository root and failed; `97aeb11c7831` resolves against the caller).
- **Verification:** `OAIF external reference verification` **completed/success at the candidate head**
  (run `52869338073`) — `Locked predecessor reference exercise`, `OAIF 6 main integration and Genesis contract`,
  `Pinned OAIF 5 checker regression suite`, `Pinned OAIF 4 representation peer`. Two earlier heads failed —
  `dee97f0883ee` (run `52865866779`) and `18aa3e5f8e85` (run `52868510842`) — and are recorded as superseded in the PR
  thread, not skipped over.
- **PROMOTED 01:07:54Z** — PR **#18 merged by the repository owner**: `main` is now
  `598dfcc7e982…`, `merge^{tree}` = `ca27bdb63b046c38f9f4ce9f411b8d0dc10ed87f` = the candidate tree (empty diff,
  `pre-main..main` = 0), 0 reviews recorded. Its post-merge push run `52876099772` settled **completed/success**.
  A second merge followed: **PR #19** (`193e990`, "Execute result and canonicalization vectors, verify exact OAIF
  6.0.1 release") merged at 01:15:25Z, so `main` is now `67e2ba6e903bb028879295cd1bc87dbda3f7497f` (tree
  `7b6c23d788b6…`), `pre-main` is fully contained in `main` (`main..pre-main` = 0, `main` is 2 ahead), and push run
  `52877120139` is completed/success at that tip. Still **0 tags and 0 releases**, and `source-lock.json` still locks
  OAIF `375c31866d39` — promotion moved the code, not the identity.
- **What PR #19 actually added, measured at the merged tip 01:31Z:** the tree now carries
  `verification-runs/oaif-6.0.1-release/1114e5a2ac7ad6d445b9a4d613cb460302673de8/` — `verification-summary.md`,
  `verification-report.json`, `vectors.json`, `decision-check.json`, `SHA256SUMS` — a run report **bound to the
  published OAIF subject** rather than a branch tip, the first such artifact in the estate. Its own counts: legs
  declared 16, executed 13, matched 13, measured-only 1, `NOT_RUN` 2, mismatch 0, overall
  `APPLICABLE_LEG_RUNS_MATCHED_WITH_UNEXECUTED_GAPS`. It names seven scope identities separately, including that
  release 6.0.1 still declares format `oaif/6.0.0`, and that the release record's own verifier pin `e46f7f6dbc40` is
  **not** the tested revision. Two things it does not do: it ran against a specification working tree (its own
  `reproduce` line is `--spec C:/workspace/tmp/gen-spec-601`), **not** the published `OAIF-6.0.1.zip`, so the shipped
  34-file archive gap is untouched and inside this very report `result_cases_json_loaded` is `false` with 35
  published corpus vectors unexercised; and its `decision-check.json` is a **negative-path** record —
  `verdict: REFUSED`, `expectation: "verdict == REFUSED"`, `expectation_met: true`, refusal class
  `FileNotFoundError` for a missing `decisions.json`, `publication_authorized_by_automation: false`. That is evidence
  that the approval gate refuses, which belongs to §7 decision 5, not evidence of approval.
- **Distribution:** **nothing.** 0 tags, 0 releases; no version string exists anywhere in the tree, so every consumer
  pins a raw SHA.
- **Outstanding:** version identity + release; `source-lock.json` locks OAIF `375c31866d39…`, measured **260 commits
  behind `main` / 271 behind `pre-main`** at 00:50Z and re-measured **260 / 272** at 01:31Z (OAIF's `pre-main` advanced
  by the candidate move at 01:07:35Z, so the second limb decayed and the first did not); no `push`-triggered
  `pre-main` CI.
- **Maturity: M2** — lowest of the six, and the reason "compatible verifier identity" is currently a hash rather than a
  name.

### 2.4 ZARC — reference implementation
- **Starting `main`** `9144e01c9628f38a42fcc83344a6c36887ae826a` · **candidate** `9ca24174634273b834cedcc80b5ae5afad784e16`
  (PR **#1913**) · 9 commits, 16 files, +1,543 / −18.
- **Implemented:** the Genesis zonal reference scenario as one runnable integrated case
  (`simulation/oaif6_genesis_main.py`), the published test/command map re-derived for it, the installed distribution's
  real supported surface stated honestly, container image pins, and a re-published tree-bound review register.
- **Verification:** `Pre-merge verification subset` **completed/success at the candidate head** (run `52865915492`) —
  **subset, not the full suite**; `Consolidated main verification` completed/success at `main` (run `52847353103`,
  97 jobs = 96 success + **1 designed skip** (`verify-distribution-packaging / Build the local lab image and smoke-run
  its entrypoint`, gated by `verify-distribution-packaging.yml:551`) + 0 failure). Executed locally: the Genesis
  campaign → `HOST_REFERENCE_PASS`.
- **Distribution:** release `v1.0.0` (8 assets, 2026-12-18) while the tree declares **6.0.0**; a `v6.0.0` annotated
  tag (`d165d12efc13` → `53480e6b13da…`, **604 commits behind `main`**) with **no release, notes or artifact**;
  `portable-sdk-release-windows-2025.zip` is 4,587 B of 7 text files; `certified-distribution.zip` (5,650,588 B) has
  no certification record.
- **Outstanding:** the declared-vs-published split; `44` simulation claims with `in_tree_artifact_bindings = 0` and
  `external_ci_run_bindings = 3`; measured installed-surface defects (139 commands, exit 0:2 / 1:51 / 2:86, 40 raw
  tracebacks, `zarc --help` printing `python -m engineering …`, `zarc doctor` citing a `pyproject.toml` no wheel
  ships); pins 38 (OAIF) / 28 (verifier) commits stale; requirements baseline `3.0.0-draft.1` unsigned by design.
- **Maturity: M3** — one M4 limb (performed installation) is now evidenced for one host, and the tied-to-published-
  artifact limb is measurably unmet because the installed wheel was built locally, not downloaded from a release.

### 2.5 ZARC-Studio — visual engineering environment
- **Starting `main`** `648f671a005265bd51a17b5a1397ea41e54b4360` · **candidate** `c5dd1ac3c3f738c152055a7e43ab39dfe7e70659`
  (PR **#1099**) · 11 commits, 24 files, +2,494 / −15.
- **Implemented:** the complete frontend surface inventory, honest demonstration provenance, real product captures and
  measured performance, architecture boundaries re-published for the added tooling surface, and the unadmitted
  bare-`playwright` edge that the architecture gate could not see (ZARC-Studio#1035).
- **Verification:** `Generated-surface drift gate` **completed/success at the candidate head** (run `52865696319`);
  `Consolidated main verification` completed/success at `main` (run `52846794524`). Drift-gate non-idempotence
  (#1031) closed with evidence at `4286b4ad3436`.
- **Distribution:** release `v1.0.0` (8 assets) against a tree declaring **6.0.0**; `v6.0.0` annotated tag
  (`27d87466614a` → `7df5df3ff32f…`, **519 commits behind `main`**) with **no release**; platform declaration
  execution-verifies `linux-x64` only and states "no target is QUALIFIED by this document".
- **Outstanding:** ZARC-Studio#885 (147 declared-but-absent evidence paths); benchmark targets #874–#879 (one
  hardware-dependent); no installer artifact for any desktop platform.
- **Maturity: M3.**

### 2.6 .github — coordination and presentation
- **Starting `main`** `e8e16b5ffcbead85b5fb1e5116259d5cf912aefe` · **candidate** `b133f05298612291dd9300626b91092b395f68f7`
  (PR **#31**) · 19 commits, 21 files, +3,849 / −1 (measured 01:40:56Z; the 01:31Z candidate was `f9df1c49ce07`,
  18 commits / 20 files / +3,255 / −1, advanced by this report's own commit, which adds exactly one path:
  `genesis/final-report-2026-12-31.md`).
- **Implemented:** the ecosystem release manifest (16 components, four independent states each, and
  `checkable_assertions` evaluated against real git objects), the fifteen-gate assessment, the maturity ladder, the
  hardware roadmap, the evaluator package, the §20 disposition register, the executed §12 demonstration record, the
  gap re-evaluation, and this report.
- **Two commits landed from outside this lane while §5–§7 were being drafted, and both improved the tooling this
  report relies on:** `f9cc293` (01:00:40Z) makes the manifest checker fail closed on an empty or malformed
  assertion inventory and adds `.github/workflows/genesis-coordination.yml`; `f9df1c4` (01:03:23Z) rejects a
  `file_absent` assertion whose revision does not resolve — a vacuity that previously reported PASS — and derives the
  Studio declared blob from its reconstructed content instead of trusting the declaration. Re-verified here at
  `f9df1c4`: `--self-test` → comparator **8 assertions passed** plus manifest self-tests including empty and
  malformed inputs, and `--check-manifest` → **28 pass, 0 fail, 0 skip of 28** at that moment; the register reports
  30 of 30 from 01:12Z, **33 of 33 from 01:31Z** and **36 of 36 from 01:44Z** — two carry-proof assertions added for
  the merges in §2.1 and §2.3, then three more for verifier PR #19's ancestry, the released-subject verification run
  and the promoted srs candidate's continued ancestry, then three `.github`-scoped ones for the gate that runs in CI.
- **Verification:** the coordination repository **acquired hosted CI at 01:00:47Z** and is green at every head since.
  At the current records head `b133f0529861` the job settled on both triggers — push `52879910102` (created
  01:36:46Z, completed 01:36:55Z) and pull_request `52879912347` (01:36:47Z → 01:36:57Z), **one job each**, all four
  step conclusions `success`. Earlier: push `52875481887` / pull_request `52875487348` at `f9df1c4`, and
  `52875117837` / `52875124205` at `f9cc293` — so `.github` now has exactly **6 runs on `pre-main`, 3 push and 3
  pull_request, all completed/success**, where before 01:00Z it had **zero of any kind**. `Security citation
  integrity` still runs on `main` and schedule only (last: run `52772012918` at `e8e16b5ffcbe`, completed/success).
  The job's three substantive steps are `node genesis/compare-reference.mjs --self-test`, a JSON parse of every
  `genesis/**/*.json`, and structural assertions (six components, six distinct repositories, every assertion carrying
  a non-empty `kind` string) — **it never invokes `--check-manifest`**, so the 36-assertion evaluation against real
  git objects remains a local act whose command and output are published in
  [ecosystem-release-manifest-method.md](ecosystem-release-manifest-method.md). Because the inventory step pins no
  assertion count, growing the register 28 → 30 → 33 → 36 required no CI edit — checked before assuming the number was
  frozen.
- **Protection and the blocking limb:** on `main`, `required_approving_review_count = 1`,
  `dismiss_stale_reviews = true`, `require_code_owner_reviews = false`, `required_conversation_resolution = true`,
  `required_status_checks.contexts = []` with `strict = false`, `enforce_admins = false`, `required_signatures =
  false`, and **no `CODEOWNERS`** (HTTP 404, so nobody is nominated to approve). PR #31 therefore reads
  `mergeStateStatus = BLOCKED` / `reviewDecision = REVIEW_REQUIRED` with 0 reviews, and unlike OAIF there is **no
  unsatisfiable required status context here** — one human approval unblocks it. A third-party `Kilo Code Review`
  check appears twice at this head as `completed/action_required`, which is not a review and is not recorded as one.
- **Maturity: not maturity-bearing** (coordination repository).

## 3. Cross-repository report

**Compatibility matrix (exact revisions used together).** These are the revisions that were actually exercised,
not a recommendation to pair tips.

| component | revision | role in the executed demonstration |
|---|---|---|
| OAIF | `154a7585881b06a0e45547a9b7536eec277e62d3` (tree `6b3383249af0`, verified) | supplies `edition6/` declarations admitted by the verifier — **38 behind `main`, 49 behind `pre-main`, 0 ahead** at 00:50Z; re-measured 01:31Z as 38 / 50 / 0 (OAIF `pre-main` advanced by the candidate move, `main` did not) |
| OAIF-verification | `e3abfa19259351655c8884bd89a5faec5eea93ac` | admits the bundle — **28 behind its `main` at 00:50Z, re-measured 38 behind at 01:31Z** (the verifier's own `main` advanced twice by promotion in between, so a pin-lag number decayed while nobody touched the pin) |
| ZARC | `9ca24174634273b834cedcc80b5ae5afad784e16` (`pre-main`) | executes the Genesis host reference, exit 0 |
| ZARC-Studio | `648f671a005265bd51a17b5a1397ea41e54b4360` (`main`) | CI journey legs only, not this host |
| zarc-master-srs | `ef6cad19c9208d24748ed598e08681115f039dc4` | register read; **no reverse edge exists** |
| .github | `f9df1c49ce07ce3bbb831446f17347fe86679b83` | carries the manifest binding all of the above — advanced to `b133f0529861` at 01:36:36Z by this report's own commit, which is the head CI is green on now; the row keeps the revision the hardened comparator was re-verified against |

**Shared release identity.** Genesis is an initiative name and renumbers nothing: OAIF release `6.0.1` / format
`oaif/6.0.0`; ZARC and Studio `6.0.0` declared / `1.0.0` published; srs `5.0.0`; verifier unidentified. The manifest
separates **declared / tested / approved / published** precisely because this estate illustrates the conflation.
Two rows above are no longer `main` tips: srs promoted to `7adb9838d155d37488a12ea2875e1fbe1d778417` and the verifier
to `598dfcc7e982…` then `67e2ba6e903b…` between 01:07Z and 01:15Z. The matrix records what was **executed together**,
which is not the same as what is
current, and it is deliberately not presented as a recommended pairing of tips.

**Demonstration result.** Legs 2–5 executed: OAIF contract admission (21 members, nodes
`cabin, central, front-left, front-right, rear-left, rear-right`), verifier admission (`matched == count`, run
`52869338073`), ZARC evidence (`HOST_REFERENCE_PASS`, `scope: SYNTHETIC_HOST_REFERENCE_WITH_ACTUAL_LOCAL_SOCKETS`,
timing ceiling `9007199254740991` derived from the vendored schema), Studio visualisation (CI legs green).
**Leg 1 (srs requirement → implementation) is measured disconnected**, not omitted: 0 files in ZARC and 0 in
Studio cite any `ZRS-` identifier (controls: 1,103 and 264 files cite `ZARC-`).

**Requirement traceability.** Forward: 67 of 113 Genesis allocation rows carry revision-bound implementation
references across five distinct revisions (all five verified as ancestors of their repository's `pre-main`), 46 read
`NONE RECORDED`, 109 distinct verification records. Reverse: none. Currency: those five pinned revisions are already
3–40 commits behind the tips they point into, which is the reason a citation convention rather than a SHA pin is the
durable fix.

**Integration evidence.** 30 manifest assertions pass against live git objects — 28 carried from the 00:05Z register
plus two carry proofs added at 01:12Z, one per completed merge, each asserting that the green-verified candidate
revision is an ancestor of the new `main` (the checker has no tree-equality kind, so the identical tree ids are
recorded as data beside them). The carried-file comparator, re-run at
01:06Z against the three candidate checkouts with the hardened blob logic, exits nonzero (`rc=1`) and returns
`DIFFERENT` on exactly one of five rows (`edition6/release.json`), `MATCH` on three, `INVENTORY_ONLY` on one
(`migrated-temperature.json`), with `studioBlobMatchesContent: true` on every row.

**Distribution contents, as published.** OAIF `v6.0.1` 34 of 177 paths; srs `v5.0.0` 3 files; ZARC `v1.0.0` 8 assets
(including a 4,587 B "portable SDK" and a 5,650,588 B "certified distribution" with no certification record); Studio
`v1.0.0` 8 assets; verifier 0. The Genesis candidate set itself has **no published artifact in any repository**.

## 4. Issue disposition report

86 open at review → **83 open** (OAIF 24, ZARC 27, Studio 31, verifier 1, srs 0, `.github` 0). Three closed, each
against a run that disproves the issue's own claim at the live tip: ZARC#1903 (`52847353103`), ZARC-Studio#1031
(`52855262163`), OAIF#514 (Pages re-measured HTTP 404 with zero authority tokens served). Partition of the 83,
disjoint: 46 roadmap `[FUT-WP-*]`, 9 revalidation ledgers, 8 benchmark/interop/assurance asks + 1 release-blocker,
7 awaiting owner decision, 4 external dependency, 3 confirmed live implementation defects, 2 era-bound measurement
anchors. Labels `release-blocker`, `owner-decision`, `external-dependency` created in the four repositories that
lacked the vocabulary. Four corrections were published against my own claims — a paged 30-vs-97 job count, a
conflated selector-grammar metric, counting a skipped job as a pass, and a false assertion that two orphan C tests
were unexecuted in CI (the job log prints them passing; the residue is a `check_ctest_scope` blind spot).

## 5. CI report

| repository | campaign | revision | result | run id |
|---|---|---|---|---|
| zarc-master-srs | Consolidated verification | candidate `58d7211f4fac` | **passed** | `52867754940` |
| zarc-master-srs | Consolidated verification | `main` `ef6cad19c920` | passed | `52638771114` |
| OAIF | Edition 6 contract checks | candidate `1ed6caec127a` | **passed** | `52867421014` |
| OAIF | Edition 6 contract checks | superseded head `b1773f585af7` | failed (then superseded) | `52865823946` |
| OAIF-verification | OAIF external reference verification (4 legs) | candidate `97aeb11c7831` | **passed** | `52869338073` |
| OAIF-verification | same | superseded `dee97f0883ee`, `18aa3e5f8e85` | failed (then superseded) | `52865866779`, `52868510842` |
| ZARC | Pre-merge verification subset | candidate `9ca241746342` | **passed, subset only** | `52865915492` |
| ZARC | Consolidated main verification (97 jobs) | `main` `9144e01c9628` | passed, **1 designed skip** | `52847353103` |
| ZARC | Consolidated full suite | candidate `9ca241746342` | **not run** | — |
| ZARC-Studio | Generated-surface drift gate | candidate `c5dd1ac3c3f7` | **passed** | `52865696319` |
| ZARC-Studio | Consolidated main verification | `main` `648f671a0052` | passed | `52846794524` |
| OAIF-verification | OAIF external reference verification | `main` `3a569a77a05c` | passed | `52641528535` |
| .github | Genesis coordination checks (new workflow) | **records head** `b133f0529861` = live `pre-main` tip | **passed, push + pull_request, 1 job each** | `52879910102`, `52879912347` |
| .github | Genesis coordination checks | prior candidate `f9df1c49ce07` | **passed, push + pull_request** | `52875481887`, `52875487348` |
| .github | Genesis coordination checks | prior candidate `f9cc293dc5a8` | passed, push + pull_request | `52875117837`, `52875124205` |
| .github | Security citation integrity | `main` `e8e16b5ffcbe` | passed (schedule) | `52772012918` |
| .github | any | `pre-main` before 01:00:40Z | **no runs existed** | — |
| zarc-master-srs | Consolidated verification | **merged `main`** `7adb9838d155` | **completed/success** (settled 01:16Z) | `52875988202` |
| OAIF-verification | OAIF external reference verification | merged `main` `598dfcc7e982` | completed/success | `52876099772` |
| OAIF-verification | PR #19 second merge `193e990` + push verification | **merged `main`** `67e2ba6e903b` | **completed/success** | `52877120139` |
| zarc-master-srs | PR #7 first head | `pre-main` `d9ae5a265ab6` | **failed (superseded by the next push)** | `52876558329` |
| zarc-master-srs | PR #7 post-merge follow-up | `pre-main` `fe2ba76b0073` | **failed — all four legs; the suite itself is 77 pass / 0 fail / 1 skipped and the gate prints ` M SRS.md`, so it is a regeneration miss** | `52876873331`, job `163695742012` |
| zarc-master-srs | PR #7 after that repair | `pre-main` `3c9cc72867ba` | **passed** | `52877610779` |
| ZARC | Pre-merge verification subset | new lane head `bd92cb31d7a7` (PR #1914, opened outside this lane) | passed, subset only (after `52875385050` failed at `5723c16100a4`) | `52876213183` |
| ZARC-Studio | PR roll-up | new lane head `9d797249dad1` (PR #1100, opened outside this lane) | passed | `52875949324` |
| OAIF | 3 campaigns at the advanced candidate head | candidate `fea70f26b26c` | **passed** | `52876075914`, `52876069043`, `52876067209` |
| local host | Genesis campaign (`oaif6_genesis_main.py`) | ZARC `9ca241746342` @ pinned OAIF/verifier | passed as host reference, exit 0 | committed artifact `sha256 b38830f9…` |

Executed and green: **6 candidate-head campaigns** (srs, OAIF, verifier, ZARC subset, Studio drift gate, `.github`
coordination checks) **+ 6 `main`-tip campaigns + 3 post-merge push campaigns + 1 host campaign + 1 repaired PR head**
(srs `3c9cc72867ba`) **+ 1 records-head re-run** (`.github` `b133f0529861`, both triggers, settled 01:36:57Z). Every
`.github` coordination run is the same campaign at a successive head, so it is counted once above and listed three
times in the table; counting heads and counting campaigns are different predicates and only the latter appears in the
bold aggregate. Failed: 5 — three at superseded heads (each named above), one at the superseded second head of
srs PR #7, and one earlier head of the same PR; all four srs/verifier failures were followed by a green at a later
head of the same branch, and the manifest keeps the red rows beside the green ones rather than only the winners.
Skipped: 1 job (ZARC's `verify-distribution-packaging` image leg, gated by
`verify-distribution-packaging.yml:551`), reported as skipped with its gating predicate, never as passed. Incomplete:
ZARC's 97-job consolidated suite at its own candidate head, which has never run there. Every check-run at the six
candidate heads also carries an app-based `Kilo Code Review` at `completed/action_required` (and
`Greptile Security` at `completed/neutral` in Studio) — none of them is a review, an approval or a verdict.

## 6. Sponsorship readiness report

Demonstrable today: a six-repository estate with real CI, a reproducible integrity check anyone can run without
network or credentials, 1,183 classified requirements, an executed cross-repository reference run, eleven real product
captures, and a clean-install/uninstall record. Available evaluation package:
[sponsorship-package.md](sponsorship-package.md) (fourteen sections) plus the manifest, gate table, maturity ladder and
[hardware-roadmap.md](hardware-roadmap.md). Funding priorities, sequenced by cost-to-evidence: engineering
workstations → GPU/accelerator platforms → laboratory instruments → communication lab → embedded boards →
virtual+physical integration → automotive reference platforms → HIL. Next validation milestones are physical, not
editorial: one performed installation per component on a named platform, one retained in-tree artifact binding for the
simulation claims, and one independent evaluator run of the §10 sequence. No partner, piece of equipment, funding
source or date is asserted, because none exists in any record read.

## 7. Remaining owner decisions — none of these is an engineering task, and none is assumed

1. **Merge the remaining promotion PRs** — **done for srs #6 (01:07:04Z), verifier #18 (01:07:54Z) and verifier #19
   (01:15:25Z)**; still owed for
   **OAIF #528 → ZARC #1913 → Studio #1099 → `.github` #31**, in that order, since ZARC and Studio re-vendor the OAIF
   release that #528 promotes. Pending work re-measured **01:40:24Z** as `origin/main..origin/pre-main`: OAIF **12 commits /
   19 paths / +2,478/−42**, ZARC **9 / 16 / +1,543/−18**, Studio **11 / 24 / +2,494/−15**, `.github` **19 / 21 /
   +3,849/−1** (advanced by this report's own commit since the 01:31Z reading of 18 / 20 / +3,255/−1), srs **3 / 6 / +89/−4**
   (PR #7, still open, green at `3c9cc72867ba`, so it is a promotable follow-up rather
   than a blocker), verifier **0** — its `pre-main` is fully contained in `main` (`main..pre-main = 0`, and the two
   `pre-main..main` commits are the merges themselves). Two more lane PRs opened outside this lane and are counted in
   the queue, not merged by it: ZARC #1914, Studio #1100. **The four limbs differ per repository, measured 01:47Z, and
   this changes what "merge them" actually costs:** OAIF, ZARC and ZARC-Studio `main` each require exactly one status
   context — `Required consolidated verification verdict`, `strict = true` — plus 1 approving review **and**
   `require_code_owner_reviews`; their merge therefore requires an admin act **bypassing** a context no workflow can
   report on a PR (OAIF#519), and the bypass must be disclosed in the merge record, the alternative — naming a PR job
   after the required context — being refused as manufacturing gate satisfaction. `.github` `main` requires 1 approving
   review and **zero** status contexts (`strict = false`), so #31 needs only a human signature and no bypass at all.
   `zarc-master-srs` and `OAIF-verification` `main` return **`protected = false` with no rulesets**, which is why the
   three completed merges required neither a review nor an override — and is itself a finding: two of six trunks accept
   a direct push today, and this report does not describe that as a control. Carry the verdict by tree identity, not by
   ancestry: `merge^{tree}` must equal the certified candidate tree, as it did for all three completed merges.
   **Predicted before recommending, at 01:47Z:** `git merge-tree --write-tree origin/main origin/pre-main` returns a
   tree for all five pending PRs with rc=0, and in every case that tree is **identical to the candidate's own tree**
   (OAIF `4b8eedac123b`, ZARC `ce754df4fffb`, Studio `d60edf988473`, srs `1fa3b06aec12`, `.github` `4324de7b17e8`) —
   no conflicts, and no third tree would be created by any of the five merges, so each green candidate verdict carries
   on identity if the owner merges now. The prediction expires the moment a branch moves; re-run the command, and note
   that all five read `mergeable = UNKNOWN` / `mergeStateStatus = UNKNOWN` right now simply because GitHub recomputes
   after a base move — an `UNKNOWN` is a transient read, not a conflict finding.
2. **The release decision:** publish ZARC and Studio at the declared 6.0.0, or declare 1.0.0 the supported line. This
   alone moves two FAIL gates.
3. **Whether to publish the Genesis OAIF distribution** (6.0.2 via the tree-archive route, or widen the 34-file
   bundle by relaxing the verifier's equality checks — a scope decision, not a bug fix).
4. **Rights clearance** for the specification (OAIF#366) and the reconciliation of the published 6.0.x releases with
   the blocked publication decision (OAIF#513).
5. **Independent review** — who holds the duty, given the written ceiling that no agent-held signing key exists; an
   AI-agent pass cannot supply this limb.
6. **Signature policy:** every tag in the estate is unsigned; ZARC's and Studio's are annotated, OAIF's are
   lightweight. Provisioning a durable signing identity is an owner act, not a code change.
7. **Consumer cutover authorization** (`NOT_AUTHORIZED`) and the Studio boundary-manifest owner record (#961).
8. **Whether the unsatisfiable required contexts are narrowed or renamed** — the platform-side cause of decision 1.
9. **Hardware sponsorship posture:** which of the eight roadmap categories to pursue, and under what rights terms
   categories 3 and 8 sit.

## 8. What this report does not establish

It is internal engineering review by an AI agent. It is not independent, third-party or human qualification; it
confers no approval, sign-off, certification or publication authorization; no reviewer or review date is recorded
because none exists. The two merges that reached `main` in this window carry **zero reviews and zero review
comments**; that is the owner's decision recorded as such, not an approval this report can describe as obtained, and
the `Kilo Code Review` / `Greptile Security` app checks attached to every candidate head report `action_required` and
`neutral` respectively — machine states, not reviews. No §30 baseline limb moved: normative admission
`NOT_APPROVED`, release authorization `NOT_GRANTED`, consumer cutover `NOT_AUTHORIZED`, independent review `NOT_RUN`, rights clearance `NOT_RECORDED`,
native ECU execution and physical timing unasserted. A green run proves a workflow executed at a revision — it is not
a readiness verdict, and PASS remains zero across fifteen gates. Where this report and another record disagree, the
later measurement wins and the disagreement is recorded as a dated sibling rather than a silent rewrite.

## 9. Reproduction

```bash
gh api repos/zarc-labs/<repo>/pulls/<n> --jq .head.sha                 # candidate head
gh api "repos/zarc-labs/<repo>/actions/runs?head_sha=<sha>" --jq '.workflow_runs[]|"\(.id) \(.name) \(.status)/\(.conclusion)"'
git -C OAIF rev-parse 154a7585881b06a0e45547a9b7536eec277e62d3:edition6/release.json   # == ZARC/Studio carried blob
git -C ZARC grep -l 'ZRS-' origin/pre-main | wc -l ; git -C ZARC grep -l 'ZARC-' origin/pre-main | wc -l
node genesis/compare-reference.mjs <OAIF> <ZARC> <Studio>
node genesis/compare-reference.mjs --check-manifest genesis/ecosystem-release-manifest.json <estate-root>
for r in OAIF ZARC ZARC-Studio OAIF-verification zarc-master-srs .github; do
  gh api "repos/zarc-labs/$r/issues?state=open&per_page=100" --jq '[.[]|select(.pull_request==null)]|length'; done
for r in OAIF ZARC ZARC-Studio OAIF-verification zarc-master-srs .github; do        # what a merge actually costs
  gh api "repos/zarc-labs/$r/branches/main/protection" --jq '"\(.required_status_checks.contexts|length) contexts, reviews=\(.required_pull_request_reviews.required_approving_review_count)"'; done
git -C <repo> merge-tree --write-tree origin/main origin/pre-main | head -1          # predicted merge tree
git -C <repo> rev-parse <candidate>^{tree}                                           # must equal it for a carried verdict
gh api "repos/zarc-labs/.github/actions/runs?branch=pre-main" --jq '.workflow_runs[]|"\(.id) \(.event) \(.status)/\(.conclusion)"'
```

---

Provenance: DELEGATED_AGENT_GENESIS_COORDINATOR_2026-12-31 · Review status NOT_RECORDED.
