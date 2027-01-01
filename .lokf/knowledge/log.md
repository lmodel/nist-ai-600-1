# Change Log

## 2027-01-01

* **Changed**: the librarian's schedule fires daily now, with a scheduled run going ahead on one weekday the repository's ID or `KNOWLEDGE_LIBRARIAN_DAY` picks, per the workflow's header comment.
* **Changed**: the registrar now checks a `human:` event the pull request changes or removes too, not only a new one, per the workflow's header comment.
* **Changed**: the Copilot skill zip is now conditional on `KNOWLEDGE_M365_ENABLED`, and the release also carries an evidence table and signed build provenance, per the workflow's header comment.
* **Changed**: the sync workflow now runs daily, not weekly, and gained a fourth job, `lock`, that re-resolves the dependency lock before publishing, per the workflow's header comment.
* **Changed**: the watch now closes its issue on a passing run and tolerates one unanswered source before the run fails, per the workflow's own header comment.
* **Changed**: `SECURITY.md` now names two release assets, not three; the Copilot skill zip became conditional on `KNOWLEDGE_M365_ENABLED` in `knowledge-release.yaml`.
* **Changed**: added `.lokf/schema/run-record.yaml` and `.lokf/runs/` to the exclusions, both added to the repository since this map was last generated.

## 2026-11-15

* **Changed**: sources and text follow the move of `.github/release` to `.release`.
* **Changed**: The concepts that state the project's Python floor or its test matrix say 3.11, since the project no longer supports Python 3.10.
* **Changed**: The documentation site and the sources map describe the Hugo build that replaced the Astro one.
* **Changed**: The concepts that cite the knowledge website describe the Hugo site that replaced the Astro one, set by `website/site.toml`.

## 2026-11-06

* **Changed**: `lokf.yaml` and `nist-ai-600-1.yaml` moved into `.lokf/schema/`, where KTL v0.62.0 keeps a sidecar's schema files, and the concepts that name them follow.

## 2026-11-05

* **Changed**: Upstream watch (upstream-watch.yaml). The script now limits a redirect's host and the size of a download.
* **Changed**: lmodel/nist-ai-100-1. The vendored modules and copies now come from its branch's latest commit.
* **Changed**: lmodel/nist-ai-100-1. The vendored modules and copies now come from a later commit of its branch.
* **Removal**: the sidecar's first example service.
* **Removal**: the sidecar's second example service.
* **Added**: Knowledge librarian (knowledge-librarian.yaml).
* **Added**: Knowledge registrar (knowledge-registrar.yaml).
* **Added**: Knowledge release (knowledge-release.yaml).
* **Added**: Knowledge sync (knowledge-sync.yaml).
* **Added**: Knowledge website (knowledge-website.yaml).
* **Added**: Lint and docs (lint-and-docs.yaml).
* **Added**: Semantic release (semantic-release.yml).
* **Added**: Build and test (main.yaml).
* **Added**: Release.
* **Added**: Documentation site.
* **Added**: Adapt copy.
* **Added**: AI covenant.
* **Added**: Security policy.
* **Added**: Generated artefacts.
* **Added**: Regenerate and test.
* **Added**: Neighbours' adapt copies.
* **Added**: Example data.
* **Added**: NIST AI 600-1, the Generative AI Profile.
* **Added**: lmodel/nist-ai-100-1.
* **Added**: nist-ai-600-1 LinkML schema.
* **Added**: Risks module.
* **Added**: Actions module.
* **Added**: Considerations module.
* **Added**: Vendored AI RMF modules.
* **Added**: The catalogue.
* **Added**: Copy of the upstream.
* **Added**: The schema's adapt copy.
* **Added**: Confabulation.
* **Added**: Where each part comes from.
* **Added**: Faults in the publication.
* **Added**: Modelling choices.
* **Added**: Scope.
* **Added**: Mappings.
* **Added**: Generative AI (GAI).
* **Added**: GAI risk.
* **Added**: Suggested action.
* **Added**: Primary consideration.
* **Added**: AI red-teaming.
* **Added**: Provenance data tracking.
* **Added**: AI incident.
* **Added**: Upstream watch (upstream-watch.yaml).
* **Added**: Rebuild the catalogue.
* **Added**: Move to another edition.
* **Added**: Licence and attribution.
* **Added**: Knowledge sources map.
* **Initialization**: Scaffolded the LOKF bundle for nist-ai-600-1 with placeholder
  services. Real concepts to follow.
