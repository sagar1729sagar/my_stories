# SAFETY — Stage 4: Image-to-Video (I2V) Motion Prompts (Scene 28)

**Project:** SAFETY (తెలుగు షార్ట్ ఫిల్మ్) — Scene 28 (`INT. STEEL PLANT - BLOOM UNLOADING YARD - CONTINUOUS`)  
**Stage:** Stage 4 — Image-to-Video Motion Prompts *(For Review & Approval)*  
**Target Output:** `16:9` HD (`1920×1080`, `24fps` delivery; clips saved as `assets/clips/SH01.mp4` … `SH26.mp4`)  
**Total Shots:** 26 (`SH01`–`SH26`) | **Target Runtime:** ~72 seconds  
**Recommended I2V Platforms:** **Kling 2.x / Veo 3 / Runway Gen-4 / Luma Ray 2** *(use a platform supporting **Start + End Frame Interpolation** for the 10 marked paired shots)*  

---

## Global I2V Motion Rules & Negative Guardrails

### Motion & Physics Continuity Rules
1. **Physically Achievable Real-World Rigs Only:** Never let the I2V model drift into floating drone orbits or rubbery camera warps. Locked tripod shots stay rock-steady; handheld beats (`SH14`, `SH21`) use authentic operator shake.
2. **Speed Ramping Discipline:**
   - `SH01`–`SH10`: Normal real-time industrial cadence (`24fps` feel).
   - `SH11`–`SH12`: **120fps Extreme Slow Motion** — suspended dust motes, heavy glacial steel momentum, ominous dread.
   - `SH13`: Tight real-time reaction beat.
   - `SH14`: **Violent Real-Time Handheld Snap-Back** — abrupt shift out of slow-mo into raw kinetic urgency.
   - `SH15`–`SH26`: Brutal real-time chaos → ending on **dead-still silence** (`SH26`).
3. **Locked Visual Continuity Reminders:**
   - **Single Hero Rigger (`CHAR_02`)** only, standing on the **right edge of the central walkway** (full PPE). Never spawn extra background workers.
   - **Raju (`CHAR_01`)** strictly **ZERO PPE** — bare head, unprotected eyes, dusty light slate-blue rolled-sleeve shirt, dark charcoal trousers, **worn brown Indian leather chappals**.
   - **Rust-Dust-Only Sling Snaps (`SH10`, `SH18`):** Strictly **NO white-gold sparks or fireballs** — realistic dark steel cable rupture and reddish-brown/golden-amber rust dust bursts only.
4. **Universal I2V Negative Prompt *(paste into platform negative field if supported)*:**
   > `floating drone camera, morphing faces, extra people appearing, safety helmet appearing on Raju, closed boots replacing chappals, white sparks, fire, explosion flames, cartoon physics, rubbery bending steel, slow-mo on real-time shots, text, watermark, frame border`

---

## Master I2V Shot & Readiness Table (`SH01` – `SH26`)

