# Changelog

All notable changes to **Pellet Level Monitor** (`Wemos D1 Mini ESP8266 + VL53L0X ToF`) are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [2.0.0] - 2026-12-17

### Changed
- **Monorepo Consolidation & Naming Standardization**:
  - Migrated into `pasmimmo/esphome-devices` under `devices/pellet-level/` using strict `kebab-case` file/folder naming (`pellet-level.yaml`, `pellet-level-standalone.yaml`, `packages/pellet-sensor.yaml`).
  - Updated `device_name` to `pellet-level`, `friendly_name` to `Pellet Level`, and `esphome.project.name` to `pasmimmo.pellet-level`.
  - **BREAKING (Entity IDs)**: Adopted modern ESPHome entity naming without repeating device prefixes (`sensor.pellet_level_level`, `sensor.pellet_level_remaining`, `binary_sensor.pellet_level_low_reserve`, etc.) and updated `examples/home-assistant/` accordingly.
- **Shared Common Layer (`common/packages/`)**:
  - Reused shared `common/packages/base-network.yaml` and `common/packages/diagnostics.yaml` across the monorepo, expanded automatically into `pellet-level-standalone.yaml` by `.dev-tools/sync_standalone.py`.
- **Bilingual Documentation**:
  - Consolidated `docs/` and legacy `wiki/` into `docs/en/` and `docs/it/` without duplicate pages.

---

## [1.1.0] - 2026-12-17

### Added
- Event-driven status evaluation (`update_pellet_status`) with configurable $2\%$ hysteresis (`reserve_hysteresis_pct`).
- Pre-filter optical fault detection (`optical_sensor_fault`) via `on_raw_value` consecutive `NaN` counting (`tof_fault_threshold`).
- Post-refill 8-sample burst sampling (`burst_measure_pellet`) and one-click calibration buttons (`Set Current as Full (100%)`, `Set Current as Empty (0%)`).
- Explicit `safe_mode:` recovery and `Restart (Safe Mode)` button.
- Automated standalone generator (`sync_standalone.py`), semantic config diffing, and CI firmware compilation.

---

## [1.0.0] - 2026-10-25

### Added
- Initial release of **D1 Pellet Level Monitor** for Wemos D1 Mini (`ESP8266`) + `VL53L0X` ToF sensor with dual-stage `median(5)` + `SMA(6)` filtering and flash-persisted live Home Assistant calibration.
