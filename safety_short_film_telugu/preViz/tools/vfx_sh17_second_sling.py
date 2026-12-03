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


if __name__ == "__main__":
    render_sh17_start(os.path.join(ASSETS_DIR, "keyframes", "SH17_start.png"))
