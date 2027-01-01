---
type: Service
id: https://w3id.org/lmodel/nist-ai-600-1/knowledge/workflows/knowledge-registrar
genre: reference
title: Knowledge registrar (knowledge-registrar.yaml)
description: "The gate on the bundle: it validates the bundle on each pull request that touches it and weekly, and checks that each `human:` event a pull request adds, changes or removes is backed by an approval or a signature. It never judges whether content is true."
resource: .github/workflows/knowledge-registrar.yaml
references:
  - https://w3id.org/lmodel/nist-ai-600-1/knowledge/playbooks/knowledge-sources
sources:
  - id: knowledge-registrar.yaml
    resource: .github/workflows/knowledge-registrar.yaml
    title: the header comment
generated:
  by: process:ktl-librarian
  at: "2027-01-01T13:52:05Z"
status: draft
---

# Knowledge registrar (knowledge-registrar.yaml)

The workflow keeps the bundle's records well-formed. It runs `lokf validate --check-refs` and the conventions script.[^knowledge-registrar.yaml]

On a pull request, each `human:<id>` event the diff adds, changes or removes must come from someone who approved it or signed the commit. None of its jobs can write to the repository, and it runs no agent.[^knowledge-registrar.yaml]

[^knowledge-registrar.yaml]: .github/workflows/knowledge-registrar.yaml, the header comment
