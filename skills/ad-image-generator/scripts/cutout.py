"""Cut the subject out of a final image, for type set behind it.

Writes a PNG the same size as the input, with the background transparent. Layer it
above the headline in the layout, over the untouched final, so the subject covers part
of the letters.

Usage:
  python cutout.py FINAL.png SUBJECT.png [--model birefnet-general-lite] [--feather 1.5] [--levels 40 120]

Needs the rembg package (pip install "rembg[cpu]"); the first run downloads the model.
Hair, smoke, steam, and glass cut out poorly, so give the type plan a subject with a
clean silhouette.
"""

import argparse

from PIL import Image, ImageFilter


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("final")
    ap.add_argument("subject")
    ap.add_argument("--model", default="birefnet-general-lite")
    ap.add_argument("--feather", type=float, default=1.5,
                    help="blur radius for the mask edge, in pixels")
    ap.add_argument("--levels", type=int, nargs=2, default=(40, 120), metavar=("LO", "HI"),
                    help="mask values at or below LO become clear, at or above HI solid")
    a = ap.parse_args()

    try:
        from rembg import new_session, remove
    except ImportError:
        raise SystemExit('rembg is not installed: pip install "rembg[cpu]"')

    src = Image.open(a.final).convert("RGB")
    mask = remove(src, session=new_session(a.model), only_mask=True).convert("L")
    # Soft masks leave fuzzy materials (wool, fabric, foliage) half transparent, so the
    # type shows through them. Push the mask toward solid inside and clear outside.
    lo, hi = a.levels
    mask = mask.point(lambda v: 0 if v <= lo else 255 if v >= hi else round((v - lo) * 255 / (hi - lo)))
    if a.feather:
        mask = mask.filter(ImageFilter.GaussianBlur(a.feather))
    out = src.convert("RGBA")
    out.putalpha(mask.convert("L"))
    out.save(a.subject)
    print(f"{a.subject}: {out.width}x{out.height}, model {a.model}")


if __name__ == "__main__":
    main()
