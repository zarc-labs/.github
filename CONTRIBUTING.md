# Contributing to the zarc-labs organization

This repository holds the organization profile and community information. Organization-wide matters (profile content, community documents, org-level governance notes) are tracked here; project work belongs in the project repositories.

## Current organization shape (honest status)

- The estate consists of **six** repositories: [ZARC](https://github.com/zarc-labs/ZARC), [ZARC-Studio](https://github.com/zarc-labs/ZARC-Studio), [OAIF](https://github.com/zarc-labs/OAIF), [OAIF-verification](https://github.com/zarc-labs/OAIF-verification), [zarc-master-srs](https://github.com/zarc-labs/zarc-master-srs), and this profile repository. Re-derive with `gh repo list zarc-labs --limit 100 --json name`. **This line named four until 2026-12-31** — "The estate consists of ZARC, ZARC-Studio, OAIF, and this profile repository" — which was accurate up to roughly 2026-12-24 and had been wrong under the section heading "honest status" for about a week; `OAIF-verification` and `zarc-master-srs` are where the verifier and the requirements baseline live, so an omission here cost a contributor two of the five things they would need. The four-repository enumeration is kept as the superseded value rather than deleted.
- Genesis is the coordinated release initiative across all six. Its measured manifest, gate table, maturity assessment, hardware roadmap and evaluator package are in [`genesis/`](genesis/README.md); the entry point for a contributor is [genesis/sponsorship-package.md](genesis/sponsorship-package.md) section 14, "What would change this assessment". Genesis is an initiative name and renumbers no component version.
- The organization has a closed `maintainers` team, currently with a single member; the owner performs review and merge decisions. Re-verified 2026-12-21 (`gh api orgs/zarc-labs/members --jq length` and `gh api orgs/zarc-labs/teams/maintainers/members --jq length` both return `1`; the previous pass measured the same values on 2026-12-19 at 11:20Z). The `CODEOWNERS` files in ZARC, ZARC-Studio **and OAIF** reference `@zarc-labs/maintainers` (re-derive with `git -C <repo> show origin/main:CODEOWNERS`), while this repository carries **no org-level `CODEOWNERS`** at all — `gh api repos/zarc-labs/.github/contents/CODEOWNERS` returns HTTP 404, re-measured 2026-12-21 at 22:21Z — so GitHub nominates no reviewer here. **The routing clause this line carried is withdrawn, not reworded.** It read that "review routing is being formalized as the team grows": that named no owner, no ticket and no date, so no measurement could have refuted it, and none can now. What replaces it is the platform state, which a reader can falsify in three commands — `gh api repos/zarc-labs/.github/branches/main/protection` reports `required_pull_request_reviews.required_approving_review_count` **1** with `required_status_checks.contexts` **empty**, `strict` false and `enforce_admins` false, and `gh api repos/zarc-labs/.github/rulesets` returns `[]` (all re-read 2026-12-21 at 22:21Z): a pull request here needs one human approval from a person the platform does not nominate, and zero machine checks stand between it and `main`. No artifact in this repository records an owner, ticket or deadline to change that arrangement, and creating one — an org-level `CODEOWNERS`, a team grant — is an owner decision this pass deliberately did not make. The same withdrawn wording was still on the organization profile page at `profile/README.md` ("review routing and team structure are being formalized"); that file was in another lane's unresolved merge and was reported here rather than edited. **That report is closed:** the 2026-12-24 pass rewrote the profile sentence in this same retraction form — platform state plus the re-derive commands, with the withdrawn wording quoted in place — so the two files now agree on what is promised, which is nothing beyond the measured readings above. Verify with `grep -n "being formalized" profile/README.md`, which returns **1** line — at line 50 of the file as merged on 2026-12-24, re-run in the merged tree; the 2026-12-24 pass recorded line 31, and this same lane's inserted sections are what moved it down, which is why a line number is printed with the command that produces it and not instead of it — the sentence that quotes the withdrawn wording inside its own retraction, and no standing assertion anywhere else in that file — and with `grep -c "is withdrawn, not reworded" profile/README.md CONTRIBUTING.md`, which returns **1** for each file.

## Where to contribute

- ZARC: follow the [ZARC contribution guide](https://github.com/zarc-labs/ZARC/blob/main/CONTRIBUTING.md), which targets `pre-main` with focused candidate pull requests and records requirements scope, independently derived tests, and actual results.
- ZARC-Studio: follow the [ZARC-Studio contribution guide](https://github.com/zarc-labs/ZARC-Studio/blob/main/CONTRIBUTING.md).
- OAIF: follow the [OAIF contribution guide](https://github.com/zarc-labs/OAIF/blob/main/CONTRIBUTING.md).
- This repository: open an issue first for profile or org-wide changes so scope is agreed before editing. **Nothing enforces that, and the absence is the claim.** Measured 2026-12-21: `.github/ISSUE_TEMPLATE/config.yml:1` sets `blank_issues_enabled: true`, so an issue need not use any template; `.github/ISSUE_TEMPLATE/org-profile.md:29-32` supplies two *required* checkboxes, but those are reporter self-declarations; the branch-protection and ruleset readings in the bullet above show no linked-issue requirement and no blocking check, and GitHub exposes no linked-issue rule at all. A pull request opened here without a preceding issue is therefore accepted by the platform, so this line is a convention with a stated cost (scope may be rejected after the work is done) rather than a gate. Falsify this bullet by producing any ruleset, protection setting or workflow that refuses a PR lacking a linked issue; none existed at the revision measured.

## Shared engineering status

- **Nothing published here can reach a verdict, and that is a property of the file rather than of intent.**
  `.github/workflows/shared-free-quality-review.yml` declares only `workflow_call` and `workflow_dispatch`
  (lines 4-6) — no `push`, `pull_request`, `schedule`, `workflow_run` or `repository_dispatch` — and its
  only permission is `contents: read` (lines 8-9), so it cannot start on an event that a required status
  check could hang on and cannot write anything back. On the consumer side one guard is real and is cited
  instead of assumed: ZARC `tests/test_action_pin_consistency.py:87-93` asserts the admitted call passes no
  `with:` and no `secrets`, and `:95-132` asserts the full-SHA / one-revision-per-repository /
  `orgs == ["zarc-labs"]` / path-inside-`.github/workflows/` shape (both read at ZARC
  `ef19e169e58152ed09201f081409e230d16c466f`; re-derive with
  `MSYS_NO_PATHCONV=1 git -C ZARC show <revision>:tests/test_action_pin_consistency.py`).
  **The sentence this bullet opened with is withdrawn.** It read: "Each repository carries **self-contained
  GitHub Actions workflows** for everything it needs to reach its own verdict." That is a universal over
  three repositories whose workflow sets and required-check lists this file cannot enumerate, so no
  measurement obtainable from this repository could have refuted it.
  Whether each repository's own workflow set is sufficient for its own verdict is that repository's claim to
  make and test, and is not asserted here. One shared workflow is consumed: at the `main` tips current when this line was
  re-measured on 2026-12-21 — ZARC `cd1940d12c44eac93dfb2e5f6f9e233c2312c22a`, ZARC-Studio
  `6c5e8bd8811b950df7252a5e7bb46bd9cebf5b34`, OAIF `fbdf6ccce781694cf2b264454613baedb583bb62` — each
  repository calls
  `.github/workflows/shared-free-quality-review.yml@c274b6b43efcc26043f8bc4026ad30e547c53c19` from this
  repository, and nothing else published here. **The revision named in that sentence was superseded on
  2026-12-22**: each caller was advanced to `bdde780e70b84889f577b91e06fbb768715ab2cb`, whose copy of the
  file is blob `20baec94ce2f162b48da88817e9a4442ff3f6bd4` rather than the older
  `3c0094d9d590e6c8cb2e30a5226bbe1e4ccbebe8` — both 5190 bytes, and the difference between them is the
  single `actions/checkout` step. The countable claim that survives either pinning is that each repository
  carries **exactly one** caller of one commit-pinned org revision, not the value of that revision. Those tips move constantly; re-derive both halves with
  `git -C <repo> ls-remote --heads https://github.com/zarc-labs/<repo>` and
  `git -C <repo> grep -n "zarc-labs/.github" origin/main -- .github/workflows`. This pass has direct
  evidence of the decay beside its own line: a local `origin/main` ref for ZARC named
  `ef19e169e58152ed09201f081409e230d16c466f` (line above, where the pin test was read) while the tip recorded
  in this bullet is `cd1940d1…`, and the REST quota was exhausted before the live tip could be re-read, so
  **neither value may be read as current**. That caller is
  advisory and `workflow_dispatch`-only, so it never runs unbidden; whether a repository's *required* verdict
  depends on it turns on that repository's `required_status_checks.contexts`, which this pass did not read,
  so the dependency question is left open to that measurement rather than closed by this sentence. Whether to
  introduce further shared workflow templates is an owner decision recorded nowhere in this repository — and
  the *published* surface is a countable fact, not a decision state: `git ls-files` at this repository lists
  10 paths with exactly **one** under `.github/workflows/`, so the file named above is the whole of what can
  be consumed from here today. The prior wording called it "still a pending governance decision, not an
  available service"; a pending decision with no cited ticket, record or owner has no measurable referent and
  is neither true nor false, so it is replaced by the count above. This pass did not census the issue
  tracker, so no open or closed request is asserted either way. This corrects an earlier statement here that no repository yet consumed an org reusable
  workflow; it had been overtaken by the adoption recorded in [README.md](README.md).
- The shared workflow's own `actions/checkout` pin was aligned to the estate revision
  (`3d3c42e5aac5ba805825da76410c181273ba90b1`, v7.0.1) on this branch. Consumers are unaffected until
  each caller is re-pinned to a revision at or after it, because `c274b6b4…` is immutable; that re-pin was
  recorded here as outstanding, not done. **That limb is now closed, and the sentence above is the claim as
  of 2026-12-21 rather than a current-state statement.** Re-measured 2026-12-22 against each repository's
  live `main` tip read with `git ls-remote --heads`, all three callers delegate to
  `bdde780e70b84889f577b91e06fbb768715ab2cb` — ZARC `b4b5377a581ea8c3efc3fcb6d2bddc6450350cb0`,
  ZARC-Studio `7154e7d8…`, OAIF `ecc57329…` — so the checkout alignment is now reached by execution rather
  than waiting on a re-pin. The three tips move constantly and are stale by the act of publishing them;
  re-derive the whole set with
  `git -C <repo> ls-remote --heads https://github.com/zarc-labs/<repo>` plus a grep for
  `shared-free-quality-review.yml@[0-9a-f]{40}` in each caller. See [README.md](README.md).
- **The branch model is not a fact this file can hold, and two "corrections" of it in one day prove it.**
  An earlier pass here recorded `main` == `pre-main` in all three product repositories; the next pass
  retracted that and published six SHAs in which each pair diverged; a third pass then recorded that
  ZARC had re-converged and that ZARC-Studio's `pre-main` **"no longer exists on the remote"**. All three
  of those transcriptions are now false, including the last one: re-measured 2026-12-21 with
  `git ls-remote --heads https://github.com/zarc-labs/<repo>`, every repository has **two** heads and in
  all three of them the two heads name the same commit — ZARC `main` = `pre-main` =
  `cd1940d12c44eac93dfb2e5f6f9e233c2312c22a`, ZARC-Studio both
  `6c5e8bd8811b950df7252a5e7bb46bd9cebf5b34`, OAIF both `fbdf6ccce781694cf2b264454613baedb583bb62`. The
  durable rule for contributors, which is the only part worth storing: **`main` and `pre-main` are
  independent refs that may converge or diverge at any time, so target and verify the branch you are
  actually working against, and read both heads rather than inferring one from the other.** No SHA pair
  is restated here, because any pair published here would be a snapshot that decays with the next merge.
  This repository is genuinely single-trunk — `main` at `e14f9a252bf28a777980379960cce6096c4b7511` with no
  `pre-main` head, confirmed by the same command — and that is a structural property, not a measurement
  of a moving tip.
- SPDX license-header coverage on workflow files is **complete in all four repositories**, re-measured
  2026-12-21 by enumerating each repository's workflow files at `main` and testing the first five lines of
  every one for `SPDX-License-Identifier:`: ZARC **59 of 59**, ZARC-Studio **27 of 27**, this repository
  **1 of 1**, and OAIF **8 of 8**. The OAIF denominator was recorded as "7 of 7" one pass ago and as
  "3 of 3" before that; its workflow set is still growing, so treat the numerator/denominator pair as a
  re-measurement target and use the command below rather than the numbers. Re-derive with
  `git -C <repo> ls-tree -r --name-only origin/main -- .github/workflows | grep -E '\.ya?ml$' | while read f; do MSYS_NO_PATHCONV=1 git -C <repo> show "origin/main:$f" | head -5 | grep -q 'SPDX-License-Identifier:' || echo "MISSING $f"; done`
  (on Git Bash, `git show origin/main:$f` needs `MSYS_NO_PATHCONV=1` or the colon is rewritten to a path
  separator and every file silently reads as unlabelled — an earlier attempt at this measurement returned
  "0 of N" for that reason, not because headers were absent).
  The identifier split re-measured with the same enumeration: `Apache-2.0` in all of ZARC-Studio, OAIF and
  this repository; ZARC's set is `MIT` in 58 of 59 files, its `shared-free-quality-review.yml` caller being
  the single `Apache-2.0` exception, so the divergence is within ZARC's own set rather than a gap in OAIF.
  Neither is a defect owned by this repository: header coverage is repository-local. Follow each
  repository's own licensing policy when adding headers; do not assume one identifier applies estate-wide.

## Developer Certificate of Origin (required, all four repositories)

`web_commit_signoff_required` is **enabled on ZARC, ZARC-Studio, OAIF and this repository** (measured
2026-12-21 with `gh api repos/zarc-labs/<repo> --jq .web_commit_signoff_required`, returning `true` for
all four). Consequences for a contribution anywhere in the estate: every commit must carry a
`Signed-off-by:` trailer, so create it with `git commit -s`, and a push lacking signoff is **rejected by
the platform** rather than flagged in review. This document did not mention the requirement until now,
which meant a contributor could only discover it by having a push refused.

## Security

Use the reporting routes in [SECURITY.md](SECURITY.md). Do not open public issues for vulnerabilities.

Provenance: DELEGATED_AGENT_DOTGITHUB_PROPER_2026-12-21, corrected by DELEGATED_AGENT_OPT_2026-12-21. Organization-wide figures were re-measured against the live remote on those dates; where a figure moved, the superseded value is retained in place so the correction history stays readable. Note the class of defect this file twice fell into: it published a branch-tip pair as a fact, and the pair had changed before the correction landed, so branch-model statements here are now written as rules with the re-derive command rather than as stored SHAs. Agent authorship is a provenance label, not an independent human review; no reviewer, approver or review date is recorded here because none was supplied.

A second 2026-12-21 pass, recorded under the `DELEGATED_AGENT_OPT_2026-12-21` label the wave directive mandates, attacked a different defect class in this file: **assurance sentences written so that no measurement could refute them**. Five were rewritten here — the claim that review routing "is being formalized as the team grows", the claim that an issue must be opened first "so the owner can confirm scope", the claim that each repository has self-contained workflows "for everything it needs to reach its own verdict", the claim that further sharing is "a pending governance decision", and the inference from a dispatch-only caller to "no repository's required verdict depends on it" — each replaced by a platform reading, a file count, a cited `file:line` guard, or an explicit statement that nothing enforces the claim. The same pass left the `CODEOWNERS` question exactly as found: this repository has none, and creating one records human review authority this pass is not authorized to assert. Hedged sentences inside `CODE_OF_CONDUCT.md` ("promptly and fairly", "when appropriate", "appropriate and fair") were **not** rewritten: measured against the published Contributor Covenant v2.1 text on 2026-12-21, every one of them is verbatim upstream normative language, and editing upstream text while the Attribution section continues to declare it would make the divergence invisible rather than falsifiable.
