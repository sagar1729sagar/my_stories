#!/usr/bin/env python3
"""
clean_clip.py — Batch Gemini Omni Watermark Cleaner for Scene 28 Pre-Viz Clips

Removes the fixed bottom-right Gemini Omni sparkle watermark (centered at
(1739.5, 899.5) on 1920x1080 clips) using calibrated 8-way symmetric inverse
alpha-blending + thin 4px hairline rim polish, while muxing the original native
AAC audio stream untouched (-c:a copy) via FFmpeg.

Cleaned clips are written to `preViz/assets/clips_clean/` by default so the
raw downloads in `preViz/assets/clips/` remain intact.

Examples:
  python preViz/tools/clean_clip.py --all
  python preViz/tools/clean_clip.py --shots SH01 SH02 SH03
  python preViz/tools/clean_clip.py --input preViz/assets/clips/SH02.mp4 --output preViz/assets/clips_clean/SH02.mp4
"""

import argparse
import glob
import os
import shutil
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

SCRIPT_DIR = Path(__file__).resolve().parent
PREVIZ_DIR = SCRIPT_DIR.parent
CLIPS_DIR = PREVIZ_DIR / "assets" / "clips"
CLEAN_DIR = PREVIZ_DIR / "assets" / "clips_clean"
MATTE_PATH = SCRIPT_DIR / "gemini_omni_alpha_80x80.npy"

# Exact 80x80 watermark box centered at (1739.5, 899.5) on 1920x1080 frames
WM_X0, WM_X1 = 1700, 1780
WM_Y0, WM_Y1 = 860, 940
PAD = 10  # Padded 100x100 working ROI for rim inpainting context


def get_ffmpeg_exe() -> str:
    """Resolve ffmpeg binary from system PATH or imageio-ffmpeg."""
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    try:
        import imageio_ffmpeg  # type: ignore

        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError as exc:
        raise RuntimeError(
            "FFmpeg not found on PATH and `imageio-ffmpeg` is not installed. "
            "Run `pip install imageio-ffmpeg` first."
        ) from exc


def load_watermark_matte() -> tuple[np.ndarray, np.ndarray]:
    """Load the calibrated 80x80 alpha matte and construct padded 100x100 alpha & rim masks."""
    if not MATTE_PATH.exists():
        raise FileNotFoundError(
            f"Calibrated watermark matte not found at {MATTE_PATH}."
        )
    sym = np.load(MATTE_PATH).astype(np.float32)
    if sym.shape != (80, 80):
        raise ValueError(f"Expected 80x80 matte, got {sym.shape}")

    # Build padded 100x100 alpha array and thin 4px hairline perimeter rim mask
    alpha_pad = np.zeros((80 + 2 * PAD, 80 + 2 * PAD), dtype=np.float32)
    alpha_pad[PAD : PAD + 80, PAD : PAD + 80] = sym

    star_bin = (sym > 0.02).astype(np.uint8)
    k_outer = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    k_inner = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    rim = cv2.dilate(star_bin, k_outer, iterations=1) - cv2.erode(
        star_bin, k_inner, iterations=1
    )
    rim_pad = np.zeros((80 + 2 * PAD, 80 + 2 * PAD), dtype=np.uint8)
    rim_pad[PAD : PAD + 80, PAD : PAD + 80] = np.clip(rim, 0, 1) * 255
    return alpha_pad[:, :, None], rim_pad


def clean_frame_roi(
    frame: np.ndarray,
    alpha_3ch: np.ndarray,
    inv_one_minus_alpha: np.ndarray,
    rim_mask: np.ndarray,
) -> np.ndarray:
    """In-place remove the Gemini Omni sparkle from a 1920x1080 BGR frame."""
    y0, y1 = WM_Y0 - PAD, WM_Y1 + PAD
    x0, x1 = WM_X0 - PAD, WM_X1 + PAD
    roi = frame[y0:y1, x0:x1].astype(np.float32)
    rec = np.clip((roi - alpha_3ch * 255.0) * inv_one_minus_alpha, 0.0, 255.0).astype(
        np.uint8
    )
    rec_pol = cv2.inpaint(rec, rim_mask, 3, cv2.INPAINT_TELEA)
    frame[y0:y1, x0:x1] = rec_pol
    return frame


