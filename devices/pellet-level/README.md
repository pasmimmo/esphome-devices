# Pellet Level Monitor (`ESP8266` + `VL53L0X` ToF)

<p align="center">
  <img src="assets/banner.png" alt="Pellet Level Monitor Banner" width="100%" />
</p>

> **[Versione Italiana](docs/it/readme.md)** | **English**

[![ESPHome Version](https://img.shields.io/badge/ESPHome-2026.12%2B-blue.svg)](https://esphome.io)
[![Home Assistant](https://img.shields.io/badge/Home%20Assistant-2026.12%2B-41BDF5.svg)](https://home-assistant.io)
[![Architecture Decisions](https://img.shields.io/badge/Architecture-ADRs%20Documented-teal.svg)](docs/en/architecture-decisions.md)
[![Hardware](https://img.shields.io/badge/Hardware-Wemos%20D1%20Mini%20%2B%20VL53L0X-orange.svg)](docs/en/hardware.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](../../LICENSE)

**Pellet Level Monitor** is a modular, open-source **ESPHome** firmware designed for the **Wemos D1 Mini (ESP8266)** and **VL53L0X Time-of-Flight (ToF)** laser sensor to accurately track pellet stove hopper levels, remaining fuel weight in kilograms, and low-reserve alerts in **Home Assistant**.

---

## System Overview & Architecture

```mermaid
flowchart LR
    TOF["VL53L0X Laser ToF<br>(940nm Optical Ranging)"]
    D1["Wemos D1 Mini<br>(ESP8266 Dual-Stage Filter)"]
    HA["Home Assistant<br>(Dashboard & Automations)"]
    NOTIF["Alerts & Dashboard<br>(Mobile Push & Lovelace)"]

    TOF -->|"I2C @ 100kHz<br>(Raw Distance m)"| D1
    D1 -->|"Native API<br>(Level %, Weight kg, Reserve Alert)"| HA
    HA -->|"Live Calibration<br>(Full/Empty m, Capacity kg)"| D1
    HA -->|"Low Pellet Alert<br>(Push & Persistent Alerts)"| NOTIF
```

---

## Real Hardware Showcase

<p align="center">
  <img src="assets/pellet-level-components.jpg" width="31%" alt="Wemos D1 Mini and VL53L0X Components" />
  <img src="assets/pellet-level-hopper-mount.jpg" width="31%" alt="IP55 Enclosure Mounted on Hopper Grid" />
  <img src="assets/pellet-level-closed-lid.jpg" width="31%" alt="Closed Hopper Lid Cable Routing" />
</p>

| Ultra-Compact Electronics | IP55 Hopper Grid Mounting | Clean Closed-Lid Routing |
| :---: | :---: | :---: |
| **Wemos D1 Mini (USB-C)** + **CJVL53L0XV2** laser module on a mini breadboard | Sealed **IP55 junction box** housing both D1 Mini and VL53L0X (bottom aperture aligned with the metal safety grid) | Power cable routed cleanly through the recessed lid handle slot without pinching the rubber seal |

---

## Key Features

* **Optical Time-of-Flight Precision (`VL53L0X`)**: Uses a $940\text{ nm}$ Class-1 eye-safe laser with a narrow $25^\circ$ Field of View (FoV), eliminating false side-wall echoes and temperature drift typical of ultrasonic (`HC-SR04`) sensors.
* **Dual-Stage Anti-Dust Filter Pipeline**:
  * **Stage 1 (`median`, window 5):** Rejects transient optical spikes caused by airborne sawdust clouds when pouring pellets.
  * **Stage 2 (`sliding_window_moving_average`, window 6):** Smooths out pellet cone surface ripples as the auger feeds the stove.
* **Live Calibration from Home Assistant (Zero Re-Compiling)**:
  * Adjust **Full Tank Distance (`100%`)**, **Empty Tank Distance (`0%`)**, **Tank Capacity (`kg`)**, and **Low Alert Threshold (`%`)** directly from the Home Assistant UI.
  * Persisted in ESP8266 flash (`restore_from_flash: true`).
* **Remaining Fuel Weight & Hopper Status**:
  * Computes **Remaining (`kg`)** dynamically from tank capacity.
  * Exposes an event-driven **Low Reserve** alert (with $2\%$ hysteresis) and **Hopper Status** (`Full`, `OK`, `Low`, `Reserve (Refill)`, `Calibration Error`, `Sensor Fault`).
  * Detects prolonged optical lens obstruction or I2C timeouts via **Optical Sensor Fault**.
* **Instant Post-Refill Burst & One-Click Calibration**:
  * **Measure Now** runs an 8-sample rapid burst ($\approx 1.6\text{ s}$) so Median + SMA settle immediately after refilling.
  * **Set Current as Full (100%)** and **Set Current as Empty (0%)** calibrate directly from live readings.
* **Safe Mode Remote Recovery**: Includes **Restart (Safe Mode)** for OTA recovery without opening the sealed IP55 enclosure.
* **Stove EMI Immunity & Thermal Efficiency**: Runs I2C at $100\text{ kHz}$ with a bounded $100\text{ ms}$ bus timeout and Wi-Fi `power_save_mode: LIGHT`.

---

## Hardware & Wiring (`Wemos D1 Mini` ↔ `VL53L0X`)

| VL53L0X Pin | Wemos D1 Mini Pin | ESP8266 GPIO | Function |
| :---: | :---: | :---: | :--- |
| **VIN / VCC** | `3V3` | — | 3.3V Regulated Power |
| **GND** | `GND` | — | Common Ground |
| **SCL** | `D1` | `GPIO5` | I2C Clock ($100\text{ kHz}$) |
| **SDA** | `D2` | `GPIO4` | I2C Data |

See **[Hardware & Optical Mounting Guide](docs/en/hardware.md)** for cone math ($25^\circ\text{ FoV}$), IP55 enclosure mounting, and EMI notes.

---

## Quickstart

See the **[3-Step Quickstart Guide](docs/en/quickstart.md)** (or **[Guida Rapida IT](docs/it/quickstart.md)**).

1. Copy [`secrets.yaml.example`](../../secrets.yaml.example) to `secrets.yaml` and fill in `wifi_ssid` and `wifi_password`.
2. Flash either:
   * **Modular version (recommended):** [`pellet-level.yaml`](pellet-level.yaml) + [`packages/`](packages/) + [`common/packages/`](../../common/packages/)
   * **Single-file version:** [`pellet-level-standalone.yaml`](pellet-level-standalone.yaml)
3. Open the **Pellet Level** device in Home Assistant and calibrate under **Configuration**.

---

## Home Assistant Entities Exposed

With `device_name: "pellet-level"` and `friendly_name: "Pellet Level"`, ESPHome creates clean entity names prefixed automatically by the device name in Home Assistant:

| Category | Entity Name | Default Entity ID | Unit / Device Class | Description |
| :--- | :--- | :--- | :---: | :--- |
| **Telemetry** | `Level` | `sensor.pellet_level_level` | `%` | Clamped hopper fill level ($0\%\text{--}100\%$) |
| **Telemetry** | `Remaining` | `sensor.pellet_level_remaining` | `kg` (`weight`) | Estimated remaining pellet mass |
| **Telemetry** | `Distance` | `sensor.pellet_level_distance` | `m` | Dual-stage filtered ToF distance |
| **Telemetry** | `Hopper Status` | `sensor.pellet_level_hopper_status` | `text_sensor` | `Full`, `OK`, `Low`, `Reserve (Refill)`, `Calibration Error`, `Sensor Fault` |
| **Alert** | `Low Reserve` | `binary_sensor.pellet_level_low_reserve` | `problem` | Triggers when `Level <= Threshold` (with $2\%$ hysteresis) |
| **Control** | `Measure Now` | `button.pellet_level_measure_now` | `button` | Runs an 8-sample rapid burst post-refill |
| **Config** | `Full Tank Distance (100%)` | `number.pellet_level_full_tank_distance_100` | `m` | Distance when hopper is full |
| **Config** | `Empty Tank Distance (0%)` | `number.pellet_level_empty_tank_distance_0` | `m` | Distance when hopper is empty |
| **Config** | `Tank Capacity` | `number.pellet_level_tank_capacity` | `kg` | Hopper capacity (`5.0--150.0 kg`) |
| **Config** | `Low Alert Threshold` | `number.pellet_level_low_alert_threshold` | `%` | Reserve alert threshold (`5--50%`) |
| **Config** | `Set Current as Full (100%)` | `button.pellet_level_set_current_as_full_100` | `button` | One-click full calibration |
| **Config** | `Set Current as Empty (0%)` | `button.pellet_level_set_current_as_empty_0` | `button` | One-click empty calibration |
| **Diagnostic** | `Optical Sensor Fault` | `binary_sensor.pellet_level_optical_sensor_fault` | `problem` | Flags $10+$ consecutive raw `NaN` reads |
| **Diagnostic** | `Wi-Fi Signal`, `Uptime`, `IP Address`, `Wi-Fi SSID`, `Wi-Fi MAC Address`, `ESPHome Version`, `Restart`, `Restart (Safe Mode)` | `*_pellet_level_*` | `diagnostic` | Shared monorepo diagnostics & remote Safe Mode reboot |

Ready-to-use Home Assistant automations and a Lovelace card are available in [`examples/home-assistant/`](examples/home-assistant/).

> [!TIP]
> **Better Together:** If you also run `smart-display`, see the optional **[Better Together Guide](../../docs/en/better-together.md)** and [`examples/better-together/pellet-level-smart-display.yaml`](../../examples/better-together/pellet-level-smart-display.yaml) for visual display cards + TTS voice alerts.

---

## Documentation Index

| Language | Guides |
| :--- | :--- |
| **English** | [Quickstart](docs/en/quickstart.md) · [Hardware & Mounting](docs/en/hardware.md) · [Architecture Decisions (ADR)](docs/en/architecture-decisions.md) · [Troubleshooting](docs/en/troubleshooting.md) |
| **Italiano** | [Panoramica](docs/it/readme.md) · [Guida Rapida](docs/it/quickstart.md) · [Hardware e Montaggio](docs/it/hardware.md) · [Risoluzione Problemi](docs/it/troubleshooting.md) |

---

## Migration from Legacy `pasmimmo/esphome-pellet-level` (`v1.x` -> `v2.0.0`)

* Device slug changed from `d1-livello-pellet` to **`pellet-level`** (`friendly_name: "Pellet Level"`).
* Entity names now follow modern ESPHome conventions (e.g. `Level` -> `sensor.pellet_level_level` instead of `sensor.pellet_level_d1_livello_pellet`).
* To upgrade an existing flashed unit in place without recreating Home Assistant entities, keep `device_name: "d1-livello-pellet"` and `friendly_name: "D1 Livello Pellet"` in `pellet-level.yaml` `substitutions:`, or update your Home Assistant automations/dashboards to the new `pellet_level_*` entity IDs.
