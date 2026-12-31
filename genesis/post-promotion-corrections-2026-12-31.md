# Dated corrections after the 2026-12-31 promotion pass

Carries what changed in the Genesis records between **01:40Z** (when lane L9-dotgithub's records commit
`b133f0529861` was measured) and **01:55Z** (after five promotion PRs had been merged into `main` by a
second writer). The originals — [final-report-2026-12-31.md](final-report-2026-12-31.md),
[gap-reevaluation-2026-12-31.md](gap-reevaluation-2026-12-31.md), [gate-assessment.md](gate-assessment.md),
[README.md](README.md), [candidate-manifest.json](candidate-manifest.json) — are **not edited in place**.
Each stale value below was true when it was written; this file is the dated sibling.

Current authoritative values are in [ecosystem-release-manifest.json](ecosystem-release-manifest.json)
(`promotion_2026_12_31T0145Z`, `release_identity_gap_2026_12_31T0155Z`), whose
`checkable_assertions` register now carries **60 entries, all PASS**, re-evaluated locally with:

```
node genesis/compare-reference.mjs --check-manifest genesis/ecosystem-release-manifest.json <roots>
```

Measured 2026-12-31T01:42–01:55Z by the promotion session (parallel to lane L9-dotgithub).
Internal engineering review only; every command behind a number is stated with it.

## C-1 — Five promotion PRs merged; the "pending promotion" framing expired

| PR | merged_at (API `merged_at`, read 01:54:27Z) | new `main` | merge tree == candidate tree | requirement status |
|---|---|---|---|---|
| zarc-master-srs #6 | 01:07:04Z *(prior lane)* | `7adb9838d155` | `0766c9f7bc1c` yes | satisfied — `main` unprotected |
| OAIF-verification #18 | 01:07:54Z *(prior lane)* | `598dfcc7e982` | `ca27bdb63b04` yes | satisfied |
| OAIF-verification #19 | 01:15:25Z *(prior lane)* | `67e2ba6e903b` | `7b6c23d788b6` yes | satisfied |
| OAIF #528 | **01:42:44Z** | `cb0761963682` | `4b8eedac123b` yes | **BYPASSED** — required context + 1 review + code-owner |
| ZARC #1913 | **01:43:03Z** | `7b5a9a110b3b` | `ce754df4fffb` yes | **BYPASSED** — same three |
| ZARC-Studio #1099 | **01:43:07Z** | `ef22b1828f23` | `d60edf988473` yes | **BYPASSED** — same three |
| .github #31 | **01:43:10Z** | `72221647117c` | `4324de7b17e8` yes | **BYPASSED** — 1 review only (`contexts = []`) |
| zarc-master-srs #7 | **01:45:09Z** | `41210b95c1cc` | `1fa3b06aec12` yes | satisfied — nothing bypassed |

Carry proof per row, in both directions: the candidate is an ancestor of the new `main`
(`merge-base --is-ancestor`) **and** `merge^{tree}` equals the certified candidate tree, so no third tree
exists for any of the eight. Provenance of the merge is recorded in each repository's PR body; the bodies
say BYPASSED in those words.

`final-report-2026-12-31.md:24` "PR #31 is blocked on exactly one thing: a human approval" and
`:31` "**7 PRs open at 01:40Z** — five into `main` (srs #7, OAIF #528, ZARC #1913, ZARC-Studio #1099,
`.github` #31)" are superseded. Read back at 01:54:27Z all five are `state=closed merged=true`; the estate
has **2 open Genesis-area PRs**, ZARC #1914 and ZARC-Studio #1100, both based on `pre-main` and owned by
other live lanes.

## C-2 — `pre-main` no longer leads `main` anywhere; the containment direction reversed

`git rev-list --count origin/main..origin/pre-main` (fetched 01:53:45Z), against the `drift_after_promotions`
register in the manifest measured 01:25Z:

| repository | pending at 01:25Z | pending at 01:53Z | reverse (`pre-main..main`) |
|---|---|---|---|
| OAIF | 12 | **0** | 1 |
| ZARC | 9 | **0** | 1 |
| ZARC-Studio | 11 | **0** | 1 |
| zarc-master-srs | 3 | **0** | 1 |
| OAIF-verification | 0 | 0 | 2 |
| .github | 18 | **1** (`15c06a162f31`) | 1 |

