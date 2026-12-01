# SAFETY (Scene 28) — Pre-Viz Progress & Resume Guide

**Last Updated:** 2026-12-01  
**Current Status:** **Stage 2 COMPLETE (`8 / 8` Anchors Locked)**; **Stage 3 IN PROGRESS (`5 / 36` Keyframes Approved)** — `prompts/keyframes.md` APPROVED, **Batch 1 (`SH01_start.png`–`SH05_start.png`) COMPLETE & APPROVED** (single Hero Rigger on screen-right, `SH03` aligned with `SH02` + bloom on hook, `SH05` high-clearance bloom locked).  
**Immediate Next Action on Resume:** Generate **Batch 2 (`SH06_start.png`–`SH09_start.png`)** in `preViz/assets/keyframes/`, review & approve Batch 2, then continue in paced batches (`2–3` images per batch) through `SH26_end.png`.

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
- **Critical Character PPE Contrast & Blocking (Locked):**
  - **Raju (36, Healthy):** Strictly **ZERO PPE** — bare-headed (no helmet), no goggles, worn dark-brown everyday Indian leather chappals / slippers on bare feet (no socks, no safety boots), dusty light slate-blue rolled-sleeve collared work shirt, dark charcoal trousers.
  - **Single Hero Rigger (32, ONLY Rigger in Yard):** **FULL PPE** — yellow hard hat with chin strap, clear safety goggles, dusty fluorescent orange high-vis reflective vest over dark navy work shirt, heavy leather gloves, rugged black steel-toe safety boots. Positioned strictly on the **RIGHT edge of the central walkway** beside the pipe stacks (**no second rigger anywhere in the yard**).
- **Locked Overhead Bloom Clearance (`SH05` Revision):**
  - Before the sling snap, the suspended steel bloom hangs **high above Raju's head** (upper 25–30% of the frame, close beneath the crane hook/overhead gantry crane, well above the truck cab, leaving a clear vertical air gap above Raju's bare head).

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
| **Stage 3** | **Remaining Keyframes (`SH06_start`–`SH26_end`)** — `31` frames remaining, starting with **Batch 2 (`SH06_start`–`SH09_start`)** | `preViz/assets/keyframes/SH06_start.png` … `SH26_end.png` | ☐ **Next Up (Batch 2)** |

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

### B. Stage 3 — Keyframes / Storyboard Frames (`prompts/keyframes.md` → `assets/keyframes/`) ← **START HERE ON RESUME**
1. ☑ Write & approve `prompts/keyframes.md` covering all **26 shots (`SH01`–`SH26`)** = **36 total keyframe images** *(batch generation mode requested)*:
   - **16 Start-Only frames:** `SH01`–`SH09`, `SH13`, `SH15`, `SH16`, `SH20`–`SH23` (`SH##_start.png`)
   - **10 Start + End Frame pairs:** `SH10`, `SH11`, `SH12`, `SH14`, `SH17`, `SH18`, `SH19`, `SH24`, `SH25`, `SH26` (`SH##_start.png` + `SH##_end.png`)
   - **Locked Blocking Rule:** Strictly **ONE full-PPE Hero Rigger (`CHAR_02`)** in the yard, positioned on the **RIGHT edge of the central concrete pathway** beside the pipe stacks (**no second rigger on the left side**); Raju walks **away from camera toward the high-clearance suspended bloom** in `SH05` & `SH09`.
2. ☑ **Batch 1 (`SH01_start.png`–`SH05_start.png`):** All 5 opening keyframes approved & locked (`1376×768` PNGs; single Hero Rigger on screen-right, `SH03` consistent with `SH02` + bloom on hook, `SH04` zero people, `SH05` high-clearance bloom).
3. ☐ **Generate Batch 2 (`SH06_start.png`–`SH09_start.png`):** Generate the 3 zero-PPE ECU inserts (`SH06` bare head, `SH07` unprotected eyes, `SH08` Indian leather chappals) + `SH09` overhead bloom glide composite (`2–3` images per batch to stay comfortably within quota), then pause for user review & approval.
4. ☐ **Generate Remaining Keyframes (`SH10_start.png`–`SH26_end.png`):** Continue in paced batches (`27` frames after Batch 2) into `assets/keyframes/`.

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
agy -r f4b84fb2-c52b-4aca-8ff7-4f54f25419bd
```
*(Or simply `agy -c` if this was your most recent conversation.)*

### Option B — Resume on Another PC or Fresh Session (Copy-Paste Prompt)
Copy/sync the `safety_short_film_telugu` folder to the other PC, open `agy` inside `safety_short_film_telugu`, and paste this:

> Read `preViz/PROGRESS_AND_RESUME_GUIDE.md`, `preViz/pre_viz_director_agent_instructions.md`, and `preViz/prompts/keyframes.md`. All 8 Stage 2 visual anchors are locked, the single-Hero-Rigger rule (only 1 rigger on screen-right, zero left-side rigger) and `SH05` high-clearance bloom are locked, and **Batch 1 (`SH01_start.png`–`SH05_start.png`) is approved & locked (`5 / 36` keyframes complete)**. Continue Stage 3 keyframe generation in paced batches starting with **Batch 2 (`SH06_start.png`–`SH09_start.png`)** (`2–3` images per batch, pausing for my review after each batch).
