#!/usr/bin/env python3
"""
clean_keyframe.py — Pre-Viz Keyframe Cleanup & 16:9 Compositing Utility

Supports two modes (Pillow-only, zero heavy dependencies):
  1. watermark: Removes a bottom-right AI/Gemini sparkle watermark from a 16:9 image
                via seamless feathered patch cloning and exports a 1376x768 PNG.
  2. composite: Auto-aligns a vertical (e.g. 9:16 mobile Gemini/Flash) generation onto
                a locked 1376x768 location/start plate, cropping out bottom watermarks
                and feather-blending cleanly into a 1376x768 16:9 PNG.

Examples:
  python3 clean_keyframe.py watermark input.png output.png
  python3 clean_keyframe.py composite input.png output.png \
      --base assets/locations/LOC_02_yard_profile_axis.png \
      --align-ref assets/keyframes/SH14_start.png
"""

import argparse
from pathlib import Path
from PIL import Image, ImageChops, ImageFilter, ImageStat


TARGET_W, TARGET_H = 1376, 768


def remove_bottom_right_watermark(
    src_path: Path,
    dst_path: Path,
    box_w_frac: float = 0.095,
    box_h_frac: float = 0.115,
    feather: int = 18,
) -> None:
    """Cleanly replace the bottom-right watermark area by feathered patch cloning."""
    img = Image.open(src_path).convert("RGB")
    if img.size != (TARGET_W, TARGET_H):
        # Preserve aspect ratio via center-crop to 16:9 before resizing
        target_ratio = TARGET_W / TARGET_H
        cur_ratio = img.width / img.height
        if abs(cur_ratio - target_ratio) > 0.02:
            if cur_ratio > target_ratio:
                new_w = int(round(img.height * target_ratio))
                x0 = (img.width - new_w) // 2
                img = img.crop((x0, 0, x0 + new_w, img.height))
            else:
                new_h = int(round(img.width / target_ratio))
                y0 = (img.height - new_h) // 2
                img = img.crop((0, y0, img.width, y0 + new_h))
        img = img.resize((TARGET_W, TARGET_H), Image.LANCZOS)

    bw = int(round(TARGET_W * box_w_frac))
    bh = int(round(TARGET_H * box_h_frac))
    x1, y1 = TARGET_W - bw, TARGET_H - bh

    # Clone from immediately to the left (horizontally mirrored slightly blended with above)
    donor_left = img.crop((x1 - bw, y1, x1, TARGET_H))
    donor_up = img.crop((x1, y1 - bh, TARGET_W, y1))
    donor = Image.blend(donor_left, donor_up, 0.35)

    # Create smooth alpha mask (0 on top/left borders -> 255 inside bottom-right corner)
    mask = Image.new("L", (bw, bh), 255)
    px = mask.load()
    for y in range(bh):
        ay = min(1.0, y / max(1, feather))
        for x in range(bw):
            ax = min(1.0, x / max(1, feather))
            px[x, y] = int(255 * min(ax, ay))
    mask = mask.filter(ImageFilter.GaussianBlur(radius=3))

    out = img.copy()
    out.paste(donor, (x1, y1), mask)
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    out.save(dst_path, "PNG")
    print(f"[watermark] Saved clean 16:9 PNG -> {dst_path} ({out.size[0]}x{out.size[1]})")


