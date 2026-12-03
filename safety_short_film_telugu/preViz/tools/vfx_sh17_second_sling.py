#!/usr/bin/env python3
"""
Self-contained Python (Pillow) VFX pipeline script for SH17 (2nd Remaining Wire-Rope Sling
Breaks on 60-degree Canted & 60-degree Swiveled Crane Hook).

Inputs (all locked in repo):
  - preViz/assets/keyframes/SH10_start.png
  - preViz/assets/keyframes/SH10_end.png
  - preViz/assets/cgi/CGI_02_snapped_wire_sling.png

Provides reusable helper functions (`build_hookfree_background`, `build_60deg_hook_assembly`,
`build_vertical_left_stub`, `rot_pt`) so `SH17_end.png` can reuse the exact pixel-locked
background, 60-degree canted/swiveled hook assembly, and dead-vertical left stub!
"""

import math
import os
import random
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageOps

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PREVIZ_DIR = os.path.dirname(SCRIPT_DIR)
ASSETS_DIR = os.path.join(PREVIZ_DIR, "assets")

TILT_DEG = 28.0       # Cants hook assembly ~60 deg from horizontal toward screen-right
HOOK_PIVOT = (691, -45)
SWIVEL_SCALE_X = 0.64  # ~60 deg yaw foreshortening of forged hook from slewed bloom


def rot_pt(x, y, cx, cy, deg_ccw):
    th = math.radians(deg_ccw)
    dx, dy = x - cx, y - cy
    return (cx + dx * math.cos(th) + dy * math.sin(th), cy - dx * math.sin(th) + dy * math.cos(th))


def soft_rect_mask(size, margin=20):
    w, h = size
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    d.rectangle([margin, margin, w - margin, h - margin], fill=255)
    return m.filter(ImageFilter.GaussianBlur(radius=margin * 0.65))


def paste_soft(dst, patch, xy, margin=18):
    dst.paste(patch, xy, soft_rect_mask(patch.size, margin))


def inpaint_thin_cable(img_rgb, x0, y0, x1, y1, half_w, sample_off):
    W, H = img_rgb.size
    src = img_rgb.copy()
    ps = src.load()
    pd = img_rgb.load()
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    pad = half_w + 4
    minx = max(0, int(min(x0, x1) - pad))
    maxx = min(W - 1, int(max(x0, x1) + pad))
    miny = max(0, int(min(y0, y1) - pad))
    maxy = min(H - 1, int(max(y0, y1) + pad))
    for y in range(miny, maxy + 1):
        for x in range(minx, maxx + 1):
            rx, ry = x - x0, y - y0
            t = (rx * ux + ry * uy) / L
            if t < -0.01 or t > 1.01:
                continue
            d = rx * nx + ry * ny
            if abs(d) > half_w:
                continue
            tc = max(0.0, min(1.0, t))
            cx, cy = x0 + dx * tc, y0 + dy * tc
            s1x = max(0, min(W - 1, int(round(cx - nx * sample_off))))
            s1y = max(0, min(H - 1, int(round(cy - ny * sample_off))))
            s2x = max(0, min(W - 1, int(round(cx + nx * sample_off))))
            s2y = max(0, min(H - 1, int(round(cy + ny * sample_off))))
            c1, c2 = ps[s1x, s1y], ps[s2x, s2y]
            w2 = (d + half_w) / (2.0 * half_w)
            w1 = 1.0 - w2
            edge_d = min(1.0, (half_w - abs(d)) / 7.0)
            orig = ps[x, y]
            pd[x, y] = (
                int(orig[0] * (1 - edge_d) + (c1[0] * w1 + c2[0] * w2) * edge_d),
                int(orig[1] * (1 - edge_d) + (c1[1] * w1 + c2[1] * w2) * edge_d),
                int(orig[2] * (1 - edge_d) + (c1[2] * w1 + c2[2] * w2) * edge_d),
            )


