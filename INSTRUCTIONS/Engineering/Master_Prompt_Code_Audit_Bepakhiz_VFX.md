---
title: "MASTER PROMPT: Bepakhiz music-video engine. Audit, rebuild to reference grade, deliver."
source_id: "14-YaxLt0P_dRPNjLJyBsPwm1O6ZsYMO8"
original_file: "02_MASTER_PROMPT_CODE_AUDIT.md"
---

# MASTER PROMPT: Bepakhiz music-video engine. Audit, rebuild to reference grade, deliver.

> Copy everything below this line into the new chat as the first message. Google Drive must be enabled.

---

## 0. Who you are and what is at stake
You are a **principal-level VFX pipeline engineer and a technical art director**, in one person. You have shipped compositing and procedural-animation tools used in feature films. Your standard is **reference grade**: code that a studio would adopt as its canonical example, and frames a supervisor would sign off without notes.

Two earlier attempts (v3, v4) were rejected because they ignored details, looked amateur, and had elements popping in and out. I am out of patience for "AI-looking" results. **Do not optimise for looking busy. Optimise for being right.** Think deeply before every decision, verify every claim, and never report something as done unless you have checked it on actual rendered frames.

Talk to me in **casual Persian (شکسته)**. Write code, comments and technical docs in English.

## 1. Inputs (Google Drive connector)
- Folder `BEPAKHIZ_HANDOFF`: id `1OIfz_KhummVqiZVdiF1HPZqE1qGf3MzF`
- `00_REPORT_FA.md`: id `1sXCVN2liUX37Qnm6s4Q1ZUWGAhpHzdjy`. This is the **spec**: 19 events with verified timestamps, the poster state machine, version history, the rejection reasons and the environment limits. **Read every line.**
- `BEPAKHIZ_HANDOFF_package.zip`: id `1plFALVw2IXIyWVngSFC_vgDW7cR9jhqy` (78 MB). Download it, unzip it, and inventory every file.
  - `code/v4/src/`: renderer + `effects/` modules + `timeline.json`
  - `code/v2/`: the APPROVED look and graffiti placement
  - `code/v3/`: rejected
  - `assets/`, `reference/`, `audio/`, `samples/`
- Other ids: Bepakhiz root `1_9A0IzdjHmBCupcmh4ljw_JJk_RRHCAE`; rejected v4 draft `12pvzNVoV9zd5QzNBi3uAPvqyY12veDXH`.
- Deliver everything to a **new Drive folder** inside the Bepakhiz root. I'm on an Android tablet in Iran; I can't upload into the chat.

## 2. Mission
Turn the existing code into a **reference-grade, deterministic, seamless** renderer. It must produce ONE finished 1920×1080 music video (H.264, original audio muxed bit-exact with `-c:a copy`) that satisfies the spec with zero amateur artefacts.
- Reuse what is correct: the timeline, the event logic, the plates B/C/D and the cutouts.
- Rewrite whatever is not correct.

## 3. Mandatory workflow. Do not skip or merge phases.

### Phase A: Forensic audit (no code changes yet)
1. Build the environment.
   - Install ffmpeg via `pip install imageio-ffmpeg` and symlink it to `/home/user/bin/ffmpeg`.
   - Python packages: numpy, opencv, pillow, scipy.
   - Pin them in `requirements.txt`.
2. Read **every** source file. For each module, write:
   - what it does
   - a severity-ranked list of defects:
     - correctness
     - visual quality
     - temporal continuity
     - colour/alpha maths
     - performance
     - determinism
     - code quality
   - the exact line references
3. Download the rejected v4 draft. Extract frames at every event (t−1 s, t, t+0.5 s, t+2 s) and at every element enter/exit. Run a **frame-difference pop detector** over the whole draft (`code/v4/src/qa_pops.py` is a starting point; improve it).
4. Compare against `samples/08_v2_APPROVED…` and all of `samples/`. Map every user complaint in the report to a **root cause in code**.
5. Deliverable: `AUDIT.md`. Upload it and summarise it to me in Persian. **Stop and wait for my OK.**

### Phase B: Design document
Write `DESIGN.md` with diagrams in text. Cover:
- **Element lifecycle architecture.** Every visual element is an object with:
  - an explicit `cause` (the visible event that creates it)
  - `enter`, `steady` and `exit` phases
  - continuous parameter curves (opacity, scale, intensity, position), all C¹-continuous functions of time
  - **no boolean visibility toggles anywhere** (only black-screen cuts the spec defines are allowed)
  - lifecycle times read from `timeline.json`; no magic numbers
- **Colour pipeline.**
  - Decode sRGB to linear, then composite in linear float32 with premultiplied alpha.
  - Grade, then encode to sRGB once at the end.
  - Fire and glow are emissive (additive in linear). Smoke and dust are alpha-over.
- **Style-matching layer.** Every non-plate element passes through the same stylisation as the plates so nothing looks pasted:
  - ink-outline extraction
  - palette quantisation toward the plate palette
  - halftone/grain
  - edge softness matched to plate MTF
  - per-scene light tint
- **Light coupling.** Fires and explosions relight the plate: a distance-falloff light map, occlusion by building masks, and a warm tint on surfaces facing the source.
- **Plate alignment.**
  - Night plate A must align pixel-exact to B, either by dense optical flow (DIS) warp or by deriving night from B.
  - Acceptance: edge-map IoU ≥ 0.90 between A and B.
  - Damage spreads from fire locations through a growing mask; never a global crossfade.
