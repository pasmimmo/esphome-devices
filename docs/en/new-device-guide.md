# Adding a New Device to `esphome-devices`

Follow this checklist when onboarding a new ESPHome device into the monorepo:

1. **Choose a `kebab-case` slug** (e.g., `energy-meter`) and create `devices/<slug>/`.
2. **Create `devices/<slug>/device.yaml`** defining `slug`, `title`, `entrypoint`, `standalone`, `platform`, and `section_groups`.
3. **Create modular YAML**:
   - `devices/<slug>/<slug>.yaml` with all `substitutions:` and `packages:` (`core`, `../../common/packages/base-network.yaml`, device-specific packages, `../../common/packages/diagnostics.yaml`).
   - Keep `api:` inside `packages/core.yaml` (not in `common/`).
   - Set `esphome.min_version: 2026.12.0` and `esphome.project: {name: "pasmimmo.<slug>", version: "1.0.0"}`.
   - Use modern ESPHome entity names without repeating `${friendly_name}`.
4. **Generate the standalone YAML**:
   ```powershell
   .\.venv\Scripts\python.exe .dev-tools\sync_standalone.py --device <slug>
   ```
5. **Add bilingual docs & examples**:
   - `devices/<slug>/README.md` + `CHANGELOG.md`
   - `devices/<slug>/docs/en/` (`quickstart.md`, `hardware.md`, `architecture-decisions.md`, `troubleshooting.md`)
   - `devices/<slug>/docs/it/` (`readme.md`, `quickstart.md`, `hardware.md`, `troubleshooting.md`)
   - `devices/<slug>/examples/home-assistant/` using modern Home Assistant YAML (`triggers:`, `conditions:`, `actions:`).
6. **Register the device** in root `README.md`, `docs/it/readme.md`, `.github/ISSUE_TEMPLATE/*.yml`, `.github/PULL_REQUEST_TEMPLATE.md`, and `.github/SECURITY.md`.
7. **Validate everything** with `.\.dev-tools\check.ps1`.
