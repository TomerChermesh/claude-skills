---
name: lockdown
description: Scan a project for security vulnerabilities and risky licenses, sort every finding into four groups by effort and urgency (easy and urgent, easy and not urgent, hard and urgent, hard and not urgent), ask which groups to fix, then fix and re-scan in a loop until nothing is left or the user stops. Covers known vulnerabilities in the libraries the project already uses (including transitive, vendored and CDN-loaded ones, and versions past end of life), leaked secrets, injection and XSS, auth and access control, security headers and web config, infrastructure config, and licenses of dependencies, icon sets, fonts and images. Use when the user asks for a security check, a vulnerability scan, an audit, or whether their project is safe.
---

# lockdown

<!-- © 2026 Tomer Chermesh. All rights reserved. Free to use; no copying, reselling or republishing. See LICENSE. -->

Finds security problems and license traps in a codebase, sorts them so the user knows what to do first, and fixes them in a loop. Works on any stack. Reply to the user in their own language throughout, including the group names.

## Golden rules

1. **Real findings only.** Every finding has a concrete location and a reason it's a problem here. No generic advice, no "consider using HTTPS" without evidence.
2. **Scan everything, not just the last change.** The whole project, including config, CI, infrastructure files and the client bundle.
3. **Fix safely.** Each fix is verified with the relevant audit plus the project's build, typecheck and tests. Breaking upgrades, data migrations and anything that changes behavior for users need the user's yes first.
4. **Some fixes only the user can do.** Rotating a leaked key, changing a dashboard setting, or approving a product trade-off goes on a list of manual steps. Don't guess or pretend it's done.
5. **Never make things worse while looking.** Don't print secrets you find in full (show the first few characters), don't send them anywhere, and don't run exploits against live systems.

## Step 1 - Scan

Read the code yourself and run every tool that applies. If a tool is missing, note it and continue.

