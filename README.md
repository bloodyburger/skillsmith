# Skillsmith

Forged Claude Skills that turn Claude into a specialist instead of a summarizer.

Each skill in this repo installs a named methodology, not a prompt. Frameworks trace to the people who published them, outputs follow a fixed structure, and every skill ends its work with a recommendation rather than a wall of text.

Works with **claude.ai** (ZIP upload), **Claude Code** (plugin marketplace), and any setup that reads `~/.claude/skills/`.

## Skills

| Skill | What it does | Source |
|---|---|---|
| **frontend-dev** | Builds UI components to contract with all 7 states (default, hover, focus, active, disabled, error, loading), WCAG AA accessibility, OWASP security patterns, and test scaffolds. Brad Frost, Kent C. Dodds, Heydon Pickering, and Addy Osmani across 7 reference files. It implements, it does not design. | [`plugins/frontend-dev`](plugins/frontend-dev/skills/frontend-dev/SKILL.md) |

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
/plugin install frontend-dev@skillsmith
/reload-plugins
```

Update later with `/plugin marketplace update skillsmith`.

### Claude Code (install script)

Copies a skill straight into `~/.claude/skills/`. Needs only `curl` and `tar`.

```bash
curl -fsSL https://raw.githubusercontent.com/bloodyburger/skillsmith/main/scripts/install.sh | bash -s -- frontend-dev
```

Run it with no arguments to list what is available, or pass `--all` to install everything. An existing skill of the same name is moved to a timestamped backup rather than overwritten.

### Manual

```bash
git clone https://github.com/bloodyburger/skillsmith.git
cp -R skillsmith/plugins/frontend-dev/skills/frontend-dev ~/.claude/skills/
```

## Using frontend-dev

Once installed, Claude picks the skill up on its own when a request involves building a component, implementing a spec, or auditing frontend code. Give it a component and design tokens and it builds:

```
Build a notification toast in React + Tailwind. Tokens: primary #2563EB, success #16A34A, error #DC2626, warning #F59E0B, text #111827, gray #6B7280. Four variants, auto-dismiss after 5s, manual close, stacks when multiple fire. WCAG AA. Mobile first. Include tests.
```

| Command | Mode |
|---|---|
| `/express` | Fast execution, auto-selected patterns, minimal questions |
| `/guided` | Spec validation before building (default) |
| `/deep` | Multi-reference build with framework annotations and a full test suite |
| `/validate` | Run the Contract Validator against a spec without building |
| `/build` | Skip to the Component Builder, assumes the contract is settled |
| `/audit` | Score existing code on state coverage, accessibility, and security |

Add `[use: framework name]` to force a specific pattern.

What it enforces on every component: all 7 states (default, hover, focus, active, disabled, error, loading), WCAG AA contrast and focus and keyboard and touch targets, OWASP patterns wherever the component touches user input or auth, design tokens rather than hardcoded values, mobile-first breakpoint order, and a test scaffold. Anything the spec leaves undefined gets flagged and confirmed, never silently invented.

It does not make design decisions. Ask it to pick your colors and it will ask you to decide first.

## Repository layout

```
.claude-plugin/marketplace.json     Catalog Claude Code reads
plugins/
  frontend-dev/
    .claude-plugin/plugin.json      Plugin manifest
    skills/frontend-dev/            The skill itself, single source of truth
      SKILL.md
      references/                   Framework reference files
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

The patterns these skills apply belong to their originators, among them Brad Frost (Atomic Design), Kent C. Dodds (Testing Trophy), Heydon Pickering (inclusive components), Addy Osmani (rendering patterns), Luke Wroblewski (Mobile First), the W3C Web Accessibility Initiative (WCAG), and OWASP. The skills teach Claude to apply and cite that published work. They do not reproduce it.

## License

[MIT](LICENSE) for the skill authoring and tooling in this repository.
