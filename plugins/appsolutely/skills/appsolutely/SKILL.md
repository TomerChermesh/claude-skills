---
name: appsolutely
description: Make a web app feel like a native mobile app. Audits and fixes installability (manifest, icons, Add to Home Screen on iPhone and Android), app-style navigation with a bottom tab bar, screens that fit without scrolling, touch targets, safe areas, keyboard and input behavior, light and dark themes, and mobile Safari versus Chrome quirks. Use when the user wants their site to feel like an app on phones, to be installable, less scrolly, or fixed on mobile.
---

# appsolutely

<!-- © 2026 Tomer Chermesh. All rights reserved. Free to use; no copying, reselling or republishing. See LICENSE. -->

Turns a website that merely fits a phone into one that feels like an app on it. Works on any web stack. Reply to the user in their own language throughout.

## Golden rules

1. **Responsive is not the goal; app-like is.** A page that shrinks to fit is the starting point. The target is something people add to their home screen and use with one thumb.
2. **One screen, one job, little scrolling.** Each mobile screen shows what it's for in the first viewport. Long pages get split into screens, tabs, sheets or collapsible sections.
3. **Same product on every screen size.** Phone and desktop share the same design language (colors, type, icons, components), each with its own layout. Don't make the desktop site a stretched phone, or the phone a squeezed desktop.
4. **Don't break what works.** Navigation changes and redesigns are big. Propose them with options and wait for a choice. Small fixes (tap targets, safe areas, input zoom) can go straight in after the user picks the group.
5. **Check on real widths.** Look at 360 and 390 px wide (and 768 and 1280 for desktop). If a browser tool is available, take screenshots instead of guessing from CSS.

## Step 0 - Understand the app

- Find the stack, the styling approach (CSS, CSS modules, Tailwind, a component library) and the routes.
- List the main screens and what each is for. Note the one or two actions people do most.
- Note whether the app has accounts, data that should work offline, and existing light/dark support.

## Step 1 - Audit

**Install on the home screen**
- Web app manifest: `name`, `short_name` (12 characters or less), `id`, `start_url`, `scope`, `display: standalone`, `background_color`, `theme_color`, icons 192 and 512 px plus a `maskable` one with safe padding.
- `apple-touch-icon` 180×180 with a solid background (iOS ignores transparency), `apple-mobile-web-app-title`, and `mobile-web-app-capable`.
- An install invitation people can find:
  - Android and desktop Chrome: catch `beforeinstallprompt`, show your own "Install" button, call `prompt()` on tap.
  - iPhone and iPad: there's no prompt API. Show a short sheet with the real steps (Share, then "Add to Home Screen"), with the Share icon drawn as it looks on iOS.
  - Hide the invitation when the app already runs standalone (`matchMedia('(display-mode: standalone)')` or `navigator.standalone`), and let people dismiss it for good.
- Service worker: only if offline or caching is worth it. If there is one, make sure a new deploy reaches users (update on load, no stale app shell forever).

**Navigation and layout**
- Mobile: a bottom tab bar with 3-5 destinations, icon plus short label, the active tab clearly marked. Desktop: the same destinations as a sidebar or top bar.
- Each tab is a real route, so the back button, refresh and shared links all work, and scroll position and form state survive switching tabs.
- Secondary actions and forms open as bottom sheets or full screens, not small centered modals.
- The main action sits where a thumb reaches (bottom half), not in the top corner.
- No web-style tables on mobile. Turn rows into cards or list items with the key value prominent, and put detail behind a tap.
- Content doesn't touch the screen edges, and related elements line up.

**Touch and feel**
- Tap targets at least 44×44 px, with space between them.
- Nothing depends on hover. Every tap gets visible feedback (`:active` state), and `-webkit-tap-highlight-color` is replaced with your own.
- `overscroll-behavior` set where a bounce or pull-to-refresh would break the layout (full-screen maps, chat panes).
- Transitions between screens are short and respect `prefers-reduced-motion`.
- Loading shows skeletons in the shape of the content, not a blank screen or a centered spinner.

**Viewport, safe areas and keyboard**
- `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">`, and never `user-scalable=no`.
- Padding with `env(safe-area-inset-*)` for the notch, the home indicator and the tab bar.
- Heights use `100dvh` (or `svh`), not `100vh`, which is wrong on mobile Safari.
- Inputs have a font size of at least 16 px, so iOS doesn't zoom in on focus.
- Inputs use the right `type`, `inputmode`, `autocomplete` and `enterkeyhint`, so the right keyboard appears and autofill works.
- Fixed bottom bars don't cover the focused input when the keyboard opens (check with `visualViewport`).

**Light and dark**
- A light and a dark theme, following the system by default (`prefers-color-scheme`), with a setting to pick light, dark or system, remembered across visits.
- `<meta name="color-scheme" content="light dark">` and a `theme-color` per scheme, so the status bar matches.
- Both themes checked for contrast, borders and images (logos and charts often vanish in dark mode).

**Safari vs Chrome**
Check the usual differences: `100vh`, `position: fixed` with the keyboard open, date and time inputs, `backdrop-filter`, scroll snapping, `:focus-visible`, and audio or vibration APIs (`navigator.vibrate` doesn't exist on iOS; never depend on it).

## Step 2 - Report

Group findings, skip empty groups, and give each one a location:

```markdown
## appsolutely report - <app>

### Feels broken on a phone (<count>)
1. **<title>** - `path/to/file:line` · <screen>
   What people feel: <one sentence>
   Fix: <one sentence>

### Not app-like yet (<count>)
...

### Polish (<count>)
...

### Already good
<one line>
```

Attach screenshots at phone width when you have them.

## Step 3 - Ask what to fix

Use AskUserQuestion (multi-select) with one option per non-empty group plus "Stop here". Put "Feels broken on a phone" first and mark it recommended.

For navigation changes or a screen redesign, show two or three options first (mockups at phone and desktop width) and let the user choose before building.

## Step 4 - Fix

- Match the project's code style and components. Reuse existing tokens for color, spacing and type; add missing ones to the same place instead of hard-coding values.
- Apply a change everywhere it's relevant (every screen with the same pattern), not only where it was spotted.
- App icons and the install sheet's illustrations follow the app's own visual style.

## Step 5 - Verify

- Build, then check every changed screen at 360 and 390 px, in light and dark, and at desktop width.
- Validate the manifest (Chrome DevTools → Application, or Lighthouse's PWA and installability checks if available).
- Tell the user what only a real device shows: install it on an iPhone and an Android phone, open it from the home screen, rotate it, and type in a form with the keyboard open.

Finish with a short summary: what changed, how it was checked, and what's left.