| Shot # | Script | I2V Mode | Input Keyframe(s) (`assets/keyframes/`) | Duration | Camera Rig & Speed | Keyframe Status | Target Clip (`assets/clips/`) |
|---|---|---|---|---|---|---|---|
| **SH01** | `28A` | `Start-Only` | `SH01_start.png` | 4s | Static Tripod (High Gantry) · Real-time | ☑ **Ready Now** | `SH01.mp4` |
| **SH02** | `28B` | `Start-Only` | `SH02_start.png` | 4s | Slow Pan L→R (Fluid Head) · Real-time | ☑ **Ready Now** | `SH02.mp4` |
| **SH03** | `28C` | `Start-Only` | `SH03_start.png` | 3s | Static Tripod · Real-time | ☑ **Ready Now** | `SH03.mp4` |
| **SH04** | `28D` | `Start-Only` | `SH04_start.png` | 3s | Slow Tilt Up (Tripod) · Real-time | ☑ **Ready Now** | `SH04.mp4` |
| **SH05** | `28E` | `Start-Only` | `SH05_start.png` | 4s | Smooth Forward Follow (Steadicam) · Real-time | ☑ **Ready Now** | `SH05.mp4` |
| **SH06** | `28F-1` | `Start-Only` | `SH06_start.png` | 2s | Static Tripod (Insert) · Real-time | ☑ **Ready Now** | `SH06.mp4` |
| **SH07** | `28F-2` | `Start-Only` | `SH07_start.png` | 2s | Static Tripod (Insert) · Real-time | ☑ **Ready Now** | `SH07.mp4` |
| **SH08** | `28F-3` | `Start-Only` | `SH08_start.png` | 2s | Static Ground Plate (Insert) · Real-time | ☑ **Ready Now** | `SH08.mp4` |
| **SH09** | `28G` | `Start-Only` | `SH09_start.png` | 3s | Static Low Tripod · Real-time | ☑ **Ready Now** | `SH09.mp4` |
| **SH10** | `28H` | **`Start + End`** | `SH10_start.png` → `SH10_end.png` | 2s | Static Macro Tripod · Real-time **SNAP** | ☑ **Ready Now** | `SH10.mp4` |
| **SH11** | `28I` | **`Start + End`** | `SH11_start.png` → `SH11_end.png` | 4s | Static Tripod · **120fps Slow-Mo** | ☑ **Ready Now** | `SH11.mp4` |
| **SH12** | `28J` | **`Start + End`** | `SH12_start.png` → `SH12_end.png` | 3s | Static Low POV · **120fps Slow-Mo** | ☑ **Ready Now** | `SH12.mp4` |
| **SH13** | `28K` | `Start-Only` | `SH13_start.png` | 2s | Static Tripod · Real-time | ☑ **Ready Now** | `SH13.mp4` |
| **SH14** | `28L` | **`Start + End`** | `SH14_start.png` → `SH14_end.png` | 3s | **Handheld Jolt · Real-Time Snap-Back** | ☑ **Ready Now** | `SH14.mp4` |
| **SH15** | `28M` | `Start-Only` | `SH15_start.png` | 2s | Static Tripod · Real-time | ☑ **Ready Now** | `SH15.mp4` |
| **SH16** | `28N` | `Start-Only` | `SH16_start.png` | 2s | Static Ground Plate · Real-time | ☑ **Ready Now** | `SH16.mp4` |
| **SH17** | `28O` | **`Start + End`** | `SH17_start.png` → `SH17_end.png` | 2s | Static Macro Tripod · Real-time **2nd SNAP (60° Hook)** | ☑ **Ready Now** | `SH17.mp4` |
| **SH18** | `28P` | **`Start + End`** | `SH18_start.png` → `SH18_end.png` | 3s | Static Tripod · Real-time **90° Bloom Drop Impact** | ☑ **Ready Now** | `SH18.mp4` |
| **SH19** | `28Q` | **`Start + End`** | `SH19_start.png` → `SH19_end.png` | 3s | Static Tripod · Real-time **THUD** | ☑ **Ready Now** | `SH19.mp4` |
| **SH20** | `28R` | `Start-Only` | `SH20_start.png` | 2s | Static Tripod · Real-time | ☑ **Ready Now** | `SH20.mp4` |
| **SH21** | `28S` | `Start-Only` | `SH21_start.png` | 3s | Unsteady Stumbling Handheld POV · Real-time | ☑ **Ready Now** | `SH21.mp4` |
| **SH22** | `28T` | `Start-Only` | `SH22_start.png` | 2s | Static Ground Plate · Real-time | ☑ **Ready Now** | `SH22.mp4` |
| **SH23** | `28U` | `Start-Only` | `SH23_start.png` | 2s | Static Tripod · Real-time | ☑ **Ready Now** | `SH23.mp4` |
| **SH24** | `28V` | **`Start + End`** | `SH24_start.png` → `SH24_end.png` | 3s | Static Top-Down Rig · Real-time | ☑ **Ready Now** | `SH24.mp4` |
| **SH25** | `28W` | **`Start + End`** | `SH25_start.png` → `SH25_end.png` | 3s | Static Ground Plate · Real-time | ☑ **Ready Now** | `SH25.mp4` |
| **SH26** | `28X` | **`Start + End`** | `SH26_start.png` → `SH26_end.png` | 4s | Locked-Off Top-Down Rig · **Total Stillness** | ☑ **Ready Now** | `SH26.mp4` |

---

