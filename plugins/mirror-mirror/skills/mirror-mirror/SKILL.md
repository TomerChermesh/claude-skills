---
name: mirror-mirror
description: Make a web app work properly in a right-to-left language (Hebrew, Arabic, Persian, Urdu) next to English or another left-to-right language. Audits and fixes direction, logical CSS, icons that should or shouldn't flip, mixed text with numbers, emails and URLs, number and date formatting, fonts, plurals and gendered wording, a language switcher, and SEO per language. Use when the user adds Hebrew or Arabic to an app, makes an app bilingual, or reports broken RTL layout.
---

# mirror-mirror

<!-- © 2026 Tomer Chermesh. All rights reserved. Free to use; no copying, reselling or republishing. See LICENSE. -->

Makes an app feel native in a right-to-left language and in English, with one codebase. Works on any web stack. Reply to the user in their own language throughout.

## Golden rules

1. **Direction comes from the document, not from hacks.** Set `lang` and `dir` on `<html>` and let the layout follow. No `float: right` or `text-align: right` sprinkled for one language.
2. **Write direction-neutral CSS.** Use start and end, never left and right, for anything that should mirror.
3. **Not everything flips.** Layout, reading order and arrows that mean "back" or "next" mirror. Numbers, code, logos, media controls, clocks, checkmarks and charts with a time axis do not.
4. **Both languages are first-class.** Every screen is checked in both directions. Translations aren't an afterthought pasted into English-shaped layouts.
5. **Ask before changing copy.** Rewording for gender or tone changes the product's voice. Propose it and wait for a yes.

## Step 0 - Understand the app

- Find the stack, the styling approach (CSS, Tailwind, a component library) and how strings are stored (hard-coded, JSON files, an i18n library such as i18next, react-intl, next-intl, vue-i18n).
- Which languages, which is the default, and how the current language is chosen (URL prefix, setting, browser language).
- Whether the URLs differ per language (`/he/…`, a subdomain) or it's one URL with a switch.

## Step 1 - Audit

**Direction**
- `<html lang="he" dir="rtl">` (or the right pair) set on first load, without a flash of the wrong direction, and updated on language switch.
- Component libraries configured for RTL (MUI, Chakra, Radix, Ant all have a direction setting).
- Portals, toasts, modals and menus inherit the direction (they often render outside the root element).

**Layout CSS**
- Physical properties replaced with logical ones: `margin-inline-start`, `padding-inline-end`, `inset-inline-start`, `border-inline-start`, `border-start-start-radius`, `text-align: start`, `float: inline-start`.
- Tailwind: `ms-* me-* ps-* pe-* start-* end-* text-start text-end rounded-s-*`, and `rtl:` / `ltr:` variants only for real exceptions.
- Flexbox and grid already follow `dir`. Look for `flex-direction: row-reverse` or `order` added to fake RTL, which then breaks it.
- Transforms, gradients (`to right`), `background-position` and absolute positioning with `left`/`right` need a mirror or logical version.
- Scroll containers, carousels and sliders start from the correct side, and swipe directions match.

**Icons**
- Flip in RTL (`transform: scaleX(-1)` under `[dir=rtl]`): back and forward arrows, chevrons in lists and breadcrumbs, "send", "reply", "undo/redo", "exit", text-alignment icons, progress that moves along the reading direction.
- Don't flip: logos, play, pause and media controls, clocks and refresh, checkmarks, search magnifier, phone, plus and minus, charts, and anything that shows a real object.

**Mixed text (bidi)**
- Numbers, prices, phone numbers, dates, emails, URLs, code and English product names inside RTL sentences are isolated with `<bdi>` or `unicode-bidi: isolate`, so punctuation and order stay correct.
- User-generated content uses `dir="auto"` (names, comments, titles).
- Inputs for email, URL, phone, code and numbers are `dir="ltr"` even in an RTL form, while their labels stay RTL.
- Placeholder and label text align with the language, not with the value.

**Numbers, dates and money**
- Formatting through `Intl.NumberFormat`, `Intl.DateTimeFormat`, `Intl.RelativeTimeFormat` and `Intl.ListFormat` with the user's locale (for example `he-IL`, `ar-EG`, `en-US`), not hand-built strings.
- Currency symbol position and spacing come from `Intl`, not concatenation.
- Date order (day/month vs month/day), the first day of the week and 24-hour time follow the locale.
- Decide and stay consistent on Western or Arabic-Indic digits for Arabic.

**Fonts and type**
- A font that really covers the script (Hebrew: Heebo, Rubik, Assistant, Noto Sans Hebrew; Arabic: Noto Sans Arabic, IBM Plex Sans Arabic, Cairo). If the brand font lacks the script, pair it with one of similar weight and x-height.
- No `letter-spacing` or `text-transform: uppercase` on Hebrew or Arabic, and Arabic isn't broken into separate letters (no per-letter spans or animations).
- Line height suits the script (Arabic usually needs more), and buttons and tabs fit longer or shorter translations.

**Strings**
- No sentences built by concatenating pieces: use whole strings with placeholders, so each language can order words its own way.
- Plurals through the i18n library or `Intl.PluralRules` (Arabic has six plural forms, Hebrew has a dual for some words).
- Gendered wording: Hebrew and Arabic address men and women differently. Prefer neutral forms (plural, infinitive, noun phrases such as "שמירה" instead of "שמור/שמרי"), or let the user choose, rather than defaulting to masculine.
- No untranslated strings left, including errors, empty states, emails, notifications, the page `<title>` and image `alt`.

**Language switcher**
- Each language shown by its own name ("עברית", "العربية", "English"), not by a flag.
- The choice is remembered, and the first visit follows the browser language.
- Switching keeps the user on the same screen and state.

**SEO per language** (if pages are public)
- `og:locale` per language, with `og:locale:alternate`.
- Separate URLs per language get `hreflang` links (including `x-default`) and their own titles, descriptions and sitemap entries.

**Other outputs**
- Emails, PDFs, exported images, share cards and canvas drawings set their direction and font too.
- Keyboard shortcuts and arrow-key navigation in lists or sliders feel right in RTL (right arrow moves toward the start).

## Step 2 - Report

```markdown
## mirror-mirror report - <app>

### Broken in RTL (<count>)
1. **<title>** - `path/to/file:line` · <screen>
   What's wrong: <one sentence>
   Fix: <one sentence>

### Not native yet (<count>)
...

### Polish (<count>)
...

### Already good
<one line>
```

Attach screenshots of the same screen in both directions when a browser tool is available.

## Step 3 - Ask what to fix

Use AskUserQuestion (multi-select) with one option per non-empty group plus "Stop here". Put "Broken in RTL" first and mark it recommended. If many strings need translating, ask whether the user wants you to translate them or leave marked placeholders.

## Step 4 - Fix

- Prefer fixes that remove the cause everywhere: convert physical CSS to logical properties across the codebase, add one shared icon-flip rule, one formatting helper, one direction setup.
- Keep the project's i18n approach. If there's none and strings are hard-coded, propose the lightest option that fits the stack before introducing a library.
- Translations are natural and in the product's tone, not literal. Mark anything you're unsure about for the user.

## Step 5 - Verify

- Build, then check every changed screen in both languages, at phone and desktop width, and in light and dark if the app has both.
- Search the code for leftovers: `left`, `right`, `ml-`, `mr-`, `pl-`, `pr-`, `text-left`, `text-right`, `row-reverse`, and strings built with `+` or template literals around translated text.

Finish with a short summary: what changed, how it was checked, and what's left.
