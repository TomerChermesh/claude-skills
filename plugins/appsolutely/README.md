<p align="center">
  <img src="../../assets/appsolutely-card.svg" alt="Appsolutely: Turns a website that fits a phone into one that feels like an app on it." width="760">
</p>

<p align="center">
  <a href="../../README.md#install"><img src="../../assets/btn-install.svg" alt="Install via marketplace" height="44"></a>
  &nbsp;
  <a href="https://github.com/TomerChermesh/claude-skills/releases/latest/download/appsolutely.zip"><img src="../../assets/btn-download.svg" alt="Download ZIP" height="44"></a>
</p>

Turns a website that fits a phone into one that feels like an app on it.

Install ID: `appsolutely@tomer-skills`

In Claude Code:

```text
/plugin install appsolutely --marketplace TomerChermesh/claude-skills
```

## What it does

| Step | What happens |
| :- | :- |
| **1. Audit** | Checks the manifest and icons, the install flow on iPhone and Android, navigation, scrolling, touch targets, safe areas, inputs and the keyboard, themes, and Safari vs Chrome differences, with screenshots at phone width when it can. |
| **2. Report** | Groups findings into feels broken on a phone, not app-like yet, and polish. |
| **3. You pick** | Asks which groups to fix; for navigation or screen redesigns it shows options first. |
| **4. Fix** | Applies each fix everywhere the same pattern appears, using your existing design tokens and components. |
| **5. Verify** | Checks every changed screen at phone and desktop width, in light and dark, and lists what to try on a real device. |

## Safety

- **Big changes wait for you.** Navigation and redesigns are proposed with options, never applied silently.
- **Same design everywhere.** Phone and desktop keep one design language, each with its own layout.
- **No zoom blocking.** It never disables pinch-zoom to make a page feel like an app.

## Requirements

A web app in any stack. Optional: a browser tool, so it can take screenshots at phone width.

## Usage

Ask Claude something like *"make my site feel like an app on phones"*, *"add an install button"* or *"there's too much scrolling on mobile"*.
