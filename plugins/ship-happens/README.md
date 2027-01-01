<p align="center">
  <img src="../../assets/ship-happens-card.svg" alt="Ship Happens: Everything besides the features that a real launch needs, checked against what your app actually does." width="760">
</p>

<p align="center">
  <a href="../../README.md#install"><img src="../../assets/btn-install.svg" alt="Install via marketplace" height="44"></a>
  &nbsp;
  <a href="https://github.com/TomerChermesh/claude-skills/releases/latest/download/ship-happens.zip"><img src="../../assets/btn-download.svg" alt="Download ZIP" height="44"></a>
</p>

Everything besides the features that a real launch needs, checked against what your app actually does.

Install ID: `ship-happens@tomer-skills`

In Claude Code:

```text
/plugin install ship-happens --marketplace TomerChermesh/claude-skills
```

## What it does

| Step | What happens |
| :- | :- |
| **1. Understand** | Finds what data the app collects, which services it calls, whether it has accounts and who it's for, so only relevant items are checked. |
| **2. Check** | Trust and legal, sign-in providers, security basics, error handling, monitoring and backups, contact and feedback, first impression, CI and domain setup. |
| **3. Verdict** | Ready, ready after N fixes, or not ready, with fix before launch, fix soon after, nice to have, and settings only you can see. |
| **4. Fix** | Builds the missing pages in your app's design, drafts the privacy policy from real data flows, adds headers, 404, feedback and account deletion. |
| **5. Verify** | Re-checks the live or preview URL and updates the verdict, plus a short list of steps only you can do. |

## Safety

- **Based on your code.** Items that don't apply are skipped, with the reason.
- **Drafts, not legal advice.** Privacy policy and terms are written from real data flows, with placeholders for anything it couldn't confirm.
- **Nothing outside the repo without your yes.** Dashboard settings, verification requests and DNS are listed as steps for you.

## Requirements

A web app in any stack, ideally with a preview or production URL.

## Usage

Ask Claude something like *"is my app ready to launch?"*, *"pre-launch checklist"* or *"what am I missing before going live?"*.