Any statement of the form "`pre-main` is strictly ahead of `main` in the six repositories" is now false,
and false **because of** the promotions rather than through drift: each merge commit is on `main` and not
yet on `pre-main`. The `.github` row is the only genuine remaining promotion backlog and it is one record
commit — the L9 refresh this file is written against.

## C-3 — Two of the promoted tips have no settled verdict, so the carried evidence changed character

`gate-assessment.md:31` (Testing) lists green suite records "at main tips" naming srs `52638771114`,
OAIF `52846293332`, verifier `52641528535`, Studio `52846794524` and ZARC's `52847353103`. Measured at the
**current** tips:

- zarc-master-srs `41210b95c1cc` — `Consolidated verification` **52881009543** completed/success
  (created 01:45:12Z, settled 01:53:46Z). The only one of the five promotions whose own new tip carries a
  settled consolidated verdict.
- OAIF `cb0761963682` — `Edition 6 contract checks` **52880699528** completed/success (01:43:39Z). That is
  the contract workflow, not a consolidated product suite; OAIF runs no consolidated suite on `main`.
- .github `72221647117c` — `Genesis coordination checks` **52880756252** completed/success (01:43:30Z), the
  first run of that gate on `main`, possible only because `genesis/` now exists there.
- ZARC `7b5a9a110b3b` — `Consolidated main verification` **52880741048 in_progress at 01:54:03Z**.
  Dispatched, **not** verification. ZARC's `verify-renode.yml:297` pins `timeout-minutes: 360` and its
  worst measured consolidated wall was 13,869 s, so this row can legitimately stay open for hours.
- ZARC-Studio `ef22b1828f23` — **52880748411 in_progress at 01:53:17Z**. Same status.

Consequence for the manifest: ZARC's and Studio's `states.tested` moved from `YES_AT_MAIN_TIP` to
**`CARRIED_NOT_SETTLED_AT_MAIN_TIP`**. Before the promotion each had a green consolidated run at its *own*
old `main` tip; the promotion advanced `main` **past** that evidence rather than onto it. The carry is still
sound — the tree is byte-identical to the certified candidate — but what is carried is ZARC's *pre-merge
subset* and Studio's *drift gate + surface regeneration*, not the 97-job suite. A record that read those
two tips as "green at main tip" after 01:43Z would overstate them. The Testing gate stays INCOMPLETE on the
same missing item: one integrated campaign across a single recorded candidate set.

## C-4 — OAIF's released-revision lag is 46, not 33

`README.md`/manifest recorded "v6.0.1 target is 33 commits behind main
(`git rev-list --count 1114e5a2..1a04f4a1`)". Re-measured after PR #528 landed:

```
git -C OAIF rev-list --count 1114e5a2ac7a..origin/main   ->  46      (measured 01:54:27Z)
```

The published subject did not move; `main` did. ZARC `v6.0.0` → `origin/main` = **614**, `v1.0.0` → 2043;
Studio `v6.0.0` → `origin/main` = **531**, `v1.0.0` → 1145. Publish every one of these as
revision-pinned with its command — they age by the hour, and this pass alone moved four of them.

## C-5 — `.github` `main` now carries the records; the "13 tracked files" figure describes the old trunk

`git -C .github ls-tree -r --name-only origin/main | wc -l` = **31**, of which `genesis/` = **17**.
`pre-main` is also 31 and the two tips have an **identical path set**, differing only in the content of
7 `genesis/` files. Records: `README.md:36` and the manifest's `.github` component, both written against
`e8e16b5ffcbe`.

## C-6 — The directed `v6.0.1` release for ZARC and Studio is blocked by a version-identity gap, not by a missing verdict

This is the load-bearing new finding. Owner decision H1 is to publish `v6.0.1` GitHub Releases for ZARC and
ZARC-Studio at the post-Genesis green tips. Measured at exactly those tips:

