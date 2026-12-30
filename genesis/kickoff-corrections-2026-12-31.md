# Dated corrections to the 2026-12-30 Genesis kickoff record

Corrects specific values in [README.md](README.md) and [candidate-manifest.json](candidate-manifest.json)
that were accurate when written and are wrong, or dangerously imprecise, at the 2026-12-31 revisions.
The originals are **not edited in place** — a dated observation rewritten to look current destroys the
record of what was true when it was written, which is the failure mode the rest of this repository's
correction history exists to avoid.

Authoritative current values: [ecosystem-release-manifest.json](ecosystem-release-manifest.json),
checkable with `node genesis/compare-reference.mjs --check-manifest genesis/ecosystem-release-manifest.json <roots>`.

Measured 2026-12-30T23:57Z → 2026-12-31T00:20Z by lane L9-dotgithub. Internal engineering review only.

## C-1 — ZARC's requirements baseline is a draft identity, not `3.0.0`

| | |
|---|---|
| Recorded in | `genesis/README.md:27` "Software 6.0.0, requirements 3.0.0"; `genesis/candidate-manifest.json:64` `"requirements_baseline": "3.0.0"` |
| Measured | ZARC `8d338adcf7f5ab280606e9b66bc56d25439cbeff`, `docs/architecture/27-readiness.md:69` |
| Actual text | "The architecture baseline remains `3.0.0-draft.1`." — the same line reads "The draft merge is not approval and must not be cited as evidence of approval." |
| Why it matters | This is the one correction on this list that changes a **conclusion**, not a number. Stripping `-draft.1` yields a string that reads as an approved requirements baseline, in the exact circumstance the source sentence forbids. A gate table, a maturity level or a sponsor document built on `3.0.0` inherits an approval that does not exist. |
| Corrected value | `3.0.0-draft.1`, recorded as a draft, with `approved: false` |

## C-2 — `pre-main` is no longer absent in three repositories

`genesis/README.md:11,13,16` records "Pre-main at kickoff: Absent" for `zarc-master-srs`,
`OAIF-verification` and `.github`. Measured `git ls-remote refs/heads/pre-main`:

| Repository | Kickoff record | pre-main at 2026-12-31 |
|---|---|---|
| zarc-master-srs | Absent | `b59af9fee9b2f56902b89a99fe615b8857052d4a` |
| OAIF-verification | Absent | `57d9a5b7ed79c84a6f92f178fbe8c1d0b9369efb` |
| .github | Absent | `ebf33f58f070008b6a4445416e33d9193f5dbb47` |

The kickoff statement was true of the 2026-12-30T22:52Z state. What the register did not carry forward
is the consequence: those three branches exist but have **never had a workflow run** (see C-4). A branch
that exists without a CI path is a new hazard, not a resolved one, and "Absent" reads as though the
surface were missing rather than unguarded.

## C-3 — the OAIF kickoff pre-main value advanced

`genesis/README.md:12` records OAIF pre-main `c0e5b33c0674079033111b6f750278abc8e0a7d9`;
`candidate-manifest.json:30` uses `9d48210b6fa6d75092d448657a5715a930abe3d0` as the candidate. Both were
correct at their respective readings and `9d48210b` is the current tip. `c0e5b33c` still has green
`Push on pre-main` and `Edition 6 contract checks` records; it is history, not a live value.

## C-4 — the pre-main CI gap is three repositories, not two

The shared campaign brief records the gap as "verifier and srs `pre-main` has no CI path". Measured with
`gh api "repos/zarc-labs/<repo>/actions/runs?branch=pre-main&per_page=1" --jq .total_count`:

| Repository | Runs ever recorded on pre-main |
|---|---|
| zarc-master-srs | **0** |
| OAIF-verification | **0** |
| .github | **0** |
| OAIF | 595 |
| ZARC | 1094 |
| ZARC-Studio | 682 |

`.github` is benign and self-explaining: `security-citation-integrity.yml` is filtered to five paths, so
`genesis/` and `README.md` changes are out of its scope by design. **srs and OAIF-verification are the
real finding**, and it is wider than "no trigger on pre-main" — it means the two repositories carrying
the requirements baseline and the verifier identity have zero hosted machine evidence anywhere on the
integration branch Genesis is being assembled on. Not this lane's file to fix; escalated to the
coordinator.

## C-5 — ZARC and Studio: the tag advanced, the release did not

`genesis/README.md` describes ZARC and Studio by declared version 6.0.0. True and incomplete. Measured:

- ZARC: tags `v1.0.0` (peels `30db685b…`) and `v6.0.0` (tag object `d165d12e…`, peels `53480e6b…`,
  dated 2026-12-29). **One release: `v1.0.0`**, published 2026-12-18T23:51:49Z, 8 assets, all
  `1.0.0`-versioned.
- ZARC-Studio: tags `v1.0.0` (peels `ff791807…`) and `v6.0.0` (peels `7df5df3f…`, dated 2026-12-29).
  **One release: `v1.0.0`**, published 2026-12-18T19:50:15Z, 8 assets.
- Therefore: **no artifact in the estate installs ZARC 6.0.0 or Studio 6.0.0.** Anyone following
  "latest release" gets 1.0.0. This is a declared-vs-published split, and it is the load-bearing fact
  behind the distribution and installation gate verdicts.

