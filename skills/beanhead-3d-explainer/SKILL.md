---
name: beanhead-3d-explainer
description: Produce studio-grade 1:1 vertical 9:16 (1080x1920, 30fps) animated engineering, science, and history story shorts in the "2D bean-head cartoon characters inside a stylized 3D PBR world" style (Three.js PMREM + normal-mapped PBR terrain + 2.5D character normal/rim-flare GLSL shader + 3D volumetric DOF clouds + optical sun flare + bolted multi-part props + Playwright headless WebGL + Edge-TTS + synthesized SFX + FFmpeg), modeled on viral pipeline/engineering explainers with 2D calendar-flip transition cards and bold rounded outlined 1-3 word captions. Use when the user asks for a "beanhead 3D explainer", "video gaya pipa gurun", "kartun 2D di dunia 3D pakai Three.js", or a fast-rendering standalone 3D cartoon story short without Remotion overhead.
---

# Bean-Head 3D Story Explainer (Forensic 1:1 Studio Three.js + GLSL + Playwright + FFmpeg)

Standalone, studio-grade pipeline for **9:16 vertical (1080×1920, 30fps)** animated story shorts featuring **2.5D-lit bean-head cartoon characters** inside a **calibrated PBR 3D world** (Three.js WebGL with procedural PMREM environment reflections, normal-mapped terrain, real-time 2.5D directional character shader + sun-rim flare + hair gloss, 3D volumetric DOF clouds, subtle optical sun flare, detailed multi-part industrial props, rounded SVG captions, Edge-TTS narration, and synthesized foley/SFX).

## Prerequisites
- Python 3.10+ with `playwright`, `numpy`, `Pillow`, `edge-tts`
- `ffmpeg` on PATH
- Offline Three.js bundle included at `assets/three.min.js`

## Forensic 1:1 Visual & Shader Standards (Calibrated Against Reference)
Every new video MUST preserve these exact calibrated visual & shader rules — never deliver flat 2D stickers, muddy shadows, or low-poly boulders:

1. **Lighting, Bounce Ratio & Optical Sun Flare**:
   - `ACESFilmicToneMapping` (`toneMappingExposure = 1.02`), `PCFSoftShadowMap` (`2048×2048`, `shadow.radius = 2.0`, `bias = -0.00035`, `normalBias = 0.018`).
   - **Gentle Sunny Bounce Ratio (~1.5:1, NEVER crushed black shadows)**:
     - High warm-cool hemisphere bounce: `HemisphereLight('#b6cef4', '#cb956e', 1.26)`.
     - Key directional sun from front-left: `DirectionalLight('#fff0d6', 1.58)` at `(-46, 26, 36)` so shadows stay warm dusty mocha-tan (`#87604d`) and hero shadows fall cleanly onto nearby 3D props and sand.
   - **Procedural PMREM Environment Map**: Sky-to-sand sphere with upper-left sun lobe; keep matte terrain at **`envMapIntensity: 0.22`** (prevents washed-out ground) and painted metal props at **`0.55–0.65`**.
   - **Thin Optical Sun Flare + Atmospheric Contrast**: Overlay a subtle screen-space `#sun-flare` radial glow & diagonal light falloff from the upper-left sun direction (`alpha ~0.14–0.24`) paired with a faint opposite-corner `#shadow-vignette` (`alpha ~0.12`) so directional light-to-dark depth reads across every shot.
   - **Sky Dome & Horizon Mist**: Soft cobalt `#648ad7` → periwinkle `#9db7e7` → warm cream `#efe0cd` horizon with distant fog `THREE.Fog('#eddcc9', 210, 660)` so far dunes keep warm tan texture before softly blending into mist.
