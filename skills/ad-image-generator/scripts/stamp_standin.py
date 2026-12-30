"""Stamp a visible STAND-IN label on an image that uses a generated stand-in.

Use it on drafts and exports whose product, proof photo, or person is a stand-in until the
real file replaces it, so no one mistakes the image for launch-ready work.

Usage:
  python stamp_standin.py IN.png [OUT.png] [--text "STAND-IN"] [--corner top-left|top-right|bottom-left|bottom-right]

Without OUT.png the input is overwritten.
"""

import argparse

from PIL import Image, ImageDraw, ImageFont


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("src")
    ap.add_argument("out", nargs="?")
    ap.add_argument("--text", default="STAND-IN")
    ap.add_argument("--corner", default="top-left",
                    choices=["top-left", "top-right", "bottom-left", "bottom-right"])
    a = ap.parse_args()

    im = Image.open(a.src).convert("RGB")
    size = max(16, im.width // 28)
    try:
        font = ImageFont.truetype("arialbd.ttf", size)
    except OSError:
        try:
            font = ImageFont.truetype("DejaVuSans-Bold.ttf", size)
        except OSError:
            font = ImageFont.load_default()
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = d.textbbox((0, 0), a.text, font=font)
    pad = size // 2
    w, h = x1 - x0 + 2 * pad, y1 - y0 + 2 * pad
    margin = size
    x = margin if "left" in a.corner else im.width - w - margin
    y = margin if "top" in a.corner else im.height - h - margin
    d.rectangle((x, y, x + w, y + h), fill=(220, 30, 30))
    d.text((x + pad - x0, y + pad - y0), a.text, fill=(255, 255, 255), font=font)
    im.save(a.out or a.src)
    print(f"stamped {a.out or a.src}")


if __name__ == "__main__":
    main()
