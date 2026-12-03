#!/usr/bin/env python3
"""
Self-contained Python (Pillow) VFX compositing pipeline for SH21 (28S):
  - SH21_start.png: 35mm unsteady eye-level subjective BLINDED RAJU POV staggering
    clumsily toward screen-right through thick choking golden-amber industrial dust
    straight toward the ominous, DESTABILIZED & DISORIENTED towering 3m+ steel pipe
    stack (CGI_03) with:
      * Crushed, askew, jackknifed upper & mid-slope steel pipes knocked out of
        parallel alignment (post-SH18/SH19 bloom impact continuity).
      * The massive fallen ~90-deg 3D rectangular steel bloom (SH12_start / SH19_end
        continuity) resting its newly cut upper end UP ON TOP OF the disoriented
        pipe stack and its heavy lower end sloped down onto the foreground concrete
        floor right beside the two loose rolling floor pipes.
      * Unsteady handheld stumble Dutch angle (-5.0 deg), watery tear-film double-
        vision optical defocus, blinding sodium-vapor glare, choking golden-amber
        dust veil, squinting eyelid vignette, and 35mm cinema grain (ZERO sparks).

Inputs (locked in repo):
  - preViz/assets/cgi/CGI_03_steel_pipe_stack.png
  - preViz/assets/keyframes/SH12_start.png (Exact 3D foreshortened steel bloom)
  - preViz/assets/keyframes/SH10_end.png (Snapped choker sling tail on bloom)
"""

import math
import os
import random
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PREVIZ_DIR = os.path.dirname(SCRIPT_DIR)
ASSETS_DIR = os.path.join(PREVIZ_DIR, "assets")

if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)
import vfx_sh18_bloom_impact as v18
import vfx_sh19_bloom_crash as v19


