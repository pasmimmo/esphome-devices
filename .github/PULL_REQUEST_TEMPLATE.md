## Description

Briefly describe the changes introduced by this Pull Request.

## Target Scope

- [ ] `pellet-level`
- [ ] `smart-display`
- [ ] `common/` or `.dev-tools/`
- [ ] Documentation / CI

## Checklist & Verification

- [ ] Edits were made in modular YAML (`devices/<slug>/<slug>.yaml`, `devices/<slug>/packages/*.yaml`, or `common/packages/*.yaml`), never by editing `*-standalone.yaml` directly
- [ ] `.venv\Scripts\python.exe .dev-tools\sync_standalone.py --all --check` passes (exits `0`)
- [ ] `.dev-tools\check.ps1` passes (`pytest`, `ruff`, `yamllint`, `esphome config` + semantic parity)
- [ ] Bilingual documentation (`README.md`, `docs/en/`, `docs/it/`) and device `CHANGELOG.md` updated where applicable
- [ ] No private credentials (`secrets.yaml`) are included in the commit
