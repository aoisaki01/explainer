---
name: beanhead-3d-explainer
description: Produce studio-grade 1:1 vertical 9:16 (1080x1920, 30fps) animated engineering, architecture, science, and history story shorts in the "2D bean-head cartoon characters inside a stylized 3D PBR world" style (Three.js PMREM + topic-matched normal-mapped PBR biome terrain + 2.5D character normal/rim-flare GLSL shader + 3D volumetric DOF clouds + optical sun flare + multi-part hero props + Playwright headless WebGL + Google AI Gemini TTS / Edge-TTS + Whisper word sync + synthesized SFX + FFmpeg). Desert pipeline scenes are strictly a visual detail/shader benchmark — always adapt the biome, props, architecture, lighting, and camera choreography to each topic's real setting.
---

# Bean-Head 3D Story Explainer (Forensic 1:1 Studio Three.js + GLSL + Playwright + FFmpeg)

Standalone, studio-grade pipeline for **9:16 vertical (1080×1920, 30fps)** animated story shorts featuring **2.5D-lit bean-head cartoon characters** inside a **calibrated, topic-matched PBR 3D world** (Three.js WebGL with procedural PMREM environment reflections, topic-fitted normal-mapped terrain, real-time 2.5D directional character shader + sun-rim flare + hair gloss, 3D volumetric DOF clouds, subtle optical sun flare, detailed multi-part hero props, rounded SVG captions, Google AI Gemini TTS `Puck` + Whisper word sync or Edge-TTS, and synthesized foley/SFX).

## Prerequisites
- Python 3.10+ with `playwright`, `numpy`, `Pillow`, `openai-whisper`, `edge-tts`
- `ffmpeg` on PATH, optional `GEMINI_API_KEY` for Google AI Gemini Flash TTS
- Offline Three.js bundle included at `assets/three.min.js`

## Forensic 1:1 Visual & Shader Standards (Calibrated Against Reference)
Every new video MUST preserve these exact calibrated visual, detail, & shader rules — never deliver flat 2D stickers, muddy shadows, empty plains, or unadapted desert clichés when the topic belongs elsewhere:

1. **Lighting, Bounce Ratio & Optical Sun Flare**:
   - `ACESFilmicToneMapping` (`toneMappingExposure = 1.02–1.05`), `PCFSoftShadowMap` (`2048×2048`, `shadow.radius = 2.0`, `bias = -0.00035`, `normalBias = 0.018`).
   - **Gentle Sunny Bounce Ratio (~1.5:1, NEVER crushed black shadows)**:
     - High hemisphere bounce matched to sky & biome ground (`HemisphereLight('#b6d6ff', '<ground-bounce-hex>', 1.24)`).
     - Key directional sun from front-left (`(-46, 28, 36)`) + practical warm `PointLight`s for campfires, street lanterns, indoor fixtures, or fissures when the story enters twilight/night or interiors.
   - **Procedural PMREM Environment Map**: Sky-to-biome sphere with upper-left sun lobe; keep matte terrain at **`envMapIntensity: 0.22–0.26`**, water at **`0.85`**, and painted metal/bronze props at **`0.55–0.65`**.
   - **Thin Optical Sun Flare + Atmospheric Contrast**: Overlay a subtle screen-space `#sun-flare` radial glow & diagonal light falloff from the upper-left sun direction (`alpha ~0.14–0.22`; smoothly fade out via `nightAmt` in night shots) paired with a faint opposite-corner `#shadow-vignette`.
   - **Sky Dome & Horizon Mist**: Match sky zenith, horizon mist, and `THREE.Fog` color cleanly to daylight, dusk, ocean horizon, or starry night scenes (use smooth UV radial distance dots for circular stars, never boxy `floor()` grid stars).
2. **Topic-Matched Biome PBR & Rich World Storytelling (NEVER Reuse Desert by Default!)**:
   - Treat the desert pipeline reference strictly as the **craft & detail bar** (normal maps, micro-props, lighting, animation), NOT a mandatory setting:
     - **History / Geopolitics / Steppe**: Organic meadow grass/loam PBR (no sand-dune stripes!), distant vertex-colored snow-capped mountain ridges, felt yurts with chimney smoke, wooden carts, campfires, stone fortresses, rippling vertex-wave oceans, courtyard relay outposts.
     - **Architecture / Building Physics / Civil**: Concrete slabs, cutaway wall cross-sections, mortar beds, PVC/copper plumbing manifolds, roof truss rafters, rain gutters, brick courses, puddles.
     - **Desert / Arid Engineering**: Warm terracotta rippled sand PBR (`normalScale(0.66, 0.66)`), rounded desert pebbles, crushed-gravel service roads, bolted flanges.
   - **Always Include Multi-Part Foreground/Midground Storytelling Props**: Scattered smooth rounded boulders/shrubs (`DodecahedronGeometry`/`IcosahedronGeometry`), wheel ruts, piers, arches, lanterns, and horizon silhouettes so aerial and medium shots feel rich and inhabited.