def build_hookfree_background(sh10s, cgi02):
    """Returns a spotless 1376x768 RGBA warehouse ceiling plate matching SH10 with no hook or cables."""
    W, H = sh10s.size
    cgi02_aligned = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cgi02_aligned.paste(cgi02, (-6, 20))

    plate = sh10s.copy()
    left_clean_mask = Image.new("L", (W, H), 0)
    ld = ImageDraw.Draw(left_clean_mask)
    ld.polygon([(220, 265), (648, 265), (648, 695), (260, 695), (175, 580)], fill=255)
    left_clean_mask = left_clean_mask.filter(ImageFilter.GaussianBlur(radius=18))
    plate.paste(cgi02_aligned, (0, 0), left_clean_mask)
    bg = plate.convert("RGB")

    # Erase left diagonal cable cleanly
    inpaint_thin_cable(bg, 648, 284, 525, 404, half_w=36, sample_off=50)
    inpaint_thin_cable(bg, 528, 400, 260, 608, half_w=23, sample_off=35)
    inpaint_thin_cable(bg, 275, 594, 102, 772, half_w=32, sample_off=46)
    inpaint_thin_cable(bg, 285, 622, 130, 772, half_w=24, sample_off=36)

    # Restore clean bottom haze + left truss
    clean_bot = sh10s.crop((560, 672, 760, 768)).convert("RGB")
    cbm = Image.new("L", clean_bot.size, 0)
    ImageDraw.Draw(cbm).rounded_rectangle([18, 16, 182, 96], radius=28, fill=255)
    bg.paste(clean_bot, (350, 672), cbm.filter(ImageFilter.GaussianBlur(radius=14)))

    # Top yellow crane girder & central ceiling rafters (cable-free patches)
    paste_soft(bg, sh10s.crop((280, 0, 570, 188)).convert("RGB"), (555, 0), margin=24)
    rafter_L = sh10s.crop((250, 168, 515, 360)).convert("RGB")
    rafter_R = sh10s.crop((975, 168, 1265, 395)).convert("RGB")
    paste_soft(bg, rafter_L, (440, 168), margin=20)
    paste_soft(bg, rafter_R, (585, 168), margin=20)
    paste_soft(bg, rafter_R, (745, 168), margin=20)

    p_mid1 = sh10s.crop((1095, 340, 1275, 478)).convert("RGB")
    paste_soft(bg, p_mid1, (755, 340), margin=20)
    paste_soft(bg, p_mid1, (855, 340), margin=20)

    # Crisp central white skylight column
    sky_clean = sh10s.crop((668, 308, 728, 388)).convert("RGB")
    sky_col = Image.new("RGB", (60, 200))
    sky_col.paste(sky_clean, (0, 120))
    sky_col.paste(sky_clean, (0, 40))
    sky_col.paste(sky_clean.crop((0, 40, 60, 80)), (0, 0))
    sk_mask = Image.new("L", (60, 200), 0)
    ImageDraw.Draw(sk_mask).rounded_rectangle([6, 8, 54, 194], radius=8, fill=255)
    bg.paste(sky_col, (668, 188), sk_mask.filter(ImageFilter.GaussianBlur(radius=5)))

    # Clean right-side background bands (removing old right cable completely)
    p_band2 = sh10s.crop((745, 462, 955, 592)).convert("RGB")
    paste_soft(bg, p_band2, (925, 462), margin=20)
    paste_soft(bg, p_band2, (1035, 462), margin=20)
    paste_soft(bg, sh10s.crop((745, 535, 945, 610)).convert("RGB"), (1010, 535), margin=16)

    p_girder_r = sh10s.crop((820, 580, 1055, 666)).convert("RGB")
    paste_soft(bg, p_girder_r, (1045, 580), margin=18)
    paste_soft(bg, p_girder_r, (1155, 580), margin=18)

    p_bot_r = sh10s.crop((870, 650, 1110, 768)).convert("RGB")
    paste_soft(bg, p_bot_r, (1120, 650), margin=18)
    paste_soft(bg, p_bot_r, (1145, 650), margin=18)
    paste_soft(bg, sh10s.crop((960, 665, 1115, 768)).convert("RGB"), (1221, 665), margin=16)

    paste_soft(bg, sh10s.crop((106, 515, 196, 638)).convert("RGB"), (106, 642), margin=12)
    paste_soft(bg, sh10s.crop((275, 585, 395, 768)).convert("RGB"), (175, 585), margin=18)
    return bg.convert("RGBA")


