# Google Flow (`Gemini Omni`) Production Guide — Scene 28 (`SH01`–`SH26`)

Use **Google Flow (`Gemini Omni`)** to generate all 26 clips (`SH01.mp4`–`SH26.mp4`) directly from our 36 locked keyframes.

---

## Step-by-Step Setup in Google Flow (Do Once Per Session)

1. **Keyframes Ready Locally:** All 36 locked PNGs are already in:  
   `D:\my_stories\safety_short_film_telugu\preViz\assets\keyframes\`
2. **Open Google Flow:** Go to [labs.google/fx/tools/flow](https://labs.google/fx/tools/flow) and create a project named **`SAFETY_Scene28`**.
3. **Switch to Video Frames Mode:** In the bottom prompt box, click the model/mode selector and switch to **`Video` → `Frames`**.
4. **Recommended Settings (`Gemini Omni`):**
   - **Aspect Ratio:** `16:9` (Landscape)
   - **Model:** Start with **`Omni Flash`** *(or the fastest/standard Omni video variant available — saves credits while keeping strong realism)*. Only upgrade to a higher-tier Omni quality option on complex hero shots (`SH11`, `SH14`, `SH18`, `SH24`, `SH25`) if needed.
   - **Duration / Length:** If Omni allows picking clip duration, choose the **shortest length that covers the shot's trim target** (e.g., **`4s`–`5s`** for Beat 1, **`3s`–`4s`** for tight `Start + End` shots). Shorter lengths save credits and keep `Start → End` interpolation much tighter. If duration is fixed, don't worry — I will trim and speed-ramp every clip in Stage 5 to our exact `2s`–`4s` rhythm.
   - **Outputs per run:** `1` *(keeps credit burn low)*.
   - **Native Audio:** Every prompt below includes an **`Audio:`** line tailored for Omni's synchronized native audio (no music, no dialogue).
5. **Upload & Save Naming Rule:**
   - For **`Start-Only` (16 shots):** Drag ONLY `SH##_start.png` into **`+ Add start frame`** *(leave End Frame empty)*.
   - For **`Start + End` (10 shots):** Drag `SH##_start.png` into **`+ Add start frame`** AND `SH##_end.png` into **`+ Add end frame`**.
   - Download the best take and save it strictly as **`SH01.mp4` … `SH26.mp4`** inside:  
     `D:\my_stories\safety_short_film_telugu\preViz\assets\clips\`
6. **Smart Testing Rhythm:**
   - Run a **2-shot test (`SH01` + `SH05`)** first to verify Omni's motion style & credit burn, then finish **Beat 1 (`SH01`–`SH09`)** and tell me so I can stitch a hybrid preview before you spend credits on Beats 2–4.
7. **Omni Conversational Fix Tip (Save Credits!):**
   - If a clip is 90% right except one small glitch, use Flow's **conversational edit** instead of starting from scratch:
     - *Helmet/boots glitch:* `"Keep everything identical, but remove any helmet/goggles from Raju and ensure he wears bare-footed brown Indian leather chappals."`
     - *Extra workers glitch:* `"Keep the exact motion, but remove all extra background workers so only the single full-PPE rigger on the right walkway edge remains."`
     - *Sparks glitch (`SH10`/`SH17`/`SH18`):* `"Remove all bright white/gold sparks and fire; replace them with dark reddish-brown rust dust only."`
     - *Camera drift glitch:* `"Keep the camera strictly locked-off on a static tripod with zero floating camera drift."`

---

## Beat 1 — Establishing Yard, Full-PPE Hero Rigger & Raju's Zero-PPE Entrance (`SH01`–`SH09`)
*(All 9 Beat 1 shots are **Start Frame ONLY** — leave End Frame empty!)*

### `SH01` (`28A`) — Save as `SH01.mp4` *(Trim target: 4s)*
- **Start Frame:** `SH01_start.png` | **End Frame:** *(none)*
```text
Locked-off static high-angle camera on an overhead steel gantry tripod, zero camera movement. Inside the dusty amber-lit Indian steel warehouse, the heavy overhead gantry crane slowly and steadily traverses slightly rightward carrying the massive horizontal dual-slung steel bloom above the parked green flatbed truck. On the right edge of the central walkway, the lone full-PPE rigger gently motions upward with his gloved hand guiding the crane. Fine industrial dust motes drift slowly through warm sodium-vapor light shafts. Grounded realistic industrial weight, 35mm film grain. Audio: deep steel-plant ambient drone and faint distant crane hum, no music, no dialogue.
```

### `SH02` (`28B`) — Save as `SH02.mp4` *(Trim target: 4s)*
- **Start Frame:** `SH02_start.png` | **End Frame:** *(none)*
```text
Smooth, steady, slow fluid-head tripod pan from left to right following the overhead gantry crane as it hoists and glides the massive 6-meter horizontal steel bloom steadily off the flatbed truck toward the central bay on its two taut wire-rope slings. Hanging steel crane chains sway subtly in the background; the single full-PPE rigger on the right edge of the walkway tracks the heavy load upward with steady hand signals. Heavy mechanical industrial realism, drifting amber dust haze, 35mm cinema grain. Audio: steady electric overhead crane motor whine and low factory rumble, no music, no dialogue.
```

### `SH03` (`28C`) — Save as `SH03.mp4` *(Trim target: 3s)*
- **Start Frame:** `SH03_start.png` | **End Frame:** *(none)*
```text
Locked-off static 50mm tripod shot, zero camera movement. The single full-PPE Hero Rigger standing on the right edge of the concrete walkway keeps his head tilted up-left watching the overhead crane, smoothly raising and rotating his gloved hand in a disciplined crane-hoist hand signal while the suspended dual-slung steel bloom moves slowly across the upper-left background. Realistic slight breathing and subtle helmet rim-light glint through drifting amber warehouse dust, 35mm film grain. Audio: steady factory drone and overhead crane hum, no music, no dialogue.
```

### `SH04` (`28D`) — Save as `SH04.mp4` *(Trim target: 3s)*
- **Start Frame:** `SH04_start.png` | **End Frame:** *(none)*
```text
Slow, deliberate tripod tilt upward from beneath the massive suspended 6-meter solid rectangular steel bloom. The heavy raw steel bloom glides slowly rightward overhead, its two thick braided wire-rope slings pulled fiercely taut in an inverted V up to the weathered yellow-and-black crane hook block with tiny creaking micro-vibrations under immense multi-ton weight. Dusty amber sodium-vapor high-bay lights flare softly behind the dark steel silhouette, 35mm cinema realism. Audio: heavy strained wire-rope creak and low electric hoist hum, no music.
```

### `SH05` (`28E`) — Save as `SH05.mp4` *(Trim target: 4s)*
- **Start Frame:** `SH05_start.png` | **End Frame:** *(none)*
```text
Smooth, steady eye-level Steadicam tracking shot moving forward behind Raju at his exact relaxed walking pace as he strolls casually down the center of the dusty concrete walkway away from camera toward the high overhead suspended steel bloom. Natural unhurried walking gait with relaxed arm swing, bare unprotected head (no helmet), and worn brown Indian leather chappals stepping casually across the concrete floor. High overhead, the massive dual-slung steel bloom glides slowly rightward while the single full-PPE rigger on the right walkway edge signals upward. Gritty 35mm Indian cinema realism, drifting amber dust, no extra workers. Audio: casual footsteps in leather chappals over ambient steel-plant hum, no music.
```

### `SH06` (`28F-1`) — Save as `SH06.mp4` *(Trim target: 2s)*
- **Start Frame:** `SH06_start.png` | **End Frame:** *(none)*
```text
Tight locked-off 85mm close-up tracking gently with Raju's natural walking bob. His bare, unprotected head (strictly no helmet) bobs rhythmically forward in casual stride as warm overhead amber sodium-vapor light sweeps softly across his short black hair against the out-of-focus dusty steel warehouse background. Subtle floating dust motes, natural 35mm film grain. Audio: muted industrial warehouse hum, no music.
```

### `SH07` (`28F-2`) — Save as `SH07.mp4` *(Trim target: 2s)*
- **Start Frame:** `SH07_start.png` | **End Frame:** *(none)*
```text
Tight locked-off 85mm extreme close-up on Raju's bare, unprotected dark brown eyes (strictly no safety goggles). He blinks once calmly and looks relaxed straight ahead while walking, warm amber industrial light shimmering softly in his eyes as fine backlit dust particles drift visibly through the air inches in front of his unprotected eyes. Natural subtle facial motion, 35mm film grain. Audio: quiet ambient industrial drone, no music.
```

### `SH08` (`28F-3`) — Save as `SH08.mp4` *(Trim target: 2s)*
- **Start Frame:** `SH08_start.png` | **End Frame:** *(none)*
```text
Locked-off 50mm floor-level static ground-plate shot. Raju's bare dusty feet in worn dark-brown Indian leather chappals (strictly no safety boots or socks) step casually forward left-then-right across the gritty soot-streaked concrete floor, kicking up tiny puffs of fine grey industrial dust around his bare heels and toes. Natural unhurried stride, amber concrete sheen, 35mm cinema grain. Audio: crisp leather chappal footsteps scuffing gritty concrete over low factory hum, no music.
```

### `SH09` (`28G`) — Save as `SH09.mp4` *(Trim target: 3s)*
- **Start Frame:** `SH09_start.png` | **End Frame:** *(none)*
```text
Locked-off static low-angle 28mm tripod shot from behind Raju. Raju walks calmly forward away from camera down the center walkway completely oblivious, bare unprotected head centered in the lower frame. High above him across the upper frame beneath the yellow gantry crane bridge, the massive 6-meter rectangular steel bloom suspended on its two taut wire-rope slings glides slowly and ominously from left to right directly over his bare head. Heavy industrial tension, drifting amber dust haze, 35mm film grain. Audio: rising overhead crane hum and tense metallic cable strain, no music.
```

---

## Beat 2 — First Sling Snap, 120fps Pendulum Dread & Rescue (`SH10`–`SH16`)

### `SH10` (`28H`) — Save as `SH10.mp4` *(Trim target: 2s · **START + END**)*
- **Start Frame:** `SH10_start.png` | **End Frame:** `SH10_end.png`
```text
Locked-off 100mm macro static tripod shot, zero camera drift. Under crushing tensile strain, the peeling outer woven steel strands 10 cm below the left crimped ferrule rapidly tear open, then the LEFT braided steel wire-rope sling VIOLENTLY SNAPS COMPLETELY APART in an instant whip-recoil, blasting a dense gritty puff of reddish-brown and golden-amber rust dust and falling dark rust flakes while the right wire-rope sling jerks violently taut. Strictly NO white-gold sparks or fire — pure dark steel rupture and rust dust only, raw 35mm realism. Audio: brief strained steel creak followed by a razor-sharp deafening metallic whip-SNAP, no music.
```

### `SH11` (`28I`) — Save as `SH11.mp4` *(Trim target: 4s · **START + END · 120fps SLOW-MO**)*
- **Start Frame:** `SH11_start.png` | **End Frame:** `SH11_end.png`
```text
Locked-off 35mm static tripod shot in crisp 120fps extreme slow motion. High overhead, the snapped left wire-rope sling whips slowly upward in a billowing cloud of drifting reddish-brown rust dust while the massive 6-meter steel bloom — hanging solely from its single remaining taut right wire-rope sling — pitches steeply downward and swings glacially Left to Right with a 30-degree horizontal yaw twist while its held right end stays high above eye level. Below on the central walkway, bare-headed Raju in chappals freezes in slow motion leaning slightly back looking sharply up-left at the descending bloom; on the right edge of the walkway beside the pipe stack, the single full-PPE Hero Rigger shifts urgently into a crouched sprint stance facing left. Strictly zero sparks, heavy slow-motion steel momentum, 35mm film grain. Audio: muffled underwater slow-motion deep bass rumble and faint heavy steel groan, no music.
```

### `SH12` (`28J`) — Save as `SH12.mp4` *(Trim target: 3s · **START + END · 120fps SLOW-MO**)*
- **Start Frame:** `SH12_start.png` | **End Frame:** `SH12_end.png`
```text
Locked-off 24mm low-angle subjective Raju POV in crisp 120fps extreme slow motion. Directly overhead, the massive scarred dark rectangular steel bloom — hanging by only one taut wire-rope sling at its far upper-right end with the single frayed snapped free end of the broken left choker sling trailing dark reddish-brown rust dust off its plunging front nose — accelerates smoothly and terrifyingly straight toward the camera lens until its rough square-cut raw steel face looms gigantic mere feet from the lens. Suspended amber dust motes, strictly zero sparks, visceral dread, 35mm film grain. Audio: deep muffled slow-motion air rush and sub-bass dread rumble, no music.
```

### `SH13` (`28K`) — Save as `SH13.mp4` *(Trim target: 2s · Start-Only)*
- **Start Frame:** `SH13_start.png` | **End Frame:** *(none)*
```text
Locked-off 85mm close-up in crisp real-time speed. Raw panic flashes across the full-PPE Hero Rigger's eyes behind his clear safety goggles as he looks sharply screen-left, shouts an urgent warning with mouth wide open, and explosively lunges his shoulders and torso forward toward screen-left breaking into a sprint out of frame. Realistic gritty urgency, warm amber rim light on yellow helmet, 35mm film grain. Audio: sudden urgent shouted warning over industrial ambient noise, no music.
```

### `SH14` (`28L`) — Save as `SH14.mp4` *(Trim target: 3s · **START + END · HANDHELD SNAP-BACK**)*
- **Start Frame:** `SH14_start.png` | **End Frame:** `SH14_end.png`
```text
Abrupt snap back to frantic real-time speed with raw handheld camera jolt and whip-follow. Bursting explosively in from screen-right, the full-PPE Hero Rigger tackles frozen zero-PPE Raju around the torso and violently yanks him clear toward screen-left and downward toward the dusty concrete floor, both bodies tumbling off-balance in a sudden burst of kicked-up floor dust as the center-right zone clears just in time. Authentic gritty stunt momentum, slight motion blur, 35mm Indian cinema realism, no extra workers. Audio: fast running boots, explosive tackle impact, cloth scuffle and gasps, no music.
```

### `SH15` (`28M`) — Save as `SH15.mp4` *(Trim target: 2s · Start-Only)*
- **Start Frame:** `SH15_start.png` | **End Frame:** *(none)*
```text
Locked-off 50mm tight profile tripod shot in fast real time. As zero-PPE Raju ducks violently downward toward lower-left with eyes squeezed shut in terror, the massive multi-ton dark rectangular steel bloom whips furiously left-to-right across the immediate foreground lane mere inches past his bare unprotected skull, dragging a violent shock-trail of golden-amber warehouse dust right past his hair. Hair-raising speed and heavy steel motion blur, strictly zero sparks, 35mm film grain. Audio: massive terrifying close-range heavy steel WHOOSH slicing the air, no music.
```

### `SH16` (`28N`) — Save as `SH16.mp4` *(Trim target: 2s · Start-Only)*
- **Start Frame:** `SH16_start.png` | **End Frame:** *(none)*
```text
Locked-off 35mm floor-level ground-plate shot in brutal real time. Zero-PPE Raju hits the soot-streaked concrete floor hard and skids slightly beside the crouched full-PPE Hero Rigger as the massive 3D dark steel bloom sweeps right across the near foreground into the right side of the yard, kicking up a sharp low puff of grey concrete dust across the floor. Gritty physical stunt impact, strictly zero sparks, 35mm cinema grain. Audio: heavy body slam and gritty concrete skid beneath booming swinging steel whoosh, no music.
```

---

## Beat 3 — Second Sling Snap (60° Hook), Pipe Stack Smash & Blinding Dust (`SH17`–`SH20`)

### `SH17` (`28O`) — Save as `SH17.mp4` *(Trim target: 2s · **START + END**)*
- **Start Frame:** `SH17_start.png` | **End Frame:** `SH17_end.png`
```text
Locked-off 100mm macro tripod shot in crisp real time. With the yellow-and-black crane hook block canted 60 degrees right and the forged steel hook swiveled 60 degrees (severed left stub hanging dead-vertical under gravity), the last remaining RIGHT braided steel wire-rope sling strains fiercely taut, outer steel strands tear open 10 cm below the crimped ferrule, and the RIGHT sling SNAPS COMPLETELY APART in a violent whip-recoil and dense billowing cloud of dark reddish-brown rust dust and grit flakes. Strictly NO white-gold sparks or fire — pure steel rupture and rust dust, 35mm film grain. Audio: violent second metallic whip-SNAP and heavy hook recoil clang, no music.
```

### `SH18` (`28P`) — Save as `SH18.mp4` *(Trim target: 3s · **START + END**)*
- **Start Frame:** `SH18_start.png` | **End Frame:** `SH18_end.png`
```text
Locked-off 35mm wide profile tripod shot in heavy real time. Rotated 90 degrees perpendicular to the screen with its free front end above the floor and its newly broken back end directly over the towering 3-meter steel pipe stack on screen-right, the freed 6-meter steel bloom plunges violently straight down onto the pipe stack while Raju and the Hero Rigger stay crouched on the floor below. Brutal steel-on-steel impact splinters wooden dunnage spacers, blasts dense reddish-brown rust dust into the amber air (strictly NO white-gold sparks), and knocks heavy 25cm hollow steel pipes off the upper tiers toward the walkway. Heavy physical weight, 35mm film grain. Audio: massive hollow steel-on-steel CRASH, splintering timber cracks, and clattering steel pipes, no music.
```

### `SH19` (`28Q`) — Save as `SH19.mp4` *(Trim target: 3s · **START + END**)*
- **Start Frame:** `SH19_start.png` | **End Frame:** `SH19_end.png`
```text
Locked-off 35mm wide profile tripod shot in heavy real time with subtle grounded floor-vibration camera shudder at impact. Completely freed from both snapped slings, the 90-degree 3D steel bloom drops down so its newly cut back end rests up atop the disrupted right pipe stack while its heavy front end slams flat onto the foreground-right concrete floor cleanly right of fallen zero-PPE Raju, instantly erupting an enormous dense billowing golden-amber dust wall surging Right to Left straight across fallen Raju's unprotected face. Simultaneously on screen-left, the full-PPE Hero Rigger sprints all the way clear to safe far screen-left behind the low left steel stacks, escaping the collapsing pipes. Practical SFX dust-mortar realism, strictly zero sparks, 35mm film grain. Audio: deafening seismic concrete THUD and roaring rushing wave of dust and clattering pipes, no music.
```

### `SH20` (`28R`) — Save as `SH20.mp4` *(Trim target: 2s · Start-Only)*
- **Start Frame:** `SH20_start.png` | **End Frame:** *(none)*
```text
Locked-off 50mm frontal close-up tripod shot in real time. Just as zero-PPE Raju scrambles upright in the dusty yard, a thick blinding wave of golden-amber industrial dust washes straight across his bare face from screen-right. With no safety goggles, fine dust blasts straight into his unprotected eyes — he winces tightly, blinks furiously in stinging distress, coughs, and raises one dusty hand wiping blindly across his eyes, completely disoriented. Authentic eye-safe practical dust realism, 35mm film grain. Audio: rushing gust of dust, choked coughing, and faint high-pitched ear ringing, no music.
```

---

## Beat 4 — Blind Stumble, Rolling Pipe Slip, Pipe Avalanche & Silence (`SH21`–`SH26`)

### `SH21` (`28S`) — Save as `SH21.mp4` *(Trim target: 3s · Start-Only)*
- **Start Frame:** `SH21_start.png` | **End Frame:** *(none)*
```text
Unsteady, disoriented eye-level handheld subjective Raju POV stumbling clumsily forward toward screen-right through a choking, heavily defocused golden-amber cloud of airborne dust. Heavy watery tear-blurred lens defocus, shaky uneven footsteps, and blinding amber sodium-vapor glare distort the disoriented jackknifed steel pipe stack, the massive fallen rectangular steel bloom resting diagonally from the top of the stack down onto the floor, and two loose dark cylindrical floor pipes growing closer ahead on bottom-left. Visceral disorientation, zero sparks, 35mm film grain. Audio: muffled ringing ears, stumbling footsteps, coughing, and ominous low shifting metal groan ahead, no music.
```

### `SH22` (`28T`) — Save as `SH22.mp4` *(Trim target: 2s · Start-Only)*
- **Start Frame:** `SH22_start.png` | **End Frame:** *(none)*
```text
Locked-off 85mm floor-level static ground-plate shot in sharp real time. Raju's bare dusty right foot in his worn dark-brown Indian leather chappal plants down squarely onto the curved top of a loose heavy 25cm cylindrical steel pipe on the concrete floor; the smooth dusty steel pipe instantly shoots forward rightward across the gritty concrete while Raju's unprotected foot and ankle slip violently sideways out from under him in a puff of floor grit. Crisp realistic physics, zero sparks, 35mm film grain. Audio: sharp scraping metallic roll of hollow steel pipe shooting across concrete and leather chappal slip, no music.
```

### `SH23` (`28U`) — Save as `SH23.mp4` *(Trim target: 2s · Start-Only)*
- **Start Frame:** `SH23_start.png` | **End Frame:** *(none)*
```text
Locked-off 35mm wide profile tripod shot in brutal real time through thick amber-lit dust. On far screen-left, the full-PPE Hero Rigger stays safely clear behind the low left steel stacks. In foreground center-left, zero-PPE Raju's feet fly out from under him off the rolling 25cm steel pipe as his body pitches violently backward toward the concrete floor, arms flailing upward in sheer shock. Simultaneously on screen-right behind the resting fallen steel bloom, the disrupted 3-meter steel pipe stack breaks loose and heavy dark 25cm hollow steel pipes cascade and pour down the slope straight toward his falling body. Heavy realistic weight and dust, zero sparks, 35mm film grain. Audio: sharp gasp and rising deafening avalanche roar of heavy hollow steel pipes tumbling down, no music.
```

### `SH24` (`28V`) — Save as `SH24.mp4` *(Trim target: 3s · **START + END**)*
- **Start Frame:** `SH24_start.png` | **End Frame:** `SH24_end.png`
```text
Locked-off 24mm 90-degree directly overhead top-down static rig in brutal real time. Across the soot-streaked concrete floor, an avalanche of heavy dark 25cm cylindrical steel pipes rolls and crashes rapidly in from screen-right directly across sprawled zero-PPE Raju, pinning his upper/left forearm and hand, crushing across his lower/right leg, and striking against his bare unprotected head in sharp bursts of golden-amber floor dust while his free lower right arm clutches his chest and his face grimaces tightly in agonizing pain. Grounded realistic Indian cinema depiction without gratuitous gore, zero sparks, 35mm film grain. Audio: brutal thunderous metallic clatter of heavy hollow steel pipes slamming down and agonized cry, no music.
```

### `SH25` (`28W`) — Save as `SH25.mp4` *(Trim target: 3s · **START + END**)*
- **Start Frame:** `SH25_start.png` | **End Frame:** `SH25_end.png`
```text
Locked-off 50mm floor-level static ground-plate shot in real time. Trapped strictly flat on his back on the concrete floor on screen-left (chest and chin facing upward, ear resting low on the concrete — body stays pinned flat on his back without turning over), zero-PPE Raju screams in pain and dread as a single heavy dark 25cm hollow cylindrical steel pipe rolls sideways rapidly along the dusty concrete floor from screen-right and strikes squarely against his bare unprotected head in a sharp burst of golden-amber floor dust; Raju's eyes immediately slam shut and his jaw goes slack losing consciousness. Restrained, grounded Indian cinema realism without graphic gore, zero sparks, 35mm film grain. Audio: rapid heavy hollow steel pipe rolling across concrete ending in a sharp dull impact thud that cuts abruptly into near-silence, no music.
```

### `SH26` (`28X`) — Save as `SH26.mp4` *(Trim target: 4s · **START + END · TOTAL SILENCE**)*
- **Start Frame:** `SH26_start.png` | **End Frame:** `SH26_end.png`
```text
Strictly locked-off 24mm 90-degree overhead top-down static camera, zero camera movement, zero movement in motionless unconscious Raju (eyes shut, free right arm limp on floor, left arm and right leg pinned, bare bruised head) or any of the heavy steel pipes. Total eerie stillness across the entire clip: only the dense cloud of golden-amber backlit industrial dust drifts slowly downward and settles completely onto the gritty concrete floor, revealing the stark devastating final image cleanly for a sharp Smash Cut. Somber, haunting 35mm Indian cinema realism. Audio: total eerie dead silence, no sound effects, no music.
```

---

## Once Your Clips Are Ready (Stage 5 Handoff)

1. Save clips locally into `D:\my_stories\safety_short_film_telugu\preViz\assets\clips\` as `SH01.mp4` … `SH26.mp4` (start with **Test `SH01` + `SH05`** or **Beat 1 `SH01`–`SH09`** first!).
2. Tell me **"clips are ready"** right here — I will trim/speed-ramp every clip to exact rhythm, normalize to `1920×1080` `24fps`, blend/mix the sound design, and export your **`animatic_v1.mp4`** & **`animatic_v1_crew_burnin.mp4`**!
