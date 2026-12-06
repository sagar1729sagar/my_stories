# SAFETY — Stage 3: Master Keyframe Prompts (Scene 28)

**Project:** SAFETY (తెలుగు షార్ట్ ఫిల్మ్) — Scene 28 (`INT. STEEL PLANT - BLOOM UNLOADING YARD - CONTINUOUS`)  
**Stage:** Stage 3 — Storyboard Keyframes *(For Review & Approval before Image Generation)*  
**Aspect Ratio:** `16:9` Standard HD (`1376×768` PNG generation target → normalized to `1920×1080` in Stage 5)  
**Total Shots:** 26 (`SH01`–`SH26`) | **Total Keyframes:** 36 (`16` Start-only + `10` Start/End pairs)  

---

## Global Continuity Rules & Locked Anchor Mapping

### Locked Stage 2 Visual Anchors (`assets/`)
| Anchor ID | Locked File Path | Role in Stage 3 |
|---|---|---|
| `LOC_01` | `assets/locations/LOC_01_yard_gantry_wide.png` | High-angle gantry wide yard geography |
| `LOC_02` | `assets/locations/LOC_02_yard_profile_axis.png` | Eye-level 35mm side-profile master axis (`SH11`, `SH14`, `SH17`, `SH19`, `SH23`) |
| `LOC_03` | `assets/locations/LOC_03_yard_center_aisle.png` | Eye-level 35mm center walkway corridor (`SH05`, `SH09`, `SH16`, `SH21`) |
| `CHAR_01` | `assets/characters/CHAR_01_raju_no_ppe.png` | **Raju (36, Healthy, ZERO PPE)** — bare head, no goggles, dusty light slate-blue rolled-sleeve shirt, dark charcoal trousers, steel watch on left wrist, **worn brown Indian leather chappals/slippers** on bare feet |
| `CHAR_02` | `assets/characters/CHAR_02_rigger_full_ppe.png` | **Hero Rigger (32, FULL PPE)** — yellow hard hat with fastened chin strap, clear wraparound goggles, dusty fluorescent orange high-vis vest over dark navy shirt, grey leather rigging gloves, black steel-toe boots |
| `CGI_01` | `assets/cgi/CGI_01_steel_bloom_dual_slings.png` | 6m solid rectangular raw steel bloom suspended horizontally by TWO braided wire-rope slings from yellow-and-black crane hook block |
| `CGI_02` | `assets/cgi/CGI_02_snapped_wire_sling.png` | 100mm macro frayed/snapping wire-rope sling at crane hook with metallic sparks & rust dust |
| `CGI_03` | `assets/cgi/CGI_03_steel_pipe_stack.png` | Towering 3m+ pyramid stack of heavy 25cm hollow steel pipes + two loose rolling pipes at concrete base |

