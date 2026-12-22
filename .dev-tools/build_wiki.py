"""Build GitHub Wiki pages from repository bilingual markdown docs.

Copies every mapped Markdown document into a flat output directory suitable
for pushing to ``<repo>.wiki.git``, rewrites relative links and images so they
remain valid inside GitHub Wiki, and generates ``_Sidebar.md`` and ``_Footer.md``.

Usage:
    python .dev-tools/build_wiki.py --output /tmp/wiki-build
"""

from __future__ import annotations

import argparse
import posixpath
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_REPO = "pasmimmo/esphome-devices"
DEFAULT_BRANCH = "main"

IMAGE_EXTENSIONS = frozenset({".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp"})
SKIP_SCHEMES = ("http://", "https://", "mailto:", "data:")

FENCE_RE = re.compile(r"^\s*(```|~~~)")
MD_LINK_RE = re.compile(r'(!?\[[^\]]*\]\()([^)\s]+)((?:\s+"[^"]*")?\))')
HTML_ATTR_RE = re.compile(r'(\b(?:src|href)=["\'])([^"\']+)(["\'])')

PAGE_MAP: dict[str, str] = {
    "README.md": "Home.md",
    "docs/it/readme.md": "IT-Home.md",
    "docs/en/development.md": "Development-Setup.md",
    "docs/it/development.md": "IT-Development-Setup.md",
    "docs/en/new-device-guide.md": "Adding-a-New-Device.md",
    "CONTRIBUTING.md": "Contributing.md",
    "devices/pellet-level/README.md": "Pellet-Level.md",
    "devices/pellet-level/docs/en/quickstart.md": "Pellet-Level-Quickstart.md",
    "devices/pellet-level/docs/en/hardware.md": "Pellet-Level-Hardware.md",
    "devices/pellet-level/docs/en/architecture-decisions.md": "Pellet-Level-Architecture.md",
    "devices/pellet-level/docs/en/troubleshooting.md": "Pellet-Level-Troubleshooting.md",
    "devices/pellet-level/CHANGELOG.md": "Pellet-Level-Changelog.md",
    "devices/pellet-level/docs/it/readme.md": "IT-Pellet-Level.md",
    "devices/pellet-level/docs/it/quickstart.md": "IT-Pellet-Level-Quickstart.md",
    "devices/pellet-level/docs/it/hardware.md": "IT-Pellet-Level-Hardware.md",
    "devices/pellet-level/docs/it/troubleshooting.md": "IT-Pellet-Level-Troubleshooting.md",
    "devices/smart-display/README.md": "Smart-Display.md",
    "devices/smart-display/docs/en/quickstart.md": "Smart-Display-Quickstart.md",
    "devices/smart-display/docs/en/hardware.md": "Smart-Display-Hardware.md",
    "devices/smart-display/docs/en/architecture-decisions.md": "Smart-Display-Architecture.md",
    "devices/smart-display/docs/en/bluetooth-proxy.md": "Smart-Display-Bluetooth-Proxy.md",
    "devices/smart-display/docs/en/troubleshooting.md": "Smart-Display-Troubleshooting.md",
    "devices/smart-display/CHANGELOG.md": "Smart-Display-Changelog.md",
    "devices/smart-display/docs/it/readme.md": "IT-Smart-Display.md",
    "devices/smart-display/docs/it/quickstart.md": "IT-Smart-Display-Quickstart.md",
    "devices/smart-display/docs/it/hardware.md": "IT-Smart-Display-Hardware.md",
    "devices/smart-display/docs/it/bluetooth-proxy.md": "IT-Smart-Display-Bluetooth-Proxy.md",
    "devices/smart-display/docs/it/troubleshooting.md": "IT-Smart-Display-Troubleshooting.md",
}


def resolve_target(
    raw_target: str,
    source_rel: str,
    repo_root: Path,
    page_map: dict[str, str],
    repo: str,
    branch: str,
    is_image: bool = False,
) -> str:
    """Resolve a relative link or image target for GitHub Wiki rendering."""
    if not raw_target or raw_target.startswith("#") or raw_target.startswith(SKIP_SCHEMES):
        return raw_target

    path_part, sep, fragment = raw_target.partition("#")
    if not path_part:
        return raw_target

    source_dir = posixpath.dirname(source_rel)
    joined = posixpath.join(source_dir, path_part) if source_dir else path_part
    normalized = posixpath.normpath(joined)
    if normalized == ".":
        normalized = ""

    if normalized in page_map:
        return f"{Path(page_map[normalized]).stem}{sep}{fragment}"

    ext = Path(normalized).suffix.lower()
    if is_image or ext in IMAGE_EXTENSIONS:
        return f"https://raw.githubusercontent.com/{repo}/{branch}/{normalized}"

    if path_part.endswith("/") or (normalized and (repo_root / normalized).is_dir()):
        dir_path = normalized.rstrip("/")
        if dir_path:
            return f"https://github.com/{repo}/tree/{branch}/{dir_path}"
        return f"https://github.com/{repo}/tree/{branch}"

    return f"https://github.com/{repo}/blob/{branch}/{normalized}{sep}{fragment}"


