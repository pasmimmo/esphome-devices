# Task Progress & Engineering Backlog

Tracks completed milestones, architectural decisions, and pending follow-ups for `esphome-devices`.

---

## Completed

- [x] **Local Tooling**: Provisioned `.venv` via `uv` with Python `3.12.14` (`esphome 2026.12.1`, `yamllint 1.38.0`, `ruff 0.17.7`, `pytest 9.2.0`).
- [x] **Repository Foundation**: Initialized clean Git repo on `develop` with `.gitignore`, `pyproject.toml`, `.ruff.toml`, `.yamllint.yml`, `requirements-ci.txt`, `secrets.yaml.example`, `LICENSE`, `CODE_OF_CONDUCT.md`.
- [x] **Shared ESPHome Layer**: Created `common/packages/base-network.yaml` and `common/packages/diagnostics.yaml` with modern entity naming and `safe_mode` recovery.
- [x] **Data-Driven Generator & Tests**: Built `.dev-tools/sync_standalone.py`, `.dev-tools/compare_esphome_config.py`, `.dev-tools/tests/test_sync_standalone.py`, and `.dev-tools/check.ps1`.
- [x] **Migrated `devices/pellet-level/` (`v2.0.0`)**: Adopted `kebab-case` & modern entity naming, shared `common/packages/`, modern Home Assistant examples, and consolidated bilingual docs (`docs/en/`, `docs/it/`).
- [x] **Migrated & Modernized `devices/smart-display/` (`v2.0.0`)**: Upgraded to `min_version: 2026.12.0` + `esphome.project`, added `safe_mode` + `captive_portal` + `WPA2`, fixed `devices.esphome.io` 19-GPIO pinout table, added `isnan` guards in `debug_page`, disabled `i2c_audio` boot scan, parameterized delete modal labels, migrated HA blueprint & examples to modern syntax, and consolidated bilingual docs (`docs/en/`, `docs/it/`).
- [x] **CI/CD & Agent Governance**: Configured SHA-pinned `.github/workflows/ci.yml` & `super-linter.yml`, `dependabot.yml`, `SECURITY.md`, Issue/PR templates, `AGENTS.md`, `.github/AGENT.md`, and `.agents/skills/`.
- [x] **Standalone Home Assistant Examples**: Standardized per-device Home Assistant examples (`automations.yaml` list format without `automation:` package wrapper), keeping each device 100% independent.
- [x] **Cleanup & Verification**: Removed legacy local source copies and verified all 5 quality gates via `.dev-tools/check.ps1`.
- [x] **`smart-display` `v2.1.0` — Step 1 (Battery Arc, DND, Clear Action & Simplified Notifications)**: Implemented `wifi_power_save_mode: LIGHT`, bezel `battery_arc`, `dnd_mode` switch, `clear_notifications` API action, smooth `FADE_IN` transitions, and streamlined `send_notification(message, timeout, critical)`. Hardware-verified.
- [x] **`smart-display` `v2.1.0` — Step 2 (8-Slot Widget Carousel, Symmetric Navigation & `flash_chip: generic`)**: Added `flash_chip: generic`, `widget_page` (8-slot circular carousel with LVGL 9 pagination dots), `font_widget_value`, `update_widget` (`slot: 1..8`), `clear_widgets`, symmetric vertical touch gestures (Home ↓ = Notifications / ↑ = Home, Notifications ↓ = Clear All; Home ↑ = Widgets / ↓ = Home), customizable `empty_notifications_text`, and `page_return_timeout: 300s`. Hardware-verified.
- [x] **`smart-display` `v2.1.0` — Step 3 (16MB Flash, ES8311 Mic, `okay_nabu` & Assist / Gemini)**: Enabled `flash_size: 16MB`, full-duplex 16 kHz ES8311 analog mic (`GPIO10`, `use_microphone: false`), `micro_wake_word` (`okay_nabu`), `voice_assistant`, `Mute Microphone` switch, and LVGL `voice_page`. Hardware-verified.

## Next Steps (Remote GitHub Setup — User Action)

- [ ] Create remote repository `pasmimmo/esphome-devices` on GitHub and push `develop`.
- [ ] Open PR `develop` -> `main` and verify all GitHub Actions CI checks pass (`quality`, `validate`, `compile`, `Super-Linter`).
- [ ] Archive legacy repositories (`pasmimmo/esphome-pellet-level`, `pasmimmo/SmartDisplay`) with a redirect banner in their READMEs (do not delete, to preserve external PR #1916 and legacy links).
- [ ] Update `esphome/devices.esphome.io` PR #1916 with the corrected GPIO pinout table from `devices/smart-display/docs/en/community/devices-esphome-io-submission.md`.
