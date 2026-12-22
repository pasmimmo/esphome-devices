# Contributing to `esphome-devices`

Thank you for contributing to the **esphome-devices** monorepo!

---

## 1. Reporting Issues, Feature Requests & Security

* **Report a bug:** Use the [Bug Report form](.github/ISSUE_TEMPLATE/bug_report.yml) and attach ESPHome serial/OTA logs (redacting Wi-Fi passwords or API keys).
* **Suggest a feature or new device:** Use the [Feature Request form](.github/ISSUE_TEMPLATE/feature_request.yml).
* **Report a security vulnerability:** Do **not** open a public issue; follow the [Security Policy](.github/SECURITY.md).

---

## 2. Branching & Pull Request Workflow

* Work on `develop` (or feature branches branched from `develop`), targeting Pull Requests to `develop` or `main` using the [Pull Request Template](.github/PULL_REQUEST_TEMPLATE.md).
* Follow [Conventional Commits](https://www.conventionalcommits.org/) with a scope matching the affected area:
  * `feat(pellet-level): ...`
  * `fix(smart-display): ...`
  * `chore(common): ...`
  * `ci(workflows): ...`
  * `docs: ...`

---

## 3. Single Source of Truth (Modular vs Standalone YAML)

Every device provides both:
1. **Modular configuration** (`devices/<slug>/<slug>.yaml` + `packages/` + `common/packages/`)
2. **Standalone all-in-one configuration** (`devices/<slug>/<slug>-standalone.yaml`)

> [!IMPORTANT]
> Never edit `*-standalone.yaml` manually. Edit the modular files and regenerate standalones via:
> ```powershell
> .\.venv\Scripts\python.exe .dev-tools\sync_standalone.py --all
> ```

---

## 4. Naming & Language Standards

* Use **`kebab-case`** for directories, device slugs, YAML filenames, docs, blueprints, and assets.
* Use **`snake_case`** for Python files and YAML internal identifiers (`id:`, `substitutions:` keys).
* Keep code, YAML, comments, Home Assistant examples, and changelogs in **English**. Update both `docs/en/` and `docs/it/` when changing user-facing behavior.
* Never commit `secrets.yaml` or real credentials.

---

## 5. Mandatory Local Verification

Run `.dev-tools/check.ps1` before opening a Pull Request (see [`docs/en/development.md`](docs/en/development.md)):

```powershell
.\.dev-tools\check.ps1
```
