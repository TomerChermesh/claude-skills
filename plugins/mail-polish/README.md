<p align="center">
  <img src="../../assets/mail-polish-card.svg" alt="Mail Polish: turns a messy mailbox into a clean one" width="760">
</p>

<p align="center">
  <a href="../../README.md#install"><img src="../../assets/btn-install.svg" alt="Install via marketplace" height="44"></a>
  &nbsp;
  <a href="https://github.com/TomerChermesh/claude-skills/releases/latest/download/mail-polish.zip"><img src="../../assets/btn-download.svg" alt="Download ZIP" height="44"></a>
</p>

Turn a messy mailbox into a clean one: real mail rescued from spam, an inbox that holds only what needs you, fewer marketing emails, a tidy folder tree, and filters that keep it that way.

Install ID: `mail-polish@tomer-skills`

## Before / after

<p align="center">
  <img src="../../assets/mail-polish-before-after.svg" alt="Before: 2,417 inbox messages, real mail in spam, vague folders. After: 6 inbox messages, a clean folder tree, junk in trash, filters ready." width="100%">
</p>

## What it does

| Step | What happens |
| :- | :- |
| **1. Spam rescue** | Finds legitimate mail in spam (banks, government, people you write to, real receipts) and moves it back after you confirm. |
| **2. Inbox triage** | Classifies every thread: needs action (stays), file to a folder, junk, or unsure (stays). |
| **2b. Unsubscribe offers** | Lists every marketing sender with counts and the latest date, and unsubscribes only from the ones you approve. Can also trash their old mail and filter anything that still arrives. |
| **3. Folder tree** | Builds a clean tree from what your mailbox actually contains. Mail lives only in leaf folders, no empty folders, no "Misc" or "Other". |
| **4. Folder audit** | Checks the archive for mail with no folder and files it, then finds misfiled mail, duplicate folders ("Payrolls" vs "Payslips") and junk that crept in. |
| **5. Filters** | Writes a filter for every recurring sender. For Gmail you get an importable `mailFilters.xml`; for Outlook, a rules table with steps. |

A full run does every step. If a full run happened in the last ~30 days, it does a quick run: spam, inbox, unsubscribe offers and filters.

## Safety

- **Nothing is deleted without your yes.** You see what will be trashed, grouped by sender with counts, before anything moves.
- **Trash only, never permanent delete.** Everything is recoverable for about 30 days.
- **Important mail is kept:** receipts, invoices, contracts, tax, medical, government, payslips, tickets and personal mail.
- **Uncertain items stay in the inbox** and are listed as open questions instead of being guessed.
- **No unsubscribe without your yes.** It never clicks unsubscribe links in mail that looks like phishing.
- **Nothing disappears into the archive.** Every mail that leaves the inbox goes to a folder or to trash. Anything archived on purpose gets a hidden `_mail-polish/archived` label, so later runs know to leave it alone.
- Filters never auto-archive mail that may need action (tax authority, government, bank alerts).

## Requirements

Access to your mailbox: a Gmail or Outlook connector in Claude, or your webmail open in a browser Claude can use.

## Usage

Ask Claude something like *"clean up my inbox"* or *"organize my Gmail"*.
