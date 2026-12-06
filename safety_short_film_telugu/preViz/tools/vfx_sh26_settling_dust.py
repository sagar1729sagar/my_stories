#!/usr/bin/env python3
"""
Self-contained Python (Pillow) VFX compositing pipeline for SH26 (28X — Final Shot):
  - SH26_start.png (35 / 36): Strictly locked-off 24mm 90-degree overhead top-down shot
    directly matching SH24_end.png's pipe positions over completely motionless, unconscious
    Raju (eyes shut, limp right arm dropped onto concrete floor, left arm & right leg
    pinned, head pipe resting beside bare bruised head) with a DENSE cloud of golden-amber
    backlit industrial dust hanging thick in the air immediately after the catastrophe stops.
  - SH26_end.png (36 / 36): 100.00% pixel-locked identical overhead frame (ZERO movement
    in Raju or any steel pipe) four silent seconds later — the thick airborne golden-amber
    dust cloud has softly drifted down and settled, clearing the air slightly to reveal
    the stark, heartbreaking final image before the Smash Cut to Scene 29 (Hospital Ward).
"""

import os
import random
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PREVIZ_DIR = os.path.dirname(SCRIPT_DIR)
ASSETS_DIR = os.path.join(PREVIZ_DIR, "assets")

if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)
import vfx_sh18_bloom_impact as v18
import vfx_sh19_bloom_crash as v19


def _make_floating_dust_motes(W, H, count, seed, alpha_range=(28, 72)):
    """Soft golden-amber backlit dust motes suspended in overhead sodium-vapor light."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    rng = random.Random(seed)
    for _ in range(count):
        mx = rng.uniform(25, W - 25)
        my = rng.uniform(25, H - 25)
        r = rng.uniform(1.0, 3.2) if rng.random() < 0.80 else rng.uniform(3.2, 6.2)
        a = rng.randint(alpha_range[0], alpha_range[1])
        col = (rng.randint(218, 245), rng.randint(158, 188), rng.randint(78, 108), a)
        d.ellipse([mx - r, my - r, mx + r, my + r], fill=col)
    return layer.filter(ImageFilter.GaussianBlur(radius=1.6))


def render_sh26_start(base_path, out_path):
    """Render SH26_start.png: Heavy suspended golden-amber industrial dust hanging thick over motionless unconscious Raju."""
    base = Image.open(base_path).convert("RGBA")
    W, H = 1376, 768
    if base.size != (W, H):
        base = base.resize((W, H), Image.Resampling.LANCZOS)

    out = base.copy()

    # Thick hanging golden-amber industrial dust cloud suspended overhead across center/right & drifting over Raju
    # (still letting unconscious Raju, his limp arm, and the pinning pipes clearly read through the haze!)
    haze_center = v19._make_industrial_dust_wall(
        W, H, cx=640, cy=400, rad_x=560, rad_y=340, seed=2601, density=0.50, lamp_xy=(680, 120), blur_r=14.0, warm_mix=0.78
    )
    haze_right = v19._make_industrial_dust_wall(
        W, H, cx=980, cy=430, rad_x=420, rad_y=320, seed=2602, density=0.58, lamp_xy=(920, 140), blur_r=12.0, warm_mix=0.82
    )
    haze_raju_wisp = v19._make_industrial_dust_wall(
        W, H, cx=365, cy=380, rad_x=310, rad_y=240, seed=2603, density=0.38, lamp_xy=(420, 140), blur_r=16.0, warm_mix=0.74
    )
    motes = _make_floating_dust_motes(W, H, count=145, seed=2604, alpha_range=(24, 68))

    out = Image.alpha_composite(out, haze_center)
    out = Image.alpha_composite(out, haze_right)
    out = Image.alpha_composite(out, haze_raju_wisp)
    out = Image.alpha_composite(out, motes)

    # Slight dusty veil contrast softening matching heavy suspended airborne dust
    out_rgb = ImageEnhance.Contrast(out.convert("RGB")).enhance(0.95)
    full_mask = Image.new("L", (W, H), 160)
    out_rgb = v18.add_35mm_grain(out_rgb, full_mask, strength=3.6, seed=2605)
    out_rgb.save(out_path, "PNG")
    print(f"Rendered SH26_start -> {out_path}")


def render_sh26_end(base_path, out_path):
    """Render SH26_end.png: Exact pixel-locked frame 4 silent seconds later with airborne dust softly settled & cleared."""
    base = Image.open(base_path).convert("RGBA")
    W, H = 1376, 768
    if base.size != (W, H):
        base = base.resize((W, H), Image.Resampling.LANCZOS)

    out = base.copy()

    # Only a very faint lingering wisp of golden-amber dust & sparse drifting motes remain after settling
    haze_settled = v19._make_industrial_dust_wall(
        W, H, cx=780, cy=430, rad_x=480, rad_y=290, seed=2601, density=0.14, lamp_xy=(720, 120), blur_r=18.0, warm_mix=0.76
    )
    motes_sparse = _make_floating_dust_motes(W, H, count=38, seed=2606, alpha_range=(14, 36))

    out = Image.alpha_composite(out, haze_settled)
    out = Image.alpha_composite(out, motes_sparse)

    # Crisp somber final contrast & gentle peripheral vignette focusing the eye on motionless unconscious Raju
    out_rgb = ImageEnhance.Contrast(out.convert("RGB")).enhance(1.03)
    full_mask = Image.new("L", (W, H), 130)
    out_rgb = v18.add_35mm_grain(out_rgb, full_mask, strength=3.2, seed=2607)
    out_rgb.save(out_path, "PNG")
    print(f"Rendered SH26_end -> {out_path}")


if __name__ == "__main__":
    art_dir = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/7464d67e-26dd-4c8c-8918-bc5e547799bc"
    base_p = os.path.join(art_dir, "sh26_base_unconscious_gen_1796551526350.jpg")
    mode = sys.argv[1] if len(sys.argv) > 1 else "start"
    if mode in ("start", "both"):
        render_sh26_start(base_p, os.path.join(ASSETS_DIR, "keyframes", "SH26_start.png"))
    if mode in ("end", "both"):
        render_sh26_end(base_p, os.path.join(ASSETS_DIR, "keyframes", "SH26_end.png"))
