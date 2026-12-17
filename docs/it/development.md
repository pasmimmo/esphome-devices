# Setup Sviluppo Locale e Strumenti (Windows / `uv`)

> **[English](../en/development.md)** | **Italiano**

Guida per installare e usare in locale tutti gli strumenti di validazione, generazione standalone e compilazione ESPHome con **`uv`** e **Python 3.12** (necessario perché ESPHome/PlatformIO non supportano Python 3.15+).

---

## 1. Prerequisiti

* **Git** (con firma SSH dei commit attiva)
* **`uv`**:
  ```powershell
  winget install astral-sh.uv
  ```
* **Python 3.12** (installabile anche tramite `uv`):
  ```powershell
  uv python install 3.12
  ```

---

## 2. Creazione del Virtual Environment (`.venv`)

Dalla root del repository:

```powershell
uv venv --python 3.12 .venv
uv pip install --python .venv\Scripts\python.exe -r requirements-ci.txt
```

Verifica dei tool installati:

```powershell
.\.venv\Scripts\esphome.exe version
.\.venv\Scripts\yamllint.exe --version
.\.venv\Scripts\ruff.exe --version
.\.venv\Scripts\pytest.exe --version
```

---

## 3. Comandi Principali

### Validazione Completa (`check.ps1`)
Esegue `pytest`, `ruff`, `yamllint`, controllo parità standalone e validazione semantica `esphome config` su tutti i dispositivi:

```powershell
# Tutti i dispositivi
.\.dev-tools\check.ps1

# Solo un dispositivo
.\.dev-tools\check.ps1 -Device smart-display
```

### Rigenerazione File Standalone
Dopo ogni modifica a `common/packages/*.yaml` o `devices/<slug>/packages/*.yaml`:

```powershell
.\.venv\Scripts\python.exe .dev-tools\sync_standalone.py --all
```

### Compilazione & Flash Locale
1. Copia [`secrets.yaml.example`](../../secrets.yaml.example) in `devices/<slug>/secrets.yaml` (ignorato da Git) e inserisci `wifi_ssid` e `wifi_password`.
2. Compila o carica via USB/OTA:
   ```powershell
   .\.venv\Scripts\esphome.exe compile devices\pellet-level\pellet-level.yaml
   .\.venv\Scripts\esphome.exe run devices\smart-display\smart-display.yaml
   ```

---

## 4. Note Rapide su Windows

* Se PowerShell blocca l'esecuzione degli script `.ps1`, avvia con:
  ```powershell
  powershell -ExecutionPolicy Bypass -File .\.dev-tools\check.ps1
  ```
