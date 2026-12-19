# Security policy (zarc-labs organization)

This repository is the organization profile. It documents where to report security concerns for each ZARC Labs repository. There is no organization-wide triage team, SLA, or staffed monitoring; the owner currently reviews reports on a best-effort basis.

## Reporting a vulnerability

Do not open a public issue for a suspected vulnerability. Use the reporting route documented for the affected repository:

| Repository | Reporting route |
| --- | --- |
| [ZARC](https://github.com/zarc-labs/ZARC) | [GitHub private vulnerability reporting](https://github.com/zarc-labs/ZARC/security/advisories/new), as documented in [ZARC/SECURITY.md](https://github.com/zarc-labs/ZARC/blob/main/SECURITY.md). Include the affected commit, scope, and sanitized reproduction information. |
| [ZARC-Studio](https://github.com/zarc-labs/ZARC-Studio) | As documented in [ZARC-Studio/SECURITY.md](https://github.com/zarc-labs/ZARC-Studio/blob/main/SECURITY.md) (including the contact address published there). |
| [OAIF](https://github.com/zarc-labs/OAIF) | OAIF publishes a [SECURITY.md](https://github.com/zarc-labs/OAIF/blob/main/SECURITY.md) (blob `90879ad225305a0faf2b5c13e755609d44a4dbda` at `main eb13d1b58255692efd59f9bc05216fd3713722ec`, measured 2026-12-19 at 11:20Z), but it is conditional and names no verified channel: it says to use "the repository's private vulnerability reporting feature **if available**" or "the repository's published contact channel", and a scan of that file for an address (`git -C OAIF show origin/main:SECURITY.md`) returns none. Whether private vulnerability reporting is actually enabled cannot be read from the REST API: `gh api repos/zarc-labs/OAIF` returns no `has_vulnerability_reports` field at all (`has("has_vulnerability_reports")` is `false`), so the setting is unmeasurable from here, not confirmed off. The governance maintenance draft this row previously linked as the authority for that statement **no longer exists** — it was deleted in OAIF commit `7a9e9f7` ("feat: propose clean-sheet OAIF 2.0.0 semantic interface baseline"), so that link is dead. For confidential concerns, open a private security advisory on the repository (repository Settings > Security > Advisories) or contact the owner through GitHub. |
| This profile repository (`.github`) | Open a private security advisory on this repository. |

When private vulnerability reporting is not enabled for a repository, use the GitHub private security advisory route; it requires no separate contact address.

Keep credentials, supplier exports, and vehicle or test data out of public issues and advisories.

## Scope notes

- No response-time commitment (SLA) exists for the organization; each repository's own policy governs expectations where one is published.
- Security and evidence-scope concerns should be reported separately from product acceptance; none of the estate's projects claims production qualification.