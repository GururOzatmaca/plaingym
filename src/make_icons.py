import pathlib
from PIL import Image
from playwright.sync_api import sync_playwright

SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent / "icons"
OUT.mkdir(exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    pg = b.new_page(viewport={"width": 512, "height": 512})
    pg.goto((SRC / "logos" / "item-1.svg").as_uri())
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / "icon-512.png"), clip={"x": 0, "y": 0, "width": 512, "height": 512})
    b.close()
im = Image.open(OUT / "icon-512.png").convert("RGB")
im.save(OUT / "icon-512.png")
for s in (192, 180):
    im.resize((s, s), Image.LANCZOS).save(OUT / f"icon-{s}.png")
print("icons ok")