def _build_disoriented_stack_and_bloom(cgi03_rgba, sh12s_rgba, sh10e_rgba):
    """
    Modify CGI_03_steel_pipe_stack.png to match post-SH18/SH19 impact continuity:
      1. Break the neat parallel pyramid silhouette of CGI_03 by carving impact gaps
         and extracting 7 real steel pipes from CGI_03, re-compositing them at skewed,
         jackknifed, sliding & rolling angles with broken timber dunnage spacers.
      2. Composite the exact fallen 3D steel bloom (from SH12_start, matching SH19_end)
         sloping steeply down from the top of the disoriented pipe stack onto the
         concrete floor (just right of the two loose rolling floor pipes), complete
         with snapped choker sling tail, overhead amber rim light, and deep shadows.
    """
    W, H = cgi03_rgba.size
    scene = cgi03_rgba.copy()

    # --- 1. Extract real steel pipes from CGI_03 before modifying the stack ---
    # Pipe 1: Top apex golden-rimmed pipe
    p1_img, p1_bb = v18._extract_pipe_polygon(
        cgi03_rgba, [(662, 236), (1052, 60), (1080, 114), (674, 268)], mouth_circle=(1062, 86, 26, 28)
    )
    # Pipe 2: Second-tier upper pipe
    p2_img, p2_bb = v18._extract_pipe_polygon(
        cgi03_rgba, [(622, 282), (1026, 128), (1052, 182), (636, 314)], mouth_circle=(1032, 152, 26, 28)
    )
    # Pipe 3: Third-tier upper-mid pipe
    p3_img, p3_bb = v18._extract_pipe_polygon(
        cgi03_rgba, [(588, 326), (998, 182), (1024, 240), (602, 360)], mouth_circle=(1006, 212, 27, 29)
    )
    # Pipe 4: Fourth-tier mid-upper pipe
    p4_img, p4_bb = v18._extract_pipe_polygon(
        cgi03_rgba, [(558, 366), (972, 242), (998, 304), (572, 404)], mouth_circle=(980, 274, 28, 30)
    )
    # Pipe 5: Mid-slope pipe
    p5_img, p5_bb = v18._extract_pipe_polygon(
        cgi03_rgba, [(518, 412), (944, 308), (966, 372), (532, 452)], mouth_circle=(948, 342, 29, 31)
    )
    # Pipe 6: Lower-mid pipe on left flank
    p6_img, p6_bb = v18._extract_pipe_polygon(
        cgi03_rgba, [(484, 466), (866, 396), (882, 460), (496, 508)], mouth_circle=(868, 428, 30, 32)
    )
    # Pipe 7: Right-upper honeycomb pipe mouth & barrel
    p7_img, p7_bb = v18._extract_pipe_polygon(
        cgi03_rgba, [(980, 122), (1142, 148), (1140, 224), (960, 198)], mouth_circle=(1105, 188, 28, 30)
    )

    # --- 2. Carve impact crater / disrupted apex out of the pristine pyramid top ---
    # Sample dark amber factory rafters & steel girder from upper-left background
    bg_rafter = cgi03_rgba.crop((410, 48, 760, 260)).convert("RGB")
    bg_rafter = ImageEnhance.Brightness(bg_rafter).enhance(0.80)
    crater_mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(crater_mask).polygon([
        (640, 222), (1055, 42), (1165, 115), (1145, 228), (870, 315), (610, 318)
    ], fill=255)
    crater_mask = crater_mask.filter(ImageFilter.GaussianBlur(radius=10))
    bg_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bg_layer.paste(bg_rafter.resize((580, 300), Image.Resampling.BICUBIC), (600, 36))
    scene.paste(bg_layer, (0, 0), crater_mask)

    # Deep crushed shadow hollows inside the buckled pipe stack so shifted gaps read dark & 3D
    hollows = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hollows)
    hd.ellipse([605, 160, 1110, 365], fill=(8, 5, 3, 185))
    hd.ellipse([500, 330, 960, 520], fill=(7, 5, 3, 135))
    hd.polygon([(940, 120), (1175, 175), (1145, 335), (905, 290)], fill=(6, 4, 2, 165))
    scene = Image.alpha_composite(scene, hollows.filter(ImageFilter.GaussianBlur(radius=24)))

    # --- 3. Re-composite extracted steel pipes at visibly DISORIENTED / ASKEW angles! ---
    def place_pipe(dst, p_img, orig_bb, dx, dy, rot_deg, scale=1.0, shadow_off=(4, 16), darken=1.0):
        p = p_img
        if abs(scale - 1.0) > 1e-3:
            p = p.resize((int(p.width * scale), int(p.height * scale)), Image.Resampling.BICUBIC)
        if abs(darken - 1.0) > 1e-3:
            rgb = ImageEnhance.Brightness(p.convert("RGB")).enhance(darken)
            p = Image.merge("RGBA", (*rgb.split(), p.split()[3]))
        p = p.rotate(rot_deg, resample=Image.Resampling.BICUBIC, expand=True)
        cx = (orig_bb[0] + orig_bb[2]) * 0.5 + dx
        cy = (orig_bb[1] + orig_bb[3]) * 0.5 + dy
        px0, py0 = int(cx - p.width * 0.5), int(cy - p.height * 0.5)
        sh = v18._make_drop_shadow(p, offset=shadow_off, alpha_scale=0.72, blur_r=12)
        tmp_sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        tmp_sh.paste(sh, (px0 - 30, py0 - 30), sh)
        dst = Image.alpha_composite(dst, tmp_sh)
        tmp_p = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        tmp_p.paste(p, (px0, py0), p)
        return Image.alpha_composite(dst, tmp_p)

    # Back-to-front chaotic jackknifed stacking (NOTE: PIL +deg is CCW = steeper up-right; -deg is CW = flatter/tipped down!):
    # Right-side upper pipe canted outward/downward breaking the neat honeycomb
    scene = place_pipe(scene, p7_img, p7_bb, dx=+18, dy=+34, rot_deg=-19.0, scale=1.04, shadow_off=(6, 18), darken=0.90)
    # Top apex pipe knocked sideways/downward across the broken peak (resting physically on the stack!)
    scene = place_pipe(scene, p1_img, p1_bb, dx=-24, dy=+62, rot_deg=-14.5, scale=1.02, shadow_off=(-6, 18), darken=0.94)
    # Second-tier pipe splayed sharply in counter-angle (crisscrossing Pipe 1!)
    scene = place_pipe(scene, p2_img, p2_bb, dx=-38, dy=+44, rot_deg=+11.0, scale=1.02, shadow_off=(8, 16), darken=0.92)
    # Third-tier pipe jutting far out to the left, starting to tumble off the flank
    scene = place_pipe(scene, p3_img, p3_bb, dx=-108, dy=+56, rot_deg=+13.5, scale=1.02, shadow_off=(-8, 18), darken=0.96)
    # Fourth-tier pipe tilted the opposite way, wedged awkwardly under the shifting load
    scene = place_pipe(scene, p4_img, p4_bb, dx=-28, dy=+38, rot_deg=-13.0, scale=1.04, shadow_off=(6, 18), darken=0.92)
    # Mid-slope pipe sliding down & forward toward the concrete floor
    scene = place_pipe(scene, p5_img, p5_bb, dx=-86, dy=+56, rot_deg=+14.0, scale=1.02, shadow_off=(-8, 18), darken=0.94)
    # Lower-mid pipe slipping out cleanly above/behind the loose foreground floor pipes
    scene = place_pipe(scene, p6_img, p6_bb, dx=-44, dy=+26, rot_deg=+8.5, scale=1.00, shadow_off=(-6, 14), darken=0.94)

    # --- 4. Real photographed timber dunnage spacer cutouts from CGI_03 tilted askew between pipes ---
    wood_patch = cgi03_rgba.crop((738, 316, 825, 344))
    w_mask = Image.new("L", wood_patch.size, 0)
    ImageDraw.Draw(w_mask).polygon([(6, 6), (82, 2), (84, 24), (4, 26)], fill=255)
    wood_cut = Image.new("RGBA", wood_patch.size, (0, 0, 0, 0))
    wood_cut.paste(wood_patch, (0, 0), w_mask.filter(ImageFilter.GaussianBlur(radius=1.2)))
    for (wx, wy, wrot, wsc) in [(642, 290, 24, 1.35), (748, 346, -26, 1.25), (566, 424, 18, 1.15)]:
        w_inst = wood_cut.resize((int(wood_cut.width * wsc), int(wood_cut.height * wsc)), Image.Resampling.BICUBIC)
        w_inst = w_inst.rotate(wrot, resample=Image.Resampling.BICUBIC, expand=True)
        w_sh = v18._make_drop_shadow(w_inst, offset=(3, 7), alpha_scale=0.65, blur_r=5)
        tmp_ws = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        tmp_ws.paste(w_sh, (wx - 30, wy - 30), w_sh)
        scene = Image.alpha_composite(scene, tmp_ws)
        tmp_w = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        tmp_w.paste(w_inst, (wx, wy), w_inst)
        scene = Image.alpha_composite(scene, tmp_w)

    # --- 5. FALLEN 3D RECTANGULAR STEEL BLOOM (SH19_end continuity!) ---
    # Newly cut upper end rests UP ON TOP OF the disoriented right pipe stack;
    # Free front square-cut end slams DOWN ONTO THE CONCRETE FLOOR in foreground center-right
    # (cleanly to the right of the two loose rolling floor pipes at x=165..505!).
    bloom_cut, _ = v18.extract_3d_bloom_and_front_tail(sh12s_rgba)
    src_quad = [(590, 396), (1085, 284), (1087, 336), (596, 565)]
    dst_quad = [
        (560, 502),   # TL: Front scarred square-cut end slammed down onto concrete floor
        (1042, 178),  # TR: Newly cut upper end resting UP ON TOP OF the disoriented pipe stack!
        (1056, 266),  # BR: Upper end seated heavily into the crushed/shifted top pipe tiers
        (582, 688),   # BL: Front bottom grounded flat & heavy on the concrete floor (right of loose pipes!)
    ]
    coeffs = v18.find_perspective_coeffs(src_quad, dst_quad)
    inv_coeffs = v18.find_perspective_coeffs(dst_quad, src_quad)
    warped_bloom = bloom_cut.transform((W, H), Image.Transform.PERSPECTIVE, coeffs, resample=Image.Resampling.BICUBIC)

    # Snapped wire-rope choker sling tail draping loosely off the upper newly cut end resting on the pipes
    back_collar_top = v18.apply_homog(inv_coeffs, 1014, 292)
    w_rot_r, w_anc_r = v18.build_back_snapped_whip(sh10e_rgba, scale=0.56, rot_deg=24.0)
    back_whip_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    back_whip_layer.paste(
        w_rot_r,
        (int(back_collar_top[0] - w_anc_r[0] + 4), int(back_collar_top[1] - w_anc_r[1] + 6)),
        w_rot_r,
    )

    bloom_full = Image.alpha_composite(back_whip_layer, warped_bloom)

    # Grade bloom to match CGI_03's rich sodium-vapor overhead lighting & dark industrial contrast
    rgb_b = bloom_full.convert("RGB")
    rgb_b = ImageEnhance.Brightness(rgb_b).enhance(0.96)
    rgb_b = ImageEnhance.Contrast(rgb_b).enhance(1.14)
    rr, gg, bb = rgb_b.split()
    rr = rr.point(lambda p: min(255, int(p * 1.09)))
    gg = gg.point(lambda p: min(255, int(p * 1.01)))
    bb = bb.point(lambda p: int(p * 0.84))
    bloom_graded = Image.merge("RGBA", (rr, gg, bb, bloom_full.split()[3]))

    # Add warm sodium-vapor specular rim along the bloom's top diagonal edge so its silhouette
    # punches clearly through the dust haze & tear-blurred POV!
    rim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(rim).line([(572, 504), (1038, 184)], fill=(238, 168, 78, 125), width=11)
    rim = rim.filter(ImageFilter.GaussianBlur(radius=6.0))
    # Mask rim to stay inside/on the bloom silhouette
    rim_a = ImageChops.multiply(rim.split()[3], bloom_graded.split()[3])
    rim.putalpha(rim_a)
    bloom_graded = Image.alpha_composite(bloom_graded, rim)

    # Heavy dark contact shadows under the floor-end, along the diagonal underside, and on the upper pipe stack
    bloom_shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bsd = ImageDraw.Draw(bloom_shadow)
    # Floor contact shadow under front grounded end
    bsd.ellipse([528, 635, 835, 738], fill=(6, 4, 2, 225))
    # Diagonal cast shadow onto the disoriented pipes directly beneath the tilted bloom
    bsd.polygon([(585, 665), (1062, 272), (1098, 330), (680, 705)], fill=(5, 3, 2, 185))
    # Upper cradle shadow where newly cut end presses into top pipe tier
    bsd.ellipse([900, 215, 1110, 325], fill=(6, 4, 2, 175))
    scene = Image.alpha_composite(scene, bloom_shadow.filter(ImageFilter.GaussianBlur(radius=20)))

    scene = Image.alpha_composite(scene, bloom_graded)
    return scene


