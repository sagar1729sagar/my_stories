#!/usr/bin/env python3
"""
build_animatic_v1.py — Hybrid & Full Motion Animatic Builder for Scene 28 (SAFETY)

Automatically uses watermark-cleaned live-motion clips from `preViz/assets/clips_clean/SH##.mp4`
(falling back to `preViz/assets/clips/SH##.mp4` if `--use-raw` is passed) whenever available,
and seamlessly fills remaining shots from the locked Stage 3 keyframes (`preViz/assets/keyframes/`)
paired with the timed scratch SFX track (`preViz/assets/audio/scene28_scratch_sfx.wav`).

Audio is assembled in lossless 48kHz stereo PCM before a single final AAC encode so there is
zero priming-sample drift across all 26 cuts.

Examples:
  # Beat 1 Live-Motion + Beats 2-4 Storyboard Hybrid Preview
  python preViz/tools/build_animatic_v1.py --name animatic_beat1_hybrid_preview

  # Full Motion Animatic (once SH01..SH26 are all cleaned)
  python preViz/tools/build_animatic_v1.py --name animatic_v1
"""

import argparse
import math
import os
import shutil
import subprocess
import tempfile
import wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cv2
import numpy as np

SCRIPT_DIR = Path(__file__).resolve().parent
PREVIZ_DIR = SCRIPT_DIR.parent
KF_DIR = PREVIZ_DIR / "assets" / "keyframes"
CLIPS_CLEAN_DIR = PREVIZ_DIR / "assets" / "clips_clean"
CLIPS_RAW_DIR = PREVIZ_DIR / "assets" / "clips"
AUDIO_DIR = PREVIZ_DIR / "assets" / "audio"
OUT_DIR = PREVIZ_DIR / "output"

FPS = 24
W, H = 1920, 1080
SR = 48000

