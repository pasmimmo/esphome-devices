# Quickstart Guide: Flash & Use in 3 Minutes

Turn your **ESP32-S3 1.28" Round Display Box** into a **100% local Home Assistant Smart Desktop Display** in three steps.

---

## How It Works at a Glance

```mermaid
flowchart LR
    E["1. Event Occurs<br>Doorbell, laundry, pellet reserve"]
    H["2. Home Assistant<br>Sends notification"]
    D["3. Smart Display Wakes<br>Shows card & speaks TTS"]
    T["4. Touch to Browse<br>Swipe history or dismiss"]

    E --> H --> D --> T
```

---

### Step 1: Hardware Overview
* **Hardware Device:** [ESP32-S3 1.28" Round Display Box on AliExpress](https://it.aliexpress.com/item/1005008821384965.html)
* **Specs:** ESP32-S3 (16MB Flash, 8MB Octal PSRAM), 1.28" 240x240 circular IPS LCD, CST816D capacitive touch, ES8311 audio DAC, speaker, LiPo battery, and USB-C port.

---

### Step 2: Configure & Flash with ESPHome

#### Option A: Copy & Paste in ESPHome Dashboard (Easiest)
1. Open your **ESPHome Dashboard** in Home Assistant and click **+ New Device**.
2. Name it `smart-display`, skip the wizard, and click **Edit**.
3. Replace everything with [`smart-display-standalone.yaml`](../../smart-display-standalone.yaml).
4. Customize `substitutions:` at the top (`weather_entity`, `timezone`, `sleep_timeout`, modal labels).
5. Ensure `secrets.yaml` contains `wifi_ssid` and `wifi_password`.
6. Connect via USB-C and click **Install** -> **Plug into this computer** (or **Wirelessly** for OTA).

> [!IMPORTANT]
> **Upgrading from a 4MB build (`v2.0.x` / earlier betas) to `flash_size: 16MB`:** The very first flash must be performed over **USB-C** to write the 16MB partition table (~7 MB OTA slots). Subsequent updates can be installed wirelessly via OTA.

#### Option B: Modular Packages (Local CLI / Git)
Create `devices/smart-display/secrets.yaml` from [`secrets.yaml.example`](../../../../secrets.yaml.example) and run:
```bash
esphome run devices/smart-display/smart-display.yaml
```

---

### Step 3: Send Your First Notification

In Home Assistant, go to **Developer Tools** -> **Actions** and run:

```yaml
action: esphome.smart_display_send_notification
data:
  message: "Washing machine cycle finished!"
  timeout: 30
  critical: false
```

To populate a slot (`1..8`) of the swipe-up **Widget Carousel** (unused slots are skipped automatically):

```yaml
action: esphome.smart_display_update_widget
data:
  slot: 1
  title: "HOME BATTERY"
  value: "82%"
  subtitle: "Grid/Load 420 W"
  percent: 82
  alert: false
```

> [!TIP]
> You can also import the ready-made [Smart Display Notification Blueprint](../../blueprint/smart-display-notification.yaml) in **Settings > Automations & Scenes > Blueprints**.

---

### Gestures Cheat Sheet

| Gesture | Action |
| :--- | :--- |
| **Swipe Down** (from clock) | Open Notification Carousel (LIFO queue, or `"No notifications"` if empty; circular Swipe Left/Right, Swipe Up returns) |
| **Swipe Up** (from clock) | Open Multi-Slot Widget Carousel (slots 1–8; circular Swipe Left/Right, Swipe Down returns) |
| **Swipe Down** (in notifications) | Open confirmation modal to clear all notifications |
| **Swipe Up** (in voice assistant) | Cancel active voice session and return to Standby Clock |
| **Double Tap** | Toggle display backlight On / Off |
| **Long Press (0.8s)** (on clock) | Open System Diagnostics screen (swipe Up/Down to exit) |

> [!NOTE]
> Secondary pages automatically return to the Standby Clock after **`page_return_timeout`** (`300s` / 5 min default) of touch inactivity.
