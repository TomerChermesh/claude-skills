<p align="center">
  <img src="assets/banner.svg" alt="Claude Skills: a plugin marketplace by Tomer Chermesh" width="100%">
</p>

<p align="center">
  <a href="https://github.com/TomerChermesh/claude-skills/releases/latest"><img src="https://img.shields.io/github/v/release/TomerChermesh/claude-skills?style=flat-square&color=2563eb&labelColor=020617&label=release" alt="Latest release"></a>
  <a href="https://github.com/TomerChermesh/claude-skills/actions/workflows/validate.yml"><img src="https://img.shields.io/github/actions/workflow/status/TomerChermesh/claude-skills/validate.yml?branch=main&style=flat-square&labelColor=020617&label=validate" alt="Validate"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-All_rights_reserved-2563eb?style=flat-square&labelColor=020617" alt="License: all rights reserved"></a>
  <a href="https://tomerchermesh.com/#claude-skills"><img src="https://img.shields.io/badge/site-tomerchermesh.com-2563eb?style=flat-square&labelColor=020617" alt="tomerchermesh.com"></a>
</p>

Skills I build and use with Claude, packaged as a **plugin marketplace**. Add it once and you get every skill here, plus updates when I ship them. You can also download any single skill as a ZIP.

## Skills

<p align="center">
  <a href="plugins/mail-polish"><img src="assets/mail-polish-card.svg" alt="Mail Polish: turns a messy mailbox into a clean one" width="760"></a>
</p>
<p align="center">
  <a href="#install"><img src="assets/btn-install.svg" alt="Install via marketplace" height="44"></a>
  &nbsp;
  <a href="https://github.com/TomerChermesh/claude-skills/releases/latest/download/mail-polish.zip"><img src="assets/btn-download.svg" alt="Download ZIP" height="44"></a>
</p>

<p align="center">
  <a href="plugins/crawl-me-maybe"><img src="assets/crawl-me-maybe-card.svg" alt="Crawl Me Maybe: gets your site found and makes its links look great when shared" width="760"></a>
</p>
<p align="center">
  <a href="#install"><img src="assets/btn-install.svg" alt="Install via marketplace" height="44"></a>
  &nbsp;
  <a href="https://github.com/TomerChermesh/claude-skills/releases/latest/download/crawl-me-maybe.zip"><img src="assets/btn-download.svg" alt="Download ZIP" height="44"></a>
</p>

<p align="center">
  <a href="plugins/appsolutely"><img src="assets/appsolutely-card.svg" alt="Appsolutely: makes a web app feel like a native mobile app" width="760"></a>
</p>
<p align="center">
  <a href="#install"><img src="assets/btn-install.svg" alt="Install via marketplace" height="44"></a>
  &nbsp;
  <a href="https://github.com/TomerChermesh/claude-skills/releases/latest/download/appsolutely.zip"><img src="assets/btn-download.svg" alt="Download ZIP" height="44"></a>
</p>

<p align="center">
  <a href="plugins/ship-happens"><img src="assets/ship-happens-card.svg" alt="Ship Happens: the pre-launch checklist for web apps" width="760"></a>
</p>
<p align="center">
  <a href="#install"><img src="assets/btn-install.svg" alt="Install via marketplace" height="44"></a>
  &nbsp;
  <a href="https://github.com/TomerChermesh/claude-skills/releases/latest/download/ship-happens.zip"><img src="assets/btn-download.svg" alt="Download ZIP" height="44"></a>
</p>

<p align="center">
  <a href="plugins/mirror-mirror"><img src="assets/mirror-mirror-card.svg" alt="Mirror Mirror: makes an app native in Hebrew and English" width="760"></a>
</p>
<p align="center">
  <a href="#install"><img src="assets/btn-install.svg" alt="Install via marketplace" height="44"></a>
  &nbsp;
  <a href="https://github.com/TomerChermesh/claude-skills/releases/latest/download/mirror-mirror.zip"><img src="assets/btn-download.svg" alt="Download ZIP" height="44"></a>
</p>

<p align="center">
  <a href="plugins/lockdown"><img src="assets/lockdown-card.svg" alt="Lockdown: finds and fixes security holes and license traps" width="760"></a>
</p>
<p align="center">
  <a href="#install"><img src="assets/btn-install.svg" alt="Install via marketplace" height="44"></a>
  &nbsp;
  <a href="https://github.com/TomerChermesh/claude-skills/releases/latest/download/lockdown.zip"><img src="assets/btn-download.svg" alt="Download ZIP" height="44"></a>
</p>

