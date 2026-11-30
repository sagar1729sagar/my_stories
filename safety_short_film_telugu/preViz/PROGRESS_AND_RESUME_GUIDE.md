# SAFETY (Scene 28) — Pre-Viz Progress & Resume Guide

**Last Updated:** 2026-11-30  
**Current Status:** Stage 2 in progress — **Anchors 1–2 of 8 (`LOC_01`, `LOC_02`) APPROVED & LOCKED**.  
**Immediate Next Action on Resume:** Generate **Anchor #3 (`LOC_03_yard_center_aisle.png`)**, save it as PNG, and **STOP for user visual review & approval** before generating Anchor #4.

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
3. **Direct Image Generation Here:** Anchor images (Stage 2) and keyframe images (Stage 3) are generated directly in this workspace (e.g., via `image-generator` subagent, then converted from `.jpg` to `.png` into the exact `assets/...` path). I2V video clips (Stage 4) will use prompts generated in `prompts/motion.md` for external video tools (Veo / Kling / Runway / etc.).
4. **Physically Achievable Shoot Blueprint:** Avoid impossible floating AI camera moves in `Live-Action` and `Composite` shots; preserve real-world camera rigs, actor eyelines, and clean negative space for CGI blooms/pipes.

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
- **Critical Character PPE Contrast:**
  - **Raju (36, Healthy):** Strictly **ZERO PPE** — bare-headed (no helmet), no goggles, regular everyday dark leather shoes (no safety boots), dusty light slate-blue rolled-sleeve collared work shirt, dark charcoal trousers.
  - **Hero Rigger (32) & Yard Riggers:** **FULL PPE** — yellow hard hat with chin strap, clear safety goggles, dusty fluorescent orange high-vis reflective vest over dark navy work shirt, heavy leather gloves, rugged black steel-toe safety boots.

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

---

## 4. What To Do Next (Step-by-Step Future Plan)

### A. Finish Stage 2 — Generate & Approve Remaining 6 Visual Anchors (ONE AT A TIME!)
*Always align every new anchor visually with our previously approved anchors (`LOC_01`, `LOC_02`, and later `CHAR_01`, `CHAR_02`, `CGI_01`–`CGI_03`). Use `ImagePaths` reference conditioning when keeping the same view/subject/identity (e.g., `LOC_03` down-the-aisle from `LOC_01`, and all Stage 3 keyframes referencing locked location + character + CGI anchors); when rotating the camera 90° for a brand-new location angle, inspect the approved anchors and match their exact architecture/lighting DNA without over-locking the old perspective. Convert every output `.jpg` to `.png` at the exact target path, update the checklist in `prompts/anchors.md` and `PROGRESS_AND_RESUME_GUIDE.md`, and wait for user approval before moving to the next anchor.*

1. ☑ **Anchor #2 (`LOC_02`)** — `assets/locations/LOC_02_yard_profile_axis.png` *(Approved & Locked)*
2. ☐ **Anchor #3 (`LOC_03`)** — `assets/locations/LOC_03_yard_center_aisle.png` *(Eye-level 35mm center walkway corridor looking down the aisle with unordered bloom/pipe stacks on BOTH sides, gantry cranes & truck left; match `LOC_01` & `LOC_02`)* ← **START HERE ON RESUME**
3. ☐ **Anchor #4 (`CHAR_01`)** — `assets/characters/CHAR_01_raju_no_ppe.png` *(3-view sheet: Front Full-Body, Side Profile, Tight Portrait — Raju, 36, South Indian supervisor, ZERO PPE, in `LOC_01` amber lighting)*
4. ☐ **Anchor #5 (`CHAR_02`)** — `assets/characters/CHAR_02_rigger_full_ppe.png` *(3-view sheet: Front Full-Body, Side Profile, Tight Portrait — Hero Rigger, 32, South Indian worker, FULL PPE, in `LOC_01` amber lighting)*
5. ☐ **Anchor #6 (`CGI_01`)** — `assets/cgi/CGI_01_steel_bloom_dual_slings.png` *(6m heavy rectangular steel bloom suspended horizontally by TWO wire-rope slings, one at each end, from overhead crane hook)*
6. ☐ **Anchor #7 (`CGI_02`)** — `assets/cgi/CGI_02_snapped_wire_sling.png` *(100mm macro shot of frayed wire-rope sling violently snapping at crane shackle with sparks & dust)*
7. ☐ **Anchor #8 (`CGI_03`)** — `assets/cgi/CGI_03_steel_pipe_stack.png` *(2.5m heavy 25cm industrial steel pipe pyramid stack + two loose pipes at concrete base)*