## Beat 1 — Establishing Yard, Full-PPE Hero Rigger & Raju's Zero-PPE Entrance (`SH01`–`SH09` — ALL READY NOW)

### SH01 (`28A`) — High-Angle Gantry Establishing (`Start-Only` · 4s)
- **Input:** `assets/keyframes/SH01_start.png`
- **Motion Prompt:**
  > Locked-off static camera on a high overhead steel gantry tripod, zero camera movement. Inside the dusty amber-lit steel warehouse, the heavy overhead gantry crane slowly and steadily traverses slightly rightward carrying the massive horizontal dual-slung steel bloom above the parked green flatbed truck. On the right edge of the central walkway, the lone full-PPE rigger gently motions upward with his gloved hand guiding the crane. Fine airborne industrial dust motes drift slowly through warm amber sodium-vapor light shafts. Grounded realistic industrial weight, 35mm film grain.

### SH02 (`28B`) — Compressed Profile on Cranes Unloading Flatbed (`Start-Only` · 4s)
- **Input:** `assets/keyframes/SH02_start.png`
- **Motion Prompt:**
  > Smooth, steady, slow fluid-head tripod pan from left to right following the overhead gantry crane as it hoists and glides the massive 6-meter horizontal steel bloom steadily off the flatbed truck toward the central bay on its two taut wire-rope slings. Hanging steel crane chains sway subtly in the background; the single full-PPE rigger on the right edge of the walkway tracks the heavy load upward with steady hand signals. Heavy mechanical industrial realism, drifting amber dust haze, 35mm cinema grain.

### SH03 (`28C`) — Full-PPE Hero Rigger Hand-Signaling Crane (`Start-Only` · 3s)
- **Input:** `assets/keyframes/SH03_start.png`
- **Motion Prompt:**
  > Locked-off static 50mm tripod shot, zero camera movement. The full-PPE Hero Rigger standing on the right edge of the concrete walkway keeps his head tilted up-left watching the overhead crane, smoothly raising and rotating his gloved hand in a disciplined crane-hoist hand signal while the suspended dual-slung steel bloom moves slowly across the upper-left background. Realistic slight chest breathing and subtle helmet rim-light glint through drifting amber warehouse dust, 35mm film grain.

### SH04 (`28D`) — Low Angle Beneath Dual-Slung Steel Bloom (`Start-Only` · 3s)
- **Input:** `assets/keyframes/SH04_start.png`
- **Motion Prompt:**
  > Slow, deliberate tripod tilt upward from beneath the massive suspended 6-meter solid rectangular steel bloom. The heavy raw steel bloom glides slowly rightward overhead, its two thick braided wire-rope slings pulled fiercely taut in an inverted V up to the weathered yellow-and-black crane hook block with tiny creaking micro-vibrations under immense multi-ton weight. Dusty amber sodium-vapor high-bay lights flare softly behind the dark steel silhouette, 35mm cinema realism.

### SH05 (`28E`) — Rear Follow: Raju Walking Casually Toward Overhead Bloom (`Start-Only` · 4s)
- **Input:** `assets/keyframes/SH05_start.png`
- **Motion Prompt:**
  > Smooth, steady eye-level Steadicam tracking shot moving forward behind Raju at his exact relaxed walking pace as he strolls casually down the center of the dusty concrete walkway away from camera toward the high overhead suspended steel bloom. Natural unhurried walking gait with relaxed arm swing, bare unprotected head, and worn brown Indian chappals stepping casually across the concrete floor. High overhead, the massive dual-slung steel bloom glides slowly rightward across the upper frame while the single full-PPE rigger on the right walkway edge signals upward. Gritty 35mm Indian cinema realism, drifting amber dust.

### SH06 (`28F-1`) — Insert 1: Raju's Bare Head — No Helmet (`Start-Only` · 2s)
- **Input:** `assets/keyframes/SH06_start.png`
- **Motion Prompt:**
  > Tight locked-off 85mm close-up tracking gently with Raju's natural walking bob. His bare, unprotected head (no helmet) bobs rhythmically forward in casual stride as warm overhead amber sodium-vapor light sweeps softly across his short black hair against the out-of-focus dusty steel warehouse background. Subtle floating dust motes, natural 35mm film grain.