3. **2.5D Character Shader, Rim Flare, True Silhouette Shadows & Animation Craft**:
   - **Never leave 2D characters flat/unlit!** Always pair the `720×1080` character CanvasTexture (`charTex`) with a **matching 2.5D Tangent-Space Normal Map (`charNrmTex`)** and **custom GLSL `ShaderMaterial`** (`dot(N, uSunDir)`, **Sun-Facing Fresnel Rim Flare**, **Blinn-Phong Hair/Helm Specular**).
   - **True Alpha Silhouette Cast Shadow**: Assign `charMesh.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: charTex, alphaTest: 0.45 })` so characters cast accurate 3D silhouettes onto adjacent buildings, roads, and animals.
   - **Character & Creature Animation**: Expressive eye blinks, mood poses (`hip`, `point`, `scroll`, `shock`, `think`, straddling `riding: true` tucked legs for horseback/vehicles), clothing/armor/quiver/bag details, tail swishes, sweat drops, and scallop-edged cartoon thought bubbles (`makeThoughtBubble`).
4. **3D Volumetric-Shaded DOF Clouds**:
   - Render actual 3D multi-sphere cumulus clusters through a volumetric sun-shader into an offscreen `WebGLRenderTarget` + `2.6–2.8px` optical DOF blur so puffs merge organically.
5. **Hero 3D Props & Camera Choreography**:
   - Never represent complex architecture or nations with bare flat colored boxes alone — add tiers, trims, turrets, battlements, pine trees, arches, coastal foam, or bolted flanges/pedestals as the subject demands.
   - Use intentional camera movement across beats: low-angle hero push-in, camp/courtyard orbit, soaring aerial flyover, high diorama crane orbit, dynamic mounted chase cam, and tectonic vertical pullback.
6. **Subtitles & 2D Calendar-Flip Cards**:
   - Auto-fit every 3D world label via `ctx.measureText` so sign text NEVER clips off its signboard.
   - Render spoken captions via inline **SVG `<text>`** (`"Arial Rounded MT Bold"`, `stroke-width: 18px` `#0e0c0f`, `#ffffff` fill, `y = 1490`), 1–3 words Sentence case, synced word-for-word to acoustic timestamps.
   - Raise `#cal-wrap` (`padding-top: 300px`) so 2D calendar-flip cards (`TAHUN 1206`, `MONTH 6`) never overlap bottom subtitles.
7. **Audio (Google AI Gemini TTS Preferred for Indonesian / Expressive Narration)**:
   - **Recommended**: Google AI Gemini Flash TTS (`gemini-3.8-flash-tts`, voice `Puck`, 1-call acting-director prompt matching expressive Indonesian educator style) + **Whisper `base` (`word_timestamps=True`)** acoustic alignment + synthesized `pop` / `thud` / `whoosh` / `crack` / `hooves` SFX + sidechain-ducked underscore bed (`alimiter`). Edge-TTS remains available as an offline/English fallback.

## Standard Workflow (With Mandatory Fast 5-Frame Audit Loop!)
1. **Create project folder** (e.g., `out/<project>/`) and copy files from `templates/` + `assets/three.min.js` → `vendor/three.min.js`.
2. **Generate voiceover & SRT timings**:
   ```powershell
   edge-tts --voice en-US-AndrewNeural --rate=+12% --text "<script>" --write-media out/<project>/voice.mp3 --write-subtitles out/<project>/voice.srt
   ```
3. **Author `scene.html`** and `build_audio.py` synced to `voice.srt`.
4. **Fast 5-Frame Visual Audit Loop (~10s per round — MANDATORY BEFORE FULL RENDER)**:
   - Run `python out/<project>/preview_5.py` (renders 5 representative keyframes across all camera types + builds `sbs_ref_vs_ours.jpg` when reference frames exist).
   - Inspect keyframes directly with `read_file`: verify 2.5D character light/shadow/rim-flare, volumetric cloud shading, sand ripple subtlety, prop tangency, true silhouette cast shadows, horizon framing, and zero subtitle overlap.
   - Iterate in 10-second preview rounds until every frame meets 1:1 studio fidelity.
5. **Build Audio & Full Render**:
   ```powershell
   python out/<project>/build_audio.py
   python out/<project>/render.py
   ```
6. **Final QA**: Inspect `qa_strip.jpg` and deliver the final MP4.

## Files in This Skill
- `assets/three.min.js` — Offline Three.js UMD bundle (`window.THREE`).
- `assets/qa_verified_strip.jpg` — Calibrated 1:1 visual benchmark strip.
- `assets/sbs_ref_vs_ours.jpg` — Verified side-by-side `REF vs OURS` audit sheet across all 3 camera scales.
- `templates/scene_starter.html` — Forensic 1:1 starter engine (PMREM + 2.5D character lighting/rim-flare GLSL shader + `customDepthMaterial` silhouette shadows + 3D volumetric DOF clouds + sun flare + normal-mapped silky sand + 18-bolt flanges + tangent Ω-loops + SVG rounded captions).
- `templates/preview_5.py` — Fast ~10s 5-keyframe preview renderer for visual iteration.
- `templates/make_sbs.py` — Side-by-side `REF vs OURS` comparison sheet builder.
- `templates/build_audio.py` — Synthesized SFX + Edge-TTS FFmpeg mixer.
- `templates/render.py` — Full headless Playwright WebGL renderer + H.264 CRF 16 encoder + `qa_strip.jpg` generator.
