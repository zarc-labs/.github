# Security policy (zarc-labs organization)

This repository is the organization profile. It documents where to report security concerns for each ZARC Labs repository. There is no organization-wide triage team, SLA, or staffed monitoring, and the measurable form of that sentence — re-read 2026-12-21 at 22:21Z — is: the organization has one member and one team holding one member (`gh api orgs/zarc-labs/members --jq length` and `gh api orgs/zarc-labs/teams/maintainers/members --jq length`, both `1`, as recorded in [CONTRIBUTING.md](CONTRIBUTING.md)); this repository has no `CODEOWNERS` (HTTP 404 from `gh api repos/zarc-labs/.github/contents/CODEOWNERS`) and no rulesets (`gh api repos/zarc-labs/.github/rulesets` returns `[]`); and `gh api repos/zarc-labs/.github/branches/main/protection` reports `required_status_checks.contexts` empty. A report filed against this repository therefore has no queue, rota, or automated route behind it and reaches the repository administrators — the same audience measured for conduct reports at [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) lines 47-59.

**The clause that used to close this paragraph is withdrawn rather than reworded.** It read: "the owner currently reviews reports on a best-effort basis." Nothing can falsify a best-effort claim: any outcome — silence, a same-hour reply, a reply six months later — satisfies it, so it was assurance language doing no work. What is true and checkable is the absence recorded above, plus this: **no artifact in this repository or on the platform attests that any security or conduct report was ever read, and no acknowledgement target is published for reports filed here.** A reader can falsify that by producing such an artifact (a triage log, an advisory record, a published target); none existed at the revision measured.

## Reporting a vulnerability

Do not open a public issue for a suspected vulnerability. Use the reporting route documented for the affected repository:

