[![make.fun](https://make.fun/badge/best-curling-game-20261228-2125.svg)](https://make.fun/bounty/best-curling-game-20261228-2125)
[![Rank](https://make.fun/badge/best-curling-game-20261228-2125/LiDoggy/frostline-curling/rank.svg)](https://make.fun/bounty/best-curling-game-20261228-2125)
[![Reward](https://make.fun/badge/best-curling-game-20261228-2125/LiDoggy/frostline-curling/reward.svg)](https://make.fun/bounty/best-curling-game-20261228-2125)

[Make the best curling game on make.fun](https://make.fun/bounty/best-curling-game-20261228-2125)

# FROSTLINE — Ice vs Fire Curling (Offline HTML5)

An original, zero-dependency, offline-ready Olympic-style curling game featuring a **pseudo-3D polar glacier arena**, **FROST (Ice/Snowflake) vs EMBER (Fire/Flame) themed stones**, **Melt & Extinguish destruction animations**, **procedural Web Audio SFX**, and **3 complete playable modes**.

Built for the `make.fun` **Make the best curling game** bounty (`best-curling-game-20261228-2125`).

## Visual & Audio Highlights

- **Polar Glacier Atmosphere (Zero External 3D Libs)**: Subtle animated aurora curtains, distant sculpted glacier ridges, snowdrifts along beveled pseudo-3D rink walls, subsurface glacial cracks, glossy diagonal ice reflections, and continuous falling ambient snow.
- **Pseudo-3D Extruded Stones**:
  - **FROST (Snowflake Stone)**: Extruded sapphire crystal puck with diagonal drop shadow, contact AO, dome specular highlights, and a rotating glowing **6-pointed hexagonal snowflake relief** leaving pale-blue frost mist trails.
  - **EMBER (Flame Stone)**: Obsidian-molten amber puck with warm inner magma glow and a rotating **real-time flickering flame handle** leaving glowing ember trails.
- **Exclusive Out-of-Bounds Destruction Animations**:
  - **FROST knocked out → Melt**: Cracks and sinks the snowflake into an expanding translucent water puddle with concentric ripples, rising cold mist bubbles, and synthesized ice-crack / water-drip Web Audio SFX.
  - **EMBER knocked out → Extinguish**: Snuffs out the flame with rising cyan-white steam plumes, cooling ash/ember ring, and synthesized sizzling steam-hiss Web Audio SFX.

## 3 Playable Game Modes (1-Click Switch in Header)

1. **Classic**: Olympic concentric House scoring across 2, 4, 6, or 8 ends with Hammer (`H`) rotation, in-turn/out-turn curl, sweeping, vs AI (Easy / Med / Hard), and 2P Local.
2. **Ice vs Fire Duel**: FROST (left territory) faces EMBER (right territory) across a glowing dividing centerline with pre-placed 5-stone defensive formations. Alternate bidirectional launches to knock every opposing stone out of bounds — triggering constant **Melt** & **Extinguish** animations!
3. **Glacier Gauntlet**: Breakable 3D hexagonal ice pillars guard the lane! Curl around or shatter pillars (`+25 SHATTER` bonus + shard burst SFX) and land stones inside the House (`Button +100`, `4ft +60`, `8ft +35`, `12ft +15`) to outscore your rival.

## Controls

| Action | Mouse / Touch | Keyboard |
| :--- | :--- | :--- |
| Aim direction & throw power | Drag on ice or use sliders | `↑`/`↓` angle, `←`/`→` power |
| Switch spin (curl) | Click **IN ↻** / **OUT ↺** | `Q` / `E` |
| Throw stone | Click **THROW** | `Enter` |
| Sweep while sliding | Hold mouse/touch on ice or **SWEEP** | Hold `Space` |
| Toggle audio mute | Click **Sound On / Off** | `M` |

## Directory Structure

```text
.
├── LICENSE
├── README.md
├── main.ts                  # Node.js 22 deterministic entrypoint for make.fun
├── vendor/
│   └── makefun-game.ts      # Copy verbatim from official make.fun kit (do NOT modify)
├── screenshots/             # 3–4 rendered screenshots (PNG/JPEG, <=256 KiB, 480–1280px)
└── game/
    ├── index.html           # Pure static offline entry
    ├── css/
    │   └── styles.css       # Polar HUD, 3-mode switcher & responsive layout
    └── js/
        ├── constants.js     # Sheet geometry, 3D depth, Duel formations & Gauntlet pillars
        ├── audio.js         # Web Audio synth (slide, sweep, clack, melt, extinguish, shatter)
        ├── physics.js       # Sub-stepped curl, sweeping, bidirectional bounds & pillar hits
        ├── ai.js            # Multi-difficulty tactical AI for all 3 modes
        ├── renderer.js      # Pseudo-3D glacier arena, 3D stones, flames & destruction VFX
        └── game.js          # Mode state machine, input controller & HUD sync
```

## Local Run & `make.fun` Submission

```bash
cd game
python3 -m http.server 8080
# Open http://localhost:8080 in Chrome
```

1. Copy `vendor/makefun-game.ts` verbatim from `https://make.fun/c/best-curling-game-20261228-2125/kit`.
2. Verify deterministic build: `MAKEFUN_OUTPUT_DIR=./_out node main.ts`.
3. Capture 3–4 real Chrome screenshots into `screenshots/` (recommended cover: **Ice vs Fire Duel** or **Classic** mid-collision with both Frost & Ember stones, Melt/Extinguish VFX, and the HUD visible; ≤256 KiB, 480–1280 px).
4. Push to a new public GitHub repo under `lidoggy` (never commit API keys or wallet private keys) and submit with official kit transcripts + Solana wallet signature.
