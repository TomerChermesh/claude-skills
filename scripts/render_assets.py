#!/usr/bin/env python3
"""Renders the README artwork in assets/ (banner, buttons, per-skill card and before/after).
Same visual language as tomerchermesh.com: dark radial background, blue glow, card borders.
To add art for a new skill, copy the mail-polish card / before-after blocks and adjust the text.
Run: python3 scripts/render_assets.py
"""
import math, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / 'assets'
FONT = "system-ui, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
EMOJI_FONT = "'Apple Color Emoji', 'Segoe UI Emoji', 'Noto Color Emoji', sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
I = {  # Material icons (Apache-2.0), 24x24 viewBox
 'ext': "M20.5 11H19V7c0-1.1-.9-2-2-2h-4V3.5C13 2.12 11.88 1 10.5 1S8 2.12 8 3.5V5H4c-1.1 0-1.99.9-1.99 2v3.8H3.5c1.49 0 2.7 1.21 2.7 2.7s-1.21 2.7-2.7 2.7H2V20c0 1.1.9 2 2 2h3.8v-1.5c0-1.49 1.21-2.7 2.7-2.7 1.49 0 2.7 1.21 2.7 2.7V22H17c1.1 0 2-.9 2-2v-4h1.5c1.38 0 2.5-1.12 2.5-2.5S21.88 11 20.5 11z",
 'mail': "M20 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4l-8 5-8-5V6l8 5 8-5v2z",
 'folder': "M10 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V8c0-1.1-.9-2-2-2h-8l-2-2z",
 'filter': "M10 18h4v-2h-4v2zM3 6v2h18V6H3zm3 7h12v-2H6v2z",
 'spark': "m19 9 1.25-2.75L23 5l-2.75-1.25L19 1l-1.25 2.75L15 5l2.75 1.25L19 9zm-7.5.5L9 4 6.5 9.5 1 12l5.5 2.5L9 20l2.5-5.5L17 12l-5.5-2.5zM19 15l-1.25 2.75L15 19l2.75 1.25L19 23l1.25-2.75L23 19l-2.75-1.25L19 15z",
 'shield': "M12 1 3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4zm-2 16-4-4 1.41-1.41L10 14.17l6.59-6.59L18 9l-8 8z",
 'inbox': "M19 3H4.99c-1.11 0-1.98.89-1.98 2L3 19c0 1.1.88 2 1.99 2H19c1.1 0 2-.9 2-2V5c0-1.11-.9-2-2-2zm0 12h-4c0 1.66-1.35 3-3 3s-3-1.34-3-3H4.99V5H19v10z",
 'dl': "M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z",
 'code': "M9.4 16.6 4.8 12l4.6-4.6L8 6l-6 6 6 6 1.4-1.4zm5.2 0 4.6-4.6-4.6-4.6L16 6l6 6-6 6-1.4-1.4z",
 'check': "M9 16.17 4.83 12l-1.42 1.41L9 19 21 7l-1.41-1.41z",
 'warn': "M1 21h22L12 2 1 21zm12-3h-2v-2h2v2zm0-4h-2v-4h2v4z",
}
def icon(name, cx, cy, size, fill='#cbd5e1'):
    s = size/24
    return f'<path d="{I[name]}" fill="{fill}" transform="translate({cx-size/2:.1f} {cy-size/2:.1f}) scale({s:.4f})"/>'

# Each skill's accent colour: the emoji sits on a soft glow of it, so dark emoji stay visible on the dark cards.
ACCENT = {'mail-polish': '#60a5fa', 'crawl-me-maybe': '#a78bfa', 'appsolutely': '#38bdf8',
          'ship-happens': '#f97316', 'mirror-mirror': '#34d399', 'lockdown': '#facc15'}
