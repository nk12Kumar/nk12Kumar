"""Generate every SVG asset used by the profile README.

Run:  python tools/gen_assets.py
Outputs into assets/ (banner, link chips, product logos, tech strips)
and optimises the project screenshots into assets/projects/*.webp.
"""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "panel": "#161b22",
        "text": "#e6edf3",
        "muted": "#8b949e",
        "line": "#30363d",
        "accent": "#f0a04b",
        "accent2": "#58a6ff",
        "grid": "#30363d",
    },
    "light": {
        "bg": "#ffffff",
        "panel": "#f6f8fa",
        "text": "#1f2328",
        "muted": "#59636e",
        "line": "#d1d9e0",
        "accent": "#b45309",
        "accent2": "#0969da",
        "grid": "#d1d9e0",
    },
}


def esc(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def write(path: Path, body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding="utf-8")
    print(f"  {path.relative_to(ROOT)}  {len(body)} bytes")


# --------------------------------------------------------------------------
# Company mark: a coffee bean whose crease is a lightning bolt.
# Drawn in a 24x24 box so it can be dropped into any frame.
# --------------------------------------------------------------------------

BRAND = "#ff6b2c"

K_MARK = """
  <g stroke-width="2.3" stroke-linejoin="miter" fill="none">
    <path d="M7.4 4.4v5.6M7.4 13.9v5.7" stroke="{c}"/>
    <path d="M17.8 4.4 9.1 12" stroke="{c}"/>
    <path d="M9.1 12l8.7 7.6" stroke="{a}"/>
  </g>
"""


def mark(color: str, accent: str = BRAND) -> str:
    return K_MARK.format(c=color, a=accent)


# --------------------------------------------------------------------------
# Banner
# --------------------------------------------------------------------------

def banner(theme: str) -> str:
    t = THEMES[theme]
    w, h = 1200, 264
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"
     aria-label="Neeraj Kumar Neelamegam — founder of KRIVEN. Desktop software for factory floors, music rooms and messy desks.">
  <defs>
    <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M28 0H0V28" fill="none" stroke="{t['grid']}" stroke-width="1"/>
    </pattern>
    <linearGradient id="badge" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#243244"/><stop offset="1" stop-color="#080b10"/>
    </linearGradient>
  </defs>

  <rect width="{w}" height="{h}" fill="{t['bg']}"/>
  <rect width="{w}" height="{h}" fill="url(#grid)" opacity="{0.07 if theme == 'dark' else 0.22}"/>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" fill="none" stroke="{t['line']}" opacity="0.7"/>

  <!-- company mark -->
  <rect x="64" y="84" width="96" height="96" rx="26" fill="url(#badge)" stroke="{t['line']}"/>
  <rect x="64" y="84" width="96" height="96" rx="26" fill="none" stroke="{BRAND}" stroke-opacity="0.45"/>
  <g transform="translate(64 84) scale(4)">{mark(t['accent'])}</g>

  <!-- wordmark -->
  <text x="180" y="124" font-family="{SANS}" font-size="40" font-weight="700" fill="{t['text']}" letter-spacing="-0.5">Neeraj Kumar Neelamegam</text>

  <text x="180" y="157" font-family="{SANS}" font-size="17" fill="{t['muted']}">
    <tspan fill="{BRAND}" font-weight="700" letter-spacing="0.6">KRIVEN</tspan><tspan> · a one-person software studio in Düsseldorf</tspan>
  </text>

  <text x="180" y="192" font-family="{SANS}" font-size="16" fill="{t['text']}" opacity="0.85">desktop software for factory floors, music rooms and messy desks</text>

  <!-- workshop panel: three LEDs, like a machine faceplate -->
  <g transform="translate(936 84)">
    <rect x="0" y="0" width="200" height="96" rx="12" fill="{t['panel']}" stroke="{t['line']}"/>
    <text x="18" y="26" font-family="{MONO}" font-size="10.5" fill="{t['muted']}" letter-spacing="1.4">WORKSHOP</text>
    <text x="182" y="26" text-anchor="end" font-family="{MONO}" font-size="11" fill="{t['accent2']}" letter-spacing="1.4">ONLINE</text>
    <circle cx="24" cy="48" r="5" fill="#3fb950"/>
    <circle cx="48" cy="48" r="5" fill="{BRAND}">
      <animate attributeName="opacity" values="1;0.25;1" dur="2.6s" repeatCount="indefinite"/>
    </circle>
    <circle cx="72" cy="48" r="5" fill="{t['muted']}" opacity="0.45"/>
    <text x="18" y="78" font-family="{MONO}" font-size="10.5" fill="{t['muted']}" letter-spacing="0.8">one human · many .exes</text>
  </g>
</svg>
"""


# --------------------------------------------------------------------------
# Link chips
# --------------------------------------------------------------------------

CHIP_ICONS = {
    "linkedin": '<path d="M4.5 9.5V19M4.5 5.6v.2" stroke-width="2.2"/><path d="M10 19v-5.2c0-2 1.3-3.4 3.2-3.4 1.9 0 3.3 1.4 3.3 3.5V19"/>',
    "download": '<path d="M12 4v10m0 0 3.6-3.6M12 14l-3.6-3.6"/><path d="M5 18.5h14"/>',
    "mail": '<rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="m4.4 7.2 6.3 5.1a2 2 0 0 0 2.6 0l6.3-5.1"/>',
    "globe": '<circle cx="12" cy="12" r="8.2"/><path d="M3.8 12h16.4M12 3.8c2.4 2.4 2.4 13.9 0 16.4M12 3.8c-2.4 2.4-2.4 13.9 0 16.4"/>',
}


def chip(theme: str, icon: str, label: str, height: int = 40) -> str:
    t = THEMES[theme]
    font = 14.5
    pad_l, pad_r, gap, icon_box = 14, 16, 9, 18
    width = pad_l + icon_box + gap + len(label) * font * 0.585 + pad_r + 4
    width = round(width)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{esc(label)}">
  <rect x="0.75" y="0.75" width="{width - 1.5}" height="{height - 1.5}" rx="10" fill="{t['panel']}" stroke="{t['line']}"/>
  <g transform="translate({pad_l} {height/2 - 9}) scale(0.75)" fill="none" stroke="{t['text']}">{CHIP_ICONS[icon]}</g>
  <text x="{pad_l + icon_box + gap}" y="{height/2 + 5.3}" font-family="{SANS}" font-size="{font}" fill="{t['text']}">{esc(label)}</text>
</svg>
"""


# --------------------------------------------------------------------------
# Product logos (24x24 pictograms inside the shared frame)
# --------------------------------------------------------------------------

LETTERS = {
    "factooooo": "F",
    "driftbusters": "D",
    "enna-ragam": "E",
    "yazh": "Y",
    "cachyos": "C",
    "kisukisu": "K",
    "lilt": "L",
    "dual-boot": "S",
}

LOGOS = {
    "factooooo": ("#3b82f6", "#1e3a8a"),
    "driftbusters": ("#8b5cf6", "#4c1d95"),
    "enna-ragam": ("#f59e0b", "#92400e"),
    "yazh": ("#10b981", "#065f46"),
    "cachyos": ("#06b6d4", "#155e75"),
    "kisukisu": ("#ec4899", "#831843"),
    "lilt": ("#f97316", "#9a3412"),
    "dual-boot": ("#94a3b8", "#334155"),
}


def logo_square(size: int, letter: str, cid: str, stops) -> str:
    """Rounded-square app icon with a bold monogram."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24" role="img" aria-label="{esc(letter)}">
  <defs>
    <linearGradient id="{cid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{stops[0]}"/><stop offset="1" stop-color="{stops[1]}"/>
    </linearGradient>
  </defs>
  <rect width="24" height="24" rx="6" fill="url(#{cid})"/>
  <rect width="24" height="11" rx="6" fill="#ffffff" opacity="0.12"/>
  <text x="12" y="17.2" text-anchor="middle" font-family="{SANS}" font-size="14.5" font-weight="800"
        letter-spacing="-0.6" fill="#ffffff">{letter}</text>
</svg>
"""


# --------------------------------------------------------------------------
# Tech strips: rows of pills
# --------------------------------------------------------------------------

def tech_strip(theme: str, items: list[str], height: int = 34) -> str:
    t = THEMES[theme]
    size, padx, gapx, h = 13.5, 13, 8, 26
    x = 0
    parts = []
    for item in items:
        w = round(padx * 2 + len(item) * size * 0.55)
        parts.append(
            f'<rect x="{x}" y="0" width="{w}" height="{h}" rx="13" fill="{t["panel"]}" stroke="{t["line"]}"/>'
            f'<text x="{x + w/2}" y="{h/2 + 4.7}" text-anchor="middle" font-family="{MONO}" '
            f'font-size="{size}" fill="{t["text"]}">{esc(item)}</text>'
        )
        x += w + gapx
    total = x - gapx
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{total}" height="{height}" viewBox="0 0 {total} {h}" role="img" aria-label="{esc(', '.join(items))}">
  {''.join(parts)}
</svg>
"""


# --------------------------------------------------------------------------
# Workshop panel used in the README body (fun, still readable)
# --------------------------------------------------------------------------

def workshop(theme: str) -> str:
    t = THEMES[theme]
    rows = [
        ("build", "#3fb950", "portable exe, no installer"),
        ("tests", "#3fb950", "green, or it does not ship"),
        ("coffee", t["accent"], "third cup, still counting"),
    ]
    w, h = 620, 132
    line = []
    for i, (name, color, note) in enumerate(rows):
        y = 26 + i * 34
        blink = (
            f'<animate attributeName="opacity" values="1;0.2;1" dur="3.2s" repeatCount="indefinite"/>'
            if name == "coffee" else ""
        )
        line.append(
            f'<circle cx="26" cy="{y - 4}" r="5" fill="{color}">{blink}</circle>'
            f'<text x="44" y="{y}" font-family="{MONO}" font-size="12.5" fill="{t["muted"]}" letter-spacing="0.6">{name}</text>'
            f'<text x="140" y="{y}" font-family="{SANS}" font-size="13.5" fill="{t["text"]}">{esc(note)}</text>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Workshop status: build green, tests green, coffee ongoing">
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="14" fill="{t['panel']}" stroke="{t['line']}"/>
  <text x="26" y="18" font-family="{MONO}" font-size="10" fill="{t['muted']}" letter-spacing="1.6"></text>
  {''.join(line)}
</svg>
"""


def main() -> None:
    for theme in ("dark", "light"):
        write(ASSETS / f"kriven-banner-{theme}.svg", banner(theme))
        write(ASSETS / f"workshop-{theme}.svg", workshop(theme))

        chips = {
            "linkedin": "LinkedIn",
            "factooooo": "Factooooo — downloads",
            "mail": "nkneeraj12@gmail.com",
        }
        for slug, label in chips.items():
            icon = "download" if slug == "factooooo" else slug
            write(ASSETS / "links" / f"{slug}-{theme}.svg", chip(theme, icon, label))

        strips = {
            "languages": ["TypeScript", "Python", "Rust", "SQL", "C++", "Bash"],
            "frontend": ["React", "Vite", "Tailwind", "Svelte"],
            "desktop": ["Electron", "Tauri", "PySide6", "WSL", "PowerShell"],
            "plumbing": ["Node.js", "Express", "SQLite", "GitHub Actions", "Git"],
        }
        for name, items in strips.items():
            write(ASSETS / "tech" / f"{name}-{theme}.svg", tech_strip(theme, items))

    for slug, (a, b) in LOGOS.items():
        write(ASSETS / "logos" / f"{slug}.svg", logo_square(26, LETTERS[slug], f"g-{slug}", (a, b)))

    # company mark, standalone (used for the org avatar and anywhere a single
    # tile is needed)
    company = f"""<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 24 24" role="img" aria-label="KRIVEN">
  <defs>
    <linearGradient id="c" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#243244"/><stop offset="1" stop-color="#080b10"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="23" height="23" rx="5.2" fill="url(#c)" stroke="{BRAND}" stroke-opacity="0.5"/>
  {mark("#f8fafc")}
</svg>
"""
    write(ASSETS / "kriven.svg", company)

    # project screenshots: keep them light enough to load fast
    try:
        from PIL import Image
    except ImportError:
        print("  pillow missing, skipping screenshot conversion")
        return
    out = ASSETS / "projects"
    out.mkdir(parents=True, exist_ok=True)
    for src, name in (
        ("tile-factooooo.png", "factooooo"),
        ("tile-driftbusters.png", "driftbusters"),
        ("tile-yazh.png", "yazh"),
        ("tile-cachyos.png", "cachyos"),
    ):
        img = Image.open(ROOT / "tools" / "source" / src).convert("RGB")
        ratio = 1100 / img.width
        if ratio < 1:
            img = img.resize((1100, round(img.height * ratio)), Image.LANCZOS)
        dest = out / f"{name}.webp"
        img.save(dest, "WEBP", quality=82, method=6)
        print(f"  {dest.relative_to(ROOT)}  {dest.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
