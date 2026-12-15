#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["trimesh", "numpy", "matplotlib"]
# ///
"""Lay the Cutebot Pro gripper set out on a bed, from this item's prints (stl/) and the
jaws item's (../gripper-jaws/stl/).

    uv run parts/cutebot-pro-gripper/src/plate.py

Writes stl/: cutebot_set.stl (everything for one gripper, with
the two gear arms the 2026-12-04 plate lacked), and the same set split over two
printers, cutebot_set_body.stl (frame, tab, post) and cutebot_set_arms.stl (gear
arms, paddle and can arms). Pictures go to views/<plate>_plate.png.
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import trimesh
from matplotlib.collections import PolyCollection

HERE = Path(__file__).resolve().parent.parent   # the item directory
GAP, BED = 6, 256
BODY = [("9 g frame", "9g_frame", "#e8c547"), ("Cutebot tab", "cutebot_tab", "#6f9be0"),
        ("Cutebot\ncaster post", "post_cutebot", "#f29a00")]
GEARS = [("DRIVEN\ngear arm", "9g_spline_arm", "#e05a4f"), ("IDLER\ngear arm", "idler_arm", "#e05a4f")]
JAWS = [("paddle arm\nleft", "../../gripper-jaws/stl/cube_left", "#7fb069"), ("paddle arm\nright", "../../gripper-jaws/stl/cube_right", "#7fb069"),
        ("can arm\nleft", "../../gripper-jaws/stl/can_left", "#c99ad0"), ("can arm\nright", "../../gripper-jaws/stl/can_right", "#c99ad0")]
PLATES = {"cutebot_set": (BODY + GEARS + JAWS, 200), "cutebot_set_body": (BODY, 130), "cutebot_set_arms": (GEARS + JAWS, 200)}


def build(name, parts, width):
    ms = []
    for n, f, c in parts:
        m = trimesh.load(HERE / "stl" / f"{f}.stl")
        m.apply_translation(-m.bounds[0])
        ms.append((n, m, c))
    x = y = row = 0
    for _, m, _ in sorted(ms, key=lambda t: -t[1].extents[1]):     # shelves, deepest first
        w, h = m.extents[:2]
        if x and x + w > width:
            x, y, row = 0, y + row + GAP, 0
        m.apply_translation([x, y, 0])
        x, row = x + w + GAP, max(row, h)
    whole = trimesh.util.concatenate([m for _, m, _ in ms])
    off = -(whole.bounds[0] + whole.bounds[1]) / 2
    off[2] = 0
    whole.apply_translation(off)
    assert max(whole.extents[:2]) < BED - 20
    out = HERE / "stl" / f"{name}.stl"
    (HERE / "views").mkdir(exist_ok=True)
    whole.export(out)

    fig, ax = plt.subplots(figsize=(10, 10))
    ax.add_patch(plt.Rectangle((-BED / 2, -BED / 2), BED, BED, fc="#f3f3f3", ec="#555"))
    light = np.array([-0.4, 0.5, 0.77])
    for n, m, c in ms:
        m.apply_translation(off)
        up = np.where(m.face_normals[:, 2] > 0.01)[0]
        up = up[np.argsort(m.triangles_center[up, 2])]
        shade = 0.45 + 0.55 * np.clip(m.face_normals[up] @ light / 0.77, 0, 1)
        col = np.array(matplotlib.colors.to_rgb(c)) * shade[:, None]
        ax.add_collection(PolyCollection(m.triangles[up][:, :, :2], facecolors=col, edgecolors=col, linewidths=0.2))
        b = m.bounds
        ax.text(b[:, 0].mean(), b[:, 1].mean(), n, ha="center", va="center", fontsize=9, weight="bold",
                bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.5))
    ax.set(xlim=(-132, 132), ylim=(-132, 132), aspect="equal", xlabel="mm",
           title=f"{name}: {len(ms)} parts, {whole.extents[0]:.0f} x {whole.extents[1]:.0f} x {whole.extents[2]:.0f} high, on the 256 bed")
    fig.savefig(HERE / "views" / f"{name}_plate.png", dpi=110, bbox_inches="tight")
    print(out, whole.extents.round(1))


for name, (parts, width) in PLATES.items():
    build(name, parts, width)
