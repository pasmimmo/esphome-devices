# Bluetooth Proxy e Monitoraggio Piante

Smart Display integra il **Bluetooth Proxy passivo** di ESPHome (`bluetooth_proxy: active: false`), trasformando il display in un'antenna Bluetooth locale per Home Assistant.

---

## Perché la Modalità Passiva?
* **Modalità Attiva:** apre connessioni GATT attive consumando molta SRAM e causando contesa radio a 2.4 GHz con il Wi-Fi (con conseguenti scatti nell'audio TTS).
* **Modalità Passiva:** ascolta solo i pacchetti broadcast BLE senza connessioni attive, inoltrando tutta la telemetria di sensori e beacon mantenendo l'audio TTS perfettamente fluido.

---

## Esempio Pratico: Sensori Piante Xiaomi Mi Flora

1. **Sonde Xiaomi Mi Flora:** trasmettono umidità del terreno, conducibilità fertilizzante, luce e temperatura via BLE.
2. **Smart Display Proxy:** riceve i pacchetti nella stanza e li inoltra via Wi-Fi a Home Assistant.
3. **Notifica Automatica:** quando l'umidità scende sotto il 20%, Home Assistant invia una card sul display:
   ```yaml
   action: esphome.smart_display_send_notification
   data:
     message: "La Monstera ha bisogno d'acqua! Umidità al 15%."
     icon: "home"
     text_color: "green"
     timeout: 60
   ```