def clean_video_clip(
    src_path: Path,
    dst_path: Path,
    alpha_3ch: np.ndarray,
    rim_mask: np.ndarray,
    ffmpeg_exe: str,
    crf: int = 16,
    preset: str = "fast",
) -> None:
    """Clean every frame of `src_path` and stream directly to FFmpeg preserving native AAC audio."""
    cap = cv2.VideoCapture(str(src_path))
    if not cap.isOpened():
        raise RuntimeError(f"Failed to open input video: {src_path}")

    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS) or 24.0
    n_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    if (w, h) != (1920, 1080):
        cap.release()
        raise ValueError(
            f"{src_path.name}: expected 1920x1080 Gemini Omni clip, got {w}x{h}"
        )

    dst_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_out = dst_path.with_suffix(".tmp.mp4")

    # Pipe cleaned raw BGR24 frames into FFmpeg input 0; copy native audio from input 1
    cmd = [
        ffmpeg_exe,
        "-y",
        "-loglevel",
        "error",
        "-f",
        "rawvideo",
        "-vcodec",
        "rawvideo",
        "-pix_fmt",
        "bgr24",
        "-s",
        f"{w}x{h}",
        "-r",
        f"{fps:.6f}",
        "-i",
        "-",
        "-i",
        str(src_path),
        "-map",
        "0:v:0",
        "-map",
        "1:a?",
        "-c:v",
        "libx264",
        "-preset",
        preset,
        "-crf",
        str(crf),
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "copy",
        "-movflags",
        "+faststart",
        "-shortest",
        str(tmp_out),
    ]

    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.stdin is not None
    inv_one_minus_alpha = 1.0 / np.maximum(1.0 - alpha_3ch, 0.25)

    processed = 0
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            clean_frame_roi(frame, alpha_3ch, inv_one_minus_alpha, rim_mask)
            proc.stdin.write(frame.tobytes())
            processed += 1
        proc.stdin.close()
        stderr_data = proc.stderr.read().decode("utf-8", errors="replace") if proc.stderr else ""
        ret = proc.wait()
        if ret != 0:
            raise RuntimeError(f"FFmpeg failed on {src_path.name} (code {ret}): {stderr_data}")
    finally:
        cap.release()

    if dst_path.exists():
        dst_path.unlink()
    tmp_out.rename(dst_path)
    sz_mb = dst_path.stat().st_size / (1024 * 1024)
    print(
        f"[CLEAN] {src_path.name} -> {dst_path} "
        f"({processed}/{n_frames} frames @ {fps:.2f}fps, {sz_mb:.2f} MB, native audio copied)"
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Remove bottom-right Gemini Omni sparkle watermark while preserving native AAC audio."
    )
    parser.add_argument("--input", type=Path, help="Single input MP4 path.")
    parser.add_argument("--output", type=Path, help="Single output MP4 path.")
    parser.add_argument(
        "--shots",
        nargs="+",
        help="List of shot IDs (e.g. SH01 SH02 ... SH09) to clean from assets/clips/ into assets/clips_clean/.",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Clean all SH*.mp4 clips found in preViz/assets/clips/.",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=CLEAN_DIR,
        help="Output directory for batch mode (default: preViz/assets/clips_clean).",
    )
    parser.add_argument("--crf", type=int, default=16, help="H.264 CRF quality (default: 16).")
    parser.add_argument("--preset", type=str, default="fast", help="x264 preset (default: fast).")
    args = parser.parse_args()

    ffmpeg_exe = get_ffmpeg_exe()
    alpha_3ch, rim_mask = load_watermark_matte()

    if args.input:
        out_path = args.output or (args.out_dir / args.input.name)
        clean_video_clip(args.input, out_path, alpha_3ch, rim_mask, ffmpeg_exe, args.crf, args.preset)
        return

    targets: list[Path] = []
    if args.all:
        targets = [Path(p) for p in sorted(glob.glob(str(CLIPS_DIR / "SH*.mp4")))]
    elif args.shots:
        for sid in args.shots:
            name = sid if sid.endswith(".mp4") else f"{sid}.mp4"
            p = CLIPS_DIR / name
            if not p.exists():
                raise FileNotFoundError(f"Clip not found: {p}")
            targets.append(p)
    else:
        parser.error("Provide --all, --shots SH01 ..., or --input <file>.")

    if not targets:
        print("No matching clips found.")
        sys.exit(1)

    for src in targets:
        dst = args.out_dir / src.name
        clean_video_clip(src, dst, alpha_3ch, rim_mask, ffmpeg_exe, args.crf, args.preset)


if __name__ == "__main__":
    main()
