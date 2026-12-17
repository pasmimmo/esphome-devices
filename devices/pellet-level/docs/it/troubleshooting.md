# Risoluzione Problemi e Manutenzione

## 1. `Optical Sensor Fault` attivo o `Hopper Status` su `Sensor Fault`
* **Causa:** Velo di segatura/polvere sull'apertura ottica del VL53L0X o cavo I2C allentato (10+ letture `NaN` consecutive).
* **Soluzione:** Pulisci delicatamente la finestra ottica con un cotton fioc asciutto o panno in microfibra durante la pulizia della stufa, poi premi **Measure Now** in Home Assistant.

## 2. `Hopper Status` mostra `Calibration Error`
* **Causa:** `Full Tank Distance (100%)` è maggiore o uguale a `Empty Tank Distance (0%)`.
* **Soluzione:** Assicurati che la distanza di pieno sia strettamente minore di quella di vuoto oppure usa **Set Current as Full (100%)** / **Set Current as Empty (0%)**.

## 3. Distanza mostrata in piedi (`ft`) anziché metri (`m`)
* **Soluzione:** Se Home Assistant aveva salvato `ft` da una versione precedente, apri l'entità `Distance` -> **Impostazioni** -> **Unità di misura** e seleziona **`m`**.

## 4. Cambio Router Wi-Fi senza aprire la scatola
* Se la Wemos non trova il Wi-Fi, attiva automaticamente l'hotspot di emergenza **`Pellet Level Hotspot`** (password: `pellet-level`) con Captive Portal.

## 5. Ripristino OTA da remoto
* Premi **Restart (Safe Mode)** in Home Assistant per riavviare direttamente in ESPHome Safe Mode senza aprire la scatola IP55.
