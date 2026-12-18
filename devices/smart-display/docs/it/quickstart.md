# Guida Rapida: Flash e Utilizzo in 3 Passi

Trasforma il tuo **ESP32-S3 1.28" Round Display Box** in uno **Smart Display locale per Home Assistant** in meno di 3 minuti.

---

## Passo 1: Hardware Supportato
* **Dispositivo:** [ESP32-S3 1.28" Round Display Box su AliExpress](https://it.aliexpress.com/item/1005008821384965.html)
* **Dotazione:** ESP32-S3 (16MB Flash, 8MB Octal PSRAM), display IPS rotondo 1.28" 240x240, touch capacitivo CST816D, DAC audio ES8311 + speaker, batteria LiPo e porta USB-C.

---

## Passo 2: Configurazione e Flash

### Opzione A: Copia & Incolla in ESPHome Dashboard (Più semplice)
1. Apri **ESPHome Dashboard** in Home Assistant e clicca **+ New Device**.
2. Chiamalo `smart-display`, salta il wizard e clicca **Edit**.
3. Sostituisci il contenuto con [`smart-display-standalone.yaml`](../../smart-display-standalone.yaml).
4. Personalizza `substitutions:` in alto (`weather_entity`, `timezone`, `sleep_timeout`, etichette modale come `"Vuoi cancellare\nle notifiche?"` / `"SI"`).
5. Assicurati che `secrets.yaml` contenga `wifi_ssid` e `wifi_password`.
6. Collega via USB-C e clicca **Install** -> **Plug into this computer** (oppure **Wirelessly** via OTA).

### Opzione B: Installazione Modulare da Monorepo
Copia [`secrets.yaml.example`](../../../../secrets.yaml.example) in `devices/smart-display/secrets.yaml` ed esegui:
```bash
esphome run devices/smart-display/smart-display.yaml
```

---

## Passo 3: Invia la Prima Notifica

In Home Assistant vai in **Strumenti per sviluppatori -> Azioni** ed esegui:

```yaml
action: esphome.smart_display_send_notification
data:
  message: "Lavatrice terminata!"
  timeout: 30
  critical: false
```

Per aggiornare la pagina **Widget Dispositivo** (swipe a destra dall'orologio):

```yaml
action: esphome.smart_display_update_widget
data:
  title: "BATTERIA CASA"
  value: "82%"
  subtitle: "Rete/Carico 420 W"
  percent: 82
  alert: false
```

---

## Riepilogo Gesture Touch

| Gesture | Azione |
| :--- | :--- |
| **Swipe Destra** (dall'orologio) | Apri pagina Widget Dispositivo dinamica (Swipe Sinistra/Su per uscire) |
| **Swipe Giù** (dall'orologio) | Apri cronologia notifiche (coda LIFO) |
| **Swipe Sinistra / Destra** | Sfoglia le notifiche salvate |
| **Swipe Su** | Torna alla schermata Orologio & Meteo |
| **Swipe Giù** (nelle notifiche) | Apri finestra di conferma per cancellare tutto |
| **Doppio Tap** | Accendi / spegni retroilluminazione display |
| **Pressione Lunga (0.8s)** (sull'orologio) | Apri schermata Diagnostica Sistema (Swipe Su/Giù per uscire) |