### SH07 (`28F-2`) — Insert 2: Raju's Unprotected Eyes — No Goggles (`Start-Only` · 2s)
- **Input:** `assets/keyframes/SH07_start.png`
- **Motion Prompt:**
  > Tight locked-off 85mm extreme close-up on Raju's bare, unprotected dark brown eyes (no goggles). He blinks once calmly and looks relaxed straight ahead while walking, warm amber industrial light shimmering softly in his eyes as fine backlit dust particles drift visibly through the air inches in front of his unprotected eyes. Natural subtle facial motion, 35mm film grain.

### SH08 (`28F-3`) — Insert 3: Raju's Indian Chappals — No Safety Boots (`Start-Only` · 2s)
- **Input:** `assets/keyframes/SH08_start.png`
- **Motion Prompt:**
  > Locked-off 50mm floor-level static ground-plate shot. Raju's bare dusty feet in worn brown Indian leather chappals step casually forward left-then-right across the gritty soot-streaked concrete floor, kicking up tiny puffs of fine grey industrial dust around his bare heels and toes. Natural unhurried stride, amber concrete sheen, 35mm cinema grain.

### SH09 (`28G`) — Low Angle Behind Raju: Bloom Gliding Overhead (`Start-Only` · 3s)
- **Input:** `assets/keyframes/SH09_start.png`
- **Motion Prompt:**
  > Locked-off static low-angle 28mm tripod shot from behind Raju. Raju walks calmly forward away from camera down the center walkway completely oblivious, bare head centered in the lower frame. High above him across the upper frame beneath the yellow gantry crane bridge, the massive 6-meter rectangular steel bloom suspended on its two taut wire-rope slings glides slowly and ominously from left to right directly over his bare head. Heavy industrial tension, drifting amber dust haze, 35mm film grain.

---

## Beat 2 — First Sling Snap, 120fps Pendulum Dread & Hero Rigger Rescue (`SH10`–`SH16`)

### SH10 (`28H`) — Macro 1st Wire-Rope Sling Snap (`Start + End` · 2s — READY NOW)
- **Inputs:** `assets/keyframes/SH10_start.png` → `assets/keyframes/SH10_end.png`
- **Motion Prompt:**
  > Locked-off 100mm macro static tripod shot, zero camera drift. Under crushing tensile strain, the peeling outer woven steel strands ~10 cm below the left crimped ferrule rapidly rip open for half a second, then the LEFT braided steel wire-rope sling VIOLENTLY SNAPS COMPLETELY APART in an instant whip-recoil, blasting a dense gritty puff of reddish-brown and golden-amber rust dust and falling dark rust flakes while the right wire-rope sling jerks violently taut. Strictly NO white-gold sparks or fire — pure dark steel rupture and rust dust only, raw 35mm realism.

### SH11 (`28I`) — 120fps Slow-Mo Pendulum Swing Toward Raju (`Start + End` · 4s — READY NOW)
- **Inputs:** `assets/keyframes/SH11_start.png` → `assets/keyframes/SH11_end.png`
- **Motion Prompt:**
  > Locked-off 35mm static tripod shot in **crisp 120fps extreme slow motion**. High overhead, the snapped left wire-rope sling whips slowly upward in a billowing cloud of drifting reddish-brown rust dust while the massive 6-meter steel bloom — hanging solely from its single remaining taut right wire-rope sling — pitches steeply downward and swings glacially Left → Right with a ~30-degree horizontal yaw twist while its held right end remains high (~2–3m above eye level). Below on the central walkway, Raju freezes in slow motion leaning slightly back as his head cranes steeply upward toward the descending bloom; on the inner right edge of the walkway beside the pipe stack, the single full-PPE Hero Rigger shifts urgently into a crouched sprint stance facing left. Heavy, terrifying slow-motion steel momentum, zero sparks, 35mm film grain.

### SH12 (`28J`) — 120fps Slow-Mo Raju POV: Bloom Plunging Straight at Lens (`Start + End` · 3s — READY NOW)
- **Inputs:** `assets/keyframes/SH12_start.png` → `assets/keyframes/SH12_end.png`
- **Motion Prompt:**
  > Locked-off 24mm low-angle subjective Raju POV in **crisp 120fps extreme slow motion**. Directly overhead, the massive scarred dark rectangular steel bloom — hanging by only one taut wire-rope sling at its far upper-right end with the single frayed snapped free end of the broken left choker sling trailing dark reddish-brown rust dust off its plunging front nose — accelerates smoothly and terrifyingly straight toward the camera lens, growing enormous until its rough square-cut raw steel face looms gigantic mere feet from the lens. Suspended amber dust motes, strictly zero sparks, visceral life-or-death dread, 35mm film grain.

