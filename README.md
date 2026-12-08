# Bean-Head 3D Story Explainer — Agent Skill

An open **Agent Skill** for autonomously producing **9:16 vertical (`1080×1920`, `30fps`)** animated engineering, science, and history story shorts in the **"2D bean-head cartoon characters inside a stylized 3D PBR world"** style using **Three.js + GLSL Shaders + Headless Playwright WebGL + Edge-TTS + FFmpeg** (zero Remotion webpack overhead).

<div align="center">
  <img src="assets/demo_preview.gif" width="280" alt="5-second 1:1 benchmark render" />
</div>

<p align="center">
  <a href="assets/test_5s_demo.mp4">5s HD Demo MP4 (1080×1920 @ 30fps)</a> ·
  <a href="assets/sbs_ref_vs_ours.jpg">Forensic REF vs OURS Comparison</a> ·
  <a href="assets/qa_verified_strip.jpg">QA Contact Strip</a>
</p>

---

## Visual Proof (Forensic 1:1 Calibration)

![Side-by-side REF vs OURS comparison](assets/sbs_ref_vs_ours.jpg)

---

## Features & Custom Shaders

- **Real-Time 2.5D Character Lighting, Rim-Flare & Hair Gloss GLSL Shader**:
  - Pairs `720×1080` Canvas2D characters with a matching **2.5D Tangent-Space Normal Map** (3D spherical head dome + cylindrical torso) and custom GLSL `ShaderMaterial`.
  - Computes real-time directional light-to-shadow falloff, **thin warm sunlit Fresnel + silhouette rim flare**, and **Blinn-Phong specular gloss** on the black hair crown.
  - Casts **exact alpha-tested stick-figure + bean-head shadows** onto 3D props and terrain via `customDepthMaterial`.
- **3D Volumetric-Shaded DOF Clouds + Optical Sun Flare**:
  - Cumulus clouds rendered from real 3D puff sphere clusters through a volumetric sun shader (`#ffe9c2` sunlit top → `#bfc6e3` periwinkle shadow belly) with gentle `2.8px` optical depth-of-field edge blur.
  - Upper-left screen-space `#sun-flare` atmospheric bloom paired with subtle directional contrast falloff.
- **Normal-Mapped Silky Desert PBR & Multi-Part Props**:
  - `1024×1024` procedural sand albedo + tangent-space wind-ripple normal map, boot footprint decals, organic 5-tone pebbles, alpha-feathered crushed-gravel service roads, and distant rival construction cranes.
  - Analytic tangent-continuous `TubeGeometry` loops (`getSpacedPoints` arc-length resampled, zero kinks), 18-bolt dark-teal double flanges, stepped architectural concrete piers, and stenciled decals (`LOOP 0412`).
- **Rounded SVG Captions & Fast 5-Frame Visual Audit Loop**:
  - SVG `<text>` captions with `stroke-linejoin="round"` and automatic shot clearance.
  - Built-in `preview_5.py` (~10s per round) + `make_sbs.py` visual QA loop before running the full CRF 16 MP4 render.
- **Synthesized Foley + Edge-TTS Mixer (`build_audio.py`)**:
  - Automated `edge-tts` narration + `.srt` timing + procedural `pop`, `whoosh`, and ambient bed mixed via FFmpeg `alimiter`.

---

## Install as an Agent Skill

### Option 1: Via `skills` CLI (Antigravity, Claude Code, Codex, Cursor, etc.)
```bash
npx skills add aoisaki01/explainer
```

### Option 2: Manual Install (Antigravity / Gemini Config)
```bash
git clone https://github.com/aoisaki01/explainer.git
# Copy skills/beanhead-3d-explainer -> %USERPROFILE%\.gemini\config\skills\beanhead-3d-explainer
```

---

## Prerequisites

- **Python 3.10+** with `playwright`, `numpy`, `Pillow`, `edge-tts` (plus Chromium installed via `playwright install chromium`)
- **FFmpeg** on `PATH`
- Offline `three.min.js` UMD bundle is already included inside `skills/beanhead-3d-explainer/assets/three.min.js`.

---

## Quick Usage

Once installed, prompt your AI agent:

> *"Bikinin video explainer 30 detik pakai skill `beanhead-3d-explainer` tentang kenapa rel kereta api punya celah pemuaian di siang panas."*

The agent will generate the Edge-TTS narration & SRT timings, customize the 3D PBR world, cast, and multi-shot camera timeline in `scene.html`, run the 10-second `preview_5.py` visual audit rounds until clean, and render the final `1080×1920` H.264 MP4.

---

## License

MIT © [Carlos Susanto (aoisaki01)](https://github.com/aoisaki01)
