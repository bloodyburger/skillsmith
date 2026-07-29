# Adding a skill to Skillsmith

Every skill lives in exactly one place and is consumed three ways: as a ZIP for claude.ai, as a Claude Code plugin, and as a directory copied into `~/.claude/skills/`. Keeping one source of truth is the whole point of the layout, so add files rather than copying them.

## 1. Create the directories

```bash
NAME=your-skill-name
mkdir -p plugins/$NAME/.claude-plugin
mkdir -p plugins/$NAME/skills/$NAME
```

The directory name, the plugin `name`, and the `name` in the skill frontmatter must all be identical. `scripts/validate.py` fails the build if they disagree, because the ZIP root and the plugin loader both key off the directory name.

## 2. Write `plugins/$NAME/skills/$NAME/SKILL.md`

```markdown
---
name: your-skill-name
description: What the skill does, and when Claude should reach for it. Include the trigger keywords a user would actually type.
---

# Skill body
```

Rules the validator enforces:

- `name` is lowercase kebab-case, 64 characters or fewer
- `description` is present and 1024 characters or fewer
- No `.DS_Store` or `__MACOSX` anywhere in the skill

The `description` is the only thing Claude sees when deciding whether to load a skill, so write it for routing. Name the tasks and the keywords, not the philosophy.

Supporting files go alongside `SKILL.md`, typically `references/` for material the skill loads on demand and `assets/` for output templates. Keep `SKILL.md` as the router and push detail into references, so the skill stays cheap to load.

## 3. Write `plugins/$NAME/.claude-plugin/plugin.json`

```json
{
  "name": "your-skill-name",
  "displayName": "Your Skill Name",
  "version": "1.0.0",
  "description": "One line.",
  "author": { "name": "bloodyburger", "url": "https://github.com/bloodyburger" },
  "repository": "https://github.com/bloodyburger/skillsmith",
  "license": "MIT"
}
```

Bump `version` on every change you want existing users to receive. Without a version bump they keep the copy they already installed.

## 4. Add it to the marketplace catalog

Append an entry to the `plugins` array in `.claude-plugin/marketplace.json`. `source` is relative to `metadata.pluginRoot`, which is `./plugins`, so the source is just the directory name. The `version` here must match `plugin.json`.

```json
{
  "name": "your-skill-name",
  "source": "your-skill-name",
  "description": "One line.",
  "version": "1.0.0",
  "category": "research",
  "tags": ["tag-one", "tag-two"]
}
```

## 5. Validate and build

```bash
python3 scripts/validate.py
./scripts/build-zips.sh
```

`validate.py` checks frontmatter, manifest fields, directory-name agreement, version agreement between the two manifests, and that no plugin on disk is missing from the catalog. `build-zips.sh` writes `dist/$NAME.zip` and verifies the archive root is `$NAME/SKILL.md`, which is the layout the claude.ai uploader requires.

## 6. Test the real install paths

Upload `dist/$NAME.zip` at claude.ai and confirm it validates. For Claude Code, point the marketplace at your working copy:

```
/plugin marketplace add ./
/plugin install your-skill-name@skillsmith
/reload-plugins
```

## 7. Release

CI validates every push. Publishing a download is a tag:

```bash
git tag v1.1.0
git push origin v1.1.0
```

The release workflow rebuilds the ZIPs from the tagged source and attaches them to a GitHub Release. Do not upload ZIPs by hand, since a hand-built archive can disagree with the repo and that is exactly the drift this setup exists to prevent.