### SH13 (`28K`) — Hero Rigger Spots Danger & Braces to Sprint (`Start-Only` · 2s)
- **Input:** `assets/keyframes/SH13_start.png`
- **Motion Prompt:**
  > Locked-off 85mm close-up in crisp real-time speed. Raw panic flashes across the full-PPE Hero Rigger's eyes behind his clear safety goggles as he looks sharply screen-left, shouts a loud urgent warning with mouth wide open, and explosively lunges his shoulders and torso forward toward screen-left breaking into a sprint out of frame. Realistic gritty urgency, warm amber rim light on yellow helmet, 35mm film grain.

### SH14 (`28L`) — Real-Time Handheld Rescue Tackle (`Start + End` · 3s)
- **Inputs:** `assets/keyframes/SH14_start.png` → `assets/keyframes/SH14_end.png`
- **Motion Prompt:**
  > Abrupt snap back to **frantic real-time speed with raw handheld camera jolt and whip-follow**. Bursting explosively in from screen-right, the full-PPE Hero Rigger tackles frozen Raju around the torso and violently yanks him clear toward screen-left and downward toward the dusty concrete floor, both bodies tumbling off-balance in a sudden burst of kicked-up floor dust as the center-right kill zone clears a split second in time. Authentic gritty stunt momentum, slight motion blur, 35mm Indian cinema realism.

### SH15 (`28M`) — Hair's-Breadth Near Miss Past Raju's Bare Head (`Start-Only` · 2s)
- **Input:** `assets/keyframes/SH15_start.png`
- **Motion Prompt:**
  > Locked-off 50mm tight profile tripod shot in fast real time. As Raju ducks violently downward toward lower-left with eyes squeezed shut in terror, the massive multi-ton dark rectangular steel bloom whips furiously left-to-right across the immediate foreground lane mere inches past his bare unprotected skull, dragging a violent shock-trail of golden-amber warehouse dust right past his hair. Hair-raising speed and heavy steel motion blur, 35mm film grain.

### SH16 (`28N`) — Raju Hits Concrete Floor Hard (`Start-Only` · 2s)
- **Input:** `assets/keyframes/SH16_start.png`
- **Motion Prompt:**
  > Locked-off 35mm floor-level ground-plate shot in brutal real time. Raju slams hard onto the soot-streaked concrete floor, skidding forward toward camera on his side and elbows as his palms scrape concrete to break the slide, hair disheveled and dusty slate-blue shirt kicking up a sharp low puff of grey concrete dust across the foreground. Gritty physical stunt impact, 35mm cinema grain.

---

## Beat 3 — Second Sling Snap (60° Slewed Hook), 90° Bloom Drop Onto Pipe Stack & Blinding Dust Cloud (`SH17`–`SH20`)

### SH17 (`28O`) — Macro 2nd Remaining Wire-Rope Sling Snaps on 60° Slewed Hook (`Start + End` · 2s)
- **Inputs:** `assets/keyframes/SH17_start.png` → `assets/keyframes/SH17_end.png`
- **Motion Prompt:**
  > Locked-off 100mm macro tripod shot matching `SH10` in crisp real time. With the yellow-and-black hook block canted ~60° right and the forged steel hook swiveled ~60° from the slewed bloom (severed left stub hanging dead-vertical under gravity), the last remaining RIGHT braided steel wire-rope sling strains taut, outer steel strands tear open ~10 cm below the crimped ferrule, and the RIGHT sling SNAPS COMPLETELY APART in a violent whip-recoil and dense billowing cloud of dark reddish-brown rust dust and metal flakes. Strictly NO white-gold sparks or fire — pure gritty steel rupture and rust dust, 35mm film grain.

