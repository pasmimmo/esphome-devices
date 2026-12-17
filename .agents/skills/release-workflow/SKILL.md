---
name: release-workflow
description: >-
  Use this skill when preparing, validating, opening a PR for, or publishing a
  per-device release in esphome-devices (e.g., pellet-level-v2.0.0 or
  smart-display-v2.0.0), including CI verification, GitHub Release creation,
  and develop synchronization.
---

# Release Workflow (`develop` -> `main` -> GitHub Release)

Because `esphome-devices` hosts multiple independent device firmwares, releases and tags are scoped per device: `<device-slug>-vX.Y.Z`.

## 1. Reconnaissance

1. Confirm working tree is clean on `develop` (`git fetch origin --tags && git status`).
2. Find the latest tag for the target device: `git tag -l "<device-slug>-v*" --sort=-v:refname`.
3. Classify the SemVer bump (`MAJOR` / `MINOR` / `PATCH`) based on changes since that tag.

## 2. Prepare Release on `develop`

1. Update `esphome.project.version` in `devices/<device-slug>/packages/core.yaml` to `"X.Y.Z"`.
2. Regenerate standalone YAML:
   ```powershell
   .\.venv\Scripts\python.exe .dev-tools\sync_standalone.py --device <device-slug>
   ```
3. Finalize `devices/<device-slug>/CHANGELOG.md` with `## [X.Y.Z] - YYYY-MM-DD` in **English**.
4. Verify `devices/<device-slug>/README.md`, `docs/en/`, `docs/it/`, and `.dev-tools/TASK_PROGRESS.md` match the release.

## 3. Pre-PR Quality Gates

Run `.\.dev-tools\check.ps1` after the final edit, then commit with SSH signing and push `develop`.

## 4. Open PR & Wait for CI

1. Open PR targeting `main` from `develop` using `.github/PULL_REQUEST_TEMPLATE.md` with an English summary.
2. Wait for all CI checks (`quality`, `validate`, `compile`, `Super-Linter`) to pass.
3. **STOP** and report to the user. NEVER run `gh pr merge` yourself.

## 5. Post-Merge Release & Sync (After User Merges PR)

1. Fetch `origin` and confirm CI succeeded on `main`.
2. Verify `<device-slug>-vX.Y.Z` does not already exist (`git ls-remote --tags origin refs/tags/<device-slug>-vX.Y.Z`).
3. Create the GitHub Release targeting the `main` merge commit with English notes:
   ```powershell
   gh release create "<device-slug>-vX.Y.Z" --target <main_merge_sha> --title "<device-slug> vX.Y.Z - <Summary>" --notes-file <notes_file>
   ```
4. Fast-forward `main` and merge `origin/main` into `develop`, then push `develop`.
