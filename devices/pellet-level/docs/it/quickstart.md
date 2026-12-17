# Guida Rapida (3 Passi)

Metti in funzione **Pellet Level Monitor** in Home Assistant in meno di 3 minuti.

---

## Passo 1: Collegamento I2C tra VL53L0X e Wemos D1 Mini

| Pin VL53L0X | Pin Wemos D1 Mini | GPIO ESP8266 | Funzione |
| :--- | :--- | :---: | :--- |
| **VIN / VCC** | `3V3` | — | Alimentazione 3.3V |
| **GND** | `GND` | — | Massa comune |
| **SCL** | `D1` | `GPIO5` | Clock I2C (100 kHz) |
| **SDA** | `D2` | `GPIO4` | Dati I2C |

> [!TIP]
> Lascia scollegati `XSHUT` e `GPIO1` sulla schedina VL53L0X (hanno già pull-up interni).

---

## Passo 2: Flash del Firmware

### Opzione A: File Singolo in ESPHome Dashboard (Più semplice)
1. Apri **ESPHome Dashboard** in Home Assistant e clicca **+ New Device**.
2. Chiamalo `pellet-level` e incolla il contenuto di [`pellet-level-standalone.yaml`](../../pellet-level-standalone.yaml).
3. Assicurati che in `secrets.yaml` ci siano `wifi_ssid` e `wifi_password`.
4. Clicca **Install** -> **Plug into this computer** (primo flash USB) oppure **Wirelessly** (OTA).

### Opzione B: Installazione Modulare da Monorepo
Copia [`secrets.yaml.example`](../../../../secrets.yaml.example) in `devices/pellet-level/secrets.yaml`, compila le credenziali ed esegui:
```bash
esphome run devices/pellet-level/pellet-level.yaml
```

---

## Passo 3: Taratura Live da Home Assistant

Una volta rilevato in **Impostazioni -> Dispositivi e servizi -> ESPHome**:

1. **Taratura Serbatoio Vuoto (`0%`)**: a serbatoio vuoto fino alla griglia/coclea, premi **Measure Now**, attendi 2 secondi e premi **Set Current as Empty (0%)** (oppure inserisci manualmente la distanza in **Empty Tank Distance (0%)**, es. `0.202 m`).
2. **Taratura Serbatoio Pieno (`100%`)**: riempi il serbatoio, premi **Measure Now**, attendi 2 secondi e premi **Set Current as Full (100%)** (es. `0.100 m`).
3. **Capacità Serbatoio**: imposta **Tank Capacity** in kg (es. `15.0` o `30.0`). Tutti i valori restano salvati in Flash anche dopo un riavvio.
