"""The main profile card: ASCII portrait beside a system-info panel, both inside
one glowing container.

Everything is SMIL. GitHub serves README images through its camo proxy inside
an <img>, so there is no JavaScript and no pointer interaction — whatever motion
the card has must live in the file.

Nothing here is allowed to hide content. Every glyph and info row is painted at
full opacity in the first frame, and the animation is a highlight travelling
across art that is already drawn. That constraint is deliberate: a browser
discards an offscreen image and rebuilds it from scratch when you scroll back,
which restarts every timeline in the file. A reveal-from-blank therefore replays
its empty state on every scroll, with no way to detect that it has already run —
an <img>-hosted SVG has no scroll, no page lifecycle and no persistent state.
Painting first and animating second makes that rebuild invisible.
"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from profile import (USERNAME, HANDLE, IDENTITY, SECTIONS, LOCK, CHIPS, FOOTER)
from theme import THEMES, MONO, ADVANCE, LINE, ramp_color

ROOT = Path(__file__).resolve().parent.parent

W = 1800                      # viewBox units; scales to whatever GitHub gives it
PAD = 30
GAP = 22
BAR = 74                      # title bar + traffic lights
PANE_PAD = 24
INFO_W = 700
ART_W = W - PAD * 2 - INFO_W - GAP

INFO_FS = 24.0
HEAD_FS = 19.0
SWEEP = 1.1                   # seconds for the highlight to cross the portrait
BAND = 96                     # highlight height in viewBox units


def esc(t):
    return escape(str(t))


def leader_row(x, y, width, key, val, t, fs):
    """label ······· value, with the dots drawn between the two text runs."""
    adv = fs * ADVANCE
    kx = x + adv * 2                       # room for the bullet
    kw = len(key) * adv
    vw = len(val) * adv
    d0 = kx + kw + adv
    d1 = x + width - vw - adv
    out = [f'<text x="{x:.1f}" y="{y:.1f}" fill="{t["cyan"]}">•</text>',
           f'<text x="{kx:.1f}" y="{y:.1f}" fill="{t["emerald"]}">{esc(key)}</text>',
           f'<text x="{x + width:.1f}" y="{y:.1f}" text-anchor="end" '
           f'fill="{t["ink"]}">{esc(val)}</text>']
    if d1 > d0:
        out.append(f'<line x1="{d0:.1f}" y1="{y - fs * 0.28:.1f}" '
                   f'x2="{d1:.1f}" y2="{y - fs * 0.28:.1f}" '
                   f'stroke="{t["dim"]}" stroke-width="1" stroke-opacity=".55" '
                   f'stroke-dasharray="1 4" stroke-linecap="round"/>')
    return "".join(out)


def build(lines, theme):
    t = THEMES[theme]
    cols, rows = len(lines[0]), len(lines)

    art_inner = ART_W - PANE_PAD * 2
    fs = art_inner / cols / ADVANCE        # portrait font size
    lh = fs * LINE
    art_x = PAD + PANE_PAD
    art_y = BAR + PANE_PAD + 46            # below the pane header
    art_h = rows * lh

    pane_h = PANE_PAD * 2 + 46 + art_h + 34
    chips_y = BAR + pane_h + GAP
    H = chips_y + 40 + GAP + 4

    o = []

    # ---------- defs -------------------------------------------------
    o.append('<defs>')
    o.append(f'<linearGradient id="edge" x1="0" y1="0" x2="{W}" y2="{H}" '
             f'gradientUnits="userSpaceOnUse">'
             f'<stop offset="0" stop-color="{t["violet"]}"/>'
             f'<stop offset=".5" stop-color="{t["cyan"]}"/>'
             f'<stop offset="1" stop-color="{t["emerald"]}"/>'
             f'<animateTransform attributeName="gradientTransform" type="translate" '
             f'values="0 0;{W*0.3:.0f} 0;0 0" dur="16s" repeatCount="indefinite"/>'
             '</linearGradient>')
    # Soft-edged band for the highlight. Vertical, so it reads as a horizontal
    # bar of light travelling down the portrait.
    o.append(f'<linearGradient id="scan" x1="0" y1="0" x2="0" y2="1">'
             f'<stop offset="0" stop-color="{t["wind"]}" stop-opacity="0"/>'
             f'<stop offset=".42" stop-color="{t["wind"]}" stop-opacity=".14"/>'
             f'<stop offset=".5" stop-color="{t["wind"]}" stop-opacity=".30"/>'
             f'<stop offset=".58" stop-color="{t["wind"]}" stop-opacity=".14"/>'
             f'<stop offset="1" stop-color="{t["wind"]}" stop-opacity="0"/>'
             '</linearGradient>')
    o.append('</defs>')

    # ---------- shell ------------------------------------------------
    o.append(f'<rect width="{W}" height="{H:.0f}" rx="20" fill="{t["ground"]}"/>')
    o.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2:.0f}" rx="19" '
             f'fill="{t["panel"]}" stroke="url(#edge)" stroke-width="2" '
             'stroke-opacity=".55"/>')

    o.append(f'<g font-family="{MONO}" font-size="{HEAD_FS + 3:.0f}">')
    o.append(f'<text x="{PAD + 82}" y="{PAD + 20}" fill="{t["ink"]}">'
             f'{esc(USERNAME)}/README.md</text>')
    o.append(f'<text x="{W - PAD - 6}" y="{PAD + 20}" text-anchor="end" '
             f'fill="{t["dim"]}">{esc(HANDLE)}@github — '
             f'<tspan fill="{t["cyan"]}">$ ./profile --live</tspan></text>')
    o.append('</g>')
    for i, c in enumerate(("#FF5F57", "#FEBC2E", "#28C840")):
        o.append(f'<circle cx="{PAD + 12 + i * 23}" cy="{PAD + 13}" r="7.5" fill="{c}"/>')

    # ---------- portrait pane ---------------------------------------
    o.append(f'<rect x="{PAD}" y="{BAR}" width="{ART_W}" height="{pane_h:.1f}" '
             f'rx="14" fill="{t["sub"]}" stroke="{t["line"]}"/>')
    o.append(f'<g font-family="{MONO}" font-size="{HEAD_FS}" letter-spacing="2.4">')
    o.append(f'<text x="{art_x}" y="{BAR + PANE_PAD + 10}" fill="{t["cyan"]}">'
             f'VISUAL.MAP <tspan fill="{t["dim"]}">/ PORTRAIT.SIGNAL</tspan></text>')
    o.append('</g>')
    o.append(f'<line x1="{art_x}" y1="{BAR + PANE_PAD + 26}" '
             f'x2="{PAD + ART_W - PANE_PAD}" y2="{BAR + PANE_PAD + 26}" '
             f'stroke="{t["line"]}"/>')

    # reticle corners
    rl, rr = art_x - 8, PAD + ART_W - PANE_PAD + 8
    rt, rb = art_y - lh - 6, art_y + art_h + 6
    for x, y, dx, dy in ((rl, rt, 1, 1), (rr, rt, -1, 1), (rl, rb, 1, -1), (rr, rb, -1, -1)):
        o.append(f'<path d="M{x} {y + 18*dy} L{x} {y} L{x + 18*dx} {y}" fill="none" '
                 f'stroke="{t["cyan"]}" stroke-opacity=".5" stroke-width="1.5"/>')

    # Padding whitespace was 46% of the glyphs and cost exactly as much to lay
    # out as real ones. Trim it and shift x instead. textLength/lengthAdjust is
    # gone too: it forces a per-glyph spacing solve, which Safari redoes on
    # every frame the clip changes. Rows share one font and size, so they stay
    # aligned with each other without it.
    adv = fs * ADVANCE
    o.append(f'<g font-family="{MONO}" font-size="{fs:.3f}">')
    for i, ln in enumerate(lines):
        body = ln.rstrip()
        lead = len(body) - len(body.lstrip())
        body = body.lstrip()
        if not body:
            continue
        col = ramp_color(t["ramp"], i / max(rows - 1, 1))
        # xml:space still matters — the interior spaces carry the image
        o.append(f'<text xml:space="preserve" x="{art_x + lead * adv:.2f}" '
                 f'y="{art_y + i * lh:.2f}" fill="{col}">{esc(body)}</text>')
    o.append('</g>')

    # One pass of light down the finished portrait. It ends frozen at zero
    # opacity, so the settled card is exactly the static artwork — a rebuild
    # redraws that artwork immediately and simply replays this pass over it.
    top = art_y - BAND
    bot = art_y + art_h + BAND
    o.append(f'<rect x="{art_x:.1f}" y="{top:.1f}" width="{art_inner:.1f}" '
             f'height="{BAND}" fill="url(#scan)" opacity="0">'
             f'<animate attributeName="y" from="{top:.1f}" to="{bot:.1f}" '
             f'dur="{SWEEP:.2f}s" fill="freeze"/>'
             f'<animate attributeName="opacity" values="0;1;1;0" '
             f'keyTimes="0;0.07;0.86;1" dur="{SWEEP:.2f}s" fill="freeze"/>'
             '</rect>')

    o.append(f'<text x="{art_x}" y="{BAR + pane_h - 14}" font-family="{MONO}" '
             f'font-size="{HEAD_FS - 1}" letter-spacing="2" fill="{t["dim"]}">'
             f'SCAN 01 — ASCII {cols} × {rows}</text>')

    # ---------- info pane --------------------------------------------
    ix = PAD + ART_W + GAP
    o.append(f'<rect x="{ix}" y="{BAR}" width="{INFO_W}" height="{pane_h:.1f}" '
             f'rx="14" fill="{t["sub"]}" stroke="{t["line"]}"/>')
    tx = ix + PANE_PAD
    tw = INFO_W - PANE_PAD * 2
    o.append(f'<g font-family="{MONO}" font-size="{HEAD_FS}" letter-spacing="2.4">')
    o.append(f'<text x="{tx}" y="{BAR + PANE_PAD + 10}" fill="{t["cyan"]}">'
             f'SYSTEM.INFO <tspan fill="{t["dim"]}">/ STUDENT.BUILDER</tspan></text>')
    o.append('</g>')
    o.append(f'<line x1="{tx}" y1="{BAR + PANE_PAD + 26}" x2="{tx + tw}" '
             f'y2="{BAR + PANE_PAD + 26}" stroke="{t["line"]}"/>')

    body, y, n = [], BAR + PANE_PAD + 70, 0
    n_rows = len(IDENTITY) + sum(len(e) for _, e in SECTIONS)
    step = (pane_h - PANE_PAD * 2 - 72) / (n_rows + 1.5 + len(SECTIONS) * 1.5 + .6)   # the rows fill the pane, no hole below

    def reveal(markup):
        nonlocal n
        # Kept as a wrapper so the call sites below stay untouched, but the rows
        # no longer fade in. They used to stagger over ~6.6s, which meant a
        # scroll-back rebuilt the whole info panel line by line in front of you.
        n += 1
        return f'<g>{markup}</g>'

    body.append(reveal(
        f'<text x="{tx}" y="{y:.0f}" fill="{t["violet"]}" font-weight="600">'
        f'{esc(HANDLE)}<tspan fill="{t["mute"]}">@</tspan>'
        f'<tspan fill="{t["cyan"]}">github</tspan></text>'))
    y += step * 1.5

    for k, v in IDENTITY:
        body.append(reveal(leader_row(tx, y, tw, k, v, t, INFO_FS)))
        y += step

    for title, entries in SECTIONS:
        y += step * 0.55
        lw = len(title) * HEAD_FS * ADVANCE + 10
        body.append(reveal(
            f'<text x="{tx}" y="{y:.0f}" fill="{t["emerald"]}" '
            f'font-size="{HEAD_FS}" letter-spacing="2.2">{esc(title)}</text>'
            f'<line x1="{tx + lw:.0f}" y1="{y - 5:.0f}" x2="{tx + tw}" '
            f'y2="{y - 5:.0f}" stroke="{t["line2"]}"/>'))
        y += step * 0.95
        for k, v in entries:
            body.append(reveal(leader_row(tx, y, tw, k, v, t, INFO_FS)))
            y += step

    y += step * 0.6
    body.append(reveal(
        f'<text x="{tx}" y="{y:.0f}" fill="{t["dim"]}">signal.locked &gt; '
        f'<tspan fill="{t["cyan"]}">{esc(LOCK)}</tspan></text>'))

    o.append(f'<g font-family="{MONO}" font-size="{INFO_FS}">')
    o.extend(body)
    o.append('</g>')

    # ---------- chips + footer ---------------------------------------
    cx = PAD
    o.append(f'<g font-family="{MONO}" font-size="{HEAD_FS}" letter-spacing="2">')
    for i, label in enumerate(CHIPS):
        cwid = len(label) * (HEAD_FS * ADVANCE + 2) + 36
        solid = i == len(CHIPS) - 1
        o.append(f'<rect x="{cx:.0f}" y="{chips_y:.0f}" width="{cwid:.0f}" height="40" '
                 f'rx="9" fill="{t["cyan"] if solid else "none"}" '
                 f'stroke="{t["line2"]}"/>')
        o.append(f'<text x="{cx + cwid/2:.0f}" y="{chips_y + 27:.0f}" '
                 f'text-anchor="middle" fill="{t["ground"] if solid else t["mute"]}">'
                 f'{esc(label)}</text>')
        cx += cwid + 10
    o.append(f'<text x="{W - PAD - 4:.0f}" y="{chips_y + 27:.0f}" text-anchor="end" '
             f'fill="{t["dim"]}" font-size="{HEAD_FS - 1}" letter-spacing="2">'
             f'{esc(FOOTER)}</text>')
    o.append('</g>')

    head = (f'<svg xmlns="http://www.w3.org/2000/svg" '
            f'xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H:.0f}" '
            f'width="{W}" height="{H:.0f}" role="img" '
            f'aria-label="Profile card for {esc(USERNAME)}">')
    return head + "".join(o) + "</svg>"


if __name__ == "__main__":
    lines = (ROOT / "data" / "portrait.txt").read_text().split("\n")
    lines = [l.ljust(240) for l in lines if len(l)]
    for theme in THEMES:
        p = ROOT / f"card-{theme}.svg"
        p.write_text(build(lines, theme))
        print(f"{p.name}  {len(lines[0])}x{len(lines)}  {p.stat().st_size/1024:.0f} KB")
