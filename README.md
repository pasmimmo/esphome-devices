# ESPHome Devices Monorepo

> **[Versione Italiana](docs/it/readme.md)** | **English**

[![ESPHome Monorepo CI](https://github.com/pasmimmo/esphome-devices/actions/workflows/ci.yml/badge.svg)](https://github.com/pasmimmo/esphome-devices/actions/workflows/ci.yml)
[![Super-Linter](https://github.com/pasmimmo/esphome-devices/actions/workflows/super-linter.yml/badge.svg)](https://github.com/pasmimmo/esphome-devices/actions/workflows/super-linter.yml)
[![ESPHome Version](https://img.shields.io/badge/ESPHome-2026.12%2B-blue.svg)](https://esphome.io)
[![Home Assistant](https://img.shields.io/badge/Home%20Assistant-2026.12%2B-41BDF5.svg)](https://home-assistant.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A unified, production-grade **ESPHome** monorepo containing custom smart home device firmwares built with shared networking/diagnostics packages, automated single-file standalone YAML generation, Architecture Decision Records (ADRs), Home Assistant integrations, and bilingual documentation (EN + IT).

---

## Device Catalog

| Device | Hardware | Key Capabilities | Docs & Firmware |
| :--- | :--- | :--- | :--- |
| **Pellet Level Monitor**<br>(`pellet-level`) | Wemos D1 Mini (`ESP8266`) + `VL53L0X` ToF Laser | Dual-stage anti-dust filter (`median` + `SMA`), live flash calibration, kg estimate, hysteresis reserve alert, optical fault detection | [README](devices/pellet-level/README.md) · [IT](devices/pellet-level/docs/it/readme.md) · [Standalone](devices/pellet-level/pellet-level-standalone.yaml) |
| **Smart Display**<br>(`smart-display`) | `SP-ESP32-S3-1.28-BOX` (`ESP32-S3` + `GC9A01A` + `CST816D` + `ES8311`) | LVGL 8 circular UI @ 80 MHz SPI, LIFO 10-card notification carousel, TTS speaker with GPIO46 power gating, live weather, passive BLE proxy | [README](devices/smart-display/README.md) · [IT](devices/smart-display/docs/it/readme.md) · [Standalone](devices/smart-display/smart-display-standalone.yaml) |

### Visual Showcase

<table>
  <tr>
    <td align="center" width="50%">
      <a href="devices/pellet-level/README.md"><img src="devices/pellet-level/assets/banner.png" alt="Pellet Level Monitor" /></a><br>
      <b><a href="devices/pellet-level/README.md">Pellet Level Monitor (ESP8266 + VL53L0X)</a></b>
    </td>
    <td align="center" width="50%">
      <a href="devices/smart-display/README.md"><img src="devices/smart-display/assets/banner.png" alt="Smart Display ESP32-S3" /></a><br>
      <b><a href="devices/smart-display/README.md">Smart Display (ESP32-S3 + LVGL 8)</a></b>
    </td>
  </tr>
</table>

---

## Better Together

Each device works **100% independently** with Home Assistant, using its own standalone examples inside `devices/<slug>/examples/`. When paired together, Home Assistant can route events between them — for example, showing low-pellet reserve cards and daytime TTS alerts from `pellet-level` directly on `smart-display` (see the **[Better Together Guide](docs/en/better-together.md)** and [`examples/better-together/pellet-level-smart-display.yaml`](examples/better-together/pellet-level-smart-display.yaml)):

```mermaid
flowchart LR
    TOF["VL53L0X ToF<br>Pellet Hopper"] -->|"I2C @ 100kHz"| PL["pellet-level<br>(ESP8266)"]
    PL -->|"Native API"| HA["Home Assistant"]
    BLE["BLE Sensors<br>(Mi Flora, BTHome)"] -->|"Passive BLE"| SD["smart-display<br>(ESP32-S3)"]
    SD -->|"Proxied BLE + Battery"| HA
    HA -->|"Notifications + TTS + Weather"| SD
```

---

## Repository Structure

```text
esphome-devices/
├── common/packages/               # Shared ESPHome packages (base-network, diagnostics)
├── devices/
│   ├── pellet-level/              # Pellet stove hopper ToF monitor (ESP8266)
│   └── smart-display/             # 1.28" circular LVGL notification & TTS display (ESP32-S3)
├── examples/better-together/      # Optional cross-device Home Assistant automations
├── docs/
│   ├── en/                        # English development, better-together & onboarding guides
│   └── it/                        # Italian documentation mirrors
├── .dev-tools/                    # Standalone YAML generator, check.ps1 & pytest suite
├── .github/                       # Matrix CI, Super-Linter, Dependabot, Issue/PR templates
├── AGENTS.md                      # AI agent governance & monorepo invariants
└── secrets.yaml.example           # Credential template (never commit secrets.yaml)
```

---

## Local Development & Verification

This repository uses **`uv`** and **Python 3.12** for local validation (`esphome`, `yamllint`, `ruff`, `pytest`).

```powershell
# 1. Create Python 3.12 environment and install tools
uv venv --python 3.12 .venv
uv pip install --python .venv\Scripts\python.exe -r requirements-ci.txt

# 2. Run all quality gates (pytest, ruff, yamllint, standalone sync, esphome config + semantic diff)
.\.dev-tools\check.ps1
```

Read the complete setup and flashing guide in **[Local Development Setup (EN)](docs/en/development.md)** or **[Guida Sviluppo Locale (IT)](docs/it/development.md)**, and see **[Contributing Guidelines](CONTRIBUTING.md)** before opening a Pull Request.
