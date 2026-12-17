# Riferimento Hardware, Pinout e Montaggio Ottico

Documentazione hardware completa per **Pellet Level Monitor** basato su **Wemos D1 Mini (ESP8266)** e sensore laser **VL53L0X** (`CJVL53L0XV2`).

---

## 1. Componenti e Specifiche

<p align="center">
  <img src="../../assets/pellet-level-components.jpg" width="60%" alt="Wemos D1 Mini e modulo VL53L0X" />
</p>

| Componente | Specifica |
| :--- | :--- |
| **Scheda MCU** | Wemos (LOLIN) D1 Mini (USB-C) — ESP8266EX @ 80 MHz, 4 MB Flash |
| **Sensore ToF** | STMicroelectronics VL53L0X (`CJVL53L0XV2`, laser $940\text{ nm}$ Classe 1) |
| **Custodia** | Scatola di derivazione stagna IP55/IP65 ($\approx 80 \times 80 \times 40\text{ mm}$) |
| **Fissaggio** | 2 fascette in nylon sulla griglia salvamano del serbatoio |
| **Campo Visivo (FoV)** | Cono ottico da $25^\circ$ |
| **Bus I2C** | $100\text{ kHz}$ @ $3.3\text{V}$ (timeout limitato a $100\text{ ms}$) |

---

## 2. Montaggio nella Scatola IP55 sulla Griglia Salvamano

<p align="center">
  <img src="../../assets/pellet-level-hopper-mount.jpg" width="48%" alt="Scatola IP55 montata sulla griglia" />
  <img src="../../assets/pellet-level-closed-lid.jpg" width="48%" alt="Passaggio cavo dallo sportello chiuso" />
</p>

1. **Protezione Totale dalla Polvere**: Wemos D1 Mini e VL53L0X sono alloggiati dentro la scatola IP55; sul fondo è praticato un foro ($\varnothing\,8\text{--}10\text{ mm}$) esattamente sotto la finestra ottica del sensore.
2. **Riferimento Fisso Indipendente dal Coperchio**: la scatola è fissata alla griglia metallica interna (`griglia salvamano`), così la distanza di riferimento resta invariata sia a sportello aperto che chiuso.
3. **Passaggio Cavo Pulito**: il cavo USB-C esce dall'asola della maniglia superiore senza schiacciare la guarnizione perimetrale in gomma.

---

## 3. Geometria del Fascio Ottico ($25^\circ\text{ FoV}$)

Alla distanza $d$ dalla lente, il diametro dello spot laser è:

$$D_{\text{spot}} = 2 \cdot d \cdot \tan\left(\frac{25^\circ}{2}\right) \approx 0.443 \cdot d$$

| Distanza dalla lente ($d$) | Diametro spot ($D_{\text{spot}}$) | Distanza minima dalle pareti ($r = D_{\text{spot}}/2$) |
| :---: | :---: | :---: |
| **$0.10\text{ m}$ ($10\text{ cm}$ - Pieno)** | $4.4\text{ cm}$ | $\ge 2.5\text{ cm}$ |
| **$0.20\text{ m}$ ($20\text{ cm}$ - Vuoto)** | $8.9\text{ cm}$ | $\ge 4.5\text{ cm}$ |
| **$0.40\text{ m}$ ($40\text{ cm}$)** | $17.7\text{ cm}$ | $\ge 9.0\text{ cm}$ |
