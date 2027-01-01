---
name: ship-happens
description: Pre-launch checklist for a web app. Checks everything besides the features that a real launch needs - privacy policy, account deletion, terms, cookie consent, security headers, real 404 and error pages, a feedback channel, footer and contact, Google sign-in verification, monitoring, backups, CI, accessibility and performance basics - then reports what's ready, what must be fixed first and what can wait, and fixes what the user picks. Use when the user is about to launch, go live, publish or share an app, or asks if it's ready for production.
---

# ship-happens

<!-- © 2026 Tomer Chermesh. All rights reserved. Free to use; no copying, reselling or republishing. See LICENSE. -->

The checklist to run before strangers use an app: the things nobody asks for until they're missing. Works on any web stack. Reply to the user in their own language throughout.

## Golden rules

1. **Check what the app really does.** Base every item on the code: which data it collects, which services it calls, whether it has accounts. A static site with no data needs far less than an app with sign-in and payments. Skip what doesn't apply and say why.
2. **Legal text is a draft, not advice.** Write privacy policies and terms from the app's real data flows, in plain language, and tell the user to review them. Say clearly that this isn't legal advice, and point out where a lawyer matters (payments, health data, children, regulated industries).
3. **Evidence, not vibes.** Every finding points to a file, a URL or a setting. If something can only be checked in a dashboard the code can't see, list it as a question for the user, not as a failure.
4. **Ask before anything that reaches users or outside services.** Changing a dashboard setting, sending a verification request, or publishing a policy needs a yes.

## Step 0 - Understand the app

From the code, find out and note:
- Stack, host, domain, and how it deploys.
- Whether it has accounts and how people sign in (email, Google, Apple…).
- What personal data it stores or sends: email, name, location, files, payments, analytics, anything read from connected accounts (Gmail, Calendar…).
- Third-party services it uses (database, auth, AI APIs, maps, analytics, email sending, payments).
- Who it's for and where: if it's open to the EU or UK, or to children, the rules are stricter.

## Step 1 - Check

**Trust and legal**
- Privacy policy page, linked from the footer and from any sign-in screen. It names what's collected, why, which third parties receive it, how long it's kept, how to get it deleted, and a contact.
- Terms of use when there are accounts, user content or payments.
- Account deletion inside the app, not by email, when there are accounts. It really deletes or anonymizes the user's data, including in third-party services. Google and Apple require it for sign-in verification and app stores.
- Cookie consent only if the app sets non-essential cookies or trackers (analytics, ads) for EU or UK visitors. Prefer privacy-friendly analytics that need no banner.

**Sign-in providers**
- Google OAuth: consent screen published, not "testing" (testing limits users and expires tokens), app name and logo, home page, privacy and terms URLs on the verified domain, authorized domains, and only the scopes the app uses. Sensitive or restricted scopes (Gmail, Drive, Calendar) need Google's verification, which takes time: flag this early.
- Redirect URLs cover only the production and preview domains you use.

**Security basics** (deeper checks belong to the `lockdown` skill)
- HTTPS everywhere, with HSTS.
- Security headers: `Content-Security-Policy` (at least `frame-ancestors`), `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy`.
- No secrets in the client bundle or the repo, and no source maps or debug routes exposed in production.
- Rate limits on sign-in, forms and any endpoint that costs money (AI calls, email, SMS).

**When things go wrong**
- Unknown URLs show a real 404 page with a 404 status and a way back.
- An error boundary or error page instead of a blank screen, and friendly messages when the network fails.
- Error reporting or at least logs you can read (Sentry, the host's logs, a Worker's observability).
- Uptime monitoring on the main URL and the API.
- Database backups turned on and a restore tried once.

**People can reach you**
- A feedback channel inside the app (a short form that reaches you, or a mail link).
- A footer with the owner or company, contact, and links to privacy and terms.
- A support or contact address that works.

**First impression**
- Favicon, page title, link preview and sitemap (the `crawl-me-maybe` skill covers these).
- Works well on phones (the `appsolutely` skill covers this).
- Accessibility basics: text contrast, labels on inputs and icon buttons, `alt` on images, everything reachable by keyboard, visible focus.
- Performance: a Lighthouse run on mobile, heavy images compressed, fonts self-hosted or preloaded.
- Empty states that tell new users what to do first, not a blank screen.

**Engineering safety nets**
- CI runs on every pull request: install, typecheck or lint, tests, build.
- Preview deployments for pull requests, so changes are seen before production.
- Production environment variables set on the host and documented (a `.env.example` without values).
- The domain: `www` and bare domain redirect to one, DNS records correct, and SPF, DKIM and DMARC set if the app sends email.

## Step 2 - Report

```markdown
## ship-happens - <app>

**Verdict:** <Ready to launch | Ready after N fixes | Not ready>

### Fix before launch (<count>)
1. **<title>** - `path/to/file` or URL or setting
   Why: <one sentence on what happens if it ships like this>
   Fix: <one sentence>

### Fix soon after (<count>)
...

### Nice to have (<count>)
...

### Needs your check (<count>)
<settings only visible in a dashboard, as questions>

### Doesn't apply
<items skipped and why, one line>
```

"Fix before launch" is only for things that break the law, leak data, lock users out, or make the app look broken to a first visitor.

## Step 3 - Ask what to fix

Use AskUserQuestion (multi-select) with one option per non-empty group plus "Stop here". Put "Fix before launch" first and mark it recommended.

## Step 4 - Fix

- Match the project's code style, components and design. New pages (privacy, terms, 404, feedback) look like the rest of the app, in its language, in light and dark if it has both.
- Draft the privacy policy from the data flows found in Step 0. Mark anything you couldn't confirm from the code with a visible placeholder for the user to fill, and never invent facts about the owner.
- Account deletion: confirm with the user before deleting, delete in every store the app writes to, sign the user out, and test it with a throwaway account.
- Things only the user can do (dashboard settings, verification requests, DNS) become a short numbered list of steps with links.

## Step 5 - Verify

- Build and run the checks the project has.
- Fetch the production or preview URL to confirm headers, the 404 status, and that the new pages load.
- Re-run the checklist on what changed and update the verdict.

Finish with the updated verdict, what was fixed, and the user's remaining steps.
