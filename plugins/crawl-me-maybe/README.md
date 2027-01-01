<p align="center">
  <img src="../../assets/crawl-me-maybe-card.svg" alt="Crawl Me Maybe: Gets your site found by Google and makes its links look great on WhatsApp, LinkedIn, Slack and X." width="760">
</p>

<p align="center">
  <a href="../../README.md#install"><img src="../../assets/btn-install.svg" alt="Install via marketplace" height="44"></a>
  &nbsp;
  <a href="https://github.com/TomerChermesh/claude-skills/releases/latest/download/crawl-me-maybe.zip"><img src="../../assets/btn-download.svg" alt="Download ZIP" height="44"></a>
</p>

Gets your site found by Google and makes its links look great on WhatsApp, LinkedIn, Slack and X.

Install ID: `crawl-me-maybe@tomer-skills`

In Claude Code:

```text
/plugin install crawl-me-maybe --marketplace TomerChermesh/claude-skills
```

## What it does

| Step | What happens |
| :- | :- |
| **1. Audit** | Reads the code and what the server really sends for each URL: titles, descriptions, canonical, Open Graph, X cards, JSON-LD, robots.txt, sitemap, 404 status and redirects. |
| **2. Report** | Groups findings into broken, missing and could be better, each with a file or URL. |
| **3. You pick** | Asks which groups to fix, and shows proposed titles, descriptions and a share image in your site's style before adding them. |
| **4. Fix** | Adds the tags, a sitemap generated from your data, structured data, and per-page tags for single-page apps (edge middleware, prerendering or SSR). |
| **5. Verify** | Builds, requests real routes as a preview bot, and gives you the Search Console and preview-cache steps. |

## Safety

- **Private pages stay private.** Signed-in, admin and staging pages get `noindex` and stay out of the sitemap.
- **Nothing visible changes without your yes.** Titles, descriptions and share images are shown first.
- **Honest copy.** No keyword stuffing, no claims your product doesn't back up.

## Requirements

A web project in any stack. Optional: a preview or live URL, so it can check what bots really receive.

## Usage

Ask Claude something like *"improve my site's SEO"*, *"why does my link look bad on WhatsApp?"* or *"add a sitemap"*.
