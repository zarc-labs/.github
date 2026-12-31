# Genesis §12 — one executed cross-repository demonstration

Measured and executed **2026-12-31T00:34–00:40Z**. This is a *performed* run, not a plan; the machine-readable
result of the ZARC↔OAIF↔verifier legs is committed at
[evidence/oaif6-genesis-campaign-2026-12-31.json](evidence/oaif6-genesis-campaign-2026-12-31.json)
(20,348 bytes as committed, `sha256 b38830f9e9f1a5a483dd8019fa56e37a4cfda11a7c473fa017f21a3c45141ec9`).

The digest is quoted for the **committed** bytes, not for the first file my shell produced. The raw stdout capture on
this Windows host was 20,950 bytes / `6280f5bc8f213f2bffcebfa0102ffee2e330c9b0aed2bf29f992a9c64aa46996`, because
Python's text-mode `print` emitted CRLF on Windows and this repository's `.gitattributes:2` (`* text=auto eol=lf`)
normalises them to LF on commit — which silently changes any digest taken before staging. The LF form is what the
same command produces on `ubuntu-24.04`, so it is the portable identity and the working copy has been normalised to
match it. Anyone re-hashing this artifact should expect `b38830f9…`.

> **Correction, 2026-12-31T00:50Z.** An earlier version of this line read "measured and executed
> 2026-12-31T00:58–01:05Z", which was later than the moment of writing: this host is `+0100`, and the stamps were
> taken from local-clock arithmetic rather than from `date -u`. The window above is bounded by server- and
> filesystem-side evidence, not by recollection: the campaign artifact's own mtime is `2026-12-31 01:40:02 +0100`
> (= 00:40:02Z), commit `72aaf88` ("record the executed §12 cross-repository run") is `2026-12-31T01:39:44+01:00`
> (= 00:39:44Z) and `2b500ec` ("cite the committed digest") is `00:40:21Z`. The commands were therefore run between
> the §20 retraction commit at 00:33:39Z and the artifact at 00:40:02Z. No measured value in this document changes;
> only the label on when it was measured did. The same forward-rounding affected three gate-row update stamps and
> four times in [issue-dispositions-2026-12-31.md](issue-dispositions-2026-12-31.md); both are corrected in place,
> and the API `created_at` values quoted there are server-authoritative.

## Revision set the demonstration binds