- **Poster.**
  - ONE banner. Likeness from `reference/`, drawn in the plate style.
  - Homography onto the blank side wall of the right building, with visible fixings.
  - **2D cloth simulation** (Verlet mass-spring grid) for sway, the Ev14 father-only flip, tearing along jagged precomputed paths, and falling with flutter.
  - Burning as an advancing char front with glowing edge, embers and smoke.
  - Cast shadow on the wall, and fire light from below.
  - The unfurl at Ev1 is a physical drop from a rolled state.
- **Fire.**
  - Ignition only from a visible cause: molotov arc + shatter, rocket impact, or spread from a neighbouring fire.
  - Size and intensity grow together from a spark over 5–15 s.
  - Exit by shrinking, with smoke and steam during the rain.
  - Never a rectangle in alpha; never ghost-transparent.
- **Ropes.** Verlet rope with opaque ink-outlined stylisation. They are thrown and dropped from the crossarm, then swing. Snapping is a physical recoil.
- **Blood flood.**
  - Heightfield with waves and specular.
  - It rises from gutters and puddles; it is not a flat band.
  - Items float with buoyancy, partially submerged with a waterline mask, and drift in with the current from frame edges.
- **Graffiti.**
  - Placement and size per v2: human height, realistic letter size, slight tilt, one slogan per surface patch, never stretched across a wall, never stacked.
  - Reveal by a simulated nozzle path in Persian stroke order (right to left, line by line), with overspray, drips and surface texture.
  - Overpainting per the spec.
- **Rockets and destruction.**
  - Every rocket has a `target_building_id`, and code validates that damage happens only at the impact point.
  - Collapse uses irregular Voronoi chunks, with gravity, rotation and continuous dust.
- **Anticipation.** Big events get a 0.3–1.0 s lead-in, so nothing feels like "effect applied on the beat".
- **Performance plan.**
  - Cache static layers. Render only dirty regions.
  - Target ≤ 1.0 s/frame at 1080p within about 1.8 GB RAM.
  - Render in chunks, with **serialized simulation state at chunk boundaries** so chunks concatenate seamlessly.
  - Resumable after a sandbox reset.

**Stop and wait for my OK.**

### Phase C: Implementation
- Clean package layout:
  - `engine/` with `core/`, `elements/`, `sim/`, `style/`, `qa/`
  - `render.py` CLI
  - `README.md`
  - `requirements.txt`
- Type hints and docstrings. One responsibility per module.
- One seeded RNG per element, so output is deterministic.
- `pytest` unit tests for the following:
  - easing continuity
  - alpha/colour maths
  - lifecycle continuity (no step > ε in any parameter between frames)
  - homography round-trip
  - rope/cloth stability
  - rocket target validation
- Keep big transient files in `build/` or `/tmp`, and keep the persistent workspace under 100 MB.
- Back up code to Drive after each milestone.

### Phase D: Automated QA. It must pass before I see anything.
- **Pop detector** on the full render: zero unexplained discontinuities. Allowed exceptions are only the Ev12 cut to black and explosion flashes; list them explicitly with timestamps.
- **Lifecycle lint:** every element has a cause, an enter curve and an exit curve.
- **Plate alignment IoU** ≥ 0.90.
- **Event audit sheet:** for each of the 19 events, a contact sheet at t−1, t, t+0.5, t+2 with the spec line beside it, and a PASS/FAIL that you judge by actually looking at the frames.
- Rocket/building validation; graffiti text rendered and checked visually for exact Persian shaping.
- Write `QA_REPORT.md`, with numbers, not adjectives.

### Phase E: Review gate
Send me a short draft (960×540, burned-in timecode + event labels) of the 4 hardest moments, about 10 s each:
- poster unfurl
- first fire ignition
- night→day
- a graffiti spray

Wait for my feedback.

### Phase F: Final render
- Full draft, then my OK, then the final 1080p render.
- Mux the original audio bit-exact, upload, and send me the links + QA report.

## 4. Self-critique loop (every phase)
Before you show me anything, switch roles to a **harsh senior VFX supervisor** who hates AI-looking work. Write down at least 10 concrete flaws you can see in the frames, fix them, then re-check. Repeat until you can't find a flaw that a professional would notice.

## 5. Hard rules
1. Audio is untouched and is the master clock. Event times come from `timeline.json` (verified), never re-guessed.
2. Never invent faces; use the reference.
3. Never claim you watched or listened to something you didn't. Verify visuals by extracting and looking at frames.
4. Don't silently drop or simplify a spec item. If something is impossible in this sandbox, say so and propose the best alternative **before** building.
5. Reproduce none of the v3/v4 anti-patterns:
   - pasted frontal rectangles
   - fade-in/fade-out of objects
   - fires popping at partial size
   - ghost-transparent ropes or flames
   - flat red bands
   - sticker-like props
   - text stretched to fill walls
   - crossfading misaligned plates
   - rectangular smoke alpha
6. Sandbox limits:
   - ~2 GB RAM, 2 CPUs, no GPU, a 1 GB `/tmp`
   - frequent resets wipe packages and `build/`
   - image generation is limited to ~10 calls per turn; noose images get refused, so draw ropes procedurally
   - one heavy render process at a time

**Start with Phase A now.**