### Strict Continuity Guardrails
1. **Max 3 Reference Images (`ImagePaths` ≤ 3):** Every keyframe below lists the exact 1–3 reference images passed to the generator.
2. **Start → End Lock:** Every `SH##_end.png` passes its own approved `SH##_start.png` as Reference #1 so camera lock, floor grit, wardrobe, and lighting remain identical across the beat.
3. **180° Axis, Single-Rigger Blocking & Pendulum Physics:**
   - **Screen Left:** 18-wheeler flatbed truck, overhead EOT cranes, mixed bloom/pipe stacks (**no worker/rigger on the left side**).
   - **Screen Center:** Soot-streaked concrete central walkway (Raju's path — walking **away from camera toward the suspended bloom** in `SH05` & `SH09`).
   - **Screen Right:** Towering 3m+ steel pipe pyramid stack (`CGI_03`), plus the **ONLY rigger in the yard — Hero Rigger (`CHAR_02`, full PPE)** standing on the **RIGHT edge of the central pathway** beside the pipe stacks across all wide/medium shots.
   - **1st Snap (`SH10`):** **LEFT sling snaps** at the crane hook → left end of bloom plunges and swings **Left → Right** across Raju (`SH11`, `SH12`, `SH15`) into the pipe stack on **Screen Right** (`SH17`).
   - **2nd Snap (`SH18`):** Remaining **RIGHT sling snaps** on collision recoil → freed bloom slams flat onto concrete (`SH19`).
4. **Visual DNA:** Grounded Indian cinema 35mm realism, harsh overhead **amber sodium-vapor** high-bay lamps + subtle cool roof skylight strips through thick industrial dust/haze, no text, no borders, no watermarks.

---

## Master Keyframe Checklist (`36 Frames` Across `26 Shots`)

| # | Keyframe File (`assets/keyframes/`) | Shot / Script | Layering | Reference Images (`ImagePaths` ≤ 3) | Status |
|---|---|---|---|---|---|
| 1 | `SH01_start.png` | `SH01` (`28A`) | Live-Action | `LOC_01`, `CGI_01` | ☑ Approved |
| 2 | `SH02_start.png` | `SH02` (`28B`) | Live-Action | `LOC_01`, `LOC_02`, `CGI_01` | ☑ Approved |
| 3 | `SH03_start.png` | `SH03` (`28C`) | Live-Action | `SH02_start`, `CHAR_02`, `CGI_01` | ☑ Approved |
| 4 | `SH04_start.png` | `SH04` (`28D`) | Live-Action | `CGI_01`, `LOC_02` | ☑ Approved |
| 5 | `SH05_start.png` | `SH05` (`28E`) | Live-Action | `LOC_03`, `CHAR_01`, `CGI_01` | ☑ Approved |
| 6 | `SH06_start.png` | `SH06` (`28F-1`) | Live-Action | `CHAR_01`, `LOC_03` | ☑ Approved |
| 7 | `SH07_start.png` | `SH07` (`28F-2`) | Live-Action | `CHAR_01`, `LOC_03` | ☑ Approved |
| 8 | `SH08_start.png` | `SH08` (`28F-3`) | Live-Action | `CHAR_01`, `LOC_03` | ☑ Approved |
| 9 | `SH09_start.png` | `SH09` (`28G`) | Composite | `LOC_03`, `CHAR_01`, `CGI_01` | ☑ Approved |
| 10 | `SH10_start.png` | `SH10` (`28H`) | Pure CGI | `CGI_01` | ☑ Approved |
| 11 | `SH10_end.png` | `SH10` (`28H`) | Pure CGI | `SH10_start` | ☑ Approved |
| 12 | `SH11_start.png` | `SH11` (`28I`) | Composite | `LOC_02`, `CHAR_01`, `CGI_01` | ☑ Approved |
| 13 | `SH11_end.png` | `SH11` (`28I`) | Composite | `SH11_start`, `CHAR_01`, `CGI_01` | ☑ Approved |
| 14 | `SH12_start.png` | `SH12` (`28J`) | Pure CGI | `SH12_start` *(edit)* | ☑ Approved |
| 15 | `SH12_end.png` | `SH12` (`28J`) | Pure CGI | `SH12_end`, `SH12_start` | ☑ Approved |
| 16 | `SH13_start.png` | `SH13` (`28K`) | Live-Action | `CHAR_02`, `LOC_02` | ☑ Approved |
| 17 | `SH14_start.png` | `SH14` (`28L`) | Composite / Live-Action | `SH11_end`, `CHAR_01`, `CHAR_02` | ☑ Approved |
| 18 | `SH14_end.png` | `SH14` (`28L`) | Composite / Live-Action | `SH14_start`, `CHAR_01`, `CHAR_02` | ☑ Approved |
| 19 | `SH15_start.png` | `SH15` (`28M`) | Composite | `CHAR_01`, `CGI_01`, `LOC_02` | ☑ Approved |
| 20 | `SH16_start.png` | `SH16` (`28N`) | Composite / Live-Action | `LOC_02`, `CGI_01`, `CHAR_01`, `CHAR_02` | ☑ Approved |
| 21 | `SH17_start.png` | `SH17` (`28O`) | Pure CGI | `SH10_start`, `SH10_end`, `CGI_02` *(Python VFX)* | ☑ Approved |
| 22 | `SH17_end.png` | `SH17` (`28O`) | Pure CGI | `SH17_start`, `SH10_end` *(Python VFX)* | ☑ Approved |
| 23 | `SH18_start.png` | `SH18` (`28P`) | Composite | `LOC_02`, `SH16_start`, `CGI_03`, `CGI_01` *(Python VFX)* | ☑ Approved |
| 24 | `SH18_end.png` | `SH18` (`28P`) | Composite | `SH18_start`, `CGI_03`, `CGI_01` *(Python VFX)* | ☑ Approved |
| 25 | `SH19_start.png` | `SH19` (`28Q`) | Composite | `SH18_end`, `LOC_02`, `SH16_start`, `SH14_start`, `SH12_start` *(Python VFX)* | ☑ Approved |
| 26 | `SH19_end.png` | `SH19` (`28Q`) | Composite | `SH19_start`, `LOC_02`, `SH16_start`, `SH14_start`, `SH12_start` *(Python VFX)* | ☑ Approved |
| 27 | `SH20_start.png` | `SH20` (`28R`) | Live-Action | `CHAR_01`, `LOC_03` *(cleaned to 1376×768)* | ☑ Approved |
| 28 | `SH21_start.png` | `SH21` (`28S`) | Live-Action | `CGI_03`, `SH12_start`, `SH10_end` *(Python VFX)* | ☑ Approved |
| 29 | `SH22_start.png` | `SH22` (`28T`) | Live-Action | `SH08_start`, `CGI_03`, `CHAR_01` *(cleaned to 1376×768)* | ☑ Approved |
| 30 | `SH23_start.png` | `SH23` (`28U`) | Composite | `SH19_end`, `CHAR_01`, `CGI_03` *(uncropped, watermark removed to 1376×768)* | ☑ Approved |
| 31 | `SH24_start.png` | `SH24` (`28V`) | Composite | `CHAR_01`, `CGI_03`, `SH23_start` | ☑ Approved |
| 32 | `SH24_end.png` | `SH24` (`28V`) | Composite | `SH24_start`, `CHAR_01`, `CGI_03` *(+ Python VFX `vfx_sh24_end_impacts.py`)* | ☑ Approved |
| 33 | `SH25_start.png` | `SH25` (`28W`) | Composite | `CHAR_01`, `SH24_end`, `CGI_03` *(+ bokeh disoriented stack)* | ☑ Approved |
| 34 | `SH25_end.png` | `SH25` (`28W`) | Composite | `SH25_start`, `SH24_end` *(flat-on-back posture lock)* | ☑ Approved |
| 35 | `SH26_start.png` | `SH26` (`28X`) | Live-Action | `SH24_end`, `SH25_end` *(+ Python VFX `vfx_sh26_settling_dust.py`)* | ☑ Approved |
| 36 | `SH26_end.png` | `SH26` (`28X`) | Live-Action | `SH26_start` *(locked dust-cleared stillness)* | ☑ Approved |

---

## Beat 1 — Establishing Yard, Full-PPE Hero Rigger & Raju's Zero-PPE Entrance (`SH01`–`SH09` | 9 Keyframes)

### SH01 (`28A`) — EWS High-Angle Gantry Establishing (`Live-Action`, Static, 4s)
- **Target:** `assets/keyframes/SH01_start.png`
- **Refs:** `LOC_01`, `CGI_01`
- **Prompt (`SH01_start`):**
  > Grounded Indian cinema film still, 16:9 widescreen, 24mm high-angle establishing shot from the overhead gantry walkway matching the exact warehouse geography, lighting, truck, yellow-and-rust EOT gantry cranes, unordered bloom/pipe stacks on BOTH sides, amber sodium-vapor high-bay lamps, and cool roof skylights of `LOC_01`. Bring the yard subtly to life for active operations: the left-side yellow overhead gantry crane holds one long dark rectangular steel bloom suspended horizontally by two wire-rope slings (matching `CGI_01`) high above the parked dark-green Indian flatbed truck on screen-left, while **a SINGLE full-PPE Hero Rigger** (yellow hard hat, orange high-vis reflective vest) stands safely clear on the **RIGHT edge of the central concrete walkway** beside the steel stacks signaling upward to guide the lift (**zero workers on the left side**). Thick suspended industrial dust catches shafts of warm amber sodium-vapor light across the empty central concrete walkway. Photorealistic 35mm film grain, no text, no watermark.

---

### SH02 (`28B`) — WS Compressed Profile on Cranes Unloading Flatbed (`Live-Action`, Slow Pan L→R, 4s)
- **Target:** `assets/keyframes/SH02_start.png`
- **Refs:** `LOC_01`, `LOC_02`, `CGI_01`
- **Prompt (`SH02_start`):**
  > Grounded Indian cinema film still, 16:9 widescreen, eye-level 100mm telephoto compressed lens profile view inside the exact same dusty steel plant warehouse (`LOC_01`/`LOC_02`). On screen-left, the weathered dark-green Indian flatbed truck stacked with raw dark rectangular steel blooms sits beneath two massive weathered yellow-and-rust overhead EOT gantry cranes; the foreground crane is mid-lift, hoisting one long 6-meter solid rectangular steel bloom horizontally on two taut braided wire-rope slings (matching `CGI_01`) off the flatbed bed toward screen-right. Compressed telephoto depth layers rusted vertical lattice columns, unordered steel stacks, and heavy hanging chains through dense golden-amber sodium-vapor haze and subtle roof skylight shafts. **Only ONE full-PPE Hero Rigger** (orange vest and yellow hard hat) stands safely on the **RIGHT edge of the central pathway** signaling upward (**zero workers on the left side**). Photorealistic 35mm cinema grain, realistic industrial grit, no text, no watermark.

---

### SH03 (`28C`) — MS Full-PPE Hero Rigger Hand-Signaling Crane Operator (`Live-Action`, Static, 3s)
- **Target:** `assets/keyframes/SH03_start.png`
- **Refs:** `LOC_03`, `CHAR_02`
- **Prompt (`SH03_start`):**
  > Grounded Indian cinema film still, 16:9 widescreen, eye-level 50mm front 3/4 medium shot inside the dusty steel plant bloom unloading yard (`LOC_03`). **ONLY ONE South Indian steel-plant Hero Rigger** (`CHAR_02` — strictly solo, zero other workers in frame) stands on the right edge of the concrete bay floor wearing COMPLETE industrial PPE — weathered yellow hard hat with fastened chin strap, clear wraparound safety goggles over his eyes, dusty fluorescent orange high-vis reflective vest over dark navy long-sleeve shirt, heavy grey leather rigging gloves, and scuffed black steel-toe boots. He looks sharply **up-left** toward an overhead gantry crane operator cab softly visible in the hazy upper-left background, holding his gloved right hand raised high making a steady crane-lift hand signal. Warm amber sodium-vapor overhead rim light on his helmet and vest, cool roof skylights in blurred background haze, natural 35mm film grain, no text, no watermark.

---

### SH04 (`28D`) — WS Low Angle Beneath Dual-Slung Steel Bloom (`Live-Action`, Slow Tilt Up, 3s)
- **Target:** `assets/keyframes/SH04_start.png`
- **Refs:** `CGI_01`, `LOC_02`
- **Prompt (`SH04_start`):**
  > Grounded Indian cinema film still, 16:9 widescreen, dramatic 24mm low-angle shot looking sharply upward from near the dusty warehouse floor directly beneath the massive 6-meter rectangular raw steel bloom suspended horizontally mid-air, matching `CGI_01` and the warehouse rafters/gantry girders of `LOC_02` exactly. Both thick braided steel wire-rope slings — one looped tightly around the left end and one looped tightly around the right end, rising tautly in a clear inverted V to the weathered yellow-and-black hazard-striped crane hook block above — read unmistakably against the dark corrugated roof trusses, glowing amber sodium-vapor high-bay lamps, and bright skylight strips. Subtle sense of immense suspended steel tonnage backlit in dusty amber haze. Zero people, photorealistic 35mm film grain, no text, no watermark.

---

### SH05 (`28E`) — MS Rear Follow: Raju Walking Casually Down Pathway Toward Bloom (`Live-Action`, Steadicam Follow, 4s)
- **Target:** `assets/keyframes/SH05_start.png`
- **Refs:** `LOC_03`, `CHAR_01`, `CGI_01`
- **Prompt (`SH05_start`):**
  > Grounded Indian cinema film still, 16:9 widescreen, eye-level 35mm medium-wide following shot positioned **behind Raju** inside the exact steel plant bloom unloading yard (`LOC_03`). Seen strictly **from behind** (rear full-body view walking away from camera down the soot-streaked central concrete pathway toward the area beneath the crane ahead) is Raju (`CHAR_01` — strictly ZERO PPE: bare head with no helmet, dusty light slate-blue rolled-sleeve collared shirt, dark charcoal trousers, worn brown Indian leather chappals on bare feet, casual unhurried stride). **HIGH UP in the upper third of the frame**, suspended at high overhead clearance well above Raju's head and far above the truck cab (4–6 meters above the concrete floor, hanging close beneath the overhead yellow gantry crane bridge and roof trusses), hangs the massive 6-meter rectangular steel bloom horizontally on TWO taut braided wire-rope slings (`CGI_01`) from the crane hook block tucked high near the top of the frame — leaving generous open hazy air space between the top of Raju's bare head and the bottom of the suspended steel bloom. Standing solo on the **RIGHT edge of the central pathway** beside the steel pipe stacks in midground is the **SINGLE full-PPE Hero Rigger** (`CHAR_02`), looking steeply upward toward the high overhead bloom guiding the lift (**no worker/rigger on the left side** beside the dark-green flatbed truck). Warm amber sodium-vapor high-bay lamps on right, cool skylights on upper left, natural 35mm cinematography and film grain, no text, no watermark.

---

### SH06 (`28F-1`) — ECU Insert 1: Raju's Bare Head — No Helmet (`Live-Action`, Static, 2s)
- **Target:** `assets/keyframes/SH06_start.png`
- **Refs:** `CHAR_01`, `LOC_03`
- **Prompt (`SH06_start`):**
  > Grounded Indian cinema film still, 16:9 widescreen, tight 85mm eye-level frontal extreme close-up insert isolating Raju's (`CHAR_01`) bare unprotected head from his brow/eyes up to the top of his neat short black hair as he walks calmly forward — explicitly showing **NO safety helmet / hard hat**. Harsh overhead amber sodium-vapor light casts a crisp golden rim highlight across his bare black hair and forehead against the deeply out-of-focus dusty steel warehouse girders and glowing amber lamps of `LOC_03` behind him. Photorealistic 35mm film grain, natural skin texture and light sweat/dust, no text, no watermark.

---

### SH07 (`28F-2`) — ECU Insert 2: Raju's Unprotected Eyes — No Goggles (`Live-Action`, Static, 2s)
- **Target:** `assets/keyframes/SH07_start.png`
- **Refs:** `CHAR_01`, `LOC_03`
- **Prompt (`SH07_start`):**
  > Grounded Indian cinema film still, 16:9 widescreen, razor-tight 85mm eye-level frontal extreme close-up insert strictly framing Raju's (`CHAR_01`) bare, unprotected dark brown eyes and bridge of his nose looking relaxed straight ahead — explicitly showing **NO safety goggles or glasses**. Warm amber sodium-vapor industrial lamp reflections catch softly in his irises while fine backlit dust motes float visibly in the hazy warehouse air (`LOC_03`) right in front of his unprotected eyes. Shallow depth of field, photorealistic 35mm skin detail and film grain, no text, no watermark.

---

### SH08 (`28F-3`) — ECU Insert 3: Raju's Chappals — No Safety Boots (`Live-Action`, Static, 2s)
- **Target:** `assets/keyframes/SH08_start.png`
- **Refs:** `CHAR_01`, `LOC_03`
- **Prompt (`SH08_start`):**
  > Grounded Indian cinema film still, 16:9 widescreen, 50mm floor-level side-profile extreme close-up insert tightly framing Raju's (`CHAR_01`) feet and lower dark charcoal trouser cuffs stepping casually across the gritty, soot-streaked concrete walkway of `LOC_03`. Explicitly shows his bare dusty feet wearing **worn dark-brown everyday Indian leather chappals / open slip-on slippers** (no socks, bare toes and heels completely exposed, zero industrial safety boots) mid-stride beside stray metal shavings and fine industrial dust on the floor. Warm amber sodium-vapor sheen reflected across the dusty concrete, shallow depth of field, photorealistic 35mm film grain, no text, no watermark.

---

### SH09 (`28G`) — WS Low Angle Behind Raju: Bloom Gliding Directly Overhead (`Composite`, Static, 3s)
- **Target:** `assets/keyframes/SH09_start.png`
- **Refs:** `LOC_03`, `CHAR_01`, `CGI_01`
- **Prompt (`SH09_start`):**
  > Grounded Indian cinema film still, 16:9 widescreen, 28mm low-angle wide shot from behind Raju inside the central walkway corridor (`LOC_03`). In the lower-center foreground (waist-up from behind), Raju (`CHAR_01`, dusty light slate-blue rolled-sleeve shirt, bare unprotected head clearly visible from behind, zero PPE) walks calmly forward away from camera, completely oblivious. Across the upper portion of the frame with generous vertical clearance above Raju's bare head, the massive 6-meter dark rectangular steel bloom suspended horizontally by TWO taut braided wire-rope slings from the weathered yellow-and-black crane hook block (`CGI_01`) glides slowly Left → Right directly over him, with the **weathered yellow-and-rust overhead EOT gantry crane bridge/body partially visible across the top edge** above the hook block against the hazy roof trusses, glowing amber sodium-vapor lamps, and skylight strips. Unordered dark steel stacks flank both sides of the corridor below. Clean cinematic composite look, photorealistic 35mm film grain, ominous tension, no text, no watermark.

---

## Beat 2 — First Sling Snap, 120fps Pendulum Dread & Hero Rigger Rescue (`SH10`–`SH16` | 11 Keyframes)

### SH10 (`28H`) — ECU Macro: First Wire-Rope Sling Snaps (`Pure CGI`, Static, 2s — Start + End)
- **Target Start:** `assets/keyframes/SH10_start.png`
- **Refs Start:** `CGI_01`, `CGI_02`
- **Prompt (`SH10_start`):**
  > Grounded cinematic live-action VFX macro film still, 16:9 widescreen, 100mm macro lens extreme close-up looking slightly upward at the exact weathered yellow-and-black hazard-striped crane hook block, forged dark-steel hook, crimped ferrules, and two taut braided steel wire-rope slings from `CGI_01` under intense warm amber sodium-vapor backlight and warehouse haze. Moment RIGHT BEFORE the snap: both braided wire-rope slings remain completely intact and pulled violently taut under massive load tension, and **~10 cm below the crimped ferrule on the LEFT sling** (leaving the first 10 cm below the ferrule intact), the outer woven steel cable strands have just begun peeling and splitting outward under extreme strain while flaking tiny specks of rust dust, with the inner core still holding. Shallow depth of field, blurred dark corrugated rafters and glowing amber lamps behind, photorealistic 35mm film grain, no text, no watermark.

- **Target End:** `assets/keyframes/SH10_end.png`
- **Refs End:** `SH10_start`, `CGI_02`
- **Prompt (`SH10_end`):**
  > Exact locked-camera continuation of `SH10_start` (identical 100mm macro framing on the exact same weathered yellow-and-black crane hook block, forged hook, background rafters, and warm amber backlight): the **LEFT braided steel wire-rope sling** has just violently SNAPPED COMPLETELY APART **~10 cm below its crimped ferrule** — jagged frayed woven steel cable strands whipping apart in recoil surrounded by a **dense billowing burst of reddish-brown and golden-amber rust dust** and dark metallic grit flakes (**strictly NO white-gold friction sparks or bright flash**), while the **RIGHT wire-rope sling** stays pulled fiercely taut under the sudden full load of the bloom. Photorealistic 35mm live-action VFX grain, no text, no watermark.

---

### SH11 (`28I`) — WS Side-Profile Master Axis: 120fps Slow-Mo Pendulum Swing Toward Raju (`Composite`, Static, 4s — Start + End)
- **Target Start:** `assets/keyframes/SH11_start.png`
- **Refs Start:** `LOC_02`, `CHAR_01`, `CGI_01`
- **Prompt (`SH11_start`):**
  > Grounded Indian cinema film still, 16:9 widescreen, eye-level 35mm wide shot locked on the `LOC_02` yard axis (weathered yellow-and-rust gantry girders overhead, dark bloom/pipe stacks and truck edge on left, wide dusty concrete walkway in center, towering steel pipe pyramid stack on screen-right, amber sodium-vapor lamps and cool skylights through thick dust haze). **HIGH OVERHEAD** matching `SH09` crane elevation (4.5–6m above the concrete floor, tucked well above Raju's head), the massive 6-meter rectangular raw steel bloom (`CGI_01`) has just lost its left sling — its left end begins pitching downward at a 30–35° diagonal while **also visibly rotating ~30° in horizontal yaw** (angled in 3D depth so both its long side face and square-cut end face show clear 30° axial twist) as it dangles from its single remaining taut right wire-rope sling on the crane hook, with the snapped frayed left cable whipping upward in 120fps slow-motion dust. Below on the central concrete walkway (center-left), Raju (`CHAR_01`, strictly ZERO PPE: bare head, dusty light slate-blue rolled-sleeve shirt, dark charcoal trousers, brown Indian chappals) is seen **facing AWAY / 3/4 away from camera** (continuing his walking direction from `SH05` and `SH09`), freezing mid-step and just turning his head **up-left** toward the sound of the snap overhead. Standing on the **inner RIGHT edge of the central concrete walkway** right beside the pipe stack (matching `SH01`–`SH05` rigger placement; zero workers on screen-left), the **SINGLE full-PPE Hero Rigger** (`CHAR_02`, yellow hard hat, goggles, dusty orange high-vis vest) looks sharply up-left at the failing load. Photorealistic 35mm cinema grain, no text, no watermark.

- **Target End:** `assets/keyframes/SH11_end.png`
- **Refs End:** `SH11_start`, `CHAR_01`, `CGI_01`
- **Prompt (`SH11_end`):**
  > Exact locked-camera continuation of `SH11_start` on the identical `LOC_02` wide axis (same warehouse columns, gantry girders, floor marks, right-side pipe stack, and amber lighting): two seconds later in crisp 120fps slow-motion, the massive 6-meter rectangular steel bloom (`CGI_01`) — hanging from its single remaining taut right wire-rope sling with its snapped frayed left cable trailing behind — has swung Left → Right and rotated **~30° in horizontal yaw plus steep downward pitch**, sweeping overhead **HIGH ABOVE RAJU'S EYE LEVEL (approx. 2–3 meters above Raju's eye height, ~3.8–4.8m off the concrete floor)** so the held end and swinging steel mass loom high above him rather than near the ground. Below on the walkway, Raju (`CHAR_01`, exact same zero-PPE outfit and chappals, **preserving his exact away / 3/4-away facing continuity from `SH11_start` and `SH09`**) is frozen dead in his tracks, head craned steeply **upward and left** staring in sheer terror up at the held end and rotating steel bloom 2–3m above his eye level. On the **inner RIGHT edge of the central concrete walkway** beside the pipe stack (exact same position as `SH11_start` and `SH01`–`SH05`), the single full-PPE Hero Rigger (`CHAR_02`, yellow helmet, dusty orange high-vis vest) leans forward ready to sprint left. Photorealistic 35mm film grain, suspended amber dust motes, no text, no watermark.

---

### SH12 (`28J`) — MS Low-Angle Raju POV: 120fps Slow-Mo Bloom Plunging Straight at Lens (`Pure CGI`, Static, 3s — Start + End)
- **Target Start:** `assets/keyframes/SH12_start.png`
- **Refs Start:** `SH12_start` *(surgical edit on current draft)* / `LOC_02`
- **Prompt (`SH12_start`):**
  > Grounded cinematic live-action VFX film still, 16:9 widescreen, dramatic 24mm low-angle POV shot from Raju's standing eye height (~1.6m) looking steeply upward under the crane inside the exact warehouse of `LOC_02` (weathered yellow gantry girders, corrugated dark roof trusses, glowing amber sodium-vapor high-bay lamps, white roof skylight strip, dusty haze). Coming nose-first straight toward the camera lens in terrifying 3D foreshortening is the massive dark oxidized rectangular steel bloom, hanging by ONLY ONE single taut braided wire-rope sling at its far distant upper-right end up to the weathered yellow-and-black crane hook block. Wrapped tightly in a closed choker loop around the plunging front nose end closest to camera is the snapped wire-rope sling — **STRICTLY ONLY ONE single frayed snapped free end** trailing upward/left into a plume of reddish-brown rust dust (**NO second dangling free end**; the other end of the sling is cleanly looped/choked closed around the steel bloom; strictly NO sparks). Zero people, intense dread, photorealistic 35mm film grain, no text, no watermark.

- **Target End:** `assets/keyframes/SH12_end.png`
- **Refs End:** `SH12_start` *(revised)*
- **Prompt (`SH12_end`):**
  > Exact locked-camera continuation of revised `SH12_start` (identical 24mm low-angle Raju POV looking steeply upward under the same hazy amber-lit warehouse rafters): moments later in terrifying 120fps slow motion, the massive dark raw rectangular steel bloom has plunged and swung right into the immediate foreground, its huge scarred square-cut raw steel nose dominating ~60% of the frame mere feet from the lens, rim-lit fiercely by amber sodium-vapor light. Wrapped tightly in a closed choker loop around the oncoming nose end is the snapped wire-rope sling with **STRICTLY ONLY ONE single frayed snapped free end** trailing reddish-brown rust dust (**NO second free dangling end**, strictly NO sparks). Visceral life-or-death scale, photorealistic 35mm cinema grain, no text, no watermark.

---

### SH13 (`28K`) — CU Hero Rigger Spots Danger & Braces to Sprint (`Live-Action`, Static, 2s)
- **Target:** `assets/keyframes/SH13_start.png`
- **Refs:** `CHAR_02`, `LOC_02`
- **Prompt (`SH13_start`):**
  > Grounded Indian cinema film still, 16:9 widescreen, tight 85mm eye-level front 3/4 close-up on the Hero Rigger (`CHAR_02` — exact same 32-year-old South Indian worker wearing weathered yellow hard hat with fastened black chin strap, clear wraparound protective safety goggles over his eyes, dusty fluorescent orange high-vis reflective vest over dark navy work shirt) stationed on the right side of the yard (`LOC_02` steel pipe stack and hazy amber-lit girders softly blurred behind him). Instant raw panic locks across his face: mouth parted mid-shout, eyes wide behind the clear safety goggles looking sharply **screen-left** toward Raju, shoulders already lunging forward screen-left to sprint to the rescue. Harsh warm amber overhead sodium-vapor rim light on his yellow helmet and goggles, shallow depth of field, photorealistic 35mm film grain, no text, no watermark.

---

### SH14 (`28L`) — MS Two-Shot Side Profile: Real-Time Handheld Rescue Shove (`Composite / Live-Action`, Handheld Jolt, 3s — Start + End)
- **Target Start:** `assets/keyframes/SH14_start.png`
- **Refs Start:** `SH11_end`, `CHAR_01`, `CHAR_02`
- **Prompt (`SH14_start`):**
  > Grounded Indian cinema film still, 16:9 widescreen, eye-level 35mm raw handheld medium-wide two-shot continuing directly from `SH11_end` on the exact `LOC_02` side-profile axis (weathered yellow gantry girders overhead, left stacks, wide soot-streaked concrete walkway, towering steel pipe pyramid stack on screen-right, amber sodium-vapor glow and cool skylights). **VISIBLE ONCOMING BLOOM:** Hanging solely by its single intact taut RIGHT wire-rope sling from the high crane hook block, the massive 6-meter dark oxidized rectangular steel bloom — with its loose snapped left choker sling wrapped tightly around the left end showing **strictly ONE frayed snapped free end** trailing reddish-brown rust dust (zero sparks) — swings steeply and dangerously close toward Raju from upper-left/center. Below on the central concrete walkway, Raju (`CHAR_01`, strictly ZERO PPE: bare head, dusty light slate-blue rolled-sleeve shirt, dark charcoal trousers, worn brown Indian leather chappals) is seen **FACING AWAY FROM CAMERA with his back toward camera** (exact continuity with `SH11_end` and `SH09`), head tilted up staring directly at the oncoming bloom. Bursting explosively in from **SCREEN-RIGHT** in frantic real-time handheld motion, the single full-PPE Hero Rigger (`CHAR_02` — yellow hard hat with fastened chin strap, clear safety goggles, dusty orange reflective vest over dark navy shirt, grey leather gloves, black boots) sprints in from the side and **PUSHES Raju forcefully from the right side, making urgent contact against Raju's right shoulder** with his gloved hands/body to shove Raju violently clear toward screen-left out of the bloom's path, kicking up concrete dust under their feet. Strictly only these two men, slight raw handheld urgency, photorealistic 35mm film grain, no text, no watermark.

- **Target End:** `assets/keyframes/SH14_end.png`
- **Refs End:** `SH14_start`, `CHAR_01`, `CHAR_02`
- **Prompt (`SH14_end`):**
  > Horizontal 16:9 widescreen landscape cinematic live-action film still (matching `SH14_start`'s exact wide horizontal framing — strictly NOT vertical/portrait) continuing ONE SECOND AFTER `SH14_start` on the exact same `LOC_02` side-profile axis (identical weathered yellow-and-rust horizontal gantry girder overhead, vertical lattice columns, left stacks, right towering steel pipe pyramid stack, soot-streaked concrete walkway, glowing amber sodium-vapor lamps, cool skylights, and 35mm film grain). **RESCUE SHOVE PROGRESSION:** Propelled violently leftward by the Hero Rigger's side-shoulder push, Raju (`CHAR_01` — strictly ZERO PPE: bare head, dusty light slate-blue rolled-sleeve shirt, dark charcoal trousers, worn brown Indian leather chappals) has been shoved clear to **screen-left**, tumbling low onto the dusty concrete floor with both hands down/out bracing his fall in a burst of kicked-up floor dust. Near lower-center, the single full-PPE Hero Rigger (`CHAR_02` — yellow hard hat with fastened chin strap, clear safety goggles, dusty orange reflective vest over dark navy shirt, grey leather gloves, black steel-toe boots) is bent/crouched low in follow-through dust safely underneath the swing lane. **HIGHER SWINGING BLOOM + GRAVITY-ACCURATE SLING:** Hanging solely by its single intact taut RIGHT wire-rope sling from the high yellow-and-black crane hook block, the massive 6-meter dark oxidized rectangular steel bloom whips violently rightward across center toward the right-side pipe stack **AT A HIGHER ELEVATION so it cleanly misses BOTH bent/crouched men with clear open air space above the Hero Rigger's yellow hard hat and well above Raju's fallen body (zero contact with either man or hands)**. Wrapped closed around the left end of the bloom, the **single cut frayed free end of the broken left wire-rope sling hangs LIMP and droops DOWNWARD under the pull of gravity** (strictly NOT standing stiffly upward in the air; strictly NO sparks, NO second unbroken cable to the hook). Strictly ONLY these two men in the warehouse — zero extra workers, slight raw handheld motion urgency, photorealistic 35mm film grain, no text, no borders, no watermark.

---

### SH15 (`28M`) — CU Tight Profile Beside Raju's Head: Hair's-Breadth Near Miss (`Composite`, Static, 2s)
- **Target:** `assets/keyframes/SH15_start.png`
- **Refs:** `CHAR_01`, `CGI_01`, `LOC_02`
- **Prompt (`SH15_start`):**
  > Grounded Indian cinema film still, 16:9 widescreen, tight 50mm side-profile close-up beside Raju's head inside the dusty amber-lit warehouse (`LOC_02`). In midground-right, Raju (`CHAR_01` — exact same 36-year-old South Indian man, bare unprotected head with NO helmet, NO goggles, dusty light slate-blue shirt collar) is being yanked violently downward toward lower-left, eyes squeezed tightly shut and face wincing in terror as he ducks. Whipping horizontally Left → Right across the immediate foreground lane mere **inches** past his bare skull is the massive, heavily motion-blurred dark oxidized rectangular steel bloom (`CGI_01`), kicking up a sharp shock-trail of golden amber dust right past his hair. Visceral hair's-breadth near-miss composition, stark visual contrast of fragile bare skull vs. multi-ton steel, photorealistic 35mm film grain, no text, no watermark.

---

### SH16 (`28N`) — MS Floor-Level Frontal: Raju Hits Concrete Floor Hard Beside Crouched Rigger & Foreground Passing Bloom (`Composite / Live-Action`, Static Ground Plate, 2s)
- **Target:** `assets/keyframes/SH16_start.png`
- **Refs:** `LOC_02`, `CGI_01`, `CHAR_01`, `CHAR_02`
- **Prompt (`SH16_start`):**
  > Horizontal 16:9 widescreen landscape cinematic live-action film still inside the exact amber-lit steel plant yard of `LOC_02` (unordered bloom/pipe stacks on left, towering 3m+ pipe stack on right, yellow overhead gantry girder, warm sodium-vapor lights, dusty concrete aisle). **SHARP MIDGROUND FOCUS:** Raju (`CHAR_01` — strictly ZERO PPE: bare head, dusty light slate-blue rolled-sleeve shirt, steel wristwatch, dark charcoal trousers, worn brown Indian leather chappals on bare feet) has slammed hard onto the dusty concrete floor, skidding low in a burst of kicked-up floor dust; right next to him is the single full-PPE Hero Rigger (`CHAR_02` — yellow hard hat with chin strap, clear safety goggles, dusty orange reflective vest over dark navy shirt, grey leather gloves, black steel-toe boots) crouched low in his shove follow-through stance. **3D FORCED-PERSPECTIVE BLOOM (FREE END FRONT → HELD END BACK DIRECTLY ABOVE PIPE STACK):** Sweeping clear above both men, the massive dark oxidized rectangular steel bloom (`CGI_01`) angles sharply in 3D depth: its **FREE LEFT END** juts **forward close to the camera lens** (depth strictly less than Raju's depth — huge in perspective with strong shallow-DOF foreground softness, kinetic whip motion blur, and warm amber dust wake), while its **HELD RIGHT END** recedes cleanly into **deeper midground focus** (smaller and razor-sharp) with its **single intact taut braided wire-rope sling** wrapped tightly around the bloom **directly above the towering right steel pipe stack** — poised to drop straight onto the pipes when the holding sling snaps. Strictly zero sparks, only these two men, gritty 35mm Indian cinema film grain, no text, no watermark.

---

## Beat 3 — Second Sling Snap (60° Slewed Hook), 90° Bloom Drop Onto Pipe Stack & Blinding Dust Cloud (`SH17`–`SH20` | 7 Keyframes)

### SH17 (`28O`) — ECU Macro: Second Remaining Wire-Rope Sling Breaks (60° Canted & Slewed Hook) (`Pure CGI`, Static, 2s — Start + End)
- **Target Start:** `assets/keyframes/SH17_start.png` *(Approved via Python VFX `tools/vfx_sh17_second_sling.py`)*
- **Refs Start:** `SH10_start`, `SH10_end`, `CGI_02`
- **Prompt (`SH17_start`):**
  > Grounded cinematic live-action VFX macro film still, 16:9 widescreen, 100mm macro lens extreme close-up matching the exact warehouse rafters, skylight, yellow girder, and amber sodium-vapor backlight of `SH10`. Because the swinging steel bloom has slewed toward 90° perpendicular to the screen, the yellow-and-black crane hook block is **canted ~60° from horizontal** (tilted ~28° right under violent off-axis load) and the forged steel hook itself is **swiveled ~60° in yaw**. On the **LEFT side** of the hook, the already-snapped first sling stub hangs **dead-vertical straight down under gravity** (no lower left cable, no leftover dust). On the **RIGHT side** of the hook, the **second and last remaining braided steel wire-rope sling** pulls steeply taut down-right — keeping the first **~10 cm below its crimped ferrule intact** while outer woven steel strands violently peel and fray open in backlit reddish-brown rust dust and falling dark metallic grit flakes (**strictly NO white-gold sparks**). Photorealistic 35mm film grain, no text, no watermark.

- **Target End:** `assets/keyframes/SH17_end.png`
- **Refs End:** `SH17_start`, `SH10_end` *(Python VFX pipeline)*
- **Prompt (`SH17_end`):**
  > Exact locked-camera continuation of `SH17_start` (identical 100mm macro framing on the **60°-canted & 60°-swiveled yellow-and-black crane hook block**, with the severed left stub hanging dead-vertical under gravity): the **second and final remaining RIGHT braided steel wire-rope sling** violently **SNAPS COMPLETELY APART ~10 cm below its crimped ferrule** — jagged frayed woven steel strands whipping apart surrounded by a **dense billowing burst of reddish-brown and golden-amber rust dust** and dark metallic grit flakes (**strictly NO white-gold friction sparks or bright flash**), leaving BOTH sides of the overhead crane hook severed in golden amber haze as the freed bloom plunges onto the right pipe stack below. Photorealistic 35mm live-action VFX grain, no text, no watermark.

---

### SH18 (`28P`) — WS Side-Profile Master Axis: 90° Bloom Drops Newly Broken End Onto Towering Pipe Stack, Displacing Pipes (`Composite`, Static, 3s — Start + End)
- **Target Start:** `assets/keyframes/SH18_start.png`
- **Refs Start:** `LOC_02`, `SH16_start`, `CGI_03`, `CGI_01` *(Python VFX)*
- **Prompt (`SH18_start`):**
  > Horizontal 16:9 widescreen landscape grounded Indian cinema film still, eye-level 35mm wide side-profile shot locked on the exact `LOC_02` master axis, with the **towering 3m+ unstable steel pipe pyramid stack** (`CGI_03` — massive dark oxidized 25cm hollow steel pipes on weathered timber dunnage, with two loose pipes resting on the concrete floor at its base) looming high on **screen-right**, and **Raju (`CHAR_01`, zero PPE, sprawled on the concrete floor) and the full-PPE Hero Rigger (`CHAR_02`, crouched low beside him)** preserved in exact continuity from `SH16_start` on the central concrete walkway below. Having slewed to **~90° perpendicular to the screen** right as its second holding sling snapped (`SH17`), the massive 6-meter dark oxidized rectangular steel bloom (`CGI_01`) clears the Hero Rigger's yellow hard hat cleanly in foreshortened almost end-on 3D depth — its **free front end** huge in near-camera foreground (shallow-DOF softness) and its **newly broken back end** (severed right choker sling whipping loose) plunging straight **DOWNWARD** inches above the top tiers of the towering 3m+ pipe stack on screen-right! Warm amber sodium-vapor light cutting through hazy industrial dust, zero sparks, photorealistic 35mm film grain, no text, no watermark.

- **Target End:** `assets/keyframes/SH18_end.png`
- **Refs End:** `SH18_start`, `CGI_03`, `CGI_01` *(Python VFX)*
- **Prompt (`SH18_end`):**
  > Exact locked-camera continuation of `SH18_start` on the identical `LOC_02` wide side-profile axis (preserving Raju sprawled on the concrete floor and the full-PPE Hero Rigger crouched beside him below): violent moment of catastrophic steel-on-steel impact! The **newly broken back end** of the ~90°-oriented 6-meter rectangular steel bloom (`CGI_01`) has slammed brutally **DOWN** onto the upper-middle tiers of the towering 3m+ steel pipe pyramid stack (`CGI_03`) on **screen-right**, erupting with splintered timber dunnage blocks flying and a heavy billowing burst of reddish-brown and golden-amber rust dust and dark metallic grit flakes (**strictly NO white-gold friction sparks or fire**). The entire towering pipe stack jolts and buckles violently — multiple heavy 25cm hollow steel pipes on the upper and middle tiers are knocked loose and **displaced**, tipping and beginning to slide and roll off the stack toward the left concrete walkway. Photorealistic 35mm cinema grain, no text, no watermark.

---

### SH19 (`28Q`) — WS Side-Profile Master Axis: Freed Bloom Crashes Flat + Dust Wall Erupts (`Composite`, Static, 3s — Start + End)
- **Target Start:** `assets/keyframes/SH19_start.png`
- **Refs Start:** `SH18_end`, `LOC_02`, `SH14_start`, `SH14_end`, `CGI_01` *(Python VFX)*
- **Prompt (`SH19_start`):**
  > Exact locked-camera continuation of `SH18_end` on the identical `LOC_02` wide side-profile axis: now completely freed from both snapped slings (both broken frayed wire-rope tails whipping upward into the air), the massive 6-meter rectangular raw steel bloom (`CGI_01`) plunges flat through mid-air just ~1 meter above the open dusty concrete walkway right-of-center, about to slam down horizontally onto the concrete floor, while on **screen-right** the cratered, destabilized towering pipe stack continues shedding heavy loose 25cm steel pipes down the slope and across the concrete base. **PPE-DRIVEN ESCAPE CONTRAST:** Having spotted the collapsing pipe stack through his clear safety goggles and gripping the concrete in rugged steel-toe safety boots, the **full-PPE Hero Rigger (`CHAR_02`)** is already **sprinting clear toward safe screen-left** (away from the collapsing right pipe stack), kicking up floor dust behind his boots; meanwhile **zero-PPE Raju (`CHAR_01`, bare head, NO goggles, slippery brown Indian leather chappals)** lags behind on the center-left concrete walkway, still scrambling awkwardly off the floor directly in the path of the oncoming dust shockwave. Warm amber sodium-vapor light and swirling industrial haze, zero sparks, photorealistic 35mm cinema grain, no text, no watermark.

- **Target End:** `assets/keyframes/SH19_end.png`
- **Refs End:** `SH19_start`, `CGI_01` *(Python VFX)*
- **Prompt (`SH19_end`):**
  > Exact locked-camera continuation of `SH19_start` on the identical `LOC_02` wide side-profile axis: deafening **THUD (`ఢామ్`)**! Falling at ~90° perpendicular to the screen and **angled cleanly away from fallen Raju**, the massive 6-meter steel bloom (`CGI_01`) has slammed down with its **newly cut back end resting up on top of the disrupted right pipe stack** and its **free front end slammed heavy onto the foreground-right concrete floor** cleanly to the right of Raju's outstretched chappals (zero contact with Raju), blasting an enormous, dense, billowing golden-amber-lit wall and shockwave cloud of industrial grey-amber dust violently upward and outward **Right → Left** across the entire yard—half-swallowing the destabilized right pipe stack and **engulfing fallen zero-PPE Raju (`CHAR_01`) straight in the face** (blinding his unprotected eyes with no goggles so he will stagger blindly right into the collapsing pipes in `SH20`–`SH23`), while the **full-PPE Hero Rigger (`CHAR_02`)** has escaped clear all the way to **far screen-left** behind the safe left steel stacks, completely clear of the collapsing pipes. Visceral practical SFX dust-mortar realism, zero sparks, photorealistic 35mm cinema grain, no text, no watermark.

---

### SH20 (`28R`) — CU Frontal: Dust Cloud Blinds Raju's Unprotected Eyes (`Live-Action`, Static, 2s)
- **Target:** `assets/keyframes/SH20_start.png`
- **Refs:** `CHAR_01`, `LOC_03`
- **Prompt (`SH20_start`):**
  > Grounded Indian cinema film still, 16:9 widescreen, eye-level 50mm frontal close-up on Raju (`CHAR_01` — exact same 36-year-old South Indian man, zero PPE, bare head, NO goggles, dusty light slate-blue shirt coated with fresh grey plant grit) having just scrambled upright as a thick, dense billowing wave of golden-amber backlit industrial dust hits him straight in the face from screen-right. With no safety goggles, fine dust blasts directly into his unprotected eyes — he winces hard, squinting and blinking furiously in distress with one dusty hand raised halfway to wipe blindly at his stinging eyes, completely disoriented in the choking amber haze of `LOC_03`. Photorealistic 35mm film grain, raw gritty realism, no text, no watermark.

---

## Beat 4 — Blind Stumble, Rolling Pipe Slip, Pipe Avalanche & Silence (`SH21`–`SH26` | 9 Keyframes)

### SH21 (`28S`) — MS Blinded Raju POV: Heavy Defocus Staggering Right Toward Collapsing Stack (`Live-Action`, Unsteady Handheld, 3s)
- **Target:** `assets/keyframes/SH21_start.png`
- **Refs:** `CGI_03`, `SH12_start`, `SH10_end` *(Python VFX)*
- **Prompt (`SH21_start`):**
  > Grounded Indian cinema film still, 16:9 widescreen, 35mm unsteady eye-level subjective **Raju POV** looking blindly toward **screen-right** through thick choking golden-amber airborne warehouse dust inside `LOC_02`. Heavy optical defocus, watery tear-blurred lens diffusion, and blinding amber sodium-vapor glare distort the yard — through the blurry dust wall ahead on screen-right, the ominous dark towering silhouette of the **visibly disoriented, jackknifed 3m+ steel pipe stack (`CGI_03`)** looms indistinctly with the **fallen 3D rectangular steel bloom (`SH19_end` continuity)** resting diagonally with its newly cut upper end atop the disrupted pipe stack and its heavy lower end grounded on the concrete floor just right of two loose rolling floor pipes ahead on bottom-left. Slight tilted handheld stumble angle, photorealistic 35mm cinema lens blur and film grain, zero sparks, no text, no watermark.

---

### SH22 (`28T`) — ECU Floor-Level Profile: Raju's Chappal Steps Onto Rolling Steel Pipe (`Live-Action`, Static Ground Plate, 2s)
- **Target:** `assets/keyframes/SH22_start.png`
- **Refs:** `CHAR_01`, `CGI_03`
- **Prompt (`SH22_start`):**
  > Grounded Indian cinema film still, 16:9 widescreen, 85mm floor-level side-profile extreme close-up (camera resting directly on the soot-streaked dusty concrete floor). Raju's (`CHAR_01`) bare dusty right foot wearing his **worn dark-brown everyday Indian leather chappal / open slip-on slipper** (dark charcoal trouser cuff above ankle, bare heel and toes clearly visible, zero safety boot) plants squarely down on top of one loose, heavy cylindrical 25cm hollow dark weathered steel pipe (`CGI_03`) resting on the gritty concrete floor. The smooth dusty curved steel pipe instantly starts shooting forward across the concrete, kicking up fine grit as Raju's unprotected foot and ankle violently lose traction and begin twisting sideways out from under him. Harsh amber sodium-vapor floor glint, crisp 35mm realism, no text, no watermark.

---

### SH23 (`28U`) — WS Side-Profile Master Axis: Raju Slips Backward as Pipe Stack Begins Cascading (`Composite`, Static, 2s)
- **Target:** `assets/keyframes/SH23_start.png`
- **Refs:** `LOC_02`, `CHAR_01`, `CGI_03`
- **Prompt (`SH23_start`):**
  > Grounded Indian cinema film still, 16:9 widescreen, eye-level 35mm wide side-profile shot locked on the `LOC_02` master axis with the towering 3m+ steel pipe pyramid stack (`CGI_03`) dominating **screen-right** in heavy amber-lit airborne dust. In foreground center-left, Raju (`CHAR_01` — zero PPE, bare head, dusty slate-blue rolled-sleeve shirt, dark charcoal trousers, brown Indian chappals) slips violently off the loose rolling 25cm steel pipe underfoot — his feet flying out from under him as his body pitches backward mid-fall toward the concrete floor, arms flailing upward in sheer shock. Simultaneously directly behind/right of him, the towering unstable steel pipe stack (`CGI_03`) on **screen-right** breaks loose in earnest — heavy dark 25cm hollow steel pipes beginning to pour and cascade down the slope straight toward where Raju is falling. Photorealistic 35mm cinema grain, thick golden-amber dust haze, no text, no watermark.

---

### SH24 (`28V`) — WS Overhead Top-Down: Heavy Steel Pipes Rain Down Across Sprawled Raju (`Composite`, Static Top-Down Rig, 3s — Start + End)
- **Target Start:** `assets/keyframes/SH24_start.png`
- **Refs Start:** `CHAR_01`, `CGI_03`, `LOC_02`
- **Prompt (`SH24_start`):**
  > Grounded Indian cinema film still, 16:9 widescreen, 24mm **90-degree directly overhead top-down** bird's-eye shot looking straight down onto the soot-streaked dusty grey concrete floor of the steel plant yard (`LOC_02`). Sprawled flat on his back in the center of frame is Raju (`CHAR_01` — exact same 36-year-old South Indian man, zero PPE, bare head, dusty light slate-blue rolled-sleeve shirt, dark charcoal trousers, worn brown Indian leather chappals with one chappal half-slipped loose), arms thrown up defensively and face grimacing in terror. Entering rapidly from **screen-right** across the concrete floor are the first wave of heavy, weathered dark 25cm cylindrical steel pipes (`CGI_03`) rolling and tumbling straight toward Raju's legs and torso, kicking up sharp plumes of amber-lit dust. Harsh overhead amber sodium-vapor light casting dramatic hard shadows across the concrete, photorealistic 35mm film grain, no text, no watermark.

- **Target End:** `assets/keyframes/SH24_end.png`
- **Refs End:** `SH24_start`, `CHAR_01`, `CGI_03`
- **Prompt (`SH24_end`):**
  > Exact locked-camera continuation of `SH24_start` (identical 24mm 90-degree overhead top-down framing over the exact same soot-streaked concrete floor): two seconds later, an avalanche of 6 to 8 massive dark oxidized 25cm hollow cylindrical steel pipes (`CGI_03`) has rolled and crashed in from **screen-right** diagonally across Raju (`CHAR_01`), brutally striking and pinning his legs, lower torso, and one arm beneath heavy steel pipes in swirling golden-amber dust bursts. Raju's bare head and upper chest remain visible near center-left, head turned sideways grimacing in agonizing pain, trapped and immobilized under the heavy pipes. Grounded realistic cinema depiction (dust, grime, authentic weight — no gratuitous gore), photorealistic 35mm film grain, no text, no watermark.

---

### SH25 (`28W`) — CU Floor-Level Profile Beside Raju's Head: Rolling Pipe Strikes Bare Head (`Composite`, Static Ground Plate, 3s — Start + End)
- **Target Start:** `assets/keyframes/SH25_start.png`
- **Refs Start:** `CHAR_01`, `CGI_03`, `LOC_02`
- **Prompt (`SH25_start`):**
  > Grounded Indian cinema film still, 16:9 widescreen, 50mm **floor-level side-profile close-up** (camera resting directly on the gritty dusty concrete floor). On **screen-left**, trapped Raju (`CHAR_01` — exact same 36-year-old South Indian man, bare unprotected head with NO helmet, NO goggles, face dusty and sweat-streaked, dusty slate-blue shirt shoulder pinned down) lies flat against the concrete floor screaming in agonizing pain, eyes darting wide open toward **screen-right** in sudden dread. Entering cleanly along the open dusty concrete lane from **screen-right**, one heavy, dark weathered 25cm hollow cylindrical steel pipe (`CGI_03`, dark circular open end slightly angled, amber rim glint along its top) rolls rapidly straight toward Raju's bare unprotected head just two feet away. Intense golden-amber dusty haze, shallow depth of field, photorealistic 35mm cinema grain, no text, no watermark.

- **Target End:** `assets/keyframes/SH25_end.png`
- **Refs End:** `SH25_start`, `CHAR_01`, `CGI_03`
- **Prompt (`SH25_end`):**
  > Exact locked-camera continuation of `SH25_start` (identical 50mm floor-level close-up on the concrete floor): brutal moment of impact — the heavy dark weathered 25cm cylindrical steel pipe (`CGI_03`) from screen-right has rolled all the way in and struck squarely against the side of Raju's (`CHAR_01`) bare unprotected head on **screen-left** with a sharp burst of suspended golden-amber floor dust. Raju's eyes slam shut as his head jolts limp against the concrete floor losing consciousness (restrained, grounded Indian cinema realism — dust and bruise/scuff, zero graphic/gratuitous gore). Shallow depth of field, warm amber sodium-vapor rim light on the steel pipe, photorealistic 35mm film grain, no text, no watermark.

---

### SH26 (`28X`) — WS Overhead Top-Down: Total Silence, Settling Dust Over Unconscious Raju (`Live-Action`, Locked-Off Top-Down, 4s — Start + End)
- **Target Start:** `assets/keyframes/SH26_start.png`
- **Refs Start:** `SH24_end`, `CHAR_01`, `CGI_03`
- **Prompt (`SH26_start`):**
  > Exact locked-camera continuation of `SH24_end` (identical 24mm 90-degree overhead top-down rig looking straight down onto the soot-streaked concrete floor): sudden eerie stillness after the catastrophe. Scattered across the concrete floor, heavy dark weathered 25cm cylindrical steel pipes (`CGI_03`) lie tumbled and settled across Raju's (`CHAR_01`, zero PPE, dusty slate-blue shirt, charcoal trousers, brown Indian chappals with one chappal lying loose nearby) legs and torso, with one final steel pipe now resting stopped directly beside his bare head. Raju lies completely motionless, limp, and unconscious on the concrete floor as a dense cloud of golden-amber backlit industrial dust hangs thick in the air above him. Somber, haunting Indian cinema framing, photorealistic 35mm film grain, no text, no watermark.

- **Target End:** `assets/keyframes/SH26_end.png`
- **Refs End:** `SH26_start`, `CHAR_01`
- **Prompt (`SH26_end`):**
  > Exact locked-camera continuation of `SH26_start` (identical 24mm 90-degree overhead top-down shot, zero movement in Raju or pipes): four silent seconds later, the thick airborne dust cloud has softly drifted down and settled, clearing the air slightly to reveal the stark, heartbreaking stillness — Raju (`CHAR_01`, bare head, dusty slate-blue shirt, zero PPE) lying utterly motionless and unconscious pinned beneath the dark heavy steel pipes on the soot-streaked concrete floor under quiet harsh amber sodium-vapor light, holding the devastating final image cleanly for the Smash Cut to Scene 29 (Hospital Ward). Photorealistic 35mm cinema grain, no text, no watermark.