| Repository | Reporting route |
| --- | --- |
| [ZARC](https://github.com/zarc-labs/ZARC) | [GitHub private vulnerability reporting](https://github.com/zarc-labs/ZARC/security/advisories/new), which is the route [ZARC/SECURITY.md](https://github.com/zarc-labs/ZARC/blob/main/SECURITY.md) `:3` itself names (blob `0d1e7390c36ccee1c6c8e30964174ad7106560fa` at `main` `5bb8aab0c5f5f17c10d768faec03ca9a0db5c258` — which was a read target and is **no longer the tip**: re-read 2026-12-25T07:12Z in the wave-8 pass with `git ls-remote --heads https://github.com/zarc-labs/ZARC refs/heads/main` ZARC `main` is `13d08877362038751c19d36312524d0fb9ac77a5`, and `gh api repos/zarc-labs/ZARC/contents/SECURITY.md?ref=main --jq '{sha,size}'` at that tip still returns `0d1e7390c36ccee1c6c8e30964174ad7106560fa`/3262, so the branch moved and this row's cited blob did not; re-read 2026-12-24 and again 2026-12-25, where `git rev-parse HEAD:SECURITY.md` at that tip and `gh api repos/zarc-labs/ZARC/contents/SECURITY.md?ref=main` both return the same digest, and `:3` does name that route). Enablement measured 2026-12-24 and 2026-12-25 with `gh api repos/zarc-labs/ZARC/private-vulnerability-reporting --jq .enabled` → `true` on both reads; re-run it before relying on the route, because it is a platform setting and not a property of the bytes in that file. Include the affected commit, scope, and sanitized reproduction information. |
| [ZARC-Studio](https://github.com/zarc-labs/ZARC-Studio) | [GitHub private vulnerability reporting](https://github.com/zarc-labs/ZARC-Studio/security/advisories/new) — measured `true` 2026-12-24 and re-measured `true` 2026-12-25 with the same command, and the route ZARC-Studio's own file publishes at the live tip (`:15-17` of blob `17ee7156…`), so org row and repository row now agree for this repository. **The deferral this row used to publish is withdrawn.** It read "As documented in ZARC-Studio/SECURITY.md (including the contact address published there)". That address was `security@zarc-labs.org`, and the 2026-12-24 pass cited it at `:15` of blob `0ed4b86024e2fc6f4a914c272f674eabc8082b13` "at `main`" ([ZARC-Studio/SECURITY.md](https://github.com/zarc-labs/ZARC-Studio/blob/main/SECURITY.md)). **That citation is itself now stale — the same defect class this row objects to — so it is corrected here rather than left to decay.** Re-read 2026-12-25 with `gh api repos/zarc-labs/ZARC-Studio/contents/SECURITY.md?ref=main --jq '{sha,size}'`, the live Studio `main` is `fd5344dfb916f3831a73af90533fa5411f4d04de` (`git ls-remote --heads https://github.com/zarc-labs/ZARC-Studio refs/heads/main`) and its `SECURITY.md` is blob `17ee715667d80f86b654d7a3fab242c633158445` (3026 bytes) — **and that tip label decayed the way every other tip label in this file decays**: re-read 2026-12-25T07:12Z in the wave-8 pass with the same two commands, Studio `main` is `ac11ad22c35988fc82854969e57e637840e976ec` while `SECURITY.md` at that tip is still `17ee715667d80f86b654d7a3fab242c633158445` (3026 bytes), so the route this row names — not the branch SHA quoted above it — is what a reporter should rely on, landed by Studio commit `54d0dfa9714883b24dfa772be878964a85f49b94` — "fix(security): route Studio intake to measured GitHub PVR, drop dead mailbox [PRD-006]", authored 2026-12-24T18:08Z, verified as an ancestor of the live `main` above with `git merge-base --is-ancestor`. In that live blob `:15` routes to private vulnerability reporting; the mailbox string survives only at `:37`, inside the sentence stating that it "was never registered, so mail to it was undeliverable", and the acknowledgment commitment this row's scope note cites is at `:43` rather than `:21`. The domain that address sits on has no mail route: `nslookup -type=MX zarc-labs.org 8.8.8.8` and `nslookup zarc-labs.org 8.8.8.8` both return **Non-existent domain** (measured 2026-12-24, and re-measured 2026-12-25 with the same two commands, both still returning **Non-existent domain**; control `nslookup -type=MX github.io 8.8.8.8` returns an SOA, so the resolver path works and the NXDOMAIN is about the name, not the query). A deferral to an address with no DNS route is not a reporting channel, so this row names the measured channel instead and **quotes** the mailbox rather than adopting it. The Studio-file limb of that repair has since landed upstream (`54d0dfa9`, cited above), which this repository did not and cannot do from here; provisioning `zarc-labs.org` remains an owner act tracked outside this repository, and no substitute address is invented here. |
| [OAIF](https://github.com/zarc-labs/OAIF) | [GitHub private vulnerability reporting](https://github.com/zarc-labs/OAIF/security/advisories/new). [OAIF/SECURITY.md](https://github.com/zarc-labs/OAIF/blob/main/SECURITY.md) (blob `d2026628d4986c4e160b4463557b3cb492f6ea03`, 8695 bytes, at `main` `9cc979659c377c3f7d3b54cdcd5ba513a334c81a` — a read target, since superseded: re-read 2026-12-25T07:12Z with `git ls-remote --heads https://github.com/zarc-labs/OAIF refs/heads/main` and `gh api repos/zarc-labs/OAIF/contents/SECURITY.md?ref=main --jq '{sha,size}'`, OAIF `main` is `4fb9b6b05e95464c8542912b6ef2899359b55d00` and its `SECURITY.md` is still blob `d2026628d4986c4e160b4463557b3cb492f6ea03` at 8695 bytes, so every `:N` anchor below is read at an unchanged file; re-read 2026-12-25 with `git ls-remote --heads https://github.com/zarc-labs/OAIF refs/heads/main` and `git rev-parse HEAD:SECURITY.md` in a clone at that tip, cross-checked against `gh api repos/zarc-labs/OAIF/contents/SECURITY.md?ref=main --jq '{sha,size}'`) states at `:5-6` that a reporter should "report suspected vulnerabilities privately through this repository's **private vulnerability reporting** intake", adds at `:9` "That intake exists; this sentence is no longer written as a condition.", publishes the enablement probe `gh api repos/zarc-labs/OAIF/private-vulnerability-reporting --jq .enabled` at `:13` and instructs at `:17-18` to "Re-run that exact command before relying on this section" — **so the command, not this row, is the authority for the value**; this pass ran it on 2026-12-24 and again 2026-12-25 and both reads returned `true` — and under its `:24` heading "There is no published private contact fallback" records that no mailbox, on-call role or named escalation exists in its tree and that the gap is left open pending an owner decision rather than covered with an unauthorised address. **This row's previous description is superseded, not restated:** it said the file "is conditional and names no verified channel", quoted "if available", and claimed "a scan of that file for an address returns none", all measured at `main eb13d1b58255692efd59f9bc05216fd3713722ec` on 2026-12-19; the file was rewritten on 2026-12-20. Verified 2026-12-24 by decoding the file at `main` and searching it: the string `if available` returns **no match**, the string "published contact channel" does occur, at `:27`, but only inside the sentence that quotes and retracts it ("No such channel exists"), and an address scan for `mailto` and for `@` returns only the `* @zarc-labs/maintainers` CODEOWNERS mention at `:34`, described there as review routing and not a private intake (re-derive with `gh api repos/zarc-labs/OAIF/contents/SECURITY.md?ref=main --jq .content`, then base64-decode and grep). Re-run 2026-12-25 against the blob named above (`git show HEAD:SECURITY.md` in a clone at `9cc979659`): `grep -c 'if available'` → **0**, `grep -c mailto` → **0**, `grep -n '@'` → exactly **1** line, the `:34` CODEOWNERS mention, and `grep -n 'published contact channel'` → `:27` only. The dead citation this row carried is removed rather than re-pointed: the governance maintenance draft it linked was deleted in OAIF commit `7a9e9f7bf3e3c844298616bdeced7d6e1c4a10ac` — the commit re-verified 2026-12-24 with `gh api repos/zarc-labs/OAIF/commits/7a9e9f7`, subject "feat: propose clean-sheet OAIF 2.0.0 semantic interface baseline" — and this pass could not resolve the path that draft occupied at any revision, so nothing in this row cites it any more. **That limb is met by a stored check as of the wave-9 pass below, and the wording it did not meet is quoted here rather than deleted, so the correction history stays readable.** The superseded sentence read: "The citation-verification limb of this table's acceptance criterion is not satisfied by any stored check, and this pass did not add one: `.github` has no workflow or script that resolves the paths this table cites". That was true at commit `f1c08b99cf229efb2e249bc8fca0e70f1f61059e` — the revision this table carried before the check landed — where `git ls-files` returned 10 tracked paths and the only workflow was the read-only `.github/workflows/shared-free-quality-review.yml`. On 2026-12-25 the wave-9 pass added `scripts/check-security-citations.py`, `security/citations.json` and `security-citation-integrity.yml` to this repository: the script resolves every path this table cites at the revision printed beside it, compares the published blob digest and byte size, checks each line anchor against the fetched file's length and its quoted wording, and exits 1 on a dead citation (see the section "Citation integrity check" below for its triggers and re-derive command). What it does **not** do is unchanged by this row: it reads only, it cannot enable a reporting channel, and this repository has no required status check, so a failing run reports a dead citation without blocking a merge. The probe commands above stay published beside each figure, because the new check verifies the citations, not the platform settings they describe. Re-checked 2026-12-25 by reading each cited blob at the revision named beside it: `gh api repos/zarc-labs/<repo>/contents/SECURITY.md?ref=main --jq '{sha,size}'` returned `0d1e7390c36ccee1c6c8e30964174ad7106560fa`/3262 for **ZARC** and `d2026628d4986c4e160b4463557b3cb492f6ea03`/8695 for **OAIF** — both matching the digests this table publishes — while the **Studio** digest did **not** match (`17ee7156…` live against `0ed4b860…` published) and was corrected above rather than left standing. The `SECURITY.md:19-20`, `:21` and `:96`/`:126` anchors in the scope note below are cited at their own named revisions, not at `main`, and were each re-read with `git cat-file`/`git show` at those revisions on 2026-12-25. **Re-read 2027-01-01 against the published release rather than a branch, and it does not hold there.** The `7.0.0` contract is the revision this repository coordinates: tag `v7.0.0` resolves to commit `1afe750752a7501aa4808703b4e66c90703f5c52` (`git ls-remote --tags https://github.com/zarc-labs/OAIF refs/tags/v7.0.0`, and `gh api repos/zarc-labs/OAIF/git/ref/tags/v7.0.0 --jq .object.sha` returns the same), whose [OAIF/SECURITY.md](https://github.com/zarc-labs/OAIF/blob/v7.0.0/SECURITY.md) is blob `05090062ea4843f2a95b054f8e58578d4d579ee7` at 354 bytes over 5 lines — a different document from the 8695-byte blob this row describes at its two pre-release read targets, and it is not a superset of it. At `:3` of that released file the intake is again written as a condition, `if available`, and the file publishes no probe command, no retraction of the conditional and no statement that the intake exists; the `:5-6`, `:9`, `:13`, `:17-18`, `:24`, `:27` and `:34` anchors above, and the two absences this row retracts, are properties of the earlier revisions only. Re-derive with `gh api repos/zarc-labs/OAIF/contents/SECURITY.md?ref=v7.0.0 --jq '{sha,size}'` and `gh api repos/zarc-labs/OAIF/contents/SECURITY.md?ref=v7.0.0 --jq .content | base64 -d | grep -n 'if available'`, then compare `git -C OAIF rev-parse v7.0.0`. Consequence for this row, stated rather than left implied: the sentence above that "routes the reader to private vulnerability reporting as the channel its own file names" is true of the branch, and at `v7.0.0` it is this table alone that names the channel. The reported route is unchanged and the enablement probe above remains the authority for whether it is open — measured `true` for OAIF on 2027-01-01 with `gh api repos/zarc-labs/OAIF/private-vulnerability-reporting --jq .enabled` — but a reporter who follows the released file instead of this table finds a conditional and no intake statement, so this row no longer describes that file as confirming the route. Nothing here changed OAIF; the divergence is reported, not repaired from this repository. |
| This profile repository (`.github`) | [Open a private security advisory on this repository](https://github.com/zarc-labs/.github/security/advisories/new) — private vulnerability reporting measured `true` 2026-12-24 and re-measured `true` 2026-12-25 with `gh api repos/zarc-labs/.github/private-vulnerability-reporting --jq .enabled`. There is no queue behind it: see the measured absence above. |
| [OAIF-verification](https://github.com/zarc-labs/OAIF-verification) | **No verified intake.** `gh api repos/zarc-labs/OAIF-verification/private-vulnerability-reporting --jq .enabled` measured `false` on 2027-01-01, so the advisory route this table names for the other repositories is not open here and no link to `/security/advisories/new` is published for it. This repository carries the OAIF companion checker, so the contract content it holds is OAIF's: report a suspected vulnerability in the contract or in that checker through the [OAIF](https://github.com/zarc-labs/OAIF/security/advisories/new) route above, whose enablement is measured `true`. A defect specific to this repository's own workflow has no verified channel until an owner enables private vulnerability reporting on it; enabling it is an owner platform setting and this pass changed no setting. Re-derive with `gh api repos/zarc-labs/OAIF-verification/private-vulnerability-reporting --jq .enabled`. |
| [zarc-master-srs](https://github.com/zarc-labs/zarc-master-srs) | **No verified intake.** `gh api repos/zarc-labs/zarc-master-srs/private-vulnerability-reporting --jq .enabled` measured `false` on 2027-01-01. The only content in this repository at risk is requirements and traceability prose, and no route to a maintainer of it is verified by this file: `zarc-labs.org` has no mail route (see the Studio row's MX probe, re-run 2027-01-01 and still `Non-existent domain`), so no address is offered here. An owner must enable private vulnerability reporting on this repository before any intake can be published. Re-derive with `gh api repos/zarc-labs/zarc-master-srs/private-vulnerability-reporting --jq .enabled`. |

Census of that setting, re-measured 2026-12-24, 2026-12-25 and again 2027-01-01 rather than asserted, and corrected on the last of those dates: `gh api repos/zarc-labs/<repo>/private-vulnerability-reporting --jq .enabled` returns `true` for **ZARC, ZARC-Studio, OAIF and `.github`** and `false` for **OAIF-verification and zarc-master-srs**. The earlier form of this sentence read "all four repositories in the organization", which was true when the organization had four repositories and was still being published after it had six: `gh repo list zarc-labs --json name` now returns six, and `gh api orgs/zarc-labs/repos --jq length` returns **6**. Two of the six therefore had no row in the table above and no working intake, and the count that closed this sentence described a population that no longer exists. The fallback below still has a live instance for exactly those two rows. Enabling private vulnerability reporting on them is an owner platform setting, not a document change, and nothing in this pass enabled it.

## Citation re-verification, 2026-12-25T07:12Z (wave-8 pass, worktree at `2f6b188aa`)

Every citation this table carries was resolved from scratch rather than inherited from the pass above it.
Instruments, all run in that worktree: the 13 markdown-link targets in this file were extracted with a
`\]\(([^)\s]+)\)` sweep — three are repository-relative (`CONTRIBUTING.md`, `README.md`,
`CODE_OF_CONDUCT.md`) and all three exist in `git ls-files` (which returned **10** tracked paths at that
revision; re-cut 2026-12-25 by the wave-9 pass described under "Citation integrity check", when it returned
**13**), and the ten
`https:` targets were fetched unauthenticated with `curl -s -o /dev/null -w '%{http_code}' -L` and returned
**200** for all ten, including each of the four `/security/advisories/new` pages, so a third-party reader
reaching this document from the organisation profile has no dead link to follow. No link to the OAIF
governance maintenance draft exists any more; the deletion the row attributes to OAIF `7a9e9f7bf3e3c844298616bdeced7d6e1c4a10ac`
was confirmed rather than assumed — that commit resolves (`gh api repos/zarc-labs/OAIF/commits/7a9e9f7…`) and
its `.files[] | select(.status=="removed") | .filename` list contains `GOVERNANCE.md`,
`docs/draft-c-binding.md`, `docs/draft-conformance-guide.md`, `docs/draft-consumer-adoption.md`,
`governance/authority-index.json` and further `governance/` paths. Each `:N` anchor named in the table was
re-read at the revision printed beside it via `gh api repos/zarc-labs/<repo>/contents/SECURITY.md?ref=<rev>`
(base64-decoded, line-indexed) and every one holds: ZARC `:3`; Studio `:15-17`, `:37` and `:43` (the literal
`security@zarc-labs.org` occurs on **exactly one** line of the live blob — `:37`, inside the sentence stating
it "was never registered, so mail to it was undeliverable"); OAIF `:5-6`, `:9`, `:13`, `:17-18`, `:24`, `:27`,
`:34`; ZARC `:19-20` at `ef19e169e…`; Studio `:21` at `2f1dea0e3…` and `:43` at `54d0dfa97…`; OAIF `:96` and
`:126` at `218016593…`; OAIF `governance/release-gates.json:19`/`:22` at the same revision. The quoted dead
address was probed again rather than transcribed: `nslookup -type=MX zarc-labs.org 8.8.8.8` and
`nslookup zarc-labs.org 8.8.8.8` both return `Non-existent domain`, control
`nslookup -type=MX github.io 8.8.8.8` returns an SOA. The audience sentence inherited from
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) `:47-59` was re-derived — `gh api orgs/zarc-labs/teams/maintainers/repos
--jq '.[].name'` lists `ZARC ZARC-Studio OAIF` and **not** `.github`, and `gh api orgs/zarc-labs/members --jq
length` and `gh api orgs/zarc-labs/teams/maintainers/members --jq length` are both `1`. **What this pass
established about the register's own claim:** the three defects recorded against this table — retained
conditional OAIF wording, a citation to the deleted governance draft, and a Studio deferral to the published
address — do not exist at `2f6b188aa`; the strings the audit quoted are still present but only inside
quote-and-withdraw sentences (`grep -n 'if available'`, `grep -n '7a9e9f7'`, `grep -n 'security@zarc-labs.org'`
each hit the withdrawal sentence, never an adopted route). What did reproduce here is the decay class: three
sentences labelled "live" carried branch tips that had already moved, and they are corrected above as dated
siblings. This pass added no route, removed no route, invented no contact address, escalation path, key or
response-time commitment, and adopted no mailbox; and it created **no** stored link check, because adding
org-wide CI to this repository is the open owner scope question recorded in [README.md](README.md), so the
acceptance limb that wants a machine gate over these citations remains unmet and the probe commands published
beside each figure are the substitute. Both clauses of that last sentence are dated: they were true at
`2f6b188aa`, the revision that sentence describes, and the machine gate it asked for is the subject of the
section below, which supersedes them.

When private vulnerability reporting is not enabled for a repository, use the GitHub private security advisory route; it requires no separate contact address.

Keep credentials, supplier exports, and vehicle or test data out of public issues and advisories.

## Citation integrity check, 2026-12-25 (wave-9 pass)

Every pass above records the same unmet limb: nothing stored in this repository verified that the paths,
revisions, blob digests and line anchors this table publishes actually resolve. That limb is now met by three
tracked files added by this pass — `scripts/check-security-citations.py` (the checker),
`security/citations.json` (the assertion register it reads) and
`.github/workflows/security-citation-integrity.yml` (the workflow that runs them) — and the two sentences in
the preceding sections that state the limb is unmet are retained as dated claims about their own revisions
rather than deleted.

Why a register rather than a parser of this file: the citations here appear in six prose shapes, and the first
cut of this pass tried extracting them from prose mechanically. It mis-bound them — it attributed a Studio
anchor to ZARC, paired a blob digest with the revision that merely *contains* it, and left bare line anchors
unattributed. A gate whose input is guessed cannot be trusted to fail correctly, so the register carries each
assertion explicitly (repository, path, revision or blob, byte size, the anchor ranges a sentence leans on, the
wording quoted at those anchors, and the strings a retraction says must stay absent), and the documents stay
prose for a human reporter to read. The check then enforces two things:

1. **Resolution.** For each entry the checker issues read-only `GET` requests: `contents` with the cited ref
   for a file at a revision (comparing the returned object digest and byte size against the published ones),
   `commits` for a commit that must exist — and, for a path the table says was deleted, the commit's file
   records for a `removed` status on that path — `git/blobs` for a bare blob object, and
   `private-vulnerability-reporting` for a route the table says a reporter can use. Repository-relative paths
   inside this repository are resolved against the working tree instead.
2. **Consistency, both directions, offline.** Every token an entry asserts must be printed in the same
   physical line of its source document, so a register cannot pair a real path with an unrelated real revision
   or invent a quotation the prose never makes; and every 40-character object id and every line anchor printed
   in those documents must be carried by some entry, so a citation added to prose without being verified fails
   the run instead of passing it. That second rule is what keeps a green run meaningful: without it the check
   could be quietly narrowed until nothing remained to fail. "Those documents" is the list the register itself
   publishes under `documents` — read it from `security/citations.json` rather than from this sentence, because
   a hand-copied scope is exactly the thing that goes stale.

### What the citation gate actually covers, measured 2027-01-01

This is a scope statement so that nobody reads a green run as estate-wide citation integrity. The consistency
phase opens exactly the documents named in the register's `documents` array, and no file in any other repository
is swept. As of this pass that array is `SECURITY.md`, `CODE_OF_CONDUCT.md`, `README.md` and `profile/README.md`
— four documents, not the two this section used to name. Re-derive the census with

```
$ python - <<'PY'
import json, re, pathlib
r = json.loads(pathlib.Path("security/citations.json").read_text(encoding="utf-8"))
four = ["SECURITY.md", "CODE_OF_CONDUCT.md", "profile/README.md", "README.md"]
reg = set()
for e in r["entries"]:
    reg |= set(re.findall(r"\b[0-9a-f]{40}\b", json.dumps(e)))
print("register entries:", len(r["entries"]), "| distinct 40-hex ids registered:", len(reg))
for d in four:
    s = set(re.findall(r"\b[0-9a-f]{40}\b", pathlib.Path(d).read_text(encoding="utf-8")))
    print(f"{d}: {len(s)} ids, {len(s - reg)} of them unregistered")
u = set().union(*(set(re.findall(r"\b[0-9a-f]{40}\b", pathlib.Path(d).read_text(encoding='utf-8'))) for d in four))
print("union over the four documents:", len(u), "distinct ids;", len(u - reg), "carried by no entry")
PY
register entries: 39 | distinct 40-hex ids registered: 19
SECURITY.md: 19 ids, 0 of them unregistered
CODE_OF_CONDUCT.md: 0 ids, 0 of them unregistered
profile/README.md: 0 ids, 0 of them unregistered
README.md: 0 ids, 0 of them unregistered
union over the four documents: 19 distinct ids; 0 carried by no entry
```

**Dated sibling, kept rather than deleted.** The block this one replaces was measured 2026-12-29 against
`main` at `659f507` and reported 34 register entries, 17 registered ids, `profile/README.md` carrying **57** ids
with **56** unregistered, `README.md` carrying **53** with **50** unregistered, and a union of **91** ids with
**74** carried by no entry. It also recorded that adding those two files to `documents` had been attempted and
that the offline phase then reported `FAILED: 124 register/prose consistency error(s)`. None of those figures
reproduces today. The two pages had since had the revision citations lifted out of them — both now carry **0**
object ids — so the widening the earlier section called "the correct change and it is deliberately **not** this
one" became cheap, and this pass made it: the entries came first, the `documents` array changed in the same
commit, and `python3 scripts/check-security-citations.py --offline` exits **0** over the four documents. Read the
2026-12-29 figures as describing `659f507`, not as the current gap.

The same pass re-ran the two hand measurements the routing table leans on, because both had drifted too.
`git ls-files` now returns **16** tracked paths, not the 10 and 13 the older sections recorded at their own
revisions. The link census re-run with a `\]\(([^)\s]+)\)` sweep finds **19** markdown link targets in this
file, of which 5 are repository-relative (3 distinct: `CONTRIBUTING.md`, `README.md`, `CODE_OF_CONDUCT.md`, all
three present in `git ls-files`) and **13** distinct `https:` targets, every one of which returned **200** to
`curl -s -o /dev/null -w '%{http_code}' -L --max-time 25` on 2027-01-01, including the `v7.0.0` permalink this
table now carries for OAIF's own security file. The four `/security/advisories/new` links are unchanged, and no
advisory link was added for the two repositories measured `false` above, because none of them would deliver.

What the widened gate still does not reach: it is a gate over *this repository's* documents. It cannot say that
a citation on OAIF's, ZARC's or ZARC-Studio's own pages resolves, it resolves only the objects the register
names, and it is not a required status check here, so a failing run reports a dead citation without blocking
the merge that carried it.

Quoted wording is compared after normalising markdown decoration, unicode punctuation, case and whitespace, and
per paragraph rather than per line, because the cited files hard-wrap sentences. Entries whose assertion is
about owner-controlled state — whether reporting is enabled on a repository today, whether a `main` branch
still carries a file — are marked non-blocking: they are printed in the run summary but never gate it, because
an owner turning a setting off is not a dead citation. Entries labelled in prose as the current branch head are
additionally compared against the live branch and a drift line is printed when the label has gone stale, which
is the detector the decay of the three "live tip" labels in the table above had no access to.

The job runs `--self-test` first (50 cases against a fake transport, no network: 36 planted failures — a dead
path, an anchor past the end of the file, wording the file lacks, wording a retraction says is gone, a digest
mismatch, a byte-size mismatch, an unregistered citation, a path paired with an unrelated revision, a quotation
nobody printed, a quotation or an anchor attributed to this repository's own files but absent from their prose,
a register with a field missing or of the wrong type, a register that asserts only advisory kinds while claiming
to block, a register emptied in one direction or in both, a census in which nothing is left blocking, a platform
body that is a list where an object is read, a directory where a file is cited, and a commit whose message is
empty — each of which must be caught, plus 11 positive cases that must not be). Re-derive the split with
`python3 scripts/check-security-citations.py --self-test | grep -c '\[ok\]'` for the total and
`python3 scripts/check-security-citations.py --self-test | grep '\[ok\]' | grep -c 'expected PASS'` for the
positive cases, which are exactly the resolver-group cases asserting a `PASS` verdict; the counts are a property of
the file, so they decay the moment a case is added. **Dated sibling, corrected 2027-01-01:** this sentence read
"36 planted failures … plus 14 positive cases", and the recipe it printed for the split named the suffixes
`expected PASS` / `passes` / `no integrity fault`, which do not select one set — they overlap and under-count, and
by that recipe the positive cases came to 3 rather than 14. Counting `expected PASS` inside `\[ok\]` lines gives the
11 resolver positives, which is what the file declares at each of its `"PASS"` case labels today. **Dated sibling, added 2026-12-29:** the wording this line
replaced read "14 cases … 9 planted failures … plus 5 positive cases", which was exact at `6ddd0bc` — re-running
that revision's checker still prints 14 `[ok]` lines — and went stale when the guard groups named above were
added, because nothing in the repository compared this sentence to the file. Then `--offline` for the register
and consistency rules, then the full run with the workflow's own read-only token. Exit codes:
**0** every assertion held **and the census actually measured something**, **1** a citation is dead, mismatched,
or printed without being carried by the register, **2** the run could not conclude (no credentials, unreachable
API, rate limit, a register that will not parse or is structurally malformed, or an empty census). An empty
census is a measurement failure and never a clean verdict: a register carrying no entries, no blocking entry, or
documents from which the extractor sweeps not one object id, path anchor or line anchor satisfies both limbs of
the register/prose cross-check vacuously, because there is nothing on either side to disagree, so it exits 2
rather than 0. A run that could not
conclude never reports success; that path was exercised by re-running a perturbation without a token, which
returned 2 where the same perturbation with a token returned 1 with the mismatch named.

Triggers of `.github/workflows/security-citation-integrity.yml`, and the only ways it runs: `push` to `main`
and to `release/7.0.0-rc`, `pull_request` against those same two — all restricted by path filter to `SECURITY.md`, `CODE_OF_CONDUCT.md`,
`security/citations.json`, the checker and the workflow itself — a weekly `schedule` (Wednesday 06:37 UTC), and
`workflow_dispatch`. There is no `workflow_call`, so no other repository can invoke it, and nothing here runs
on issues or on advisory creation. It has `permissions: contents: read`, checks out with
`persist-credentials: false`, and the only file its steps write is `$GITHUB_STEP_SUMMARY`.

Measured 2027-01-01 in this worktree: the full authenticated run resolves all 39 register entries over 29 API
calls and reports **PASSED** against the revisions this table now names — 39 planted failures caught, 11 positives
held, 6 advisory tip-drift lines and 2 advisory disabled-intake lines, none of them gating — including ZARC's `SECURITY.md` blob at
both the digest and the byte size published in the ZARC row, Studio's live blob and the superseded digest the
table retains as a dated sibling, and OAIF's file at both tips with its retractions still holding. Re-derive with
`GITHUB_TOKEN=$(gh auth token) python scripts/check-security-citations.py`, whose first line prints both figures.
**Dated sibling, kept rather than deleted:** the sentence this one replaces read "all 30 register entries over 23
API calls", dated 2026-12-25, and it was **never true of the state it was committed with** — commit `ea4fad4`
added this line in the same change that grew the register from 30 entries to 34, and running that revision's
checker against that revision's tree today prints "34 entries … 24 API calls". Nothing in the repository compared
the published figure to the register, so the drift was invisible to the gate whose whole purpose is to catch
figures that do not reproduce; that is the same class of defect this file exists to close, recorded here rather
than quietly rewritten.
Negative
controls were run in scratch copies of the worktree, outside the repository, and no perturbation was committed:
a cited path that does not exist at its revision, an anchor beyond the file's last line, a revision swapped for
one that carries a different blob, a quotation whose wording was edited, and a new 40-character identifier
inserted into the table with no register entry — each exits 1 and names the document, the line and the figure.

Three limits, stated rather than glossed. **One:** the check verifies the citations, not the claims around them;
false wording written without a resolvable identifier — an uncited response-time promise, for instance — is
outside its reach and remains a review problem. **Two:** it proves resolution at the revision *named in the
document*; it is not a claim that any of those revisions is current, and the branch-head drift lines it prints
are advisory by design because this file's rule is to keep a superseded digest as a dated sibling instead of
silently updating it. **Three:** this repository requires zero status checks before a merge (measured above), so
a failing run reports a dead citation without blocking one; making it required is an owner setting change and
this pass changed no setting, permission, ruleset or default branch anywhere. Re-derive with:

```
python3 scripts/check-security-citations.py --self-test
python3 scripts/check-security-citations.py --offline
GITHUB_TOKEN=$(gh auth token) python3 scripts/check-security-citations.py
```

## Scope notes

- There is no organization-level response-time commitment. The per-repository census is now stated as measured values instead of as a conditional, because the previous form of this line — "each repository's own policy governs expectations **where one is published**" — stayed true whichever way the census fell and so attested nothing. Read from each repository's `SECURITY.md` at the revision named: **ZARC** `SECURITY.md:19-20` at `ef19e169e58152ed09201f081409e230d16c466f` publishes acknowledgement within 7 days and initial assessment within 14 days of acknowledgement; **ZARC-Studio** `SECURITY.md:21` at `2f1dea0e31df0c1d6704b2939efe441c762eb8b8` publishes acknowledgment within 5 business days; **OAIF** `SECURITY.md:96` at `218016593978b1a4df7473725c13edd7ff1b1425` states that no SLA is asserted and none can be, and its `:126` records that no mailbox, on-call role or SLA exists anywhere in its tree; **this profile repository** publishes no commitment of any kind (see above). Re-derive with `MSYS_NO_PATHCONV=1 git -C <repo> show <revision>:SECURITY.md | grep -nE 'within [0-9]|SLA|acknowledg'`. **Dated sibling, added 2026-12-25:** the live tips were re-read that day (`git ls-remote --heads`) and are ZARC `5bb8aab0c5f5f17c10d768faec03ca9a0db5c258`, ZARC-Studio `fd5344dfb916f3831a73af90533fa5411f4d04de`, OAIF `9cc979659c377c3f7d3b54cdcd5ba513a334c81a`, so the "quota exhausted" limit stated above applies to the 2026-12-21 pass only. **Those three are no longer the tips.** Re-read 2026-12-25T07:12Z with `git ls-remote --heads https://github.com/zarc-labs/<repo> refs/heads/main` they are ZARC `13d08877362038751c19d36312524d0fb9ac77a5`, ZARC-Studio `ac11ad22c35988fc82854969e57e637840e976ec`, OAIF `4fb9b6b05e95464c8542912b6ef2899359b55d00`; `gh api repos/zarc-labs/<repo>/contents/SECURITY.md?ref=main --jq '{sha,size}'` returns `0d1e7390…`/3262, `17ee7156…`/3026 and `d2026628…`/8695 at those new tips, so none of the four commitment anchors in this bullet moved, and each remains a read target at its own named revision rather than a claim about a tip. At the live Studio tip the acknowledgment line is at `:43`, not `:21`, because Studio `54d0dfa9` rewrote that file on 2026-12-24 (verified with `git show 54d0dfa9:SECURITY.md | grep -n 'within 5 business days'` → `43:`); the `:21` reading above remains correct at its own named revision `2f1dea0e31df0c1d6704b2939efe441c762eb8b8`, which is what a read target means. ZARC `:19-20` and OAIF `:96`/`:126` were re-read at their named revisions on 2026-12-25 and returned the quoted commitments unchanged (`grep -n 'no mailbox, no on-call role'` at OAIF `218016593978b1a4df7473725c13edd7ff1b1425` → line `126`). Two limits, stated rather than glossed: each revision above is a read target, **not** an assertion that it is the current tip — these came from local `origin/main` refs on 2026-12-21 and the REST quota was exhausted before the live tips could be re-read; and every one of these commitments is prose in a document, with no workflow, ruleset or timer enforcing it, so a missed target has no detector and no reported consequence.
- Separating a security report from product-acceptance discussion is a **request, and the only mechanism is a reporter's own checkbox**: `.github/ISSUE_TEMPLATE/org-profile.md:31-32` makes "This is not a security vulnerability (those use the routes in SECURITY.md)" a required option on the org-wide template, and `:29-30` the matching org-scope declaration. Nothing rejects a mixed submission — `.github/ISSUE_TEMPLATE/config.yml:1` leaves `blank_issues_enabled: true`, and the protection and ruleset readings above contain no such rule — so the cited artifact attests to the ask, not to enforcement. The sentence this line replaced ("concerns **should** be reported separately") named no mechanism at all.
- That no estate project claims production qualification is a checkable statement and is cited for the one repository measured directly in this pass: OAIF `governance/release-gates.json:19` records `production_qualification: "NOT_RUN"` and `:22` `release_authorization: "NOT_GRANTED"` at revision `218016593978b1a4df7473725c13edd7ff1b1425` (re-derive with `MSYS_NO_PATHCONV=1 git -C OAIF show <revision>:governance/release-gates.json | grep -nE 'production_qualification|release_authorization'`). **ZARC and ZARC-Studio were not measured for this property in this pass**, so the estate-wide form of the claim stands as an unverified generalisation for those two repositories, not as a checked fact; the profile page's parallel sentence is a transcription of the same gate fields, not an independent measurement. **Read against the published `7.0.0` release rather than a pre-revision, 2027-01-01: that citation no longer describes the released tree.** `OAIF ls-tree v7.0.0 governance` returns nothing — the file is absent from `1afe750752a7501aa4808703b4e66c90703f5c52`, and re-deriving it needs `git -C OAIF show 21801659:governance/release-gates.json`, a commit that is an ancestor of the release but not the release itself. The released manifest states the same limits in a different shape: at `release.json:173-175` of that commit `consumerInteroperability`, `physicalQualification` and `runtimeRealization` each read `not-claimed`, and at `:90-91` `independentImplementation` reads `NOT RUN; owner waived independent evidence for this contract-only publication` while `consumerAcceptance` reads `NOT CLAIMED; NOT RUN`. Re-derive portably with `git -C OAIF show v7.0.0:release.json | grep -n 'not-claimed\|NOT RUN\|NOT CLAIMED'` (`MSYS_NO_PATHCONV=1` in the older command is a Git-Bash guard for `a:b` pathspecs and is unnecessary on a POSIX shell). The older citation is retained above because it is pinned and still resolves; what changed is that it is no longer the current statement of the property, and `release.json` is now the file the `7.0.0` baseline publishes it in.
Provenance: DELEGATED_AGENT_OPT_2026-12-21 (falsifiability pass on branch `docs/org-falsifiability-20261222`), with the per-repository routing table re-measured on 2026-12-24 under `DELEGATED_AGENT_ORG_SURFACE_2026-12-24`: the OAIF row was rewritten against OAIF `SECURITY.md` blob `d2026628d4986c4e160b4463557b3cb492f6ea03` at the tip re-read that day (its `eb13d1b5…` anchor was five days stale), the deleted governance draft it cited was removed, the Studio row's deferral to `security@zarc-labs.org` was replaced with the verified channel after that domain measured NXDOMAIN, and the enablement of private vulnerability reporting was read for all four repositories instead of being described as unmeasurable — `has_vulnerability_reports` is indeed absent from `gh api repos/zarc-labs/OAIF`, which is why this file now cites the `/private-vulnerability-reporting` endpoint and nothing else. Three assurance sentences in this file were rewritten into measured platform state, cited `file:line` artifacts, or explicit statements that nothing enforces the claim; the withdrawn wording is quoted in place so the correction history stays readable. Per-repository figures were read from local `origin/main` object stores, not from re-measured live tips, and are labelled as read targets for that reason. Agent authorship is a provenance label, not an independent human review; no reviewer, approver or review date is recorded here because none was supplied. No `CODEOWNERS`, team grant, ruleset or branch-protection change was created or requested by this pass, and none of them can be asserted by it. No contact address was added to this file by either pass; where a project's own document publishes one that this pass could not verify, it is quoted and its verification command printed. **A fourth pass on 2026-12-25 under `DELEGATED_AGENT_ORG_DOCS_W6_2026-12-25` re-read every revision this table cites against the live remote rather than a stored ref**, and that is the only reason the Studio row changed: ZARC `main 5bb8aab0c5f5f17c10d768faec03ca9a0db5c258` still carries blob `0d1e7390…` and OAIF `main 9cc979659c377c3f7d3b54cdcd5ba513a334c81a` still carries `d2026628…`, both matching the digests published here, while Studio `main fd5344dfb916f3831a73af90533fa5411f4d04de` carries `17ee7156…` and **not** the `0ed4b860…` this table had published the day before — Studio's own intake rewrite `54d0dfa9` landed on 2026-12-24, so the citation decayed within a day of being labelled live. It is corrected in place above and the superseded digest is retained as a dated sibling, which is the house rule for this file; the same pass confirmed the three scope-note anchors at their own named revisions (they were never claimed to be tips) and closed the "read from local `origin/main` object stores" limitation stated two sentences ago for these three `SECURITY.md` files, each of which was read from a clone whose `HEAD` equals the `git ls-remote` tip and cross-checked against the contents API. No route was added, removed or redirected by this pass, no contact address was introduced, and no document-link check was created in this repository: adding org-wide CI here is an owner scope decision recorded as open in [README.md](README.md), so the acceptance limb that wants a stored verification is reported unmet rather than quietly satisfied by a hand-run probe. **A fifth pass on 2026-12-25T07:12Z under `DELEGATED_AGENT_ZARC_W8_GITHUB.SECROUTING_2026-12-25` re-resolved every citation in this file from scratch** — all 13 link targets (3 repository-relative paths present in `git ls-files`, 10 URLs at HTTP 200 unauthenticated), all `file:line` anchors at their named revisions, all 6 named commits, the four PVR enablement readings, the org membership/team-grant readings, the four absence readings, and the NXDOMAIN probe — and found the three defects recorded against this table already closed at `2f6b188aa` by the passes above: the surviving quoted strings are withdrawals, not routes. Its correction is the decay of the three "live tip" labels, which had moved to ZARC `13d08877362038751c19d36312524d0fb9ac77a5`, ZARC-Studio `ac11ad22c35988fc82854969e57e637840e976ec` and OAIF `4fb9b6b05e95464c8542912b6ef2899359b55d00` within the same day, while the three `SECURITY.md` blobs they vouch for are unchanged at those new tips. No route, address, key, SLA, reviewer or approval was added by that pass, and no check was created in this repository.
