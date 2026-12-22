#!/usr/bin/env python3
"""Generate or verify standalone ESPHome YAMLs from modular device configs.

Reads ``devices/<slug>/device.yaml`` manifests, resolves ``!include`` package
references (including shared ``../../common/packages/*.yaml`` files), preserves
comments and C++ lambda formatting, and generates/checks each device's
standalone single-file YAML with merged top-level sections.

Usage:
    python .dev-tools/sync_standalone.py --all
    python .dev-tools/sync_standalone.py --all --check
    python .dev-tools/sync_standalone.py --device pellet-level
    python .dev-tools/sync_standalone.py --device smart-display --check
"""

from __future__ import annotations

import argparse
import difflib
import re
import sys
from dataclasses import dataclass
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
DEVICES_DIR = REPO_ROOT / "devices"

TOP_KEY_RE = re.compile(r"^([a-zA-Z0-9_]+):(?:\s*(?:#.*)?)?$")
INCLUDE_RE = re.compile(r"^\s+[a-zA-Z0-9_]+:\s*!include\s+(.+?)\s*$")

LIST_DOMAINS = frozenset(
    {
        "ota",
        "i2c",
        "spi",
        "output",
        "light",
        "switch",
        "audio_dac",
        "i2s_audio",
        "microphone",
        "speaker",
        "media_player",
        "display",
        "touchscreen",
        "font",
        "time",
        "globals",
        "script",
        "number",
        "sensor",
        "binary_sensor",
        "text_sensor",
        "button",
    }
)


@dataclass(frozen=True)
class SectionGroup:
    """Ordered group of top-level ESPHome YAML keys for standalone output."""

    title: str | None
    keys: tuple[str, ...]


@dataclass(frozen=True)
class DeviceManifest:
    """Parsed metadata from ``devices/<slug>/device.yaml``."""

    slug: str
    title: str
    device_dir: Path
    entrypoint: Path
    standalone: Path
    platform: str
    section_groups: tuple[SectionGroup, ...]


def load_manifest(manifest_path: Path) -> DeviceManifest:
    """Load and validate a device manifest YAML file."""
    raw = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError(f"Invalid device manifest (expected mapping): {manifest_path}")

    device_dir = manifest_path.parent
    slug = str(raw["slug"])
    title = str(raw["title"])
    entrypoint = device_dir / str(raw["entrypoint"])
    standalone = device_dir / str(raw["standalone"])
    platform = str(raw.get("platform", ""))

    groups: list[SectionGroup] = []
    for entry in raw.get("section_groups", []):
        group_title = entry.get("title")
        keys = tuple(str(k) for k in entry.get("keys", []))
        groups.append(SectionGroup(title=group_title, keys=keys))

    if not groups:
        raise ValueError(f"Manifest {manifest_path} must define 'section_groups'.")

    return DeviceManifest(
        slug=slug,
        title=title,
        device_dir=device_dir,
        entrypoint=entrypoint,
        standalone=standalone,
        platform=platform,
        section_groups=tuple(groups),
    )


def discover_manifests(devices_root: Path = DEVICES_DIR) -> list[DeviceManifest]:
    """Return sorted device manifests found under ``devices/*/device.yaml``."""
    if not devices_root.is_dir():
        return []
    paths = sorted(devices_root.glob("*/device.yaml"))
    return [load_manifest(path) for path in paths]


def _find_content_start(raw_lines: list[str]) -> int:
    """Skip top-of-file banner comment block before the first top-level YAML key."""
    first_key_idx = next(
        (i for i, line in enumerate(raw_lines) if TOP_KEY_RE.match(line)),
        len(raw_lines),
    )
    for i in range(first_key_idx - 1, -1, -1):
        if raw_lines[i].strip() == "":
            return i + 1
    if first_key_idx > 0 and "====" in raw_lines[0]:
        return first_key_idx
    return 0


def _split_trailing_comments(body: list[str]) -> tuple[list[str], list[str]]:
    """Detach trailing comment lines that introduce the following top-level key."""
    trailing: list[str] = []
    while body and (body[-1].strip() == "" or body[-1].startswith("#")):
        if body[-1].strip() == "":
            if trailing:
                break
            body.pop()
        else:
            trailing.append(body.pop())
    trailing.reverse()
    while body and body[-1].strip() == "":
        body.pop()
    return body, trailing


