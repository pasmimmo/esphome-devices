# Better Together: Multi-Device Integrations

> **[Versione Italiana](../it/better-together.md)** | **English**

Every device in **`esphome-devices`** is designed to work **100% standalone** with Home Assistant (each device folder ships its own independent examples).

If you happen to run **both** **`pellet-level`** and **`smart-display`**, you can pair them through **Home Assistant** so hopper telemetry automatically drives visual display cards and spoken TTS announcements.

---

## End-to-End Alert Flow

```mermaid
sequenceDiagram
    participant TOF as VL53L0X ToF Sensor
    participant PL as pellet-level (ESP8266)
    participant HA as Home Assistant
    participant SD as smart-display (ESP32-S3)

    TOF->>PL: Raw distance (100kHz I2C)
    PL->>PL: Median(5) + SMA(6) + Hysteresis
    PL->>HA: binary_sensor.pellet_level_low_reserve = ON
    HA->>SD: esphome.smart_display_send_notification (critical alert card)
    HA->>SD: tts.speak -> media_player.smart_display_speaker
    Note over SD: GPIO46 amp powers on, speaks, then powers off
```

---

## Entity Mapping Reference

| Role | Entity / Action ID | Source Device |
| :--- | :--- | :--- |
| Hopper Fill % | `sensor.pellet_level_level` | `pellet-level` |
| Remaining Mass (kg) | `sensor.pellet_level_remaining` | `pellet-level` |
| Hopper Status | `sensor.pellet_level_hopper_status` | `pellet-level` |
| Low Reserve Alert | `binary_sensor.pellet_level_low_reserve` | `pellet-level` |
| Optical Fault Alert | `binary_sensor.pellet_level_optical_sensor_fault` | `pellet-level` |
| Visual Card Notification | `esphome.smart_display_send_notification` | `smart-display` |
| Dynamic Widget Page | `esphome.smart_display_update_widget` | `smart-display` |
| Spoken Voice Alert (TTS) | `media_player.smart_display_speaker` | `smart-display` |

> [!NOTE]
> **Home Assistant 2026.8+ Entity ID Format:** Depending on your setting under **Settings -> System -> Entity ID Format**, Home Assistant may generate entity IDs in `Entity -> Device` order (e.g. `sensor.level_pellet_level`, `sensor.remaining_pellet_level`, `media_player.speaker_smart_display`) instead of `Device -> Entity` (`sensor.pellet_level_level`). Adjust the entity IDs in your automations to match your local setup.

---

## Included Cross-Device Scenarios (UI-Ready YAML)

Each scenario in [`examples/better-together/`](../../examples/better-together/) is a single standalone automation you can paste directly into Home Assistant (**Settings -> Automations & Scenes -> + Create Automation -> ⋮ -> Edit in YAML**):

| Scenario | Trigger | Smart Display Output | File |
| :--- | :--- | :--- | :--- |
| **Low Pellet Reserve** | `binary_sensor.pellet_level_low_reserve` `off -> on` (2 min) | Critical coral-red alert card (`120s`) + daytime TTS (`08:00–22:00`) + mobile push | [`pellet-low-reserve-alert.yaml`](../../examples/better-together/pellet-low-reserve-alert.yaml) |
| **Automatic Refill Confirmation** | `sensor.pellet_level_level > 85%` (1 min, 2h cooldown) | Confirmation card (`30s`) confirming kg & % | [`pellet-refill-confirmation.yaml`](../../examples/better-together/pellet-refill-confirmation.yaml) |
| **Optical Lens Fault** | `binary_sensor.pellet_level_optical_sensor_fault = on` | Persistent (`timeout: 0`) critical card + mobile push | [`pellet-optical-fault-alert.yaml`](../../examples/better-together/pellet-optical-fault-alert.yaml) |
| **Evening Pre-Ignition Check** | `17:30:00` if `sensor.pellet_level_level < 35%` | Reminder card (`60s`) before evening heating | [`pellet-evening-check.yaml`](../../examples/better-together/pellet-evening-check.yaml) |
| **Live Hopper Gauge Widget** | Pellet level / status changes (or HA start) | Silently updates swipe-right circular widget (`%`, `kg`, status) | [`pellet-widget-sync.yaml`](../../examples/better-together/pellet-widget-sync.yaml) |

---

## Quick Copy-Paste YAML (HA UI Editor Ready)

Open **Settings -> Automations & Scenes -> + Create Automation -> Create new automation -> ⋮ (top right) -> Edit in YAML**, replace everything, and save:

```yaml
alias: "Better Together - Pellet Low Reserve to Smart Display"
description: "Shows a critical alert card, sends a mobile push, and speaks a daytime TTS announcement."
triggers:
  - trigger: state
    entity_id: binary_sensor.pellet_level_low_reserve
    from: "off"
    to: "on"
    for:
      minutes: 2
conditions: []
actions:
  - action: esphome.smart_display_send_notification
    data:
      message: >
        Low Pellet Reserve! Level at {{ states('sensor.pellet_level_level') | float(0) | round(0) }}%
        ({{ states('sensor.pellet_level_remaining') | float(0) | round(1) }} kg remaining).
      timeout: 120
      critical: true
  - if:
      - condition: time
        after: "08:00:00"
        before: "22:00:00"
    then:
      - action: tts.speak
        target:
          entity_id: tts.piper
        data:
          media_player_entity_id: media_player.smart_display_speaker
          message: >
            Attention, the pellet hopper is in reserve. Approximately
            {{ states('sensor.pellet_level_remaining') | float(0) | round(1) }} kilograms remaining.
mode: single
```

---

## Zero-YAML Setup with Blueprint

Prefer configuring via the Home Assistant UI? Import [`devices/smart-display/blueprint/smart-display-notification.yaml`](../../devices/smart-display/blueprint/smart-display-notification.yaml) and fill in:

| Blueprint Field | Recommended Value |
| :--- | :--- |
| **Trigger Entity** | `binary_sensor.pellet_level_low_reserve` |
| **To State (optional)** | `on` |
| **Notification Message** | `Pellet hopper in reserve — refill soon!` |
| **Display Timeout (seconds)** | `120` (or `0` to stay until swiped away) |
| **Critical Alert** | `true` (highlights in red and wakes screen during DND) |
