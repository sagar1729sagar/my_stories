#!/usr/bin/env python3
"""
Self-contained Python (Pillow) VFX compositing pipeline for SH19 (28Q):
  - SH19_start.png: Exact locked-camera continuation of SH18_end.png on LOC_02:
      * Exact same ~90-degree foreshortened 3D 6m steel bloom from SH18_end.png,
        now sliding & plunging ~115px further downward off the crushed right pipe
        stack toward its flat concrete impact (both broken choker sling tails
        whipping loosely upward in rust dust, zero sparks).
      * Destabilized towering right steel pipe stack continues shedding displaced
        heavy 25cm hollow steel pipes down the slope & across the concrete floor.
      * Exact continuity on fallen zero-PPE Raju: preserved fully on the concrete
        floor in his fallen position from SH16_start / SH18_end with BOTH legs and
        BOTH worn brown Indian leather chappals touching the ground.
      * PPE-driven escape contrast: Full-PPE Hero Rigger (yellow hard hat, clear
        safety goggles, steel-toe boots) has sprung up from behind Raju and sprints
        clear toward safe screen-left, escaping the collapsing right steel pipes.
  - SH19_end.png: Freed bloom slams flat onto concrete floor (THUD) erupting an
    enormous golden-amber dust wall surging right-to-left across fallen Raju's
    unprotected eyes while Hero Rigger reaches safety on far screen-left.

Inputs (all locked in repo):
  - preViz/assets/locations/LOC_02_yard_profile_axis.png
  - preViz/assets/keyframes/SH16_start.png (Pixel-aligned fallen Raju on LOC_02 floor)
  - preViz/assets/keyframes/SH14_start.png (Hero Rigger full-stride sprint left)
  - preViz/assets/keyframes/SH12_start.png (Exact ~90-deg 3D foreshortened steel bloom)
  - preViz/assets/keyframes/SH10_end.png (Frayed broken wire-rope tails)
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
import vfx_sh18_bloom_impact as v18


def _erode_and_despill_lower(src_rgba, mask, y_start, protect_boxes=()):
    """Remove pale warm-tan concrete halo pixels outside dark trousers/boots while preserving protected boxes."""
    W, H = src_rgba.size
    mask_eroded = mask.filter(ImageFilter.MinFilter(3))
    px_s, px_m = src_rgba.load(), mask_eroded.load()
    for y in range(y_start, H):
        for x in range(W):
            if px_m[x, y] == 0:
                continue
            in_prot = False
            for (x0, y0, x1, y1) in protect_boxes:
                if x0 <= x <= x1 and y0 <= y <= y1:
                    in_prot = True
                    break
            if in_prot:
                continue
            r, g, b, _ = px_s[x, y]
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            warm = r - b
            if lum > 88 and warm > 16:
                px_m[x, y] = 0
            elif lum > 68 and warm > 16:
                px_m[x, y] = int(px_m[x, y] * (88 - lum) / 20.0)
    return mask_eroded.filter(ImageFilter.GaussianBlur(radius=0.9))


def extract_hero_rigger_sprint(sh14s_rgba):
    """Extract the full-PPE Hero Rigger mid-sprint to screen-left from SH14_start.png with zero floor halo."""
    rigger_poly = [
        (804, 360), (824, 342), (851, 346), (863, 365), (864, 382),
        (859, 392), (880, 412), (902, 448), (916, 490), (928, 520),
        (935, 548), (964, 588), (998, 622), (1030, 662), (1038, 682),
        (1025, 703), (1008, 706), (1002, 684), (984, 662), (945, 625),
        (900, 592), (878, 570),
        (864, 576), (854, 608), (863, 646), (877, 678), (872, 691),
        (828, 692), (820, 678), (834, 662), (830, 635), (818, 595),
        (818, 562), (836, 535), (848, 515),
        (835, 480), (828, 452), (802, 442), (778, 426), (767, 412),
        (771, 398), (794, 407), (822, 406), (816, 396), (810, 386),
        (806, 372), (799, 368),
    ]
    mask = Image.new("L", sh14s_rgba.size, 0)
    ImageDraw.Draw(mask).polygon(rigger_poly, fill=255)
    mask = _erode_and_despill_lower(sh14s_rgba, mask, y_start=515, protect_boxes=[(995, 650, 1042, 710)])
    cut = Image.new("RGBA", sh14s_rgba.size, (0, 0, 0, 0))
    cut.paste(sh14s_rgba, (0, 0), mask)
    bb = cut.getbbox()
    return cut.crop(bb), bb


def composite_fallen_raju_only_from_sh16(plate_rgba, sh16s_rgba):
    """
    Composite ONLY pixel-aligned fallen Raju (fully on the floor, BOTH legs and BOTH worn brown
    leather chappals touching the concrete floor + natural concrete floor dust) from SH16_start.png
    onto the LOC_02 plate — cleanly excluding the crouched Hero Rigger behind him (since Hero Rigger
    has sprung up and sprinted clear to safe screen-left!).
    """
    W, H = plate_rgba.size
    # Soft floor-and-Raju mask covering ALL of fallen Raju + both legs + both chappals + floor dust,
    # while tightly carving OUT the crouched Hero Rigger (x=590..775, y=375..602) & his glove on Raju's hip!
    mask = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(mask)
    # 1) Full lower floor & both fallen legs + chappals + concrete dust (x=370..925, y=560..715)
    d.polygon([
        (375, 575), (585, 560), (636, 568), (710, 588), (792, 616),
        (925, 622), (930, 715), (370, 715),
    ], fill=255)
    # 2) Raju's upper body, head, slate-blue shirt, both arms & left hand (excluding Hero Rigger's glove at x>614!)
    d.polygon([
        (456, 488), (470, 456), (512, 454), (534, 484), (558, 485),
        (595, 488), (626, 498), (636, 514), (622, 530), (610, 556),
        (615, 572), (590, 595), (432, 650), (420, 575), (452, 520),
    ], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(radius=3.5))

    # Also apply a slightly sharper inner mask around Raju's head/shirt/hands so there is zero edge ghost
    sharp_mask = Image.new("L", (W, H), 0)
    sd = ImageDraw.Draw(sharp_mask)
    sd.polygon([
        (462, 488), (474, 458), (510, 456), (532, 486), (558, 487),
        (595, 490), (624, 500), (632, 514), (618, 528), (607, 554),
        (612, 568), (586, 590), (445, 635), (436, 572), (456, 522),
    ], fill=255)
    sharp_mask = sharp_mask.filter(ImageFilter.GaussianBlur(radius=1.1))

    # Merge: use sharp mask on upper silhouette (y < 570) and smooth dust-blended mask on concrete floor (y >= 570)
    final_mask = Image.new("L", (W, H), 0)
    pm, psm, pfm = mask.load(), sharp_mask.load(), final_mask.load()
    for y in range(445, 720):
        for x in range(365, 935):
            if y < 562:
                pfm[x, y] = psm[x, y]
            elif y < 582:
                t = (y - 562) / 20.0
                pfm[x, y] = int(psm[x, y] * (1.0 - t) + pm[x, y] * t)
            else:
                pfm[x, y] = pm[x, y]

    # Clean tiny sliver of Rigger's grey glove edge on Raju's hip (around x=606..626, y=545..572) using Raju's own shirt shadow
    sh16_clean = sh16s_rgba.copy()
    hip_patch = sh16s_rgba.crop((572, 558, 602, 584))
    hp_mask = Image.new("L", hip_patch.size, 0)
    ImageDraw.Draw(hp_mask).ellipse([2, 2, 28, 24], fill=255)
    sh16_clean.paste(hip_patch, (598, 554), hp_mask.filter(ImageFilter.GaussianBlur(radius=3.0)))

    out = plate_rgba.copy()
    out.paste(sh16_clean, (0, 0), final_mask)
    return out


def _make_concrete_floor_dust(width, height, cx, cy, rad_x, rad_y, seed, density=0.45):
    """Subtle neutral dusty grey-amber concrete floor dust matching LOC_02 concrete floor."""
    cloud = v17._make_fractal_rust_cloud(
        width, height, cx=cx, cy=cy, rad_x=rad_x, rad_y=rad_y, seed=seed, density=density, lamp_xy=(cx, cy - 120), blur_r=8.5
    )
    r, g, b, a = cloud.split()
    r = r.point(lambda p: int(p * 0.80))
    g = g.point(lambda p: min(255, int(p * 0.98)))
    b = b.point(lambda p: min(255, int(p * 1.48)))
    return Image.merge("RGBA", (r, g, b, a))


def build_destabilized_pipe_stack(loc02_rgba, stage="start"):
    """
    Continue the cratered, buckling, pipe-shedding right pipe stack directly from SH18_end.png.
    """
    W, H = loc02_rgba.size
    plate = loc02_rgba.copy()
    pipe_a_img, pipe_a_bb = v18._extract_pipe_polygon(
        loc02_rgba, [(972, 355), (1270, 274), (1278, 326), (978, 372)], mouth_circle=(1274, 300, 27, 27)
    )
    pipe_b_img, pipe_b_bb = v18._extract_pipe_polygon(
        loc02_rgba, [(948, 384), (1232, 336), (1236, 388), (953, 405)], mouth_circle=(1234, 362, 27, 27)
    )
    pipe_c_img, pipe_c_bb = v18._extract_pipe_polygon(
        loc02_rgba, [(912, 408), (1170, 376), (1175, 428), (916, 434)], mouth_circle=(1173, 402, 27, 27)
    )
    pipe_d_img, pipe_d_bb = v18._extract_pipe_polygon(
        loc02_rgba, [(844, 506), (1006, 575), (990, 619), (842, 526)], mouth_circle=(1002, 598, 25, 25)
    )

    wall_patch = ImageEnhance.Brightness(loc02_rgba.crop((680, 248, 965, 358)).convert("RGB")).enhance(0.82)
    crater_mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(crater_mask).polygon([(960, 345), (1295, 266), (1308, 322), (968, 375)], fill=255)
    crater_mask = crater_mask.filter(ImageFilter.GaussianBlur(radius=6))
    wall_full = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    wall_full.paste(wall_patch.resize((360, 130), Image.Resampling.BICUBIC), (955, 255))
    plate.paste(wall_full, (0, 0), crater_mask)

    cavity = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(cavity).ellipse([950, 285, 1280, 425], fill=(8, 5, 3, 145))
    plate = Image.alpha_composite(plate, cavity.filter(ImageFilter.GaussianBlur(radius=28)))

    def paste_pipe(dst, p_img, orig_bb, dx, dy, rot_deg, blur_vec=(0, 0), shadow_off=(0, 14)):
        p = p_img.rotate(rot_deg, resample=Image.Resampling.BICUBIC, expand=True)
        if blur_vec != (0, 0):
            p = v18._directional_blur(p, blur_vec[0], blur_vec[1], taps=5)
        cx = (orig_bb[0] + orig_bb[2]) * 0.5 + dx
        cy = (orig_bb[1] + orig_bb[3]) * 0.5 + dy
        px0, py0 = int(cx - p.width * 0.5), int(cy - p.height * 0.5)
        sh = v18._make_drop_shadow(p, offset=shadow_off, alpha_scale=0.60, blur_r=11)
        tmp_sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        tmp_sh.paste(sh, (px0 - 30, py0 - 30), sh)
        dst = Image.alpha_composite(dst, tmp_sh)
        tmp_p = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        tmp_p.paste(p, (px0, py0), p)
        return Image.alpha_composite(dst, tmp_p)

    shift_extra = 0 if stage == "start" else 22
    plate = paste_pipe(plate, pipe_a_img, pipe_a_bb, dx=+26, dy=-12 + shift_extra // 2, rot_deg=-10.0, blur_vec=(3, 4), shadow_off=(4, 14))
    plate = paste_pipe(plate, pipe_b_img, pipe_b_bb, dx=-90 - shift_extra, dy=+56 + shift_extra, rot_deg=+17.0, blur_vec=(-8, 7), shadow_off=(-6, 16))
    plate = paste_pipe(plate, pipe_c_img, pipe_c_bb, dx=-110 - shift_extra, dy=+86 + shift_extra, rot_deg=+12.0, blur_vec=(-9, 7), shadow_off=(-8, 16))
    plate = paste_pipe(plate, pipe_d_img, pipe_d_bb, dx=-58 - shift_extra, dy=+14 + shift_extra // 3, rot_deg=+4.0, blur_vec=(-7, 2), shadow_off=(-4, 10))
    return plate


def render_sh19_start(out_path):
    """
    Render SH19_start.png:
      - Exact ~90-deg foreshortened 3D bloom from SH18_end.png dropping further downward off the
        crushed right pipe stack toward its flat concrete impact (continuous orientation & position!).
      - Raju preserved FULLY on the concrete floor in his exact fallen position from SH16_start/SH18_end
        with BOTH legs and BOTH brown Indian leather chappals touching the ground.
      - Full-PPE Hero Rigger springing away & sprinting clear to safe screen-left.
    """
    loc02 = Image.open(os.path.join(ASSETS_DIR, "locations", "LOC_02_yard_profile_axis.png")).convert("RGBA")
    sh16s = Image.open(os.path.join(ASSETS_DIR, "keyframes", "SH16_start.png")).convert("RGBA")
    sh14s = Image.open(os.path.join(ASSETS_DIR, "keyframes", "SH14_start.png")).convert("RGBA")
    sh12s = Image.open(os.path.join(ASSETS_DIR, "keyframes", "SH12_start.png")).convert("RGBA")
    sh10e = Image.open(os.path.join(ASSETS_DIR, "keyframes", "SH10_end.png")).convert("RGBA")
    W, H = loc02.size

    # 1. Start with cratered & pipe-shedding right pipe stack on exact LOC_02 axis (matching SH18_end)
    plate = build_destabilized_pipe_stack(loc02, stage="start")

    # Lingering reddish-brown rust dust haze over destabilized right pipe stack (from SH18_end impact)
    dust_stack_linger = v17._make_fractal_rust_cloud(
        W, H, cx=1120, cy=360, rad_x=275, rad_y=215, seed=1901, density=0.68, lamp_xy=(1000, 120), blur_r=5.8
    )
    plate = Image.alpha_composite(plate, dust_stack_linger)

    # 2. FULL-PPE HERO RIGGER SPRINTING CLEAR TO SAFE SCREEN-LEFT!
    rigger_img, _ = extract_hero_rigger_sprint(sh14s)
    rw, rh = int(rigger_img.width * 0.84), int(rigger_img.height * 0.84)
    rigger_s = rigger_img.resize((rw, rh), Image.Resampling.LANCZOS)
    rigger_s = v18._directional_blur(rigger_s, -2.2, 0, taps=3)
    rx_pos, ry_pos = 165, 372  # Sprinting hard to safe far screen-left, cleanly clear of fallen Raju!

    rig_shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(rig_shadow).ellipse([rx_pos + 30, ry_pos + rh - 22, rx_pos + rw - 10, ry_pos + rh + 14], fill=(10, 8, 5, 145))
    plate = Image.alpha_composite(plate, rig_shadow.filter(ImageFilter.GaussianBlur(radius=14)))

    rig_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rig_layer.paste(rigger_s, (rx_pos, ry_pos), rigger_s)
    plate = Image.alpha_composite(plate, rig_layer)

    boot_dust = _make_concrete_floor_dust(W, H, cx=rx_pos + rw * 0.65, cy=ry_pos + rh - 14, rad_x=135, rad_y=38, seed=1902, density=0.52)
    plate = Image.alpha_composite(plate, boot_dust)

    # 3. ZERO-PPE RAJU FULLY ON THE CONCRETE FLOOR IN EXACT FALLEN POSITION (BOTH LEGS TOUCHING GROUND!)
    plate = composite_fallen_raju_only_from_sh16(plate, sh16s)

    # 4. EXACT SAME ~90-DEGREE FORESHORTENED 3D STEEL BLOOM FROM SH18_end.png CONTINUING ITS DROP!
    # In SH18_end.png: TL=(478, 92), TR=(1196, 312), BR=(1192, 384), BL=(482, 282).
    # Now ~0.35s later in SH19_start.png: the EXACT same 3D bloom has dropped ~110px downward off the
    # crushed pipe stack toward the concrete floor right-of-center (front nose sliding slightly rightward
    # to clear Raju's head cleanly while back end drops down to y=402..474 right above the concrete aisle!).
    bloom_cut, tail_cut = v18.extract_3d_bloom_and_front_tail(sh12s)
    src_quad = [(590, 396), (1085, 284), (1087, 336), (596, 565)]
    dst_quad = [
        (542, 206),   # TL: Same ~90-deg square-cut front nose, dropped ~114px from SH18_end, clear above Raju!
        (1190, 400),  # TR: Back end sliding & plunging downward off the crushed pipe stack
        (1186, 472),  # BR: ~1m above the concrete floor right-of-center, poised for flat crash in SH19_end!
        (546, 388),   # BL: Front nose bottom-left (stays cleanly above fallen Raju's head at y=454!)
    ]
    coeffs = v18.find_perspective_coeffs(src_quad, dst_quad)
    inv_coeffs = v18.find_perspective_coeffs(dst_quad, src_quad)
    warped_bloom = bloom_cut.transform((W, H), Image.Transform.PERSPECTIVE, coeffs, resample=Image.Resampling.BICUBIC)

    front_tail_attach = v18.apply_homog(inv_coeffs, 592, 436)
    back_collar_top = v18.apply_homog(inv_coeffs, 1014, 292)

    # Front broken sling tail trailing upward/left in freefall airflow (matching SH18_end!)
    tail_crop = tail_cut.crop((460, 420, 606, 548))
    t_pad = Image.new("RGBA", (280, 280), (0, 0, 0, 0))
    t_pad.paste(tail_crop, (70, 70), tail_crop)
    t_rot = t_pad.rotate(-22.0, resample=Image.Resampling.BICUBIC, center=(70 + 132, 70 + 14))
    t_scaled = t_rot.resize((int(t_rot.width * 1.05), int(t_rot.height * 1.05)), Image.Resampling.LANCZOS)
    anc_x, anc_y = int((70 + 132) * 1.05), int((70 + 14) * 1.05)
    front_tail_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    front_tail_layer.paste(
        t_scaled, (int(front_tail_attach[0] - anc_x - 6), int(front_tail_attach[1] - anc_y + 8)), t_scaled
    )

    # Back broken sling tail whipping upward behind the plunging back end (matching SH18_end!)
    w_rot, w_anc = v18.build_back_snapped_whip(sh10e, scale=0.52, rot_deg=44.0)
    back_whip_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    back_whip_layer.paste(
        w_rot, (int(back_collar_top[0] - w_anc[0] + 6), int(back_collar_top[1] - w_anc[1] + 8)), w_rot
    )

    bloom_assembled = Image.alpha_composite(front_tail_layer, warped_bloom)
    bloom_assembled = Image.alpha_composite(back_whip_layer, bloom_assembled)
    # Strong downward freefall motion blur (10px vertical) + identical 35mm progressive foreground DOF!
    bloom_mb = v18._directional_blur(bloom_assembled, 0, 10, taps=7)
    bloom_dof = v18.apply_bloom_dof_and_grade(bloom_mb)

    # Looming dark floor shadow beneath the plummeting 6-ton bloom
    bloom_shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(bloom_shadow).polygon([
        (600, 560), (1160, 550), (1185, 635), (620, 645),
    ], fill=(8, 6, 4, 130))
    bloom_shadow = bloom_shadow.filter(ImageFilter.GaussianBlur(radius=28))

    # Trailing reddish-brown rust dust wake behind the plunging bloom (strictly ZERO sparks!)
    dust_wake = v17._make_fractal_rust_cloud(
        W, H, cx=935, cy=340, rad_x=275, rad_y=145, seed=1904, density=0.56, lamp_xy=(1000, 130), blur_r=6.0
    )

    out = Image.alpha_composite(plate, bloom_shadow)
    out = Image.alpha_composite(out, dust_wake)
    out = Image.alpha_composite(out, bloom_dof)

    grain_mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(grain_mask).rectangle([150, 180, W, 740], fill=190)
    out_rgb = v18.add_35mm_grain(out.convert("RGB"), grain_mask, strength=4.8, seed=1905)
    out_rgb.save(out_path, "PNG")
    print(f"Rendered SH19_start -> {out_path}")


def _make_industrial_dust_wall(width, height, cx, cy, rad_x, rad_y, seed, density=1.0, lamp_xy=(950, 120), blur_r=4.8, warm_mix=0.55):
    """
    Build a dense billowing practical-SFX industrial grey-amber dust shockwave cloud
    (blending dusty grey concrete mortar powder + warm sodium-vapor golden-amber backlight, zero sparks).
    """
    rng = random.Random(seed)
    octaves = [(8, 0.44), (18, 0.30), (40, 0.18), (84, 0.08)]
    bx0 = max(0, int(cx - rad_x * 1.45))
    by0 = max(0, int(cy - rad_y * 1.45))
    bx1 = min(width, int(cx + rad_x * 1.45))
    by1 = min(height, int(cy + rad_y * 1.45))
    bw, bh = bx1 - bx0, by1 - by0
    if bw <= 0 or bh <= 0:
        return Image.new("RGBA", (width, height), (0, 0, 0, 0))

    noise_imgs = []
    for grid_n, wt in octaves:
        gw = max(4, int(bw / (280.0 / grid_n)))
        gh = max(4, int(bh / (280.0 / grid_n)))
        g_img = Image.new("L", (gw, gh))
        g_img.putdata([rng.randint(0, 255) for _ in range(gw * gh)])
        noise_imgs.append((g_img.resize((bw, bh), Image.Resampling.BICUBIC).load(), wt))

    lobe_img = Image.new("L", (6, 6))
    lobe_img.putdata([rng.randint(85, 255) for _ in range(36)])
    lobe_px = lobe_img.resize((bw, bh), Image.Resampling.BICUBIC).load()

    cloud = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    p_out = cloud.load()
    lx, ly = lamp_xy

    for y in range(bh):
        gy = by0 + y
        dy_n = (gy - cy) / float(rad_y)
        for x in range(bw):
            gx = bx0 + x
            dx_n = (gx - cx) / float(rad_x)
            lobe = 0.72 + 0.46 * (lobe_px[x, y] / 255.0)
            dist = math.hypot(dx_n, dy_n) / lobe
            if dist >= 1.0:
                continue
            env = (1.0 - dist * dist) ** 1.20
            n_val = 0.0
            for px_n, wt in noise_imgs:
                n_val += (px_n[x, y] / 255.0) * wt

            turb = max(0.0, min(1.0, (n_val - 0.14) / 0.64))
            core_boost = max(0.0, 1.0 - math.hypot(dx_n * 1.35, dy_n * 1.35)) * 0.42
            alpha_f = min(1.0, (turb * 0.88 + core_boost) * env * density)
            if alpha_f < 0.015:
                continue

            d_lamp = math.hypot((gx - lx) / 420.0, (gy - ly) / 360.0)
            backlight = max(0.0, min(1.0, 1.0 - d_lamp * 0.65)) ** 1.15

            t_col = min(1.0, 0.35 * turb + 0.65 * backlight)
            r_sh, g_sh, b_sh = 112, 86, 62
            r_hi, g_hi, b_hi = int(198 + 26 * warm_mix), int(146 + 18 * warm_mix), int(94 - 16 * warm_mix)
            rr = int(r_sh + (r_hi - r_sh) * t_col)
            gg = int(g_sh + (g_hi - g_sh) * t_col)
            bb = int(b_sh + (b_hi - b_sh) * t_col)

            grain = rng.randint(-6, 6)
            p_out[gx, gy] = (
                max(0, min(228, rr + grain)),
                max(0, min(176, gg + int(grain * 0.7))),
                max(0, min(120, bb + int(grain * 0.5))),
                int(242 * alpha_f),
            )
    return cloud.filter(ImageFilter.GaussianBlur(radius=blur_r))


def render_sh19_end(out_path):
    """
    Exact locked-camera continuation of SH19_start.png:
      - Deafening flat THUD: the exact ~90-deg 3D steel bloom slams flat & heavy onto the
        concrete floor right-of-center cleanly behind/right of fallen zero-PPE Raju.
      - Enormous dense billowing golden-amber & grey industrial dust shockwave wall blasts
        upward and Right -> Left, swallowing the destabilized right pipe stack and surging
        straight across fallen Raju's unprotected eyes (zero sparks).
      - Full-PPE Hero Rigger has escaped all the way to safe far screen-left behind/beside
        the low left stacks, completely clear of the collapsing pipes.
    """
    loc02 = Image.open(os.path.join(ASSETS_DIR, "locations", "LOC_02_yard_profile_axis.png")).convert("RGBA")
    sh16s = Image.open(os.path.join(ASSETS_DIR, "keyframes", "SH16_start.png")).convert("RGBA")
    sh14s = Image.open(os.path.join(ASSETS_DIR, "keyframes", "SH14_start.png")).convert("RGBA")
    sh12s = Image.open(os.path.join(ASSETS_DIR, "keyframes", "SH12_start.png")).convert("RGBA")
    sh10e = Image.open(os.path.join(ASSETS_DIR, "keyframes", "SH10_end.png")).convert("RGBA")
    W, H = loc02.size

    plate = build_destabilized_pipe_stack(loc02, stage="end")

    # 1. Full-PPE Hero Rigger reaches safety on far screen-left!
    rigger_img, _ = extract_hero_rigger_sprint(sh14s)
    rw, rh = int(rigger_img.width * 0.80), int(rigger_img.height * 0.80)
    rigger_s = rigger_img.resize((rw, rh), Image.Resampling.LANCZOS)
    rigger_s = v18._directional_blur(rigger_s, -2.0, 0, taps=3)
    rx_pos, ry_pos = 34, 384

    rig_shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(rig_shadow).ellipse([rx_pos + 25, ry_pos + rh - 22, rx_pos + rw - 10, ry_pos + rh + 12], fill=(10, 8, 5, 140))
    plate = Image.alpha_composite(plate, rig_shadow.filter(ImageFilter.GaussianBlur(radius=14)))
    rig_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rig_layer.paste(rigger_s, (rx_pos, ry_pos), rigger_s)
    plate = Image.alpha_composite(plate, rig_layer)

    # 2. Zero-PPE Raju preserved fully fallen on the concrete floor (both legs & chappals touching ground)
    plate = composite_fallen_raju_only_from_sh16(plate, sh16s)

    # 3. Massive back billowing dust wall rising skyward & swallowing the right pipe stack
    dust_back_pillar = _make_industrial_dust_wall(
        W, H, cx=1020, cy=395, rad_x=380, rad_y=295, seed=1921, density=1.08, lamp_xy=(1000, 80), blur_r=5.5, warm_mix=0.65
    )
    dust_back_left_surge = _make_industrial_dust_wall(
        W, H, cx=690, cy=465, rad_x=340, rad_y=230, seed=1922, density=0.82, lamp_xy=(550, 90), blur_r=6.5, warm_mix=0.55
    )
    plate = Image.alpha_composite(plate, dust_back_pillar)
    plate = Image.alpha_composite(plate, dust_back_left_surge)

    # 4. Exact ~90-deg 3D steel bloom: newly cut back end RESTING ON TOP OF the disrupted right pipe stack,
    #    other (front free) end SLAMMED ONTO THE FOREGROUND CONCRETE FLOOR cleanly to the RIGHT of and
    #    angled AWAY FROM RAJU (Raju's rightmost chappal toe ends at x=885; bloom starts cleanly right at x=920!).
    bloom_cut, _ = v18.extract_3d_bloom_and_front_tail(sh12s)
    src_quad = [(590, 396), (1085, 284), (1087, 336), (596, 565)]
    dst_quad = [
        (922, 514),   # TL: Front scarred square-cut nose slammed onto foreground-right concrete floor (AWAY from Raju!)
        (1272, 368),  # TR: Newly cut back end resting UP ON TOP OF the disrupted right pipe stack!
        (1268, 434),  # BR: Back end seated solidly onto the disrupted upper-middle pipe tiers
        (926, 704),   # BL: Front bottom slammed flat & heavy onto the foreground concrete floor (cleanly right of x=885!)
    ]
    coeffs = v18.find_perspective_coeffs(src_quad, dst_quad)
    inv_coeffs = v18.find_perspective_coeffs(dst_quad, src_quad)
    warped_bloom = bloom_cut.transform((W, H), Image.Transform.PERSPECTIVE, coeffs, resample=Image.Resampling.BICUBIC)

    back_collar_top = v18.apply_homog(inv_coeffs, 1014, 292)
    w_rot_r, w_anc_r = v18.build_back_snapped_whip(sh10e, scale=0.46, rot_deg=28.0)
    back_whip_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    back_whip_layer.paste(w_rot_r, (int(back_collar_top[0] - w_anc_r[0] + 4), int(back_collar_top[1] - w_anc_r[1] + 6)), w_rot_r)

    bloom_grounded = Image.alpha_composite(back_whip_layer, warped_bloom)
    # Subtle 3px vertical impact shudder on the slammed steel bloom
    bloom_shudder = v18._directional_blur(bloom_grounded, 0, 3, taps=3)
    rgb_b = bloom_shudder.convert("RGB")
    rgb_b = ImageEnhance.Brightness(rgb_b).enhance(0.92)
    rgb_b = ImageEnhance.Contrast(rgb_b).enhance(1.08)
    rr, gg, bb = rgb_b.split()
    rr = rr.point(lambda p: min(255, int(p * 1.06)))
    bb = bb.point(lambda p: int(p * 0.88))
    bloom_final = Image.merge("RGBA", (rr, gg, bb, bloom_shudder.split()[3]))

    # Heavy seismic contact shadow directly beneath the slammed foreground-right floor end + shadow on pipe stack
    contact_shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    csd = ImageDraw.Draw(contact_shadow)
    csd.ellipse([900, 665, 1185, 758], fill=(6, 4, 2, 220))
    csd.ellipse([1120, 415, 1300, 505], fill=(6, 4, 2, 165))
    plate = Image.alpha_composite(plate, contact_shadow.filter(ImageFilter.GaussianBlur(radius=18)))
    plate = Image.alpha_composite(plate, bloom_final)

    # 5. Enormous foreground billowing golden-amber & grey dust shockwave wall MAINTAINED,
    #    blasting out from the slammed floor end and surging Right -> Left across fallen zero-PPE Raju!
    dust_shock_base = _make_industrial_dust_wall(
        W, H, cx=975, cy=615, rad_x=375, rad_y=165, seed=1923, density=1.18, lamp_xy=(950, 320), blur_r=4.6, warm_mix=0.52
    )
    dust_right_wall = _make_industrial_dust_wall(
        W, H, cx=1115, cy=455, rad_x=315, rad_y=250, seed=1924, density=0.92, lamp_xy=(1000, 140), blur_r=5.2, warm_mix=0.72
    )
    dust_blind_raju = _make_industrial_dust_wall(
        W, H, cx=635, cy=525, rad_x=295, rad_y=195, seed=1925, density=0.72, lamp_xy=(550, 220), blur_r=6.8, warm_mix=0.62
    )
    dust_lead_tongue = _make_industrial_dust_wall(
        W, H, cx=395, cy=612, rad_x=200, rad_y=98, seed=1926, density=0.45, lamp_xy=(450, 380), blur_r=8.5, warm_mix=0.45
    )

    # Fine realistic dark concrete chips & mill-scale grit blasted out (strictly ZERO sparks!)
    debris_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(debris_layer)
    rng_d = random.Random(1929)
    for i in range(250):
        if i < 165:
            fx = rng_d.uniform(760, 1290)
            fy = 655 - abs(rng_d.gauss(0, 165))
        else:
            fx = rng_d.uniform(360, 860)
            fy = rng_d.uniform(420, 695)
        r_p = rng_d.random()
        sz = rng_d.uniform(0.65, 1.55) if r_p < 0.78 else (rng_d.uniform(1.55, 2.35) if r_p < 0.96 else rng_d.uniform(2.35, 3.0))
        n_v = rng_d.randint(4, 6)
        pts = []
        rot_a = rng_d.uniform(0, math.pi)
        elong = rng_d.uniform(0.6, 1.65)
        for k in range(n_v):
            a = 2 * math.pi * k / n_v + rng_d.uniform(-0.35, 0.35)
            rv = sz * rng_d.uniform(0.55, 1.15)
            px_v = math.cos(a) * rv
            py_v = math.sin(a) * rv * elong
            pts.append((fx + px_v * math.cos(rot_a) - py_v * math.sin(rot_a),
                        fy + px_v * math.sin(rot_a) + py_v * math.cos(rot_a)))
        sh = rng_d.randint(20, 64)
        dd.polygon(pts, fill=(sh + rng_d.randint(4, 14), int(sh * 0.78), int(sh * 0.56), rng_d.randint(125, 210)))

    debris_layer = debris_layer.filter(ImageFilter.GaussianBlur(radius=0.55))

    out = Image.alpha_composite(plate, dust_shock_base)
    out = Image.alpha_composite(out, dust_right_wall)
    out = Image.alpha_composite(out, dust_blind_raju)
    out = Image.alpha_composite(out, dust_lead_tongue)
    out = Image.alpha_composite(out, debris_layer)

    grain_mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(grain_mask).rectangle([200, 120, W, H], fill=185)
    out_rgb = v18.add_35mm_grain(out.convert("RGB"), grain_mask, strength=4.8, seed=1928)
    out_rgb.save(out_path, "PNG")
    print(f"Rendered SH19_end -> {out_path}")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "both"
    if mode in ("start", "both"):
        render_sh19_start(os.path.join(ASSETS_DIR, "keyframes", "SH19_start.png"))
    if mode in ("end", "both"):
        render_sh19_end(os.path.join(ASSETS_DIR, "keyframes", "SH19_end.png"))
