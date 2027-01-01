<p align="center">
  <img src="../../assets/lockdown-card.svg" alt="Lockdown: Finds security holes and license traps, sorts them by effort and urgency, and fixes them in a loop." width="760">
</p>

<p align="center">
  <a href="../../README.md#install"><img src="../../assets/btn-install.svg" alt="Install via marketplace" height="44"></a>
  &nbsp;
  <a href="https://github.com/TomerChermesh/claude-skills/releases/latest/download/lockdown.zip"><img src="../../assets/btn-download.svg" alt="Download ZIP" height="44"></a>
</p>

Finds security holes and license traps, sorts them by effort and urgency, and fixes them in a loop.

Install ID: `lockdown@tomer-skills`

In Claude Code:

```text
/plugin install lockdown --marketplace TomerChermesh/claude-skills
```

## What it does

| Step | What happens |
| :- | :- |
| **1. Scan** | Known vulnerabilities in the libraries you already use (including indirect, copied-in and CDN-loaded ones, and versions past end of life), secrets, injection and XSS, auth and database rules, web config and headers, infrastructure, and licenses of dependencies, icons, fonts and images. |
| **2. Classify** | Every finding gets urgent or not and easy or hard. |
| **3. Report** | Four groups: easy + urgent, easy + not urgent, hard + urgent, hard + not urgent, each finding with a location, the risk and the fix. |
| **4. You pick** | Asks which groups to fix, easy + urgent first. |
| **5. Fix & loop** | Fixes, verifies with audits, build and tests, lists the steps only you can do (like rotating a key), re-scans, and repeats until you stop or nothing is left. |

## Safety

- **Real findings only,** each with a location. No generic advice.
- **Secrets stay secret.** It shows only their first characters and reminds you to rotate leaked keys.
- **Breaking upgrades and behavior changes wait for your yes.**

## Requirements

A code project in any language. Audit tools (npm audit, pip-audit…) are used when installed.

## Usage

Ask Claude something like *"check my project for vulnerabilities"*, *"security audit"* or *"is this repo safe?"*.
