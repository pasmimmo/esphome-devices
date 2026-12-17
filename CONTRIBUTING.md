# Contributing to `esphome-devices`

Thank you for contributing to the **esphome-devices** monorepo!

---

## 1. Branching & Pull Request Workflow

* Work on `develop` (or feature branches branched from `develop`), targeting Pull Requests to `develop` or `main` as appropriate.
* Follow [Conventional Commits](https://www.conventionalcommits.org/) with a scope matching the affected area:
  * `feat(pellet-level): ...`
  * `fix(smart-display): ...`
  * `chore(common): ...`
  * `ci(workflows): ...`
  * `docs: ...`

---

## 2. Single Source of Truth (Modular vs Standalone YAML)

Every device provides both:
1. **Modular configuration** (`devices/<slug>/<slug>.yaml` + `packages/` + `common/packages/`)
2. **Standalone all-in-one configuration** (`devices/<slug>/<slug>-standalone.yaml`)

> [!IMPORTANT]
> Never edit `*-standalone.yaml` manually. Edit the modular files and regenerate standalones via:
> ```powershell
> .\.venv\Scripts\python.exe .dev-tools\sync_standalone.py --all
> ```

---

## 3. Naming & Language Standards

* Use **`kebab-case`** for directories, device slugs, YAML filenames, docs, blueprints, and assets.
* Use **`snake_case`** for Python files and YAML internal identifiers (`id:`, `substitutions:` keys).
* Keep code, YAML, comments, Home Assistant examples, and changelogs in **English**. Update both `docs/en/` and `docs/it/` when changing user-facing behavior.
* Never commit `secrets.yaml` or real credentials.

---

## 4. Mandatory Local Verification

Run `.dev-tools/check.ps1` before opening a Pull Request (see [`docs/en/development.md`](docs/en/development.md)):

```powershell
.\.dev-tools\check.ps1
```
