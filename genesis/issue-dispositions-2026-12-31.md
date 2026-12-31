# Genesis §20 — issue disposition register

Measured **2026-12-31T00:24–00:33Z**. Authority for every number here is the re-count command at the bottom, run
against the live GitHub API, not a prior lane's summary. The times in this record are the API's own
`created_at` values, which are server-side UTC: the four closure/correction comments are 00:23:30Z, 00:26:08Z,
00:26:09Z, 00:26:15Z and the ZARC#1857 retraction is 00:33:07Z. An earlier draft of this file carried stamps
~25 minutes ahead of these; the cause was this host's `+0100` offset being read as UTC, corrected 00:50Z.

## Census

| repo | open before | closed in this act | open after |
|---|---:|---:|---:|
| OAIF | 25 | 1 (#514) | **24** |
| ZARC | 28 | 1 (#1903) | **27** |
| ZARC-Studio | 32 | 1 (#1031) | **31** |
| OAIF-verification | 1 | 0 | **1** |
| zarc-master-srs | 0 | 0 | **0** |
| .github | 0 | 0 | **0** |
| **total** | **86** | **3** | **83** |

**No issue was closed to make a tracker look smaller.** Three of 86 records closed, and each closure names a run id
or commit that disproves the issue's own claim at the *live* tip. 83 records remain open, including every roadmap,
rights, hardware and independent-review item.

## Closed with evidence (3)

| record | decisive measured fact | reference |
|---|---|---|
| ZARC#1903 — trunk red at `bc927d601` / `pre-main` red at `f3e325029` | `Consolidated main verification` run `52847353103` has `head_sha == origin/main == 9144e01c9628f38a42fcc83344a6c36887ae826a` and is **completed/success: 97 jobs = 96 success + 1 skipped + 0 failure**. Both cited revisions are strict ancestors of both tips. | [issue comment](https://github.com/zarc-labs/ZARC/issues/1903#issuecomment-8239282492) |
| ZARC-Studio#1031 — drift gate not idempotent | `Generated-surface drift gate` run `52855262163` is completed/success with `head_sha = 4286b4ad3436` — the commit the issue said the manifest self-referenced. `sdk/sdk-manifest.json` now names `2c95d8a00a484c0171dc2e2fa04809741d386ee6` at both tips; the fix is `9a452a99`, an ancestor of both. | [issue comment](https://github.com/zarc-labs/ZARC-Studio/issues/1031#issuecomment-8239279840) |
| OAIF#514 — public Pages asserted `normative_admission: APPROVED` / `release_authorization: GRANTED` | Owner directed **unpublish**. Re-measured at close: `curl https://zarc-labs.github.io/OAIF/` → HTTP 404, and `grep -c -E "normative_admission\|release_authorization"` on the served body → **0**. `gh api repos/zarc-labs/OAIF/pages` → 404. No publisher workflow exists on either ref (only `edition6.yml`, `production-readiness.yml`), so no CI act could have changed this. | [issue comment](https://github.com/zarc-labs/OAIF/issues/514#issuecomment-8239280205) |

The closure of OAIF#514 removes a *surface*, not a content source. Re-enabling Pages must build from a current
revision; the retired build carried an approval vocabulary Edition 6 dropped, and `edition6/release.json` still
reads `"publication": "blocked"`. That condition is written into the issue comment so a future reader cannot mistake
the takedown for an approval.

## The 83 remaining records — disjoint partition by measured predicate

| class | n | records |
|---|---:|---|
| release-blocker (open) | 1 | OAIF#519 — `main` protection demands `Required consolidated verification verdict`, a context no workflow on `main` can report. **Also carries `owner-decision`; counted once here.** |
| confirmed live implementation defects | 3 | ZARC#1857 (2 core C tests unregistered in CTest, hence invisible to the scope gate — **not** unexecuted: they run in the Python pair, see correction 4 below), ZARC-Studio#885 (147 declared-but-absent evidence paths), ZARC-Studio#1035 (bare `playwright` import with no boundary admission) |
| awaiting owner decision | 5 | OAIF#513, OAIF#366, ZARC#1716, ZARC-Studio#961, OAIF-verification#14 |
| external dependency | 4 | OAIF#349, #353, #362, #373 |
| era-bound measurement anchors, kept open | 2 | OAIF#448, OAIF#488 |
| `[MAIN-REVIEW-20261222]` revalidation ledgers | 9 | OAIF#412, #413, #414; ZARC#1661, #1664–#1667; ZARC-Studio#905 |
| Benchmark T1–T6 targets | 6 | ZARC-Studio#874–#879 (**#878 is hardware-dependent**; #877 additionally carries an outstanding ADR accessibility review) |
| `[FUT-WP-*]` roadmap work packages | 46 | OAIF#399–#410, ZARC#1640–#1659, ZARC-Studio#889–#902 |
| Studio interop / assurance / product asks | 7 | ZARC-Studio#880, #881, #882, #883, #884, #886, #888 |
| | **83** | |

## Corrections recorded as siblings — including against this act's own published claims

1. **Job-count paging.** The triage record cited "30 jobs success" for run `52847353103`. `GET /actions/runs/{id}/jobs`
   pages at 30; with `per_page=100` the run has **97** jobs (96 success, 1 skipped). The conclusion was right, the
   total was not, and a 97-job suite that reads as 30 is how a non-green job hides.
2. **The selector gap is three numbers, not one, and two lanes disagreed because they used different universes.**
   `7 / 382` is the published figure over the **master requirements register** (`master_rtm.py:891`, pinned by
   `tests/test_master_rtm.py:534`). `11 / 428` is over **`candidate-implementation-links.json` rows** with empty
   `unit_test_ids`. `6 / 428` is the subset with empty `test_paths` — those 5 extra rows have tests but no selector,
   which is the grammar limb rather than a missing-test limb. The issue's original `62 / 58` reproduces under no
   predicate at the current tip and was retired in the re-anchor comment rather than silently edited.
3. **A skipped job is not a pass.** The one skipped job at ZARC's green tip is
   `verify-distribution-packaging / Build the local lab image and smoke-run its entrypoint`, gated by
   `verify-distribution-packaging.yml:551` on `needs.container-scope.outputs.build == 'true'`; the scope job
   deliberately falls through to `build=true` when its baseline is unreadable. Genesis text must not claim the lab
   container image was built in that run.

## Labels created (auditable estate change)

Three labels were added **no later than 00:26:08Z** (bounded by the first closure comment that queries them; the
labels API returns `created_at = null`, so this is a bound and not a measured creation time), to **OAIF, ZARC,
ZARC-Studio and OAIF-verification** only
(`release-blocker`, `owner-decision`, `external-dependency`, colour-coded, description "Genesis §20 disposition
(measured 2026-12-31)"), because those repos had no disposition vocabulary — OAIF had three labels total. No label
was created in `zarc-master-srs` or `.github`, which have no open issues. Applying a label is additive and
reversible; ZARC's pre-existing `owner-gated`, `external-blocked` and `gap-study` were left in place, which is why
ZARC#1857 carries `gap-study` and not a Genesis label. The owner queue is queryable directly:
`GET /repos/zarc-labs/OAIF/issues?labels=owner-decision&state=open` → 519, 513, 366.

4. **My own ZARC#1857 claim was wrong about CI, and a log read caught it.** At 00:27:50Z (comment `8239316552`,
   retitle `8239316552`→00:27:51Z) I posted that
   `test_broker_quota.c` and `test_model_deploy.c` "contribute zero coverage while still reporting as skipped".
   In run `52847353103`, job `native-review / Full Python discovery on provisioned host` (id `163595999473`) prints
   `test_broker_quota_module_regression_passes (…OrphanModuleRegressionPairTests) … ok` and the same for
   `model_deploy`, with `no host C compiler available` occurring **0** times and `Ran 8516 tests … OK, skipped=43`.
   The true residue is narrower: the files are absent from `src/runtime/core/CMakeLists.txt` (0 occurrences at both
   tips, while `test_native_trust` and three siblings are registered), and
   `check_ctest_scope.py:13` computes every difference from the *registered* inventory, so an unregistered test
   cannot surface as `missing_execution`. That is a scope-gate blind spot, not a coverage hole. Retracted publicly on
   the issue at 00:33:07Z (comment `8239428965`) and retitled again at 00:33:08Z. The lesson generalises: absence of
   a registration is not absence of execution, and the two are measured by different instruments.

## What this register does not establish

Dispositions are **engineering triage**, not qualification. Nothing here closes a §30 baseline limb: OAIF rights
clearance (OAIF#366) and independent admission (OAIF#513) remain unrecorded, ZARC's requirements baseline remains
unsigned by design (ZARC#1716), Studio's boundary manifest change still has no covering owner record
(ZARC-Studio#961), and ZARC#1661's own body says the estate review is internal-only. Genesis claims an explicitly
supported engineering scope at M4; it does not claim independent qualification, road approval, or hardware
validation, and these 83 open records are the published shape of that limit.

## Re-count command (re-run before quoting any number above)

```bash
for r in OAIF ZARC ZARC-Studio OAIF-verification zarc-master-srs .github; do
  printf "%-18s %s\n" "$r" \
    "$(gh api "repos/zarc-labs/$r/issues?state=open&per_page=100" --jq '[.[]|select(.pull_request==null)]|length')"
done
```

Predicate: excludes pull requests (the issues API returns them mixed), counts only `state=open`. Titles and label
sets for the partition came from the same calls at 00:40Z; labels are the authority for classes 1–4, title prefixes
for classes 6–9.
