---
type: Service
id: https://w3id.org/lmodel/nist-ai-600-1/knowledge/workflows/upstream-watch
genre: reference
title: Upstream watch (upstream-watch.yaml)
description: "The weekly check that `scripts/check_upstream_release.py` runs: other bytes at NIST's address for the publication open or update an issue and fail the run; a passing check closes the issue, and a source that does not answer is tolerated for one week before it counts as a finding."
resource: .github/workflows/upstream-watch.yaml
about:
  - https://w3id.org/lmodel/nist-ai-600-1/knowledge/references/nist-ai-600-1
sources:
  - id: upstream-watch.yaml
    resource: .github/workflows/upstream-watch.yaml
  - id: watch
    resource: scripts/check_upstream_release.py
    title: the docstring
  - id: test_watch.py
    resource: tests/test_watch.py
    title: the docstring
  - resource: .github/scripts/report-issue.sh
    title: how the issue is opened
generated:
  by: process:ktl-librarian
  at: "2027-01-01T13:52:05Z"
status: draft
---

# Upstream watch (upstream-watch.yaml)

The workflow runs every Monday, and also by hand. A passing check closes the watch's open issue, a failing check opens one or comments on the one already open, and a source that does not answer fails the run only when it did not answer the week before too.[^upstream-watch.yaml]

The script downloads the publication with no token, following a redirect only over https to that host and reading at most 20 MB, and compares its SHA-256.[^watch]

`tests/test_watch.py` runs it against stubbed downloads.[^test_watch.py]

[^upstream-watch.yaml]: .github/workflows/upstream-watch.yaml
[^watch]: scripts/check_upstream_release.py, the docstring
[^test_watch.py]: tests/test_watch.py, the docstring
