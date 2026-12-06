#!/usr/bin/env python3
"""
Scene 28 Storyboard Animatic (v0) + Scratch SFX Builder for SAFETY (Telugu Short Film).

Produces:
  1. preViz/assets/audio/scene28_scratch_sfx.wav   (48kHz stereo procedural scratch SFX timeline)
  2. preViz/output/animatic_storyboard_v0.mp4      (1920x1080, 24fps clean director's cut)
  3. preViz/output/animatic_storyboard_v0_crew_burnin.mp4  (1920x1080, 24fps on-set crew burn-in cut)

Uses all 36 locked Stage 3 keyframes (SH01_start.png .. SH26_end.png) with exact shot timings
from preViz/shot_list.md and preViz/prompts/motion.md (~74 seconds total).
"""

import math
import os
import random
import struct
import subprocess
import tempfile
import wave

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PREVIZ_DIR = os.path.dirname(SCRIPT_DIR)
KF_DIR = os.path.join(PREVIZ_DIR, "assets", "keyframes")
AUDIO_DIR = os.path.join(PREVIZ_DIR, "assets", "audio")
OUT_DIR = os.path.join(PREVIZ_DIR, "output")

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

FPS = 24
W, H = 1920, 1080

# Master 26-shot timeline synced with shot_list.md & motion.md
# Tuple fields:
#   shot_id, script_ref, beat, duration_s, is_pair, layering, rig_label, action_note, move_style, xfade_cfg
#   xfade_cfg (for pairs): (hold_start_s, xfade_s)  -> remainder is hold_end_s
SHOTS = [
    ("SH01", "28A", "BEAT 1", 4.0, False, "LIVE-ACTION", "24mm EWS High Gantry | Static",
     "Establish hazy sodium-vapor bloom yard; cranes left, walkway center, pipe stacks right", "slow_zoom_in", None),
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


def generate_scratch_sfx(wav_path):
    """Synthesize a timed 48kHz stereo scratch industrial SFX track synced to exact shot timestamps."""
    sr = 48000
    total_dur = sum(s[3] for s in SHOTS)
    n_samples = int(round(total_dur * sr))
    buf_l = [0.0] * n_samples
    buf_r = [0.0] * n_samples
    rng = random.Random(2828)

    # Compute exact start time of each shot
    t_map = {}
    cur = 0.0
    for s in SHOTS:
        t_map[s[0]] = (cur, cur + s[3])
        cur += s[3]

    def add_sample(i, vl, vr=None):
        if 0 <= i < n_samples:
            buf_l[i] += vl
            buf_r[i] += (vl if vr is None else vr)

    # 1. Continuous steel-plant industrial bay drone & low air rumble (0.0s .. SH25 impact at 68.5s)
    #    Drops into muffled 120fps slow-mo during SH11-SH12 (31..38s) and cuts to TOTAL SILENCE at SH26 (70..74s)!
    sh11_s, _ = t_map["SH11"]
    _, sh12_e = t_map["SH12"]
    sh25_s, _ = t_map["SH25"]
    sh26_s, sh26_e = t_map["SH26"]
    cutoff_t = sh25_s + 1.55  # Right at head impact -> vacuum drop into silence!

    lp_noise = 0.0
    for i in range(n_samples):
        t = i / sr
        if t >= sh26_s:
            # 100% eerie silence on SH26 (tiny 0.15s tail decay into absolute silence)
            if t < sh26_s + 0.18:
                fade = max(0.0, 1.0 - (t - sh26_s) / 0.18)
                add_sample(i, 0.015 * fade * math.sin(2 * math.pi * 48 * t))
            continue

        # Smooth slow-mo envelope during SH11-SH12
        slow_mo = 0.0
        if sh11_s <= t <= sh12_e:
            slow_mo = 1.0
        # Vacuum dip just before SH26
        vac = 1.0
        if t > cutoff_t:
            vac = max(0.0, 1.0 - (t - cutoff_t) / (sh26_s - cutoff_t)) ** 1.8

        # Filtered brown industrial bay rumble
        raw_n = rng.uniform(-1.0, 1.0)
        alpha = 0.015 if slow_mo else 0.045
        lp_noise = lp_noise + alpha * (raw_n - lp_noise)

        drone = (
            0.095 * math.sin(2 * math.pi * 54.0 * t)
            + 0.055 * math.sin(2 * math.pi * 108.5 * t + 0.4)
            + 0.032 * math.sin(2 * math.pi * 162.0 * t) * (1.0 - 0.85 * slow_mo)
            + 0.24 * lp_noise
        )
        # Slow-mo deep heartbeat pulse during SH11-SH12
        if slow_mo:
            hb_phase = (t - sh11_s) % 1.05
            if hb_phase < 0.22:
                env = math.sin(math.pi * hb_phase / 0.22) ** 2
                drone += 0.26 * env * math.sin(2 * math.pi * 44.0 * t)
            elif 0.28 < hb_phase < 0.46:
                env = math.sin(math.pi * (hb_phase - 0.28) / 0.18) ** 2
                drone += 0.18 * env * math.sin(2 * math.pi * 39.0 * t)

        add_sample(i, drone * vac)

    # 2. Overhead EOT crane electric hoist whine (SH02, SH04, SH09)
    for sid, amp in [("SH02", 0.065), ("SH04", 0.055), ("SH09", 0.075)]:
        t0, t1 = t_map[sid]
        i0, i1 = int(t0 * sr), int(t1 * sr)
        for i in range(i0, i1):
            u = (i - i0) / max(1, i1 - i0)
            env = math.sin(math.pi * min(1.0, u / 0.12)) if u < 0.12 else (math.sin(math.pi * min(1.0, (1.0 - u) / 0.15)) if u > 0.85 else 1.0)
            t = i / sr
            whine = amp * env * (0.65 * math.sin(2 * math.pi * (285 + 18 * u) * t) + 0.35 * math.sin(2 * math.pi * (570 + 36 * u) * t))
            add_sample(i, whine * 0.9, whine * 1.1)

    def add_metallic_snap(t_hit, gain=0.82):
        """Sharp taut steel cable whip-SNAP (టప్!) + high metallic spring ring + low recoil thump."""
        i0 = int(t_hit * sr)
        dur_s = 0.65
        n = int(dur_s * sr)
        for k in range(n):
            dt = k / sr
            # Initial razor-sharp crack (0..18ms)
            crack = rng.uniform(-1.0, 1.0) * math.exp(-dt / 0.008) * 1.25
            # Whipping steel wire harmonic twang
            twang = (
                0.55 * math.sin(2 * math.pi * (1480 * math.exp(-dt * 4.5)) * dt) * math.exp(-dt / 0.085)
                + 0.38 * math.sin(2 * math.pi * 2340 * dt) * math.exp(-dt / 0.055)
                + 0.30 * math.sin(2 * math.pi * 760 * dt) * math.exp(-dt / 0.14)
            )
            # Crane hook recoil thump
            thump = 0.60 * math.sin(2 * math.pi * (115 * math.exp(-dt * 12)) * dt) * math.exp(-dt / 0.07)
            val = gain * (crack + twang + thump)
            add_sample(i0 + k, val, val * 0.96)

    def add_heavy_crash(t_hit, dur_s=1.45, gain=0.88, metallic=0.65, sub_hz=58.0):
        """Massive industrial steel crash / hollow pipe clang / seismic concrete THUD."""
        i0 = int(t_hit * sr)
        n = int(dur_s * sr)
        lp = 0.0
        for k in range(n):
            dt = k / sr
            raw = rng.uniform(-1.0, 1.0)
            lp = lp + 0.08 * (raw - lp)
            # Sub-bass seismic slam
            sub = 0.95 * math.sin(2 * math.pi * (sub_hz * math.exp(-dt * 3.5)) * dt) * math.exp(-dt / 0.24)
            # Hollow steel pipe resonant bell overtones
            ring = metallic * (
                0.32 * math.sin(2 * math.pi * 312 * dt) * math.exp(-dt / 0.32)
                + 0.26 * math.sin(2 * math.pi * 548 * dt) * math.exp(-dt / 0.24)
                + 0.18 * math.sin(2 * math.pi * 892 * dt) * math.exp(-dt / 0.16)
            )
            # Dust / rubble roar
            roar = 0.85 * lp * math.exp(-dt / (dur_s * 0.42))
            v = gain * (sub + ring + roar)
            add_sample(i0 + k, v, v)

    def add_whoosh(t_start, dur_s=0.95, gain=0.55, pan_lr=True):
        """Fast heavy steel air-whoosh sweeping across camera."""
        i0 = int(t_start * sr)
        n = int(dur_s * sr)
        lp = 0.0
        for k in range(n):
            u = k / max(1, n - 1)
            env = math.sin(math.pi * u) ** 1.6
            raw = rng.uniform(-1.0, 1.0)
            lp = lp + (0.04 + 0.16 * env) * (raw - lp)
            v = gain * env * (1.8 * lp + 0.25 * math.sin(2 * math.pi * (120 + 90 * env) * (k / sr)))
            if pan_lr:
                add_sample(i0 + k, v * (1.2 - 0.8 * u), v * (0.4 + 0.8 * u))
            else:
                add_sample(i0 + k, v, v)

    # Beat 2 SFX cues
    add_metallic_snap(t_map["SH10"][0] + 0.96, gain=0.84)            # SH10: 1st sling SNAP!
    add_whoosh(t_map["SH14"][0] + 0.85, dur_s=0.85, gain=0.48)       # SH14: Hero Rigger lunge/shove
    add_whoosh(t_map["SH15"][0] + 0.35, dur_s=0.90, gain=0.72)       # SH15: Steel bloom hair's-breadth WHOOSH!
    add_heavy_crash(t_map["SH16"][0] + 0.35, dur_s=0.65, gain=0.55, metallic=0.12, sub_hz=72.0)  # SH16: Concrete skid thud

    # Beat 3 SFX cues
    add_metallic_snap(t_map["SH17"][0] + 0.96, gain=0.88)            # SH17: 2nd sling SNAP!
    add_heavy_crash(t_map["SH18"][0] + 1.05, dur_s=1.55, gain=0.82, metallic=0.85, sub_hz=64.0)  # SH18: Bloom smashes pipe stack
    add_heavy_crash(t_map["SH18"][0] + 1.65, dur_s=0.85, gain=0.42, metallic=0.90, sub_hz=92.0)  # Displaced pipes clanging
    add_heavy_crash(t_map["SH19"][0] + 1.08, dur_s=1.85, gain=0.96, metallic=0.35, sub_hz=46.0)  # SH19: Deafening THUD!

    # Subtle blinding tinnitus ring during SH20-SH21 (unprotected eyes hit by dust)
    t_ring0, _ = t_map["SH20"]
    _, t_ring1 = t_map["SH21"]
    i0, i1 = int(t_ring0 * sr), int(t_ring1 * sr)
    for i in range(i0, i1):
        u = (i - i0) / max(1, i1 - i0)
        env = min(1.0, u / 0.15) * min(1.0, (1.0 - u) / 0.25)
        t = i / sr
        ring_v = 0.045 * env * math.sin(2 * math.pi * 3420.0 * t)
        add_sample(i, ring_v, ring_v)

    # Beat 4 SFX cues
    add_heavy_crash(t_map["SH22"][0] + 0.45, dur_s=0.55, gain=0.45, metallic=0.78, sub_hz=120.0) # SH22: Loose rolling steel pipe shoots
    add_heavy_crash(t_map["SH23"][0] + 0.55, dur_s=1.40, gain=0.62, metallic=0.88, sub_hz=76.0)  # SH23: Pipe cascade begins
    # SH24: 3 rapid heavy hollow steel pipe impacts (left arm, right leg, bare head!)
    add_heavy_crash(t_map["SH24"][0] + 0.90, dur_s=0.85, gain=0.78, metallic=0.82, sub_hz=68.0)
    add_heavy_crash(t_map["SH24"][0] + 1.25, dur_s=0.95, gain=0.84, metallic=0.78, sub_hz=60.0)
    add_heavy_crash(t_map["SH24"][0] + 1.62, dur_s=0.90, gain=0.75, metallic=0.72, sub_hz=55.0)
    # SH25: Accelerating pipe roll -> dull heavy head impact at +1.35s -> instant silence vacuum!
    add_whoosh(t_map["SH25"][0] + 0.30, dur_s=1.05, gain=0.48, pan_lr=False)
    add_heavy_crash(t_map["SH25"][0] + 1.32, dur_s=0.65, gain=0.86, metallic=0.45, sub_hz=52.0)

    # Soft-clip & write 16-bit stereo PCM WAV
    os.makedirs(os.path.dirname(wav_path), exist_ok=True)
    with wave.open(wav_path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        frames = bytearray()
        for i in range(n_samples):
            vl = math.tanh(buf_l[i] * 0.92)
            vr = math.tanh(buf_r[i] * 0.92)
            frames.extend(struct.pack("<hh", int(vl * 30500), int(vr * 30500)))
        wf.writeframes(frames)
    print(f"Generated scratch SFX ({total_dur:.1f}s) -> {wav_path}")
    return total_dur


def _esc(txt):
    """Escape text cleanly for FFmpeg drawtext filter."""
    return (
        txt.replace("'", "\u2019")
        .replace("\\", "\\\\")
        .replace(":", "\\:")
        .replace(",", "\\,")
        .replace("%", "\\%")
    )


def _single_motion_filter(dur, style):
    """Return a clean 1920x1080 24fps FFmpeg video filterchain for a single still image with subtle cinema motion."""
    frames = int(round(dur * FPS))
    # Pre-scale oversampled frame so zoompan/crop moves stay silky-smooth with zero jitter
    if style == "pan_lr":
        return (
            f"scale=2160:1215:flags=lanczos,"
            f"zoompan=z='1.06':x='(iw-iw/zoom)*on/{max(1, frames-1)}':y='(ih-ih/zoom)/2':d={frames}:s={W}x{H}:fps={FPS}"
        )
    elif style == "tilt_up":
        return (
            f"scale=2160:1215:flags=lanczos,"
            f"zoompan=z='1.07':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)*(1-on/{max(1, frames-1)})':d={frames}:s={W}x{H}:fps={FPS}"
        )
    elif style == "slow_zoom_in":
        return (
            f"scale=2160:1215:flags=lanczos,"
            f"zoompan=z='1.0+0.045*on/{max(1, frames-1)}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d={frames}:s={W}x{H}:fps={FPS}"
        )
    elif style == "tight_push":
        return (
            f"scale=2160:1215:flags=lanczos,"
            f"zoompan=z='1.0+0.065*on/{max(1, frames-1)}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d={frames}:s={W}x{H}:fps={FPS}"
        )
    elif style == "handheld_sway":
        return (
            f"scale=2160:1215:flags=lanczos,"
            f"zoompan=z='1.05+0.025*on/{max(1, frames-1)}':"
            f"x='(iw-iw/zoom)/2+16*sin(on*0.26)':y='(ih-ih/zoom)/2+10*cos(on*0.33)':d={frames}:s={W}x{H}:fps={FPS}"
        )
    elif style == "micro_shake":
        return (
            f"scale=2160:1215:flags=lanczos,"
            f"zoompan=z='1.035':"
            f"x='(iw-iw/zoom)/2+9*sin(on*1.45)*exp(-on/24)':y='(ih-ih/zoom)/2+7*cos(on*1.75)*exp(-on/24)':d={frames}:s={W}x{H}:fps={FPS}"
        )
    else:
        # Locked-off static tripod / ground plate / overhead rig
        return (
            f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,"
            f"crop={W}:{H},fps={FPS}"
        )


def render_shot_clip(shot, tmp_dir, burnin=False, t_start_global=0.0):
    """Render one normalized 1920x1080 24fps H.264 clip for a shot (Start-only or Start->End xfade pair)."""
    sid, sref, beat, dur, is_pair, layering, rig_label, action_note, move_style, xfade_cfg = shot
    out_clip = os.path.join(tmp_dir, f"{sid}_{'crew' if burnin else 'clean'}.mp4")

    start_img = os.path.join(KF_DIR, f"{sid}_start.png")
    end_img = os.path.join(KF_DIR, f"{sid}_end.png")

    if burnin:
        badge_col = "0x2E7D32@0.88" if layering == "LIVE-ACTION" else ("0xC62828@0.88" if layering == "PURE CGI" else "0xE65100@0.88")
        mode_tag = "START -> END" if is_pair else "START-ONLY"
        top_left = _esc(f"SAFETY  |  SCENE 28  |  {sid} ({sref})  |  {beat}  |  {dur:.0f}s")
        top_right = _esc(f" {layering}  |  {mode_tag} ")
        bot_line1 = _esc(f"{rig_label}")
        bot_line2 = _esc(f"{action_note}")
        hud_vf = (
            f",drawbox=x=0:y=0:w={W}:h=56:color=black@0.62:t=fill"
            f",drawbox=x=0:y={H-86}:w={W}:h=86:color=black@0.68:t=fill"
            f",drawtext=fontfile={FONT_MONO}:text='{top_left}':x=28:y=16:fontsize=24:fontcolor=white"
            f",drawtext=fontfile={FONT_BOLD}:text='{top_right}':x={W}-tw-28:y=15:fontsize=22:fontcolor=white:box=1:boxcolor={badge_col}:boxborderw=8"
            f",drawtext=fontfile={FONT_MONO}:text='{bot_line1}':x=28:y={H-74}:fontsize=22:fontcolor=0xFFD54F"
            f",drawtext=fontfile={FONT_BOLD}:text='{bot_line2}':x=28:y={H-42}:fontsize=21:fontcolor=white"
            f",drawtext=fontfile={FONT_MONO}:text='T+':x={W}-190:y={H-68}:fontsize=22:fontcolor=0xB0BEC5"
            f",drawtext=fontfile={FONT_MONO}:text='%{{eif\\:{int(round(t_start_global))}+t\\:d\\:2}}s':x={W}-148:y={H-68}:fontsize=22:fontcolor=white"
        )
    else:
        hud_vf = ""

    if not is_pair:
        uses_zoompan = move_style in ("pan_lr", "tilt_up", "slow_zoom_in", "tight_push", "handheld_sway", "micro_shake")
        vf = _single_motion_filter(dur, move_style) + hud_vf + ",format=yuv420p"
        if uses_zoompan:
            # zoompan expands a single input image into d=frames frames cleanly!
            cmd = [
                "ffmpeg", "-y", "-loglevel", "error",
                "-i", start_img,
                "-vf", vf,
                "-t", f"{dur:.3f}", "-r", str(FPS), "-c:v", "libx264", "-preset", "fast", "-crf", "17",
                "-pix_fmt", "yuv420p", out_clip,
            ]
        else:
            cmd = [
                "ffmpeg", "-y", "-loglevel", "error",
                "-loop", "1", "-t", f"{dur:.3f}", "-i", start_img,
                "-vf", vf,
                "-r", str(FPS), "-c:v", "libx264", "-preset", "fast", "-crf", "17",
                "-pix_fmt", "yuv420p", out_clip,
            ]
    else:
        hold_s, xfade_s = xfade_cfg
        dur_a = hold_s + xfade_s
        dur_b = max(0.35, dur - hold_s)
        base_scale = f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={FPS},format=yuv420p"
        fc = (
            f"[0:v]{base_scale},trim=duration={dur_a:.3f},setpts=PTS-STARTPTS[v0];"
            f"[1:v]{base_scale},trim=duration={dur_b:.3f},setpts=PTS-STARTPTS[v1];"
            f"[v0][v1]xfade=transition=fade:duration={xfade_s:.3f}:offset={hold_s:.3f},trim=duration={dur:.3f},setpts=PTS-STARTPTS{hud_vf},format=yuv420p[vout]"
        )
        cmd = [
            "ffmpeg", "-y", "-loglevel", "error",
            "-loop", "1", "-t", f"{dur_a + 0.2:.3f}", "-i", start_img,
            "-loop", "1", "-t", f"{dur_b + 0.2:.3f}", "-i", end_img,
            "-filter_complex", fc, "-map", "[vout]",
            "-r", str(FPS), "-c:v", "libx264", "-preset", "fast", "-crf", "17",
            "-pix_fmt", "yuv420p", out_clip,
        ]

    subprocess.run(cmd, check=True)
    return out_clip


def assemble_animatic(clips, audio_wav, out_mp4, tmp_dir, tag):
    """Concatenate all 26 normalized clips, append a crisp 1.0s Smash-Cut black tail, and mux scratch SFX."""
    # Add 0.8s hard black smash-cut tail (visual punctuation before Scene 29 Hospital Ward)
    black_tail = os.path.join(tmp_dir, f"black_tail_{tag}.mp4")
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d=0.8",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", black_tail
    ], check=True)

    concat_list = os.path.join(tmp_dir, f"concat_{tag}.txt")
    with open(concat_list, "w") as f:
        for c in clips + [black_tail]:
            f.write(f"file '{c}'\n")

    os.makedirs(os.path.dirname(out_mp4), exist_ok=True)
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "concat", "-safe", "0", "-i", concat_list,
        "-i", audio_wav,
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-movflags", "+faststart",
        out_mp4,
    ], check=True)
    print(f"Assembled animatic -> {out_mp4}")


