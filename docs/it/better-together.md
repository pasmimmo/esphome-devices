# Better Together: Integrazioni Multi-Dispositivo

> **[English](../en/better-together.md)** | **Italiano**

Ogni dispositivo in **`esphome-devices`** è completamente **autonomo e indipendente** (ogni cartella dispositivo include i propri esempi Home Assistant standalone).

Se però utilizzi **entrambi** i progetti (**`pellet-level`** + **`smart-display`**), puoi collegarli facilmente tramite **Home Assistant** per ricevere card visive sullo schermo rotondo e annunci vocali TTS nella stanza.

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
    HA->>SD: esphome.smart_display_send_notification (card critica)
    HA->>SD: tts.speak -> media_player.smart_display_speaker
    Note over SD: Amplificatore GPIO46 si attiva, parla e si spegne
```

---

## Mappa Entità & Azioni Principali

| Ruolo | Entity / Action ID | Dispositivo |
| :--- | :--- | :--- |
| Livello Serbatoio (%) | `sensor.pellet_level_level` | `pellet-level` |
| Peso Residuo Stimato (kg) | `sensor.pellet_level_remaining` | `pellet-level` |
| Stato Serbatoio | `sensor.pellet_level_hopper_status` | `pellet-level` |
| Allarme Riserva | `binary_sensor.pellet_level_low_reserve` | `pellet-level` |
| Guasto Ottico Lente | `binary_sensor.pellet_level_optical_sensor_fault` | `pellet-level` |
| Notifica Visiva su Display | `esphome.smart_display_send_notification` | `smart-display` |
| Pagina Widget Dinamica | `esphome.smart_display_update_widget` | `smart-display` |
| Annuncio Vocale (TTS) | `media_player.smart_display_speaker` | `smart-display` |

> [!NOTE]
> **Formato ID Entità su Home Assistant 2026.8+:** In base all'impostazione scelta in **Impostazioni -> Sistema -> Formato ID entità**, Home Assistant può generare gli ID nell'ordine `Entità -> Dispositivo` (es. `sensor.level_pellet_level`, `sensor.remaining_pellet_level`, `media_player.speaker_smart_display`) invece di `Dispositivo -> Entità` (`sensor.pellet_level_level`). Adatta gli entity ID nelle automazioni al tuo sistema.

---

## Scenari Cross-Device Inclusi (Pronti per Editor UI)

Ogni file in [`examples/better-together/`](../../examples/better-together/) contiene **una singola automazione** pronta da incollare direttamente in Home Assistant (**Impostazioni -> Automazioni e scene -> + Crea automazione -> ⋮ -> Modifica in YAML**):

| Scenario | Trigger | Azione su Smart Display | File |
| :--- | :--- | :--- | :--- |
| **Riserva Pellet Bassa** | `binary_sensor.pellet_level_low_reserve` `off -> on` (2 min) | Card critica rossa (`120s`) + TTS diurno (`08:00–22:00`) + push mobile | [`pellet-low-reserve-alert.yaml`](../../examples/better-together/pellet-low-reserve-alert.yaml) |
| **Conferma Rabbocco** | `sensor.pellet_level_level > 85%` (1 min, cooldown 2h) | Card conferma (`30s`) con % e kg aggiornati | [`pellet-refill-confirmation.yaml`](../../examples/better-together/pellet-refill-confirmation.yaml) |
| **Guasto Ottico Lente** | `binary_sensor.pellet_level_optical_sensor_fault = on` | Card critica persistente (`timeout: 0`) + push mobile | [`pellet-optical-fault-alert.yaml`](../../examples/better-together/pellet-optical-fault-alert.yaml) |
| **Controllo Serale (17:30)** | `17:30:00` se `sensor.pellet_level_level < 35%` | Card promemoria (`60s`) per ricordare il rabbocco prima di sera | [`pellet-evening-check.yaml`](../../examples/better-together/pellet-evening-check.yaml) |
| **Widget Live Serbatoio** | Cambio livello / stato (o avvio HA) | Aggiorna in background la pagina widget (swipe a destra: `%`, `kg`, stato) | [`pellet-widget-sync.yaml`](../../examples/better-together/pellet-widget-sync.yaml) |

---

## Esempio Rapido Copia & Incolla (Editor UI Home Assistant)

Vai su **Impostazioni -> Automazioni e scene -> + Crea automazione -> Crea nuova automazione -> ⋮ (in alto a destra) -> Modifica in YAML**, sostituisci tutto e salva:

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
        Riserva Pellet! Livello al {{ states('sensor.pellet_level_level') | float(0) | round(0) }}%
        ({{ states('sensor.pellet_level_remaining') | float(0) | round(1) }} kg residui).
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
            Attenzione, il serbatoio del pellet è in riserva. Rimangono circa
            {{ states('sensor.pellet_level_remaining') | float(0) | round(1) }} chilogrammi.
mode: single
```

---

## Configurazione Senza YAML tramite Blueprint

Se preferisci la UI di Home Assistant, importa [`devices/smart-display/blueprint/smart-display-notification.yaml`](../../devices/smart-display/blueprint/smart-display-notification.yaml) e imposta:

| Campo Blueprint | Valore Consigliato |
| :--- | :--- |
| **Trigger Entity** | `binary_sensor.pellet_level_low_reserve` |
| **To State (optional)** | `on` |
| **Notification Message** | `Serbatoio pellet in riserva — rabboccare!` |
| **Display Timeout (seconds)** | `120` (oppure `0` per restare visibile fino allo swipe) |
| **Critical Alert** | `true` (evidenzia in rosso e risveglia anche in DND) |
