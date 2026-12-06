#!/usr/bin/env python3
"""
Self-contained Python (Pillow) VFX compositing pipeline for SH24_end.png (32 / 36):
  - Takes the pixel-locked 90-degree overhead base (sh24_end_v2_gen) which already has:
      * Exact locked overhead camera matching SH24_start.png
      * Bare-head pipe strike + realistic forehead bruise/scrape on Raju (ZERO PPE)
      * Strictly 2 worn brown leather chappals on Raju's bare feet
  - Extracts a crisp, real 90-degree overhead 25cm hollow steel pipe directly from the
    locked overhead plate (identical lighting, oxidized steel texture, and 35mm grain)
    and crashes TWO heavy pipes with realistic curved contact shadows & golden-amber
    impact dust bursts to match exact Scene 29 hospital injury continuity:
      1. HEAD HIT: Existing heavy 25cm steel pipe striking Raju's bare unprotected head
         (visible forehead bruise/scrape, enhanced subtle dust burst at impact).
      2. LEFT HAND / FOREARM FRACTURE: Heavy 25cm steel pipe crashed squarely ON TOP OF
         Raju's UPPER arm (his LEFT forearm/wrist/hand with metal watch), pinning it flat
         while keeping his lower right arm clearly visible clutching his chest.
      3. RIGHT LEG FRACTURE: Heavy 25cm steel pipe crashed squarely ON TOP OF Raju's
         LOWER leg (his RIGHT knee/shin/calf), leaving his upper left leg unobstructed so
         the right-leg fracture reads instantaneously.
"""

import math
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


def extract_clean_overhead_pipe(src_rgba):
    """
    Extract the clean, crisp 90-degree overhead 25cm hollow steel pipe from upper-right
    of SH24_start / v2: runs from far top-left end (756, 66) down-right to hollow mouth (926, 358).
    """
    poly = [
        (731, 86), (748, 63), (776, 59), (795, 76),
        (960, 336), (955, 368), (924, 391), (892, 384),
    ]
    # Use v18._extract_pipe_polygon with tight feather & hollow circular mouth
    pipe_img, pipe_bb = v18._extract_pipe_polygon(
        src_rgba, poly, mouth_circle=(924, 355, 36, 36)
    )
    return pipe_img, pipe_bb


def place_heavy_pipe(dst_rgba, pipe_img, center_xy, rot_deg, scale=1.0, flip_h=False,
                     shadow_off=(8, 12), shadow_alpha=0.78, darken=0.96):
    """Composite an extracted overhead steel pipe with deep curved ambient-occlusion & cast shadow."""
    W, H = dst_rgba.size
    p = pipe_img.copy()
    if flip_h:
        p = p.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    if abs(scale - 1.0) > 1e-3:
        p = p.resize((int(p.width * scale), int(p.height * scale)), Image.Resampling.BICUBIC)
    if abs(darken - 1.0) > 1e-3:
        rgb = ImageEnhance.Brightness(p.convert("RGB")).enhance(darken)
        p = Image.merge("RGBA", (*rgb.split(), p.split()[3]))
    p = p.rotate(rot_deg, resample=Image.Resampling.BICUBIC, expand=True)

    cx, cy = center_xy
    px0, py0 = int(cx - p.width * 0.5), int(cy - p.height * 0.5)

    # Tight contact ambient-occlusion shadow directly beneath the steel cylinder
    ao = v18._make_drop_shadow(p, offset=(2, 4), alpha_scale=0.82, blur_r=7)
    tmp_ao = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    tmp_ao.paste(ao, (px0 - 30, py0 - 30), ao)
    dst = Image.alpha_composite(dst_rgba, tmp_ao)

    # Broader directional overhead sodium-vapor cast shadow
    sh = v18._make_drop_shadow(p, offset=shadow_off, alpha_scale=shadow_alpha, blur_r=16)
    tmp_sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    tmp_sh.paste(sh, (px0 - 30, py0 - 30), sh)
    dst = Image.alpha_composite(dst, tmp_sh)

    # Pipe itself
    tmp_p = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    tmp_p.paste(p, (px0, py0), p)
    return Image.alpha_composite(dst, tmp_p)


