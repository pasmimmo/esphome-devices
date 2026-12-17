# Development Tools (`.dev-tools/`)

This directory holds repository-internal validation, synchronization, and test utilities. Nothing inside `.dev-tools/` is flashed onto ESPHome devices.

## Contents

| File / Folder | Purpose |
| :--- | :--- |
| `sync_standalone.py` | Generates and checks `<device>-standalone.yaml` from modular configs + `common/packages/*`. |
| `compare_esphome_config.py` | Semantically compares modular vs standalone resolved `esphome config` YAML outputs. |
| `check.ps1` | Windows PowerShell quality gate runner (`pytest`, `ruff`, `yamllint`, standalone parity, `esphome config` semantic diff). |
| `tests/` | Automated unit and integration tests for repository tooling. |
| `TASK_PROGRESS.md` | Ongoing migration, improvement, and backlog tracker. |

## Quick Usage

```powershell
# Run every local validation gate
.\.dev-tools\check.ps1

# Validate a single device
.\.dev-tools\check.ps1 -Device smart-display

# Regenerate all standalone YAML files
.\.venv\Scripts\python.exe .dev-tools\sync_standalone.py --all
```

For full setup instructions (including `uv` and Python 3.12 installation), see [`docs/en/development.md`](../docs/en/development.md) or [`docs/it/development.md`](../docs/it/development.md).