# Master 26-shot timeline synced with shot_list.md & motion.md
# Tuple fields:
#   shot_id, script_ref, beat, orig_dur_s, is_pair, layering, rig_label, action_note, move_style, xfade_cfg
SHOTS = [
    ("SH01", "28A", "BEAT 1", 4.0, False, "LIVE-ACTION", "24mm EWS High Gantry | Static",
     "Establish hazy bloom yard; crane lifts steel bloom while full-PPE Rigger signals from right", "slow_zoom_in", None),
    ("SH02", "28B", "BEAT 1", 4.0, False, "LIVE-ACTION", "100mm WS Profile | Slow Pan L->R",
     "Overhead EOT cranes lift 6m steel blooms off flatbed truck toward yard", "pan_lr", None),
    ("SH03", "28C", "BEAT 1", 3.0, False, "LIVE-ACTION", "50mm MS | Static Tripod",
     "Single Hero Rigger in FULL PPE signals crane operator from right walkway edge", "static", None),
    ("SH04", "28D", "BEAT 1", 3.0, False, "LIVE-ACTION", "24mm Low WS | Slow Tilt Up",
     "Establish 6m solid steel bloom suspended horizontally by TWO wire-rope slings", "tilt_up", None),
    ("SH05", "28E", "BEAT 1", 4.0, False, "LIVE-ACTION", "35mm MS | Steadicam Follow",
     "Raju (36, ZERO PPE) walks casually down center walkway toward suspended bloom", "slow_zoom_in", None),
    ("SH06", "28F-1", "BEAT 1", 2.0, False, "LIVE-ACTION", "85mm ECU Insert | Static",
     "Zero-PPE Insert 1: Bare head — NO safety helmet", "static", None),
    ("SH07", "28F-2", "BEAT 1", 2.0, False, "LIVE-ACTION", "85mm ECU Insert | Static",
     "Zero-PPE Insert 2: Unprotected eyes — NO safety goggles", "static", None),
    ("SH08", "28F-3", "BEAT 1", 2.0, False, "LIVE-ACTION", "50mm Floor ECU Insert | Static",
     "Zero-PPE Insert 3: Worn brown Indian leather chappals — NO safety boots", "static", None),
    ("SH09", "28G", "BEAT 1", 3.0, False, "COMPOSITE", "28mm Low WS | Static Tripod",
     "Overhead crane carries steel bloom high above oblivious bare-headed Raju", "slow_zoom_in", None),

    ("SH10", "28H", "BEAT 2", 2.0, True, "PURE CGI", "100mm Macro ECU | Static | SNAP!",
     "LEFT braided wire-rope sling peels & snaps ~10cm below ferrule (rust dust, zero sparks)", "static", (0.95, 0.14)),
    ("SH11", "28I", "BEAT 2", 4.0, True, "COMPOSITE", "35mm WS Profile | 120fps SLOW-MO",
     "Snapped bloom drops & swings L->R in 120fps slow-mo (30 deg yaw) toward Raju", "static", (0.90, 2.20)),
    ("SH12", "28J", "BEAT 2", 3.0, True, "PURE CGI", "24mm Low Raju POV | 120fps SLOW-MO",
     "Massive 3D steel bloom plunges straight toward Raju's face in slow-mo dread", "slow_zoom_in", (0.65, 1.70)),
    ("SH13", "28K", "BEAT 2", 2.0, False, "LIVE-ACTION", "85mm CU | Static | Real-Time",
     "Full-PPE Hero Rigger spots danger instantly & braces to sprint left", "tight_push", None),
    ("SH14", "28L", "BEAT 2", 3.0, True, "COMPOSITE", "35mm MS | HANDHELD SNAP-BACK",
     "Real-time snap-back: Hero Rigger bursts in & shoves Raju clear off walkway", "handheld", (1.10, 0.35)),
    ("SH15", "28M", "BEAT 2", 2.0, False, "COMPOSITE", "50mm CU Profile | Static",
     "Swinging steel bloom whips mere inches past Raju's unprotected bare head", "micro_shake", None),
    ("SH16", "28N", "BEAT 2", 2.0, False, "COMPOSITE", "35mm Floor MS | Static Ground Plate",
     "Raju skids hard on concrete beside crouched Rigger as 3D bloom sweeps foreground", "micro_shake", None),

    ("SH17", "28O", "BEAT 3", 2.0, True, "PURE CGI", "100mm Macro ECU | 60 deg Hook | 2nd SNAP!",
     "On 60-deg canted/swiveled hook, remaining RIGHT sling snaps in rust dust (zero sparks)", "static", (0.95, 0.14)),
    ("SH18", "28P", "BEAT 3", 3.0, True, "COMPOSITE", "35mm WS Profile | Static | IMPACT",
     "90-deg freed bloom drops straight onto right 3m+ pipe stack, displacing heavy 25cm pipes", "micro_shake", (1.05, 0.24)),
    ("SH19", "28Q", "BEAT 3", 3.0, True, "COMPOSITE", "35mm WS Profile | Static | THUD!",
     "Bloom slams floor away from Raju in huge dust wall; PPE Rigger escapes far left", "micro_shake", (1.05, 0.28)),
    ("SH20", "28R", "BEAT 3", 2.0, False, "LIVE-ACTION", "50mm Frontal CU | Static",
     "Golden-amber dust wall blasts straight into Raju's unprotected eyes (no goggles)", "static", None),

    ("SH21", "28S", "BEAT 4", 3.0, False, "LIVE-ACTION", "35mm Raju POV | Unsteady Handheld",
     "Tear-blurred dust-blinded POV staggers right toward disoriented pipes & fallen bloom", "handheld_sway", None),
    ("SH22", "28T", "BEAT 4", 2.0, False, "LIVE-ACTION", "85mm Floor ECU | Static Ground Plate",
     "Worn brown leather chappal plants onto loose rolling 25cm steel pipe & slips violently", "micro_shake", None),
    ("SH23", "28U", "BEAT 4", 2.0, False, "COMPOSITE", "35mm WS Profile | Static",
     "Raju pitches backward off rolling pipe as right pipe stack cascades; Rigger safe left", "micro_shake", None),
    ("SH24", "28V", "BEAT 4", 3.0, True, "COMPOSITE", "24mm 90 deg Overhead | Static Rig",
     "Pipes crash across sprawled Raju: LEFT hand/arm pinned, RIGHT leg crushed, BARE head struck", "static", (0.95, 0.35)),
    ("SH25", "28W", "BEAT 4", 3.0, True, "COMPOSITE", "50mm Floor CU | Static Ground Plate",
     "Trapped flat on back, rolling 25cm pipe strikes bare head -> Raju loses consciousness", "static", (1.30, 0.22)),
    ("SH26", "28X", "BEAT 4", 4.0, True, "LIVE-ACTION", "24mm 90 deg Overhead | TOTAL SILENCE",
     "Dead silence: golden-amber dust settles over motionless unconscious Raju -> SMASH CUT Sc.29", "static", (0.45, 3.00)),
]

