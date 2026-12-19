<p align="center">
  <img src="assets/banner.svg" alt="Claude Skills: a plugin marketplace by Tomer Chermesh" width="100%">
</p>

<p align="center">
  <a href="https://github.com/TomerChermesh/claude-skills/releases/latest"><img src="https://img.shields.io/github/v/release/TomerChermesh/claude-skills?style=flat-square&color=2563eb&labelColor=020617&label=release" alt="Latest release"></a>
  <a href="https://github.com/TomerChermesh/claude-skills/actions/workflows/validate.yml"><img src="https://img.shields.io/github/actions/workflow/status/TomerChermesh/claude-skills/validate.yml?branch=main&style=flat-square&labelColor=020617&label=validate" alt="Validate"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2563eb?style=flat-square&labelColor=020617" alt="MIT license"></a>
  <a href="https://tomerchermesh.com/#claude-skills"><img src="https://img.shields.io/badge/site-tomerchermesh.com-2563eb?style=flat-square&labelColor=020617" alt="tomerchermesh.com"></a>
</p>

<p align="center">
  <b>English</b> · <a href="#עברית">עברית</a>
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

| Skill | What it does | Version |
| :- | :- | :-: |
| [**mail-polish**](plugins/mail-polish) | Rescues real mail from spam, files the inbox into a tidy folder tree, audits existing folders and writes importable filters. Never deletes anything without asking. | `1.0.0` |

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
```

### Option 2: Download a ZIP

Download a skill from the [latest release](https://github.com/TomerChermesh/claude-skills/releases/latest), or use the **Download ZIP** button above, and upload it in Claude where you add skills. Each ZIP holds one folder with the skill's `SKILL.md`.

## How it's built

```text
.claude-plugin/marketplace.json      catalog: one entry per plugin
plugins/<name>/
  .claude-plugin/plugin.json         name, version, description
  skills/<name>/SKILL.md             the skill (+ any files it uses)
  README.md                          what it does, before/after, EN + HE
assets/                              README artwork (scripts/render_assets.py)
scripts/
  check.py                           names, versions and frontmatter agree
  build-zips.sh                      dist/<skill>.zip for every skill
.github/workflows/
  validate.yml                       every PR: claude plugin validate, checks, build
  release.yml                        every v* tag: GitHub Release with every ZIP
```

- **Validated on every PR** with `claude plugin validate`, plus consistency checks that the CLI doesn't do.
- **Releases are automatic.** Pushing a `v*` tag publishes one ZIP per skill. The asset names never change, so `releases/latest/download/<skill>.zip` links always point to the newest version.
- **Safe by design.** Every skill here asks before doing anything destructive or irreversible.

<details>
<summary><b>Adding a new skill</b></summary>

1. Create `plugins/<name>/skills/<name>/SKILL.md`. The `name` in its frontmatter must match the folder name.
2. Add `plugins/<name>/.claude-plugin/plugin.json`. Copy it from another plugin and change `name`, `version` and `description`.
3. Add `plugins/<name>/README.md`, plus a card in `scripts/render_assets.py` if you want one.
4. Add an entry to `.claude-plugin/marketplace.json` and a row to the table above.
5. Run `python3 scripts/check.py && claude plugin validate .` and open a PR.
6. After merging, tag a release: `git tag v1.1.0 && git push origin v1.1.0`.

When you change an existing skill, bump its `version` in `plugin.json` so marketplace users get the update.

</details>

---

<div dir="rtl">

## עברית

סקילים שאני בונה ומשתמש בהם עם Claude, ארוזים כ-**plugin marketplace**. מוסיפים את המרקטפלייס פעם אחת ומקבלים את כל הסקילים שכאן, וגם כל עדכון שאני מוציא. אפשר גם להוריד כל סקיל בנפרד כקובץ ZIP.

### סקילים

| סקיל | מה הוא עושה |
| :- | :- |
| [**mail-polish**](plugins/mail-polish) | מציל מיילים אמיתיים מהספאם, מתייק את האינבוקס לעץ תיקיות מסודר, עובר על התיקיות הקיימות וכותב פילטרים שאפשר לייבא. לא מוחק כלום בלי לשאול. |

### התקנה

**אפשרות 1: הוספת המרקטפלייס (מומלץ).** מקבלים את כל הסקילים ואת כל העדכונים העתידיים.

**באפליקציית Claude:** פותחים **Plugins ← Add marketplace**, מדביקים את הכתובת שלמטה ומתקינים מהרשימה את הסקילים שרוצים.

</div>

```text
TomerChermesh/claude-skills
```

<div dir="rtl">

**ב-Claude Code:**

</div>

```text
/plugin marketplace add TomerChermesh/claude-skills
/plugin install mail-polish@tomer-skills
```

<div dir="rtl">

**אפשרות 2: הורדת ZIP.** מורידים סקיל מה-[Release האחרון](https://github.com/TomerChermesh/claude-skills/releases/latest) (או בכפתור **Download ZIP** למעלה) ומעלים אותו ב-Claude במקום שבו מוסיפים סקילים. בכל ZIP יש תיקייה אחת עם קובץ ה-`SKILL.md` של הסקיל.

### איך זה בנוי

- **כל PR עובר בדיקה** עם `claude plugin validate`, וגם בדיקות התאמה שה-CLI לא עושה.
- **ה-Releases יוצאים אוטומטית.** כל תגית `v*` מפרסמת ZIP לכל סקיל. שמות הקבצים קבועים, כך שקישורי `releases/latest/download/<skill>.zip` מפנים תמיד לגרסה האחרונה.
- **בטיחות מובנית.** כל סקיל כאן שואל לפני כל פעולה הרסנית או בלתי הפיכה.

</div>

<p align="center"><sub>Made by <a href="https://tomerchermesh.com">Tomer Chermesh</a> · <a href="https://github.com/TomerChermesh">GitHub</a> · <a href="https://www.linkedin.com/in/tomerchermesh">LinkedIn</a></sub></p>