*⏸ Once all 8 anchors are approved, confirm Stage 2 complete before entering Stage 3.*

---

### B. Stage 3 — Keyframes / Storyboard Frames (`prompts/keyframes.md` → `assets/keyframes/`)
1. Write `prompts/keyframes.md` covering all **26 shots (`SH01`–`SH26`)** = **36 total keyframe images**:
   - **16 Start-Only frames:** `SH01`–`SH09`, `SH13`, `SH15`, `SH16`, `SH20`–`SH23` (`SH##_start.png`)
   - **10 Start + End Frame pairs:** `SH10`, `SH11`, `SH12`, `SH14`, `SH17`, `SH18`, `SH19`, `SH24`, `SH25`, `SH26` (`SH##_start.png` + `SH##_end.png`)
2. Pause for user review & approval of `prompts/keyframes.md`.
3. Generate keyframe images referencing the locked Stage 2 anchors (confirming with the user whether to review keyframes one-by-one or in small batches) and save to `assets/keyframes/`.

---

### C. Stage 4 — Image-to-Video (I2V) Motion Prompts (`prompts/motion.md` → `assets/clips/`)
1. Write `prompts/motion.md` with concise, physically grounded 2–4s motion prompts for all 26 shots (`SH01`–`SH26`), tailored to the user's chosen I2V platform (Veo / Kling / Runway / Luma).
2. Explicitly flag **Start-only** vs **Start + End Frame interpolation** shots, slow-motion 120fps beats (`SH11`, `SH12`), and the real-time handheld snap-back (`SH14`).
3. Pause for user review & approval of `prompts/motion.md`, then wait for generated video clips to be placed in `assets/clips/SH01.mp4` … `SH26.mp4`.

---

### D. Stage 5 — Scratch Audio & Animatic Assembly (`assets/audio/` → `output/animatic_v1.mp4`)
1. Prepare scratch SFX / sound-design timeline (`assets/audio/`): industrial bay drone → crane hum → sharp metallic **SNAP** (`SH10`) → muffled slow-mo dread (`SH11`–`SH12`) → tackle thud (`SH14`/`SH16`) → pipe crash + 2nd **SNAP** (`SH17`–`SH18`) → deafening **THUD** (`SH19`) → clattering pipes & cry (`SH24`–`SH25`) → **total silence** (`SH26` hold before Smash Cut to Scene 29 Hospital Ward).
2. Use **FFmpeg** to normalize resolution (`1920×1080`, 24fps), trim clips to exact rhythm (~72s), mix scratch audio, and export:
   - `output/animatic_v1.mp4` (clean watchable cut)
   - `output/animatic_v1_crew_burnin.mp4` (optional on-set reference with burned-in `SH## / 28#`, lens/rig, and `LIVE-ACTION / COMPOSITE / CGI` tags)

---

## 5. How to Resume (CLI Command & Copy-Paste Prompt)

### Option A — Resume This Exact `agy` Conversation
Open `cmd` in `D:\my_stories\safety_short_film_telugu` and run:
```cmd
cd /d D:\my_stories\safety_short_film_telugu
agy -r e65cad5c-7f4e-4282-a2e4-9b2080b876a6
```
*(Or simply `agy -c` if this was your most recent conversation.)*

### Option B — Resume on Another PC or Fresh Session (Copy-Paste Prompt)
Copy/sync the `safety_short_film_telugu` folder to the other PC, open `agy` inside `safety_short_film_telugu`, and paste this:

> Read `preViz/PROGRESS_AND_RESUME_GUIDE.md`, `preViz/pre_viz_director_agent_instructions.md`, and `preViz/prompts/anchors.md`. Inspect our approved anchors at `preViz/assets/locations/LOC_01_yard_gantry_wide.png` and `preViz/assets/locations/LOC_02_yard_profile_axis.png`, then resume Stage 2 by generating **Anchor #3 (`LOC_03_yard_center_aisle.png`)** and pause for my review before generating Anchor #4.
