# Local Development & Tooling Setup (Windows / `uv`)

> **[Versione Italiana](../it/development.md)** | **English**

This guide explains how to set up local validation, standalone YAML generation, and ESPHome compilation/flashing tools on Windows using **`uv`** and **Python 3.12** (required because ESPHome and PlatformIO do not support Python 3.15+).

---

## 1. Prerequisites

* **Git** (with SSH commit signing configured if committing to this repo)
* **`uv`** (Python package & environment manager):
  ```powershell
  winget install astral-sh.uv
  ```
* **Python 3.12** (can be fetched automatically by `uv`):
  ```powershell
  uv python install 3.12
  ```

---

## 2. Create the Project Virtual Environment (`.venv`)

From the repository root:

```powershell
uv venv --python 3.12 .venv
uv pip install --python .venv\Scripts\python.exe -r requirements-ci.txt
```

Verify installed tool versions:

```powershell
.\.venv\Scripts\esphome.exe version
.\.venv\Scripts\yamllint.exe --version
.\.venv\Scripts\ruff.exe --version
.\.venv\Scripts\pytest.exe --version
```

---

## 3. Daily Commands

### Run Full Quality Gate (`check.ps1`)
Runs `pytest`, `ruff`, `yamllint`, standalone parity verification, and `esphome config` semantic diffing for all devices (or one device with `-Device`):

```powershell
# All devices
.\.dev-tools\check.ps1

# Single device
.\.dev-tools\check.ps1 -Device smart-display
```

### Regenerate Standalone YAML Files
After editing `common/packages/*.yaml` or `devices/<slug>/packages/*.yaml`:

```powershell
.\.venv\Scripts\python.exe .dev-tools\sync_standalone.py --all
```

### Compile & Flash Firmware Locally
1. Copy [`secrets.yaml.example`](../../secrets.yaml.example) to `devices/<slug>/secrets.yaml` (git-ignored) and fill in your `wifi_ssid` / `wifi_password`.
2. Compile or upload via USB/OTA:
   ```powershell
   .\.venv\Scripts\esphome.exe compile devices\pellet-level\pellet-level.yaml
   .\.venv\Scripts\esphome.exe run devices\smart-display\smart-display.yaml
   ```

---

## 4. Troubleshooting Local Checks

* **ExecutionPolicy blocks `.ps1` scripts on Windows**:
  ```powershell
  powershell -ExecutionPolicy Bypass -File .\.dev-tools\check.ps1
  ```
* **ESPHome complains about missing `secrets.yaml` during manual CLI runs**:
  `check.ps1` manages temporary mock secrets automatically, whereas direct `esphome compile` / `esphome run` calls expect `devices/<slug>/secrets.yaml` alongside the device YAML.
