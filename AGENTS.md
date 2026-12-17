# ESPHome Devices — Project Instructions (`AGENTS.md`)

> Workspace baseline automatically loaded for every task in `esphome-devices`. Extends [`.github/AGENT.md`](.github/AGENT.md) with ESPHome monorepo conventions, naming standards, tooling gates, and release workflows.
> For multi-step workflows, see [`.agents/skills/new-device/SKILL.md`](.agents/skills/new-device/SKILL.md) and [`.agents/skills/release-workflow/SKILL.md`](.agents/skills/release-workflow/SKILL.md).

---

## 1. Monorepo Snapshot & Runtime Baseline

- **Scope**: Unified ESPHome firmware monorepo (`common/packages/` + `devices/<slug>/`).
- **Active Devices**:
  - `devices/pellet-level/` (`Wemos D1 Mini ESP8266` + `VL53L0X ToF`, `esphome.project: pasmimmo.pellet-level`)
  - `devices/smart-display/` (`SP-ESP32-S3-1.28-BOX`, `esphome.project: pasmimmo.smart-display`)
- **ESPHome & Tooling Baseline**: **ESPHome `>= 2026.12.0`** on **Python `3.12`** (`.venv/` managed via `uv`, see [`docs/en/development.md`](docs/en/development.md)).
- **Language Policy**:
  - Reply to the user in their language (typically Italian).
  - **Strictly English** for all code, YAML, C++ lambdas, comments, Home Assistant examples/blueprints, `AGENTS.md`, `.github/AGENT.md`, skills, `CHANGELOG.md`, `TASK_PROGRESS.md`, PRs, and commit messages.
  - **Bilingual EN + IT** ONLY for user documentation (`README.md` / `docs/en/` in English, `docs/it/` in Italian).

---

## 2. Strict Naming Standard (`kebab-case`)

1. **Folders, device slugs, YAML filenames, docs, assets, workflows, skills**: strictly **`kebab-case`** lowercase (e.g. `devices/smart-display/packages/pellet-sensor.yaml`, `smart-display-standalone.yaml`). Never use PascalCase or mixed separators.
2. **Standard GitHub root/community files** retain standard uppercase names: `README.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `LICENSE`, `AGENTS.md`, `.github/AGENT.md`, `.github/SECURITY.md`, `.github/PULL_REQUEST_TEMPLATE.md`.
3. **Python modules/tests** follow PEP 8 `snake_case` (e.g. `.dev-tools/sync_standalone.py`, `.dev-tools/tests/test_sync_standalone.py`).
4. **YAML internal identifiers** (`id:`, `substitutions:` keys, `packages:` keys) use `snake_case` (e.g. `device_name`, `wifi_signal_db`).
5. **Modern ESPHome entity naming**: never prefix entity `name:` with `${friendly_name}` or repeat the device name inside entity names (use `name: "Battery"`, `name: "Level"`, `name: "Backlight"`). Let Home Assistant compose `<Friendly Name> <Entity Name>`.

---

## 3. Architecture & Single Source of Truth

| Path | Responsibility |
| :--- | :--- |
| `common/packages/base-network.yaml` | Shared `logger`, `ota`, `safe_mode`, `wifi` (`WPA2` + fallback AP), and `captive_portal`. |
| `common/packages/diagnostics.yaml` | Shared `wifi_signal`, `uptime`, `wifi_info`, `version`, `restart`, and `safe_mode` buttons. |
| `devices/<slug>/device.yaml` | Manifest consumed by `.dev-tools/sync_standalone.py` and CI discovery. |
| `devices/<slug>/<slug>.yaml` | Modular entrypoint declaring `substitutions:` and `packages:`. |
| `devices/<slug>/<slug>-standalone.yaml` | **Auto-generated** monolithic config. **NEVER edit manually.** |
| `.dev-tools/` | Internal generator, semantic comparator, `check.ps1`, tests, and `TASK_PROGRESS.md`. |

### Critical Invariants
- **Single Source of Truth**: Whenever modifying `common/packages/*.yaml`, `devices/<slug>/<slug>.yaml`, or `devices/<slug>/packages/*.yaml`, immediately run:
  ```powershell
  .\.venv\Scripts\python.exe .dev-tools\sync_standalone.py --all
  ```
- **Preserve Diagnostics IDs**: `devices/smart-display/packages/ui.yaml` references `id(ip_address)`, `id(wifi_ssid)`, `id(wifi_signal_db)`, `id(uptime_sensor)`. Never rename those IDs in `common/packages/diagnostics.yaml`.
- **No `api:` in `common/packages/`**: `smart-display` customizes `api:` with `reboot_timeout: 0s` and `actions:`; keep `api:` in each device's packages to avoid non-list YAML merge conflicts.
- **No Secrets**: Never commit `secrets.yaml`. Use `secrets.yaml.example` during local/CI validation.
- **Modern Home Assistant YAML**: All examples and blueprints MUST use `triggers:`, `conditions:`, `actions:`, and `action:` (never legacy `trigger:`/`service:`).

---

## 4. Mandatory Verification Before Finalizing Any Change

Run the full local quality gate after the final edit:

```powershell
.\.dev-tools\check.ps1
```

This runs `pytest`, `ruff check`, `yamllint`, `sync_standalone.py --all --check`, and `esphome config` + semantic diff for every device.
