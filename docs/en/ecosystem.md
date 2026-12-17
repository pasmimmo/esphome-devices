# Cross-Device Ecosystem Integration

> **[Versione Italiana](../it/ecosystem.md)** | **English**

This monorepo connects **`pellet-level`** and **`smart-display`** through **Home Assistant** to provide ambient visual alerts and spoken TTS announcements when your pellet stove hopper needs attention.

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

Ready-to-import automations connecting both devices are provided in [`devices/pellet-level/examples/home-assistant/automations.yaml`](../../devices/pellet-level/examples/home-assistant/automations.yaml).
