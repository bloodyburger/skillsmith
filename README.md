# Skillsmith

Forged Claude Skills that turn Claude into a specialist instead of a summarizer.

Each skill in this repo installs a named methodology, not a prompt. Frameworks trace to the people who published them, outputs follow a fixed structure, and every skill ends its work with a recommendation rather than a wall of text.

Works with **claude.ai** (ZIP upload), **Claude Code** (plugin marketplace), and any setup that reads `~/.claude/skills/`.

## Skills

| Skill | What it does | Source |
|---|---|---|
| **market-researcher** | Sizes markets with sourced data, profiles competitors with Porter and Dunford, validates product-market fit with Christensen's JTBD, and builds VS/comparison pages that differentiate on strengths. 47 frameworks across 7 reference files. Every number carries a source tag. | [`plugins/market-researcher`](plugins/market-researcher/skills/market-researcher/SKILL.md) |

## Install

### claude.ai (Pro, Max, Team, or Enterprise)

1. Download the skill's `.zip` from the [latest release](https://github.com/bloodyburger/skillsmith/releases/latest). **Do not unzip it.**
2. Open [claude.ai](https://claude.ai), click your profile icon, then **Settings**.
3. Go to **Capabilities**, scroll to **Skills**.
4. Click **+ Add**, then **Upload a skill**, and choose the ZIP.
5. Toggle the skill **on**.

The ZIPs on the releases page are built from this repo by CI on every tag, so the download always matches the source you can read here.

### Claude Code (plugin marketplace)

```
/plugin marketplace add bloodyburger/skillsmith
/plugin install market-researcher@skillsmith
/reload-plugins
```

Update later with `/plugin marketplace update skillsmith`.

### Claude Code (install script)

Copies a skill straight into `~/.claude/skills/`. Needs only `curl` and `tar`.

```bash
curl -fsSL https://raw.githubusercontent.com/bloodyburger/skillsmith/main/scripts/install.sh | bash -s -- market-researcher
```

Run it with no arguments to list what is available, or pass `--all` to install everything. An existing skill of the same name is moved to a timestamped backup rather than overwritten.

### Manual

```bash
git clone https://github.com/bloodyburger/skillsmith.git
cp -R skillsmith/plugins/market-researcher/skills/market-researcher ~/.claude/skills/
```

## Using market-researcher

Once installed, Claude picks the skill up on its own when a request involves market sizing, competitors, positioning, or comparison pages. You can also call a mode directly:

```
/scout Build competitive battlecards for [YOUR PRODUCT] against [COMPETITOR 1], [COMPETITOR 2], and [COMPETITOR 3]. Focus on [PRICING / FEATURES / GTM STRATEGY]. Output for [SALES TEAM / INVESTOR DECK / INTERNAL STRATEGY]. [for: sales]
```

| Command | Mode |
|---|---|
| `/express` | Fast execution, auto-selected framework, minimal questions |
| `/guided` | Structured intake with a framework recommendation (default) |
| `/deep` | Full diagnostic across multiple reference files |
| `/analyst` | Market sizing, PESTEL, SWOT, Five Forces |
| `/scout` | Competitor profiles and battlecards |
| `/strategist` | Positioning, JTBD, product-market fit |
| `/architect` | VS and comparison page briefs |

Add `[use: framework name]` to force a framework, and `[for: executive / technical / sales]` to set depth and format.

## Repository layout

```
.claude-plugin/marketplace.json     Catalog Claude Code reads
plugins/
  market-researcher/
    .claude-plugin/plugin.json      Plugin manifest
    skills/market-researcher/       The skill itself, single source of truth
      SKILL.md
      references/                   Framework reference files
      assets/                       Output templates
scripts/
  validate.py                       Manifest and frontmatter checks
  build-zips.sh                     Packages each skill for claude.ai upload
  install.sh                        Installs into ~/.claude/skills/
```

There is exactly one copy of each skill. The ZIP, the plugin, and the install script all read from `plugins/<name>/skills/<name>/`, so nothing can drift out of sync.

## Adding a skill

See [CONTRIBUTING.md](CONTRIBUTING.md). Short version: create `plugins/<name>/skills/<name>/SKILL.md` plus `plugins/<name>/.claude-plugin/plugin.json`, add an entry to `.claude-plugin/marketplace.json`, then run:

```bash
python3 scripts/validate.py && ./scripts/build-zips.sh
```

## Attribution

The frameworks these skills apply belong to their originators, among them Michael E. Porter, Al Ries and Jack Trout, April Dunford, Clayton Christensen, Sean Ellis, Rahul Vohra, and Bruce Henderson at BCG. The skills teach Claude to apply and cite that published work. They do not reproduce it.

## License

[MIT](LICENSE) for the skill authoring and tooling in this repository.