2. **Silky Desert Sand PBR & Ground Storytelling**:
   - **1024×1024 Albedo + Tangent-Space Normal Map** (`normalScale(0.66, 0.66)`): warm dusty peach-terracotta (`#bd8b67`, gentle `±7.5` ripple shade — NEVER harsh dark stripes), subtle dark mineral specks (`0.85%`), pale quartz specks, faint drag scratches, and subtle sand-pan seam lines.
   - **Micro Ground Storytelling**: Boot footprint decals, **smooth organic rounded pebbles** (`IcosahedronGeometry(..., 2)` with gentle vertex warp — NEVER low-poly faceted dodecahedrons!) in 5 natural tones (`#2e2829`, `#674637`, `#9e7858`, `#d7b896`, `#463d3b`), and **crushed-gravel service roads** (`#766254`) with organic granular edges and tire ruts.
   - **Distant World Depth**: Populate the far horizon ridges (e.g., rival straight orange pipeline + slender yellow crawler cranes) so medium-wide and aerial shots feel vast.
3. **2.5D Character Shader, Rim Flare, True Silhouette Shadows & Hair Art**:
   - **Never leave 2D characters flat/unlit!** Always pair the `720×1080` character CanvasTexture (`charTex`) with a **matching 2.5D Tangent-Space Normal Map (`charNrmTex`)** (3D spherical head dome + cylindrical torso normals) and a **custom GLSL `ShaderMaterial`**:
     - Real-time `dot(N, uSunDir)` directional light-to-shadow shading across face, hair, and clothes (no ugly hard painted rectangle shadow lines on jackets).
     - **Thin Sun-Facing Fresnel + Alpha-Silhouette Rim Flare** (`vec3(1.00, 0.94, 0.82) * 0.48`) wrapping the top-left hair crown, cheek, and shoulder.
     - **Blinn-Phong Hair Specular Lobe** on the dark upper hair dome reacting dynamically to the sun direction (instead of fake static grey arcs).
   - **True Alpha Silhouette Cast Shadow**: Always assign `charMesh.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: charTex, alphaTest: 0.45 })` so WebGL casts the character's exact stick-figure + bean-head shadow onto 3D pipes and sand (NEVER an ugly dark circle blob or rectangular plane shadow!).
   - **Character Craft Details**: Smooth single-sweep bangs + S-curve sideburn (no jagged brow notches), expressive half-lidded eyes (`12.5 × 14.5px`), yellow pencil cleanly tucked behind hairline, vertically-ribbed teal jacket with silver zipper, badge, pocket pens, stitched leather satchel strap + brass buckle, and rolled blueprint tube in wide shots.
4. **3D Volumetric-Shaded DOF Clouds**:
   - Generate clouds by rendering **actual 3D multi-sphere cumulus clusters** through a volumetric sun-shader (`#bfc6e3` cool periwinkle shadow belly → `#fae3be` warm apricot mid → `#fff2d6` sunlit crest) into an offscreen `WebGLRenderTarget`, then applying a gentle `2.8px` optical DOF lens blur so puffs merge organically with zero polygon edges. Show hero clouds in low-angle shots and hide/clear them for clean aerial horizon shots.
5. **Industrial 3D Hero Props (Arc-Length Resampled, Zero Kinks)**:
   - Use **analytic tangent-continuous curves** resampled via `getSpacedPoints()` before `TubeGeometry` so curves and UVs are silky smooth with zero pinching.
   - Pair painted metal PBR textures (brushed streaks, subtle chips, weld rings) with **heavy 18-bolt dark-teal double flange couplers**, **thin dark-slate clamp collars**, **stepped concrete pedestal piers with reveal grooves, steel saddles, anchor bolt pads, and sand-textured base drifts**, plus crisp stenciled decals (`LOOP 0412`).
6. **Subtitles & 2D Calendar-Flip Cards**:
   - Render captions via inline **SVG `<text>`** using `"Arial Rounded MT Bold"` (fallback `"Nunito", "Rubik", "Arial Black"`), `stroke-linejoin="round"`, `stroke-linecap="round"`, `paint-order: stroke fill`, `stroke-width: 18px` `#0e0c0f`, pure `#ffffff` fill, 1–3 words in Sentence case, dynamically positioned (`y = 1445` standard, `y = 1585` on low wide shots so text NEVER overlaps the character).
   - Time skips use 2D HTML/CSS calendar-flip cards (`MONTH 6`, `30 DAYS`) peeling over incoming shots.
7. **Audio**:
   - `edge-tts` narration + synthesized `pop` / `whoosh` / ambient bed mixed cleanly via FFmpeg (`alimiter`).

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
