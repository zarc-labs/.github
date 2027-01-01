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

The [repository inventory](repositories.json) defines the coordinated estate and
the frozen contract identity. The coordination check resolves the official release tag, verifies its
commit and tree, and checks the contract version exactly. An aggregate release or qualification
is not claimed before the product gates are satisfied.
