"""Builds assets/hero.png — three app windows on the brand background.

Run: python tools/hero.py
Screenshots come from tools/source via assets/projects; the composite is a
raster because GitHub's image proxy will not resolve relative references from
inside an SVG.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

W, H = 1600, 420
RADIUS, BORDER = 20, "#1b2740"


def cover(img: Image.Image, size: tuple[int, int]) -> Image.Image:
    tw, th = size
    scale = max(tw / img.width, th / img.height)
    resized = img.resize((max(1, round(img.width * scale)), max(1, round(img.height * scale))), Image.LANCZOS)
    left = (resized.width - tw) // 2
    top = (resized.height - th) // 2
    return resized.crop((left, top, left + tw, top + th))


def rounded(img: Image.Image, radius: int) -> Image.Image:
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, img.width - 1, img.height - 1], radius=radius, fill=255)
    out = img.convert("RGBA")
    out.putalpha(mask)
    return out


def card(canvas: Image.Image, src: Path, box: tuple[int, int, int, int], radius: int = RADIUS) -> None:
    x, y, w, h = box
    shot = rounded(cover(Image.open(src), (w, h)), radius)

    shadow = Image.new("RGBA", (w + 80, h + 80), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle([40, 40, w + 40, h + 40], radius=radius, fill=(0, 0, 0, 210))
    shadow = shadow.filter(ImageFilter.GaussianBlur(26))
    canvas.alpha_composite(shadow, (x - 40, y - 26))

    canvas.alpha_composite(shot, (x, y))
    ImageDraw.Draw(canvas).rounded_rectangle([x, y, x + w - 1, y + h - 1], radius=radius,
                                             outline=BORDER, width=2)


def main() -> None:
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))

    # background: vertical gradient + faint grid, same language as the banner
    grad = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(grad)
    for y in range(H):
        t = y / (H - 1)
        r = round(10 - 5 * t)
        g = round(18 - 11 * t)
        b = round(32 - 19 * t)
        d.line([(0, y), (W, y)], fill=(r, g, b, 255))
    canvas.alpha_composite(grad)

    grid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grid)
    for x in range(0, W, 40):
        gd.line([(x, 0), (x, H)], fill=(255, 255, 255, 7))
    for y in range(0, H, 40):
        gd.line([(0, y), (W, y)], fill=(255, 255, 255, 7))
    canvas.alpha_composite(grid)

    card(canvas, ASSETS / "projects" / "factooooo.webp", (20, 96, 440, 248))
    card(canvas, ASSETS / "projects" / "yazh.webp", (1140, 96, 440, 248))
    card(canvas, ASSETS / "projects" / "cachyos.webp", (480, 30, 640, 360), radius=24)

    out = ASSETS / "hero-row.png"
    canvas.save(out, "PNG", optimize=True)
    print("  assets/hero.png", out.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
