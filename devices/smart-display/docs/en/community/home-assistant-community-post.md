# Smart Display: Repurposing the 1.28" ESP32-S3 Circular Box into a 100% Local Home Assistant Notification Display & TTS Speaker (ESPHome + LVGL 8)

**Category:** *Share your Projects!*  
**Tags:** `esphome`, `esp32-s3`, `lvgl`, `bluetooth-proxy`, `smart-display`, `blueprints`

---

Hey everyone!

I wanted to share a project turning the cheap AliExpress circular desktop companion (**"Xiaozhi AI Desktop Bot"** / **`SP-ESP32-S3-1.28-BOX`**) into a **100% local, private Home Assistant desktop smart display** built with ESPHome and LVGL 8.

## Key Features
* **LVGL 8 Circular UI @ 80 MHz SPI**: Event-driven SNTP clock, live Home Assistant weather widget, unread notification badge, and touch gestures.
* **LIFO 10-Item Notification Carousel**: Push visual cards with custom icons and colors directly from automations or the included Blueprint.
* **TTS Voice Speaker + Dynamic Audio Power Gating (`GPIO46`)**: Built-in ES8311 DAC + speaker with automatic amplifier shutdown when idle (saving ~20mA and eliminating hiss).
* **Passive Bluetooth Proxy**: Relays Xiaomi Mi Flora, BTHome, and BLE sensors without audio stuttering.
* **1 kHz PWM Night Dimmer**: Exposed as a standard dimmable light entity in Home Assistant.

## Repository & Blueprint
* **GitHub Monorepo:** [pasmimmo/esphome-devices (`devices/smart-display`)](https://github.com/pasmimmo/esphome-devices/tree/main/devices/smart-display)
* **Architecture Decisions (ADR):** [architecture-decisions.md](https://github.com/pasmimmo/esphome-devices/blob/main/devices/smart-display/docs/en/architecture-decisions.md)
* **1-Click Blueprint Import:**

[![Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fpasmimmo%2Fesphome-devices%2Fblob%2Fmain%2Fdevices%2Fsmart-display%2Fblueprint%2Fsmart-display-notification.yaml)
