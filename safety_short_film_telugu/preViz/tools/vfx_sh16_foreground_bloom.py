import math
import random
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops

BASE_DIR = "/home/antigravity/sagar1729sagar/my_stories/safety_short_film_telugu/preViz"
SCRATCH = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/75282bbf-62d4-4111-9512-581c5a9d13ea/scratch"

base = Image.open(f"{SCRATCH}/sh16_clean_midground.png").convert("RGBA")
cgi01 = Image.open(f"{BASE_DIR}/assets/cgi/CGI_01_steel_bloom_dual_slings.png").convert("RGBA")

W, H = base.size  # 1376 x 768

def find_perspective_coeffs(src_pts, dst_pts):
    matrix = []
    rhs = []
    for (x, y), (X, Y) in zip(dst_pts, src_pts):
        matrix.append([x, y, 1, 0, 0, 0, -X*x, -X*y])
        rhs.append(X)
        matrix.append([0, 0, 0, x, y, 1, -Y*x, -Y*y])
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

def map_pt(coeffs, dst_x, dst_y):
    # Inverse map is actually forward if we pass reversed coeffs, so let's write forward mapper directly
    pass

# --- Step 1: Clone out left intact sling in CGI_01 cleanly ---
cgi_clean = cgi01.copy()
steel_patch = cgi01.crop((460, 522, 595, 632))
patch_mask = Image.new("L", steel_patch.size, 255)
pm = ImageDraw.Draw(patch_mask)
for x in range(20):
    v = int(255 * x / 20)
    pm.line([(x, 0), (x, steel_patch.height)], fill=v)
    pm.line([(steel_patch.width - 1 - x, 0), (steel_patch.width - 1 - x, steel_patch.height)], fill=v)
cgi_clean.paste(steel_patch, (265, 522), patch_mask)

# --- Step 2: Cut ONLY the steel bloom + tight right choker sling wrap (no diagonal cable yet!) ---
bloom_mask = Image.new("L", (W, H), 0)
bd = ImageDraw.Draw(bloom_mask)
bloom_poly = [
    (102, 527),   # top-left corner
    (1274, 525),  # top-right corner
    (1292, 598),  # right beveled edge
    (1262, 625),  # bottom-right shadow corner
    (112, 625),   # bottom-left shadow corner
    (84, 605),    # left beveled edge
]
bd.polygon(bloom_poly, fill=255)
# Right choker sling wrap tightly hugging the bloom body + bottom loop
bd.polygon([
    (1015, 514),
    (1042, 518),
    (1098, 595),
    (1090, 634),
    (1056, 634),
    (1045, 620),
    (1040, 526),
], fill=255)
bloom_mask = bloom_mask.filter(ImageFilter.GaussianBlur(radius=0.8))

bloom_cut = Image.new("RGBA", (W, H), (0, 0, 0, 0))
bloom_cut.paste(cgi_clean, (0, 0), bloom_mask)

# --- Step 3: 3D Perspective Warp: FRONT-LEFT (free end, HUGE near camera) -> BACK-RIGHT (held end, smaller & directly ABOVE right pipe stack!) ---
src_quad = [
    (95, 525),    # TL (left FREE end)
    (1285, 524),  # TR (right HELD end)
    (1285, 627),  # BR
    (95, 627),    # BL
]
# Left FREE end: HUGE & close to lens (depth < Raju!), clearing Raju's head (y=460) and well in front of girder
# Right HELD end: SMALLER & FURTHER BACK (depth = towering right pipe stack!), hovering directly ABOVE the pipe stack!
# Pipe stack top in LOC_02: at x=1000 y~395, at x=1150 y~340, at x=1260 y~295
dst_quad = [
    (185, 90),    # TL (FRONT-LEFT free end, very close to camera!)
    (1245, 206),  # TR (BACK-RIGHT held end, directly above towering right pipe stack!)
    (1245, 276),  # BR (70px tall at pipe-stack depth — clears top pipes cleanly, poised right above them!)
    (185, 315),   # BL (225px tall at near-camera depth — massive 3.2x foreshortening!)
]

