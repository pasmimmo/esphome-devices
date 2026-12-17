# Pellet Level Monitor (`ESP8266` + `VL53L0X` ToF)

> **[English](../../README.md)** | **Italiano**

Firmware open-source modulare basato su **ESPHome** per **Wemos D1 Mini (ESP8266)** e sensore laser **VL53L0X Time-of-Flight (ToF)**, progettato per monitorare livello percentuale, peso residuo in chilogrammi e allarmi di riserva del serbatoio stufa a pellet in **Home Assistant** (con integrazione opzionale verso **Smart Display ESP32-S3**).

---

## Funzionalità Principali

* **Precisione Ottica Time-of-Flight (`VL53L0X`)**: Laser invisibile $940\text{ nm}$ Classe 1 con cono stretto da $25^\circ$, immune alla deriva termica e ai falsi echi laterali tipici dei sensori a ultrasuoni (`HC-SR04`).
* **Pipeline Anti-Polvere a Doppio Stadio**:
  * **Stadio 1 (`median`, finestra 5):** scarta i picchi istantanei causati dalla segatura sollevata durante il carico del pellet.
  * **Stadio 2 (`sliding_window_moving_average`, finestra 6):** smussa le micro-variazioni del cono di discesa verso la coclea.
* **Taratura Live da Home Assistant (Zero Ricompilazioni)**: distanza Pieno (`100%`), Vuoto (`0%`), capacità (`kg`) e soglia riserva (`%`) regolabili dalla UI e salvati su Flash (`restore_from_flash: true`), con pulsanti **Set Current as Full (100%)** e **Set Current as Empty (0%)**.
* **Campionamento Rapido Post-Rabbocco**: il pulsante **Measure Now** esegue una raffica di 8 letture in $\approx 1.6\text{ s}$ per aggiornare subito il valore dopo aver versato un sacco.
* **Rilevamento Guasto Ottico & Isteresi**: avviso `Low Reserve` event-driven con isteresi del $2\%$ e diagnostica `Optical Sensor Fault` dopo $10$ letture `NaN` consecutive.
* **Ripristino Remoto Safe Mode & Immunità EMI**: bus I2C a $100\text{ kHz}$ con timeout limitato a $100\text{ ms}$, Wi-Fi `power_save_mode: LIGHT`, Captive Portal e pulsante **Restart (Safe Mode)**.

---

## Guide in Italiano

* [Guida Rapida in 3 Passi](quickstart.md)
* [Riferimento Hardware, Pinout e Montaggio IP55](hardware.md)
* [Risoluzione Problemi e Manutenzione](troubleshooting.md)
* [Architettura & ADR (Inglese)](../en/architecture-decisions.md)
* [Esempi Home Assistant (`automations.yaml` e `dashboard-card.yaml`)](../../examples/home-assistant/)
* [Integrazione con Smart Display (Guida Ecosistema)](../../../../docs/it/ecosystem.md) · [Automazioni Cross-Device](../../../../examples/home-assistant/pellet-level-smart-display.yaml)
