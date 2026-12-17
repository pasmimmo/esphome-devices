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
    HA->>SD: esphome.smart_display_send_notification (orange card)
    HA->>SD: tts.speak -> media_player.smart_display_speaker
    Note over SD: GPIO46 amp powers on, speaks, then powers off
```

---

## Entity Mapping Reference

| Role | Entity / Action ID | Source Device |
| :--- | :--- | :--- |
| Hopper Fill % | `sensor.pellet_level_level` | `pellet-level` |
| Remaining Mass (kg) | `sensor.pellet_level_remaining` | `pellet-level` |
| Low Reserve Alert | `binary_sensor.pellet_level_low_reserve` | `pellet-level` |
| Optical Fault Alert | `binary_sensor.pellet_level_optical_sensor_fault` | `pellet-level` |
| Visual Card Notification | `esphome.smart_display_send_notification` | `smart-display` |
| Spoken Voice Alert (TTS) | `media_player.smart_display_speaker` | `smart-display` |

---

## Included Cross-Device Scenarios

All four ready-to-import automations live in [`examples/better-together/pellet-level-smart-display.yaml`](../../examples/better-together/pellet-level-smart-display.yaml):

| Scenario | Trigger | Smart Display Output |
| :--- | :--- | :--- |
| **Low Pellet Reserve** | `binary_sensor.pellet_level_low_reserve` `off -> on` (2 min) | Orange `thermometer` card (`120s`) + daytime TTS (`08:00–22:00`) + mobile push |
| **Automatic Refill Confirmation** | `sensor.pellet_level_level > 85%` (1 min, 2h cooldown) | Green `sentiment_satisfied` card (`30s`) confirming kg & % |
| **Optical Lens Fault** | `binary_sensor.pellet_level_optical_sensor_fault = on` | Persistent (`timeout: 0`) red `warning` card + mobile push |
| **Evening Pre-Ignition Check** | `17:30:00` if `sensor.pellet_level_level < 35%` | Yellow `info` reminder card (`60s`) before evening heating |

---

## Quick Copy-Paste YAML Example

```yaml
automation:
  - id: better_together_pellet_low_reserve_smart_display
    alias: "Better Together - Pellet Low Reserve to Smart Display"
    mode: single
    triggers:
      - trigger: state
        entity_id: binary_sensor.pellet_level_low_reserve
        from: "off"
        to: "on"
        for:
          minutes: 2
    actions:
      - action: esphome.smart_display_send_notification
        data:
          message: >
            Low Pellet Reserve! Level at {{ states('sensor.pellet_level_level') }}%
            ({{ states('sensor.pellet_level_remaining') }} kg remaining).
          icon: "thermometer"
          text_color: "orange"
          timeout: 120
      - condition: time
        after: "08:00:00"
        before: "22:00:00"
      - action: tts.speak
        target:
          entity_id: tts.piper
        data:
          media_player_entity_id: media_player.smart_display_speaker
          message: >
            Attention, the pellet hopper is in reserve. Approximately
            {{ states('sensor.pellet_level_remaining') }} kilograms remaining.
```

---

## Zero-YAML Setup with Blueprint

Prefer configuring via the Home Assistant UI? Import [`devices/smart-display/blueprint/smart-display-notification.yaml`](../../devices/smart-display/blueprint/smart-display-notification.yaml) and fill in:

| Blueprint Field | Recommended Value |
| :--- | :--- |
| **Trigger Entity** | `binary_sensor.pellet_level_low_reserve` |
| **To State (optional)** | `on` |
| **Notification Message** | `Pellet hopper in reserve — refill soon!` |
| **Icon** | `thermometer` |
| **Accent Color** | `orange` |
| **Display Timeout (seconds)** | `120` (or `0` to stay until swiped away) |
