---
name: new-device
description: >-
  Use this skill when adding a new ESPHome device or implementing a new firmware
  feature in esphome-devices on branch develop, including common package reuse,
  standalone generation, bilingual docs, and local verification.
---

# New Device & Feature Workflow

Follow this checklist for every new device or non-trivial firmware change on `develop`.

## 1. Pre-Flight Git & Standards Check

1. Confirm current branch is `develop` (`git status`). Never commit directly to `main`.
2. Enforce strict `kebab-case` for device slug, directory (`devices/<slug>/`), entrypoint (`<slug>.yaml`), standalone (`<slug>-standalone.yaml`), package filenames, docs, and assets.
3. Verify current ESPHome component schemas against the installed `.venv` (`.\.venv\Scripts\esphome.exe version`) or official ESPHome docs before using unfamiliar platforms.

## 2. Implementation Checklist

1. **Reuse `common/packages/`**:
   - Include `../../common/packages/base-network.yaml` and `../../common/packages/diagnostics.yaml` unless a hardware constraint requires an override.
   - Keep `api:` inside the device's `packages/core.yaml` (or notifications package).
2. **Device Manifest & Entrypoint**:
   - Create `devices/<slug>/device.yaml` mapping every top-level YAML section used across the device's packages.
   - Set `esphome.min_version: 2026.12.0` and `esphome.project: {name: "pasmimmo.<slug>", version: "1.0.0"}`.
   - Use modern entity naming without repeating `${friendly_name}`.
3. **Generate Standalone YAML**:
   - Run `.\.venv\Scripts\python.exe .dev-tools\sync_standalone.py --device <slug>` (never hand-edit `*-standalone.yaml`).
4. **Bilingual Documentation & HA Examples**:
   - Add English docs under `devices/<slug>/README.md`, `CHANGELOG.md`, `docs/en/` (`quickstart.md`, `hardware.md`, `architecture-decisions.md`, `troubleshooting.md`).
   - Add Italian user docs under `devices/<slug>/docs/it/` (`readme.md`, `quickstart.md`, `hardware.md`, `troubleshooting.md`).
   - Use modern Home Assistant YAML (`triggers:`, `conditions:`, `actions:`) in `examples/home-assistant/`.
   - Register the new device in root `README.md`, `docs/it/readme.md`, `.github/ISSUE_TEMPLATE/*.yml`, `.github/PULL_REQUEST_TEMPLATE.md`, and `.github/SECURITY.md`.

## 3. Verification & Commit

1. Run `.\.dev-tools\check.ps1` and ensure all 5 gates pass.
2. Update `.dev-tools/TASK_PROGRESS.md`.
3. Commit on `develop` with SSH signing active (never `--no-gpg-sign`).
