import subprocess
import time
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

OUT_DIR = Path(r"out\test_5s_story").resolve()
FRAMES_DIR = OUT_DIR / "frames"
FRAMES_DIR.mkdir(parents=True, exist_ok=True)
SCENE_URL = (OUT_DIR / "scene.html").as_uri()
TOTAL_FRAMES = 150
FPS = 30

t0 = time.time()
with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=True,
        args=[
            "--use-gl=angle",
            "--use-angle=swiftshader",
            "--enable-webgl",
            "--ignore-gpu-blocklist",
            "--no-sandbox",
        ],
    )
    page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    page.on("pageerror", lambda err: print("PAGE ERROR:", err))
    page.goto(SCENE_URL, wait_until="load")
    page.wait_for_function("window.__READY__ === true", timeout=15000)

    for f in range(TOTAL_FRAMES):
        page.evaluate(f"window.setFrame({f})")
        page.screenshot(path=str(FRAMES_DIR / f"f_{f:04d}.jpg"), type="jpeg", quality=93)
        if f % 30 == 0 or f == TOTAL_FRAMES - 1:
            print(f"Rendered frame {f+1}/{TOTAL_FRAMES} ({time.time()-t0:.1f}s)", flush=True)

    browser.close()

# Encode final 5-second MP4 with mixed voice + SFX
out_mp4 = OUT_DIR / "test_5s.mp4"
cmd = [
    "ffmpeg", "-y",
    "-framerate", str(FPS),
    "-i", str(FRAMES_DIR / "f_%04d.jpg"),
    "-i", str(OUT_DIR / "mix.wav"),
    "-c:v", "libx264",
    "-pix_fmt", "yuv420p",
    "-crf", "16",
    "-preset", "fast",
    "-c:a", "aac",
    "-b:a", "192k",
    "-shortest",
    str(out_mp4)
]
subprocess.run(cmd, check=True)

# Build 6-frame QA contact strip
pick = [0, 24, 48, 78, 114, 149]
imgs = [Image.open(FRAMES_DIR / f"f_{i:04d}.jpg").resize((270, 480), Image.LANCZOS) for i in pick]
strip = Image.new("RGB", (270 * len(imgs), 480))
for idx, im in enumerate(imgs):
    strip.paste(im, (idx * 270, 0))
strip.save(OUT_DIR / "qa_strip.jpg", quality=92)
print(f"DONE in {time.time()-t0:.1f}s -> {out_mp4}")
