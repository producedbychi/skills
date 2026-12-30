"""Fit one final image to a placement by scaling, moving, and extending its plain background.

The final is scaled and placed on a canvas of the placement's size. Where it does not cover
the canvas, the background is extended from the image's own edges: the edge colour is
smoothed and carried outward, darkened gradually with distance, given surface texture or
grain, and feathered into the image. Nothing inside the picture is redrawn. Use it only
where the background beyond the moved image is plain (a wall, sky, paper, a dark ground).

Usage:
  python build_plate.py FINAL.png PLATE.png WIDTH HEIGHT --scale 1.06 --x -43 --y -150
      [--fade 0.85] [--texture X0,Y0,X1,Y1] [--mirror K]

  --scale    scale applied to the final before placing it
  --x, --y   position of the scaled final's top-left corner on the canvas (may be negative)
  --fade     brightness the extension fades to, 1.0 = no darkening (default 0.85)
  --texture  a plain patch of the scaled final whose surface grain is tiled over the
             extension; without it, fine noise is added instead
  --mirror   extend the left and right sides by mirroring a strip K pixels wide from the
             image edge; use it when a side runs through a surface such as a tabletop,
             and keep K narrow enough that the strip holds only plain surface
"""

import argparse

import numpy as np
from PIL import Image, ImageFilter

FEATHER = 80   # pixels over which the image blends into the extension
EDGE = 40      # rows or columns averaged at each image edge
SMOOTH = 120   # sigma, in pixels, for smoothing the edge colour along the edge
FADE_DIST = 160.0


def smooth1d(a, sigma):
    r = int(3 * sigma)
    k = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma) ** 2)
    k /= k.sum()
    ap = np.pad(a, [(r, r), (0, 0)], mode="reflect")
    return np.stack([np.convolve(ap[:, c], k, mode="valid") for c in range(a.shape[1])], axis=1)


def mirror_tile(strip, width):
    parts, total, flip = [], 0, True
    while total < width:
        parts.append(strip[:, ::-1] if flip else strip)
        total += strip.shape[1]
        flip = not flip
    return np.concatenate(parts, axis=1)[:, :width]