def _apply_stumble_tilt_crop(img_rgba, tilt_deg=-5.0, zoom=1.13):
    """Apply unsteady handheld Dutch-tilt stumble angle and zoom-crop cleanly back to exact W x H."""
    W, H = img_rgba.size
    zw, zh = int(round(W * zoom)), int(round(H * zoom))
    up = img_rgba.resize((zw, zh), Image.Resampling.BICUBIC)
    rot = up.rotate(tilt_deg, resample=Image.Resampling.BICUBIC, expand=False)
    # Center-right crop keeping loose floor pipes (left), fallen bloom (center-right), and disoriented stack (right)
    x0 = (zw - W) // 2 + 12
    y0 = (zh - H) // 2 + 8
    x0 = max(0, min(zw - W, x0))
    y0 = max(0, min(zh - H, y0))
    return rot.crop((x0, y0, x0 + W, y0 + H))


def _make_watery_lamp_glare(src_rgb):
    """Extract bright overhead amber sodium-vapor lamps & skylight strips and smear into watery tear-film glare."""
    W, H = src_rgb.size
    hi = Image.new("RGB", (W, H), (0, 0, 0))
    p_in, p_hi = src_rgb.load(), hi.load()
    for y in range(int(H * 0.45)):
        for x in range(W):
            r, g, b = p_in[x, y]
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            if lum > 165:
                f = min(1.0, (lum - 165) / 85.0)
                p_hi[x, y] = (int(245 * f), int(162 * f), int(68 * f))
    bloom_wide = hi.filter(ImageFilter.GaussianBlur(radius=42))
    streak_v = hi.resize((W // 4, H), Image.Resampling.BILINEAR).filter(ImageFilter.GaussianBlur(radius=10))
    streak_v = streak_v.resize((W, H), Image.Resampling.BICUBIC)
    streak_v = v18._directional_blur(streak_v.convert("RGBA"), 4, 34, taps=9).convert("RGB")
    return ImageChops.add(bloom_wide, streak_v, scale=1.35)


def render_sh21_start(out_path, debug_preblur_path=None):
    """Render SH21_start.png: Blinded Raju subjective POV toward the disoriented pipe stack & resting fallen bloom."""
    cgi03 = Image.open(os.path.join(ASSETS_DIR, "cgi", "CGI_03_steel_pipe_stack.png")).convert("RGBA")
    sh12s = Image.open(os.path.join(ASSETS_DIR, "keyframes", "SH12_start.png")).convert("RGBA")
    sh10e = Image.open(os.path.join(ASSETS_DIR, "keyframes", "SH10_end.png")).convert("RGBA")
    W, H = cgi03.size  # 1376 x 768

    # 1. Build underlying post-SH19_end yard geometry: disoriented pipe stack + fallen bloom resting atop it
    scene = _build_disoriented_stack_and_bloom(cgi03, sh12s, sh10e)
    if debug_preblur_path:
        scene.convert("RGB").save(debug_preblur_path, "PNG")

    # 2. Apply unsteady handheld stumble tilt (-5.0 deg)
    tilted = _apply_stumble_tilt_crop(scene, tilt_deg=-5.0, zoom=1.13)
    tilted_rgb = tilted.convert("RGB")

    # 3. Heavy optical defocus + handheld stumble motion smear + watery tear-film double-vision!
    #    Blinded enough for stinging unprotected eyes, while clearly revealing to the audience
    #    the disoriented askew pipes, the tilted resting steel bloom, and the two loose floor pipes!
    defocus_main = tilted_rgb.filter(ImageFilter.GaussianBlur(radius=6.4))
    defocus_smear = v18._directional_blur(defocus_main.convert("RGBA"), 8, -3, taps=7).convert("RGB")
    base_blur = Image.blend(defocus_main, defocus_smear, 0.45)

    # Watery tear-film refractive ghost (stinging wet eyes create hazy double-image diffusion)
    ghost_a = ImageChops.offset(tilted_rgb.filter(ImageFilter.GaussianBlur(radius=11.0)), 11, 5)
    ghost_b = ImageChops.offset(tilted_rgb.filter(ImageFilter.GaussianBlur(radius=14.5)), -8, -5)
    watery_view = Image.blend(base_blur, ghost_a, 0.19)
    watery_view = Image.blend(watery_view, ghost_b, 0.11)

    watery_view = ImageEnhance.Contrast(watery_view).enhance(1.00)
    watery_view = ImageEnhance.Brightness(watery_view).enhance(1.05)

    # 4. Blinding sodium-vapor lamp glare & watery tear-film streaks (additive screen blend)
    glare_rgb = _make_watery_lamp_glare(tilted_rgb)
    view_with_glare = ImageChops.screen(watery_view, glare_rgb)

    # 5. Thick choking golden-amber billowing industrial dust wall swirling right in front of Raju's eyes
    out = view_with_glare.convert("RGBA")

    dust_mid_wall = v19._make_industrial_dust_wall(
        W, H, cx=680, cy=420, rad_x=640, rad_y=400, seed=2101, density=0.42, lamp_xy=(760, 70), blur_r=14.0, warm_mix=0.80
    )
    dust_right_bank = v19._make_industrial_dust_wall(
        W, H, cx=970, cy=360, rad_x=430, rad_y=310, seed=2102, density=0.38, lamp_xy=(960, 50), blur_r=11.0, warm_mix=0.84
    )
    dust_eye_wisp = v19._make_industrial_dust_wall(
        W, H, cx=390, cy=470, rad_x=400, rad_y=270, seed=2103, density=0.35, lamp_xy=(520, 60), blur_r=16.0, warm_mix=0.74
    )

    out = Image.alpha_composite(out, dust_mid_wall)
    out = Image.alpha_composite(out, dust_right_bank)
    out = Image.alpha_composite(out, dust_eye_wisp)

    # 6. Soft backlit close-to-lens airborne dust motes & watery bokeh orbs floating inches from eye
    motes = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    md = ImageDraw.Draw(motes)
    rng = random.Random(2104)
    for _ in range(90):
        mx = rng.uniform(20, W - 20)
        my = rng.uniform(20, H - 20)
        r_m = rng.uniform(2.5, 11.0) if rng.random() < 0.78 else rng.uniform(11.5, 22.0)
        if rng.random() < 0.70:
            col = (rng.randint(212, 238), rng.randint(148, 178), rng.randint(68, 96), rng.randint(14, 34))
        else:
            col = (rng.randint(40, 72), rng.randint(26, 46), rng.randint(14, 26), rng.randint(20, 48))
        md.ellipse([mx - r_m, my - r_m, mx + r_m, my + r_m], fill=col)
    motes = motes.filter(ImageFilter.GaussianBlur(radius=4.5))
    out = Image.alpha_composite(out, motes)

    # 7. Subtle half-shut squinting eyelid vignette
    vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pv = vig.load()
    for y in range(H):
        ny = (y - H * 0.5) / (H * 0.5)
        for x in range(W):
            nx = (x - W * 0.5) / (W * 0.5)
            d_sq = math.hypot(nx * 0.72, ny * 1.12)
            if d_sq > 0.72:
                a = min(1.0, ((d_sq - 0.72) / 0.52) ** 1.45)
                pv[x, y] = (18, 11, 5, int(172 * a))
    vig = vig.filter(ImageFilter.GaussianBlur(radius=18))
    out = Image.alpha_composite(out, vig)

    # 8. Authentic 35mm cinema film grain across the entire subjective POV frame
    full_mask = Image.new("L", (W, H), 220)
    out_rgb = v18.add_35mm_grain(out.convert("RGB"), full_mask, strength=6.2, seed=2105)
    out_rgb.save(out_path, "PNG")
    print(f"Rendered SH21_start -> {out_path}")


if __name__ == "__main__":
    dbg = sys.argv[1] if len(sys.argv) > 1 else None
    render_sh21_start(os.path.join(ASSETS_DIR, "keyframes", "SH21_start.png"), debug_preblur_path=dbg)