```
git -C ZARC show origin/main:pyproject.toml | grep -n '^version'   ->  16:version = "6.0.0"
     blob 32f104c76613d40c0e951b24e6446390994f6eee
git -C ZARC-Studio show origin/main:package.json | grep -n '"version"' ->  4:  "version": "6.0.0",
     blob 88b720ca188944d34e696e462fadd8067c4d05b3
```

So the tree declares **6.0.0** while the intended tag and release name is **v6.0.1**. Cutting the tag today
would publish a release whose own version authority contradicts its name, and ZARC's machinery is built to
refuse that shape: `tests/test_release_version_consistency.py` makes `pyproject.toml [project] version` the
single authority and fails closed when the README badge, `SECURITY.md`, the `CHANGELOG.md` heading or the
derived `__version__` disagree; `src/engineering/tooling/verification/verify_release_identity.py` reconciles
declared version against the tag namespace and the Release record — and, by its own design, never tags and
never edits a Release. Therefore the ordered acts are: **version-authority bump → green consolidated verdict
at that tip → tag + Release bound to it.** Not tag → fix afterwards.

Three constraints that the bump must respect, each already recorded elsewhere in the estate:

1. **`format: oaif/6.0.0` does not move.** Product version, interface format and release tag are three
   separate identity axes; `COORDINATOR-BLOCKERS.md:176` states the same rule for the OAIF v6.0.2 route.
   A blind `6.0.0` → `6.0.1` sweep would rewrite vendored contract pins and invalidate the OAIF/ZARC
   blob-divergence assertions in this manifest.
2. **No pipeline in either repository creates a GitHub Release.** Measured at the promoted tips with
   `git grep` over `.github/workflows`: ZARC has **63 workflow files and none** contains
   `action-gh-release`, `gh release create` or `upload-release-asset`; the only file anywhere in its tree
   that touches release records is `src/engineering/tooling/verification/verify_release_identity.py`, which
   verifies and by design never tags and never edits a Release. Studio's `release-distribution.yml` builds
   and re-verifies a deterministic distribution and *reproduces artifacts from the published tag* — it
   consumes a release, it does not publish one. So the existing `v1.0.0` releases (8 assets each) were made
   out-of-band, and a `v6.0.1` Release either reproduces assets from a recorded pipeline or ships with
   none; a hand-uploaded or empty asset set must not be described as build provenance, and
   `certified-distribution.zip` (an asset of ZARC `v1.0.0`) already carries a name asserting a certification
   that has no record. Wall-clock note for the wait: ZARC's `verify-renode.yml:297` pins
   `timeout-minutes: 360` ("measured worst 13869s") at `origin/main`, so a ZARC tip can sit verdict-less for
   hours and that is expected, not stuck.
3. **`v6.0.0` and `v1.0.0` are never re-pointed**, and an annotated tag's `tagger` is taken from host git
   config, so the delegated-agent token belongs in the tag message body rather than in an identity field.

## C-7 — Two register claims about the Master SRS allocation matrix, one false and one understated

Measured at zarc-master-srs `58d7211f4fac:registers/genesis-allocation-matrix.csv` (113 data rows) and
`registers/genesis-traceability.csv` (113 rows), row-parsed rather than keyword-grepped:

- **"48 requirements without assigned repositories or components" is a predicate error.** 0 rows lack
  `Responsible_Repository` and 0 lack `Responsible_Component`. The 48 is
  `Decision_Status = DERIVED_UNREVIEWED` (65 `PROPOSED_UNREVIEWED` + 48 `DERIVED_UNREVIEWED` = 113) read
  from a different register. **GEN-P0-02 is complete**; the residue is the human review act
  (GEN-P0-01/GEN-P0-14).
- **"46 without recorded implementation references" is confirmed** — the literal string `NONE RECORDED`
  occurs 46 times, independently corroborated by `M3_referenced = 67` over 113 rows.
