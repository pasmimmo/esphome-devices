# Monorepo ESPHome Devices

> **[English](../../README.md)** | **Italiano**

Monorepo unificata **ESPHome** contenente firmware modulari e standalone per dispositivi smart home integrati con **Home Assistant**, con pacchetti condivisi per rete e diagnostica, generazione automatica dei file standalone, ADR ingegneristici e documentazione bilingue (EN + IT).

---

## Catalogo Dispositivi

| Dispositivo | Hardware | Funzionalità Principali | Documentazione |
| :--- | :--- | :--- | :--- |
| **Pellet Level Monitor**<br>(`pellet-level`) | Wemos D1 Mini (`ESP8266`) + `VL53L0X` ToF | Filtro anti-polvere a doppio stadio (`median` + `SMA`), taratura live su Flash, stima kg residui, isteresi riserva, rilevamento guasto ottico | [Italiano](../../devices/pellet-level/docs/it/readme.md) · [English](../../devices/pellet-level/README.md) · [Standalone](../../devices/pellet-level/pellet-level-standalone.yaml) |
| **Smart Display**<br>(`smart-display`) | `SP-ESP32-S3-1.28-BOX` (`ESP32-S3` + `GC9A01A` + `CST816D` + `ES8311`) | UI circolare LVGL 8 @ 80 MHz SPI, coda notifiche LIFO a 10 card, speaker TTS con power gating GPIO46, meteo live, Bluetooth Proxy passivo | [Italiano](../../devices/smart-display/docs/it/readme.md) · [English](../../devices/smart-display/README.md) · [Standalone](../../devices/smart-display/smart-display-standalone.yaml) |

---

## Struttura del Repository

* `common/packages/`: configurazioni ESPHome condivise (`base-network.yaml`, `diagnostics.yaml`).
* `devices/<dispositivo>/`: configurazione modulare, versione standalone auto-generata, esempi Home Assistant, asset e documentazione.
* `examples/better-together/`: automazioni opzionali multi-dispositivo pronte per l'editor UI di Home Assistant (es. [`pellet-low-reserve-alert.yaml`](../../examples/better-together/pellet-low-reserve-alert.yaml)).
* `docs/it/` e `docs/en/`: guide per sviluppo locale, sezione *Better Together* e onboarding nuovi dispositivi.
* `.dev-tools/`: generatore `sync_standalone.py`, script di verifica locale `check.ps1` e test `pytest`.

---

## Approfondimenti in Italiano

* [Guida Sviluppo Locale (`uv`, Python 3.12, ESPHome, `check.ps1`)](development.md)
* [Better Together: Integrazioni Multi-Dispositivo (`pellet-level` -> `smart-display`)](better-together.md) · [Esempi UI-Ready](../../examples/better-together/)
