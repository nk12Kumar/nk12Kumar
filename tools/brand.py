"""KRIVEN brand kit: faceted K in an orbit, geometric wordmark, lockups, banner.

Run: python tools/brand.py
One set of coordinates drives the icon, the lockup and the banner, so the three
can never drift apart.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"

WHITE = "#ffffff"
SILVER = "#c8d2e1"
CYAN = "#00c6ff"
BLUE = "#0a9bff"
DEEP = "#0063e6"
NAVY = "#05070d"
TILE_BG = "#0b1424"

# ---------------------------------------------------------------------------
# The mark, on a 24x24 grid: stem, two faceted arms, orbital arc, signal dot.
# ---------------------------------------------------------------------------

W = 3.2                                  # stem / arm weight
STEM = "M7.4 3.2v17.6"
ARM_UP = "M17.9 3.2 9.4 12"
ARM_DN = "M9.4 12 17.9 20.8"

# Orbit: a full ellipse; the background-coloured halo hides the part that
# would cross the letter, which is what reads as "passing behind". The dot sits
# on the ellipse at parameter 20 degrees, upper right.
ORBIT_RX, ORBIT_RY, ORBIT_ROT = 10.3, 4.2, -28
DOT = (20.05, 6.45)

GRADCYAN = """<linearGradient id="grad-cy" gradientUnits="userSpaceOnUse" x1="2" y1="21" x2="21" y2="2">
  <stop offset="0" stop-color="{w}"/><stop offset="0.55" stop-color="#8fd8ff"/><stop offset="1" stop-color="{c}"/>
</linearGradient>""".format(w=WHITE, c=CYAN)

GRADDEEP = """<linearGradient id="grad-dp" gradientUnits="userSpaceOnUse" x1="9" y1="11" x2="19" y2="21">
  <stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{d}"/>
</linearGradient>""".format(c=CYAN, d=DEEP)

GRADSILVER = """<linearGradient id="grad-sv" gradientUnits="userSpaceOnUse" x1="0" y1="3" x2="0" y2="21">
  <stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="{s}"/>
</linearGradient>""".format(s=SILVER)

GRADGLOW = """<radialGradient id="grad-gl" gradientUnits="userSpaceOnUse" cx="16.6" cy="4.6" r="2.9">
  <stop offset="0" stop-color="#e9fcff" stop-opacity="0.95"/>
  <stop offset="0.45" stop-color="{c}" stop-opacity="0.55"/>
  <stop offset="1" stop-color="{c}" stop-opacity="0"/>
</radialGradient>""".format(c=CYAN)


def mark(halo: float = 2.4) -> str:
    """The letter, with the orbit masked out behind it.

    The earlier version hid the arc by painting a background-coloured stroke
    behind the K, which showed up as a flat patch against the tile gradient.
    A mask cuts the arc instead, so the tile keeps its gradient everywhere.
    """
    cut = (f'<g stroke="#000" stroke-width="{W + halo:.2f}" stroke-linecap="butt" fill="none">'
           f'<path d="{STEM}"/><path d="{ARM_UP}"/><path d="{ARM_DN}"/></g>') if halo else ""
    return f"""
<defs>
  <mask id="orbit-cut" maskUnits="userSpaceOnUse" x="0" y="0" width="24" height="24">
    <rect x="0" y="0" width="24" height="24" fill="#fff"/>
    {cut}
  </mask>
</defs>
<ellipse cx="12" cy="12" rx="{ORBIT_RX}" ry="{ORBIT_RY}" transform="rotate({ORBIT_ROT} 12 12)"
         fill="none" stroke="url(#grad-cy)" stroke-width="0.78" mask="url(#orbit-cut)"/>
<g stroke-width="{W}" stroke-linecap="butt" stroke-linejoin="miter" fill="none">
  <path d="{STEM}" stroke="url(#grad-sv)"/>
  <path d="{ARM_UP}" stroke="url(#grad-cy)"/>
  <path d="{ARM_DN}" stroke="url(#grad-dp)"/>