## C-6 — OAIF has a fourth tag with no release, and a release with no assets

`candidate-manifest.json` records OAIF `declared_version: 6.0.1`. The full measured census is: tags
`v4.0.0`, `v5.0.0`, `v6.0.0`, `v6.0.1` — **all four lightweight** (no peeled `^{}` line;
`GET git/ref/tags/v6.0.1` reports `object.type = "commit"`) — against releases `v6.0.1`, `v6.0.0`,
`v4.0.0`. Consequences nobody had written down: **`v5.0.0` is tagged and never released**, and the
`v4.0.0` release carries **0 assets**. A "has published releases" claim is therefore true of OAIF only
with those two caveats attached.

## C-7 — the release-subject lag, stated as a number for the first time

`git rev-list --count 1114e5a2..1a04f4a1` → **33**. The published OAIF subject is 33 commits behind
`main`, is an ancestor of `main`, and its 2 assets were built from it rather than from the tip. The
kickoff register describes OAIF's "release 6.0.1" without a lag figure, which lets a reader assume the
release tracks the tip. It does not, and for a manifest that must name *exact source revisions* the
difference between "released" and "tip" is the whole content of the field.

## C-8 — the verifier has no version identity at all

`candidate-manifest.json:48` sets OAIF-verification `"declared_version": null`, which is honest, and
nothing anywhere states what replaces it. Measured at `57d9a5b7ed79`: **no `package.json` exists**
(`git rev-parse <rev>:package.json` fails); root entries are `.github LICENSE NOTICE README.md archive
candidate edition5 edition6 overlay release-evidence source-lock.json stage.py`. Its only machine-
readable identity is `source-lock.json`, which declares
`repository: zarc-labs/OAIF`, `origin_revision: 375c31866d393bcd2ff56307db25efa4daa2400f`, and a scope
string that says outright: "Historical reference implementation … Not a qualification decision or
separate independent implementation."

That locked revision is **260 commits behind OAIF `main`** (`git rev-list --count 375c3186..1a04f4a1`)
and dated 2026-12-25T22:41Z — before the `v6.0.0` tag existed. So the verifier's own lock does **not**
pair it with the OAIF release Genesis would ship. The compatible-verifier identity in the manifest is
therefore expressed as a revision, and the pairing is recorded as `DECLARED`, not `MEASURED_MATCH`.

## C-9 — Studio's published platform declaration contradicts "supported platforms"

Not a correction to a wrong value but to a missing one. Nothing in the kickoff record states which
platforms are supported. The estate already answers this, in a file it publishes as a release asset:
`platform-support-declaration.json` (Studio `v1.0.0`, 2468 B,
`sha256:075c9f545dbcac55461d298af4a5b9f1be223b4940103e57d49cd3da119e1a9e`) — read from the release, not
the tree: only **`linux-x64` is `VERIFIED`**; `windows-x64`, `windows-arm64`, `linux-arm64`,
`macos-x64`, `macos-arm64` are **`PENDING` with `"evidence": []`** and the note "Nothing has been run or
verified here; do not treat as supported." Even the verified row notes "Installation, signing, upgrade
and qualification remain unassessed," and the document's `refusal` field states "no target is QUALIFIED
by this document. Architecture-level portability is never offered as evidence."

A Genesis manifest that filled `supported_platforms` from `package.json` or from CI matrix names would
contradict the organization's own published declaration. `qualified: []` is the measured answer.

## C-10 — tracked-file count depends on which branch you count

The campaign brief records `.github` at **13 tracked files**; this lane's BASE (`origin/pre-main`)
carries **17** (`git ls-tree -r --name-only <rev> | wc -l`). The delta is `genesis/` — the four kickoff
files, which exist on `pre-main` and **not** on `main`. Both numbers are right about different
revisions. Recorded here because a manifest that cites one without saying which is unfalsifiable.
The `tracked_file_count_at_least` assertion pins it explicitly.

## C-11 — the carried release-manifest divergence is still open

`reference-source-comparison.json` recorded `edition6/release.json` as `DIFFERENT` from a 2026-12-30
reading and noted the reconciliation as outstanding. Re-derived 2026-12-31 by this lane with
`git rev-parse <rev>:<path>`: OAIF `8e0c4abc0b44d393b207f27a78cd4c839e6d3bdf` vs ZARC
`3869a4c4eac2d2e740e708253474c2d08832a4e4` — **still different**, at the current tips, and the Studio
embedded copy reconstructs to ZARC's divergent variant, not to OAIF's. The kickoff README's phrase "must
also be reconciled" is now a measured two-day-old open divergence rather than a pending task. It is the
reason the compatibility gate cannot be anything but INCOMPLETE.

## Provenance

Provenance: DELEGATED_AGENT_GENESIS_L9_DOTGITHUB_2026-12-31. Review status NOT_RECORDED; an agent
measurement is not an independent human review and cannot satisfy a human review requirement. No tag,
release, approval, sign-off, qualification or publication was created, altered, restored or implied by
these corrections. No kickoff value was deleted; each superseded figure stays where it was written.
