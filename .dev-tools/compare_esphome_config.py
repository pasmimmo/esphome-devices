#!/usr/bin/env python3
"""Compare two resolved ``esphome config`` YAML outputs semantically.

Compares mappings order-insensitively (since ESPHome package merging preserves
source insertion order for top-level keys/substitutions) while preserving strict
ordering for YAML sequences (lists) and exact tag/scalar values.
"""

from __future__ import annotations

import difflib
import sys
from pathlib import Path
from typing import Any

import yaml


class _TagAwareLoader(yaml.SafeLoader):
    """SafeLoader variant that preserves ESPHome custom YAML tags such as !lambda."""


def _construct_unknown(loader: _TagAwareLoader, tag_suffix: str, node: yaml.Node) -> tuple[str, Any]:
    if isinstance(node, yaml.ScalarNode):
        return (tag_suffix, loader.construct_scalar(node))
    if isinstance(node, yaml.SequenceNode):
        return (tag_suffix, loader.construct_sequence(node))
    return (tag_suffix, loader.construct_mapping(node))


_TagAwareLoader.add_multi_constructor("!", _construct_unknown)


def _normalize(obj: Any) -> Any:
    if isinstance(obj, dict):
        return {k: _normalize(v) for k, v in sorted(obj.items(), key=lambda item: str(item[0]))}
    if isinstance(obj, list):
        return [_normalize(item) for item in obj]
    return obj


def compare_configs(modular_path: Path, standalone_path: Path) -> int:
    """Return 0 when resolved configs are semantically identical, else 1 with diff."""
    mod_data = _normalize(yaml.load(modular_path.read_text(encoding="utf-8"), Loader=_TagAwareLoader))
    std_data = _normalize(yaml.load(standalone_path.read_text(encoding="utf-8"), Loader=_TagAwareLoader))
    if mod_data == std_data:
        return 0

    mod_dump = yaml.safe_dump(mod_data, sort_keys=False).splitlines(keepends=True)
    std_dump = yaml.safe_dump(std_data, sort_keys=False).splitlines(keepends=True)
    diff = "".join(difflib.unified_diff(mod_dump, std_dump, fromfile="modular", tofile="standalone"))
    print(diff, file=sys.stderr)
    return 1


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: compare_esphome_config.py <modular.yaml> <standalone.yaml>", file=sys.stderr)
        return 2
    return compare_configs(Path(sys.argv[1]), Path(sys.argv[2]))


if __name__ == "__main__":
    raise SystemExit(main())