</g>
<circle cx="{DOT[0]}" cy="{DOT[1]}" r="2.4" fill="url(#grad-gl)"/>
<circle cx="{DOT[0]}" cy="{DOT[1]}" r="0.78" fill="#e9fcff"/>
"""


# ---------------------------------------------------------------------------
# Wordmark: geometric caps, cap height 100, baseline y=100, even 26-unit gaps.
# ---------------------------------------------------------------------------

CAP = 100.0
STROKE = 23.0

# Letters are written with their x offset baked into the numbers: nested
# translate() groups rendered inconsistently, absolute paths never do.
OFFSETS = [("K", 0.0), ("R", 121.0), ("I", 230.0), ("V", 279.0), ("E", 395.0), ("N", 466.0)]
WORDMARK_W = 554.0


def _k(x: float) -> str:
    return (f'<path d="M{x + 11.5:.1f} 0v100"/>'
            f'<path d="M{x + 95:.1f} 0L{x + 23:.1f} 50L{x + 95:.1f} 100"/>')


def _r(x: float) -> str:
    return (f'<path d="M{x + 11.5:.1f} 0v100"/>'
            f'<path d="M{x:.1f} 0h38a28 28 0 0 1 28 28v14a28 28 0 0 1-28 28h-38"/>'
            f'<path d="M{x + 43:.1f} 70L{x + 83:.1f} 100"/>')


def _i(x: float) -> str:
    return f'<path d="M{x + 11.5:.1f} 0v100"/>'


def _v(x: float) -> str:
    return f'<path d="M{x:.1f} 0L{x + 45:.1f} 100L{x + 90:.1f} 0"/>'


def _n(x: float) -> str:
    return f'<path d="M{x + 11.5:.1f} 100V0L{x + 76.5:.1f} 100V0"/>'


def _e(x: float, accent: str) -> str:
    return (f'<g fill="{accent}" stroke="none">'
            f'<rect x="{x:.1f}" y="0" width="7" height="100"/>'
            f'<rect x="{x:.1f}" y="0" width="53" height="23"/>'
            f'<rect x="{x:.1f}" y="38.5" width="41" height="23"/>'
            f'<rect x="{x:.1f}" y="77" width="53" height="23"/></g>')


def wordmark(x0: float, y0: float, cap: float, ink: str, accent: str) -> str:
    s = cap / CAP
    body = []
    for name, ox in OFFSETS:
        x = ox
        if name == "E":
            body.append(_e(x, accent))
        else:
            body.append({"K": _k, "R": _r, "I": _i, "V": _v, "N": _n}[name](x))
    return (f'<g transform="translate({x0} {y0}) scale({s:.4f})" stroke="{ink}" '
            f'stroke-width="{STROKE}" stroke-linecap="butt" stroke-linejoin="miter" fill="none">'
            f'{"".join(body)}</g>')


def tagline(x: float, y: float, size: float, ink: str, accent: str, text: str,
            width: float | None = None) -> str:
    """Bullet-separated caps. When `width` is given the line is forced to that
    measure with lengthAdjust, so it always locks to the wordmark instead of
    guessing at a tracking value."""
    parts = [p.strip() for p in text.split("•")]
    spans = []
    for i, part in enumerate(parts):
        if i:
            spans.append(f'<tspan dx="{size * 0.85:.2f}" fill="{accent}">•</tspan>')
            spans.append(f'<tspan dx="{size * 0.85:.2f}" fill="{ink}">{part}</tspan>')
        else:
            spans.append(f'<tspan fill="{ink}">{part}</tspan>')
    length = (f' textLength="{width:.1f}" lengthAdjust="spacing"' if width else "")
    return (f'<text x="{x}" y="{y}" font-family="{SANS}" font-size="{size:.2f}"{length} '
            f'letter-spacing="{size * 0.06:.2f}">{"".join(spans)}</text>')


# ---------------------------------------------------------------------------
# Pieces
# ---------------------------------------------------------------------------

def defs() -> str:
    return (
        f"<defs>{GRADSILVER}{GRADCYAN}{GRADDEEP}{GRADGLOW}"
        '<linearGradient id="tile" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#16233c"/><stop offset="1" stop-color="#05070f"/>'
        "</linearGradient></defs>"
    )


def icon_block(x: float, y: float, size: float) -> str:
    pad = size * 0.1
    return (f'<rect x="{x + 0.4:.1f}" y="{y + 0.4:.1f}" width="{size - 0.8:.1f}" '
            f'height="{size - 0.8:.1f}" rx="{size * 0.22:.1f}" fill="url(#tile)" '
            f'stroke="{BLUE}" stroke-opacity="0.5"/>'
            f'<g transform="translate({x + pad:.1f} {y + pad:.1f}) scale({size * 0.8 / 24:.3f})">'
            f'{mark(halo=2.6)}</g>')


def icon(size: int, radius: float = 5.2) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24" role="img" aria-label="KRIVEN">
  {defs()}
  <rect x="0.35" y="0.35" width="23.3" height="23.3" rx="{radius}" fill="url(#tile)" stroke="{BLUE}" stroke-opacity="0.55"/>
  {mark(halo=2.4)}
</svg>
"""