| repository | `main` | `pre-main` (Genesis candidate) | revision used by this run |
|---|---|---|---|
| OAIF | `1a04f4a1c65047a312e090398404244fdf13baf9` | `1ed6caec127aca21dd067b72f6b59b539bdf06ff` | **`154a7585881b06a0e45547a9b7536eec277e62d3`** (ZARC's pin) |
| OAIF-verification | `3a569a77a05c31f4b78464d01b016cb32fe31c23` | `97aeb11c7831…` | **`e3abfa19259351655c8884bd89a5faec5eea93ac`** (ZARC's pin) |
| ZARC | `9144e01c9628f38a42fcc83344a6c36887ae826a` | `9ca24174634273b834cedcc80b5ae5afad784e16` | candidate worktree at `9ca241746342` |
| ZARC-Studio | `648f671a005265bd51a17b5a1397ea41e54b4360` | `c5dd1ac3c3f738c152055a7e43ab39dfe7e70659` | CI legs at `648f671a0052` |
| zarc-master-srs | `ef6cad19c9208d24748ed598e08681115f039dc4` | `58d7211f4fac…` | register read at `HEAD` of the candidate lane |
| .github | `e8e16b5ffcbead85b5fb1e5116259d5cf912aefe` | `cdb34e3…` | this commit |

**The pinned revisions are strict ancestors, not tips, and the distance is the finding.** ZARC's
`src/engineering/integration/oaif/edition6_candidate.py:32-35` pins OAIF `154a7585881b` (tree
`6b3383249af0`, verified identical by `git rev-parse 154a7585881b^{tree}`) — **38 commits behind `main`, 49 behind
`pre-main`, 0 ahead** — and verifier `e3abfa192593` — **28 behind `main`**. Both pins are correct and both are stale.
Gate 5 previously recorded "the only pairing records are declared pins"; after this run the accurate statement is
*narrower*: there is now one executed pairing at those pins that passes, and the gap between the pins and the
candidates is 38/28 commits.

## Leg 1 — OAIF contract → verifier admission → ZARC execution (executed on this host)

Commands, run verbatim:

```bash
git -C OAIF            worktree add -f --detach tmp/demo-oaif     154a7585881b06a0e45547a9b7536eec277e62d3
git -C OAIF-verification worktree add -f --detach tmp/demo-verifier e3abfa19259351655c8884bd89a5faec5eea93ac
python -m venv tmp/demo-venv
tmp/demo-venv/Scripts/python.exe -m pip install -r tmp/demo-verifier/edition6/requirements.txt
cd ZARC && PYTHONPATH=src python -B simulation/oaif6_genesis_main.py \
  --specification-dir tmp/demo-oaif/edition6 --verifier-dir tmp/demo-verifier/edition6 \
  --interpreter tmp/demo-venv/Scripts/python.exe          # exit code 0, 1.56 s
```

Before running it, CI's own dependency assertion was reproduced: `sha256sum -c` on
`demo-verifier/edition6/requirements.txt` against the digest pinned in
`verify-priority-batch.yml:352` → **OK**, and the venv resolved `jsonschema 4.23.0`, `rfc8785 0.1.4` exactly. The
worker is spawned with `-I -B` (`edition6_candidate.py:422`), i.e. isolated mode, so it cannot see user-site
packages — my first attempt failed with `VERIFIER_DEPENDENCY_UNAVAILABLE` for exactly that reason, which is the
guard working as designed rather than a defect.

Result, from the committed JSON:

| field | value |
|---|---|
| `status` | **`HOST_REFERENCE_PASS`** |
| `scope` | `SYNTHETIC_HOST_REFERENCE_WITH_ACTUAL_LOCAL_SOCKETS` |
| `admission.format` / `contract_id` / `contract_version` | `oaif/6.0.0` / `org.example.genesis.zonal` / `1.0.0` |
| `bundle_digest` / `contract_digest` / `source_digest` | `sha256:fb85bfa3…f298b6` / `sha256:b490a09b…73434f` / `sha256:dac1e2f2…4b5dc6` |
| contract members / node inventory | 21 members; nodes `cabin, central, front-left, front-right, rear-left, rear-right` |
| `timing_boundary.bounds_source` | `DERIVED_FROM_VENDORED_SCHEMA`, ceiling `9007199254740991` |
| `authority` | `normative_admission: NOT_APPROVED`, `release_authorization: NOT_GRANTED`, `independent_review: NOT_RUN`, `rights_clearance: NOT_RECORDED`, `consumer_cutover: NOT_AUTHORIZED` |
| every sub-record | `acceptance: NOT RUN`; top level `native_ecu_execution: NOT RUN`, `physical_timing: NOT ASSERTED` |

The `authority` block is the point of the exercise: the campaign passes as a host reference and *simultaneously*
declares that nothing about it is an admission, an authorization, a review, a rights clearance or an acceptance.
`limitations` says so in words: "Pinned upstream declaration admission, not independent conformance." and "No
native binding, transport, deployment or provider authentication."

## Leg 2 — verifier suite at the corrected tip (CI evidence)

`OAIF external reference verification` run **`52869338073`** at `97aeb11c7831` = **completed/success**, four legs:
`Locked predecessor reference exercise`, `OAIF 6 main integration and Genesis contract`,
`Pinned OAIF 5 checker regression suite`, `Pinned OAIF 4 representation peer`. The Genesis leg checks out OAIF
`refs/heads/main` beside the verifier and asserts `matched == count`, a green `CURRENT_SPEC` leg, and that the
report names both revisions it was given.

## Leg 3 — Studio visualisation (CI evidence, not this host)

`Consolidated main verification` run **`52846794524`** at Studio `648f671a0052` = **completed/success**. The ZARC side
of the same pairing executed in run `52847353103`: `verify-studio-journeys / desktop-browser`, `/ legacy-browser`,
`/ synchronized / clock`, `/ native / host`, `/ native / exchange`, `verify-studio-integration / regression`,
`verify-studio-recordings / {desktop, mdf-peer, synthetic-soak}`, `verify-studio-paired-native / studio-native` —
all **success**. This leg is *not* reproduced on this host: no chromium/Playwright is available here, so a local
`demo-*-headless.mjs` run would either fail or silently measure nothing. Claiming it from CI job records is the
honest route, and that is what this row is.

## Leg 4 — the srs requirement leg does not close, and here is the measurement

`zarc-master-srs` `registers/master.csv` holds **1,183** requirement rows (ids shaped `ZRS-*`, columns `ID, Domain,
Part, Title, Requirement, Rationale, Acceptance, Verification_Method, …`), and
`registers/genesis-allocation-matrix.csv` holds **113** rows (`107 genesis-mandatory`, `6 genesis-optional`) of which
**65 name a responsible repository** (`ZARC` 25, `ZARC-Studio` 19, `zarc-master-srs` 7, `ZARC, ZARC-Studio` 3,
`.github, ZARC-Studio` 3) and **48 are `UNASSIGNED`**.

The link the demonstration needs, however, is absent in both implementation repositories:

- `git grep -l 'ZRS-' origin/pre-main` → **0 files** in ZARC and **0 files** in ZARC-Studio.
- Control, same command shape in the same repository: `git grep -l 'ZARC-' origin/pre-main` in Studio → **264 files**.
  The negative is therefore specific, not a broken probe.

So requirement→code traceability runs **one way only today**: srs cites implementation identifiers (41 files mention
`ZARC-`, 34 mention `ZARC-Studio`), while neither implementation repo cites a `ZRS-` identifier. The five-leg chain
`srs requirement → OAIF contract → verifier result → ZARC evidence → Studio visualisation` is therefore executed for
legs 2–5 and **broken at leg 1→2 by measurement, not by omission in this document**. Closing it means adding real
`ZRS-` citations beside the implementation evidence that satisfies them — engineering work against the 48 unassigned
rows first — and inventing the mapping would be exactly the fabrication the directive forbids.

## What this demonstration establishes, and what it does not

Establishes: one reproducible, digest-pinned, cross-repository run in which a pinned OAIF Edition 6 declaration is
admitted through the pinned reference verifier and then executed by ZARC's Genesis host reference, with the
contract's timing law actually evaluated against the vendored schema ceiling, and with Studio's browser/native
journey legs green at the candidate tips in CI.

Does **not** establish: native ECU execution, physical timing, third-party transport qualification, hardware
operation, independent review, normative admission, rights clearance, release authorization, or product acceptance —
each of which the artifact itself marks `NOT RUN` / `NOT_APPROVED` / `NOT_GRANTED` / `NOT_RECORDED` /
`NOT_AUTHORIZED`. The pins lag their repositories by 38 (OAIF) and 28 (verifier) commits, and the srs identifier
does not appear in either implementation repository.