def parse_top_sections(text: str) -> dict[str, tuple[list[str], list[str]]]:
    """Parse a YAML file into ``{top_key: (leading_comments, body_lines)}``."""
    raw_lines = text.splitlines()
    lines = raw_lines[_find_content_start(raw_lines) :]

    sections: dict[str, tuple[list[str], list[str]]] = {}
    current_key: str | None = None
    current_comments: list[str] = []
    current_body: list[str] = []
    pending_comments: list[str] = []

    for line in lines:
        match = TOP_KEY_RE.match(line)
        if match:
            if current_key is not None:
                trimmed_body, trailing = _split_trailing_comments(current_body)
                sections[current_key] = (current_comments, trimmed_body)
                pending_comments = trailing
            current_key = match.group(1)
            current_comments = pending_comments
            current_body = [line]
            pending_comments = []
        elif current_key is None:
            if line.strip().startswith("#"):
                pending_comments.append(line)
            elif line.strip() == "":
                pending_comments = []
        else:
            current_body.append(line)

    if current_key is not None:
        while current_body and current_body[-1].strip() == "":
            current_body.pop()
        sections[current_key] = (current_comments, current_body)

    return sections


def extract_package_paths(modular_text: str, device_dir: Path) -> list[Path]:
    """Extract ``!include`` package paths in declaration order from a modular YAML."""
    paths: list[Path] = []
    in_packages = False
    for line in modular_text.splitlines():
        key_match = TOP_KEY_RE.match(line)
        if key_match:
            in_packages = key_match.group(1) == "packages"
            continue
        if in_packages:
            inc_match = INCLUDE_RE.match(line)
            if inc_match:
                rel_path = inc_match.group(1).strip().strip("'\"")
                paths.append((device_dir / rel_path).resolve())
    return paths


def _build_header_banner(manifest: DeviceManifest) -> str:
    """Create the auto-generated file banner for a standalone YAML."""
    return "\n".join(
        [
            "# ==============================================================================",
            f"# {manifest.title}",
            "# ESPHome Standalone Monolithic Firmware Configuration",
            "# ==============================================================================",
            f"# AUTO-GENERATED by .dev-tools/sync_standalone.py from {manifest.entrypoint.name}",
            "# and referenced modular packages. Do not edit manually; run:",
            f"#   python .dev-tools/sync_standalone.py --device {manifest.slug}",
            "# ==============================================================================",
        ]
    )


def _body_starts_with_list_item(body: list[str]) -> bool:
    """Return True when the first content line after the section header is a list item."""
    for line in body[1:]:
        stripped = line.lstrip()
        if stripped and not stripped.startswith("#"):
            return stripped.startswith("-")
    return True


def _append_merged_section(
    out_lines: list[str],
    key: str,
    chunks: list[tuple[list[str], list[str]]],
) -> None:
    """Append a single or merged multi-package top-level YAML section."""
    if len(chunks) == 1:
        comments, body = chunks[0]
        out_lines.extend(comments)
        out_lines.extend(body)
        out_lines.append("")
        return

    if key not in LIST_DOMAINS:
        raise ValueError(f"Non-list section '{key}' defined in multiple packages.")

    first_comments, first_body = chunks[0]
    if not _body_starts_with_list_item(first_body):
        raise ValueError(
            f"Section '{key}' is defined across multiple packages and must use YAML list ('-') syntax."
        )

    out_lines.extend(first_comments)
    out_lines.extend(first_body)
    for extra_comments, extra_body in chunks[1:]:
        if not _body_starts_with_list_item(extra_body):
            raise ValueError(
                f"Section '{key}' chunk in extra package must use YAML list ('-') syntax."
            )
        out_lines.append("")
        out_lines.extend(extra_comments)
        out_lines.extend(extra_body[1:])
    out_lines.append("")