def icon_small(size: int = 32) -> str:
    """Favicon / tray variant: no orbit, no gradients, heavier K. The full mark
    turns to mush below 24px; this one survives."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24" role="img" aria-label="KRIVEN">
  <rect x="0.5" y="0.5" width="23" height="23" rx="5.4" fill="#0b1424" stroke="{BLUE}" stroke-width="1" stroke-opacity="0.7"/>
  <g stroke="#ffffff" stroke-width="4" stroke-linecap="butt" stroke-linejoin="miter" fill="none">
    <path d="M7.4 3.6v16.8"/><path d="M17.4 3.6 10 12l7.4 8.4"/>
  </g>
</svg>
"""


def lockup(theme: str, width: int = 1200) -> str:
    dark = theme == "dark"
    bg = NAVY if dark else "#ffffff"
    ink = "#ffffff" if dark else "#0b1220"
    muted = "#8b9bb4" if dark else "#59636e"
    h, icon_y, icon_size, cap, text_x = 260, 48, 108, 66, 204
    cap_top = icon_y + (icon_size - cap) / 2
    wm_w = WORDMARK_W * cap / CAP
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{h}" viewBox="0 0 {width} {h}" role="img"
     aria-label="KRIVEN — automation, innovation, intelligence">
  {defs()}
  <rect width="{width}" height="{h}" fill="{bg}"/>
  {icon_block(56, icon_y, icon_size)}
  {wordmark(text_x, cap_top, cap, ink, BLUE)}
  {tagline(text_x, cap_top + cap + 34, 12.4, muted, BLUE, "AUTOMATION • INNOVATION • INTELLIGENCE", width=wm_w)}
