# ZARC Labs organization

The six repositories form an engineering ecosystem for portable contracts,
requirements, engineering tools and simulation.

| Repository | Responsibility |
| --- | --- |
| [OAIF](https://github.com/zarc-labs/OAIF) | Normative contract |
| [OAIF-verification](https://github.com/zarc-labs/OAIF-verification) | Contract regression and reference checks |
| [ZARC](https://github.com/zarc-labs/ZARC) | Engineering tools and simulation |
| [ZARC-Studio](https://github.com/zarc-labs/ZARC-Studio) | Visual engineering and simulation |
| [zarc-master-srs](https://github.com/zarc-labs/zarc-master-srs) | Requirements and traceability |
| [.github](https://github.com/zarc-labs/.github) | Organization coordination and community policy |

The responsibility wording above is copied from
[genesis/repositories.json](genesis/repositories.json), which is the machine-readable
inventory the coordination check validates; change that file first. `OAIF` is the only repository with a published `7.0.0` release, and each
repository's published release is recorded there rather than repeated here.

The sole contract target is the [frozen OAIF release](https://github.com/zarc-labs/OAIF/releases/tag/v7.0.0).
See [Genesis coordination](genesis/README.md) for the current integration gates and
the exact source identity. A contract conformance result is not runtime or hardware
qualification or product release approval.

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md) for
contribution and vulnerability reporting routes.