coeffs = find_perspective_coeffs(src_quad, dst_quad)
warped_bloom = bloom_cut.transform((W, H), Image.Transform.PERSPECTIVE, coeffs, resample=Image.Resampling.BICUBIC)

# Compute where the right choker sling top (1026, 522) in CGI_01 landed on dst_quad using inverse coeffs
inv_coeffs = find_perspective_coeffs(dst_quad, src_quad)
def apply_homog(c, x, y):
    d = c[6]*x + c[7]*y + 1.0
    return ((c[0]*x + c[1]*y + c[2]) / d, (c[3]*x + c[4]*y + c[5]) / d)

sling_attach_x, sling_attach_y = apply_homog(inv_coeffs, 1026, 524)
print(f"Holding sling collar landed at: ({sling_attach_x:.1f}, {sling_attach_y:.1f})")

# --- Step 4: Extract crisp single intact braided steel cable from CGI_01 & map at BACK-RIGHT depth ---
# Cable in CGI_01 runs from (745..758, 255) down-right to (1001..1018, 514)
cable_mask = Image.new("L", (W, H), 0)
cd = ImageDraw.Draw(cable_mask)
cable_poly = [
    (745, 255), (758, 255),
    (796, 300),
    (850, 350),
    (904, 400),
    (958, 450),
    (1022, 508),
    (1003, 518),
    (944, 452),
    (890, 400),
    (836, 350),
    (783, 300),
]
cd.polygon(cable_poly, fill=255)
cable_mask = cable_mask.filter(ImageFilter.GaussianBlur(radius=0.7))
cable_cut = Image.new("RGBA", (W, H), (0, 0, 0, 0))
cable_cut.paste(cgi01, (0, 0), cable_mask)

# Map cable quad cleanly from sling_attach (directly above pipe stack) up-left toward overhead crane hook (top edge)!
# Cable stays at BACK-RIGHT depth -> realistic midground thickness (~10px wide!) and crisp focus!
c_src = [
    (745, 255), (758, 255),
    (1022, 512), (1003, 518),
]
# Top of cable angles steeply up-left toward crane hook overhead (x ~ 890, y = -10)
c_dst = [
    (892, -10), (904, -10),
    (sling_attach_x + 9, sling_attach_y + 4),
    (sling_attach_x - 7, sling_attach_y + 8),
]
c_coeffs = find_perspective_coeffs(c_src, c_dst)
warped_cable = cable_cut.transform((W, H), Image.Transform.PERSPECTIVE, c_coeffs, resample=Image.Resampling.BICUBIC)

# Combine cable (slightly behind top edge of bloom collar) + warped bloom
bloom_and_cable = Image.alpha_composite(warped_cable, warped_bloom)

# --- Step 5: Progressive kinetic motion blur + REVERSED shallow-DOF (LEFT FREE END = blurry near lens; RIGHT HELD END ABOVE PIPES = SHARP!) ---
def motion_blur_progressive(img, max_len=15, taps=9):
    """Stronger motion blur on whipping near-left free end, minimal on held right pivot end."""
    out = Image.new("RGBA", img.size, (0, 0, 0, 0))
    px_out = out.load()
    px_in = img.load()
    w_img, h_img = img.size
    bbox = img.getbbox()
    if not bbox:
        return img
    x0 = max(0, bbox[0] - max_len)
    y0 = max(0, bbox[1])
    x1 = min(w_img, bbox[2] + max_len)
    y1 = min(h_img, bbox[3])
    # Precompute normalized tap positions & weights
    t_vals = [i / (taps - 1) - 0.5 for i in range(taps)]
    w_vals = [math.exp(-3.2 * t * t) for t in t_vals]
    wsum = sum(w_vals)
    for y in range(y0, y1):
        for x in range(x0, x1):
            # Left (x=185) -> factor 1.0 (fast whip); Right pivot (x=1150) -> factor 0.15 (pivot)
            t_pos = max(0.0, min(1.0, (1180 - x) / 995.0))
            local_len = max_len * (0.12 + 0.88 * (t_pos ** 1.1))
            if local_len < 1.8:
                px_out[x, y] = px_in[x, y]
                continue
            sr = sg = sb = sa = 0.0
            for tv, wt in zip(t_vals, w_vals):
                sx = int(round(x + tv * local_len))
                if 0 <= sx < w_img:
                    pr, pg, pb, pa = px_in[sx, y]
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