</svg>
"""


def banner(theme: str) -> str:
    dark = theme == "dark"
    bg = NAVY if dark else "#ffffff"
    ink = "#ffffff" if dark else "#0b1220"
    muted = "#8fa0b8" if dark else "#59636e"
    line = "#1c2740" if dark else "#d1d9e0"
    panel = "#0b1220" if dark else "#f6f8fa"
    w, h = 1200, 264

    icon_x, icon_y, icon_size = 56, 55, 108
    cap, text_x, cap_top = 62, 204, 78          # wordmark baseline lands on 140
    wm_w = WORDMARK_W * cap / CAP                # 343
    panel_x, panel_y, panel_w, panel_h = 936, 61, 200, 96

    blink = '<animate attributeName="opacity" values="1;0.25;1" dur="2.6s" repeatCount="indefinite"/>'
    led = lambda cx, color, extra="": f'<circle cx="{cx}" cy="48" r="5" fill="{color}">{extra}</circle>'

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"
     aria-label="KRIVEN — automation, innovation, intelligence. Neeraj Kumar Neelamegam, founder, Düsseldorf.">
  {defs()}
  <defs>
    <pattern id="grid" width="30" height="30" patternUnits="userSpaceOnUse">
      <path d="M30 0H0V30" fill="none" stroke="{line}" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="{w}" height="{h}" fill="{bg}"/>
  <rect width="{w}" height="{h}" fill="url(#grid)" opacity="{0.3 if dark else 0.45}"/>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" fill="none" stroke="{line}"/>

  {icon_block(icon_x, icon_y, icon_size)}

  {wordmark(text_x, cap_top, cap, ink, BLUE)}
  {tagline(text_x, 170, 12.6, muted, BLUE, "AUTOMATION • INNOVATION • INTELLIGENCE", width=wm_w)}

  <rect x="{text_x}" y="192" width="{wm_w:.1f}" height="1" fill="{muted}" opacity="0.35"/>
  <text x="{text_x}" y="214" font-family="{SANS}" font-size="12.5" fill="{muted}">
    Neeraj Kumar Neelamegam <tspan fill="{muted}" opacity="0.7">· founder · Düsseldorf</tspan>
  </text>

  <g transform="translate({panel_x} {panel_y})">
    <rect x="0" y="0" width="{panel_w}" height="{panel_h}" rx="12" fill="{panel}" stroke="{line}"/>
    <text x="18" y="26" font-family="{MONO}" font-size="10.5" fill="{muted}" letter-spacing="1.4">WORKSHOP</text>
    <text x="{panel_w - 18}" y="26" text-anchor="end" font-family="{MONO}" font-size="11" fill="#3fb950" letter-spacing="1.4">ONLINE</text>
    {led(24, "#3fb950")}
    {led(48, CYAN, blink)}
    {led(72, "#31527a")}
    <text x="18" y="78" font-family="{MONO}" font-size="10.5" fill="{muted}" letter-spacing="0.8">one human · many .exes</text>
  </g>
</svg>
"""


def avatar(size: int = 1024) -> str:
    """For GitHub's profile picture, which is cropped to a circle: full-bleed
    navy, a thin blue ring, and the mark pulled in so nothing important gets
    cut by the crop."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24" role="img" aria-label="KRIVEN">
  {defs()}
  <rect width="24" height="24" fill="#070c16"/>
  <circle cx="12" cy="12" r="11.5" fill="url(#tile)"/>
  <circle cx="12" cy="12" r="11.35" fill="none" stroke="{BLUE}" stroke-width="0.5" stroke-opacity="0.75"/>
  <g transform="translate(12 12) scale(0.86) translate(-12 -12)">{mark(halo=2.2)}</g>
</svg>
"""


def avatar_simple(size: int = 512) -> str:
    """Avatar for the sizes GitHub actually shows in lists: no orbit, heavier K."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24" role="img" aria-label="KRIVEN">
  {defs()}
  <rect width="24" height="24" fill="#070c16"/>
  <circle cx="12" cy="12" r="11.5" fill="url(#tile)"/>
  <circle cx="12" cy="12" r="11.3" fill="none" stroke="{BLUE}" stroke-width="0.6" stroke-opacity="0.8"/>
  <g stroke="#ffffff" stroke-width="3.4" stroke-linecap="butt" stroke-linejoin="miter" fill="none"
     transform="translate(12 12) scale(0.92) translate(-12 -12)">
    <path d="M7.6 3.4v17.2"/><path d="M17.6 3.4 10 12l7.6 8.6"/>
  </g>
</svg>
"""


def main() -> None:
    for name, body in (
        ("kriven-icon.svg", icon(512)),
        ("avatar.svg", avatar(512)),
        ("avatar-simple.svg", avatar_simple(512)),
        ("kriven-icon-small.svg", icon_small(64)),
        ("kriven-lockup-dark.svg", lockup("dark")),
        ("kriven-lockup-light.svg", lockup("light")),
        ("brand-header-dark.svg", banner("dark")),
        ("brand-header-light.svg", banner("light")),
    ):
        p = ASSETS / name
        p.write_text(body, encoding="utf-8")
        print(f"  {p.relative_to(ROOT)}  {len(body)} bytes")


if __name__ == "__main__":
    main()
