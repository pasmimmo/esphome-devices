# Bluetooth Proxy & Plant Care

Smart Display includes ESPHome's **passive Bluetooth Proxy** (`bluetooth_proxy: active: false`), turning the device into a localized Bluetooth antenna for Home Assistant.

---

## Why Passive Mode?
* **Active BLE Mode:** Establishes active connections, consuming significant SRAM and causing 2.4 GHz Wi-Fi / BLE radio contention that results in stuttering TTS audio.
* **Passive BLE Mode:** Listens passively to BLE advertisement packets, relaying telemetry from beacons and sensors with minimal overhead and glitch-free TTS audio.

---

## Real-World Example: Xiaomi Mi Flora (Plant Care)

1. **Xiaomi Mi Flora Probes:** Broadcast soil moisture, conductivity, illuminance, and temperature via BLE advertisements.
2. **Smart Display Proxy:** Relays those advertisements to Home Assistant over Wi-Fi.
3. **Automated Notification:** When soil moisture drops below 20%, Home Assistant pushes a visual card onto the display:
   ```yaml
   action: esphome.smart_display_send_notification
   data:
     message: "Monstera needs water! Soil moisture is at 15%."
     icon: "home"
     text_color: "green"
     timeout: 60
   ```

---

## Other Supported Passive BLE Peripherals
* **Climate Sensors:** Xiaomi Mijia (`LYWSD03MMC`), Qingping Air Monitors, ThermoPro BLE, BTHome v1/v2 sensors.
* **Security & Motion:** Shelly BLU door/window contacts and motion sensors.
* **Beacons:** iBeacon presence tags and smartwatch proximity broadcasts.