def accent_def(slug):
    c = ACCENT[slug]
    return (f'<radialGradient id="tile-{slug}" cx="50%" cy="45%" r="65%">'
            f'<stop offset="0" stop-color="{c}" stop-opacity="0.4"/><stop offset="0.55" stop-color="{c}" stop-opacity="0.13"/>'
            f'<stop offset="1" stop-color="#020617"/></radialGradient>')
def accent_tile(slug, x, y, size=64, rx=14):
    return f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{rx}" fill="url(#tile-{slug})" stroke="{ACCENT[slug]}" stroke-opacity="0.67"/>'

BG_DEFS = '''
  <radialGradient id="bg" cx="50%" cy="0%" r="110%">
    <stop offset="0" stop-color="#1f2933"/><stop offset="0.55" stop-color="#05070b"/><stop offset="1" stop-color="#020308"/>
  </radialGradient>
  <radialGradient id="glow" cx="50%" cy="50%" r="50%">
    <stop offset="0.55" stop-color="#3b82f6" stop-opacity="0.55"/><stop offset="1" stop-color="#3b82f6" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="ring" cx="50%" cy="0%" r="100%">
    <stop offset="0" stop-color="#2563eb" stop-opacity="0.9"/><stop offset="1" stop-color="#2563eb" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="core" cx="50%" cy="0%" r="100%">
    <stop offset="0" stop-color="#111827"/><stop offset="1" stop-color="#020617"/>
  </radialGradient>
  <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>'''

# ---------- Banner ----------
W, H = 1280, 440
cx, cy, R = 980, 220, 150
bubbles = [('mail-polish','📬'),('crawl-me-maybe','🕷️'),('appsolutely','📱'),('ship-happens','🚀'),('mirror-mirror','🌐'),('lockdown','🔒')]  # one per skill, same emoji as its card
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Claude Skills by Tomer Chermesh">',
 f'<defs>{BG_DEFS}{"".join(accent_def(k) for k, _ in bubbles)}</defs>',
 f'<rect width="{W}" height="{H}" rx="24" fill="url(#bg)"/>',
 f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="24" fill="none" stroke="rgba(148,163,184,0.25)"/>',
 f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="rgba(37,99,235,0.18)" stroke-dasharray="3 7"/>',
 f'<circle cx="{cx}" cy="{cy}" r="125" fill="url(#glow)"/>',
 f'<circle cx="{cx}" cy="{cy}" r="78" fill="#020617" stroke="rgba(96,165,250,0.9)"/>',
 f'<circle cx="{cx}" cy="{cy}" r="58" fill="url(#ring)"/>',
 f'<circle cx="{cx}" cy="{cy}" r="52" fill="url(#core)"/>',
 icon('ext', cx, cy, 48, '#e5e7eb')]
for i, (slug, name) in enumerate(bubbles):
    a = 2*math.pi*i/len(bubbles) - math.pi/2
    x, y = cx + R*math.cos(a), cy + R*math.sin(a)
    parts += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="34" fill="url(#tile-{slug})" stroke="{ACCENT[slug]}" stroke-opacity="0.75"/>',
              f'<text x="{x:.1f}" y="{y+10:.1f}" text-anchor="middle" font-family="{EMOJI_FONT}" font-size="28">{name}</text>']
parts += [
 f'<text x="80" y="150" font-family="{FONT}" font-size="20" fill="#60a5fa" letter-spacing="3" font-weight="600">PLUGIN MARKETPLACE</text>',
 f'<text x="78" y="218" font-family="{FONT}" font-size="64" font-weight="700" fill="#f1f5f9">Claude Skills</text>',
 f'<text x="80" y="262" font-family="{FONT}" font-size="22" fill="#9ca3af">Ready-to-use skills for Claude, by Tomer Chermesh</text>',
 f'<rect x="80" y="298" width="640" height="52" rx="12" fill="rgba(15,23,42,0.75)" stroke="rgba(148,163,184,0.35)"/>',
 f'<text x="104" y="331" font-family="{MONO}" font-size="19" fill="#e5e7eb"><tspan fill="#60a5fa">/plugin</tspan> marketplace add TomerChermesh/claude-skills</text>',
 '</svg>']
