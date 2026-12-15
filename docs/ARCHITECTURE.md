# DWD Nexus architecture

The directory is a small JSON list rendered into the README. Only reviewed public repositories belong in the link allowlist. Check the destination and its current visibility before adding one. Keep prototypes without public destinations unlinked. The validator checks formatting and local files offline.

## Repository boundaries

DRIP Studio owns the browser compiler and CLI. Preserve the Python implementation independently until common fixtures establish compatibility. Evaluate React primitives on web and native controls separately. Transfer behavior through documented inputs and tests. Check provenance and licenses before copying catalogs or code.

Doughjo and Living Brain share a design boundary for permissioned context. No user memory, prompts, keys or model sessions belong in this directory. Ghostwriter and Developer Hub have distinct data and release cycles. Research submissions need a reproducible method, permitted inputs and known limits. Keep GPLv3 image tooling in its own project.

## Limits

The validator does not discover repository visibility changes or verify remote availability. A human reviewer checks every external destination. No analytics or adoption counters are collected.

## Release review

Run the checks in [CONTRIBUTING.md](../CONTRIBUTING.md) from a clean checkout. Check the intended diff, permissions, third-party terms and release notes. Keep the current release available until the new revision passes the same checks. Revert the change by a new commit if it fails. A passing check never publishes a release or changes repository access.
