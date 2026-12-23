---
name: mail-polish
description: Clean and organize any user's mailbox: rescue real mail from spam, file the inbox into a tidy folder/label tree, audit existing folders, and generate importable filters.
---

# mail-polish

<!-- © 2026 Tomer Chermesh. All rights reserved. Free to use; no copying, reselling or republishing. See LICENSE. -->

A full mailbox tidy-up that works for anyone, given access to their mailbox (a Gmail / Outlook / other mail connector, or their webmail open in a browser). Reply to the user in their own language throughout.

## Golden rules

1. **Never lose information, but don't hoard junk.** Anything that might matter is kept: receipts, invoices, contracts, tax, medical, government, payslips, tickets, bookings, personal correspondence. Everything that is no longer relevant gets deleted: shipping and "on its way" notices, marketing, newsletters, duplicate notifications, expired codes and password resets, outdated reminders, cancelled-event notices with no money involved. Deleting always means moving to trash (soft-delete, recoverable for about 30 days), never permanent deletion.
2. **The inbox holds only what needs the user.** Leave in the inbox: mail that needs action or a reply, anything from tax/government/social-security bodies that isn't a plain receipt, and anything you could not confidently classify. Everything else gets filed.
3. **Tree rules.**
   - No parent folder holds mail. Mail lives only in leaf folders (folders with no children).
   - No empty leaf folders. Delete a leaf once it is empty (deleting a label never deletes mail).
   - Short, specific names. Never "General", "Other", "Misc stuff", "Various". If you need one of those, you haven't found the real category yet: look closer or ask.
   - Consistent naming: one language per level where possible, same term everywhere (e.g. pick "Payslips" and use it under every job).
4. **Surface every uncertainty.** If you are not sure where something belongs, whether it is still relevant, or whether it needs action, say so explicitly rather than guessing quietly. Say what the item is, what you are unsure about, and your best guess.
   - Ask in batches (AskUserQuestion, up to 4 at a time) rather than interrupting per email.
   - Keep a running "open questions" list and show it again in the final summary.
   - Silent defaults are fine only for obvious, reversible filing.
5. **Warn before trashing, report after.**
   - Before: show the user what you plan to trash, grouped by sender/type with counts and one example subject each, and get a yes.
   - After: tell them exactly what was moved to trash (sender/type, count, date range) and that it can be restored from Trash for about 30 days.
   - Never trash silently.
   - Unsubscribing, sending mail, or changing account settings also needs an explicit yes.
6. **Nothing goes to the archive unlabeled.**
   - Every mail that leaves the inbox lands in a leaf folder or in trash. Never remove `INBOX` without adding a leaf label in the same step.
   - If something truly has to be archived without a folder, also give it the hidden marker label `_mail-polish/archived`, so later runs know it was archived on purpose.
   - The archive (All Mail with no user label, outside the inbox) must end every run clean, except mail that carries that marker.

## Step 0 — Connect and check state

