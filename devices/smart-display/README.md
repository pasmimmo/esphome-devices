# Smart Display ESP32-S3 (`SP-ESP32-S3-1.28-BOX`)

<p align="center">
  <img src="assets/banner.png" alt="Smart Display ESP32-S3 Banner" width="100%" />
</p>

> **[Versione Italiana](docs/it/readme.md)** | **English**

[![ESPHome Version](https://img.shields.io/badge/ESPHome-2026.12%2B-blue.svg)](https://esphome.io)
[![Home Assistant](https://img.shields.io/badge/Home%20Assistant-2026.12%2B-41BDF5.svg)](https://home-assistant.io)
[![Architecture Decisions](https://img.shields.io/badge/Architecture-ADRs%20Documented-teal.svg)](docs/en/architecture-decisions.md)
[![Hardware](https://img.shields.io/badge/Hardware-SP--ESP32--S3--1.28--BOX-orange.svg)](https://it.aliexpress.com/item/1005008821384965.html)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](../../LICENSE)

**Smart Display** is a modular, open-source firmware based on **ESPHome** and **LVGL 8** designed for the **SP-ESP32-S3-1.28-BOX** circular smart display.

It repurposes the popular AliExpress [Xiaozhi AI desktop box](https://it.aliexpress.com/item/1005008821384965.html) (originally running cloud-locked firmware from [78/xiaozhi-esp32](https://github.com/78/xiaozhi-esp32)) into a **100% local, private Home Assistant notification display, standby clock, live weather widget, passive Bluetooth proxy, and TTS voice speaker**.

---

## System Overview & Architecture

```mermaid
flowchart LR
    HA["Home Assistant"]
    SD["Smart Display<br>(ESP32-S3)"]
    BLE["BLE Devices<br>(Sensors & Beacons)"]

    HA -->|"Notifications & Alerts"| SD
    HA -->|"Weather & Time Sync"| SD
    HA -->|"TTS Voice Stream"| SD
    SD -->|"Proxied BLE Telemetry"| HA
    SD -->|"Battery & Diagnostics"| HA

    BLE -->|"Beacons & Sensor Data<br>(Xiaomi Flora, BTHome)"| SD
```

---

## Real Hardware Showcase

<p align="center">
  <img src="assets/smart-display-standby-clock.jpg" width="23%" alt="Standby Clock and Weather" />
  <img src="assets/smart-display-notification-card.jpg" width="23%" alt="Notification Card" />
  <img src="assets/smart-display-clear-dialog.jpg" width="23%" alt="Clear Confirmation Modal" />
  <img src="assets/smart-display-system-info.jpg" width="23%" alt="System Info Diagnostics" />
</p>

| Standby Clock & Weather | Notification Card | Modal Confirmation | System Diagnostics |
| :---: | :---: | :---: | :---: |
| Event-driven clock with live weather & unread alert badge | Preemptive LIFO alert with Material Symbol icon | Destructive action confirmation with color-coded buttons | IP address, Wi-Fi RSSI (dBm), battery gauge & uptime |

---

## Key Features

* **Smooth Circular UI (LVGL 8)**: Built for the 240x240 GC9A01A round IPS display over 80 MHz SPI with SRAM-resident draw buffers.
* **LIFO 10-Item Notification Queue**: Stores up to 10 notifications in an interactive card carousel with Material Symbols icons and configurable text colors.
* **Voice Announcements (TTS & Media Player)**: Built-in ES8311 DAC + I2S speaker integrated with Home Assistant's `announcement_pipeline`.
* **Standby Clock + Live Weather**: Event-driven SNTP digital clock + live outdoor weather icon and temperature from Home Assistant.
* **Unread Notification Badge**: Subtle amber bell indicator above the clock while notifications remain in the queue.
* **Smart Power & Battery Management**:
  * Battery percentage via ADC median filter (`GPIO1`).
  * Hardware USB-C charging detection (`GPIO41`); auto-sleep (`300s` default) triggers **only** on battery.
  * **Dynamic Audio Power Gating (`GPIO46`)**: Cuts speaker amplifier power in standby, saving **~20 mA** and eliminating idle hiss.
* **Dimmable 1 kHz PWM Backlight**: Flicker-free brightness slider (`light.smart_display_backlight`) in Home Assistant.
* **Passive Bluetooth Proxy**: Captures passive BLE broadcasts (Xiaomi Mi Flora, BTHome, beacons) without audio stuttering.
* **Safe Mode & Remote Recovery**: Includes explicit `safe_mode:` recovery, `Restart (Safe Mode)`, and Captive Portal fallback AP.

---

## Quickstart

See the **[3-Step Quickstart Guide](docs/en/quickstart.md)** (or **[Guida Rapida IT](docs/it/quickstart.md)**).

1. Copy [`secrets.yaml.example`](../../secrets.yaml.example) to `secrets.yaml` and fill in `wifi_ssid` and `wifi_password`.
2. Flash either:
   * **Modular version (recommended):** [`smart-display.yaml`](smart-display.yaml) + [`packages/`](packages/) + [`common/packages/`](../../common/packages/)
   * **Single-file version:** [`smart-display-standalone.yaml`](smart-display-standalone.yaml)
3. Customize `weather_entity`, `timezone`, `sleep_timeout`, or modal labels under `substitutions:`.

---

## Home Assistant Integration

### 1. Sending a Notification
```yaml
action: esphome.smart_display_send_notification
data:
  message: "Front door was unlocked!"
  icon: "lock_open"
  text_color: "orange"
  timeout: 30
```

Supported icons: `notifications`, `warning`, `info`, `home`, `thermometer`, `window`, `lightbulb`, `lock`, `lock_open`, `sentiment_satisfied`, `delete`.
Supported colors: `white`, `cyan`, `green`, `yellow`, `orange`, `red`, `magenta`, `blue`, or hex (`#FF9900`, `0xFF9900`, `FF9900`).

### 2. Playing TTS Voice Announcements
```yaml
action: tts.speak
target:
  entity_id: tts.piper
data:
  media_player_entity_id: media_player.smart_display_speaker
  message: "Laundry cycle is complete."
```

### 3. Visual Automation Blueprint
Import [`blueprint/smart-display-notification.yaml`](blueprint/smart-display-notification.yaml) directly via Home Assistant:

[![Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fpasmimmo%2Fesphome-devices%2Fblob%2Fmain%2Fdevices%2Fsmart-display%2Fblueprint%2Fsmart-display-notification.yaml)

Ready-to-use examples are in [`examples/home-assistant/`](examples/home-assistant/).

> [!TIP]
> **Better Together:** Each device works completely standalone, or you can pair them together — see the optional **[Better Together Guide](../../docs/en/better-together.md)** and [`examples/better-together/pellet-level-smart-display.yaml`](../../examples/better-together/pellet-level-smart-display.yaml) for a multi-device pellet stove alert setup.

---

## Touch Gestures

```mermaid
flowchart TD
    Clock["Standby Clock & Weather"]
    Notifs["Notification Cards (Swipe Left / Right)"]
    Modal["Clear Confirmation (Tap YES or NO)"]
    Diag["Diagnostics Screen (IP, Wi-Fi, Battery)"]

    Clock -->|"Swipe Down (or new alert)"| Notifs
    Notifs -->|"Swipe Up"| Clock
    Notifs -->|"Swipe Down"| Modal
    Modal -->|"Tap 'NO'"| Notifs
    Modal -->|"Tap 'YES'"| Clock
    Clock -->|"Long Press (0.8s)"| Diag
    Diag -->|"Swipe Up / Down"| Clock
```

| Gesture | Screen | Action |
| :--- | :--- | :--- |
| **Swipe Down** | Standby Clock | Open latest notification card |
| **Swipe Up** | Notifications | Return to Standby Clock |
| **Swipe Left / Right** | Notifications | Browse 10-card notification history |
| **Swipe Down** | Notifications | Open confirmation modal to clear all notifications |
| **Long Press (0.8s)** | Standby Clock | Open circular System Diagnostics screen |
| **Swipe Up / Down** | Diagnostics | Return to Standby Clock |
| **Double Tap** | Anywhere | Toggle display backlight sleep / wake |

---

## Documentation Index

| Language | Guides |
| :--- | :--- |
| **English** | [Quickstart](docs/en/quickstart.md) · [Hardware & 19-GPIO Pinout](docs/en/hardware.md) · [Architecture Decisions (ADR)](docs/en/architecture-decisions.md) · [Bluetooth Proxy](docs/en/bluetooth-proxy.md) · [Troubleshooting](docs/en/troubleshooting.md) |
| **Italiano** | [Panoramica](docs/it/readme.md) · [Guida Rapida](docs/it/quickstart.md) · [Hardware e Pinout](docs/it/hardware.md) · [Bluetooth Proxy](docs/it/bluetooth-proxy.md) · [Risoluzione Problemi](docs/it/troubleshooting.md) |
| **Community** | [devices.esphome.io Submission](docs/en/community/devices-esphome-io-submission.md) · [Home Assistant Community Post](docs/en/community/home-assistant-community-post.md) |

---

## Migration from Legacy `pasmimmo/SmartDisplay` (`v1.0.0` -> `v2.0.0`)

* Device slug changed from `smartdisplay` to **`smart-display`** (`friendly_name: "Smart Display"`).
* Modern entity naming removes redundant `${friendly_name}` prefixes (e.g. `light.smart_display_backlight`, `media_player.smart_display_speaker`, `esphome.smart_display_send_notification`).
* Delete confirmation modal defaults are now English (`Clear all notifications?` / `NO` / `YES`) and customizable via `substitutions:`.
* To keep legacy `v1.0.0` Home Assistant entity/action IDs without editing automations, set `device_name: "smartdisplay"` and `friendly_name: "SmartDisplay"` in `smart-display.yaml`.