def composite_vertical_onto_plate(
    src_path: Path,
    dst_path: Path,
    base_path: Path,
    align_ref_path: Path | None = None,
    left_fade: int = 22,
    right_fade: int = 24,
) -> None:
    """Auto-align a vertical (9:16) image onto a locked 1376x768 plate and blend seamlessly."""
    base = Image.open(base_path).convert("RGB").resize((TARGET_W, TARGET_H), Image.LANCZOS)
    ref = (
        Image.open(align_ref_path).convert("RGB").resize((TARGET_W, TARGET_H), Image.LANCZOS)
        if align_ref_path
        else base
    )
    up = Image.open(src_path).convert("RGB")

    # Stage 1: Coarse alignment at 4x downscale
    a4 = ref.convert("L").resize((TARGET_W // 4, TARGET_H // 4), Image.BILINEAR)
    best4 = (1e18, 0, 0, 0)
    for w4 in range(130, 230, 4):
        h4 = int(round(up.height * w4 / up.width))
        b4 = up.convert("L").resize((w4, h4), Image.BILINEAR)
        for dy4 in range(-65, 15, 2):
            y1_u, y2_u = 25 - dy4, 65 - dy4
            if y1_u < 0 or y2_u > h4:
                continue
            pb = b4.crop((0, y1_u, w4, y2_u))
            for dx4 in range(40, (TARGET_W // 4) - w4 - 20, 4):
                pa = a4.crop((dx4, 25, dx4 + w4, 65))
                diff = ImageStat.Stat(ImageChops.difference(pa, pb)).mean[0]
                if diff < best4[0]:
                    best4 = (diff, w4 * 4, dx4 * 4, dy4 * 4)

    _, cw, cdx, cdy = best4

    # Stage 2: Fine alignment at full resolution around coarse match
    a1 = ref.convert("L")
    best1 = (1e18, cw, cdx, cdy)
    for w in range(max(400, cw - 16), min(TARGET_W - 40, cw + 18), 2):
        h = int(round(up.height * w / up.width))
        b1 = up.convert("L").resize((w, h), Image.BILINEAR)
        for dy in range(cdy - 10, cdy + 12, 2):
            y1_u, y2_u = 100 - dy, 260 - dy
            if y1_u < 0 or y2_u > h or (-dy + TARGET_H) > h:
                continue
            pb = b1.crop((0, y1_u, w, y2_u))
            for dx in range(max(0, cdx - 10), min(TARGET_W - w, cdx + 12), 2):
                pa = a1.crop((dx, 100, dx + w, 260))
                diff = ImageStat.Stat(ImageChops.difference(pa, pb)).mean[0]
                if diff < best1[0]:
                    best1 = (diff, w, dx, dy)

    diff, w, dx, dy = best1
    h = int(round(up.height * w / up.width))
    up_r = up.resize((w, h), Image.LANCZOS)
    patch = up_r.crop((0, -dy, w, -dy + TARGET_H))

    # Adaptive edge feather mask (keeps foreground edges crisp while hiding seams)
    mask = Image.new("L", (w, TARGET_H), 255)
    px = mask.load()
    for y in range(TARGET_H):
        lf = min(left_fade, 8) if 630 <= y <= TARGET_H else left_fade
        rf = min(right_fade, 4) if 135 <= y <= 245 else right_fade
        for x in range(lf):
            px[x, y] = int(255 * (x / max(1, lf)))
        for x in range(rf):
            px[w - 1 - x, y] = int(255 * (x / max(1, rf)))

    out = base.copy()
    out.paste(patch, (dx, 0), mask)
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    out.save(dst_path, "PNG")
    print(
        f"[composite] Aligned (w={w}, dx={dx}, dy={dy}, diff={diff:.2f}) -> "
        f"{dst_path} ({out.size[0]}x{out.size[1]})"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Clean watermark or composite vertical frame to 16:9 PNG.")
    sub = parser.add_subparsers(dest="mode", required=True)

    p_wm = sub.add_parser("watermark", help="Remove bottom-right watermark from a 16:9 image.")
    p_wm.add_argument("src", type=Path)
    p_wm.add_argument("dst", type=Path)
    p_wm.add_argument("--box-w", type=float, default=0.095)
    p_wm.add_argument("--box-h", type=float, default=0.115)
    p_wm.add_argument("--feather", type=int, default=18)

    p_comp = sub.add_parser("composite", help="Align & composite a vertical 9:16 image onto a 16:9 plate.")
    p_comp.add_argument("src", type=Path)
    p_comp.add_argument("dst", type=Path)
    p_comp.add_argument("--base", type=Path, required=True, help="Locked 1376x768 location plate.")
    p_comp.add_argument("--align-ref", type=Path, default=None, help="Optional Start frame for tighter alignment.")
    p_comp.add_argument("--left-fade", type=int, default=22)
    p_comp.add_argument("--right-fade", type=int, default=24)

    args = parser.parse_args()
    if args.mode == "watermark":
        remove_bottom_right_watermark(args.src, args.dst, args.box_w, args.box_h, args.feather)
    elif args.mode == "composite":
        composite_vertical_onto_plate(
            args.src, args.dst, args.base, args.align_ref, args.left_fade, args.right_fade
        )


if __name__ == "__main__":
    main()
