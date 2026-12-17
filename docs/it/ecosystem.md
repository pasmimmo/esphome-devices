# Integrazione Ecosistema Cross-Device

> **[English](../en/ecosystem.md)** | **Italiano**

La monorepo collega **`pellet-level`** e **`smart-display`** tramite **Home Assistant** per mostrare card visive e pronunciare annunci vocali TTS quando il serbatoio della stufa a pellet entra in riserva o viene rabboccato.

---

## Flusso End-to-End

```mermaid
sequenceDiagram
    participant TOF as Sensore VL53L0X ToF
    participant PL as pellet-level (ESP8266)
    participant HA as Home Assistant
    participant SD as smart-display (ESP32-S3)

    TOF->>PL: Distanza grezza (I2C 100kHz)
    PL->>PL: Median(5) + SMA(6) + Isteresi
    PL->>HA: binary_sensor.pellet_level_low_reserve = ON
    HA->>SD: esphome.smart_display_send_notification (card arancione)
    HA->>SD: tts.speak -> media_player.smart_display_speaker
    Note over SD: Amplificatore GPIO46 si attiva, parla e si spegne
```

---

## Mappa Entità & Azioni Principali

| Ruolo | Entity / Action ID | Dispositivo |
| :--- | :--- | :--- |
| Livello Serbatoio (%) | `sensor.pellet_level_level` | `pellet-level` |
| Peso Residuo Stimato (kg) | `sensor.pellet_level_remaining` | `pellet-level` |
| Allarme Riserva | `binary_sensor.pellet_level_low_reserve` | `pellet-level` |
| Guasto Ottico Lente | `binary_sensor.pellet_level_optical_sensor_fault` | `pellet-level` |
| Notifica Visiva su Display | `esphome.smart_display_send_notification` | `smart-display` |
| Annuncio Vocale (TTS) | `media_player.smart_display_speaker` | `smart-display` |

Le automazioni pronte all'uso sono in [`devices/pellet-level/examples/home-assistant/automations.yaml`](../../devices/pellet-level/examples/home-assistant/automations.yaml).