- **Reverse traceability is partly owned, not absent.** The estate's own claim "no ZRS-* Master SRS
  references in ZARC or Studio" is true at the promoted tips, and a live lane is writing it now: Studio
  PR #1100 `genesis/studio-report-trace-2026-12-31` adds `master.related` rows at
  `studio/ecu-replacement.mjs:116-123` carrying eight `ZRS-*` IDs with `scope` and `relation`, two of them
  asserted in `tests/ecu-replacement.test.mjs:190-191`. Those IDs were validated against the authority
  rather than trusted: all eight occur 6–9 times in `zarc-master-srs origin/pre-main`, with a deliberately
  invented control ID returning 0 hits in the same block. GEN-P0-03 therefore has an owner and a slice, and
  no cross-repository gate yet keeps such citations honest.
- Forward references **do** resolve: 15 unique `REPO@sha:path` triples covering 84 requirement-refs —
  15/15 commits exist, are ancestors of their repository's `pre-main`, and the path resolves at both the pin
  and the tip. Two weaknesses are concentration (35 refs on one ZARC test path, 26 on one Studio path) and
  that every pinned revision is a **pre-Genesis baseline**, so the pins now trail the promoted tips by
  9–13 commits each.

## C-8 — Corrections to this pass's own acts

Self-disclosed, because a record that only corrects others is not a record:

1. The promotion timestamps I first wrote (01:42:46Z / 01:43:10Z / 01:43:10Z / 01:45:07Z) came from
   `date -u` in the tool block around each REST call and differ from the API's `merged_at` by **2–3
   seconds** (01:42:44Z / 01:43:03Z / 01:43:07Z / 01:43:10Z / 01:45:09Z). The API values are authoritative
   and are used above.
2. `zarc-master-srs` PR #7's merge body as posted reads `measured 2026-12-31T01:45:07ZZ` — a duplicated
   `Z` from `${d}Z` where `d` already ended in `Z`. History is not rewritable; remediated by a dated
   comment on that PR.
3. My first merge attempt used `gh pr merge`, which printed nothing while returning a non-null
   `merge_commit_sha` on an **open** PR — for an open PR that field is GitHub's test-merge *preview*, not a
   merge. Had I read that as success I would have recorded a merge that did not happen. All five
   subsequent merges used `PUT /pulls/N/merge` and every verdict came from a read-back of `state`,
   `merged_at`, the new `main` sha and `merge^{tree}`.
4. The L9 `pending_promotion_carry_prediction_0147Z` block is labelled as measured at 01:47Z, i.e. **after**
   all five merges had landed (last 01:45:09Z), yet frames them as "pending" and "if the owner merges now".
   Its measurements — protection, `merge-tree` identity — remain valid and are the reason the carry proofs
   here were cheap to confirm; only its framing expired on arrival. Recorded as a timing observation, not a
   defect claim: its `mergeable=UNKNOWN` reads are consistent with a pre-merge sample, and an `UNKNOWN`
   after a base move is a transient recompute, never a conflict finding.

## C-9 — The assertion count three records pin as "36" is now 60

Left verbatim where they were written, corrected here:

| Recorded in | Recorded value | Measured now |
|---|---|---|
| `ecosystem-release-manifest-method.md:86` | "does not evaluate the 36 assertions" | 60 |
| `final-report-2026-12-31.md:236` | "the 36-assertion evaluation against real git objects" | 60 |
| `gap-reevaluation-2026-12-31.md:98,100` | "the 36-assertion evaluation", "the register grew 28 → 30 → 33 → 36" | 28 → 30 → 33 → 36 → **60** |

Re-measure with `python -c "import json;print(len(json.load(open('genesis/ecosystem-release-manifest.json',encoding='utf-8'))['checkable_assertions']))"`,
or simply read the checker's own footer: `… — 60 pass, 0 fail, 0 skip of 60` at this revision. The +24 rows are
the five promoted `main` tips (commit resolution, candidate-ancestry carry proofs, old-trunk ancestry), the two
version blobs and their `6.0.0` substrings, the OAIF/`.github` tracked-path floors, the OAIF `VERSION` re-pin to
`cb0761963682`, and three rows that machine-check the release act's preconditions (both version-authority files
and the renode bound, all read at the promoted tips). The `.github` inventory step pins no numeric count, which
is why the register can grow without a CI edit — the same property the earlier growth relied on.

