# Architecture Decision Records (ADR)

This document records the key architectural and engineering decisions implemented in **Pellet Level Monitor** (`Wemos D1 Mini ESP8266 + VL53L0X ToF`).

---

## Index of Architecture Decisions

* [ADR-01: Dual-Stage Median + SMA Filter Pipeline for Sawdust Rejection](#adr-01-dual-stage-median--sma-filter-pipeline-for-sawdust-rejection)
* [ADR-02: Optical Time-of-Flight (VL53L0X) vs Ultrasonic Ranging (HC-SR04)](#adr-02-optical-time-of-flight-vl53l0x-vs-ultrasonic-ranging-hc-sr04)
* [ADR-03: I2C Bus Frequency Locked at 100 kHz for Stove EMI Immunity](#adr-03-i2c-bus-frequency-locked-at-100-khz-for-stove-emi-immunity)
* [ADR-04: Flash-Persisted Runtime Calibration vs Hardcoded Lambda Constants](#adr-04-flash-persisted-runtime-calibration-vs-hardcoded-lambda-constants)
* [ADR-05: Event-Driven Status, Hysteresis & Pre-Filter Optical Fault Detection](#adr-05-event-driven-status-hysteresis--pre-filter-optical-fault-detection)
* [ADR-06: Automated Dual-File Synchronization & Safe Mode Recovery](#adr-06-automated-dual-file-synchronization--safe-mode-recovery)

---

## ADR-01: Dual-Stage Median + SMA Filter Pipeline for Sawdust Rejection

### Status
**Accepted** (Implemented in `packages/pellet-sensor.yaml` & `pellet-level-standalone.yaml`)

### Context
Inside a pellet stove hopper, pouring a bag creates airborne sawdust clouds (single-sample short spikes) while auger feeding causes $\pm 5\text{ mm}$ surface ripples. Because an arithmetic mean (`SMA`) has a $0\%$ outlier breakdown point, a single sawdust spike corrupts readings for minutes.

### Decision
Implement a two-stage cascaded filter:
1. **Stage 1 (`median`, window 5, $50\%$ breakdown point):** discards transient sawdust outliers completely.
2. **Stage 2 (`sliding_window_moving_average`, window 6):** smooths pellet cone surface avalanches.

### Consequences
* **Positive:** Complete immunity to sawdust clouds and stable UI readings.
* **Negative:** Step changes settle over $3\text{--}4$ cycles, bypassed immediately via **Measure Now** (`burst_measure_pellet`, 8 samples every $200\text{ ms}$).

---

## ADR-02: Optical Time-of-Flight (VL53L0X) vs Ultrasonic Ranging (HC-SR04)

### Status
**Accepted** (Hardware Architecture Baseline)

### Decision
Select optical `VL53L0X` ($940\text{ nm}$ laser, $25^\circ$ FoV) over ultrasonic transducers ($30^\circ\text{--}60^\circ$ lobe, acoustic absorption by granular wood pellets, and $\approx 5\%$ speed-of-sound drift between $20^\circ\text{C}$ and $50^\circ\text{C}$).

---

## ADR-03: I2C Bus Frequency Locked at 100 kHz for Stove EMI Immunity

### Status
**Accepted** (Implemented in `packages/pellet-sensor.yaml`)

### Decision
Run software bit-banged I2C at **$100\text{ kHz}$** ($T_{\text{HIGH}} \approx 4.0\,\mu\text{s}$) with `scan: false` and explicit **`timeout: 100ms`** (overriding ESP8266's $1\text{ s}$ default) to resist inductive EMI from stove auger motors, exhaust blowers, and resistive igniters without stalling the main loop.

---

## ADR-04: Flash-Persisted Runtime Calibration vs Hardcoded Lambda Constants

### Status
**Accepted** (Implemented in `packages/core.yaml` & `packages/pellet-sensor.yaml`)

### Decision
Expose `cal_min_distance`, `cal_max_distance`, `cal_tank_capacity_kg`, and `cal_low_threshold_pct` as `number` entities with `restore_value: true` backed by `esp8266: restore_from_flash: true`, plus one-click calibration buttons.

---

## ADR-05: Event-Driven Status, Hysteresis & Pre-Filter Optical Fault Detection

### Status
**Accepted** (Implemented in `packages/pellet-sensor.yaml`)

### Decision
1. Centralize `pellet_low_reserve` and `pellet_hopper_status` updates inside `script: update_pellet_status` (eliminating ~16 ms polling lambdas).
2. Apply configurable $2\%$ hysteresis (`reserve_hysteresis_pct`) to prevent reserve alert flapping.
3. Count pre-filter raw `NaN` readings in `on_raw_value` (`tof_nan_streak`); after `tof_fault_threshold` ($10$) consecutive `NaN` samples, raise `optical_sensor_fault` and set `Hopper Status` to `"Sensor Fault"` (or `"Calibration Error"` when `max_d <= min_d`).

---

## ADR-06: Automated Dual-File Synchronization & Safe Mode Recovery

### Status
**Accepted** (Implemented in `.dev-tools/sync_standalone.py`, `common/packages/base-network.yaml`, and `.github/workflows/ci.yml`)

### Decision
Keep `pellet-level.yaml` + modular packages (including `common/packages/*`) as the single source of truth, deterministically generating `pellet-level-standalone.yaml` via `.dev-tools/sync_standalone.py` and verifying semantic parity via `esphome config` in CI. Enable `safe_mode:` and `Restart (Safe Mode)` for remote OTA recovery without opening the IP55 enclosure.