def build_60deg_hook_assembly(sh10s):
    """Returns (assembly_canted_rgba, (saddle_x, saddle_y))."""
    W, H = sh10s.size
    block_mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(block_mask).polygon([
        (588, 0), (795, 0), (795, 70), (758, 175), (722, 200), (656, 200), (620, 175), (588, 70)
    ], fill=255)
    block_cut = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    block_cut.paste(sh10s, (0, 0), block_mask.filter(ImageFilter.GaussianBlur(radius=1.0)))

    hook_box = (615, 155, 768, 322)
    hook_crop = sh10s.crop(hook_box)
    hw, hh = hook_crop.size
    hmask = Image.new("L", (hw, hh), 0)
    hpx, hmpx = hook_crop.load(), hmask.load()
    ImageDraw.Draw(hmask).polygon([
        (668-615, 160-155), (728-615, 160-155), (730-615, 200-155), (756-615, 222-155),
        (758-615, 275-155), (735-615, 310-155), (672-615, 316-155), (624-615, 285-155),
        (616-615, 240-155), (642-615, 198-155),
    ], fill=255)
    for y in range(hh):
        for x in range(hw):
            if hmpx[x, y] == 0:
                continue
            r, g, b, _ = hpx[x, y]
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            gx, gy = x + 615, y + 155
            if lum > 195 and 665 <= gx <= 740 and 192 <= gy <= 274:
                hmpx[x, y] = 0
            elif lum > 165 and 665 <= gx <= 740 and 192 <= gy <= 274:
                hmpx[x, y] = int(255 * (195 - lum) / 30)
            if gy < 230 and gx < 652 and lum < 36:
                hmpx[x, y] = 0
            if gy < 225 and gx > 732 and lum < 38:
                hmpx[x, y] = 0
            if gy > 272 and (gx < 645 or gx > 742) and lum < 56:
                hmpx[x, y] = 0

    hook_cut = Image.new("RGBA", (hw, hh), (0, 0, 0, 0))
    hook_cut.paste(hook_crop, (0, 0), hmask.filter(ImageFilter.GaussianBlur(radius=0.8)))

    swivel_w = int(hw * SWIVEL_SCALE_X)
    hook_swiveled = hook_cut.resize((swivel_w, hh), Image.Resampling.LANCZOS)
    hook_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hook_layer.paste(hook_swiveled, (691 - swivel_w // 2, 156))

    assembly = Image.alpha_composite(hook_layer, block_cut)
    assembly_canted = assembly.rotate(TILT_DEG, resample=Image.Resampling.BICUBIC, center=HOOK_PIVOT)
    saddle = rot_pt(691, 275, HOOK_PIVOT[0], HOOK_PIVOT[1], TILT_DEG)
    return assembly_canted, saddle


def build_vertical_left_stub(sh10e, saddle):
    """Returns already-severed left sling stub hanging dead-vertical under gravity from canted hook saddle."""
    W, H = sh10e.size
    stub_crop_box = (430, 225, 695, 500)
    stub_src = sh10e.crop(stub_crop_box)
    sw, sh = stub_src.size
    stub_mask = Image.new("L", (sw, sh), 0)
    ImageDraw.Draw(stub_mask).polygon([
        (668-430, 240-225), (679-430, 258-225), (558-430, 386-225), (531-430, 359-225), (632-430, 255-225),
    ], fill=255)
    px_s, px_sm = stub_src.load(), stub_mask.load()
    for y in range(sh):
        for x in range(sw):
            gx, gy = x + 430, y + 225
            r, g, b, _ = px_s[x, y]
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            if px_sm[x, y] > 0:
                if (lum > 95 and (r - b) < 16) or lum > 135:
                    px_sm[x, y] = 0
                elif lum > 76 and (r - b) < 14:
                    px_sm[x, y] = int(255 * (95 - lum) / 19)
            if math.hypot(gx - 518, gy - 398) < 64 and 458 <= gx <= 556 and 362 <= gy <= 460:
                if lum < 72 and (r - b) < 38:
                    px_sm[x, y] = 255
                elif lum < 94 and (r - b) < 28:
                    px_sm[x, y] = max(px_sm[x, y], int(255 * (94 - lum) / 22))

    stub_cut = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    stub_cut.paste(stub_src, (0, 0), stub_mask.filter(ImageFilter.GaussianBlur(radius=0.5)))
    stub_canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    stub_canvas.paste(stub_cut, (430, 225))
    stub_vert = stub_canvas.rotate(42, resample=Image.Resampling.BICUBIC, center=(668, 255))
    shift_sx = int(round((saddle[0] - 12) - 668))
    shift_sy = int(round((saddle[1] - 4) - 255))
    stub_final = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    stub_final.paste(stub_vert, (shift_sx, shift_sy))
    return stub_final


def render_sh17_start(out_path):
    sh10s = Image.open(os.path.join(ASSETS_DIR, "keyframes", "SH10_start.png")).convert("RGBA")
    sh10e = Image.open(os.path.join(ASSETS_DIR, "keyframes", "SH10_end.png")).convert("RGBA")
    cgi02 = Image.open(os.path.join(ASSETS_DIR, "cgi", "CGI_02_snapped_wire_sling.png")).convert("RGBA")
    W, H = sh10s.size

    bg_rgba = build_hookfree_background(sh10s, cgi02)
    assembly_canted, saddle = build_60deg_hook_assembly(sh10s)
    stub_final = build_vertical_left_stub(sh10e, saddle)

    # Extract clean right braided cable + mirrored peeling strands ~10cm below right ferrule
    rcable_mask = Image.new("L", (W, H), 0)
    px_s10, px_rcm = sh10s.load(), rcable_mask.load()
    for y in range(230, H):
        for x in range(700, W):
            r, g, b, _ = px_s10[x, y]
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            d_c = abs((y - 245) * 598 - (x - 722) * 523) / math.hypot(598, 523)
            if 710 <= x <= 858 and 234 <= y <= 386 and d_c < 25:
                if x < 805:
                    if lum < 72 and (r - b) > -5:
                        px_rcm[x, y] = 255
                    elif lum < 92 and (r - b) > 8:
                        px_rcm[x, y] = int(255 * (92 - lum) / 20)
                else:
                    if lum < 105:
                        px_rcm[x, y] = 255
                    elif lum < 135 and (r - b) > 10:
                        px_rcm[x, y] = int(255 * (135 - lum) / 30)
            elif x > 845 and d_c < 14.5:
                edge = min(1.0, (14.5 - d_c) / 3.5)
                if lum < 115:
                    px_rcm[x, y] = int(255 * edge)
                elif lum < 145:
                    px_rcm[x, y] = int(255 * edge * (145 - lum) / 30)

    rcable_cut = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rcable_cut.paste(sh10s, (0, 0), rcable_mask.filter(ImageFilter.GaussianBlur(radius=0.5)))

    big_c = Image.new("RGBA", (W + 160, H + 160), (0, 0, 0, 0))
    big_c.paste(rcable_cut, (0, 0))
    seg = rcable_cut.crop((1140, 610, 1320, 760))
    big_c.paste(seg, (1210, 671), seg)

    fray_mirror = ImageOps.mirror(sh10s.crop((300, 380, 540, 620))).rotate(-2.5, resample=Image.Resampling.BICUBIC, expand=False)
    fw, fh = fray_mirror.size
    fray_rgba = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    px_fm, px_fr = fray_mirror.load(), fray_rgba.load()
    for y in range(fh):
        for x in range(fw):
            gx, gy = x + 854, y + 380
            if (gx > 995 and gy < 462) or gy < 425:
                continue
            r, g, b, _ = px_fm[x, y]
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            dist = math.hypot((x - 108) / 86.0, (y - 114) / 86.0)
            if dist > 1.0:
                continue
            radial = max(0.0, min(1.0, (1.0 - dist) / 0.25))
            d_line = abs((y - 54) * 122 - (x - 68) * 116) / math.hypot(122, 116)
            if d_line < 62:
                warmth = r - b
                if lum < 64 and warmth < 42:
                    a_s = 1.0
                elif lum < 88 and warmth < 30:
                    a_s = (88 - lum) / 24.0
                else:
                    a_s = 0.0
                a_out = int(255 * a_s * radial)
                if a_out > 10:
                    px_fr[x, y] = (int(r * 0.92), int(g * 0.90), int(b * 0.90), a_out)

    fray_rgba = Image.merge("RGBA", (*fray_rgba.split()[:3], fray_rgba.split()[3].filter(ImageFilter.GaussianBlur(radius=0.5))))
    big_fray = Image.new("RGBA", big_c.size, (0, 0, 0, 0))
    big_fray.paste(fray_rgba, (854, 380))

    rsling_rot = Image.alpha_composite(big_c, big_fray).rotate(-16.0, resample=Image.Resampling.BICUBIC, center=(722, 245))
    shift_rx = int(round((saddle[0] + 4) - 722))
    shift_ry = int(round((saddle[1] - 2) - 245))
    rsling_final = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rsling_final.paste(rsling_rot, (shift_rx, shift_ry))

    fx0, fy0 = rot_pt(970, 495, 722, 245, -16.0)
    fray_cx, fray_cy = fx0 + shift_rx, fy0 + shift_ry

    dust_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(dust_layer)
    random.seed(60)
    for _ in range(52):
        cx, cy = int(random.gauss(fray_cx, 44)), int(random.gauss(fray_cy, 40))
        rx, ry = random.randint(20, 62), random.randint(15, 48)
        dd.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(182, 112, 56, random.randint(7, 19)))
    dust_layer = dust_layer.filter(ImageFilter.GaussianBlur(radius=24))

    flake_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(flake_layer)
    random.seed(600)
    for _ in range(72):
        fx, fy = int(random.gauss(fray_cx + 4, 30)), random.randint(int(fray_cy - 15), H - 8)
        rx = random.uniform(0.8, 2.2)
        ry = rx * random.uniform(1.1, 2.4)
        fd.ellipse([fx - rx, fy - ry, fx + rx, fy + ry], fill=(random.randint(22, 50), random.randint(14, 30), random.randint(9, 19), random.randint(120, 220)))
    flake_layer = flake_layer.filter(ImageFilter.GaussianBlur(radius=0.7))

    out = bg_rgba.copy()
    out = Image.alpha_composite(out, dust_layer)
    out = Image.alpha_composite(out, assembly_canted)
    out = Image.alpha_composite(out, stub_final)
    out = Image.alpha_composite(out, rsling_final)
    out = Image.alpha_composite(out, flake_layer)
    out.convert("RGB").save(out_path, "PNG")
    print(f"Rendered SH17_start -> {out_path}")


def _extract_right_cable_segment(sh10s, s_min, s_max, fade_start=0.0, fade_end=0.0):
    """Cleanly extract a segment of SH10_start's right braided sling along its axis from (722, 245)."""
    W, H = sh10s.size
    dx_c, dy_c = 598.0, 523.0
    L_c = math.hypot(dx_c, dy_c)
    ux_c, uy_c = dx_c / L_c, dy_c / L_c

    mask = Image.new("L", (W, H), 0)
    px_s, px_m = sh10s.load(), mask.load()
    for y in range(230, H):
        for x in range(700, W):
            rx, ry = x - 722.0, y - 245.0
            s = rx * ux_c + ry * uy_c
            if s < s_min - fade_start or s > s_max + fade_end:
                continue
            d_signed = rx * (-uy_c) + ry * ux_c
            d_c = abs(d_signed)
            r, g, b, _ = px_s[x, y]
            lum = 0.299 * r + 0.587 * g + 0.114 * b

            a_s = 1.0
            if fade_start > 0 and s < s_min:
                a_s = max(0.0, (s - (s_min - fade_start)) / fade_start)
            if fade_end > 0 and s > s_max:
                a_s = min(a_s, max(0.0, ((s_max + fade_end) - s) / fade_end))

            a_px = 0.0
            if s < 112:
                max_pos, max_neg = 16.5, 22.0
                if -max_neg < d_signed < max_pos:
                    margin_d = min(max_pos - d_signed, d_signed + max_neg)
                    edge = min(1.0, margin_d / 3.0)
                    if lum < 68 and (r - b) > -4:
                        a_px = edge
                    elif lum < 88 and (r - b) > 8:
                        a_px = edge * (88 - lum) / 20.0
            elif s < 180:
                max_pos, max_neg = 14.5, 18.0
                if -max_neg < d_signed < max_pos:
                    margin_d = min(max_pos - d_signed, d_signed + max_neg)
                    edge = min(1.0, margin_d / 2.8)
                    if lum < 118:
                        a_px = edge
                    elif lum < 145 and (r - b) > 6:
                        a_px = edge * (145 - lum) / 27.0
            else:
                max_w = 13.5
                if d_c < max_w:
                    edge = min(1.0, (max_w - d_c) / 3.2)
                    if lum < 115:
                        a_px = edge
                    elif lum < 146:
                        a_px = edge * (146 - lum) / 31.0
            a_val = int(255 * a_px * a_s)
            if a_val > 0:
                px_m[x, y] = a_val

    cut = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cut.paste(sh10s, (0, 0), mask.filter(ImageFilter.GaussianBlur(radius=0.5)))
    return cut


def _extract_dark_steel_strands(src_rgba, crop_box, poly_global, bg_blur_radius=16, min_dark_diff=13, max_lum=110, alpha_boost=1.45):
    """Extract razor-sharp dark oiled braided steel strands while rejecting 100% of bright sparks and flat girders."""
    x0, y0, x1, y1 = crop_box
    crop = src_rgba.crop(crop_box)
    cw, ch = crop.size
    blur = crop.filter(ImageFilter.GaussianBlur(radius=bg_blur_radius))

    pmask = Image.new("L", (cw, ch), 0)
    poly_local = [(px - x0, py - y0) for (px, py) in poly_global]
    ImageDraw.Draw(pmask).polygon(poly_local, fill=255)
    pmask = pmask.filter(ImageFilter.GaussianBlur(radius=2.5))

    out = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    p_src, p_blr, p_pm, p_out = crop.load(), blur.load(), pmask.load(), out.load()

    for y in range(ch):
        for x in range(cw):
            pm = p_pm[x, y] / 255.0
            if pm < 0.02:
                continue
            r, g, b, _ = p_src[x, y]
            rb, gb, bb, _ = p_blr[x, y]
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            lum_b = 0.299 * rb + 0.587 * gb + 0.114 * bb
            diff = lum_b - lum
            warmth = r - b

            if lum > max_lum:
                continue

            a_core = 0.0
            if lum < 46 and warmth < 32:
                a_core = 1.0
            elif lum < 68 and warmth < 34 and diff > 8:
                a_core = (68 - lum) / 22.0

            a_strand = 0.0
            if diff > min_dark_diff and warmth < 58:
                a_strand = min(1.0, (diff - min_dark_diff) / 20.0) * min(1.0, (max_lum - lum) / 26.0)

            a = min(1.0, max(a_core, a_strand) * alpha_boost) * pm
            if a > 0.08:
                nr = int(min(130, r * 0.84))
                ng = int(min(120, g * 0.82))
                nb = int(min(115, b * 0.84))
                p_out[x, y] = (nr, ng, nb, int(255 * min(1.0, a)))

    r_c, g_c, b_c, a_c = out.split()
    return Image.merge("RGBA", (r_c, g_c, b_c, a_c.filter(ImageFilter.GaussianBlur(radius=0.4))))


def _make_fractal_rust_cloud(width, height, cx, cy, rad_x, rad_y, seed, density=1.0, lamp_xy=(1038, 430), blur_r=3.2):
    """Build a volumetric multi-octave Pillow fractal billowing reddish-brown/amber rust dust cloud (strictly zero sparks)."""
    rng = random.Random(seed)
    octaves = [
        (10, 0.44),
        (22, 0.30),
        (46, 0.18),
        (92, 0.08),
    ]
    bx0 = max(0, int(cx - rad_x * 1.45))
    by0 = max(0, int(cy - rad_y * 1.55))
    bx1 = min(width, int(cx + rad_x * 1.45))
    by1 = min(height, int(cy + rad_y * 1.45))
    bw, bh = bx1 - bx0, by1 - by0

    noise_imgs = []
    for grid_n, wt in octaves:
        gw = max(4, int(bw / (260.0 / grid_n)))
        gh = max(4, int(bh / (260.0 / grid_n)))
        g_img = Image.new("L", (gw, gh))
        g_img.putdata([rng.randint(0, 255) for _ in range(gw * gh)])
        up = g_img.resize((bw, bh), Image.Resampling.BICUBIC)
        noise_imgs.append((up.load(), wt))

    lw_g, lh_g = 6, 6
    lobe_img = Image.new("L", (lw_g, lh_g))
    lobe_img.putdata([rng.randint(85, 255) for _ in range(lw_g * lh_g)])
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

            env = (1.0 - dist * dist) ** 1.30
            n_val = 0.0
            for px_n, wt in noise_imgs:
                n_val += (px_n[x, y] / 255.0) * wt

            turb = max(0.0, min(1.0, (n_val - 0.18) / 0.62))
            core_boost = max(0.0, 1.0 - math.hypot(dx_n * 1.45, dy_n * 1.45)) * 0.36
            alpha_f = min(1.0, (turb * 0.88 + core_boost) * env * density)
            if alpha_f < 0.015:
                continue

            d_lamp = math.hypot((gx - lx) / 225.0, (gy - ly) / 225.0)
            backlight = max(0.0, min(1.0, 1.0 - d_lamp * 0.70)) ** 1.20

            t_col = min(1.0, 0.28 * turb + 0.72 * backlight)
            if t_col < 0.5:
                k = t_col * 2.0
                rr = int(134 + (180 - 134) * k)
                gg = int(56 + (94 - 56) * k)
                bb = int(24 + (40 - 24) * k)
            else:
                k = (t_col - 0.5) * 2.0
                rr = int(180 + (220 - 180) * k)
                gg = int(94 + (136 - 94) * k)
                bb = int(40 + (60 - 40) * k)

            grain = rng.randint(-6, 6)
            rr = max(0, min(224, rr + grain))
            gg = max(0, min(145, gg + int(grain * 0.6)))
            bb = max(0, min(72, bb + int(grain * 0.4)))
            p_out[gx, gy] = (rr, gg, bb, int(236 * alpha_f))

    return cloud.filter(ImageFilter.GaussianBlur(radius=blur_r))


def render_sh17_end(out_path):
    """
    Exact locked-camera continuation of SH17_start.png:
    - Identical 60-degree canted/swiveled crane hook assembly, spotless warehouse background,
      and dead-vertical severed left stub.
    - Second remaining RIGHT braided steel sling snaps completely apart ~10 cm below its
      crimped ferrule with jagged splayed steel wire strands on both broken ends, a clear open
      rupture gap, dense billowing reddish-brown/golden-amber rust dust, and showering dark
      metallic grit flakes (strictly zero white-gold sparks).
    """
    sh10s = Image.open(os.path.join(ASSETS_DIR, "keyframes", "SH10_start.png")).convert("RGBA")
    sh10e = Image.open(os.path.join(ASSETS_DIR, "keyframes", "SH10_end.png")).convert("RGBA")
    cgi02 = Image.open(os.path.join(ASSETS_DIR, "cgi", "CGI_02_snapped_wire_sling.png")).convert("RGBA")
    W, H = sh10s.size

    bg_rgba = build_hookfree_background(sh10s, cgi02)
    # Clean two faint right-cable slivers horizontally where the open snap gap now exposes the background
    bg_rgb = bg_rgba.convert("RGB")
    paste_soft(bg_rgb, bg_rgb.crop((820, 415, 910, 488)), (922, 415), margin=16)
    paste_soft(bg_rgb, bg_rgb.crop((1020, 628, 1118, 708)), (1130, 628), margin=16)
    paste_soft(bg_rgb, bg_rgb.crop((1115, 700, 1215, 768)), (1222, 700), margin=14)
    bg_rgba = bg_rgb.convert("RGBA")

    assembly_canted, saddle = build_60deg_hook_assembly(sh10s)
    stub_final = build_vertical_left_stub(sh10e, saddle)

    shift_rx = int(round((saddle[0] + 4) - 722))
    shift_ry = int(round((saddle[1] - 2) - 245))

    dx_c, dy_c = 598.0, 523.0
    L_c = math.hypot(dx_c, dy_c)
    ux_c, uy_c = dx_c / L_c, dy_c / L_c

    # Upper snapped half: eye loop + crimped ferrule + ~10 cm intact braided cable + splayed frayed strands
    upper_cable = _extract_right_cable_segment(sh10s, s_min=0, s_max=268, fade_start=0, fade_end=14)
    u_box_cgi = (826, 336, 998, 498)
    u_poly_cgi = [
        (830, 355), (855, 355), (905, 344), (945, 348), (994, 392),
        (980, 422), (962, 444), (935, 488), (900, 492), (868, 450), (836, 402),
    ]
    u_fray = _extract_dark_steel_strands(cgi02, u_box_cgi, u_poly_cgi)
    u_fray = u_fray.resize((int(u_fray.width * 0.76), int(u_fray.height * 0.76)), Image.Resampling.LANCZOS)
    u_pad = Image.new("RGBA", (220, 220), (0, 0, 0, 0))
    u_pad.paste(u_fray, (40, 40), u_fray)
    u_pad_rot = u_pad.rotate(-8.0, resample=Image.Resampling.BICUBIC, center=(52, 66))

    nx_u = 722 + 262 * ux_c
    ny_u = 245 + 262 * uy_c
    u_canvas = Image.new("RGBA", (W + 240, H + 240), (0, 0, 0, 0))
    u_canvas.paste(u_pad_rot, (int(nx_u - 52), int(ny_u - 66)), u_pad_rot)

    big_upper = Image.new("RGBA", (W + 240, H + 240), (0, 0, 0, 0))
    big_upper.paste(upper_cable, (0, 0))
    big_upper = Image.alpha_composite(big_upper, u_canvas)
    upper_rot = big_upper.rotate(-16.0, resample=Image.Resampling.BICUBIC, center=(722, 245))
    upper_final = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    upper_final.paste(upper_rot, (shift_rx, shift_ry))

    # Lower snapped half: clear ~85px open rupture gap + splayed frayed strands recoiling downward-right
    lower_cable_raw = _extract_right_cable_segment(sh10s, s_min=525, s_max=900, fade_start=18, fade_end=0)
    big_lower = Image.new("RGBA", (W + 240, H + 240), (0, 0, 0, 0))
    big_lower.paste(lower_cable_raw, (0, 0))
    seg = lower_cable_raw.crop((1140, 610, 1320, 760))
    big_lower.paste(seg, (1210, 671), seg)

    l_box_cgi = (912, 412, 1082, 566)
    l_poly_cgi = [
        (975, 416), (1002, 422), (1026, 476), (1076, 534), (1060, 560),
        (1015, 538), (940, 534), (916, 514), (935, 468), (956, 434),
    ]
    l_fray = _extract_dark_steel_strands(cgi02, l_box_cgi, l_poly_cgi)
    l_fray = l_fray.resize((int(l_fray.width * 0.76), int(l_fray.height * 0.76)), Image.Resampling.LANCZOS)
    nx_l = 722 + 528 * ux_c
    ny_l = 245 + 528 * uy_c
    l_canvas = Image.new("RGBA", (W + 240, H + 240), (0, 0, 0, 0))
    l_canvas.paste(l_fray, (int(nx_l - 109), int(ny_l - 94)), l_fray)

    big_lower_full = Image.alpha_composite(big_lower, l_canvas)
    lower_rot = big_lower_full.rotate(-17.4, resample=Image.Resampling.BICUBIC, center=(722, 245))
    lower_final = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    lower_final.paste(lower_rot, (shift_rx + 8, shift_ry + 12))

    # Open snap gap center in final SH17 screen coordinates
    gx0, gy0 = rot_pt(722 + 412 * ux_c, 245 + 412 * uy_c, 722, 245, -16.0)
    gap_cx, gap_cy = gx0 + shift_rx, gy0 + shift_ry

    # Dense billowing reddish-brown & golden-amber rust dust (zero sparks)
    dust_back = _make_fractal_rust_cloud(
        W, H, cx=gap_cx - 8, cy=gap_cy - 30, rad_x=245, rad_y=225, seed=1751, density=1.12, lamp_xy=(1038, 430), blur_r=4.2
    )
    dust_core = _make_fractal_rust_cloud(
        W, H, cx=gap_cx + 12, cy=gap_cy + 12, rad_x=155, rad_y=150, seed=1752, density=0.88, lamp_xy=(1038, 430), blur_r=2.8
    )
    dust_back = Image.alpha_composite(dust_back, dust_core)

    dust_front = _make_fractal_rust_cloud(
        W, H, cx=gap_cx + 4, cy=gap_cy + 4, rad_x=125, rad_y=115, seed=1753, density=0.38, lamp_xy=(1038, 430), blur_r=3.8
    )

    # Crisp irregular dark oxidized rust flakes & gritty shards showering downward (zero sparks)
    flake_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(flake_layer)
    random.seed(1755)
    for i in range(295):
        if i < 160:
            ang = random.uniform(0, 2 * math.pi)
            rad = abs(random.gauss(0, 66))
            fx = gap_cx + math.cos(ang) * rad * 1.16
            fy = gap_cy + math.sin(ang) * rad * 1.05
        else:
            fx = random.gauss(gap_cx - 2, 40)
            fy = random.uniform(gap_cy - 32, H - 3)
        near_lamp = math.hypot(fx - 1038, fy - 430) < 55
        r_pick = random.random()
        if near_lamp or r_pick < 0.74:
            size = random.uniform(0.7, 1.9)
        elif r_pick < 0.94:
            size = random.uniform(1.9, 3.0)
        else:
            size = random.uniform(3.0, 4.1)
        n_v = random.randint(4, 6)
        pts = []
        elong = random.uniform(0.6, 1.65)
        rot_a = random.uniform(0, math.pi)
        for k in range(n_v):
            a = 2 * math.pi * k / n_v + random.uniform(-0.35, 0.35)
            r_v = size * random.uniform(0.55, 1.15)
            px_v = math.cos(a) * r_v
            py_v = math.sin(a) * r_v * elong
            rx_v = px_v * math.cos(rot_a) - py_v * math.sin(rot_a)
            ry_v = px_v * math.sin(rot_a) + py_v * math.cos(rot_a)
            pts.append((fx + rx_v, fy + ry_v))
        shade = random.randint(14, 48)
        col = (shade + random.randint(4, 15), int(shade * 0.56), int(shade * 0.32), random.randint(165, 245))
        fd.polygon(pts, fill=col)

    for _ in range(95):
        ang = random.uniform(0, 2 * math.pi)
        rad = abs(random.gauss(0, 78))
        fx = gap_cx + math.cos(ang) * rad * 1.12
        fy = gap_cy + math.sin(ang) * rad * 1.10
        rr = random.uniform(0.6, 1.4)
        fd.ellipse(
            [fx - rr, fy - rr, fx + rr, fy + rr],
            fill=(random.randint(142, 174), random.randint(72, 94), random.randint(32, 46), random.randint(75, 145)),
        )

    flake_layer = flake_layer.filter(ImageFilter.GaussianBlur(radius=0.45))

    out = bg_rgba.copy()
    out = Image.alpha_composite(out, dust_back)
    out = Image.alpha_composite(out, assembly_canted)
    out = Image.alpha_composite(out, stub_final)
    out = Image.alpha_composite(out, upper_final)
    out = Image.alpha_composite(out, lower_final)
    out = Image.alpha_composite(out, dust_front)
    out = Image.alpha_composite(out, flake_layer)
    out.convert("RGB").save(out_path, "PNG")
    print(f"Rendered SH17_end -> {out_path}")


if __name__ == "__main__":
    import sys
    mode = sys.argv[1] if len(sys.argv) > 1 else "both"
    if mode in ("start", "both"):
        render_sh17_start(os.path.join(ASSETS_DIR, "keyframes", "SH17_start.png"))
    if mode in ("end", "both"):
        render_sh17_end(os.path.join(ASSETS_DIR, "keyframes", "SH17_end.png"))
