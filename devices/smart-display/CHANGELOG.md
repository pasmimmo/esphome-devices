# Changelog

All notable changes to **Smart Display** (`SP-ESP32-S3-1.28-BOX`) are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added
- **Circular Battery Bezel Arc (`packages/ui.yaml`, `packages/sensors.yaml`)**:
  - Added full-perimeter LVGL `battery_arc` around `home_page` with color-coded battery and charging states (green/amber/red on battery, blue while charging) plus subtle `home_status_label` cue (`LOW BATT`, `DND`).
- **Do Not Disturb (`DND`) Switch (`packages/display.yaml`, `packages/audio.yaml`, `packages/notifications.yaml`)**:
  - Added `Do Not Disturb` (`dnd_mode`) switch to dim active backlight to `dnd_brightness` (`0.15`), mute `audio_amp` during TTS announcements, and suppress non-critical screen wake while still recording incoming alerts in the LIFO queue (`critical: true` alerts still wake screen at dimmed brightness).
- **Remote Queue Clearing (`packages/notifications.yaml`)**:
  - Added Home Assistant API action `clear_notifications` (`esphome.smart_display_clear_notifications`).
- **Dynamic Device Info Widget Page (`packages/notifications.yaml`, `packages/ui.yaml`, `packages/fonts.yaml`)**:
  - Added `widget_page` accessible via Swipe Right from `home_page` (`Swipe Left` or `Swipe Up` to exit), featuring an open `270°` circular gauge arc (`widget_arc`), header title, 36px numeric/value readout (`font_widget_value`), and subtitle.
  - Added Home Assistant API action `update_widget` (`esphome.smart_display_update_widget`) with parameters `title`, `value`, `subtitle`, `percent`, and `alert` (updates state silently in background without waking the screen or stealing focus).

### Changed
- **Simplified Notification API (`BREAKING` — `packages/notifications.yaml`, `packages/ui.yaml`, `packages/fonts.yaml`)**:
  - Removed the 52px `font_icon` glyph set, `notif_icons` / `notif_colors` vectors, and CSS/hex color parser; replaced `send_notification(message, icon, text_color, timeout)` with lightweight `send_notification(message, timeout, critical)` (`critical: true` highlights text in coral red and wakes during DND) and centered `notif_text_label` for cleaner readability.
  - Updated `blueprint/smart-display-notification.yaml`, `examples/home-assistant/`, and `examples/better-together/` to match.
- **Wi-Fi / BLE Coexistence (`smart-display.yaml`)**: Switched `wifi_power_save_mode` from `NONE` to `LIGHT` (recommended ESP-IDF baseline with Bluetooth Proxy).
- **Smooth Notification Transitions (`packages/notifications.yaml`, `packages/ui.yaml`)**: Replaced the blinding white `transition_page` flash with a smooth `FADE_IN` (`150ms`) transition.
- **LVGL Redraw Performance (`packages/ui.yaml`)**: Raised `lvgl.buffer_size` to `25%` (halving render stripes/SPI passes from 8 to 4), disabled rounded cap rasterization on `battery_arc`, and cached previous battery/charge states to skip redundant full-circle redraws.

### Fixed
- **IRAM Savings (`packages/core.yaml`)**: Set `esp32.framework.advanced.flash_chip: generic` to eliminate the ESP-IDF boot warning and free internal IRAM.

---

## [2.0.0] - 2026-12-17

### Added
- **Shared Monorepo Networking & Safe Mode (`common/packages/`)**:
  - Enabled explicit `safe_mode:` recovery (`num_attempts: 10`, `reboot_timeout: 5min`), `wifi.min_auth_mode: WPA2`, fallback Hotspot AP, `captive_portal:`, and `Restart` / `Restart (Safe Mode)` buttons via `common/packages/base-network.yaml` and `common/packages/diagnostics.yaml`.
- **Automated Standalone Generation (`.dev-tools/sync_standalone.py`)**:
  - Replaced manual maintenance of `smartdisplay_standalone.yaml` with deterministic generation and CI semantic config parity verification for `smart-display-standalone.yaml`.
- **Configurable Delete Confirmation Labels (`packages/ui.yaml`)**:
  - Added `delete_prompt_text`, `delete_cancel_label`, and `delete_confirm_label` substitutions (defaulting to English `"Clear all\nnotifications?"`, `"NO"`, `"YES"`).

### Changed
- **ESPHome 2026.12+ Baseline & Project Metadata (`packages/core.yaml`)**:
  - Raised `esphome.min_version` to `2026.12.0` and added `esphome.project` (`name: "pasmimmo.smart-display"`, `version: "2.0.0"`).
- **Monorepo Consolidation & Modern Entity Naming (`BREAKING`)**:
  - Migrated into `pasmimmo/esphome-devices` under `devices/smart-display/` using strict `kebab-case`.
  - Adopted modern ESPHome entity naming without repeating `${friendly_name}` (`light.smart_display_backlight`, `media_player.smart_display_speaker`, `sensor.smart_display_battery`, `esphome.smart_display_send_notification`).
- **Home Assistant Examples & Blueprint (`examples/home-assistant/`, `blueprint/`)**:
  - Migrated automations and `smart-display-notification.yaml` blueprint to modern Home Assistant 2026.12+ syntax (`triggers:`, `conditions:`, `actions:`), added missing `delete` icon option, and fixed empty `trigger_to_state` handling.
- **Production I2C Audio (`packages/audio.yaml`)**:
  - Disabled boot-time I2C bus scanning (`scan: false`) on `i2c_audio` for faster, cleaner startup.

### Fixed
- **Debug Page `NaN` Guards (`packages/ui.yaml`)**: Added `isnan(...)` guards before casting `uptime_sensor` and formatting `wifi_signal_db` / `battery_percentage` on `debug_page`.
- **Verified GPIO Pinout (`docs/en/community/devices-esphome-io-submission.md`)**: Fixed the mismatched SPI, I2C, I2S, Display DC, and Charge Detect pin mappings in the `devices.esphome.io` submission template to match the verified hardware configuration.
- **Documentation & Comment Alignment**: Fixed `display.yaml` header comment (`80MHz` SPI) and gesture documentation (`0.8s` long press, swipe exit on diagnostics page).

---

## [1.0.0] - 2026-10-21

### Added
- Initial release of **SmartDisplay** for `SP-ESP32-S3-1.28-BOX` with LVGL 8 circular UI, LIFO 10-card notification carousel, SNTP clock, Home Assistant weather widget, ES8311 I2S TTS speaker with GPIO46 power gating, and passive Bluetooth proxy.