# Shots excluded from the final cut:
# - SH02, SH03: updated SH01 already covers yard establish + crane lift + Rigger signal
# - SH22: director-excluded from final cut
EXCLUDED_SHOTS: set[str] = {"SH02", "SH03", "SH22"}

# Shots enforced as 100% pure dead silence in the final audio mix (no amplified room hiss)
SILENT_SHOTS: set[str] = {"SH26"}

# Director-approved trim windows for live-motion clips: shot_id -> (trim_start_s, trim_dur_s)
# All 23 active final-cut shots (SH01, SH04-SH21, SH23-SH26) locked and frame-verified.
LIVE_TRIMS: dict[str, tuple[float, float]] = {
    # Beat 1 (7 active shots)
    "SH01": (0.0, 3.0),    # Pre-trimmed 3.04s clip: wide establishing + crane lift + Hero Rigger signal
    "SH04": (1.0, 3.875),  # Wide/action (~3.9s from 2nd second): dual-slung bloom & crane hook
    "SH05": (1.0, 3.875),  # Wide/action (~3.9s from 2nd second): Raju walks casually down walkway
    "SH06": (1.0, 3.0),    # Tight PPE insert (3.0s from 2nd second): bare head — no safety helmet
    "SH07": (1.0, 3.0),    # Tight PPE insert (3.0s from 2nd second): unprotected eyes — no goggles
    "SH08": (1.0, 3.0),    # Tight PPE insert (3.0s from 2nd second): worn brown leather chappals
    "SH09": (1.0, 3.875),  # Wide/action (~3.9s from 2nd second): bloom glides over bare-headed Raju
    # Beat 2 (7 active shots)
    "SH10": (0.0, 2.0),    # Pre-trimmed 2.00s macro snap: peel -> whip-SNAP + rust dust (zero sparks)
    "SH11": (1.0, 3.875),  # 4.96s slow-mo clip from 2nd second: full pendulum drop + 30 deg yaw + Rigger crouch
    "SH12": (0.0, 3.0),    # Full 3.00s Start->End slow-mo Raju POV bloom plunge
    "SH13": (0.0, 1.875),  # Cut-on-action right as Hero Rigger lunges off screen-left (trims empty tail)
    "SH14": (0.0, 3.0),    # Full 3.00s Start->End real-time rescue tackle + overhead bloom sweep
    "SH15": (0.0, 3.0),    # Full 3.00s real-time hair's-breadth near-miss pass + Raju reaction
    "SH16": (0.0, 2.5),    # 3.00s floor skid beside crouched Rigger as 3D bloom clears right (tight cut into SH17)
    # Beat 3 (4 active shots)
    "SH17": (0.5, 3.0),    # 4.00s Start->End 60-deg hook 2nd sling snap: strain -> whip-SNAP + rust dust burst
    "SH18": (0.0, 3.5),    # 4.00s Start->End 90-deg bloom drop smashing right pipe stack & displacing heavy 25cm pipes
    "SH19": (0.0, 2.0),    # Full 2.00s Start->End seismic concrete THUD + dust wall while PPE Rigger escapes far left
    "SH20": (0.0, 2.5),    # 3.00s dust blast into Raju's unprotected eyes -> raises dusty hand wiping face
    # Beat 4 (5 active shots; SH22 excluded)
    "SH21": (0.0, 3.25),   # 5.00s tear-blurred blinded POV staggering toward disoriented pipe stack & fallen bloom
    "SH23": (0.0, 2.75),   # 3.00s Raju slipping backward off rolling pipe as right pipe stack cascades; Rigger safe left
    "SH24": (0.0, 3.0),    # Full 3.00s Start->End overhead pipe avalanche pinning left arm, right leg & striking bare head
    "SH25": (0.0, 3.0),    # Full 3.00s Start->End flat-on-back floor CU: rolling 25cm pipe strikes bare head -> knockout
    "SH26": (0.0, 4.5),    # 5.00s Start->End locked overhead TOTAL SILENCE: dust settles over unconscious Raju -> Smash Cut
}


def probe_video_duration_s(clip_path: Path) -> float:
    """Return exact video stream duration in seconds via OpenCV frame count & FPS."""
    cap = cv2.VideoCapture(str(clip_path))
    if not cap.isOpened():
        return 4.958
    try:
        fps = cap.get(cv2.CAP_PROP_FPS) or float(FPS)
        n_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        return (n_frames / fps) if n_frames > 0 else 4.958
    finally:
        cap.release()


