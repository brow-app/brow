#!/usr/bin/env python3
# Copyright 2026 brow authors. Licensed under GPL-3.0.
"""Makes brow's logo images (the eyebrow arc) in the sizes and colours of
Helium's, which they replace (see brow_resources.txt). Run once after changing
the logo; the images are kept in the repository."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / 'branding'
ICON = HERE / 'legacy.png'          # the app icon, 1024 x 1024
GREY = (60, 64, 67, 255)            # Helium's grey for favicons / mono logo

# The eyebrow: a cubic curve, in a unit square (matches the app icon).
P = [(0.0, 1.0), (0.2, 0.42), (0.64, 0.3), (1.0, 0.66)]
THICK = 0.15                        # stroke, as a share of the arc's width


def bezier(t):
    a, b, c, d = P
    u = 1 - t
    return (u**3 * a[0] + 3 * u * u * t * b[0] + 3 * u * t * t * c[0] + t**3 * d[0],
            u**3 * a[1] + 3 * u * u * t * b[1] + 3 * u * t * t * c[1] + t**3 * d[1])


def arc(size, colour, box_fill=0.84, scale=8):
    """The arc alone, centred, on a transparent square."""
    big = size * scale
    img = Image.new('RGBA', (big, big), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    width = big * box_fill
    pts = [bezier(i / 200) for i in range(201)]
    ys = [p[1] for p in pts]
    height = (max(ys) - min(ys)) * width
    ox = (big - width) / 2
    oy = (big - height) / 2 - min(ys) * width
    xy = [(ox + x * width, oy + y * width) for x, y in pts]
    w = THICK * width
    draw.line(xy, fill=colour, width=int(w), joint='curve')
    for x, y in (xy[0], xy[-1]):
        draw.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=colour)
    return img.resize((size, size), Image.LANCZOS)


def wordmark(height, colour):
    """Arc + 'brow', like Helium's 140 x 32 logo with its name."""
    scale = 8
    h = height * scale
    font = None
    for name in ('/System/Library/Fonts/SFNS.ttf',
                 '/System/Library/Fonts/HelveticaNeue.ttc'):
        try:
            font = ImageFont.truetype(name, int(h * 0.62))
            break
        except OSError:
            pass
    mark = arc(h, colour, box_fill=0.80, scale=1)
    canvas = Image.new('RGBA', (int(h * 140 / 32), h), (0, 0, 0, 0))
    canvas.alpha_composite(mark, (0, 0))
    draw = ImageDraw.Draw(canvas)
    draw.text((int(h * 1.12), h // 2), 'brow', font=font, fill=colour,
              anchor='lm')
    return canvas.resize((int(height * 140 / 32), height), Image.LANCZOS)


def name_logo(height, colour):
    """App icon + 'brow', like Chromium's 'product_logo_name_22' (97 x 22)."""
    scale = 8
    h = height * scale
    font = None
    for name in ('/System/Library/Fonts/SFNS.ttf',
                 '/System/Library/Fonts/HelveticaNeue.ttc'):
        try:
            font = ImageFont.truetype(name, int(h * 0.68))
            break
        except OSError:
            pass
    canvas = Image.new('RGBA', (int(h * 97 / 22), h), (0, 0, 0, 0))
    icon = Image.open(ICON).convert('RGBA').resize((h, h), Image.LANCZOS)
    canvas.alpha_composite(icon, (0, 0))
    ImageDraw.Draw(canvas).text((int(h * 1.18), h // 2), 'brow', font=font,
                                fill=colour, anchor='lm')
    return canvas.resize((int(height * 97 / 22), height), Image.LANCZOS)


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / 'product_icon').mkdir(exist_ok=True)
    icon = Image.open(ICON).convert('RGBA')
    for s in (16, 24, 32, 48, 64, 128, 256):
        icon.resize((s, s), Image.LANCZOS).save(OUT / 'product_icon' / f'{s}x{s}.png')
    arc(16, GREY).save(OUT / 'favicon_ntp_16.png')
    arc(32, GREY).save(OUT / 'favicon_ntp_32.png')
    arc(22, GREY).save(OUT / 'product_logo_22_mono.png')
    wordmark(32, (0, 0, 0, 255)).save(OUT / 'product_logo.png')
    wordmark(64, (0, 0, 0, 255)).save(OUT / 'product_logo_200.png')
    wordmark(32, (255, 255, 255, 255)).save(OUT / 'product_logo_white.png')
    wordmark(64, (255, 255, 255, 255)).save(OUT / 'product_logo_white_200.png')
    name_logo(22, GREY).save(OUT / 'product_logo_name_22.png')
    name_logo(44, GREY).save(OUT / 'product_logo_name_22_200.png')
    name_logo(22, (255, 255, 255, 255)).save(OUT / 'product_logo_name_22_white.png')
    name_logo(44, (255, 255, 255, 255)).save(OUT / 'product_logo_name_22_white_200.png')


if __name__ == '__main__':
    main()