def rewrite_markdown(
    content: str,
    source_rel: str,
    repo_root: Path,
    page_map: dict[str, str],
    repo: str,
    branch: str,
) -> str:
    """Rewrite relative Markdown/HTML links and images outside fenced code blocks."""

    def _replace_md(match: re.Match[str]) -> str:
        prefix, target, suffix = match.groups()
        rewritten = resolve_target(
            target,
            source_rel,
            repo_root,
            page_map,
            repo,
            branch,
            is_image=prefix.startswith("!"),
        )
        return f"{prefix}{rewritten}{suffix}"

    def _replace_html(match: re.Match[str]) -> str:
        prefix, target, suffix = match.groups()
        rewritten = resolve_target(
            target,
            source_rel,
            repo_root,
            page_map,
            repo,
            branch,
            is_image=prefix.startswith("src"),
        )
        return f"{prefix}{rewritten}{suffix}"

    output_lines: list[str] = []
    in_fence = False
    for line in content.splitlines(keepends=True):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            output_lines.append(line)
            continue
        if in_fence:
            output_lines.append(line)
            continue
        updated = MD_LINK_RE.sub(_replace_md, line)
        updated = HTML_ATTR_RE.sub(_replace_html, updated)
        output_lines.append(updated)

    return "".join(output_lines)


def render_sidebar() -> str:
    """Return the GitHub Wiki sidebar navigation Markdown."""
    return (
        "### ESPHome Devices\n"
        "- [Home](Home)\n"
        "- [Italiano](IT-Home)\n"
        "\n"
        "### Pellet Level Monitor\n"
        "- [Overview](Pellet-Level) · [IT](IT-Pellet-Level)\n"
        "- [Quickstart](Pellet-Level-Quickstart) · [IT](IT-Pellet-Level-Quickstart)\n"
        "- [Hardware](Pellet-Level-Hardware) · [IT](IT-Pellet-Level-Hardware)\n"
        "- [Architecture (ADR)](Pellet-Level-Architecture)\n"
        "- [Troubleshooting](Pellet-Level-Troubleshooting) · [IT](IT-Pellet-Level-Troubleshooting)\n"
        "- [Changelog](Pellet-Level-Changelog)\n"
        "\n"
        "### Smart Display ESP32-S3\n"
        "- [Overview](Smart-Display) · [IT](IT-Smart-Display)\n"
        "- [Quickstart](Smart-Display-Quickstart) · [IT](IT-Smart-Display-Quickstart)\n"
        "- [Hardware & Pinout](Smart-Display-Hardware) · [IT](IT-Smart-Display-Hardware)\n"
        "- [Architecture (ADR)](Smart-Display-Architecture)\n"
        "- [Bluetooth Proxy](Smart-Display-Bluetooth-Proxy) · [IT](IT-Smart-Display-Bluetooth-Proxy)\n"
        "- [Troubleshooting](Smart-Display-Troubleshooting) · [IT](IT-Smart-Display-Troubleshooting)\n"
        "- [Changelog](Smart-Display-Changelog)\n"
        "\n"
        "### Development\n"
        "- [Local Setup](Development-Setup) · [IT](IT-Development-Setup)\n"
        "- [Adding a New Device](Adding-a-New-Device)\n"
        "- [Contributing](Contributing)\n"
    )


def render_footer(repo: str, branch: str) -> str:
    """Return the GitHub Wiki footer Markdown."""
    return (
        "---\n"
        f"Auto-synced from [`{repo}` (`{branch}`)]"
        f"(https://github.com/{repo}/tree/{branch}). "
        "Please edit the source Markdown files in the repository instead of editing Wiki pages directly.\n"
    )


def build_wiki(
    output_dir: Path,
    repo_root: Path = REPO_ROOT,
    page_map: dict[str, str] = PAGE_MAP,
    repo: str = DEFAULT_REPO,
    branch: str = DEFAULT_BRANCH,
) -> list[Path]:
    """Generate all Wiki pages, sidebar, and footer into ``output_dir``."""
    output_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []

    for source_rel, wiki_name in page_map.items():
        source_path = repo_root / source_rel
        if not source_path.is_file():
            raise FileNotFoundError(f"Wiki source file not found: {source_path}")
        raw_text = source_path.read_text(encoding="utf-8")
        rewritten = rewrite_markdown(raw_text, source_rel, repo_root, page_map, repo, branch)
        dest_path = output_dir / wiki_name
        dest_path.write_text(rewritten, encoding="utf-8", newline="\n")
        written.append(dest_path)

    sidebar_path = output_dir / "_Sidebar.md"
    sidebar_path.write_text(render_sidebar(), encoding="utf-8", newline="\n")
    written.append(sidebar_path)

    footer_path = output_dir / "_Footer.md"
    footer_path.write_text(render_footer(repo, branch), encoding="utf-8", newline="\n")
    written.append(footer_path)

    return written


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for building GitHub Wiki pages."""
    parser = argparse.ArgumentParser(description="Build GitHub Wiki pages from repository docs.")
    parser.add_argument("--output", type=Path, required=True, help="Output directory for Wiki Markdown files.")
    parser.add_argument("--repo", default=DEFAULT_REPO, help="GitHub repository slug (owner/name).")
    parser.add_argument("--branch", default=DEFAULT_BRANCH, help="Source branch for raw/blob/tree URLs.")
    args = parser.parse_args(argv)

    written = build_wiki(args.output, repo=args.repo, branch=args.branch)
    print(f"Generated {len(written)} Wiki files in {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
