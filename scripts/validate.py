#!/usr/bin/env python3
"""Validate every skill and plugin manifest in this repository.

Runs in CI on every push and before every release, so a broken skill never
reaches a download link. Standard library only, no pip install required.

Usage: python3 scripts/validate.py
Exit code 0 = everything valid, 1 = at least one error.
"""

# Defers annotation evaluation so `X | None` and `list[str]` parse on Python 3.8+,
# which keeps this runnable on a stock macOS python3 as well as in CI.
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PLUGINS_DIR = REPO / "plugins"
MARKETPLACE = REPO / ".claude-plugin" / "marketplace.json"

# Limits enforced by the Claude Skills loader.
MAX_NAME = 64
MAX_DESCRIPTION = 1024
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

errors: list[str] = []
warnings: list[str] = []


def error(msg: str) -> None:
    errors.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


def rel(path: Path) -> str:
    return str(path.relative_to(REPO))


def parse_frontmatter(path: Path) -> dict[str, str] | None:
    """Parse the YAML frontmatter block of a SKILL.md.

    Only flat `key: value` pairs are supported, which is all the skill
    frontmatter spec uses. Anything else is reported rather than guessed at.
    """
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        error(f"{rel(path)}: does not start with a `---` frontmatter block")
        return None

    lines = text.split("\n")
    end = None
    for i, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            end = i
            break
    if end is None:
        error(f"{rel(path)}: frontmatter block is never closed with `---`")
        return None

    data: dict[str, str] = {}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            error(f"{rel(path)}: unparseable frontmatter line: {line!r}")
            continue
        key, _, value = line.partition(":")
        if key != key.strip():
            error(f"{rel(path)}: indented frontmatter key {key.strip()!r} is not supported")
            continue
        data[key.strip()] = value.strip().strip("'\"")
    return data


def validate_skill(skill_dir: Path) -> str | None:
    """Validate one skill directory. Returns the declared skill name."""
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        error(f"{rel(skill_dir)}: missing SKILL.md")
        return None

    fm = parse_frontmatter(skill_md)
    if fm is None:
        return None

    name = fm.get("name")
    description = fm.get("description")

    if not name:
        error(f"{rel(skill_md)}: frontmatter is missing required field `name`")
    else:
        if len(name) > MAX_NAME:
            error(f"{rel(skill_md)}: name is {len(name)} chars, limit is {MAX_NAME}")
        if not NAME_RE.match(name):
            error(f"{rel(skill_md)}: name {name!r} must be lowercase kebab-case")
        if name != skill_dir.name:
            error(
                f"{rel(skill_md)}: name {name!r} does not match its directory "
                f"{skill_dir.name!r}; the ZIP and plugin loader both key off the directory"
            )

    if not description:
        error(f"{rel(skill_md)}: frontmatter is missing required field `description`")
    elif len(description) > MAX_DESCRIPTION:
        error(
            f"{rel(skill_md)}: description is {len(description)} chars, "
            f"limit is {MAX_DESCRIPTION}"
        )

    for junk in skill_dir.rglob("*"):
        if junk.name == ".DS_Store" or "__MACOSX" in junk.parts:
            error(f"{rel(junk)}: macOS metadata must not be committed, it breaks ZIP validation")

    # Flag reference files named in SKILL.md that do not exist on disk.
    body = skill_md.read_text(encoding="utf-8")
    for referenced in sorted(set(re.findall(r"\b([A-Z][A-Z0-9-]+\.md)\b", body))):
        if not any(p.name == referenced for p in skill_dir.rglob("*.md")):
            warn(f"{rel(skill_md)}: mentions {referenced} but no such file exists in the skill")

    return name


def main() -> int:
    if not PLUGINS_DIR.is_dir():
        error("plugins/ directory not found")
        return report()

    plugin_dirs = sorted(p for p in PLUGINS_DIR.iterdir() if p.is_dir())
    if not plugin_dirs:
        error("plugins/ contains no plugins")
        return report()

    found: dict[str, dict] = {}

    for plugin_dir in plugin_dirs:
        manifest_path = plugin_dir / ".claude-plugin" / "plugin.json"
        if not manifest_path.is_file():
            error(f"{rel(plugin_dir)}: missing .claude-plugin/plugin.json")
            continue
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            error(f"{rel(manifest_path)}: invalid JSON: {exc}")
            continue

        if manifest.get("name") != plugin_dir.name:
            error(
                f"{rel(manifest_path)}: name {manifest.get('name')!r} does not match "
                f"directory {plugin_dir.name!r}"
            )
        if not manifest.get("version"):
            warn(f"{rel(manifest_path)}: no version set, so every commit counts as a new release")

        skills_dir = plugin_dir / "skills"
        if not skills_dir.is_dir():
            error(f"{rel(plugin_dir)}: missing skills/ directory")
            continue

        skill_dirs = sorted(s for s in skills_dir.iterdir() if s.is_dir())
        if not skill_dirs:
            error(f"{rel(skills_dir)}: contains no skills")
            continue
        for skill_dir in skill_dirs:
            validate_skill(skill_dir)

        found[plugin_dir.name] = manifest

    # Marketplace catalog.
    if not MARKETPLACE.is_file():
        error(".claude-plugin/marketplace.json not found")
        return report()
    try:
        market = json.loads(MARKETPLACE.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        error(f"{rel(MARKETPLACE)}: invalid JSON: {exc}")
        return report()

    for field in ("name", "owner", "plugins"):
        if field not in market:
            error(f"{rel(MARKETPLACE)}: missing required field {field!r}")
    if isinstance(market.get("owner"), dict) and not market["owner"].get("name"):
        error(f"{rel(MARKETPLACE)}: owner.name is required")
    if not NAME_RE.match(market.get("name", "")):
        error(f"{rel(MARKETPLACE)}: marketplace name must be lowercase kebab-case")

    plugin_root = (market.get("metadata") or {}).get("pluginRoot", ".")
    listed = set()
    for entry in market.get("plugins", []):
        name = entry.get("name")
        source = entry.get("source")
        if not name or not source:
            error(f"{rel(MARKETPLACE)}: every plugin entry needs both `name` and `source`")
            continue
        listed.add(name)
        if isinstance(source, str):
            resolved = (REPO / plugin_root / source).resolve()
            if not (resolved / ".claude-plugin" / "plugin.json").is_file():
                error(
                    f"{rel(MARKETPLACE)}: entry {name!r} points at {source!r}, which does "
                    f"not resolve to a plugin directory"
                )
            elif resolved.name != name:
                error(f"{rel(MARKETPLACE)}: entry {name!r} resolves to directory {resolved.name!r}")
        manifest = found.get(name)
        if manifest and entry.get("version") and manifest.get("version"):
            if entry["version"] != manifest["version"]:
                error(
                    f"{rel(MARKETPLACE)}: entry {name!r} version {entry['version']} disagrees "
                    f"with its plugin.json version {manifest['version']}"
                )

    for name in found:
        if name not in listed:
            error(f"{rel(MARKETPLACE)}: plugin {name!r} exists on disk but is not listed")

    return report()


def report() -> int:
    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}")
    if errors:
        print(f"\n{len(errors)} error(s) found.")
        return 1
    print(f"All skills and manifests valid ({len(warnings)} warning(s)).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