(OUT/'banner.svg').write_text('\n'.join(parts))

# ---------- Buttons ----------
def button(fname, label, ic, primary):
    w, h = (300 if primary else 230), 52
    fill = '#2563eb' if primary else '#020617'
    stroke = '#2563eb' if primary else 'rgba(148,163,184,0.6)'
    tw = len(label)*9.6 + 34
    x0 = (w - tw)/2
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">
<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{fill}" stroke="{stroke}"/>
{icon(ic, x0+11, h/2, 22, '#ffffff' if primary else '#e5e7eb')}
<text x="{x0+34}" y="{h/2+6}" font-family="{FONT}" font-size="17" font-weight="600" fill="{'#ffffff' if primary else '#e5e7eb'}">{label}</text>
</svg>'''
    (OUT/fname).write_text(svg)
button('btn-install.svg', 'Install via marketplace', 'ext', True)
button('btn-download.svg', 'Download ZIP', 'dl', False)

# ---------- mail-polish card ----------
import json as _json
MP_VERSION = _json.loads((OUT.parent/'plugins/mail-polish/.claude-plugin/plugin.json').read_text())['version']
CW, CH = 860, 300
card = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{CW}" height="{CH}" viewBox="0 0 {CW} {CH}" role="img" aria-label="mail-polish skill card">',
 f'<defs>{BG_DEFS}{accent_def("mail-polish")}</defs>',
 f'<rect width="{CW}" height="{CH}" rx="20" fill="url(#bg)"/>',
 f'<rect x="20" y="20" width="{CW-40}" height="{CH-40}" rx="16" fill="#020617" stroke="rgba(148,163,184,0.5)"/>',
 accent_tile('mail-polish', 48, 48),
 f'<text x="80" y="92" text-anchor="middle" font-family="\'Apple Color Emoji\', \'Segoe UI Emoji\', \'Noto Color Emoji\', sans-serif" font-size="34">📬</text>',  # same emoji as the site card
 f'<text x="132" y="78" font-family="{FONT}" font-size="28" font-weight="700" fill="#e5e7eb">Mail Polish</text>',
 f'<text x="133" y="104" font-family="{MONO}" font-size="16" fill="#9ca3af">mail-polish · v{MP_VERSION}</text>',
 f'<text x="48" y="156" font-family="{FONT}" font-size="19" fill="#cbd5e1">Turns a messy mailbox into a clean one: rescues real mail from spam,</text>',
 f'<text x="48" y="182" font-family="{FONT}" font-size="19" fill="#cbd5e1">files the inbox into a tidy folder tree, offers unsubscribes and writes filters.</text>']
x = 48
for label in ['Spam rescue','Inbox triage','Unsubscribe','Folder tree','Folder audit','Filters']:
    w = len(label)*7.9 + 28
    card += [f'<rect x="{x}" y="208" width="{w:.0f}" height="32" rx="16" fill="none" stroke="rgba(148,163,184,0.4)"/>',
             f'<text x="{x+14}" y="229" font-family="{FONT}" font-size="15" fill="#cbd5e1">{label}</text>']
    x += w + 10
card += [icon('shield', 58, 262, 16, '#4ade80'),
 f'<text x="74" y="267" font-family="{FONT}" font-size="14" fill="#9ca3af">Never deletes or unsubscribes without asking. Trash only, recoverable for 30 days.</text>', '</svg>']
(OUT/'mail-polish-card.svg').write_text('\n'.join(card))

# ---------- mail-polish before / after ----------
BW, BH = 1000, 480
def panel(x, title, tag, tagcol, rows):
    out = [f'<rect x="{x}" y="70" width="440" height="382" rx="16" fill="#020617" stroke="rgba(148,163,184,0.5)"/>',
           f'<text x="{x+28}" y="112" font-family="{FONT}" font-size="22" font-weight="700" fill="#e5e7eb">{title}</text>',
           f'<rect x="{x+440-28-len(tag)*8.2-24:.0f}" y="92" width="{len(tag)*8.2+24:.0f}" height="28" rx="14" fill="{tagcol}" fill-opacity="0.15" stroke="{tagcol}" stroke-opacity="0.6"/>',
           f'<text x="{x+440-28-len(tag)*8.2-12:.0f}" y="111" font-family="{FONT}" font-size="14" fill="{tagcol}">{tag}</text>']
    y = 152
    for ic, col, text, sub, indent in rows:
        xx = x + 28 + indent*22
        if ic: out.append(icon(ic, xx+10, y-6, 18, col))
        out.append(f'<text x="{xx+(28 if ic else 0)}" y="{y}" font-family="{FONT}" font-size="16" fill="#e5e7eb">{text}<tspan fill="#9ca3af">{sub}</tspan></text>')
        y += 29
    return out
bad, good, blue, mut = '#f87171', '#4ade80', '#60a5fa', '#9ca3af'
before = [('inbox', bad, 'Inbox ', '2,417 · 1,380 unread', 0),
          (None, '', '· Your order is on its way ', '×212', 1),
          (None, '', '· Weekly newsletter ', '×340', 1),
          (None, '', '· Reply needed: lease renewal', '', 1),
          (None, '', '· Payslip – March', '', 1),
          ('warn', '#facc15', 'Spam: ', 'Tax refund notice (real!)', 0),
          ('folder', mut, 'Misc  ·  Stuff  ·  Old', '', 0),
          ('folder', mut, 'Receipts  ·  Receipts 2', '', 0),
          ('folder', mut, 'Payrolls  ·  Payslips', '', 0),
          ('filter', mut, 'Filters: ', 'none', 0)]
after = [('inbox', good, 'Inbox ', '6 · only what needs you', 0),
         (None, '', '· Reply needed: lease renewal', '', 1),
         (None, '', '· Tax refund notice ', '(rescued)', 1),
         ('folder', blue, 'Financial / ', 'Invoices / Wolt · Taxes', 0),
         ('folder', blue, 'Work / Acme / ', 'Payslips', 0),
         ('folder', blue, 'Home / ', 'Rent', 0),
         ('folder', blue, 'Traveling / ', 'Lisbon 2025', 0),
         ('check', good, 'Trash: ', '552 notices &amp; newsletters', 0),
         (None, '', '', '  recoverable for 30 days', 1),
         ('filter', good, 'mailFilters.xml ', 'ready to import', 0)]
ba = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{BW}" height="{BH}" viewBox="0 0 {BW} {BH}" role="img" aria-label="mail-polish before and after">',
      f'<defs>{BG_DEFS}</defs>', f'<rect width="{BW}" height="{BH}" rx="20" fill="url(#bg)"/>',
      f'<text x="{BW/2}" y="44" text-anchor="middle" font-family="{FONT}" font-size="15" fill="#9ca3af" letter-spacing="2">AN ILLUSTRATIVE MAILBOX</text>']
ba += panel(40, 'Before', 'messy', bad, before) + panel(520, 'After', 'polished', good, after)
ba += [f'<circle cx="500" cy="261" r="22" fill="#020617" stroke="rgba(96,165,250,0.9)"/>',
       f'<path d="M490 261h18m-7-7 7 7-7 7" stroke="#60a5fa" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>', '</svg>']
(OUT/'mail-polish-before-after.svg').write_text('\n'.join(ba))
# ---------- Cards for the other skills (same layout as the mail-polish card) ----------
def skill_card(slug, title, emoji, lines, chips, footer):
    version = _json.loads((OUT.parent/f'plugins/{slug}/.claude-plugin/plugin.json').read_text())['version']
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{CW}" height="{CH}" viewBox="0 0 {CW} {CH}" role="img" aria-label="{slug} skill card">',
     f'<defs>{BG_DEFS}{accent_def(slug)}</defs>',
     f'<rect width="{CW}" height="{CH}" rx="20" fill="url(#bg)"/>',
     f'<rect x="20" y="20" width="{CW-40}" height="{CH-40}" rx="16" fill="#020617" stroke="rgba(148,163,184,0.5)"/>',
     accent_tile(slug, 48, 48),
     f'<text x="80" y="92" text-anchor="middle" font-family="{EMOJI_FONT}" font-size="34">{emoji}</text>',
     f'<text x="132" y="78" font-family="{FONT}" font-size="28" font-weight="700" fill="#e5e7eb">{title}</text>',
     f'<text x="133" y="104" font-family="{MONO}" font-size="16" fill="#9ca3af">{slug} · v{version}</text>']
    for i, line in enumerate(lines[:2]):
        out.append(f'<text x="48" y="{156+26*i}" font-family="{FONT}" font-size="19" fill="#cbd5e1">{line.replace("&", "&amp;")}</text>')
    x = 48
    for label in chips:
        w = sum(10 if c.isupper() or c in 'mwMW&' else 4.5 if c in 'ilIjt. ' else 8 for c in label) + 28
        out += [f'<rect x="{x}" y="208" width="{w:.0f}" height="32" rx="16" fill="none" stroke="rgba(148,163,184,0.4)"/>',
                f'<text x="{x+14}" y="229" font-family="{FONT}" font-size="15" fill="#cbd5e1">{label.replace("&", "&amp;")}</text>']
        x += w + 10
    out += [icon('shield', 58, 262, 16, '#4ade80'),
     f'<text x="74" y="267" font-family="{FONT}" font-size="14" fill="#9ca3af">{footer}</text>', '</svg>']
    (OUT/f'{slug}-card.svg').write_text('\n'.join(out))

SKILL_CARDS = [  # slug, title, emoji (same as the site card), description lines, chips, safety line
    ('crawl-me-maybe', 'Crawl Me Maybe', '🕷️',
     ['Gets your site found by Google and makes its links look great on WhatsApp,', 'LinkedIn, Slack and X.'],
     ['Meta tags', 'Link previews', 'Share image', 'JSON-LD', 'Sitemap', 'SPA tags'],
     'Shows every title, description and share image before adding it.'),
    ('appsolutely', 'Appsolutely', '📱',
     ['Turns a website that fits a phone into one that feels like an app on it:', 'installable, thumb-friendly, and without endless scrolling.'],
     ['Install', 'Tab bar', 'Less scrolling', 'Touch', 'Safe areas', 'Dark mode'],
     'Proposes options before changing navigation or redesigning a screen.'),
    ('ship-happens', 'Ship Happens', '🚀',
     ['Everything besides the features that a real launch needs, checked against', 'what your app actually does.'],
     ['Privacy', 'Account deletion', 'Headers', '404 & errors', 'Feedback', 'Monitoring'],
     'Legal text is a draft for you to review, never legal advice.'),
    ('mirror-mirror', 'Mirror Mirror', '🌐',
     ['Makes your app feel native in a right-to-left language and in English,', 'with one codebase.'],
     ['Direction', 'Logical CSS', 'Icons', 'Mixed text', 'Formatting', 'Switcher'],
     'Proposes wording changes before touching your copy.'),
    ('lockdown', 'Lockdown', '🔒',
     ['Finds security holes and license traps, sorts them by effort and urgency,', 'and fixes them in a loop.'],
     ['Library CVEs', 'Secrets', 'Injection & XSS', 'Auth', 'Headers', 'Licenses'],
     'Never prints secrets in full. Breaking changes wait for your yes.'),
]
for args in SKILL_CARDS:
    skill_card(*args)
print('ok')
