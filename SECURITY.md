# Security policy (zarc-labs organization)

This repository is the organization profile. It documents where to report security concerns for each ZARC Labs repository. There is no organization-wide triage team, SLA, or staffed monitoring; the owner currently reviews reports on a best-effort basis.

## Reporting a vulnerability

Do not open a public issue for a suspected vulnerability. Use the reporting route documented for the affected repository:

| Repository | Reporting route |
| --- | --- |
| [ZARC](https://github.com/zarc-labs/ZARC) | [GitHub private vulnerability reporting](https://github.com/zarc-labs/ZARC/security/advisories/new), as documented in [ZARC/SECURITY.md](https://github.com/zarc-labs/ZARC/blob/main/SECURITY.md). Include the affected commit, scope, and sanitized reproduction information. |
| [ZARC-Studio](https://github.com/zarc-labs/ZARC-Studio) | As documented in [ZARC-Studio/SECURITY.md](https://github.com/zarc-labs/ZARC-Studio/blob/main/SECURITY.md) (including the contact address published there). |
| [OAIF](https://github.com/zarc-labs/OAIF) | OAIF has not published a verified private reporting channel; its [governance maintenance draft](https://github.com/zarc-labs/OAIF/blob/main/governance/maintenance-and-participation-draft.md) records this explicitly. For confidential concerns, open a private security advisory on the repository (repository Settings > Security > Advisories) or contact the owner through GitHub. |
| This profile repository (`.github`) | Open a private security advisory on this repository. |

When private vulnerability reporting is not enabled for a repository, use the GitHub private security advisory route; it requires no separate contact address.

Keep credentials, supplier exports, and vehicle or test data out of public issues and advisories.

## Scope notes

- No response-time commitment (SLA) exists for the organization; each repository's own policy governs expectations where one is published.
- Security and evidence-scope concerns should be reported separately from product acceptance; none of the estate's projects claims production qualification.