### SH18 (`28P`) — 90° Bloom Drops Newly Broken End Onto Pipe Stack, Displacing Pipes (`Start + End` · 3s)
- **Inputs:** `assets/keyframes/SH18_start.png` → `assets/keyframes/SH18_end.png`
- **Motion Prompt:**
  > Locked-off 35mm wide profile tripod shot in heavy real time. Rotated ~90° perpendicular to the screen with its free front end towering near camera foreground and its newly broken back end directly over the towering 3-meter-plus steel pipe pyramid stack on screen-right, the freed 6-meter steel bloom drops violently straight down onto the pipe stack. Brutal steel-on-steel impact snaps wooden timber dunnage spacers, blasts dense clouds of reddish-brown rust dust into the amber air (**strictly NO white-gold sparks**), and jolts the entire towering stack so heavy 25cm hollow steel pipes on the upper tiers are displaced and begin rolling off toward the left walkway. Heavy physical weight, 35mm film grain.

### SH19 (`28Q`) — Freed Bloom Crashes Flat + Blinding Dust Wall (`Start + End` · 3s)
- **Inputs:** `assets/keyframes/SH19_start.png` → `assets/keyframes/SH19_end.png`
- **Motion Prompt:**
  > Locked-off 35mm wide profile tripod shot in heavy real time (with a slight grounded floor-vibration camera shudder at impact). Completely freed from both snapped slings, the massive 6-meter steel bloom drops heavily straight down and slams flat onto the concrete floor right-of-center with seismic weight, instantly erupting a massive, dense billowing wall and shockwave cloud of golden-amber-lit grey industrial dust surging explosively upward and leftward across the entire yard while loose pipes continue tumbling off the towering right stack. On screen-left, the full-PPE Hero Rigger (protected by safety goggles and steel-toe boots) sprints all the way clear to safe far screen-left away from the collapsing pipes; left behind in center-left in slippery chappals and with no goggles, zero-PPE Raju scrambles up just as the blinding dust wall slams straight into his unprotected face. Practical SFX dust-mortar realism, zero sparks, 35mm film grain.

### SH20 (`28R`) — Dust Cloud Blinds Raju's Unprotected Eyes (`Start-Only` · 2s)
- **Input:** `assets/keyframes/SH20_start.png`
- **Motion Prompt:**
  > Locked-off 50mm frontal close-up tripod shot in real time. Just as Raju scrambles upright in the dusty yard, a thick blinding wall of golden-amber industrial dust washes straight across his bare face from screen-right. With no goggles, dust hits his unprotected eyes — he winces tightly, blinks furiously in stinging distress, coughs, and raises one dusty hand wiping blindly across his eyes, completely disoriented. Authentic eye-safe practical dust realism, 35mm film grain.

---

## Beat 4 — Blind Stumble, Rolling Pipe Slip, Pipe Avalanche & Silence (`SH21`–`SH26`)

### SH21 (`28S`) — Blinded Raju POV Staggering Right Toward Disoriented Stack & Fallen Bloom (`Start-Only` · 3s)
- **Input:** `assets/keyframes/SH21_start.png`
- **Motion Prompt:**
  > Unsteady, disoriented eye-level handheld subjective Raju POV stumbling clumsily forward toward screen-right through a choking, heavily defocused golden-amber cloud of airborne dust. Heavy watery lens blur, shaky uneven footsteps, and blinding amber sodium-vapor glare distort the disoriented, jackknifed steel pipe stack, the massive fallen rectangular steel bloom resting diagonally from the top of the stack down onto the floor, and two loose dark cylindrical floor pipes growing closer ahead on bottom-left. Visceral disorientation, zero sparks, 35mm film grain.

### SH22 (`28T`) — Raju's Chappal Steps Onto Rolling Steel Pipe (`Start-Only` · 2s)
- **Input:** `assets/keyframes/SH22_start.png`
- **Motion Prompt:**
  > Locked-off 85mm floor-level static ground-plate shot in sharp real time. Raju's bare dusty foot in his worn dark-brown Indian leather chappal plants down squarely onto the curved top of a loose heavy 25cm cylindrical steel pipe on the concrete floor; the smooth dusty steel pipe instantly shoots forward across the gritty concrete while Raju's unprotected foot and ankle slip violently sideways out from under him in a puff of floor grit. Crisp realistic physics, zero sparks, 35mm film grain.