## C-10 — Two statements in this file were overtaken by the release act of 03:46Z (2026-12-31)

This file is the record of the promotion pass at ~01:48Z and its text is left verbatim. Two of its claims
stopped being remote facts about two hours later, and they are corrected here rather than edited in place:

| Where | As written at 01:48Z | Measured at 04:10Z |
|---|---|---|
| "What this pass did not change", bullet 1 | "No `v6.0.1` tag or release exists for either." | **True of that pass, superseded as a remote fact.** `v6.0.1` exists in ZARC-Studio: tag object `42ddff0cd371…` peeling to `cf276dbdf77e…` (the `main` tip) and Release `504873349` with 9 assets, `published_at 2026-12-31T03:46:06Z`. **ZARC still has neither** — its namespace is still `v1.0.0` + `v6.0.0`. |
| "What this pass did not change", bullet "No GitHub Release published, edited or re-uploaded" | correct for the promotion pass | **Superseded for Studio.** A Release was created at 03:46Z by the directed release act; nothing was edited or re-uploaded, and `v1.0.0`/`v6.0.0` and their assets are untouched. |

Also carried by the same act: the assertion register grew **60 → 65** with five rows that machine-check the
Studio publication (tag peel, tag-target commit resolution, the register blob identity, the `"tag": "v6.0.1"`
row in that register, and `package.json` declaring `6.0.1` at the tagged tree). Re-measure with
`node genesis/compare-reference.mjs --check-manifest genesis/ecosystem-release-manifest.json <dir-with-the-checkouts>`
→ `65 pass, 0 fail, 0 skip of 65` at this revision. The count is deliberately not pinned in CI: the inventory
step asserts structure (`components.length === 6`, non-empty `kind` on every row), not a number — which is why
28 → 30 → 33 → 36 → 60 → 65 needed no workflow edit.

The full measurement, the asset provenance, the tree-identity carry proofs and the ZARC wait condition are in
[publication-act-2026-12-31.md](publication-act-2026-12-31.md), and the machine rows are
`publication_act_2026_12_31T0410Z`, `publication_disposition_2026_12_31T0410Z` and the two component
`publication_2026_12_31T0410Z` blocks in `ecosystem-release-manifest.json`. `publication_disposition` itself
stays **NOT_AUTHORIZED** for the ecosystem; C-6's diagnosis also stands as written for ZARC, whose gap is now
only the missing tag and verdict, the version string having moved to `6.0.1` via PR #1916.

## What this pass did not change

- No tag created or moved. ZARC `v6.0.0` still peels to `53480e6b13da`, `v1.0.0` to `30db685b5337`; Studio
  `v6.0.0` to `7df5df3ff32f`, `v1.0.0` to `ff791807d560`. No `v6.0.1` tag or release exists for either.
- No GitHub Release published, edited or re-uploaded; `OAIF-6.0.1.zip` and its sidecar are byte-identical,
  as is the dated bundle-completeness notice on release `501442517`.
- No OAIF Pages surface republished; the misrepresenting 4.0.0-era build still 404s.
- No review, approval, signature or acceptance recorded or fabricated. Four merges went past a review or
  status requirement and are labelled BYPASSED, which is the opposite of satisfied.
- No Section 30 baseline state changed in any repository.
- `publication_disposition` remains **NOT_AUTHORIZED**: H1 authorizes two conditioned component Releases and
  nothing else. Promoting source onto `main` is an integration act, not a publication.

## Provenance

Provenance: DELEGATED_AGENT_GENESIS_PROMOTION_2026-12-31. Review status NOT_RECORDED — an agent measurement
is not an independent human review and cannot satisfy a human review requirement. Owner decision H1 is
transcribed from that owner's selection in the promotion session and has **no repo-committed
human-authored authorization artifact** at any revision measured here; that weaker provenance is stated in
`human_authorization_references` rather than papered over. No tag, release, approval, sign-off,
qualification or publication was created, altered, restored or implied by these corrections, and no
superseded value was deleted.

## C-11 — The ZARC half of the release act executed at 04:41Z (2026-12-31)

