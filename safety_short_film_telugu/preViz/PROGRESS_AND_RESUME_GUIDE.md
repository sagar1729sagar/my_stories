# SAFETY (Scene 28) — Pre-Viz Progress & Resume Guide

**Last Updated:** 2026-12-11  
**Current Status:** **Stages 0–3 COMPLETE** (`8 / 8` Anchors Locked, `36 / 36` Storyboard Keyframes Locked); **Stage 4 (I2V Clip Generation via Google Flow `Gemini Omni`) IN PROGRESS — Beat 1 COMPLETE + Beat 2 NEARLY COMPLETE (`13 / 24` Active Final-Cut Clips Approved & Watermark-Cleaned: `SH01`, `SH04`–`SH15`; `SH02` & `SH03` excluded; `SH16.mp4` pending/optional)**; **Stage 5 Beats 1+2 Hybrid Preview (`animatic_beats1_2_hybrid_preview.mp4` + Crew Burn-In, `70.21s`)** Built & Ready to Watch!  
**Immediate Next Action on Resume:** Watch the Beats 1+2 hybrid preview (`preViz/output/animatic_beats1_2_hybrid_preview.mp4`), decide whether to generate or skip `SH16.mp4`, then generate **Beat 3 (`SH17`–`SH20` — 4 clips, 3 Start+End pairs)** and **Beat 4 (`SH21`–`SH26` — 6 clips, 3 Start+End pairs)** in **Google Flow (`Gemini Omni`)** using [`preViz/prompts/google_flow_cards.md`](file:///D:/my_stories/safety_short_film_telugu/preViz/prompts/google_flow_cards.md) and save them into `preViz/assets/clips/` (`SH16.mp4` … `SH26.mp4`). Then run `python preViz/tools/clean_clip.py --all` and `python preViz/tools/build_animatic_v1.py --name animatic_v1` to assemble the full motion animatic!

---

## 1. What We Are Trying to Do (Project Goal)
We are creating a **pre-visualization (pre-viz) animatic blueprint** for **Scene 28 (`INT. STEEL PLANT - BLOOM UNLOADING YARD - CONTINUOUS`)** of the original Telugu short film **SAFETY** (`D:\my_stories\safety_short_film_telugu\`).

- **Story Context of Scene 28:** This is a **Flashback-within-a-Flashback** (told by a 6-year-old girl in the school van to 8-year-old protagonist Aadhya). Raju (36), a healthy steel-plant supervisor, skips his safety helmet, goggles, and safety shoes for a quick "5-minute pre-lunch inspection" in the bloom unloading yard. An overhead crane sling snaps; a full-PPE rigger pulls Raju clear of the swinging steel bloom, which smashes into a pipe stack, snaps the second sling, crashes to the floor in a blinding dust cloud, and causes Raju to slip on a rolling pipe and get buried/knocked unconscious by falling steel pipes.
- **End Goal:** Following `pre_viz_director_agent_instructions.md`, take Scene 28 step-by-step from script breakdown → locked visual anchors → storyboard keyframes → Image-to-Video (I2V) motion prompts → FFmpeg-assembled animatic (`output/animatic_v1.mp4`) that serves as a practical live-action + CGI blueprint for the real film shoot.

---

## 2. Mandatory Rules & Locked Creative Decisions (DO NOT VIOLATE)

### Workflow Rules Requested by the User
1. **Stage-Gate Review Files:** Generate an `.md` file for **every stage** and wait for explicit user review/approval before proceeding.
2. **One-by-One Anchor Image Generation:** Generate **ONLY ONE anchor image at a time**, save it to its exact target PNG path, show/link it to the user, and **wait for user review, edits, and explicit approval** before generating the next anchor.
3. **Direct Image Generation Here:** Anchor images (Stage 2) and keyframe images (Stage 3) are generated directly in this workspace (converted to `1376×768` PNG into the exact `assets/...` path). I2V video clips (Stage 4) use prompts in `prompts/motion.md` for external video tools (Veo / Kling / Runway / etc.).
4. **Physically Achievable Shoot Blueprint:** Avoid impossible floating AI camera moves in `Live-Action` and `Composite` shots; preserve real-world camera rigs, actor eyelines, and clean negative space for CGI blooms/pipes.
5. **One-by-One Keyframe Generation + Mapping Table:** Generate **ONLY ONE keyframe at a time**, save it as `1376×768` PNG, present a clear mapping table (display order → saved filename → Shot # / Script Ref → status), and **wait for user approval** before generating the next keyframe.
6. **No Repeated Polling Timers:** Do not schedule recurring background wakeup timers to poll image quota (preserves credits).

### Locked Technical & Visual Specs
- **Aspect Ratio:** `16:9` Standard HD for YouTube (`1920×1080` target; current `image-generator` outputs `1376×768` ~16:9).
- **Visual Style:** Grounded Indian cinema live-action realism (35mm film grain, gritty industrial dust/rust/mill scale, authentic South Indian steel plant).
- **Color Grade:** Harsh overhead **amber sodium-vapor** industrial lighting through dense warehouse dust/haze (inner-flashback visual signature).
- **Shot Count:** **26 shots (`SH01`–`SH26`)**, mapped from `28A`–`28X` with `28F` split into 3 separate inserts (`SH06` no helmet, `SH07` no goggles, `SH08` no safety shoes). Total estimated runtime: **~72 seconds**.
- **Critical Yard Geography Revision (Locked via `LOC_01` Approval):**
  - Stacks of heavy rectangular steel blooms and cylindrical steel pipes MUST appear on **BOTH the left and right sides** of the warehouse floor (not only on the right).
  - Stacks MUST look **irregular, mixed, and unordered** (varying heights, slightly skewed angles, blooms mixed among pipes — no neat catalog rows).
  - An open dusty grey concrete walkway runs down the **center**.
  - On the **left side**, an Indian flatbed truck (loaded with blooms) sits beneath weathered yellow-and-rust overhead EOT gantry cranes with hanging chains/hooks.
- **Critical Character PPE Contrast & Blocking (Locked):**
  - **Raju (36, Healthy):** Strictly **ZERO PPE** — bare-headed (no helmet), no goggles, worn dark-brown everyday Indian leather chappals / slippers on bare feet (no socks, no safety boots), dusty light slate-blue rolled-sleeve collared work shirt, dark charcoal trousers.
  - **Single Hero Rigger (32, ONLY Rigger in Yard):** **FULL PPE** — yellow hard hat with chin strap, clear safety goggles, dusty fluorescent orange high-vis reflective vest over dark navy work shirt, heavy leather gloves, rugged black steel-toe safety boots. Positioned strictly on the **RIGHT edge of the central walkway** beside the pipe stacks (**no second rigger anywhere in the yard**).
- **Locked Overhead Bloom Clearance (`SH05` & `SH09` Revisions):**
  - Before the sling snap, the suspended steel bloom hangs **high above Raju's head** (upper 25–30% of the frame, close beneath the crane hook/overhead gantry crane, well above the truck cab, leaving a clear vertical air gap above Raju's bare head), with the weathered yellow-and-rust gantry crane bridge/trolley visible across the top edge (`SH09`).
- **Locked Sling-Snap & Pendulum Continuity (`SH10`–`SH12` Director Notes, Also Applies to `SH15`, `SH17`, `SH18`):**
  - **Wire-Rope Snap (`SH10`, `SH18`):** Outer woven steel strands peel/split and snap **~10 cm below the crimped ferrule** (leaving the first ~10 cm below the ferrule intact). **Strictly NO white-gold friction sparks** — show a dense burst of **reddish-brown / golden-amber rust dust** instead.
  - **Closed Choker Loop / Single Free End (`SH11`, `SH12`, `SH15`, `SH17`):** A snapped sling wrapped around the bloom must show **strictly ONE frayed snapped free end**; the other end stays looped closed tightly around the steel bloom (never two dangling free tails).
  - **Pendulum Swing & Rotation (`SH11`):** As the snapped bloom descends, it remains **high** (held end **~2–3 meters above Raju's eye level** in `SH11_end`) and visibly **rotates ~30° in horizontal yaw** in addition to tilting downward.
  - **Facing & Rigger Continuity (`SH11`+):** Raju preserves his **away / 3/4-away facing continuity** from `SH05` & `SH09` (turning his head sharply up-left at the snap rather than facing flat toward the camera). The single full-PPE Hero Rigger stays on the **inner right edge of the central concrete walkway** beside the pipe stack (matching `SH01`–`SH05`).

---

## 3. What Has Been Completed So Far

| Stage | Deliverable | File Path | Status |
|---|---|---|---|
| **Prep** | Extracted Scene 28 (`28A`–`28X`) script & shot breakdown | `preViz/scene_28_previz_script.md` | ☑ Done |
| **Stage 0** | Standard workspace folder hierarchy created | `preViz/prompts/`, `assets/{locations,characters,cgi,keyframes,clips,audio}/`, `output/` | ☑ Done |
| **Stage 0** | Raw Scene 28 script file | `preViz/script.md` | ☑ Done |
| **Stage 1** | Master 26-shot Pre-Viz Shot List (`SH01`–`SH26`) | `preViz/shot_list.md` | ☑ Approved |
| **Stage 2** | Master Visual Anchor Prompts (8 anchors, updated for both-sides unordered stacks) | `preViz/prompts/anchors.md` | ☑ Approved |
| **Stage 2** | **Anchor #1 (`LOC_01`)** — High-angle gantry wide establishing plate (`1376×768` PNG) | `preViz/assets/locations/LOC_01_yard_gantry_wide.png` | ☑ **Approved & Locked** |
| **Stage 2** | **Anchor #2 (`LOC_02`)** — Eye-level 35mm perpendicular side-profile master axis (`1376×768` PNG) | `preViz/assets/locations/LOC_02_yard_profile_axis.png` | ☑ **Approved & Locked** |
| **Stage 2** | **Anchor #3 (`LOC_03`)** — Eye-level 35mm center walkway corridor (`1376×768` PNG) | `preViz/assets/locations/LOC_03_yard_center_aisle.png` | ☑ **Approved & Locked** |
| **Stage 2** | **Anchor #4 (`CHAR_01`)** — Raju (36, Healthy, ZERO PPE, Indian chappals) 3-view sheet (`1376×768` PNG) | `preViz/assets/characters/CHAR_01_raju_no_ppe.png` | ☑ **Approved & Locked** |
| **Stage 2** | **Anchor #5 (`CHAR_02`)** — Hero Rigger (32, FULL PPE) 3-view sheet (`1376×768` PNG) | `preViz/assets/characters/CHAR_02_rigger_full_ppe.png` | ☑ **Approved & Locked** |
| **Stage 2** | **Anchor #6 (`CGI_01`)** — 6m rectangular steel bloom suspended by dual wire-rope slings (`1376×768` PNG) | `preViz/assets/cgi/CGI_01_steel_bloom_dual_slings.png` | ☑ **Approved & Locked** |
| **Stage 2** | **Anchor #7 (`CGI_02`)** — 100mm macro snapped wire-rope sling at crane hook (`1376×768` PNG) | `preViz/assets/cgi/CGI_02_snapped_wire_sling.png` | ☑ **Approved & Locked** |
| **Stage 2** | **Anchor #8 (`CGI_03`)** — Towering 3m+ heavy 25cm steel pipe pyramid stack + two loose pipes (`1376×768` PNG) | `preViz/assets/cgi/CGI_03_steel_pipe_stack.png` | ☑ **Approved & Locked** |
| **Stage 3** | Master Keyframe Prompts (26 shots / 36 keyframes — locked for single Hero Rigger on right & `SH05` high-clearance bloom) | `preViz/prompts/keyframes.md` | ☑ **Approved** |
| **Stage 3** | **Batch 1 Keyframes (`SH01_start`–`SH05_start`)** — `5 / 36` frames (`1376×768` PNGs; single Hero Rigger on right, `SH03` matched to `SH02` with bloom on hook, `SH05` high-clearance bloom) | `preViz/assets/keyframes/SH01_start.png` … `SH05_start.png` | ☑ **Approved & Locked** |
| **Stage 3** | **Batch 2 Keyframes (`SH06_start`–`SH09_start`)** — `4 / 36` frames (`1376×768` PNGs; `SH06` bare head, `SH07` unprotected eyes, `SH08` chappals, `SH09` revised overhead bloom + gantry crane bridge) | `preViz/assets/keyframes/SH06_start.png` … `SH09_start.png` | ☑ **Approved & Locked** |
| **Stage 3** | **Batch 3 Keyframes (`SH10_start`–`SH11_end`)** — `4 / 36` frames (`1376×768` PNGs; ~10cm intact below ferrule before peel/snap, rust-dust-only snap with zero sparks, high bloom clearance + 30° yaw, wrapped broken left sling, Raju facing away in chappals, single Hero Rigger on inner walkway edge, held end ~2–3m above eye level) | `preViz/assets/keyframes/SH10_start.png` … `SH11_end.png` | ☑ **Approved & Locked** |
| **Stage 3** | **Batch 4 Keyframes (`SH12_start`, `SH12_end`, `SH13_start`)** — `3 / 3` frames (`1376×768` PNGs; `SH12` single snapped free end, `SH13` Hero Rigger CU spotting danger) | `preViz/assets/keyframes/SH12_start.png` … `SH13_start.png` | ☑ **Approved & Locked** |
| **Stage 3** | **`SH14_start.png` & `SH14_end.png`** — Real-time handheld rescue shove pair (`1376×768` PNGs; `SH14_end` cleaned & composited to 16:9 via `tools/clean_keyframe.py`) | `preViz/assets/keyframes/SH14_start.png`, `SH14_end.png` | ☑ **Approved & Locked** |
| **Stage 3** | **`SH15_start.png`** — 50mm hair's-breadth near-miss close-up (`1376×768` PNG; watermark removed & extended to 16:9) | `preViz/assets/keyframes/SH15_start.png` | ☑ **Approved & Locked** |
| **Stage 3** | **`SH16_start.png`** — Floor-level concrete skid beside crouched Hero Rigger & 3D foreground passing bloom (free left end huge & blurred near camera, held right end sharp directly above towering right pipe stack; `1376×768` PNG via `tools/vfx_sh16_foreground_bloom.py`) | `preViz/assets/keyframes/SH16_start.png` | ☑ **Approved & Locked (Beat 2 Complete)** |
| **Stage 3** | **`SH17_start.png` & `SH17_end.png`** — 100mm macro 2nd remaining sling peeling → snapping completely apart ~10cm below ferrule on **60°-canted & 60°-swiveled crane hook** (severed left stub hanging dead-vertical under gravity, dense reddish-brown rust dust only, zero sparks; `1376×768` PNGs via `tools/vfx_sh17_second_sling.py`) | `preViz/assets/keyframes/SH17_start.png`, `SH17_end.png` | ☑ **Approved & Locked** |
| **Stage 3** | **`SH18_start.png` & `SH18_end.png`** — Wide `LOC_02` axis: ~90°-foreshortened 6m steel bloom plunging → slamming brutally downward onto towering right pipe stack, displacing heavy 25cm pipes + flying timber splinters + rust dust (zero sparks), with Raju & Hero Rigger on concrete floor below (`1376×768` PNGs via `tools/vfx_sh18_bloom_impact.py`) | `preViz/assets/keyframes/SH18_start.png`, `SH18_end.png` | ☑ **Approved & Locked** |
| **Stage 3** | **`SH19_start.png` & `SH19_end.png`** — Locked `LOC_02` continuation: exact ~90° 3D bloom dropping off crushed pipe stack → resting with cut back end atop disrupted right pipe stack and front end slammed onto foreground-right floor away from Raju, blasting a huge golden-amber dust wall across fallen zero-PPE Raju while full-PPE Hero Rigger escapes to far screen-left (`1376×768` PNGs via `tools/vfx_sh19_bloom_crash.py`) | `preViz/assets/keyframes/SH19_start.png`, `SH19_end.png` | ☑ **Approved & Locked** |
| **Stage 3** | **`SH20_start.png`** — 50mm frontal CU of zero-PPE Raju wincing & raising one dusty hand to wipe his unprotected eyes as the golden-amber dust wall blasts straight into his face (`1376×768` PNG, bottom-right watermark removed) | `preViz/assets/keyframes/SH20_start.png` | ☑ **Approved & Locked (`27 / 36` · Beat 3 Complete)** |
| **Stage 3** | **`SH21_start.png`** — Unsteady eye-level subjective Blinded Raju POV through tear-blur & golden-amber dust haze showing visibly disoriented/jackknifed steel pipes, the fallen 3D steel bloom resting from the top of the disrupted stack down onto the floor (`SH19_end` continuity), and two loose rolling floor pipes ahead (`1376×768` PNG via `tools/vfx_sh21_blinded_pov.py`) | `preViz/assets/keyframes/SH21_start.png` | ☑ **Approved & Locked (`28 / 36`)** |
| **Stage 3** | **`SH22_start.png`** — 85mm floor-level profile ECU of Raju's bare dusty right foot in worn dark-brown Indian leather chappal stepping onto & slipping off a loose rolling 25cm hollow steel pipe (`1376×768` PNG, bottom-right watermark removed) | `preViz/assets/keyframes/SH22_start.png` | ☑ **Approved & Locked (`29 / 36`)** |
| **Stage 3** | **`SH23_start.png`** — Exact `LOC_02` wide master axis continuation of `SH19_end.png`: zero-PPE Raju mid-slip backward off loose rolling 25cm pipe as disrupted right pipe stack cascades down toward him, fallen steel bloom resting on right, full-PPE Hero Rigger safe on far screen-left (`1376×768` PNG, uncropped, bottom-right watermark pixel-restored) | `preViz/assets/keyframes/SH23_start.png` | ☑ **Approved & Locked (`30 / 36`)** |
| **Stage 3** | **`SH24_start.png` & `SH24_end.png`** — Locked 90° overhead top-down pair: zero-PPE Raju sprawled over loose pipe → heavy 25cm steel pipes crashing across & pinning his **left forearm/hand**, crushing his **right leg**, and striking his **bare head** (restrained forehead bruise/scrape) matching Scene 29 hospital injuries (`1376×768` PNGs via `tools/vfx_sh24_end_impacts.py`) | `preViz/assets/keyframes/SH24_start.png`, `SH24_end.png` | ☑ **Approved & Locked (`32 / 36`)** |
| **Stage 3** | **`SH25_start.png` & `SH25_end.png`** — Locked 50mm floor-level profile CU: trapped Raju strictly **flat on his back** screaming in dread → sideways-rolling 25cm hollow steel pipe slamming into his bare head in a golden-amber dust burst knocking him unconscious, with bokeh continuity of disoriented stack & resting bloom behind (`1376×768` PNGs) | `preViz/assets/keyframes/SH25_start.png`, `SH25_end.png` | ☑ **Approved & Locked (`34 / 36`)** |
| **Stage 3** | **`SH26_start.png` & `SH26_end.png`** — Strictly pixel-locked 90° overhead 4-second final hold: motionless unconscious Raju (eyes shut, free right arm limp on floor, left arm & right leg pinned, head pipe beside bare bruised head) as thick suspended golden-amber dust settles completely onto the floor before Smash Cut to Scene 29 (`1376×768` PNGs via `tools/vfx_sh26_settling_dust.py`) | `preViz/assets/keyframes/SH26_start.png`, `SH26_end.png` | ☑ **Approved & Locked (`36 / 36` · STAGE 3 COMPLETE!)** |
| **Stage 3** | Python VFX & cleanup utilities (Pillow-only watermark removal, 16:9 plate alignment, 3D perspective & impact VFX compositing for `SH16`–`SH19`, `SH21`, `SH24`, `SH26`) | `preViz/tools/clean_keyframe.py`, `vfx_sh16_foreground_bloom.py`, `vfx_sh17_second_sling.py`, `vfx_sh18_bloom_impact.py`, `vfx_sh19_bloom_crash.py`, `vfx_sh21_blinded_pov.py`, `vfx_sh24_end_impacts.py`, `vfx_sh26_settling_dust.py` | ☑ **Done** |
| **Stage 4** | Master I2V Motion Prompts (`SH01`–`SH26` — ALL `26 / 26` shots) | `preViz/prompts/motion.md` | ☑ **Approved & Active** |
| **Stage 4** | Google Flow (`Gemini Omni`) Copy-Paste Production Guide (`SH01`–`SH26` + Omni settings & conversational fix cheat sheet) | `preViz/prompts/google_flow_cards.md` | ☑ **Updated for Gemini Omni** |
| **Stage 4** | **Beat 1 I2V Clips (`SH01`, `SH04`–`SH09`)** — Updated `SH01.mp4` (3.04s, combines yard + crane lift + Hero Rigger signal) & `SH07.mp4` (4.96s) + `SH04`–`SH06`, `SH08`–`SH09` (`1920×1080`, `24fps`, native AAC audio), watermark-cleaned into `assets/clips_clean/` with full frame retention; `SH02` & `SH03` excluded from final cut | `preViz/assets/clips/SH01.mp4`…`SH09.mp4`, `preViz/assets/clips_clean/SH01.mp4`, `SH04.mp4`…`SH09.mp4` | ☑ **Approved & Cleaned (`7 / 24` Active Clips — Beat 1 Complete!)** |
| **Stage 4** | **Beat 2 I2V Clips (`SH10`–`SH15`; `SH16` pending)** — 6 live clips generated (`SH10` 2.0s snap, `SH11` 4.96s slow-mo swing trimmed `1.0s→4.88s`, `SH12` 3.0s slow-mo POV, `SH13` 2.42s Rigger reaction cut-on-action `0.0s→1.88s`, `SH14` 3.0s rescue tackle, `SH15` 3.0s near-miss), QA-approved & watermark-cleaned into `assets/clips_clean/` with 100% frame retention | `preViz/assets/clips/SH10.mp4`…`SH15.mp4`, `preViz/assets/clips_clean/SH10.mp4`…`SH15.mp4` | ☑ **Approved & Cleaned (`6 / 7` Beat 2 · `13 / 24` Active Total)** |
| **Stage 4/5 Tools** | **Batch Gemini Omni Watermark Cleaner & Hybrid/Full Animatic Builder** — Calibrated 8-way symmetric `80×80` sparkle matte (`(1739.5, 899.5)`) + inverse alpha-blending + 4px rim polish copying native AAC audio (100% frame retention); reusable hybrid/full FFmpeg animatic builder with `SH02`/`SH03` excluded & final-cut trim rules | `preViz/tools/clean_clip.py`, `preViz/tools/gemini_omni_alpha_80x80.npy`, `preViz/tools/build_animatic_v1.py` | ☑ **Done & Verified** |
| **Stage 5 (v0)** | **Keyframe Storyboard Animatic (`v0`, `1920×1080`, `24fps`, `72.8s`) + Timed Scratch Industrial SFX** (clean director cut + on-set crew burn-in cut + reusable FFmpeg builder script) | `preViz/output/animatic_storyboard_v0.mp4`, `animatic_storyboard_v0_crew_burnin.mp4`, `assets/audio/scene28_scratch_sfx.wav`, `tools/build_storyboard_animatic.py` | ☑ **Done (Archived Reference)** |
| **Stage 5 (Hybrid)** | **Beats 1+2 Live-Motion + Beats 3–4 Storyboard Hybrid Preview (`1920×1080`, `24fps`, `70.21s`, 48kHz stereo AAC, 13/24 LIVE)** — Excludes `SH02`/`SH03`, includes `SH01`, `SH04`–`SH15` live + `SH16`–`SH26` storyboard (`LIVE I2V` vs `STORYBOARD` badges, native Beat 1–2 audio + Beats 3–4 scratch SFX) | `preViz/output/animatic_beats1_2_hybrid_preview.mp4`, `preViz/output/animatic_beats1_2_hybrid_preview_crew_burnin.mp4` | ☑ **Done (Built 2026-12-11, Ready to Watch)** |

---

## 4. What To Do Next (Step-by-Step Future Plan)

### A. Stage 2 — Visual Anchors (`8 / 8` COMPLETE & LOCKED)
*All 8 visual anchors are approved and locked as `1376×768` PNGs under `preViz/assets/`. Reference these locked anchors (up to 3 `ImagePaths` per generation) across all Stage 3 keyframes.*

1. ☑ **Anchor #1 (`LOC_01`)** — `assets/locations/LOC_01_yard_gantry_wide.png` *(Approved & Locked)*
2. ☑ **Anchor #2 (`LOC_02`)** — `assets/locations/LOC_02_yard_profile_axis.png` *(Approved & Locked)*
3. ☑ **Anchor #3 (`LOC_03`)** — `assets/locations/LOC_03_yard_center_aisle.png` *(Approved & Locked)*
4. ☑ **Anchor #4 (`CHAR_01`)** — `assets/characters/CHAR_01_raju_no_ppe.png` *(Approved & Locked — Indian leather chappals/slippers)*
5. ☑ **Anchor #5 (`CHAR_02`)** — `assets/characters/CHAR_02_rigger_full_ppe.png` *(Approved & Locked)*
6. ☑ **Anchor #6 (`CGI_01`)** — `assets/cgi/CGI_01_steel_bloom_dual_slings.png` *(Approved & Locked)*
7. ☑ **Anchor #7 (`CGI_02`)** — `assets/cgi/CGI_02_snapped_wire_sling.png` *(Approved & Locked)*
8. ☑ **Anchor #8 (`CGI_03`)** — `assets/cgi/CGI_03_steel_pipe_stack.png` *(Approved & Locked — raised to towering 3m+ stack)*

---

### B. Stage 3 — Keyframes / Storyboard Frames (`prompts/keyframes.md` → `assets/keyframes/`)
1. ☑ Write & approve `prompts/keyframes.md` covering all **26 shots (`SH01`–`SH26`)** = **36 total keyframe images** *(**ONE-BY-ONE** generation & review mode)*:
   - **16 Start-Only frames:** `SH01`–`SH09`, `SH13`, `SH15`, `SH16`, `SH20`–`SH23` (`SH##_start.png`)
   - **10 Start + End Frame pairs:** `SH10`, `SH11`, `SH12`, `SH14`, `SH17`, `SH18`, `SH19`, `SH24`, `SH25`, `SH26` (`SH##_start.png` + `SH##_end.png`)
   - **Locked Blocking & Beat 3 Upgraded Physics Rules:**
     - Strictly **ONE full-PPE Hero Rigger (`CHAR_02`)** in the yard, positioned on the **RIGHT edge of the central concrete pathway** beside the pipe stacks (**no second rigger on the left side**); Raju wears **ZERO PPE** (bare head, no goggles, worn brown Indian leather chappals on bare feet).
     - **`SH16` → `SH17` → `SH18` → `SH19` Continuity & PPE-Driven Escape:** In `SH16_start.png`, the bloom's **free left end** is huge & soft in near-camera foreground (depth < Raju's depth) while its **held right end** recedes sharp directly above the towering right pipe stack. As the bloom slews to **~90° perpendicular to the screen**, **`SH17`** (`Start` + `End`) cuts to the **60°-canted & 60°-swiveled crane hook** where the **2nd remaining right sling snaps completely apart ~10 cm below its ferrule** (severed left stub hanging dead-vertical under gravity, dense reddish-brown rust dust, **strictly ZERO white-gold sparks**). Then **`SH18`** (`Start` + `End`) shows the **newly broken back end of the ~90° bloom dropping straight DOWN onto the towering right pipe stack** (preserving Raju & Hero Rigger on the concrete floor below), smashing & displacing heavy 25cm pipes off the stack (splintered timber dunnage + rust dust, zero sparks). In **`SH19`**, the exact same ~90° 3D bloom falls with its newly cut back end resting atop the disrupted right pipe stack and its free front end slammed heavy onto the foreground-right floor away from Raju, erupting a blinding golden-amber dust wall: **full-PPE Hero Rigger** (clear goggles + steel-toe boots) spots the collapsing stack and **sprints clear to safe far screen-left**, while **zero-PPE Raju** (slippery chappals, no goggles) stays fallen on the floor and gets blinded by the dust blast, driving Beat 4 (`SH20`–`SH26`).
     - **Active Generation Mode Until Quota Reset (Sat Dec 5, 2026 ~9:31 AM PST / ~11:01 PM IST):** User requested using our **Python (`Pillow`) VFX Compositing Pipeline** (`preViz/tools/vfx_*.py`, pure Pillow — `numpy` is not installed) for VFX/composite frames (`SH17`–`SH19`, `SH21`, etc.) until built-in `generate_image` quota resets; for any live-action character-heavy frames before quota resets (e.g., `SH22_start` chappal on pipe, `SH23`–`SH26`), provide the Flash-app prompt card (**1. What it is for → 2. Copy-paste prompt → 3. Exact refs to attach**) and clean/composite uploads with `tools/clean_keyframe.py`.
2. ☑ **Beat 1 (`SH01_start.png`–`SH09_start.png`):** All 9 opening keyframes approved & locked (`1376×768` PNGs).
3. ☑ **Beat 2 (`SH10_start.png`–`SH16_start.png`):** All 11 keyframes approved & locked (`1376×768` PNGs).
4. ☑ **Beat 3 (`SH17_start.png`–`SH20_start.png`):** All 7 Beat 3 keyframes approved & locked (`27 / 36`).
5. ☑ **Beat 4 (`SH21_start.png`–`SH26_end.png`):** All 9 Beat 4 keyframes approved & locked (**`36 / 36` — STAGE 3 100% COMPLETE!**).

---

### C. Stage 4 — Image-to-Video (I2V) Clip Generation (`prompts/google_flow_cards.md` → `assets/clips/`) ← **IN PROGRESS (`9 / 26` CLIPS APPROVED — BEAT 1 COMPLETE)**
1. ☑ Drafted & synced `prompts/motion.md` and `prompts/google_flow_cards.md` (updated for **Google Flow `Gemini Omni`**).
2. ☑ **Beat 1 Clips Complete (`9 / 9` — `SH01.mp4`–`SH09.mp4`):** All 9 opening clips (`1920×1080`, `24fps`, `4.96s`, native AAC audio) reviewed & approved with zero reshoots needed.
3. ☑ **Batch Watermark Cleanup Built & Verified (`preViz/tools/clean_clip.py`):** Installed `imageio-ffmpeg` and calibrated the exact 8-way symmetric `80×80` Gemini Omni sparkle alpha matte (`preViz/tools/gemini_omni_alpha_80x80.npy`, centered at `(1739.5, 899.5)`). All 9 Beat 1 clips cleaned into `preViz/assets/clips_clean/SH01.mp4`…`SH09.mp4` with native AAC audio copied untouched (`-c:a copy`).
4. ⏳ **Beat 2 Clips (`7` shots — `SH10`–`SH16`, includes 4 `Start + End` pairs: `SH10`, `SH11`, `SH12`, `SH14`):** Generate in Google Flow (`Gemini Omni`) and save into `preViz/assets/clips/SH10.mp4`…`SH16.mp4`.
5. ⏳ **Beats 3–4 Clips (`10` shots — `SH17`–`SH26`, includes 6 `Start + End` pairs: `SH17`, `SH18`, `SH19`, `SH24`, `SH25`, `SH26`):** Generate in Google Flow (`Gemini Omni`) and save into `preViz/assets/clips/SH17.mp4`…`SH26.mp4`.

---

### D. Stage 5 — Watermark Cleanup, Audio Mix & Animatic Assembly (`assets/clips/` → `output/animatic_v1.mp4`)
1. ☑ **Storyboard Animatic (`v0`):** Built (`output/animatic_storyboard_v0.mp4` + `output/animatic_storyboard_v0_crew_burnin.mp4`, `72.8s`).
2. ☑ **Batch Watermark Cleanup + Beat 1 Hybrid Preview:** Installed `imageio-ffmpeg`, built `preViz/tools/clean_clip.py` + `preViz/tools/build_animatic_v1.py`, cleaned `SH01`–`SH09`, and exported:
   - `output/animatic_beat1_hybrid_preview.mp4` (`72.6s`, live Beat 1 + storyboard Beats 2–4)
   - `output/animatic_beat1_hybrid_preview_crew_burnin.mp4` (on-set crew HUD with `LIVE I2V` / `STORYBOARD` tags)
3. ⏳ **Full Motion Animatic (`output/animatic_v1.mp4`):** Once `SH10.mp4`–`SH26.mp4` are generated & approved, run `python preViz/tools/clean_clip.py --all`, update `LIVE_TRIMS` in `preViz/tools/build_animatic_v1.py` with reviewed trim windows for Beats 2–4 (plus any slow-mo / speed-ramp tuning), and export:
   - `output/animatic_v1.mp4` (clean watchable cut)
   - `output/animatic_v1_crew_burnin.mp4` (on-set crew reference with burned-in `SH## / 28#`, lens/rig, and `LIVE-ACTION / COMPOSITE / CGI` tags)

---

## 5. How to Resume in a Fresh Conversation (Copy-Paste Prompt)

Start a fresh conversation in `D:\my_stories\safety_short_film_telugu` and paste this:

> Read `preViz/PROGRESS_AND_RESUME_GUIDE.md` and `preViz/prompts/google_flow_cards.md`. Stages 0–3 are 100% complete (`8/8` anchors, `36/36` keyframes), Beat 1 (`SH01`–`SH09`) is approved & watermark-cleaned in `preViz/assets/clips_clean/`, and our Beat 1 hybrid preview (`preViz/output/animatic_beat1_hybrid_preview.mp4`) is built. Next, let's review any newly generated Beat 2–4 clips (`SH10`–`SH26`) in `preViz/assets/clips/`, clean them with `preViz/tools/clean_clip.py`, and update/assemble our motion animatic via `preViz/tools/build_animatic_v1.py` toward `output/animatic_v1.mp4`.
