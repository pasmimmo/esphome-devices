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

> [!IMPORTANT]
> **Passaggio da build 4MB (`v2.0.x`) a `flash_size: 16MB`:** Il primo flash dopo il passaggio a 16MB va eseguito **via cavo USB-C** per aggiornare la tabella delle partizioni (~7 MB per slot OTA). Tutti gli aggiornamenti successivi tornano disponibili via OTA wireless.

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

Per aggiornare uno slot (`1..8`) del **Carosello Widget** (swipe verso l'alto dall'orologio; gli slot vuoti vengono saltati automaticamente):

```yaml
action: esphome.smart_display_update_widget
data:
  slot: 1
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
| **Swipe Giù** (dall'orologio) | Apri Carosello Notifiche (coda LIFO, oppure `"No notifications"` se vuota; Swipe Sinistra/Destra circolare, Swipe Su torna a Home) |
| **Swipe Su** (dall'orologio) | Apri Carosello Widget multi-slot (slot 1–8; Swipe Sinistra/Destra circolare, Swipe Giù torna a Home) |
| **Swipe Giù** (nelle notifiche) | Apri finestra di conferma per cancellare tutte le notifiche |
| **Swipe Su** (assistente vocale) | Annulla la sessione vocale attiva e torna alla Home |
| **Doppio Tap** | Accendi / spegni retroilluminazione display |
| **Pressione Lunga (0.8s)** (sull'orologio) | Apri schermata Diagnostica Sistema (Swipe Su/Giù per uscire) |

> [!NOTE]
> Tutte le schermate secondarie tornano automaticamente all'orologio dopo **`page_return_timeout`** (`300s` / 5 min di default) senza tocco.
