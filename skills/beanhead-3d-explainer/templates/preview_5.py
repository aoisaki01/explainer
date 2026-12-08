import time
from pathlib import Path
from playwright.sync_api import sync_playwright
import subprocess

OUT_DIR = Path(r"out\test_5s_story").resolve()
FRAMES_DIR = OUT_DIR / "frames"
FRAMES_DIR.mkdir(parents=True, exist_ok=True)
SCENE_URL = (OUT_DIR / "scene.html").as_uri()
KEYS = [6, 30, 60, 105, 135]

t0 = time.time()
with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=True,
        args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-webgl", "--ignore-gpu-blocklist", "--no-sandbox"],
    )
    page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    page.on("pageerror", lambda err: print("PAGE ERROR:", err))
    page.goto(SCENE_URL, wait_until="load")
    page.wait_for_function("window.__READY__ === true", timeout=20000)
    for f in KEYS:
        page.evaluate(f"window.setFrame({f})")
        page.screenshot(path=str(FRAMES_DIR / f"f_{f:04d}.jpg"), type="jpeg", quality=93)
    browser.close()

subprocess.run(["python", str(OUT_DIR / "make_sbs.py")], check=True)
print(f"5-frame SBS preview done in {time.time()-t0:.1f}s")
