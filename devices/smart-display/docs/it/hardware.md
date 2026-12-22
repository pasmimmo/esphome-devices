# Riferimento Hardware e Pinout

Specifiche tecniche e mappatura verificata dei **20 GPIO** della scheda **SP-ESP32-S3-1.28-BOX**.

---

## 1. Panoramica Componenti

* **MCU:** Espressif ESP32-S3 (Dual-core Xtensa LX7 @ 240 MHz, 16 MB Flash, 8 MB Octal PSRAM @ 80 MHz)
* **Display:** LCD IPS circolare 1.28" 240x240, driver `GC9A01A` su bus SPI a 80 MHz
* **Touch:** Controller capacitivo `CST816D` su bus I2C dedicato (400 kHz)
* **Audio:** DAC `ES8311` (bus I2C dedicato su `0x18` + I2S) + amplificatore Classe D su `GPIO46`
* **Alimentazione:** Batteria LiPo 1S con partitore ADC (`GPIO1`) e rilevamento ricarica USB-C (`GPIO41`)

---

## 2. Tabella Pinout Verificata

> [!WARNING]
> Alcune varianti o cloni venduti su AliExpress possono avere revisioni PCB leggermente diverse. La tabella seguente è verificata sul modello **SP-ESP32-S3-1.28-BOX** e corrisponde esattamente ai file YAML del firmware.

| Pin GPIO | Funzione | Sottosistema | Note |
| :---: | :--- | :--- | :--- |
| **GPIO1** | ADC1 Canale 0 | Batteria | Partitore resistivo 2:1 (`3.3V -> 0%`, `4.2V -> 100%`) |
| **GPIO2** | SPI MOSI | Display (`GC9A01A`) | Dati seriali verso LCD |
| **GPIO4** | SPI CLK | Display (`GC9A01A`) | Clock SPI a 80 MHz |
| **GPIO5** | SPI CS | Display (`GC9A01A`) | Chip Select (attivo BASSO) |
| **GPIO6** | Touch Reset | Touch (`CST816D`) | Linea di reset hardware |
| **GPIO7** | I2C SCL (Touch) | Touch (`CST816D`) | Clock I2C dedicato Touch (400 kHz) |
| **GPIO8** | I2S DOUT | Speaker Audio | Dati audio I2S |
| **GPIO9** | I2S BCLK | Codec (`ES8311`) | Bit clock I2S |
| **GPIO10** | I2S DIN | Microfono Audio (`ES8311`) | Ingresso seriale I2S dall'ADC microfono analogico ES8311 (`16 kHz`) |
| **GPIO11** | I2C SDA (Touch) | Touch (`CST816D`) | Dati I2C dedicato Touch |
| **GPIO12** | Touch INT | Touch (`CST816D`) | Interrupt capacitivo |
| **GPIO14** | I2C SCL (Audio) | Codec (`ES8311`) | Clock I2C controllo audio (400 kHz) |
| **GPIO15** | I2C SDA (Audio) | Codec (`ES8311`) | Dati I2C controllo audio (indirizzo `0x18`) |
| **GPIO16** | I2S MCLK | Codec (`ES8311`) | Master clock I2S |
| **GPIO38** | LCD Reset | Display (`GC9A01A`) | Reset hardware LCD |
| **GPIO41** | Ingresso Digitale | Stato Ricarica | ALTO quando collegato a USB-C 5V |
| **GPIO42** | LEDC PWM | Retroilluminazione | Attivo BASSO (`inverted: true`), PWM 1 kHz |
| **GPIO45** | I2S LRCLK | Codec (`ES8311`) | Word select I2S (`ignore_strapping_warning: true`) |
| **GPIO46** | Uscita Digitale | Enable Amplificatore | Abilita amplificatore NS4168 (attivo ALTO) |
| **GPIO47** | LCD DC | Display (`GC9A01A`) | Controllo Data / Command |

---

## 3. Backup del Firmware Originale (`esptool`)

```bash
# Backup Flash da 16MB
esptool.py --port COM_PORT --baud 921600 read_flash 0 0x1000000 stock_xiaozhi_backup.bin

# Ripristino
esptool.py --port COM_PORT --baud 921600 write_flash 0 stock_xiaozhi_backup.bin
```
