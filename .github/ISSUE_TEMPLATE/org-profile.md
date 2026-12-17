name: Organization profile or org-wide matter
description: Profile content, community documents, or organization-level governance for zarc-labs. Project work belongs in the project repositories.
title: "[org]: "
labels: []
body:
  - type: markdown
    attributes:
      value: |
        For ZARC, ZARC-Studio, or OAIF project work, open an issue in that repository instead.
  - type: input
    id: area
    attributes:
      label: Affected area
      description: Which file or section of this repository (or which org-wide topic) does this concern?
    validations:
      required: true
  - type: textarea
    id: description
    attributes:
      label: Description
      description: Describe the proposed change or question. State the motivation and any constraints.
    validations:
      required: true
  - type: checkboxes
    id: checks
    attributes:
      label: Before submitting
      options:
        - label: This is an organization-wide matter, not project-specific work for ZARC, ZARC-Studio, or OAIF.
          required: true
        - label: This is not a security vulnerability (those use the routes in SECURITY.md).
          required: true