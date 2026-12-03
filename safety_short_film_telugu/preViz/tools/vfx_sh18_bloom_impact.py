#!/usr/bin/env python3
"""
Self-contained Python (Pillow) VFX compositing pipeline for SH18 (28P):
  - SH18_start.png: Wide side-profile master axis on LOC_02 with the ~90-degree
    foreshortened 6m steel bloom plunging its newly broken back end straight DOWN
    inches above the towering right steel pipe pyramid stack (severed right sling
    whipping upward in reddish-brown rust dust, strictly zero white-gold sparks).
  - SH18_end.png: Exact locked-camera continuation (violent downward impact onto
    upper pipe stack, splintered timber dunnage, displaced rolling pipes, dense
    rust-dust cloud, zero sparks) — to be added once SH18_start.png is approved.

Inputs (all locked in repo):
  - preViz/assets/locations/LOC_02_yard_profile_axis.png
  - preViz/assets/keyframes/SH12_start.png
  - preViz/assets/keyframes/SH10_end.png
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
import vfx_sh17_second_sling as v17


def find_perspective_coeffs(src_pts, dst_pts):
    """Solve 8-DOF homography mapping dst_pts -> src_pts (Pillow PERSPECTIVE convention)."""
    matrix = []
    rhs = []
    for (x, y), (X, Y) in zip(dst_pts, src_pts):
        matrix.append([x, y, 1, 0, 0, 0, -X * x, -X * y])
        rhs.append(X)
        matrix.append([0, 0, 0, x, y, 1, -Y * x, -Y * y])
        rhs.append(Y)
    n = 8
    A = [row[:] + [rhs[i]] for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(A[r][col]))
        A[col], A[pivot] = A[pivot], A[col]
        div = A[col][col]
        for j in range(col, n + 1):
            A[col][j] /= div
        for r in range(n):
            if r != col:
                factor = A[r][col]
                for j in range(col, n + 1):
                    A[r][j] -= factor * A[col][j]
    return [A[i][n] for i in range(n)]


def apply_homog(c, x, y):
    d = c[6] * x + c[7] * y + 1.0
    return ((c[0] * x + c[1] * y + c[2]) / d, (c[3] * x + c[4] * y + c[5]) / d)


def extract_3d_bloom_and_front_tail(sh12s):
    """Extract the 3D foreshortened 6m steel bloom (with both choker collars) and broken front tail from SH12_start."""
    W, H = sh12s.size
    bloom_mask = Image.new("L", (W, H), 0)
    bd = ImageDraw.Draw(bloom_mask)
    body_poly = [
        (590, 396), (656, 378), (660, 366), (718, 355), (790, 356),
        (1032, 282), (1085, 284), (1087, 336), (1022, 378), (1008, 392),
        (996, 396), (820, 526), (808, 554), (776, 582), (748, 591),
        (596, 565), (590, 495),
    ]
    bd.polygon(body_poly, fill=255)
    bd.polygon([
        (775, 360), (812, 372), (826, 405), (828, 465), (816, 525),
        (792, 562), (765, 582), (745, 560), (748, 412),
    ], fill=255)
    bloom_mask = bloom_mask.filter(ImageFilter.GaussianBlur(radius=0.8))

    bloom_cut = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bloom_cut.paste(sh12s, (0, 0), bloom_mask)

    tail_mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(tail_mask).polygon([
        (594, 424), (598, 444), (540, 495), (488, 542), (464, 526), (518, 476),
    ], fill=255)
    px_12, px_tm = sh12s.load(), tail_mask.load()
    for y in range(420, 550):
        for x in range(458, 602):
            if px_tm[x, y] == 0:
                continue
            r, g, b, _ = px_12[x, y]
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            warm = r - b
            if lum < 52:
                px_tm[x, y] = 255
            elif lum < 84 and warm < 35:
                px_tm[x, y] = int(255 * (84 - lum) / 32.0)
            else:
                px_tm[x, y] = 0
    tail_mask = tail_mask.filter(ImageFilter.GaussianBlur(radius=0.6))
    tail_cut = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    tail_cut.paste(sh12s, (0, 0), tail_mask)
    return bloom_cut, tail_cut


def build_back_snapped_whip(sh10e, scale=0.52, rot_deg=62.0):
    """Extract razor-sharp single frayed snapped wire-rope whip from SH10_end (zero sparks)."""
    snap_box = (230, 470, 465, 690)
    snap_poly = [
        (320, 476), (355, 478), (402, 502), (458, 522), (454, 548),
        (386, 582), (324, 622), (242, 686), (232, 672), (304, 598), (314, 535),
    ]
    snapped_whip = v17._extract_dark_steel_strands(
        sh10e, snap_box, snap_poly, bg_blur_radius=14, min_dark_diff=12, max_lum=104, alpha_boost=1.48
    )
    sw, sh = snapped_whip.size
    whip_small = snapped_whip.resize((int(sw * scale), int(sh * scale)), Image.Resampling.LANCZOS)
    w_pad = Image.new("RGBA", (240, 240), (0, 0, 0, 0))
    w_pad.paste(whip_small, (60, 60), whip_small)
    anchor = (int(60 + 10 * scale), int(60 + 208 * scale))
    w_rot = w_pad.rotate(rot_deg, resample=Image.Resampling.BICUBIC, center=anchor)
    return w_rot, anchor


def vertical_drop_blur(img, max_len=5, taps=5):
    """Subtle vertical downward drop kinetic blur strongest on the plunging back end."""
    W, H = img.size
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px_out, px_in = out.load(), img.load()
    bbox = img.getbbox()
    if not bbox:
        return img
    x0, y0, x1, y1 = bbox
    y0 = max(0, y0 - max_len)
    y1 = min(H, y1 + max_len)
    t_vals = [i / (taps - 1) - 0.5 for i in range(taps)]
    w_vals = [math.exp(-3.2 * t * t) for t in t_vals]
    wsum = sum(w_vals)
    for y in range(y0, y1):
        for x in range(x0, x1):
            t_x = max(0.0, min(1.0, (x - 520) / 620.0))
            local_len = max_len * (0.18 + 0.82 * t_x)
            if local_len < 1.3:
                px_out[x, y] = px_in[x, y]
                continue
            sr = sg = sb = sa = 0.0
            for tv, wt in zip(t_vals, w_vals):
                sy = int(round(y + tv * local_len))
                if 0 <= sy < H:
                    pr, pg, pb, pa = px_in[x, sy]
                    if pa:
                        f = wt * pa
                        sr += pr * f
                        sg += pg * f
                        sb += pb * f
                        sa += f
            if sa > 1e-4:
                px_out[x, y] = (
                    int(min(255, sr / sa)),
                    int(min(255, sg / sa)),
                    int(min(255, sb / sa)),
                    int(min(255, sa / wsum)),
                )
    return out


def apply_bloom_dof_and_grade(bloom_rgba):
    """Apply progressive 35mm foreground bokeh (front nose) -> sharp midground focus (back end) + LOC_02 amber grade."""
    W, H = bloom_rgba.size
    b_near = bloom_rgba.filter(ImageFilter.GaussianBlur(radius=3.0))
    b_mid = bloom_rgba.filter(ImageFilter.GaussianBlur(radius=1.2))
    b_sharp = bloom_rgba.filter(ImageFilter.GaussianBlur(radius=0.3))

    mask_mid = Image.new("L", (W, H), 0)
    mask_near = Image.new("L", (W, H), 0)
    mm, mn = mask_mid.load(), mask_near.load()
    for x in range(W):
        t_m = max(0.0, min(1.0, (980 - x) / 300.0))
        t_n = max(0.0, min(1.0, (740 - x) / 220.0))
        vm, vn = int(255 * (t_m ** 1.15)), int(255 * (t_n ** 1.15))
        for y in range(H):
            mm[x, y] = vm
            mn[x, y] = vn

    bloom_dof = Image.composite(b_near, Image.composite(b_mid, b_sharp, mask_mid), mask_near)
    rgb_b = bloom_dof.convert("RGB")
    rgb_b = ImageEnhance.Brightness(rgb_b).enhance(0.95)
    rgb_b = ImageEnhance.Contrast(rgb_b).enhance(1.07)
    rr, gg, bb = rgb_b.split()
    rr = rr.point(lambda p: min(255, int(p * 1.05)))
    bb = bb.point(lambda p: int(p * 0.89))
    return Image.merge("RGBA", (rr, gg, bb, bloom_dof.split()[3]))


def add_35mm_grain(img_rgb, alpha_mask, strength=6.5, seed=1814):
    px_out = img_rgb.load()
    px_a = alpha_mask.load()
    rng = random.Random(seed)
    bb = alpha_mask.getbbox()
    if bb:
        for y in range(bb[1], bb[3]):
            for x in range(bb[0], bb[2]):
                a = px_a[x, y]
                if a > 20:
                    n = int(rng.gauss(0, (a / 255.0) * strength))
                    if n:
                        cr, cg, cb = px_out[x, y]
                        px_out[x, y] = (
                            max(0, min(255, cr + n)),
                            max(0, min(255, cg + n)),
                            max(0, min(255, cb + n)),
                        )
    return img_rgb


def build_loc02_with_raju_and_rigger(loc02, sh16s):
    """
    Composite pixel-aligned Raju (sprawled on floor, zero PPE) + Hero Rigger (crouched low, full PPE)
    and kicked-up concrete floor dust from locked SH16_start.png onto clean LOC_02_yard_profile_axis.png.
    Both plates share sub-pixel identical LOC_02 camera geometry (mean diff < 0.7 RGB outside characters).
    """
    W, H = loc02.size
    mask = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(mask)
    # Soft polygon tightly around Raju, Hero Rigger, and their kicked-up floor dust (well below y=355 old SH16 bloom!)
    d.polygon([
        (335, 420), (540, 362), (765, 362), (925, 485),
        (935, 725), (335, 725),
    ], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(radius=18))
    plate = loc02.copy()
    plate.paste(sh16s, (0, 0), mask)
    return plate


def render_sh18_start(out_path):
    """Render SH18_start.png: ~90-deg slewed 6m steel bloom plunging inches above LOC_02 towering right pipe stack, with Raju & Hero Rigger on the concrete floor below."""
    loc02 = Image.open(os.path.join(ASSETS_DIR, "locations", "LOC_02_yard_profile_axis.png")).convert("RGBA")
    sh16s = Image.open(os.path.join(ASSETS_DIR, "keyframes", "SH16_start.png")).convert("RGBA")
    sh12s = Image.open(os.path.join(ASSETS_DIR, "keyframes", "SH12_start.png")).convert("RGBA")
    sh10e = Image.open(os.path.join(ASSETS_DIR, "keyframes", "SH10_end.png")).convert("RGBA")
    W, H = loc02.size

    base_plate = build_loc02_with_raju_and_rigger(loc02, sh16s)
    bloom_cut, tail_cut = extract_3d_bloom_and_front_tail(sh12s)

    src_quad = [
        (590, 396),   # Front top-left
        (1085, 284),  # Back top-right
        (1087, 336),  # Back bottom-right
        (596, 565),   # Front bottom-left
    ]
    # Upright square front nose elevated cleanly ABOVE Hero Rigger's yellow hard hat (y=382),
    # while the newly broken back end plunges steeply DOWNWARD inches above the towering right pipe stack!
    dst_quad = [
        (476, 86),    # TL: Front nose top-left (huge & upright in foreground bokeh, well clear of Rigger's helmet!)
        (1188, 210),  # TR: Plunging back end top-right
        (1186, 280),  # BR: Plunging back end bottom-right (~18-24px crisp pre-impact gap above top pipe crest!)
        (480, 278),   # BL: Front nose bottom-left (clears Hero Rigger's yellow helmet at y=382 cleanly!)
    ]

    coeffs = find_perspective_coeffs(src_quad, dst_quad)
    inv_coeffs = find_perspective_coeffs(dst_quad, src_quad)
    warped_bloom = bloom_cut.transform((W, H), Image.Transform.PERSPECTIVE, coeffs, resample=Image.Resampling.BICUBIC)

    front_tail_attach = apply_homog(inv_coeffs, 592, 436)
    back_collar_top = apply_homog(inv_coeffs, 1014, 292)
    back_end_bot = apply_homog(inv_coeffs, 1075, 338)

    # Gravity-accurate drooping front broken sling tail (strictly ONE frayed free end)
    tail_crop = tail_cut.crop((460, 420, 606, 548))
    t_pad = Image.new("RGBA", (280, 280), (0, 0, 0, 0))
    t_pad.paste(tail_crop, (70, 70), tail_crop)
    t_rot = t_pad.rotate(22.0, resample=Image.Resampling.BICUBIC, center=(70 + 132, 70 + 14))
    t_scaled = t_rot.resize((int(t_rot.width * 1.10), int(t_rot.height * 1.10)), Image.Resampling.LANCZOS)
    anc_x, anc_y = int((70 + 132) * 1.10), int((70 + 14) * 1.10)
    front_tail_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    front_tail_layer.paste(
        t_scaled,
        (int(front_tail_attach[0] - anc_x - 8), int(front_tail_attach[1] - anc_y + 12)),
        t_scaled,
    )

    # Newly broken back sling whipping upward-left off back choker collar (strictly ONE frayed free end, zero hook link)
    w_rot, w_anc = build_back_snapped_whip(sh10e, scale=0.52, rot_deg=62.0)
    back_whip_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    back_whip_layer.paste(
        w_rot,
        (int(back_collar_top[0] - w_anc[0] + 4), int(back_collar_top[1] - w_anc[1] + 8)),
        w_rot,
    )

    bloom_assembled = Image.alpha_composite(front_tail_layer, warped_bloom)
    bloom_assembled = Image.alpha_composite(back_whip_layer, bloom_assembled)

    bloom_mb = vertical_drop_blur(bloom_assembled, max_len=5, taps=5)
    bloom_dof = apply_bloom_dof_and_grade(bloom_mb)

    # Looming dark cast shadow directly onto topmost pipes beneath the plunging back end
    shadow_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow_layer).ellipse(
        [int(back_collar_top[0] - 85), int(back_end_bot[1] + 4), int(back_end_bot[0] + 65), int(back_end_bot[1] + 72)],
        fill=(8, 5, 3, 132),
    )
    shadow_layer = shadow_layer.filter(ImageFilter.GaussianBlur(radius=22))

    # Trailing reddish-brown rust dust plume & fine dark flakes from newly snapped back sling (strictly ZERO sparks!)
    dust_snap_trail = v17._make_fractal_rust_cloud(
        W, H, cx=back_collar_top[0] - 24, cy=back_collar_top[1] - 66, rad_x=122, rad_y=115, seed=1811, density=0.66, lamp_xy=(1000, 15), blur_r=4.2
    )
    dust_fg_wake = v17._make_fractal_rust_cloud(
        W, H, cx=530, cy=215, rad_x=165, rad_y=125, seed=1812, density=0.18, lamp_xy=(515, 10), blur_r=8.0
    )

    flake_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(flake_layer)
    rng = random.Random(1815)
    for _ in range(58):
        fx = rng.gauss(back_collar_top[0] - 22, 24)
        fy = rng.gauss(back_collar_top[1] - 58, 32)
        sz = rng.uniform(0.6, 1.55)
        fd.ellipse([fx - sz, fy - sz, fx + sz, fy + sz], fill=(28, 15, 8, rng.randint(135, 220)))
    flake_layer = flake_layer.filter(ImageFilter.GaussianBlur(radius=0.45))

    out = base_plate.copy()
    out = Image.alpha_composite(out, shadow_layer)
    out = Image.alpha_composite(out, dust_snap_trail)
    out = Image.alpha_composite(out, dust_fg_wake)
    out = Image.alpha_composite(out, bloom_dof)
    out = Image.alpha_composite(out, flake_layer)

    out_rgb = add_35mm_grain(out.convert("RGB"), bloom_dof.split()[3], strength=6.5, seed=1814)
    out_rgb.save(out_path, "PNG")
    print(f"Rendered SH18_start -> {out_path}")


def _extract_pipe_polygon(src_rgba, poly, mouth_circle=None):
    """Extract a crisp 25cm hollow steel pipe (barrel + optional circular hollow mouth) from LOC_02."""
    mask = Image.new("L", src_rgba.size, 0)
    d = ImageDraw.Draw(mask)
    d.polygon(poly, fill=255)
    if mouth_circle:
        cx, cy, rx, ry = mouth_circle
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(radius=1.1))
    out = Image.new("RGBA", src_rgba.size, (0, 0, 0, 0))
    out.paste(src_rgba, (0, 0), mask)
    bb = out.getbbox()
    return out.crop(bb), bb


def _directional_blur(img, dx, dy, taps=5):
    """Subtle directional kinetic motion blur along (dx, dy) for displaced pipes and flying timber splinters."""
    w, h = img.size
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    px_in, px_out = img.load(), out.load()
    t_vals = [i / (taps - 1) - 0.5 for i in range(taps)]
    w_vals = [math.exp(-2.8 * t * t) for t in t_vals]
    wsum = sum(w_vals)
    for y in range(h):
        for x in range(w):
            sr = sg = sb = sa = 0.0
            for tv, wt in zip(t_vals, w_vals):
                sx = int(round(x + tv * dx))
                sy = int(round(y + tv * dy))
                if 0 <= sx < w and 0 <= sy < h:
                    pr, pg, pb, pa = px_in[sx, sy]
                    if pa:
                        f = wt * pa
                        sr += pr * f
                        sg += pg * f
                        sb += pb * f
                        sa += f
            if sa > 1e-4:
                px_out[x, y] = (
                    int(min(255, sr / sa)),
                    int(min(255, sg / sa)),
                    int(min(255, sb / sa)),
                    int(min(255, sa / wsum)),
                )
    return out


def _make_drop_shadow(rgba_obj, offset=(0, 14), alpha_scale=0.60, blur_r=11):
    """Create a realistic dark contact/cast shadow beneath a tumbling displaced steel pipe."""
    w, h = rgba_obj.size
    a = rgba_obj.split()[3].point(lambda p: int(p * alpha_scale))
    sh = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0))
    dark = Image.new("RGBA", (w, h), (6, 4, 2, 255))
    sh.paste(dark, (30 + offset[0], 30 + offset[1]), a)
    return sh.filter(ImageFilter.GaussianBlur(radius=blur_r))


def render_sh18_end(out_path):
    """
    Exact locked-camera continuation of SH18_start.png:
    - Identical LOC_02 wide axis + Raju (sprawled on floor, zero PPE) & Hero Rigger (crouched low, full PPE).
    - Newly broken back end of the ~90-deg 6m steel bloom slams ~102px straight DOWN into the
      upper-middle tiers of the right steel pipe stack (while front nose stays clear above Rigger's helmet).
    - Multiple heavy 25cm steel pipes violently displaced, tipping & rolling off the stack toward the walkway.
    - Splintered timber dunnage flying + dense billowing reddish-brown/amber rust dust & dark oxidized flakes
      (strictly ZERO white-gold sparks or fire).
    """
    loc02 = Image.open(os.path.join(ASSETS_DIR, "locations", "LOC_02_yard_profile_axis.png")).convert("RGBA")
    sh16s = Image.open(os.path.join(ASSETS_DIR, "keyframes", "SH16_start.png")).convert("RGBA")
    sh12s = Image.open(os.path.join(ASSETS_DIR, "keyframes", "SH12_start.png")).convert("RGBA")
    sh10e = Image.open(os.path.join(ASSETS_DIR, "keyframes", "SH10_end.png")).convert("RGBA")
    W, H = loc02.size

    # Extract real 25cm steel pipes & timber dunnage texture from LOC_02 before cratering the stack crest
    pipe_a_img, pipe_a_bb = _extract_pipe_polygon(
        loc02, [(972, 355), (1270, 274), (1278, 326), (978, 372)], mouth_circle=(1274, 300, 27, 27)
    )
    pipe_b_img, pipe_b_bb = _extract_pipe_polygon(
        loc02, [(948, 384), (1232, 336), (1236, 388), (953, 405)], mouth_circle=(1234, 362, 27, 27)
    )
    pipe_c_img, pipe_c_bb = _extract_pipe_polygon(
        loc02, [(912, 408), (1170, 376), (1175, 428), (916, 434)], mouth_circle=(1173, 402, 27, 27)
    )
    # Tightly contoured floor pipe D (excluding ground wooden wedge below it!)
    pipe_d_img, pipe_d_bb = _extract_pipe_polygon(
        loc02, [(844, 506), (1006, 575), (990, 619), (842, 526)], mouth_circle=(1002, 598, 25, 25)
    )
    wood_tex = loc02.crop((846, 594, 922, 608)).convert("RGBA")

    # Pixel-locked LOC_02 + Raju & Hero Rigger base plate
    base_plate = build_loc02_with_raju_and_rigger(loc02, sh16s)

    # Crater out top-left pipe crest (Pipe A knocked off the stack!)
    wall_patch = ImageEnhance.Brightness(loc02.crop((680, 248, 965, 358)).convert("RGB")).enhance(0.82)
    crater_mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(crater_mask).polygon([(960, 345), (1295, 266), (1308, 322), (968, 375)], fill=255)
    crater_mask = crater_mask.filter(ImageFilter.GaussianBlur(radius=6))
    wall_full = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    wall_full.paste(wall_patch.resize((360, 130), Image.Resampling.BICUBIC), (955, 255))
    base_plate.paste(wall_full, (0, 0), crater_mask)

    cavity = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(cavity).ellipse([950, 285, 1280, 425], fill=(8, 5, 3, 155))
    base_plate = Image.alpha_composite(base_plate, cavity.filter(ImageFilter.GaussianBlur(radius=28)))

    def paste_displaced_pipe(dst_layer, pipe_img, orig_bb, dx, dy, rot_deg, blur_vec=(0, 0), shadow_off=(0, 14)):
        p = pipe_img.rotate(rot_deg, resample=Image.Resampling.BICUBIC, expand=True)
        if blur_vec != (0, 0):
            p = _directional_blur(p, blur_vec[0], blur_vec[1], taps=5)
        cx = (orig_bb[0] + orig_bb[2]) * 0.5 + dx
        cy = (orig_bb[1] + orig_bb[3]) * 0.5 + dy
        px0, py0 = int(cx - p.width * 0.5), int(cy - p.height * 0.5)
        sh = _make_drop_shadow(p, offset=shadow_off, alpha_scale=0.62, blur_r=11)
        tmp_sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        tmp_sh.paste(sh, (px0 - 30, py0 - 30), sh)
        dst_layer = Image.alpha_composite(dst_layer, tmp_sh)
        tmp_p = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        tmp_p.paste(p, (px0, py0), p)
        return Image.alpha_composite(dst_layer, tmp_p)

    pipes_back_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pipes_front_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))

    # 1) Top Pipe A kicked violently up-right behind crushing bloom corner
    pipes_back_layer = paste_displaced_pipe(
        pipes_back_layer, pipe_a_img, pipe_a_bb, dx=+42, dy=-34, rot_deg=-15.0, blur_vec=(5, -7), shadow_off=(4, 16)
    )
    # 2) Upper-mid Pipe B knocked loose pitching steeply down-left off upper slope
    pipes_front_layer = paste_displaced_pipe(
        pipes_front_layer, pipe_b_img, pipe_b_bb, dx=-76, dy=+26, rot_deg=+14.5, blur_vec=(-8, 5), shadow_off=(-6, 16)
    )
    # 3) Mid Pipe C jolted & sliding down-left toward central concrete walkway
    pipes_front_layer = paste_displaced_pipe(
        pipes_front_layer, pipe_c_img, pipe_c_bb, dx=-90, dy=+56, rot_deg=+9.5, blur_vec=(-9, 6), shadow_off=(-8, 16)
    )
    # 4) Floor Pipe D rolling leftward across concrete toward Raju's chappals
    pipes_front_layer = paste_displaced_pipe(
        pipes_front_layer, pipe_d_img, pipe_d_bb, dx=-50, dy=+12, rot_deg=+3.5, blur_vec=(-7, 2), shadow_off=(-4, 10)
    )

    # Slam newly broken back end ~102px straight DOWN into upper-middle pipe tiers
    # while keeping front nose cleanly ABOVE the Hero Rigger's yellow hard hat (y=382)!
    bloom_cut, tail_cut = extract_3d_bloom_and_front_tail(sh12s)
    src_quad = [(590, 396), (1085, 284), (1087, 336), (596, 565)]
    dst_quad = [
        (478, 92),    # TL: Front nose stays clearly above Hero Rigger's yellow helmet!
        (1196, 312),  # TR: Back end slammed 102px straight DOWN into pipe stack
        (1192, 384),  # BR: Back end buried in upper-middle pipe tiers
        (482, 282),   # BL: Front nose bottom-left (zero overlap on Rigger's helmet!)
    ]
    coeffs = find_perspective_coeffs(src_quad, dst_quad)
    inv_coeffs = find_perspective_coeffs(dst_quad, src_quad)
    warped_bloom = bloom_cut.transform((W, H), Image.Transform.PERSPECTIVE, coeffs, resample=Image.Resampling.BICUBIC)

    front_tail_attach = apply_homog(inv_coeffs, 592, 436)
    back_collar_top = apply_homog(inv_coeffs, 1014, 292)
    impact_cx, impact_cy = 1138, 355

    tail_crop = tail_cut.crop((460, 420, 606, 548))
    t_pad = Image.new("RGBA", (280, 280), (0, 0, 0, 0))
    t_pad.paste(tail_crop, (70, 70), tail_crop)
    t_rot = t_pad.rotate(18.0, resample=Image.Resampling.BICUBIC, center=(70 + 132, 70 + 14))
    t_scaled = t_rot.resize((int(t_rot.width * 1.10), int(t_rot.height * 1.10)), Image.Resampling.LANCZOS)
    anc_x, anc_y = int((70 + 132) * 1.10), int((70 + 14) * 1.10)
    front_tail_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    front_tail_layer.paste(
        t_scaled, (int(front_tail_attach[0] - anc_x - 8), int(front_tail_attach[1] - anc_y + 12)), t_scaled
    )

    w_rot, w_anc = build_back_snapped_whip(sh10e, scale=0.54, rot_deg=48.0)
    back_whip_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    back_whip_layer.paste(
        w_rot, (int(back_collar_top[0] - w_anc[0] + 6), int(back_collar_top[1] - w_anc[1] + 8)), w_rot
    )

    bloom_assembled = Image.alpha_composite(front_tail_layer, warped_bloom)
    bloom_assembled = Image.alpha_composite(back_whip_layer, bloom_assembled)
    bloom_mb = vertical_drop_blur(bloom_assembled, max_len=9, taps=7)
    bloom_dof = apply_bloom_dof_and_grade(bloom_mb)

    # Flying splintered timber dunnage blocks & wood shards
    wood_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rng_w = random.Random(1821)
    splinter_specs = [
        (1025, 255, 58, 13, 34, -8, -10),
        (1165, 225, 52, 12, -48, 7, -11),
        (965, 310, 44, 10, 62, -10, -5),
        (1245, 265, 48, 11, -24, 9, -8),
        (1085, 210, 34, 8, 18, -3, -12),
        (995, 365, 38, 9, -70, -9, -3),
        (1210, 345, 36, 9, 44, 8, -5),
        (1055, 285, 28, 7, -55, -6, -9),
        (1125, 250, 30, 6, 76, 4, -10),
        (935, 280, 26, 6, 28, -9, -7),
        (1280, 315, 32, 7, -38, 10, -4),
    ]
    for sx, sy, sw_b, sh_b, srot, bdx, bdy in splinter_specs:
        piece = wood_tex.resize((sw_b, sh_b), Image.Resampling.BICUBIC)
        pm = Image.new("L", (sw_b, sh_b), 0)
        ImageDraw.Draw(pm).polygon([
            (0, rng_w.randint(0, sh_b // 2)),
            (rng_w.randint(4, sw_b // 3), 0),
            (sw_b - rng_w.randint(2, sw_b // 4), rng_w.randint(0, 3)),
            (sw_b, rng_w.randint(sh_b // 3, sh_b)),
            (sw_b - rng_w.randint(4, sw_b // 3), sh_b),
            (rng_w.randint(2, sw_b // 4), sh_b - rng_w.randint(0, 3)),
        ], fill=255)
        sp = Image.new("RGBA", (sw_b, sh_b), (0, 0, 0, 0))
        sp.paste(piece, (0, 0), pm)
        sp = sp.rotate(srot, resample=Image.Resampling.BICUBIC, expand=True)
        sp_pad = Image.new("RGBA", (sp.width + 24, sp.height + 24), (0, 0, 0, 0))
        sp_pad.paste(sp, (12, 12), sp)
        sp_blur = _directional_blur(sp_pad, bdx, bdy, taps=5)
        tmp_w = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        tmp_w.paste(sp_blur, (int(sx - sp_blur.width // 2), int(sy - sp_blur.height // 2)), sp_blur)
        wood_layer = Image.alpha_composite(wood_layer, tmp_w)

    # Heavy billowing reddish-brown & golden-amber rust dust impact burst (strictly ZERO sparks!)
    dust_impact_back = v17._make_fractal_rust_cloud(
        W, H, cx=impact_cx - 10, cy=impact_cy - 45, rad_x=295, rad_y=235, seed=1831, density=1.18, lamp_xy=(1000, 140), blur_r=4.8
    )
    dust_impact_mid = v17._make_fractal_rust_cloud(
        W, H, cx=impact_cx - 35, cy=impact_cy + 15, rad_x=220, rad_y=165, seed=1832, density=1.05, lamp_xy=(1000, 180), blur_r=3.6
    )
    dust_impact_front = v17._make_fractal_rust_cloud(
        W, H, cx=impact_cx - 25, cy=impact_cy + 25, rad_x=215, rad_y=155, seed=1833, density=0.68, lamp_xy=(1000, 200), blur_r=4.2
    )
    dust_floor_jolt = v17._make_fractal_rust_cloud(
        W, H, cx=915, cy=565, rad_x=220, rad_y=95, seed=1834, density=0.60, lamp_xy=(980, 420), blur_r=7.0
    )

    # Crisp dark oxidized rust grit flakes & mill-scale chunks (fine realistic scale, strictly ZERO sparks!)
    flake_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(flake_layer)
    rng_f = random.Random(1838)
    for i in range(320):
        if i < 215:
            ang = rng_f.uniform(-math.pi * 0.95, 0.25)
            rad = abs(rng_f.gauss(0, 110))
            fx = impact_cx - 15 + math.cos(ang) * rad * 1.22
            fy = impact_cy - 10 + math.sin(ang) * rad * 0.92
        else:
            fx = rng_f.gauss(impact_cx - 65, 92)
            fy = rng_f.uniform(impact_cy - 10, 620)
        r_p = rng_f.random()
        if r_p < 0.76:
            sz = rng_f.uniform(0.65, 1.75)
        elif r_p < 0.95:
            sz = rng_f.uniform(1.75, 2.7)
        else:
            sz = rng_f.uniform(2.7, 3.6)
        n_v = rng_f.randint(4, 6)
        pts = []
        elong = rng_f.uniform(0.6, 1.65)
        rot_a = rng_f.uniform(0, math.pi)
        for k in range(n_v):
            a = 2 * math.pi * k / n_v + rng_f.uniform(-0.35, 0.35)
            rv = sz * rng_f.uniform(0.55, 1.15)
            px_v = math.cos(a) * rv
            py_v = math.sin(a) * rv * elong
            pts.append((fx + px_v * math.cos(rot_a) - py_v * math.sin(rot_a),
                        fy + px_v * math.sin(rot_a) + py_v * math.cos(rot_a)))
        sh = rng_f.randint(14, 50)
        fd.polygon(pts, fill=(sh + rng_f.randint(4, 15), int(sh * 0.56), int(sh * 0.32), rng_f.randint(155, 240)))

    flake_layer = flake_layer.filter(ImageFilter.GaussianBlur(radius=0.45))

    out = base_plate.copy()
    out = Image.alpha_composite(out, pipes_back_layer)
    out = Image.alpha_composite(out, dust_impact_back)
    out = Image.alpha_composite(out, dust_impact_mid)
    out = Image.alpha_composite(out, bloom_dof)
    out = Image.alpha_composite(out, pipes_front_layer)
    out = Image.alpha_composite(out, wood_layer)
    out = Image.alpha_composite(out, dust_impact_front)
    out = Image.alpha_composite(out, dust_floor_jolt)
    out = Image.alpha_composite(out, flake_layer)

    grain_mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(grain_mask).rectangle([440, 80, W, 650], fill=200)
    out_rgb = add_35mm_grain(out.convert("RGB"), grain_mask, strength=5.0, seed=1836)
    out_rgb.save(out_path, "PNG")
    print(f"Rendered SH18_end -> {out_path}")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "both"
    if mode in ("start", "both"):
        render_sh18_start(os.path.join(ASSETS_DIR, "keyframes", "SH18_start.png"))
    if mode in ("end", "both"):
        render_sh18_end(os.path.join(ASSETS_DIR, "keyframes", "SH18_end.png"))
