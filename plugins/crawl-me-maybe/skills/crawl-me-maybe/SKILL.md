---
name: crawl-me-maybe
description: Make a website easy to find and good-looking when shared. Audits and fixes SEO and link previews - titles, descriptions, canonical URLs, Open Graph and X cards with a share image, JSON-LD structured data, robots.txt, sitemaps, per-page tags for single-page apps, and Search Console setup. Use when the user asks about SEO, Google ranking or indexing, sitemaps, or why their link looks bad on WhatsApp, LinkedIn, Slack, X or iMessage.
---

# crawl-me-maybe

<!-- © 2026 Tomer Chermesh. All rights reserved. Free to use; no copying, reselling or republishing. See LICENSE. -->

Makes a site findable by search engines and good-looking when its links are shared. Works on any web stack. Reply to the user in their own language throughout.

## Golden rules

1. **Bots don't run your JavaScript.** Link-preview bots (WhatsApp, Facebook, LinkedIn, Slack, iMessage, X) never run JS, and search engines do it late and not always. Every tag that matters must be in the HTML the server sends for that URL. In a single-page app, tags set by React Helmet or `document.title` alone are not enough for previews.
2. **Absolute URLs everywhere.** `og:image`, `og:url`, canonical, sitemap entries: always `https://…`, never relative paths.
3. **Tell the truth.** Titles and descriptions describe what the page really is, in the page's own language. No keyword stuffing, no promises the product doesn't keep.
4. **Private stays private.** Signed-in areas, admin pages, account pages, previews and staging get `noindex` and stay out of the sitemap. Never expose them to get a better score.
5. **Ask before anything visible.** Changing a title, a description or the share image changes how the product presents itself. Propose the text and the image, show them, and wait for a yes.

## Step 0 - Understand the site

- Find the stack and how HTML reaches the browser: static SPA (Vite, CRA), SSR/SSG framework (Next, Nuxt, Astro, SvelteKit, Remix), or a server that renders templates. Note the host (Cloudflare, Vercel, Netlify, a server), because it decides where per-page tags can be injected.
- Find the production URL. If the code doesn't say, ask.
- List the routes: static pages, and dynamic pages generated from data (products, articles, profiles). Note which are public and which need sign-in.
- Note the languages. Each language needs its own titles, `og:locale`, and `hreflang` if there are separate URLs.

## Step 1 - Audit

Read the code. If the live site is reachable, also fetch it and check what the server actually returns for a few real URLs, not only what the source suggests.

**Every public page**
- `<html lang>` (and `dir` for right-to-left languages).
- A unique `<title>` (about 50-60 characters) and `<meta name="description">` (about 120-160).
- `<link rel="canonical">` with the page's own clean URL.
- Exactly one `<h1>`, real headings order, `alt` on meaningful images.
- Unknown routes return a real 404 status, not a 200 that shows "not found" (a soft 404).
- One host: `http` → `https`, and `www` ↔ bare domain redirect to a single version.

**Link previews**
- Open Graph: `og:type`, `og:site_name`, `og:title`, `og:description`, `og:url`, `og:image` with `og:image:width`, `og:image:height`, `og:image:type`, `og:image:alt`, and `og:locale`.
- X card: `twitter:card` = `summary_large_image`, plus its own title, description, image and image alt.
- Share image: 1200×630, JPG or PNG, under about 1 MB, important content away from the edges (some apps crop to a square). Served with a short cache (a day), so a replaced image shows up soon.
- Dynamic pages get their own title, description and, where it helps, their own image (the item's photo or a generated card).

**Search engines**
- `robots.txt` that allows the public site, blocks private paths, and points to the sitemap.
- `sitemap.xml` listing every public URL with real `lastmod`. Pages generated from a database need a sitemap generated from the same data (at build time or from a server route, cached).
- JSON-LD structured data that matches the content: `WebSite` or `WebApplication` for the home page, `Person` for a personal site, `Organization` for a company, and item types (`Product`, `Article`, `Event`, `Place`…) on detail pages. It must parse as JSON and describe what's visible on the page.
- Icons: favicon (SVG or ICO), `apple-touch-icon` 180×180, and `theme-color`.

**Single-page apps**
If the app is one `index.html` for every route, check how each route gets its own tags. Options, from lightest to heaviest:
1. Edge or server middleware that rewrites the `<head>` per route before sending it (a Cloudflare Pages Function or Worker, a Netlify Edge Function, Vercel middleware, an Express handler). Usually the best fit: no framework change.
2. Prerendering the public routes to static HTML at build time.
3. Moving to SSR or SSG. Only suggest this when the app needs it for other reasons too.

## Step 2 - Report

Group findings, skip empty groups, and give each one a location:

```markdown
## crawl-me-maybe report - <site>

### Broken (<count>)
1. **<title>** - `path/to/file:line` or URL
   Why it matters: <one sentence>
   Fix: <one sentence>

### Missing (<count>)
...

### Could be better (<count>)
...

### Already good
<one line listing what passed, so the user sees what was checked>
```

## Step 3 - Ask what to fix

Use AskUserQuestion (multi-select) with one option per non-empty group plus "Stop here". Put "Broken" first and mark it recommended.

Before writing any visible copy or image, show it and wait for approval:
- Titles and descriptions: show each page's proposed text.
- Share image: propose a design in the site's own visual style (its colors, fonts, logo, and a short line that says what the site does). Show it before adding it. If the site has dynamic pages, ask whether they should get generated images too.

## Step 4 - Fix

- Match the project's code style and structure. Put per-route tag logic in one small, tested module, not scattered across pages.
- Escape every value you write into HTML attributes. Data from a database or a URL can contain quotes and tags.
- Validate route parameters before using them in a database query to build a preview.
- Keep one source of truth for the site name, default description and base URL.

## Step 5 - Verify

- Build the project and read the built HTML: every tag present, URLs absolute, JSON-LD parses.
- If a preview or local server is available, request several real routes (home, a static page, a dynamic page, an unknown URL) with a bot user agent, for example `facebookexternalhit/1.1`, and check the returned `<head>` and status codes.
- Fetch `robots.txt` and `sitemap.xml` and check that they're valid and list what they should.

Then tell the user the steps only they can do:
- **Google Search Console:** add the site, verify it (a DNS TXT record or an HTML file or meta tag; offer to add the file or tag), and submit the sitemap. Bing Webmaster Tools can import from Search Console.
- **Refresh preview caches:** Facebook Sharing Debugger and LinkedIn Post Inspector re-scrape on demand. WhatsApp caches previews for a while, and adding a query string such as `?v=2` to a test link shows the new one.
- Indexing takes days to weeks. A score or a preview can be right long before rankings move.

Finish with a short summary: what was fixed, how it was checked, and what's left.
