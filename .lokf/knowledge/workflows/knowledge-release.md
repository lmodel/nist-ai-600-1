---
type: Service
id: https://w3id.org/lmodel/nist-ai-600-1/knowledge/workflows/knowledge-release
genre: reference
title: Knowledge release (knowledge-release.yaml)
description: The workflow that attaches the bundle, the schema's adapt copy and an evidence table to a GitHub release, each with a checksum, plus a Copilot skill zip once `KNOWLEDGE_M365_ENABLED` is `true`. It starts by hand or, once `KNOWLEDGE_RELEASE_ENABLED` is `true`, on each published release.
resource: .github/workflows/knowledge-release.yaml
references:
  - https://w3id.org/lmodel/nist-ai-600-1/knowledge/datasets/adapt-copy
sources:
  - id: knowledge-release.yaml
    resource: .github/workflows/knowledge-release.yaml
    title: the header comment
generated:
  by: process:ktl-librarian
  at: "2027-01-01T13:52:05Z"
status: draft
---

# Knowledge release (knowledge-release.yaml)

The workflow attaches the bundle as a zip file, and the domain schema that `.lokf/justfile` names as `schema-<tag>-<name>.yaml`, each with its `.sha256` and, on a public repository, a build-provenance attestation. It also attaches an evidence table, `evidence-<tag>-<name>.tsv`, and, once `KNOWLEDGE_M365_ENABLED` is `true` and the host has installed `.lokf/m365/`, one Microsoft 365 Copilot skill zip per instructions file there. It runs no agent, and never commits or pushes.[^knowledge-release.yaml]

[^knowledge-release.yaml]: .github/workflows/knowledge-release.yaml, the header comment