def resolve_live_trim(live_path: Path, shot: tuple) -> tuple[float, float]:
    """Resolve frame-exact (trim_start_s, dur_s) obeying the final-cut 2nd-second trim rule."""
    sid, _, _, orig_dur_s = shot[0], shot[1], shot[2], shot[3]
    clip_dur = probe_video_duration_s(live_path)
    if sid in LIVE_TRIMS:
        trim_start, target_dur = LIVE_TRIMS[sid]
    elif clip_dur >= 4.0:
        trim_start = 1.0
        target_dur = 3.875 if orig_dur_s >= 3.0 else 3.0
    else:
        trim_start = 0.0
        target_dur = min(clip_dur, 3.875 if orig_dur_s >= 3.0 else 3.0)

    avail = max(0.25, clip_dur - trim_start)
    clamped = min(target_dur, avail)
    n_frames = max(1, int(math.floor(clamped * FPS + 1e-6)))
    return trim_start, n_frames / FPS


def get_ffmpeg_exe() -> str:
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    import imageio_ffmpeg  # type: ignore

    return imageio_ffmpeg.get_ffmpeg_exe()


def find_fonts() -> tuple[str, str]:
    """Return FFmpeg-escaped (bold_font, mono_font) paths across Windows, macOS, or Linux."""
    bold_candidates = [
        Path("C:/Windows/Fonts/arialbd.ttf"),
        Path("/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
        Path("/Library/Fonts/Arial Bold.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
    ]
    mono_candidates = [
        Path("C:/Windows/Fonts/consolab.ttf"),
        Path("/System/Library/Fonts/Supplemental/Courier New Bold.ttf"),
        Path("/Library/Fonts/Courier New Bold.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"),
    ]
    bold = next((p for p in bold_candidates if p.exists()), bold_candidates[-1])
    mono = next((p for p in mono_candidates if p.exists()), mono_candidates[-1])

    def esc_font(p: Path) -> str:
        s = str(p).replace("\\", "/")
        return s.replace(":", "\\:")

    return esc_font(bold), esc_font(mono)


def _esc(txt: str) -> str:
    return (
        txt.replace("'", "\u2019")
        .replace("\\", "\\\\")
        .replace(":", "\\:")
        .replace(",", "\\,")
        .replace("%", "\\%")
    )


def _single_motion_filter(dur: float, style: str) -> str:
    frames = int(round(dur * FPS))
    if style == "pan_lr":
        return (
            f"scale=2160:1215:flags=lanczos,"
            f"zoompan=z='1.06':x='(iw-iw/zoom)*on/{max(1, frames-1)}':y='(ih-ih/zoom)/2':d={frames}:s={W}x{H}:fps={FPS}"
        )
    if style == "tilt_up":
        return (
            f"scale=2160:1215:flags=lanczos,"
            f"zoompan=z='1.07':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)*(1-on/{max(1, frames-1)})':d={frames}:s={W}x{H}:fps={FPS}"
        )
    if style == "slow_zoom_in":
        return (
            f"scale=2160:1215:flags=lanczos,"
            f"zoompan=z='1.0+0.045*on/{max(1, frames-1)}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d={frames}:s={W}x{H}:fps={FPS}"
        )
    if style == "tight_push":
        return (
            f"scale=2160:1215:flags=lanczos,"
            f"zoompan=z='1.0+0.065*on/{max(1, frames-1)}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d={frames}:s={W}x{H}:fps={FPS}"
        )
    if style == "handheld_sway":
        return (
            f"scale=2160:1215:flags=lanczos,"
            f"zoompan=z='1.05+0.025*on/{max(1, frames-1)}':"
            f"x='(iw-iw/zoom)/2+16*sin(on*0.26)':y='(ih-ih/zoom)/2+10*cos(on*0.33)':d={frames}:s={W}x{H}:fps={FPS}"
        )
    if style == "micro_shake":
        return (
            f"scale=2160:1215:flags=lanczos,"
            f"zoompan=z='1.035':"
            f"x='(iw-iw/zoom)/2+9*sin(on*1.45)*exp(-on/24)':y='(ih-ih/zoom)/2+7*cos(on*1.75)*exp(-on/24)':d={frames}:s={W}x{H}:fps={FPS}"
        )
    return (
        f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,"
        f"crop={W}:{H},fps={FPS}"
    )


def build_hud_vf(
    shot: tuple,
    dur: float,
    is_live: bool,
    t_start_global: float,
    font_bold: str,
    font_mono: str,
) -> str:
    sid, sref, beat, _, is_pair, layering, rig_label, action_note, _, _ = shot
    badge_col = (
        "0x1565C0@0.90"
        if is_live
        else (
            "0x2E7D32@0.88"
            if layering == "LIVE-ACTION"
            else ("0xC62828@0.88" if layering == "PURE CGI" else "0xE65100@0.88")
        )
    )
    src_tag = "LIVE I2V" if is_live else ("STORYBOARD (S->E)" if is_pair else "STORYBOARD")
    top_left = _esc(f"SAFETY  |  SCENE 28  |  {sid} ({sref})  |  {beat}  |  {dur:.1f}s")
    top_right = _esc(f" {layering}  |  {src_tag} ")
    bot_line1 = _esc(rig_label)
    bot_line2 = _esc(action_note)
    return (
        f",drawbox=x=0:y=0:w={W}:h=56:color=black@0.62:t=fill"
        f",drawbox=x=0:y={H-86}:w={W}:h=86:color=black@0.68:t=fill"
        f",drawtext=fontfile='{font_mono}':text='{top_left}':x=28:y=16:fontsize=24:fontcolor=white"
        f",drawtext=fontfile='{font_bold}':text='{top_right}':x={W}-tw-28:y=15:fontsize=22:fontcolor=white:box=1:boxcolor={badge_col}:boxborderw=8"
        f",drawtext=fontfile='{font_mono}':text='{bot_line1}':x=28:y={H-74}:fontsize=22:fontcolor=0xFFD54F"
        f",drawtext=fontfile='{font_bold}':text='{bot_line2}':x=28:y={H-42}:fontsize=21:fontcolor=white"
        f",drawtext=fontfile='{font_mono}':text='T+':x={W}-190:y={H-68}:fontsize=22:fontcolor=0xB0BEC5"
        f",drawtext=fontfile='{font_mono}':text='%{{eif\\:{int(round(t_start_global))}+t\\:d\\:2}}s':x={W}-148:y={H-68}:fontsize=22:fontcolor=white"
    )


def render_live_video_segment(
    ffmpeg_exe: str,
    live_path: Path,
    shot: tuple,
    trim_start: float,
    dur: float,
    tmp_dir: Path,
    burnin: bool,
    t_start_global: float,
    font_bold: str,
    font_mono: str,
) -> Path:
    sid = shot[0]
    out_clip = tmp_dir / f"{sid}_{'crew' if burnin else 'clean'}.mp4"
    hud = build_hud_vf(shot, dur, True, t_start_global, font_bold, font_mono) if burnin else ""
    vf = (
        f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,"
        f"crop={W}:{H},fps={FPS}{hud},format=yuv420p"
    )
    n_frames = int(round(dur * FPS))
    cmd = [
        ffmpeg_exe,
        "-y",
        "-loglevel",
        "error",
        "-ss",
        f"{trim_start:.6f}",
        "-i",
        str(live_path),
        "-frames:v",
        str(n_frames),
        "-an",
        "-vf",
        vf,
        "-r",
        str(FPS),
        "-c:v",
        "libx264",
        "-preset",
        "fast",
        "-crf",
        "17",
        "-pix_fmt",
        "yuv420p",
        str(out_clip),
    ]
    subprocess.run(cmd, check=True)
    return out_clip


def render_storyboard_video_segment(
    ffmpeg_exe: str,
    shot: tuple,
    dur: float,
    tmp_dir: Path,
    burnin: bool,
    t_start_global: float,
    font_bold: str,
    font_mono: str,
) -> Path:
    sid, _, _, _, is_pair, _, _, _, move_style, xfade_cfg = shot
    out_clip = tmp_dir / f"{sid}_{'crew' if burnin else 'clean'}.mp4"
    start_img = KF_DIR / f"{sid}_start.png"
    end_img = KF_DIR / f"{sid}_end.png"
    hud = build_hud_vf(shot, dur, False, t_start_global, font_bold, font_mono) if burnin else ""

    if not is_pair:
        uses_zoompan = move_style in (
            "pan_lr",
            "tilt_up",
            "slow_zoom_in",
            "tight_push",
            "handheld_sway",
            "micro_shake",
        )
        vf = _single_motion_filter(dur, move_style) + hud + ",format=yuv420p"
        if uses_zoompan:
            cmd = [
                ffmpeg_exe,
                "-y",
                "-loglevel",
                "error",
                "-i",
                str(start_img),
                "-vf",
                vf,
                "-t",
                f"{dur:.3f}",
                "-r",
                str(FPS),
                "-c:v",
                "libx264",
                "-preset",
                "fast",
                "-crf",
                "17",
                "-pix_fmt",
                "yuv420p",
                str(out_clip),
            ]
        else:
            cmd = [
                ffmpeg_exe,
                "-y",
                "-loglevel",
                "error",
                "-loop",
                "1",
                "-t",
                f"{dur:.3f}",
                "-i",
                str(start_img),
                "-vf",
                vf,
                "-r",
                str(FPS),
                "-c:v",
                "libx264",
                "-preset",
                "fast",
                "-crf",
                "17",
                "-pix_fmt",
                "yuv420p",
                str(out_clip),
            ]
    else:
        hold_s, xfade_s = xfade_cfg
        dur_a = hold_s + xfade_s
        dur_b = max(0.35, dur - hold_s)
        base_scale = (
            f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,"
            f"crop={W}:{H},fps={FPS},format=yuv420p"
        )
        fc = (
            f"[0:v]{base_scale},trim=duration={dur_a:.3f},setpts=PTS-STARTPTS[v0];"
            f"[1:v]{base_scale},trim=duration={dur_b:.3f},setpts=PTS-STARTPTS[v1];"
            f"[v0][v1]xfade=transition=fade:duration={xfade_s:.3f}:offset={hold_s:.3f},"
            f"trim=duration={dur:.3f},setpts=PTS-STARTPTS{hud},format=yuv420p[vout]"
        )
        cmd = [
            ffmpeg_exe,
            "-y",
            "-loglevel",
            "error",
            "-loop",
            "1",
            "-t",
            f"{dur_a + 0.2:.3f}",
            "-i",
            str(start_img),
            "-loop",
            "1",
            "-t",
            f"{dur_b + 0.2:.3f}",
            "-i",
            str(end_img),
            "-filter_complex",
            fc,
            "-map",
            "[vout]",
            "-r",
            str(FPS),
            "-c:v",
            "libx264",
            "-preset",
            "fast",
            "-crf",
            "17",
            "-pix_fmt",
            "yuv420p",
            str(out_clip),
        ]
    subprocess.run(cmd, check=True)
    return out_clip


def extract_live_audio_pcm(
    ffmpeg_exe: str, live_path: Path, trim_start: float, dur: float, tmp_dir: Path, sid: str
) -> np.ndarray:
    """Extract trimmed native clip audio as float32 stereo array of exact length int(round(dur*SR))."""
    n_target = int(round(dur * SR))
    if sid in SILENT_SHOTS:
        return np.zeros((n_target, 2), dtype=np.float32)
    wav_path = tmp_dir / f"{sid}_audio.wav"
    cmd = [
        ffmpeg_exe,
        "-y",
        "-loglevel",
        "error",
        "-ss",
        f"{trim_start:.3f}",
        "-i",
        str(live_path),
        "-t",
        f"{dur:.3f}",
        "-vn",
        "-ac",
        "2",
        "-ar",
        str(SR),
        "-c:a",
        "pcm_s16le",
        str(wav_path),
    ]
    res = subprocess.run(cmd, capture_output=True)
    if res.returncode != 0 or not wav_path.exists():
        return np.zeros((n_target, 2), dtype=np.float32)

    with wave.open(str(wav_path), "rb") as wf:
        raw = wf.readframes(wf.getnframes())
    arr = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    arr = arr.reshape(-1, 2)
    if len(arr) < n_target:
        pad = np.zeros((n_target - len(arr), 2), dtype=np.float32)
        arr = np.vstack([arr, pad])
    else:
        arr = arr[:n_target]

    # Gentle RMS target matching so all Omni clips sit cohesively beside scratch SFX
    rms = float(np.sqrt(np.mean(arr**2))) + 1e-6
    target_rms = 0.095
    gain = min(2.2, max(0.35, target_rms / rms))
    arr = np.tanh(arr * gain * 1.1) / 1.1

    # 25ms edge fades to avoid any cut click
    fade_n = min(int(0.025 * SR), n_target // 4)
    if fade_n > 0:
        ramp = np.linspace(0.0, 1.0, fade_n, dtype=np.float32)[:, None]
        arr[:fade_n] *= ramp
        arr[-fade_n:] *= ramp[::-1]
    return arr


def load_scratch_wav() -> np.ndarray:
    scratch_path = AUDIO_DIR / "scene28_scratch_sfx.wav"
    with wave.open(str(scratch_path), "rb") as wf:
        assert wf.getframerate() == SR and wf.getnchannels() == 2
        raw = wf.readframes(wf.getnframes())
    return (np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0).reshape(-1, 2)


def assemble_video_and_audio(
    ffmpeg_exe: str,
    video_clips: list[Path],
    master_audio_wav: Path,
    out_mp4: Path,
    tmp_dir: Path,
    tag: str,
) -> None:
    black_tail = tmp_dir / f"black_tail_{tag}.mp4"
    subprocess.run(
        [
            ffmpeg_exe,
            "-y",
            "-loglevel",
            "error",
            "-f",
            "lavfi",
            "-i",
            f"color=c=black:s={W}x{H}:r={FPS}:d=0.8",
            "-c:v",
            "libx264",
            "-preset",
            "fast",
            "-crf",
            "17",
            "-pix_fmt",
            "yuv420p",
            str(black_tail),
        ],
        check=True,
    )

    concat_list = tmp_dir / f"concat_{tag}.txt"
    with open(concat_list, "w", encoding="utf-8") as f:
        for c in video_clips + [black_tail]:
            p_fwd = str(c).replace("\\", "/")
            f.write(f"file '{p_fwd}'\n")

    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            ffmpeg_exe,
            "-y",
            "-loglevel",
            "error",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(concat_list),
            "-i",
            str(master_audio_wav),
            "-c:v",
            "copy",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-ar",
            str(SR),
            "-movflags",
            "+faststart",
            str(out_mp4),
        ],
        check=True,
    )
    sz = out_mp4.stat().st_size / (1024 * 1024)
    print(f"[DONE] Assembled {out_mp4} ({sz:.2f} MB)")


def main() -> None:
    import sys

    parser = argparse.ArgumentParser(description="Build Scene 28 Full Motion / Hybrid Animatic.")
    parser.add_argument(
        "--name",
        type=str,
        default="animatic_v1",
        help="Output base filename inside preViz/output/ (default: animatic_v1).",
    )
    parser.add_argument(
        "--use-raw",
        action="store_true",
        help="Read live clips from assets/clips/ instead of assets/clips_clean/.",
    )
    parser.add_argument(
        "--clean-only",
        action="store_true",
        help="Export only the clean cut (`<name>.mp4`) and skip the crew burn-in render.",
    )
    parser.add_argument(
        "--beat1-only",
        action="store_true",
        help="Assemble only active Beat 1 shots instead of the full timeline.",
    )
    parser.add_argument(
        "--include-excluded",
        action="store_true",
        help="Include shots normally excluded from the final cut (SH02, SH03, SH22).",
    )
    args = parser.parse_args()

    ffmpeg_exe = get_ffmpeg_exe()
    font_bold, font_mono = find_fonts()
    clip_dir = CLIPS_RAW_DIR if args.use_raw else CLIPS_CLEAN_DIR

    active_shots = [s for s in SHOTS if args.include_excluded or s[0] not in EXCLUDED_SHOTS]
    shots_to_run = [s for s in active_shots if s[2] == "BEAT 1"] if args.beat1_only else active_shots

    # Auto-clean any active shot present in assets/clips/ but missing from assets/clips_clean/
    if not args.use_raw:
        missing_clean = [
            s[0]
            for s in shots_to_run
            if not (CLIPS_CLEAN_DIR / f"{s[0]}.mp4").exists() and (CLIPS_RAW_DIR / f"{s[0]}.mp4").exists()
        ]
        if missing_clean:
            clean_script = SCRIPT_DIR / "clean_clip.py"
            print(f"[AUTO-CLEAN] Cleaning {len(missing_clean)} missing clips into clips_clean/: {' '.join(missing_clean)}")
            subprocess.run([sys.executable, str(clean_script), "--shots", *missing_clean], check=True)

    # Compute original storyboard offsets (for scratch SFX fallback if any clip is absent) & new live timeline offsets
    orig_offsets: dict[str, tuple[float, float]] = {}
    t_orig = 0.0
    for s in SHOTS:
        orig_offsets[s[0]] = (t_orig, s[3])
        t_orig += s[3]

    plan = []
    t_new = 0.0
    live_count = 0
    for s in shots_to_run:
        sid = s[0]
        live_p = clip_dir / f"{sid}.mp4"
        is_live = live_p.exists()
        if is_live:
            live_count += 1
            trim_start, dur = resolve_live_trim(live_p, s)
        else:
            trim_start, dur = 0.0, s[3]
        plan.append((s, is_live, live_p, trim_start, dur, t_new))
        t_new += dur

    # Load scratch WAV only if at least one storyboard fallback is needed
    scratch_pcm = load_scratch_wav() if live_count < len(plan) else None

    excl_note = "" if args.include_excluded else f" (excluding {', '.join(sorted(EXCLUDED_SHOTS))})"
    print(
        f"Building `{args.name}`{excl_note}: {live_count}/{len(plan)} LIVE clips from `{clip_dir.name}/`, "
        f"{len(plan) - live_count} storyboard fallbacks, total runtime = {t_new:.2f}s (+0.8s tail)"
    )

    out_clean = OUT_DIR / f"{args.name}.mp4"
    out_crew = OUT_DIR / f"{args.name}_crew_burnin.mp4"

    with tempfile.TemporaryDirectory(prefix="safety_s28_v1_") as tmp_str:
        tmp_dir = Path(tmp_str)

        def _render_one(item):
            idx, (shot, is_live, live_p, trim_start, dur, t0) = item
            if is_live:
                c_clean = render_live_video_segment(
                    ffmpeg_exe, live_p, shot, trim_start, dur, tmp_dir, False, t0, font_bold, font_mono
                )
                c_crew = (
                    None
                    if args.clean_only
                    else render_live_video_segment(
                        ffmpeg_exe, live_p, shot, trim_start, dur, tmp_dir, True, t0, font_bold, font_mono
                    )
                )
                aud = extract_live_audio_pcm(ffmpeg_exe, live_p, trim_start, dur, tmp_dir, shot[0])
                sil = " | SILENT" if shot[0] in SILENT_SHOTS else ""
                tag = f"LIVE {trim_start:.2f}s->{trim_start + dur:.2f}s{sil}"
            else:
                assert scratch_pcm is not None
                c_clean = render_storyboard_video_segment(
                    ffmpeg_exe, shot, dur, tmp_dir, False, t0, font_bold, font_mono
                )
                c_crew = (
                    None
                    if args.clean_only
                    else render_storyboard_video_segment(
                        ffmpeg_exe, shot, dur, tmp_dir, True, t0, font_bold, font_mono
                    )
                )
                orig_t0, _ = orig_offsets[shot[0]]
                i0 = int(round(orig_t0 * SR))
                n_s = int(round(dur * SR))
                aud = scratch_pcm[i0 : i0 + n_s].copy()
                if len(aud) < n_s:
                    aud = np.vstack([aud, np.zeros((n_s - len(aud), 2), dtype=np.float32)])
                if idx > 1 and plan[idx - 2][1]:
                    fn = min(int(0.03 * SR), len(aud) // 4)
                    aud[:fn] *= np.linspace(0.0, 1.0, fn, dtype=np.float32)[:, None]
                tag = "BOARD"
            print(f"[{idx:02d}/{len(plan):02d}] {shot[0]} ({shot[1]}, {dur:.3f}s) [{tag}]")
            return c_clean, c_crew, aud

        with ThreadPoolExecutor(max_workers=4) as ex:
            results = list(ex.map(_render_one, enumerate(plan, start=1)))

        clean_clips = [r[0] for r in results]
        crew_clips = [r[1] for r in results if r[1] is not None]
        # Append 0.8s silent Smash-Cut black tail audio
        tail_aud = np.zeros((int(round(0.8 * SR)), 2), dtype=np.float32)
        master_pcm = np.vstack([r[2] for r in results] + [tail_aud])
        master_int16 = np.clip(master_pcm * 32767.0, -32767, 32767).astype(np.int16)

        master_wav = tmp_dir / "master_audio.wav"
        with wave.open(str(master_wav), "wb") as wf:
            wf.setnchannels(2)
            wf.setsampwidth(2)
            wf.setframerate(SR)
            wf.writeframes(master_int16.tobytes())

        assemble_video_and_audio(ffmpeg_exe, clean_clips, master_wav, out_clean, tmp_dir, "clean")
        if not args.clean_only:
            assemble_video_and_audio(ffmpeg_exe, crew_clips, master_wav, out_crew, tmp_dir, "crew")


if __name__ == "__main__":
    main()
