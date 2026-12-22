# Accessibility Statement

**esphome-devices** aims to make its ESPHome device firmwares, Home Assistant integrations, and bilingual documentation usable and understandable across both Home Assistant interfaces and physical device hardware.

## Supported Environments

- **ESPHome `>= 2026.12.0` & Home Assistant `>= 2026.12.0`:** Device entities, diagnostics, calibration controls, and notifications follow modern Home Assistant naming conventions (`friendly_name` composition) for desktop, mobile Companion App, and Assist access.
- **Smart Display (`SP-ESP32-S3-1.28-BOX`):** Provides a `240×240` LVGL 9 visual touchscreen UI, physical swipe/tap navigation, voice assistant interaction (`okay_nabu` + Assist), and built-in TTS voice announcements.
- **Documentation:** Bilingual setup, hardware, troubleshooting, and developer guides in **English** and **Italian** (plus auto-synced GitHub Wiki).

## Current Accessibility Practices

- Exposes device telemetry, alerts, and controls as standard Home Assistant entities so users can rely on Home Assistant's accessible web/mobile dashboards and screen-reader support instead of hardware-only feedback.
- Combines visual alerts (`Smart Display` notification carousel and unread bell indicator) with optional audible TTS announcements via Home Assistant `announcement_pipeline` and color-coded confirmation buttons.
- Keeps entity names clean and consistent across `pellet-level` and `smart-display`.

## Known Limitations

- On-device interaction on `smart-display` (`240×240` circular IPS touchscreen) relies on touch gestures (tap/swipe) and does not provide an on-device screen reader for LVGL screens; full accessible control remains available via Home Assistant and voice Assist.
- A formal WCAG 2.1 AA audit has not been conducted across custom LVGL hardware layouts.

## Reporting Accessibility Barriers

If you encounter usability or accessibility barriers in device entities, Home Assistant examples, LVGL display readability, or documentation, please open an issue on our [GitHub Issue Tracker](https://github.com/pasmimmo/esphome-devices/issues) describing your device, Home Assistant/ESPHome version, and the barrier encountered.
