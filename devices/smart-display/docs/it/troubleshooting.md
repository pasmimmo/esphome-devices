# Risoluzione Problemi e FAQ

## 1. Fruscio o Crepitii Audio
* Il firmware usa il power gating dinamico su `GPIO46` (`audio_amp`): l'amplificatore viene spento 1 secondo dopo la fine dell'audio (`on_idle`), azzerando il fruscio in standby.

## 2. Lo Schermo Non Si Accende
* Verifica che il cavo USB-C fornisca 5V / almeno 500 mA.
* Verifica che `GPIO42` usi `inverted: true`.
* Se il doppio tap non risveglia lo schermo, controlla i pin I2C/INT del touch `CST816D` (`GPIO7`, `GPIO11`, `GPIO12`, `GPIO6`) rispetto alla tua revisione hardware.

## 3. Il Meteo Mostra `--°C`
* Controlla che `weather_entity` sotto `substitutions:` in `smart-display.yaml` corrisponda a un'entità `weather.*` reale nella tua istanza Home Assistant.

## 4. Cambio Wi-Fi senza Cavo USB
* Se il dispositivo non raggiunge il Wi-Fi configurato, avvia l'hotspot di emergenza **`Smart Display Hotspot`** (password: `smart-display`) con Captive Portal.

## 5. Ripristino OTA da Remoto
* Premi **Restart (Safe Mode)** in Home Assistant per riavviare direttamente in ESPHome Safe Mode.