def render_standalone(manifest: DeviceManifest) -> str:
    """Render the complete standalone YAML content for a device manifest."""
    modular_text = manifest.entrypoint.read_text(encoding="utf-8")
    modular_sections = parse_top_sections(modular_text)
    if "substitutions" not in modular_sections:
        raise ValueError(f"Missing 'substitutions:' block in {manifest.entrypoint}")

    package_paths = extract_package_paths(modular_text, manifest.device_dir)
    if not package_paths:
        raise ValueError(f"No package !include entries found in {manifest.entrypoint}")

    merged: dict[str, list[tuple[list[str], list[str]]]] = {
        "substitutions": [modular_sections["substitutions"]]
    }

    for pkg_path in package_paths:
        if not pkg_path.is_file():
            raise FileNotFoundError(f"Included package does not exist: {pkg_path}")
        pkg_sections = parse_top_sections(pkg_path.read_text(encoding="utf-8"))
        for key, value in pkg_sections.items():
            if key == "substitutions":
                continue
            merged.setdefault(key, []).append(value)

    known_keys = {key for group in manifest.section_groups for key in group.keys}
    unknown_keys = set(merged) - known_keys
    if unknown_keys:
        raise ValueError(
            f"[{manifest.slug}] Unmapped top-level YAML sections in device.yaml: {sorted(unknown_keys)}"
        )

    out_lines: list[str] = [_build_header_banner(manifest), ""]

    for group in manifest.section_groups:
        group_keys = [key for key in group.keys if key in merged]
        if not group_keys:
            continue

        if group.title is not None:
            out_lines.extend(
                [
                    "# ==============================================================================",
                    f"# {group.title}",
                    "# ==============================================================================",
                ]
            )

        for key in group_keys:
            _append_merged_section(out_lines, key, merged[key])

    while out_lines and out_lines[-1] == "":
        out_lines.pop()

    cleaned = [line.rstrip() if line.strip() else "" for line in out_lines]
    return "\n".join(cleaned) + "\n"


def sync_device(manifest: DeviceManifest, check_only: bool) -> bool:
    """Sync or verify a single device's standalone YAML. Returns True on success."""
    generated = render_standalone(manifest)
    rel_standalone = manifest.standalone.relative_to(REPO_ROOT).as_posix()

    if check_only:
        if not manifest.standalone.is_file():
            print(f"ERROR: {rel_standalone} does not exist.", file=sys.stderr)
            return False
        current = manifest.standalone.read_text(encoding="utf-8")
        if current == generated:
            print(f"OK: {rel_standalone} is in sync.")
            return True
        diff = "".join(
            difflib.unified_diff(
                current.splitlines(keepends=True),
                generated.splitlines(keepends=True),
                fromfile=rel_standalone,
                tofile="generated",
            )
        )
        print(f"ERROR: {rel_standalone} is out of sync:\n{diff}", file=sys.stderr)
        return False

    manifest.standalone.write_text(generated, encoding="utf-8", newline="\n")
    print(f"Generated {rel_standalone} ({len(generated.splitlines())} lines).")
    return True


def _select_manifests(all_manifests: list[DeviceManifest], device_slugs: list[str] | None, run_all: bool) -> list[DeviceManifest]:
    """Filter manifests according to ``--all`` or ``--device`` flags."""
    if not all_manifests:
        raise ValueError(f"No device manifests found under {DEVICES_DIR}")

    if run_all:
        return all_manifests

    if not device_slugs:
        raise ValueError("Specify either --all or --device <slug>.")

    by_slug = {m.slug: m for m in all_manifests}
    selected: list[DeviceManifest] = []
    for slug in device_slugs:
        if slug not in by_slug:
            available = ", ".join(sorted(by_slug))
            raise ValueError(f"Unknown device '{slug}'. Available: {available}")
        selected.append(by_slug[slug])
    return selected


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate or verify standalone ESPHome YAML files.")
    parser.add_argument(
        "--all",
        action="store_true",
        help="Process all devices discovered under devices/*/device.yaml.",
    )
    parser.add_argument(
        "--device",
        action="append",
        dest="devices",
        help="Device slug to process (can be repeated).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify standalone files match modular sources without modifying them.",
    )
    args = parser.parse_args()

    manifests = _select_manifests(discover_manifests(), args.devices, args.all)
    all_ok = True
    for manifest in manifests:
        if not sync_device(manifest, check_only=args.check):
            all_ok = False
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