- Find a mail connector (search the connector registry for the user's provider if none is connected and suggest it). If none is possible, fall back to the user's webmail in a browser.
- **Last-run marker.** Look for a hidden label/folder named `_mail-polish/last-full-run-YYYY-MM-DD` (or ask memory, if available).
  - Full run within the last ~30 days → do a **quick run**: steps 1, 2, 2b and 5 only (spam + inbox + unsubscribe offers + filters for any new senders).
  - Older or missing → **full run**: all steps.
  - The user can always ask for a full run explicitly.
- At the end of a full run, replace the marker with today's date (create it hidden from the label list: `labelListVisibility: LABEL_HIDE`, `messageListVisibility: HIDE`). Tell the user it exists and what it's for.
- Snapshot the label list (ids, names, thread counts) to a file in the working directory; refer to labels by id in API calls.
- Make sure the hidden marker label `_mail-polish/archived` exists. Create it hidden, like the last-run marker. It is the skill's own memory of what it archived on purpose.
- Set up a task list so the user can follow along.

## Step 1 — Spam rescue

- List spam (`in:spam`). Flag anything that looks legitimate: known senders, people the user has written to, banks/government/work, real receipts, replies to the user's own threads.
- Show the flagged items to the user and, on their yes, mark them not-spam and file them (inbox if actionable, otherwise its folder). Leave genuine spam alone (the provider purges it).

## Step 2 — Inbox triage

- Pull the whole inbox (read and unread) into a working file: id, message count, date, sender, subject, snippet, current labels. Page through results; save large results to files and process with scripts rather than reading them inline.
- Classify each thread into: **action needed** (stays), **file to folder X**, **junk** (trash candidate), **unknown** (stays).
- Group by sender/domain first: recurring senders map to one folder. 2+ occurrences of a sender/type usually deserve their own leaf; one-offs go to a topical leaf.
- Reuse existing folders before inventing new ones. Propose new folders in a batch, e.g. `Financial/Invoices/Wolt`, `Traveling/Lisbon 2025`.
- To "move", add the target label **and** remove `INBOX` (and remove any parent label the thread wrongly has). Single-message threads can be done in one call (add + remove on the message); multi-message threads need label/unlabel on the thread.
- **Report progress** to the user as you go: after each batch, a one-liner of what moved where. At the end, list what was left in the inbox and why (needs you / couldn't classify).

## Step 2b — Unsubscribe offers (every run, by default)

- Collect every promotional or bulk sender in the mailbox: the Promotions category, newsletters, marketing from shops, apps and services, and anything that has an unsubscribe link or `List-Unsubscribe` header. A full run looks across the whole mailbox; a quick run looks at senders seen since the last run.
- Skip senders the user has already unsubscribed from (look for earlier unsubscribe confirmations) and mail that isn't marketing (receipts, account and security notices, bank and government mail), even when it carries an unsubscribe link.
- Show one list for approval, grouped by sender, with:
  - the number of mails;
  - the date of the latest mail;
  - one example subject.

  Use AskUserQuestion with multiSelect, in batches of 4, or a numbered list the user can answer with "all except 3, 7". Never unsubscribe from anything that was not approved.
- For each approved sender:
  - Unsubscribe through the mailbox's own Unsubscribe button where it exists (Gmail shows one next to the sender), otherwise through the sender's unsubscribe link or `List-Unsubscribe` address.
  - Don't fill in extra forms, give reasons or create accounts. If a page asks for more than a click or a confirmation, stop and tell the user.
  - Offer, in the same approval, to trash that sender's existing mail and to add a filter that skips the inbox for anything that still arrives.
- Never click unsubscribe links in mail that looks like phishing or spam (it confirms the address is live). Report it to the user, or mark it spam with their yes.
- Report back the result for each sender: done, failed or needs the user, plus what was trashed.

## Step 3 — Structure the tree (full run)

- Build a sensible top level from what the mailbox actually contains. A typical shape (adapt, don't impose):
  - `Financial/` (Bank, Cards, Insurance/<company>, Invoices/<vendor or topic>, Taxes, Stocks)
  - `Work/<employer>/` (HR & Contracts, Payslips, …)
  - `Home/` (rent or mortgage, utilities, building fees, furniture)
  - `Medical/` (by type of care or test, not by provider)
  - `Traveling/<destination year>/` — put a trip's flights, hotels, eSIMs, insurance and receipts together
  - `Education/`, `Projects/<name>/`, `Personal/`…
- Fix violations:
  - Mail sitting in a parent → move it into an existing or new child leaf.
  - Empty leaves → delete.
  - Vague names → rename to something specific.
  - Duplicated concepts ("Payrolls" and "Payslips", two Spotify folders) → merge.
- **Renaming a parent does not rename its children** in Gmail. Rename each child to the new path explicitly. You can't rename to a name that already exists: move the mail into the existing label and delete the old one instead.
- Before restructuring a large area, show the proposed tree and get a quick yes.

## Step 4 — Audit existing folders (full run)

**First, the archive check.** Find mail sitting in the archive with no folder. In Gmail, search for `has:nouserlabels -in:inbox -in:sent -in:drafts -in:chats -in:spam -in:trash`, then leave out anything with the `_mail-polish/archived` marker. Treat everything left as a mini-inbox, using the Step 2 rules:

- file it into a leaf folder;
- put it on the trash list (with confirmation);
- if it needs action or can't be classified, move it back to the inbox, and list it for the user with the reason.

Mail with the marker was archived by an earlier run: leave it alone.

For each leaf, skim senders/subjects and look for:

- Items that belong elsewhere (a payslip inside a side-project folder, an Apple receipt in a trip, tax forms in Payslips).
- Items with more than one meaningful label: keep the most specific one.
- Junk that crept in (shipping/"on its way" notices, OTP codes, password-reset mails, newsletters): add it to the trash list for confirmation.
- Trips: date-match loose travel receipts (eSIM, insurance, car hire) to the trip whose dates are closest.

Keep the audit proportional: sample big, clearly homogeneous folders; read carefully in mixed ones.

## Step 5 — Filters

- For every recurring sender you filed, write a filter rule that applies the leaf label and skips the inbox.
- **Never** auto-archive mail that may need action: tax authority, social security, government, bank alerts about problems, anything that asks for a reply. Those filters only add a label (no skip-inbox).
- Gmail: produce an importable `mailFilters.xml`, validate that it parses, and send it to the user. Format:

```xml
<?xml version='1.0' encoding='UTF-8'?>
<feed xmlns='http://www.w3.org/2005/Atom' xmlns:apps='http://schemas.google.com/apps/2006'>
  <title>Mail Filters</title>
  <entry>
    <category term='filter'></category>
    <title>Mail Filter</title>
    <content></content>
    <apps:property name='from' value='receipts@vendor.com OR billing@vendor.com'/>
    <apps:property name='label' value='Financial/Invoices/Vendor'/>
    <apps:property name='shouldArchive' value='true'/>
  </entry>
</feed>
```

  Escape `&` as `&amp;` in values. Label values must match existing leaf names exactly. If you rename a label later, update the file and re-send it.
- **How to import (tell the user):** Gmail → ⚙️ Settings → See all settings → *Filters and Blocked Addresses* → *Import filters* → choose the file → *Open file* → tick the filters (and *Apply new filters to existing email* if wanted) → *Create filters*.
- Outlook / other providers: write the same rules as a clear table (condition → folder) and give step-by-step instructions for *Settings → Mail → Rules*. Create them directly if a connector can.

## Practical pitfalls (Gmail connector)

- **Label search syntax:** use the quoted full name, e.g. `label:"Financial/Invoices/Wolt"`. Names with `&`, parentheses or slashes can make OR-combined queries return nothing; split into smaller queries or use known thread ids.
- **Hidden threads:** connectors may omit some threads (e.g. flagged as suspicious sender or sensitive, such as payslips). Results then report `omittedContent`. Move those in the webmail UI instead: open the label view, select the rows, use *Move to* and type the target label name. Verify that the menu shows the right label before confirming, and reload after creating labels so the menu knows them. Prefer DOM/ref clicks over pixel coordinates; Gmail keyboard shortcuts are live, so never type when no input is focused.
- **Counts lie briefly:** label thread counts can lag; re-list before deleting a label you think is empty.
- A blocked action (e.g. a permission classifier refusing a delete) must not be worked around. Do the rest, then ask the user.

## Finish

One short summary in the user's language, with:

- what was filed (counts by destination);
- new, renamed and deleted folders;
- what the archive check found and where it went (the archive should now be empty apart from marked mail);
- exactly what was moved to trash, grouped by sender/type with counts (recoverable for about 30 days);
- the senders you unsubscribed from, and any that failed or need the user;
- what's left in the inbox and why;
- the filters file plus import steps;
- the full open-questions list: everything you were unsure about, each with your best guess.

Then update the last-run marker.
