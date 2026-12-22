# Smart Display ESP32-S3 (`SP-ESP32-S3-1.28-BOX`)

> **[English](../../README.md)** | **Italiano**

Firmware open-source modulare basato su **ESPHome** e **LVGL 9** per lo smart display circolare **SP-ESP32-S3-1.28-BOX** (venduto spesso su AliExpress come *Xiaozhi AI Desktop Box*).

Sostituisce il firmware cloud originale con una soluzione **100% locale e privata** integrata in Home Assistant: **display notifiche touch, orologio da tavolo con meteo live, speaker per annunci vocali TTS e Bluetooth Proxy passivo**.

---

## Funzionalità Principali

* **UI Circolare Fluida (LVGL 9 @ 80 MHz SPI)**: progettata su misura per il pannello tondo GC9A01A 240x240 con buffer in SRAM interna.
* **Coda Notifiche LIFO (10 Elementi)**: le notifiche più recenti appaiono subito in primo piano con evidenziazione `critical` in rosso corallo e azzeramento remoto (`clear_notifications`); badge a campanella ambra in standby quando ci sono avvisi non letti.
* **Carosello Widget Dinamico Multi-Slot (Slot 1–8)**: swipe verso l'alto dall'orologio per sfogliare ciclicamente fino a 8 gauge circolari `0–100%` con pallini di paginazione stile smartwatch, aggiornati live da Home Assistant (`esphome.smart_display_update_widget`, reset tramite `esphome.smart_display_clear_widgets`). Ritorno automatico alla Home dopo `300s` (5 min) senza tocco (`page_return_timeout`).
* **Assistente Vocale (`okay_nabu` + Assist / Gemini)**: microfono analogico ES8311 full-duplex 16 kHz (`GPIO10`), `micro_wake_word` locale, pipeline `voice_assistant` Home Assistant, switch privacy `Mute Microphone` e pagina circolare live (`LISTENING` / `THINKING` / `SPEAKING` / `ERROR`).
* **Annunci Vocali TTS (DAC ES8311 + I2S)**: integrato con `announcement_pipeline` di Home Assistant e power gating dinamico dell'amplificatore su `GPIO46` (risparmio ~20 mA e zero fruscio a riposo).
* **Orologio SNTP Event-Driven + Meteo Live**: aggiornamento sincronizzato al cambio minuto + icona e temperatura da Home Assistant.
* **Gestione Batteria & Retroilluminazione PWM 1 kHz**: dimmerabile come entità luce (`light.smart_display_backlight`), autospegnimento (`300s`) solo a batteria e sempre acceso sotto carica USB-C (`GPIO41`).
* **Bluetooth Proxy Passivo**: ideale per sensori **Xiaomi Mi Flora**, BTHome e beacon BLE senza interferenze con l'audio TTS.
* **Safe Mode & Captive Portal**: recupero OTA remoto con **Restart (Safe Mode)** e hotspot di emergenza.

---

## Guide in Italiano

* [Guida Rapida in 3 Passi](quickstart.md)
* [Riferimento Hardware e Pinout 20 GPIO](hardware.md)
* [Bluetooth Proxy e Sensori Piante Xiaomi Mi Flora](bluetooth-proxy.md)
* [Risoluzione Problemi e FAQ](troubleshooting.md)
* [Architettura & ADR (Inglese)](../en/architecture-decisions.md)
* [Blueprint Home Assistant (`blueprint/smart-display-notification.yaml`)](../../blueprint/smart-display-notification.yaml)
