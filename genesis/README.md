# Genesis coordination

Genesis coordinates the six ZARC Labs repositories; it does not define a product
version or a contract dialect. The [frozen OAIF release](https://github.com/zarc-labs/OAIF/releases/tag/v7.0.0)
is the only normative contract target. Product-specific simulation, transport,
runtime and hardware verification have separate requirements and evidence.

## Integration gates

- Validate native admission and deterministic refusal against the complete released
  portable corpus.
- Preserve valid engineering workflows, without representing runtime adapters as
  contract conformance.
- Integrate each repository through its `pre-main` branch, verify the exact
  candidate with hosted CI, and promote only validated revisions.
- Maintain source identity and individual outcomes in CI evidence. Independent
  review, hardware qualification, interoperability, and publication authorization
  require separate evidence and decisions.

## Repository inventory

The [repository inventory](repositories.json) is the single machine-readable
statement of the coordinated estate: one row per repository with its responsibility,
its default branch, whether it is archived, and the release published on that default
branch. `measuredAt` and `measure` name the date and the command the figures came from,
because a release matrix outlives its accuracy on its own; re-derive with

```sh
gh repo list zarc-labs --json name,defaultBranchRef,pushedAt,isArchived
gh api repos/zarc-labs/<repo>/tags --jq '[.[].name]'
gh api repos/zarc-labs/<repo>/releases --jq '[.[] | select(.draft | not) | .tag_name]'
```

As measured on `measuredAt`, `OAIF` is the only repository with a published `7.0.0`
release. `publishedRelease` is therefore a statement about what is published today, not
about what the `7.0.0` baseline is intended to become: the other repositories carry
candidate work on branches that this inventory does not enumerate, because a candidate
branch name is not a release identity and moves more often than a published tag does.

The coordination check validates the inventory's shape, requires the `OAIF` row and the
pinned `contract` block to name the same release, then resolves the official tag
`v<version>` on the remote and verifies that tag's commit, its tree, and the contract
version it declares. An aggregate release or qualification is not claimed before the
product gates are satisfied.
