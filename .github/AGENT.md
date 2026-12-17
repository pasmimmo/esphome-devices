# Agent Directives: Git, Quality, Testing & Planning Standards

## 1. Git Workflow, Pull Requests & Changelogs
- NEVER push directly to the `main` branch.
- All development, feature work, and routine commits MUST occur on `develop` (or feature branches derived from `develop`).
- Changes can ONLY be promoted to `main` via a Pull Request (PR) targeted from `develop`, keeping `develop` and `main` aligned in structure.
- **PR Approval & Merge Policy:** NEVER approve or merge a Pull Request yourself (`gh pr merge` is strictly forbidden unless the user has already merged it or explicitly instructs otherwise; by rule, ONLY the user approves and merges PRs). Always open the PR, verify CI checks, and stop so the user can review and merge it.
- **Commit Signing:** Global SSH signing is enabled (`commit.gpgsign=true`). NEVER bypass signing with `--no-gpg-sign`.
- **Changelog & Release Notes Language:** `CHANGELOG.md` entries, PR descriptions/changelogs, and GitHub Release notes MUST ALWAYS be written in **English**.
- **Development Tooling Isolation:** Keep internal development tools, validators, and tests inside `.dev-tools/` so device folders under `devices/` remain clean for end users.

## 2. Tag Management
- Per-device tags follow `<device-slug>-vX.Y.Z` (e.g. `pellet-level-v2.0.0`, `smart-display-v2.0.0`).
- NEVER delete, overwrite, or force-push (`git push --force`) existing Git tags unless explicitly instructed by the user.

## 3. Pre-PR Quality Gates
- Before opening any Pull Request targeting `main`, run `.dev-tools/check.ps1` (all 5 gates: `pytest`, `ruff`, `yamllint`, `sync_standalone.py --all --check`, and `esphome config` semantic parity).
- Never commit `secrets.yaml`, `.esphome/`, `.pio/`, or `.venv/`.

## 4. Code Quality & Static Analysis
- Keep Python functions in `.dev-tools/` small, typed, and low-complexity (`ruff check` clean).
- Keep ESPHome C++ lambdas defensive: always guard against `isnan(...)` and invalid calibration/state before casting or formatting.
- Maintain existing code style and preserve unrelated comments.

## 5. Planning & Task Tracking
- **Plan Confirmation for Complex Changes:** Before multi-file refactoring or adding a new device, present a concise plan/impact outline and confirm with the user.
- **Tracking File (`.dev-tools/TASK_PROGRESS.md`):** Keep `.dev-tools/TASK_PROGRESS.md` updated with completed milestones, in-progress tasks, and backlog items.