def build(final, cw, ch, scale, ox, oy, fade=0.85, texture=None, mirror=None):
    src = Image.open(final).convert("RGB")
    w, h = round(src.width * scale), round(src.height * scale)
    img = np.asarray(src.resize((w, h), Image.LANCZOS)).astype(np.float32)

    xs, ys = np.arange(cw) - ox, np.arange(ch) - oy
    xc, yc = np.clip(xs, 0, w - 1), np.clip(ys, 0, h - 1)

    top = smooth1d(img[:EDGE].mean(axis=0), SMOOTH)
    bottom = smooth1d(img[-EDGE:].mean(axis=0), SMOOTH)
    left = smooth1d(img[:, :EDGE].mean(axis=1), SMOOTH)
    right = smooth1d(img[:, -EDGE:].mean(axis=1), SMOOTH)

    fill = np.zeros((ch, cw, 3), np.float32)
    weight = np.zeros((ch, cw, 1), np.float32)
    for sel, colours in ((ys < 0, top), (ys >= h, bottom)):
        if sel.any():
            fill[sel] += colours[xc][None, :, :]
            weight[sel] += 1
    for sel, colours in ((xs < 0, left), (xs >= w, right)):
        if sel.any():
            fill[:, sel] += colours[yc][:, None, :]
            weight[:, sel] += 1
    inside = weight[:, :, 0] == 0
    fill[inside] = img[yc][:, xc][inside]
    weight[inside] = 1
    fill /= weight
    fill = np.asarray(Image.fromarray(np.clip(fill, 0, 255).astype(np.uint8))
                      .filter(ImageFilter.GaussianBlur(12))).astype(np.float32)

    gx = np.maximum(np.maximum(max(0, ox) - np.arange(cw), np.arange(cw) - (min(cw, ox + w) - 1)), 0)
    gy = np.maximum(np.maximum(max(0, oy) - np.arange(ch), np.arange(ch) - (min(ch, oy + h) - 1)), 0)
    dist = np.sqrt(gx[None, :] ** 2 + gy[:, None] ** 2)
    fill *= (1 - (1 - fade) * np.minimum(dist / FADE_DIST, 1.0))[:, :, None]

    if texture:
        x0, y0, x1, y1 = texture
        p = img[y0:y1, x0:x1]
        hp = p - np.asarray(Image.fromarray(p.astype(np.uint8))
                            .filter(ImageFilter.GaussianBlur(8))).astype(np.float32)
        tile = np.concatenate([hp, hp[::-1]], axis=0)
        tile = np.concatenate([tile, tile[:, ::-1]], axis=1)
        reps = (ch // tile.shape[0] + 1, cw // tile.shape[1] + 1, 1)
        fill += np.tile(tile, reps)[:ch, :cw]
    else:
        fill += np.random.default_rng(7).normal(0, 3.0, (ch, cw, 1)).astype(np.float32)

    ry0, ry1 = max(0, oy), min(ch, oy + h)
    if mirror:
        rows = img[ry0 - oy:ry1 - oy]
        if cw - (ox + w) > 0:
            pad = cw - (ox + w)
            g = np.linspace(1.0, fade, pad, dtype=np.float32)[None, :, None]
            fill[ry0:ry1, ox + w:] = mirror_tile(rows[:, w - mirror:], pad) * g
        if ox > 0:
            g = np.linspace(fade, 1.0, ox, dtype=np.float32)[None, :, None]
            fill[ry0:ry1, :ox] = mirror_tile(rows[:, :mirror][:, ::-1], ox)[:, ::-1] * g

    sharp = img[yc][:, xc]
    if mirror:
        if ox + w < cw:
            sharp[ry0:ry1, ox + w:] = fill[ry0:ry1, ox + w:]
        if ox > 0:
            sharp[ry0:ry1, :ox] = fill[ry0:ry1, :ox]

    ix0, iy0, ix1, iy1 = max(0, ox), max(0, oy), min(cw, ox + w), min(ch, oy + h)
    mask = np.zeros((ch, cw), np.float32)
    mask[iy0:iy1, ix0:ix1] = 1.0
    ramp = np.linspace(0.0, 1.0, FEATHER, dtype=np.float32)
    if mirror:
        mask[ry0:ry1, :] = 1.0
    else:
        if ox > 0:
            mask[:, ix0:ix0 + FEATHER] *= ramp[None, :]
        if ox + w < cw:
            mask[:, ix1 - FEATHER:ix1] *= ramp[::-1][None, :]
    if oy > 0:
        mask[iy0:iy0 + FEATHER, :] *= ramp[:, None]
    if oy + h < ch:
        mask[iy1 - FEATHER:iy1, :] *= ramp[::-1][:, None]

    m = mask[:, :, None]
    out = sharp * m + fill * (1 - m)
    return Image.fromarray(np.clip(out, 0, 255).round().astype(np.uint8))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("final")
    ap.add_argument("plate")
    ap.add_argument("width", type=int)
    ap.add_argument("height", type=int)
    ap.add_argument("--scale", type=float, default=1.0)
    ap.add_argument("--x", type=int, default=0)
    ap.add_argument("--y", type=int, default=0)
    ap.add_argument("--fade", type=float, default=0.85)
    ap.add_argument("--texture", type=lambda s: tuple(int(v) for v in s.split(",")))
    ap.add_argument("--mirror", type=int)
    a = ap.parse_args()
    plate = build(a.final, a.width, a.height, a.scale, a.x, a.y, a.fade, a.texture, a.mirror)
    plate.save(a.plate)
    print(f"{a.plate}: {a.width}x{a.height}, final scaled {a.scale} at ({a.x}, {a.y})")


if __name__ == "__main__":
    main()