def render_sh24_end(base_v2_path, out_path, v3_dust_path=None):
    base = Image.open(base_v2_path).convert("RGBA")
    W, H = base.size  # 1376 x 768
    scene = base.copy()

    # Optional: blend in subtle airborne dust splash from v3 on the right floor (x=760..1040, y=280..620)
    if v3_dust_path and os.path.exists(v3_dust_path):
        v3 = Image.open(v3_dust_path).convert("RGBA")
        dust_blend_mask = Image.new("L", (W, H), 0)
        ImageDraw.Draw(dust_blend_mask).ellipse([785, 325, 1020, 620], fill=135)
        dust_blend_mask = dust_blend_mask.filter(ImageFilter.GaussianBlur(radius=38))
        scene.paste(v3, (0, 0), dust_blend_mask)

    # Extract crisp real overhead 25cm steel pipe directly from the locked plate
    pipe_master, _ = extract_clean_overhead_pipe(base)

    # 1. RIGHT LEG FRACTURE / PIN (Raju's LOWER leg: right knee/shin at x=560..700, y=465..510)
    #    Angle diagonally across his RIGHT knee/shin (non-parallel to the pipe underneath!) with hollow mouth
    #    stopping cleanly in the open space between his two legs so ONLY his RIGHT leg is crushed/pinned.
    scene = place_heavy_pipe(
        scene,
        pipe_master,
        center_xy=(695, 560),
        rot_deg=+148.0,
        scale=1.02,
        shadow_off=(-6, 14),
        shadow_alpha=0.80,
        darken=0.92,
    )

    # 2. LEFT HAND / LEFT FOREARM FRACTURE / PIN (Raju's UPPER arm with metal watch:
    #    elbow at (445, 310), watch-wrist at (422, 355), left hand at (415, 405))
    #    Angle steeper & non-parallel to the head pipe so it reads like a chaotic real avalanche,
    #    crushing directly across his LEFT elbow, forearm & watch-wrist while his fingers peek out
    #    and his lower right arm stays clearly visible clutching his chest.
    scene = place_heavy_pipe(
        scene,
        pipe_master,
        center_xy=(488, 228),
        rot_deg=+12.0,
        scale=0.96,
        flip_h=True,
        shadow_off=(8, 13),
        shadow_alpha=0.80,
        darken=0.94,
    )

    # 3. Impact dust puffs & airborne grit at all THREE strike zones (Head, Left Arm/Hand, Right Leg)
    #    Strictly warm golden-amber industrial dust & fine concrete grit — ZERO sparks!
    dust_right_leg = v19._make_industrial_dust_wall(
        W, H, cx=645, cy=505, rad_x=155, rad_y=115, seed=2401, density=0.62, lamp_xy=(650, 260), blur_r=7.5, warm_mix=0.72
    )
    dust_left_arm = v19._make_industrial_dust_wall(
        W, H, cx=438, cy=365, rad_x=115, rad_y=92, seed=2402, density=0.52, lamp_xy=(460, 180), blur_r=7.0, warm_mix=0.74
    )
    dust_head_hit = v19._make_industrial_dust_wall(
        W, H, cx=312, cy=335, rad_x=88, rad_y=72, seed=2403, density=0.40, lamp_xy=(350, 180), blur_r=6.5, warm_mix=0.76
    )

    scene = Image.alpha_composite(scene, dust_right_leg)
    scene = Image.alpha_composite(scene, dust_left_arm)
    scene = Image.alpha_composite(scene, dust_head_hit)

    # Fine realistic dark concrete chips / mill-scale grit around the 3 impact zones
    grit = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grit)
    rng = random.Random(2409)
    zones = [(640, 500, 110), (440, 365, 85), (315, 335, 65)]
    for (zx, zy, zr) in zones:
        for _ in range(36):
            ang = rng.uniform(0, 2 * math.pi)
            dist = abs(rng.gauss(0, zr * 0.55))
            gx = zx + math.cos(ang) * dist
            gy = zy + math.sin(ang) * dist
            sz = rng.uniform(0.8, 2.2)
            sh = rng.randint(18, 56)
            gd.ellipse([gx - sz, gy - sz, gx + sz, gy + sz],
                       fill=(sh + 8, int(sh * 0.8), int(sh * 0.6), rng.randint(120, 195)))
    scene = Image.alpha_composite(scene, grit.filter(ImageFilter.GaussianBlur(radius=0.5)))

    # Authentic 35mm cinema grain across modified impact regions
    grain_mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(grain_mask).ellipse([240, 100, 860, 720], fill=190)
    out_rgb = v18.add_35mm_grain(scene.convert("RGB"), grain_mask, strength=4.2, seed=2410)
    out_rgb.save(out_path, "PNG")
    print(f"Rendered SH24_end -> {out_path}")


if __name__ == "__main__":
    art_dir = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/7464d67e-26dd-4c8c-8918-bc5e547799bc"
    base_v2 = os.path.join(art_dir, "sh24_end_v2_gen_1796533881665.jpg")
    v3_dust = os.path.join(art_dir, "sh24_end_v3_gen_1796533937012.jpg")
    out_p = os.path.join(ASSETS_DIR, "keyframes", "SH24_end.png")
    render_sh24_end(base_v2, out_p, v3_dust_path=v3_dust)
