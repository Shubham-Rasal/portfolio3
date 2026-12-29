"""Make a dark-mode copy of every post illustration.

    python3 dark.py [slug ...]      # needs numpy, scipy, pillow

The covers are painted on white paper, which glares on a dark page.
Full scenes (those with an outline in edges/) stay whole, cut along their torn
edge. For the rest, the paper around the objects is cut away: objects stay
solid, washes of colour become see-through, and thin black lines turn cream so
they still show. Nothing is redrawn.
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
SRC = HERE.parent.parent / "src/content/blog/covers"
OUT = SRC / "dark"
CREAM = np.array([0.88, 0.82, 0.70])
# The tint of a full sheet of paper, dimmer than the light-mode white.
SHEET = np.array([0.90, 0.85, 0.755])
# Gaps inside an object where the page should show through (x, y in pixels).
HOLES = {
    "stop-fixing-the-codebase-fix-the-agent": [(764, 655)],
    "database-choice-for-toy-blockchain": [(1255, 437), (655, 418)],
    "devlog-1": [(858, 73)],
    "tigerbeetle-oltp-design": [(1029, 618), (927, 229)],
}
# Objects with a heavy drop shadow: only a darker outline (default 0.5) counts as
# their edge, or the shadow is kept as a pale rim.
SHADOWED = {
    "notes-on-rl-questions": 0.7,
    "devlog-1": 0.6,
    "devlog-4": 0.72,
    "web3compass-byos-experience": 0.75,
    "database-choice-for-toy-blockchain": 0.68,
    "stop-fixing-the-codebase-fix-the-agent": 0.62,
    "page-table-fine-tuning": 0.7,
}
# Rows that close off a shape left open at the bottom of the sheet (y, x from, x to).
SEALS = {"on-reasoning": (880, 600, 1010)}


def disk(r):
    y, x = np.ogrid[-r : r + 1, -r : r + 1]
    return x * x + y * y <= r * r


def smooth(x, lo, hi):
    t = np.clip((x - lo) / (hi - lo), 0, 1)
    return t * t * (3 - 2 * t)


def cut(path):
    rgb = np.asarray(Image.open(path).convert("RGB")).astype(float) / 255

    ink = 1 - rgb.min(-1)
    edge = HERE / "edges" / f"{path.stem}.png"
    if edge.exists():
        alpha = np.asarray(Image.open(edge).convert("L")).astype(float) / 255
        return save(path, rgb * SHEET, alpha)

    # Paint and pen outlines are walls. Paper is whatever the edge of the sheet
    # can reach without crossing one; a small closing seals gaps in an outline.
    edge_ink = SHADOWED.get(path.stem, 0.5)
    soft = 1 - nd.gaussian_filter(rgb, (1.2, 1.2, 0)).min(-1)
    walls = (soft > edge_ink) | (ink > edge_ink + 0.05)
    walls = nd.binary_closing(np.pad(walls, 12), disk(4))[12:-12, 12:-12]
    if path.stem in SEALS:
        y, x0, x1 = SEALS[path.stem]
        walls[y : y + 3, x0:x1] = True
    labels, _ = nd.label(np.pad(~walls, 1, constant_values=True))
    outside = {labels[0, 0]} | {labels[y + 1, x + 1] for x, y in HOLES.get(path.stem, [])} - {0}
    solid = ~np.isin(labels, list(outside))[1:-1, 1:-1]
    # Then let go of thin lines, which are drawn on the paper itself.
    body = nd.binary_opening(np.pad(solid, 12, mode="edge"), disk(5))[12:-12, 12:-12]
    solid &= nd.binary_dilation(body, disk(4))
    parts, _ = nd.label(solid)
    solid &= np.bincount(parts.ravel())[parts] >= 500
    paper = ~solid

    keep = smooth(nd.gaussian_filter(solid.astype(float), 1.0), 0.25, 0.75)

    # On paper: white becomes clear, colour stays, black turns cream.
    a = np.where(ink < 0.04, 0, ink)
    c = np.clip((rgb - (1 - a[..., None])) / np.maximum(a, 1e-3)[..., None], 0, 1)
    # Leave drop shadows dark: only lift lines, and anything well clear of an object.
    line = smooth(ink - nd.grey_opening(ink, footprint=disk(5)), 0.04, 0.16)
    near = nd.distance_transform_edt(paper) if solid.any() else np.full(ink.shape, 99.0)
    lift = np.maximum(line, smooth(near, 14, 60))[..., None]
    c = c + (1 - c.max(-1, keepdims=True)) * CREAM * lift

    alpha = keep + (1 - keep) * a
    color = (rgb * SHEET * keep[..., None] + c * (a * (1 - keep))[..., None]) / np.maximum(alpha, 1e-3)[..., None]
    return save(path, color, alpha)


def save(path, color, alpha):
    out = np.dstack([np.clip(color, 0, 1), alpha])
    OUT.mkdir(exist_ok=True)
    Image.fromarray((out * 255).round().astype("uint8"), "RGBA").save(OUT / path.name, quality=84, method=5)
    return path.stem, round(float(alpha.mean()), 2)


if __name__ == "__main__":
    files = [SRC / f"{s}.webp" for s in sys.argv[1:]] or sorted(SRC.glob("*.webp"))
    with ProcessPoolExecutor(6) as pool:
        for name, kept in pool.map(cut, files):
            print(f"{name}: {kept:.0%} covered")
