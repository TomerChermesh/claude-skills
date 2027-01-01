<p align="center">
  <img src="../../assets/mirror-mirror-card.svg" alt="Mirror Mirror: Makes your app feel native in a right-to-left language and in English, with one codebase." width="760">
</p>

<p align="center">
  <a href="../../README.md#install"><img src="../../assets/btn-install.svg" alt="Install via marketplace" height="44"></a>
  &nbsp;
  <a href="https://github.com/TomerChermesh/claude-skills/releases/latest/download/mirror-mirror.zip"><img src="../../assets/btn-download.svg" alt="Download ZIP" height="44"></a>
</p>

Makes your app feel native in a right-to-left language and in English, with one codebase.

Install ID: `mirror-mirror@tomer-skills`

In Claude Code:

```text
/plugin install mirror-mirror --marketplace TomerChermesh/claude-skills
```

## What it does

| Step | What happens |
| :- | :- |
| **1. Audit** | Checks direction setup, physical vs logical CSS, which icons flip, numbers, emails and URLs inside RTL text, Intl formatting, fonts, strings and plurals, the language switcher, SEO per language, and emails or exports. |
| **2. Report** | Groups findings into broken in RTL, not native yet, and polish, with screenshots in both directions when it can. |
| **3. You pick** | Asks which groups to fix, and whether to translate missing strings or leave placeholders. |
| **4. Fix** | Fixes the cause everywhere: logical properties across the codebase, one icon-flip rule, one formatting helper, one direction setup. |
| **5. Verify** | Checks every changed screen in both languages, and searches the code for leftover left/right and concatenated strings. |

## Safety

- **Your voice stays yours.** Rewording for gender or tone is proposed, not applied silently.
- **Fits your stack.** Keeps your existing i18n approach instead of swapping libraries.
- **Both languages are checked,** not only the one that was broken.

## Requirements

A web app in any stack, in any RTL language (Hebrew, Arabic, Persian, Urdu) plus a left-to-right one.

## Usage

Ask Claude something like *"add Hebrew to my app"*, *"fix the RTL layout"* or *"make my site bilingual"*.