| Skill | What it does | Version |
| :- | :- | :-: |
| [**mail-polish**](plugins/mail-polish) | Rescues real mail from spam, files the inbox into a tidy folder tree, offers unsubscribes from marketing, audits folders and the archive, and writes importable filters. Never deletes or unsubscribes without asking. | `1.1.0` |
| [**crawl-me-maybe**](plugins/crawl-me-maybe) | SEO and link previews: titles, descriptions, canonical URLs, Open Graph and X cards with a share image, JSON-LD, robots.txt, sitemaps, per-page tags for single-page apps, and Search Console setup. | `1.0.0` |
| [**appsolutely**](plugins/appsolutely) | Makes a web app feel native on phones: installable on iPhone and Android, a bottom tab bar, less scrolling, touch targets, safe areas, keyboard behavior, light and dark themes. | `1.0.0` |
| [**ship-happens**](plugins/ship-happens) | Pre-launch checklist: privacy policy, account deletion, terms, security headers, 404 and error pages, feedback, sign-in verification, monitoring, backups and CI. Gives a verdict and fixes what you pick. | `1.0.0` |
| [**mirror-mirror**](plugins/mirror-mirror) | Hebrew and other right-to-left languages next to English: direction, logical CSS, which icons flip, mixed text, Intl formatting, fonts, plurals and gendered wording, a language switcher and SEO per language. | `1.0.1` |
| [**lockdown**](plugins/lockdown) | Security and license scan, including known vulnerabilities in the libraries you already use, sorted into four groups by effort and urgency, then fixes the groups you pick and re-scans in a loop. Never prints secrets in full. | `1.0.1` |

## Install

### Option 1: Add the marketplace (recommended)

You get every skill and its future updates.

**Claude app:** open **Plugins → Add marketplace**, paste the address below, then install the skills you want from the list.

```text
TomerChermesh/claude-skills
```

**Claude Code:**

```text
/plugin marketplace add TomerChermesh/claude-skills
/plugin install mail-polish@tomer-skills
/plugin install crawl-me-maybe@tomer-skills
```

### Option 2: Download a ZIP

Download a skill from the [latest release](https://github.com/TomerChermesh/claude-skills/releases/latest), or use the **Download ZIP** button above, and upload it in Claude where you add skills. Each ZIP holds one folder with the skill's `SKILL.md`.

## How it's built

```text
.claude-plugin/marketplace.json      catalog: one entry per plugin
plugins/<name>/
  .claude-plugin/plugin.json         name, version, description
  skills/<name>/SKILL.md             the skill (+ any files it uses)
  README.md                          what it does, before/after
assets/                              README artwork (scripts/render_assets.py)
scripts/
  check.py                           names, versions and frontmatter agree
  build-zips.sh                      dist/<skill>.zip for every skill
.github/workflows/
  validate.yml                       every PR: claude plugin validate, checks, build
  release.yml                        every push to main: GitHub Release with every ZIP
```

- **Validated on every PR** with `claude plugin validate`, plus consistency checks that the CLI doesn't do.
- **Releases are automatic.** Every push to main publishes a new release (next patch version) with one ZIP per skill; push a `v*` tag to pick the version yourself. The asset names never change, so `releases/latest/download/<skill>.zip` links always point to the newest version.
- **Safe by design.** Every skill here asks before doing anything destructive or irreversible.

<details>
<summary><b>Adding a new skill</b></summary>

1. Create `plugins/<name>/skills/<name>/SKILL.md`. The `name` in its frontmatter must match the folder name.
2. Add `plugins/<name>/.claude-plugin/plugin.json`. Copy it from another plugin and change `name`, `version` and `description`.
3. Add `plugins/<name>/README.md`, plus a card in `scripts/render_assets.py` if you want one.
4. Add an entry to `.claude-plugin/marketplace.json` and a row to the table above.
5. Run `python3 scripts/check.py && claude plugin validate .` and open a PR.
6. Merge to main: a release is published automatically.

When you change an existing skill, bump its `version` in `plugin.json` so marketplace users get the update.

</details>

## License

© 2026 Tomer Chermesh. All rights reserved. You're welcome to install and use these skills for free, for yourself or inside your own company. Copying, republishing, reselling or listing them on any other marketplace is not allowed without written permission. See [LICENSE](LICENSE).

<p align="center"><sub>Made by <a href="https://tomerchermesh.com">Tomer Chermesh</a> · <a href="https://github.com/TomerChermesh">GitHub</a> · <a href="https://www.linkedin.com/in/tomerchermesh">LinkedIn</a></sub></p>
