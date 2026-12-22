# Hardware Technical Reference & Pinout

Technical overview of the **SP-ESP32-S3-1.28-BOX** hardware, verified GPIO mappings, and power architecture.

---

## 1. Device Overview

* **Product Link:** [ESP32-S3 1.28" Round Display Box on AliExpress](https://it.aliexpress.com/item/1005008821384965.html)
* **Factory Stock Firmware:** [78/xiaozhi-esp32](https://github.com/78/xiaozhi-esp32)
* **Microcontroller:** Espressif ESP32-S3 (Dual-core Xtensa LX7 @ 240MHz)
* **Flash & PSRAM:** 16MB Flash / 8MB Octal SPI PSRAM (@ 80MHz)
* **Display:** 1.28" IPS circular TFT LCD (240x240, GC9A01A over 80MHz SPI)
* **Touchscreen:** CST816D capacitive touch controller (dedicated I2C bus @ 400kHz)
* **Audio Codec / DAC:** Everest ES8311 (dedicated I2C control @ `0x18` + I2S digital audio)
* **Power & Battery:** 1S LiPo battery, USB-C charging, ADC voltage divider, hardware charge detection

---

## 2. Hardware Architecture Block Diagram

```mermaid
flowchart LR
    ESP["ESP32-S3 SoC<br>240MHz - 16MB Flash - 8MB PSRAM"]

    Display["Round LCD (GC9A01A)<br>SPI: GPIO2, 4, 5, 38, 47"]
    Backlight["Backlight PWM<br>LEDC: GPIO42 (1kHz)"]
    Touch["Touchscreen (CST816D)<br>I2C: GPIO7, 11 - INT: GPIO12 - RST: GPIO6"]
    Audio["Audio & Mic (ES8311)<br>I2C: GPIO14, 15 - I2S: GPIO8, 9, 10, 16, 45 - Amp: GPIO46"]
    Power["Battery & USB-C<br>ADC: GPIO1 - VBUS: GPIO41"]

    ESP --> Display
    ESP --> Backlight
    ESP <--> Touch
    ESP --> Audio
    Power --> ESP
```

---

## 3. Verified 20-GPIO Pinout Table

> [!WARNING]
> **Board Revisions Notice:** Some AliExpress revisions or clones route peripherals differently. The pinout below is verified on the **SP-ESP32-S3-1.28-BOX** and matches `packages/display.yaml`, `packages/audio.yaml`, and `packages/sensors.yaml`.

| GPIO Pin | Function | Subsystem | Notes |
| :---: | :--- | :--- | :--- |
| **GPIO1** | ADC1 Channel 0 | Battery Monitor | 2:1 resistor divider; 3.3V (0%) to 4.2V (100%) |
| **GPIO2** | SPI MOSI | Display (`GC9A01A`) | Serial data to round LCD |
| **GPIO4** | SPI CLK | Display (`GC9A01A`) | 80MHz SPI clock |
| **GPIO5** | SPI CS | Display (`GC9A01A`) | Chip Select (Active LOW) |
| **GPIO6** | Touch Reset | Touchscreen (`CST816D`) | Hardware reset line |
| **GPIO7** | I2C SCL (Touch) | Touchscreen (`CST816D`) | Dedicated Touch I2C clock (`400kHz`) |
| **GPIO8** | I2S DOUT | Audio Speaker | Serial audio data to speaker/DAC |
| **GPIO9** | I2S BCLK | Audio Codec (`ES8311`) | Bit clock |
| **GPIO10** | I2S DIN | Audio Microphone (`ES8311`) | Serial audio input from ES8311 analog mic ADC (`16 kHz`) |
| **GPIO11** | I2C SDA (Touch) | Touchscreen (`CST816D`) | Dedicated Touch I2C data |
| **GPIO12** | Touch INT | Touchscreen (`CST816D`) | Capacitive touch interrupt |
| **GPIO14** | I2C SCL (Audio) | Audio Codec (`ES8311`) | Dedicated Audio I2C clock (`400kHz`) |
| **GPIO15** | I2C SDA (Audio) | Audio Codec (`ES8311`) | Dedicated Audio I2C data (`0x18`) |
| **GPIO16** | I2S MCLK | Audio Codec (`ES8311`) | Master clock output |
| **GPIO38** | LCD Reset | Display (`GC9A01A`) | Hardware reset line |
| **GPIO41** | Digital Input | Charging Sensor | HIGH when USB-C 5V power is connected |
| **GPIO42** | LEDC PWM | Display Backlight | Active LOW (`inverted: true`), 1kHz PWM |
| **GPIO45** | I2S LRCLK | Audio Codec (`ES8311`) | Word select / LR clock (`ignore_strapping_warning: true`) |
| **GPIO46** | Digital Output | Audio Amplifier Power | Enables NS4168 Class-D amp (Active HIGH) |
| **GPIO47** | LCD DC | Display (`GC9A01A`) | Data / Command control pin |

---

## 4. Power Management & Factory Firmware Backup

* **Battery ADC (`GPIO1`):** 12dB attenuation, `multiply: 2.0`, `median(5)` filter, linear calibration `3.3V -> 0%`, `4.2V -> 100%`, clamped `[0..100]`.
* **Charging Detection (`GPIO41`):** While charging, sleep timer is paused and screen stays awake; on battery, screen fades out after `sleep_timeout`.
* **Amplifier Power Gating (`GPIO46`):** Turned on via `on_announcement` / `on_play`, turned off 1000 ms after `on_idle` (~20 mA saved).

### Backup / Restore Stock Firmware (`esptool`)
```bash
# Backup 16MB flash
esptool.py --port COM_PORT --baud 921600 read_flash 0 0x1000000 stock_xiaozhi_backup.bin

# Restore backup
esptool.py --port COM_PORT --baud 921600 write_flash 0 stock_xiaozhi_backup.bin
```
