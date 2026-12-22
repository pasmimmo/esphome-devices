"""Unit and integration tests for ``.dev-tools/build_wiki.py``."""

from __future__ import annotations

from pathlib import Path

import build_wiki


def test_resolve_target_rewrites_wiki_images_blobs_trees_and_external(tmp_path: Path) -> None:
    examples_dir = tmp_path / "devices" / "demo" / "examples"
    examples_dir.mkdir(parents=True)
    page_map = {"devices/demo/README.md": "Demo-Device.md"}

    assert (
        build_wiki.resolve_target(
            "../README.md#features",
            "devices/demo/docs/guide.md",
            tmp_path,
            page_map,
            "owner/repo",
            "main",
        )
        == "Demo-Device#features"
    )
    assert (
        build_wiki.resolve_target(
            "assets/banner.png",
            "devices/demo/README.md",
            tmp_path,
            page_map,
            "owner/repo",
            "main",
            is_image=True,
        )
        == "https://raw.githubusercontent.com/owner/repo/main/devices/demo/assets/banner.png"
    )
    assert (
        build_wiki.resolve_target(
            "demo.yaml",
            "devices/demo/README.md",
            tmp_path,
            page_map,
            "owner/repo",
            "main",
        )
        == "https://github.com/owner/repo/blob/main/devices/demo/demo.yaml"
    )
    assert (
        build_wiki.resolve_target(
            "examples",
            "devices/demo/README.md",
            tmp_path,
            page_map,
            "owner/repo",
            "main",
        )
        == "https://github.com/owner/repo/tree/main/devices/demo/examples"
    )
    assert (
        build_wiki.resolve_target(
            "https://esphome.io",
            "README.md",
            tmp_path,
            page_map,
            "owner/repo",
            "main",
        )
        == "https://esphome.io"
    )
    assert (
        build_wiki.resolve_target(
            "#section",
            "README.md",
            tmp_path,
            page_map,
            "owner/repo",
            "main",
        )
        == "#section"
    )


def test_rewrite_markdown_handles_html_and_skips_code_fences(tmp_path: Path) -> None:
    page_map = {"devices/demo/README.md": "Demo-Device.md"}
    source = (
        'See [Demo](devices/demo/README.md) and ![Banner](devices/demo/assets/banner.png "Alt").\n'
        '<a href="devices/demo/README.md"><img src="devices/demo/assets/pic.jpg" alt="Pic" /></a>\n'
        "```markdown\n"
        "[Keep](devices/demo/README.md)\n"
        "```\n"
    )
    result = build_wiki.rewrite_markdown(source, "README.md", tmp_path, page_map, "owner/repo", "main")
    assert "[Demo](Demo-Device)" in result
    assert '![Banner](https://raw.githubusercontent.com/owner/repo/main/devices/demo/assets/banner.png "Alt")' in result
    assert '<a href="Demo-Device">' in result
    assert 'src="https://raw.githubusercontent.com/owner/repo/main/devices/demo/assets/pic.jpg"' in result
    assert "[Keep](devices/demo/README.md)" in result


def test_build_wiki_on_real_repo(tmp_path: Path) -> None:
    written = build_wiki.build_wiki(tmp_path)
    assert len(written) == len(build_wiki.PAGE_MAP) + 2

    for filename in ("Home.md", "_Sidebar.md", "_Footer.md", "Pellet-Level.md", "Smart-Display.md", "IT-Home.md"):
        assert (tmp_path / filename).is_file()

    home_text = (tmp_path / "Home.md").read_text(encoding="utf-8")
    assert "https://raw.githubusercontent.com/pasmimmo/esphome-devices/main/devices/pellet-level/assets/banner.png" in home_text
    assert "(Smart-Display)" in home_text
