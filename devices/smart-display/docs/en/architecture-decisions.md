# Architecture Decision Records (ADR)

Critical engineering and hardware trade-off decisions implemented in **Smart Display** (`SP-ESP32-S3-1.28-BOX`).

---

## Index

* [ADR-01: Display SPI Bus Frequency at 80 MHz vs 40 MHz](#adr-01-display-spi-bus-frequency-at-80-mhz-vs-40-mhz)
* [ADR-02: Passive BLE Proxy vs Active Tracking Mode](#adr-02-passive-ble-proxy-vs-active-tracking-mode)
* [ADR-03: Dynamic GPIO46 Power Gating for NS4168 Class-D Amplifier](#adr-03-dynamic-gpio46-power-gating-for-ns4168-class-d-amplifier)
* [ADR-04: LIFO 10-Item Notification Queue for Real-Time Glanceability](#adr-04-lifo-10-item-notification-queue-for-real-time-glanceability)
* [ADR-05: Event-Driven SNTP Synchronization vs Cyclic Polling](#adr-05-event-driven-sntp-synchronization-vs-cyclic-polling)

---

## ADR-01: Display SPI Bus Frequency at 80 MHz vs 40 MHz

### Status
**Accepted** (`packages/display.yaml`, `smart-display-standalone.yaml`)

### Analysis
A full 240x240 RGB565 frame is $57,600 \times 16 = 921,600\text{ bits}$ ($112.5\text{ KB}$). At a 30 FPS budget ($33.33\text{ ms}$):
* **40 MHz SPI:** $23.04\text{ ms}$ transfer leaves only $10.29\text{ ms}$ ($30.8\%$) for LVGL rendering.
* **80 MHz SPI:** $11.52\text{ ms}$ transfer leaves $21.81\text{ ms}$ ($65.4\%$) for LVGL rendering and DMA.

Combined with a 12% LVGL draw buffer inside internal SRAM (`packages/ui.yaml`), this prevents PSRAM contention and screen tearing.

---

## ADR-02: Passive BLE Proxy vs Active Tracking Mode

### Status
**Accepted** (`packages/core.yaml`, `smart-display-standalone.yaml`)

### Decision
Configure `bluetooth_proxy` in passive mode (`active: false`). Active GATT scanning/connections share the single 2.4 GHz radio with Wi-Fi and cause I2S DMA audio underruns (stuttering TTS) and high SRAM usage. Passive mode relays BTHome, Xiaomi Mi Flora, and BLE beacons cleanly with zero audio stutter.

---

## ADR-03: Dynamic GPIO46 Power Gating for NS4168 Class-D Amplifier

### Status
**Accepted** (`packages/audio.yaml`, `smart-display-standalone.yaml`)

### Decision
Drive `GPIO46` (`audio_amp`, internal GPIO switch) HIGH only during `on_announcement` / `on_play` and turn it OFF after a `1000ms` delay on `on_idle`. This eliminates standby Class-D switching hiss and saves $\approx 20\text{ mA}$ quiescent current.

---

## ADR-04: LIFO 10-Item Notification Queue for Real-Time Glanceability

### Status
**Accepted** (`packages/notifications.yaml`, `packages/ui.yaml`)

### Decision
Maintain a bounded 10-slot LIFO queue (`notif_texts`, `notif_icons`, `notif_colors`) so critical new alerts (doorbell, leaks, pellet stove reserve) appear immediately at index `0`, waking the screen and arming an optional auto-dismiss timeout.

---

## ADR-05: Event-Driven SNTP Synchronization vs Cyclic Polling

### Status
**Accepted** (`packages/core.yaml`, `packages/ui.yaml`)

### Decision
Update `clock_label` strictly on `on_time_sync`, minute rollover (`on_time: seconds: 0`), and `home_page.on_load` instead of polling every few seconds, keeping LVGL rendering smooth and minimizing CPU wake-ups.
