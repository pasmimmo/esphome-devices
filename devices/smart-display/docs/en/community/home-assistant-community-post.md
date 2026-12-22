# Smart Display: Repurposing the 1.28" ESP32-S3 Circular Box into a 100% Local Home Assistant Display, Widget Hub & Voice Satellite (ESPHome + LVGL 9)

**Category:** *Share your Projects!*  
**Tags:** `esphome`, `esp32-s3`, `lvgl`, `voice-assistant`, `bluetooth-proxy`, `smart-display`, `blueprints`

---

Hey everyone!

I wanted to share a project turning the cheap AliExpress circular desktop companion (**"Xiaozhi AI Desktop Bot"** / **`SP-ESP32-S3-1.28-BOX`**) into a **100% local, private Home Assistant desktop smart display and voice satellite** built with ESPHome and LVGL 9.

## Key Features
* **LVGL 9 Circular UI @ 80 MHz SPI**: Event-driven SNTP clock, live Home Assistant weather widget, bezel battery arc, Do Not Disturb mode, unread notification badge, and symmetric touch gestures.
* **LIFO 10-Item Notification Carousel**: Push normal and critical alert cards directly from automations, the native API, or the included Blueprint.
* **8-Slot Dynamic Widget Carousel**: Push custom telemetry cards (`title`, `value`, `subtitle`, `percent`, `alert`) with pagination dots that automatically skip unused slots.
* **Local Assist Voice Satellite (`okay_nabu`) + TTS Speaker**: On-device `micro_wake_word` paired with Home Assistant `voice_assistant`, full-duplex 16 kHz ES8311 analog microphone capture, and built-in speaker with dynamic `GPIO46` amplifier power gating (saving ~20mA and eliminating hiss when idle).
* **Passive Bluetooth Proxy**: Relays Xiaomi Mi Flora, BTHome, and BLE sensors without audio stuttering.
* **1 kHz PWM Night Dimmer**: Exposed as a standard dimmable light entity in Home Assistant.

## Repository & Blueprint
* **GitHub Monorepo:** [pasmimmo/esphome-devices (`devices/smart-display`)](https://github.com/pasmimmo/esphome-devices/tree/main/devices/smart-display)
* **Architecture Decisions (ADR):** [architecture-decisions.md](https://github.com/pasmimmo/esphome-devices/blob/main/devices/smart-display/docs/en/architecture-decisions.md)
* **1-Click Blueprint Import:**

[![Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fpasmimmo%2Fesphome-devices%2Fblob%2Fmain%2Fdevices%2Fsmart-display%2Fblueprint%2Fsmart-display-notification.yaml)