def main():
    import sys
    from concurrent.futures import ThreadPoolExecutor

    audio_wav = os.path.join(AUDIO_DIR, "scene28_scratch_sfx.wav")
    total_dur = sum(s[3] for s in SHOTS)
    if "--regen-audio" in sys.argv or not os.path.exists(audio_wav):
        total_dur = generate_scratch_sfx(audio_wav)
    else:
        print(f"Reusing existing scratch SFX ({total_dur:.1f}s) -> {audio_wav}")

    out_clean = os.path.join(OUT_DIR, "animatic_storyboard_v0.mp4")
    out_crew = os.path.join(OUT_DIR, "animatic_storyboard_v0_crew_burnin.mp4")

    t_starts = []
    t_cur = 0.0
    for shot in SHOTS:
        t_starts.append(t_cur)
        t_cur += shot[3]

    with tempfile.TemporaryDirectory(prefix="safety_s28_anim_") as tmp_dir:
        def _do_shot(args):
            idx, shot, t0 = args
            c_clean = render_shot_clip(shot, tmp_dir, burnin=False, t_start_global=t0)
            c_crew = render_shot_clip(shot, tmp_dir, burnin=True, t_start_global=t0)
            print(f"[{idx:02d}/26] Rendered {shot[0]} ({shot[1]}, {shot[3]:.0f}s)")
            return (c_clean, c_crew)

        with ThreadPoolExecutor(max_workers=4) as ex:
            results = list(ex.map(_do_shot, [(i + 1, s, t_starts[i]) for i, s in enumerate(SHOTS)]))

        clean_clips = [r[0] for r in results]
        crew_clips = [r[1] for r in results]

        assemble_animatic(clean_clips, audio_wav, out_clean, tmp_dir, "clean")
        assemble_animatic(crew_clips, audio_wav, out_crew, tmp_dir, "crew")

    print(f"DONE! Total sequence duration: {total_dur:.1f}s (+0.8s smash-cut black tail).")


if __name__ == "__main__":
    main()