C-10's table carried "**ZARC still has neither** — its namespace is still `v1.0.0` + `v6.0.0`" as a live
remote fact measured at 04:10Z. Twenty-nine minutes later the owner's own wait condition was met and the
act executed, so that clause is now historical too:

| Where | As written at 04:10Z | Measured at 04:41–04:56Z |
|---|---|---|
| C-10 table, "ZARC still has neither" | the namespace is `v1.0.0` + `v6.0.0` only | **Superseded.** The annotated tag `v6.0.1` (object `5fba3ac02ccb…`, tagger `ZARC Labs Agent`) peels to `cff09ef6ea69…` and GitHub Release [`v6.0.1`](https://github.com/zarc-labs/ZARC/releases/tag/v6.0.1) (id `504915331`, `published_at 2026-12-31T04:41:18Z`, `draft=false`, `prerelease=false`) carries 8 CI-produced assets. |
| C-10, "whose gap is now only the missing tag and verdict" | the verdict is pending at the intended tag target | **Closed.** The verdict arrived: consolidated run [`52892952883`](https://github.com/zarc-labs/ZARC/actions/runs/52892952883) attempt 2 `completed`/`success` at exactly `cff09ef6ea69` — 96 jobs success, 1 designed skip (`verify-distribution-packaging / Build the local lab image and smoke-run its entrypoint`, gated by `needs.container-scope.outputs.build == 'true'`), 0 failed. Attempt 1's sole red was `native-review / Zephyr native simulator runtime fixtures`, an `apt-get` killed twice at `apt-run.sh`'s per-attempt 240 s ceiling by an `azure.archive.ubuntu.com` mirror stall — attributed runner-local and re-dispatched at the same SHA with `rerun --failed`; the pinned ceiling was not raised. |
| C-6 ordered act list, step 3 (records flip) | pending | **Done.** `PRD-059-version-tag-gap` retired into `deviations_retired_2026-12-31` and four dated prose corrections landed as ZARC PRs #1922 → `pre-main 43d911b5` and #1923 → `main cae6e5f5`, tree `ca0e625b…` identical on the tested head, `pre-main` and `main` — no third tree at either merge; `reviews` = 0 at both, a bypass recorded as one. The register re-publish is the final records commit (3,392 files, TREE-bound); local gates Ran 97 tests, OK. |

The assertion register grew **65 → 70** with five ZARC rows (tag peel, records-tip resolution, `pyproject.toml`
declaring `6.0.1` at the tagged tree, the `v6_0_1_publication` block existing at the records tip, and the
CHANGELOG's dated publication paragraph). Re-measure with
`node genesis/compare-reference.mjs --check-manifest genesis/ecosystem-release-manifest.json <dir-with-the-checkouts>`
→ `70 pass, 0 fail, 0 skip of 70` at this revision. The same machine rows as C-10 plus
`publication_2026_12_31T0441Z` (ZARC component), `zarc_resolution_2026_12_31T0441Z` /
`studio_promoted_tip_2026_12_31T0422Z` (inside `publication_act_2026_12_31T0410Z`) and
`publication_disposition_2026_12_31T0500Z` carry the values. **`publication_disposition` still stays
NOT_AUTHORIZED for the ecosystem** — two component Releases do not authorize one.

Studio side-note, same window: the push-triggered consolidated run at Studio's promoted tip settled
`completed`/`success` — run [`52899460549`](https://github.com/zarc-labs/ZARC-Studio/actions/runs/52899460549),
35 jobs success at exactly `c8c1e1275ae2`, portal publish leg succeeded, served page digest equal to
`public-site/index.html` at that tip — so the "monitored and cited to its own conclusion" sentence in the
publication act is now a settled measurement, recorded in
`publication_act_2026_12_31T0410Z.studio_promoted_tip_2026_12_31T0422Z`.

Provenance: DELEGATED_AGENT_GENESIS_RELEASE_PREP_2026-12-31. Review status NOT_RECORDED — an agent
measurement is not an independent human review and cannot satisfy a human review requirement. No superseded
value was deleted; the originals above stay verbatim.