mb_layer = motion_blur_progressive(bloom_and_cable, max_len=14, taps=9)

# Progressive Optical DOF:
#   LEFT FREE END (VERY CLOSE TO CAMERA!) = r=5.2 (soft out-of-focus foreground)
#   MID SPAN = r=2.2
#   RIGHT HELD END ABOVE PIPES (MIDGROUND FOCUS PLANE!) = r=0.6 (CRISP & SHARP, matching pipe stack depth!)
blur_near  = mb_layer.filter(ImageFilter.GaussianBlur(radius=5.2))
blur_mid   = mb_layer.filter(ImageFilter.GaussianBlur(radius=2.0))
blur_sharp = mb_layer.filter(ImageFilter.GaussianBlur(radius=0.6))

# Blend sharp (right) -> mid (center) -> near (left)
mask_mid = Image.new("L", (W, H), 0)
mask_near = Image.new("L", (W, H), 0)
mm = mask_mid.load()
mn = mask_near.load()
for x in range(W):
    # Right held end x >= 1020 is sharp (0); middle around x=650 is mid; left x <= 320 is near
    t_m = max(0.0, min(1.0, (1080 - x) / 480.0))
    t_n = max(0.0, min(1.0, (700 - x) / 460.0))
    vm = int(255 * (t_m ** 1.2))
    vn = int(255 * (t_n ** 1.2))
    for y in range(H):
        mm[x, y] = vm
        mn[x, y] = vn

fg_step1 = Image.composite(blur_mid, blur_sharp, mask_mid)
fg_bloom = Image.composite(blur_near, fg_step1, mask_near)

# Match LOC_02 warm amber sodium-vapor lighting & shadow depth
rgb_b = fg_bloom.convert("RGB")
rgb_b = ImageEnhance.Brightness(rgb_b).enhance(0.92)
rgb_b = ImageEnhance.Contrast(rgb_b).enhance(1.09)
r, g, b = rgb_b.split()
r = r.point(lambda v: min(255, int(v * 1.05)))
b = b.point(lambda v: int(v * 0.92))
fg_bloom = Image.merge("RGBA", (r, g, b, fg_bloom.split()[3]))

# --- Step 6: Subtle warm amber air/dust wake trailing near the whipping foreground left end ---
dust_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
dd = ImageDraw.Draw(dust_layer)
random.seed(108)
for i in range(38):
    cx = random.randint(140, 560)
    cy = random.randint(120, 310)
    rx = random.randint(45, 130)
    ry = random.randint(18, 52)
    alpha = random.randint(5, 13)
    dd.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(198, 138, 78, alpha))
dust_layer = dust_layer.filter(ImageFilter.GaussianBlur(radius=28))

# --- Step 7: Composite + authentic 35mm sensor film grain on top of bloom pixels ---
out = base.copy()
out = Image.alpha_composite(out, dust_layer)
out = Image.alpha_composite(out, fg_bloom)

out_rgb = out.convert("RGB")
px_out = out_rgb.load()
px_alpha = fg_bloom.split()[3].load()
random.seed(1729)
bbox = fg_bloom.getbbox()
if bbox:
    for y in range(bbox[1], bbox[3]):
        for x in range(bbox[0], bbox[2]):
            a = px_alpha[x, y]
            if a > 25:
                strength = (a / 255.0) * 7.5
                n = int(random.gauss(0, strength))
                if n:
                    cr, cg, cb = px_out[x, y]
                    px_out[x, y] = (
                        max(0, min(255, cr + n)),
                        max(0, min(255, cg + n)),
                        max(0, min(255, cb + n)),
                    )

out_rgb.save(f"{SCRATCH}/sh16_fg_v3.png", "PNG")
print("Saved sh16_fg_v3.png successfully!")
