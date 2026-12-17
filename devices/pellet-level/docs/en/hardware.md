# Hardware Reference, Pinout & Optical Mounting Guide

Complete hardware documentation for **Pellet Level Monitor** based on the **Wemos D1 Mini (ESP8266)** and **STMicroelectronics VL53L0X** (`CJVL53L0XV2`) Time-of-Flight (ToF) laser ranging module.

---

## 1. Hardware Specifications & Bill of Materials (BOM)

<p align="center">
  <img src="../../assets/pellet-level-components.jpg" width="60%" alt="Wemos D1 Mini and CJVL53L0XV2 Components" />
</p>

| Component | Specification |
| :--- | :--- |
| **Microcontroller Board** | Wemos (LOLIN) D1 Mini (USB-C) — ESP8266EX @ 80 MHz, 4 MB Flash |
| **ToF Ranging Sensor** | STMicroelectronics VL53L0X (`CJVL53L0XV2`, 940 nm VCSEL Eye-Safe Class 1 Laser) |
| **Enclosure** | Compact IP55/IP65 Electrical Junction Box ($\approx 80 \times 80 \times 40\text{ mm}$) |
| **Fastening** | 2x Nylon zip-ties anchored to the hopper metal safety grid |
| **Measurement Principle** | Optical Time-of-Flight (photon travel time — independent of pellet color/reflectance) |
| **Effective Range** | $0.03\text{ m}$ ($3\text{ cm}$) to $1.20\text{ m}$ ($120\text{ cm}$) |
| **Field of View (FoV)** | $25^\circ$ conical sensing zone |
| **Interface** | I2C Bus @ $100\text{ kHz}$ ($3.3\text{V}$ logic) |
| **Power Supply** | $5\text{V}$ via USB-C cable ($\approx 70\text{ mA}$ average with Wi-Fi Light Sleep) |

---

## 2. Complete Wiring & Pinout

```mermaid
flowchart LR
    subgraph D1["Wemos D1 Mini (ESP8266)"]
        P3V3["3V3 (3.3V Out)"]
        PGND["GND"]
        PD1["D1 (GPIO5 - SCL)"]
        PD2["D2 (GPIO4 - SDA)"]
    end

    subgraph TOF["CJVL53L0XV2 ToF Sensor"]
        TVIN["VCC"]
        TGND["GND"]
        TSCL["SCL"]
        TSDA["SDA"]
        TGPIO1["GPIO1 (NC)"]
        TXSHUT["XSHUT (NC)"]
    end

    P3V3 ===|"Red (3.3V)"| TVIN
    PGND ===|"Black (GND)"| TGND
    PD1 ===|"Yellow (I2C Clock)"| TSCL
    PD2 ===|"Blue (I2C Data)"| TSDA
```

| Wemos D1 Mini Label | ESP8266 GPIO | CJVL53L0XV2 Pin | Electrical Notes |
| :---: | :---: | :---: | :--- |
| **3V3** | — | **VCC** | Powered from onboard 3.3V LDO regulator (max $500\text{ mA}$) |
| **GND** | — | **GND** | Common ground reference |
| **D1** | `GPIO5` | **SCL** | I2C Clock ($100\text{ kHz}$) with onboard pull-up resistor |
| **D2** | `GPIO4` | **SDA** | I2C Data with onboard pull-up resistor |
| — | — | **GPIO1** | Leave unconnected (not required in polled mode) |
| — | — | **XSHUT** | Leave unconnected (pulled HIGH internally on breakout) |

---

## 3. Real-World Enclosure & Hopper Grid Mounting

<p align="center">
  <img src="../../assets/pellet-level-hopper-mount.jpg" width="48%" alt="IP55 Enclosure Mounted on Hopper Safety Grid" />
  <img src="../../assets/pellet-level-closed-lid.jpg" width="48%" alt="Cable Routed Through Closed Lid Handle Slot" />
</p>

1. **Complete Dust Protection**:
   - Both the Wemos D1 Mini and the VL53L0X are housed inside a sealed **IP55 junction box** on a mini breadboard.
   - An $\varnothing\,8\text{--}10\text{ mm}$ aperture is drilled into the bottom face directly under the VL53L0X optical window.
2. **Rigid Alignment Above the Auger Intake**:
   - Fastened with crossed nylon zip-ties to the fixed metal safety grid (`griglia salvamano`), keeping reference distance identical whether the top lid is open or closed.
3. **Zero-Pinch Cable Routing**:
   - The USB power cable exits cleanly through the recessed lid handle cutout without compressing the perimeter rubber seal.

---

## 4. Optical Geometry ($25^\circ\text{ FoV}$)

At distance $d$ from the lens, the laser spot diameter $D_{\text{spot}}$ is:

$$D_{\text{spot}} = 2 \cdot d \cdot \tan\left(\frac{25^\circ}{2}\right) \approx 0.443 \cdot d$$

| Distance from Lens ($d$) | Laser Spot Diameter ($D_{\text{spot}}$) | Minimum Wall Clearance ($r = D_{\text{spot}}/2$) |
| :---: | :---: | :---: |
| **$0.10\text{ m}$ ($10\text{ cm}$ - Full)** | $4.4\text{ cm}$ | $\ge 2.5\text{ cm}$ from side walls |
| **$0.20\text{ m}$ ($20\text{ cm}$ - Empty)** | $8.9\text{ cm}$ | $\ge 4.5\text{ cm}$ from side walls |
| **$0.40\text{ m}$ ($40\text{ cm}$)** | $17.7\text{ cm}$ | $\ge 9.0\text{ cm}$ from side walls |