**Known vulnerabilities in the libraries you already use**
- Run the audit for every lockfile present: `npm audit --json`, `pnpm audit`, `yarn npm audit`, `pip-audit`, `cargo audit`, `govulncheck`, `bundle audit`, `composer audit`. This covers transitive dependencies too, not only the ones listed in the manifest.
- In a monorepo, audit every package folder, including backend, frontend, workers and scripts.
- If no audit tool is available, look up each installed version (from the lockfile, not the manifest's version range) in the OSV database (osv.dev) or the GitHub Advisory Database.
- Libraries outside the package manager: files copied into the repo (`vendor/`, `public/js/`, `static/`, minified `jquery-*.min.js` and similar) and `<script>` tags loading a pinned version from a CDN. Read the version from the file header or URL and check it the same way. CDN scripts without an `integrity` attribute are a finding too.
- Versions past end of life: a framework, runtime or database version that no longer gets security fixes (for example an old Node.js, Python, React Native, Django or PostgreSQL line), even with no open advisory today.
- Abandoned packages: no release in years, archived repository, or a deprecation notice in the registry, when they handle input, auth, crypto or parsing.
- For every vulnerable library, check whether the vulnerable function is actually reached from production code, and whether a fixed version exists (and if it's a breaking upgrade).
- No lockfile, or packages pulled from git URLs or unknown registries.

**Secrets**
- API keys, tokens, private keys and passwords in code, config, CI files, notebooks and git history (recent commits at least).
- `.env` files committed or missing from `.gitignore`.
- Secrets exposed to the browser through public env prefixes (`VITE_*`, `NEXT_PUBLIC_*`, `REACT_APP_*`, `PUBLIC_*`) or hard-coded in client code.

**Code**
- Injection: SQL and NoSQL built from strings, shell commands with user input, path traversal in file access.
- XSS: `dangerouslySetInnerHTML`, `innerHTML`, `v-html`, unescaped templates, user data written into HTML `<head>` or attributes.
- `eval`, `new Function`, unsafe deserialization, SSRF (server fetching user-given URLs), open redirects.
- Webhooks accepted without verifying their signature.

**Auth and access**
- Missing authorization checks on server routes, objects fetched by ID without checking the owner (IDOR).
- Database rules: Supabase or Postgres row-level security off or too broad, Firebase rules open, service-role keys used in the client.
- Weak session or JWT handling (no expiry, no signature check, tokens in `localStorage` where cookies would be safer).
- No rate limiting on sign-in, password reset, forms, and endpoints that cost money (AI, email, SMS).

**Web config**
- CORS allowing any origin with credentials.
- Missing security headers: `Content-Security-Policy`, `Strict-Transport-Security`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`, `frame-ancestors`.
- Cookies without `Secure`, `HttpOnly` and `SameSite`.
- `target="_blank"` links without `rel="noopener"`, iframes without `sandbox`, mixed content.
- Source maps, debug routes or admin panels exposed in production.

**Infrastructure**
- Containers running as root, CI tokens with more permissions than needed, third-party GitHub Actions not pinned.
- Public storage buckets, default credentials, open database ports.

**Licenses**
- Dependencies in production code under copyleft licenses (GPL, AGPL, LGPL in some setups) when the project is closed source or a hosted service. Use a license checker (`npx license-checker --production --summary`, `pip-licenses`) where available.
- Icon sets, fonts, images and illustrations whose license demands attribution or share-alike that the project doesn't give, or forbids the use it's put to. For react-icons and common icon and font libraries, use [references/asset-licenses.md](references/asset-licenses.md); don't trust a package's own summary alone.

## Step 2 - Classify

For each finding decide:

- **Urgent:** exploitable now with real impact. Leaked live secrets, auth bypass, injection or XSS reachable from user input, critical or high CVEs in code that runs in production, a license the project is breaking in production. Otherwise **not urgent**: hardening, defense in depth, low or moderate CVEs, development-only dependencies.
- **Easy:** small, local, low-risk. A few lines, a config flag, a non-breaking dependency bump, swapping an icon for an equivalent from an allowed set. **Hard:** touches many files, needs a breaking upgrade, an architecture change, a data migration, rotating secrets outside the repo, or a product decision.

## Step 3 - Report

Use this structure, omitting empty groups:

```markdown
## lockdown report - <N> findings

### Easy + urgent (<count>)
1. **<short title>** - `path/to/file.ts:42`
   Risk: <one sentence on what an attacker can do, or what the license requires>
   Fix: <one sentence>

### Easy + not urgent (<count>)
...

### Hard + urgent (<count>)
...

### Hard + not urgent (<count>)
...

Checked: <one line listing what was scanned and which tools ran or were missing>
```

If there are no findings, say so, list what was checked, and stop.

## Step 4 - Ask which groups to fix

Use AskUserQuestion (multi-select). One option per non-empty group, with its count in the label (for example "Easy + urgent (3)"), plus "Stop here". Put easy + urgent first and mark it recommended.

If the user picks "Stop here", summarize what was fixed and what remains, then stop.

## Step 5 - Fix

For each finding in the chosen groups:

1. Apply the fix, matching the surrounding code style.
2. Verify: re-run the relevant audit or check, plus the project's build, typecheck and tests if they exist.
3. If it needs something only the user can do, add it to the manual steps with exact instructions (where to click, what to rotate, what to paste where).

For a leaked secret, removing it from the code isn't enough: the key must be rotated, because it stays in git history. Say so every time.

Report briefly: what was fixed, how it was verified, and the manual steps.

## Step 6 - Loop

Re-scan the areas you touched and update the list, because fixes can resolve or reveal other findings. If anything remains, show the updated report and go back to Step 4. If nothing remains, say so and stop.

At the end, offer once to add a short rule to the project's agent instructions (`CLAUDE.md`, `AGENTS.md` or the editor's rules folder) so new code keeps to the license and security choices made here. Add it only if the user says yes.
