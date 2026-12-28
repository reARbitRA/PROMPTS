# Bepakhiz v4 — QA checklist

- **Source Drive ID:** `1pXVGj_oMXb6Q7Jqvm9Dk_5X1zohj6Vau`
- **Original Filename:** `08_QA_CHECKLIST.md`

✅ = verified on a rendered frame or by code (`output/qa_facts.json`, `output/qa_rockets_final.json`)

## Sync / delivery
- ✅ The original audio is untouched (`-c:a copy`, AAC 44.1k stereo); audio is the master clock
- ✅ 19 trigger times from forced alignment + vocal-stem onsets (`timestamp_report.md`, `src/timeline.json`)
- ✅ DRAFT 960×540 with burned-in timecode + `EVENT xx @ mm:ss.cc` labels + lyric line
- ⏳ FINAL 1920×1080, 24 fps, H.264 CRF16, no overlays (rendering)

## Poster (ONE banner, three leaders, likeness from the reference, video graphic style)
- ✅ Ev1 appears · pendulum sway on the rod
- ✅ Ev3 red middle finger sprayed over Khomeini (bottom→up reveal, ~1.2 s)
- ✅ Ev5 slight tears in all 3 · Ev7 more tear + Khomeini mesh-fold
- ✅ Ev9 Khomeini rips off, flutters, falls into the street fire and burns (never reappears)
- ✅ Ev14 ONLY the father section flips 180° and hangs/swings; Mojtaba stays upright
- ✅ Ev18 both burn + tear → fall at 04:13 into the blood flood, then float (no burning after landing)

## Graffiti (exact Persian, RTL-shaped, mask reveal 1.0–1.5 s, overspray + drips + texture)
- ✅ Ev4 «یا مهدی ادرکنی» vertical on the POLE (green)
- ✅ Ev8 «جاوید شاه» larger over Ev4, old text faint (32%)
- ✅ Ev11 «با مداحی حاج محمود کریمی» on the main wall
- ✅ Ev12 cut to black → huge blinking WiFi with red strike → «زن زندگی آزادی» sprayed; then on the wall
- ✅ Ev16 «شهید» · Ev17 IRON MAIDEN (angular metal font) over Madahi
- ✅ No wall slot overlaps the poster (code check)

## Physics / FX
- ✅ Fire: layered core→orange→red→smoke sim, embers, glow, shimmer; 3 s solo test `output/tests/fire_test_3s.mp4`
- ✅ Fire + bombardment present 01:20→04:18; everything dies during the rain
- ✅ Rockets: body/nose/fins/exhaust/trail/motion blur; `target_building_id` validated
- ✅ Destruction: shake → cracks → dust → debris (gravity + rotation) → eased partial collapse (3.4 s / 3.0 s)
- ✅ Ev10 nooses from the crossarm, count grows to 8 (snaps at 152/213/244 s) · Ev19 all snap → 0
- ✅ Ev13 blood drips over the black/WiFi → flood that stays until the rain washes it out (04:52)
- ✅ Flood items float and drift: black + white turbans, IRGC patch, IRGC cap, IRI flag, chafiyeh, tasbih, aba, + debris
- ✅ Ev15 wrench thrown from the RIGHT building, parabola, sparks on the pole, falls into the flood and drifts
- ✅ Z-order: sky/bg fire → buildings → poster → pole/graffiti → ropes → blood → wrench/debris → smoke/embers → grade
- ✅ Deterministic seeds (rerender = identical frames)