### SH23 (`28U`) — Raju Slips Backward as Pipe Stack Cascades (`Start-Only` · 2s)
- **Input:** `assets/keyframes/SH23_start.png`
- **Motion Prompt:**
  > Locked-off 35mm wide profile tripod shot in brutal real time through thick amber-lit dust. On far screen-left, the full-PPE Hero Rigger stays safely clear behind the low left steel stacks. In foreground center-left, zero-PPE Raju's feet fly out from under him off the rolling 25cm steel pipe as his body pitches violently backward toward the concrete floor, arms flailing upward in shock. Simultaneously on screen-right behind the resting fallen steel bloom, the disrupted 3m+ steel pipe stack breaks loose and heavy dark 25cm hollow steel pipes cascade and pour down the slope straight toward his falling body. Heavy realistic weight and dust, zero sparks, 35mm film grain.

### SH24 (`28V`) — Overhead Top-Down: Steel Pipes Crash Across Raju (`Start + End` · 3s)
- **Inputs:** `assets/keyframes/SH24_start.png` → `assets/keyframes/SH24_end.png`
- **Motion Prompt:**
  > Locked-off 24mm 90-degree directly overhead top-down static rig in brutal real time. Across the soot-streaked concrete floor, an avalanche of heavy dark 25cm cylindrical steel pipes rolls and crashes rapidly in from screen-right directly across sprawled zero-PPE Raju, pinning his upper/left forearm and hand, crushing across his lower/right leg, and striking against his bare unprotected head in sharp bursts of golden-amber floor dust while his free lower right arm clutches his chest and his face grimaces tightly in agonizing pain. Grounded realistic Indian cinema depiction without gratuitous gore, zero sparks, 35mm film grain.

### SH25 (`28W`) — Floor-Level Profile: Rolling Pipe Strikes Raju's Bare Head (`Start + End` · 3s)
- **Inputs:** `assets/keyframes/SH25_start.png` → `assets/keyframes/SH25_end.png`
- **Motion Prompt:**
  > Locked-off 50mm floor-level static ground-plate shot in real time. Trapped strictly **flat on his back** on the concrete floor on screen-left (chest and chin facing upward, ear resting low on the concrete — body stays pinned flat on his back without turning over), Raju screams in pain and dread as a single heavy dark 25cm hollow cylindrical steel pipe rolls sideways rapidly along the dusty concrete floor from screen-right and strikes squarely against his bare unprotected head in a sharp burst of golden-amber floor dust; Raju's eyes immediately slam shut and his jaw goes slack losing consciousness. Restrained, grounded Indian cinema realism without graphic gore, zero sparks, 35mm film grain.

### SH26 (`28X`) — Locked-Off Overhead Top-Down: Total Silence & Settling Dust (`Start + End` · 4s)
- **Inputs:** `assets/keyframes/SH26_start.png` → `assets/keyframes/SH26_end.png`
- **Motion Prompt:**
  > Strictly locked-off 24mm 90-degree overhead top-down static camera, **zero camera movement, zero movement in unconscious Raju (eyes shut, free right arm limp on floor, left arm & right leg pinned) or any of the heavy steel pipes**. Total eerie stillness across four quiet seconds: only the dense cloud of golden-amber backlit industrial dust drifts slowly downward and settles completely onto the gritty concrete floor, revealing the stark, heartbreaking final image cleanly for a sharp Smash Cut to Scene 29 (Hospital Ward). Somber, haunting 35mm Indian cinema realism.

---

## Stage 4 → Stage 5 Handoff Checklist
- [x] Complete all Stage 3 keyframes (`SH01_start.png` – `SH26_end.png`, **`36 / 36` Approved & Locked!**)
- [ ] User reviews & approves `prompts/motion.md` (Stage 4 sign-off)
- [ ] Generate I2V video clips for all 26 shots (`SH01.mp4` – `SH26.mp4`) using Veo / Kling / Runway / Luma and place in `preViz/assets/clips/` *(or build an instant **Keyframe Storyboard Animatic v0** right now with FFmpeg + scratch SFX!)*
- [ ] Proceed to **Stage 5** — scratch SFX audio + FFmpeg assembly (`output/animatic_v1.mp4` & `output/animatic_v1_crew_burnin.mp4`)
