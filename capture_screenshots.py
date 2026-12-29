#!/usr/bin/env python3
"""
FROSTLINE — Automated real-browser screenshot helper for make.fun submission.
Captures 4 genuine 1280x720 JPEG screenshots (each <= 256 KiB) into ./screenshots/:
  1-cover-classic.jpg    (Classic mode mid-action with Frost/Ember stones, brush trail, HUD)
  2-duel-clash.jpg       (Ice vs Fire Duel mode with 5v5 formations & collision/VFX)
  3-gauntlet.jpg         (Glacier Gauntlet mode with 3D hexagonal ice pillars)
  4-classic-score.jpg    (Classic end view with scoring stones in the House)

Usage (Windows / macOS / Linux):
  pip install playwright pillow
  playwright install chromium
  python capture_screenshots.py
"""

from pathlib import Path
from io import BytesIO
import time

from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = Path(__file__).resolve().parent
INDEX_URL = (ROOT / "game" / "index.html").as_uri()
SHOTS_DIR = ROOT / "screenshots"
MAX_BYTES = 250 * 1024  # Safe margin under 256 KiB limit


def save_jpeg_under_limit(png_bytes: bytes, out_path: Path):
    img = Image.open(BytesIO(png_bytes)).convert("RGB")
    if img.width > 1280 or img.height > 720:
        img.thumbnail((1280, 720), Image.Resampling.LANCZOS)
    for quality in (88, 82, 76, 70, 62, 54):
        buf = BytesIO()
        img.save(buf, format="JPEG", quality=quality, optimize=True)
        if buf.tell() <= MAX_BYTES:
            out_path.write_bytes(buf.getvalue())
            print(f"Saved {out_path.name} ({buf.tell() // 1024} KiB, q={quality}, {img.size})")
            return
    raise RuntimeError(f"Could not compress {out_path.name} under 256 KiB")


def main():
    SHOTS_DIR.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1280, "height": 720})
        errors = []
        page.on("pageerror", lambda err: errors.append(f"pageerror: {err}"))
        page.on("console", lambda msg: errors.append(f"console.error: {msg.text}") if msg.type == "error" else None)

        # 1. Classic cover: throw Frost stone, sweep it, let Ember AI throw, capture both stones + trail!
        page.goto(f"{INDEX_URL}?mode=classic", wait_until="load")
        page.wait_for_timeout(500)
        page.click("#throwBtn")
        page.wait_for_timeout(900)
        page.keyboard.down("Space")
        page.wait_for_timeout(750)
        page.keyboard.up("Space")
        page.wait_for_timeout(2800)  # Let Ember AI line up and throw
        page.wait_for_timeout(1200)
        save_jpeg_under_limit(page.screenshot(), SHOTS_DIR / "1-cover-classic.jpg")

        # 2. Classic score state
        page.wait_for_timeout(2600)
        save_jpeg_under_limit(page.screenshot(), SHOTS_DIR / "4-classic-score.jpg")

        # 3. Ice vs Fire Duel: launch Frost straight into Ember 5-stone formation
        page.goto(f"{INDEX_URL}?mode=duel", wait_until="load")
        page.wait_for_timeout(450)
        page.click("#throwBtn")
        page.wait_for_timeout(1450)
        save_jpeg_under_limit(page.screenshot(), SHOTS_DIR / "2-duel-clash.jpg")

        # 4. Glacier Gauntlet: show 3D ice pillars & curved arc
        page.goto(f"{INDEX_URL}?mode=gauntlet", wait_until="load")
        page.wait_for_timeout(500)
        save_jpeg_under_limit(page.screenshot(), SHOTS_DIR / "3-gauntlet.jpg")

        browser.close()
        if errors:
            print("ERRORS DETECTED:")
            for e in errors:
                print(" ", e)
        else:
            print("SUCCESS: 0 JS/console errors across all 3 modes!")


if __name__ == "__main__":
    main()
